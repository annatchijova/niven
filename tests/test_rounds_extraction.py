"""Direct coverage for the canonical extractor's event-stream handling.

`extract_games_and_rounds` had no unit test: it was exercised only by the
build script against the real feeds, which is why a defect in it survived
until a box-score check found it. An abandoned map attempt -- started,
abandoned after a technical issue, replayed under a new game id -- leaves
its events in the stream and is rolled back by `series-!started-game`.
GRID's own `meta/games.csv` lists only the game actually played; the
extractor was keeping both, putting ten rounds of abandoned play into the
dataset as if it had happened.
"""

from __future__ import annotations

import json

import zstandard

from niven.data.rounds import extract_games_and_rounds

FOCUS_TEAM_ID = "79"


def _write_feed(path, envelopes):
    compressor = zstandard.ZstdCompressor()
    payload = "\n".join(json.dumps(envelope) for envelope in envelopes).encode("utf-8")
    path.write_bytes(compressor.compress(payload))


def _game_state(game_id: str, *, won: bool = True, segment: str = "seg-1") -> dict:
    return {
        "games": [
            {
                "id": game_id,
                "map": {"name": "lotus", "bounds": {"min": {"x": 0, "y": -6000}, "max": {"x": 1, "y": 7000}}},
                "titleVersion": {"name": "10.00"},
                "startedAt": "2026-01-01T00:00:00.000Z",
                "teams": [
                    {"id": FOCUS_TEAM_ID, "name": "Cloud9", "side": "defender",
                     "money": 1000, "loadoutValue": 16000, "netWorth": 17000, "players": []},
                    {"id": "999", "name": "Other", "side": "attacker",
                     "money": 1000, "loadoutValue": 16000, "netWorth": 17000, "players": []},
                ],
                "segments": [
                    {
                        "id": segment,
                        "teams": [
                            {"id": FOCUS_TEAM_ID, "side": "defender", "won": won, "winType": "eliminated"},
                            {"id": "999", "side": "attacker", "won": not won, "winType": None},
                        ],
                    }
                ],
            }
        ]
    }


def _round_events(game_id: str, minute: int, segment: str) -> list[dict]:
    """One complete round: freezetime end, then round end a minute later."""
    return [
        {
            "occurredAt": f"2026-01-01T00:{minute:02d}:00.000Z",
            "sequenceNumber": minute * 10,
            "seriesId": "s1",
            "events": [
                {
                    "type": "round-ended-freezetime",
                    "includesFullState": True,
                    "seriesState": _game_state(game_id, segment=segment),
                }
            ],
        },
        {
            "occurredAt": f"2026-01-01T00:{minute:02d}:45.000Z",
            "sequenceNumber": minute * 10 + 1,
            "seriesId": "s1",
            "events": [
                {
                    "type": "game-ended-round",
                    "includesFullState": True,
                    "seriesState": _game_state(game_id, segment=segment),
                }
            ],
        },
    ]


def _rollback_event(game_id: str, minute: int) -> dict:
    return {
        "occurredAt": f"2026-01-01T00:{minute:02d}:00.000Z",
        "sequenceNumber": minute * 10 + 5,
        "seriesId": "s1",
        "events": [
            {
                "type": "series-!started-game",
                "includesFullState": False,
                "target": {"type": "game", "id": game_id},
            }
        ],
    }


def test_a_normal_game_keeps_its_rounds(tmp_path):
    feed = tmp_path / "events_s1_grid.jsonl.zst"
    envelopes = _round_events("played", 1, "seg-1") + _round_events("played", 2, "seg-2")
    _write_feed(feed, envelopes)

    games, rounds, anomalies = extract_games_and_rounds(feed, {FOCUS_TEAM_ID})

    assert [g.game_id for g in games] == ["played"]
    assert len(rounds) == 2
    assert anomalies == []


def test_a_rolled_back_game_is_dropped_with_its_rounds(tmp_path):
    feed = tmp_path / "events_s1_grid.jsonl.zst"
    envelopes = (
        _round_events("abandoned", 1, "seg-1")
        + [_rollback_event("abandoned", 2)]
        + _round_events("replayed", 3, "seg-1")
    )
    _write_feed(feed, envelopes)

    games, rounds, anomalies = extract_games_and_rounds(feed, {FOCUS_TEAM_ID})

    assert [g.game_id for g in games] == ["replayed"]
    assert {r.game_id for r in rounds} == {"replayed"}
    assert len(anomalies) == 1
    assert "rolled back" in anomalies[0]
    assert "abandoned" in anomalies[0]


def test_the_rollback_is_honoured_even_when_it_arrives_last(tmp_path):
    """The ordering that makes skipping forward through the stream insufficient.

    GRID can emit the rollback after the abandoned attempt's own rounds, so
    there is no point at which the extractor could simply stop accumulating:
    the drop has to happen once the whole feed has been read.
    """
    feed = tmp_path / "events_s1_grid.jsonl.zst"
    envelopes = (
        _round_events("abandoned", 1, "seg-1")
        + _round_events("abandoned", 2, "seg-2")
        + [_rollback_event("abandoned", 9)]
    )
    _write_feed(feed, envelopes)

    games, rounds, anomalies = extract_games_and_rounds(feed, {FOCUS_TEAM_ID})

    assert games == []
    assert rounds == []
    assert "2 round(s)" in anomalies[0]


def test_a_rollback_for_an_unseen_game_is_not_reported_as_an_anomaly(tmp_path):
    """A series can roll back a game that never involved the focus team."""
    feed = tmp_path / "events_s1_grid.jsonl.zst"
    envelopes = _round_events("played", 1, "seg-1") + [_rollback_event("someone-elses-game", 2)]
    _write_feed(feed, envelopes)

    games, rounds, anomalies = extract_games_and_rounds(feed, {FOCUS_TEAM_ID})

    assert [g.game_id for g in games] == ["played"]
    assert len(rounds) == 1
    assert anomalies == []
