import csv
import json

import duckdb
import zstandard

from niven.data.ability_casts import extract_casts_for_series, load_roster
from niven.data.duckstore import _SCHEMA, write_games, write_rounds
from niven.data.rounds import GameInfo, RoundRecord


def _write_supplement(path, envelopes):
    compressor = zstandard.ZstdCompressor()
    with open(path, "wb") as fh, compressor.stream_writer(fh) as writer:
        for env in envelopes:
            writer.write((json.dumps(env) + "\n").encode("utf-8"))


def _round(n, live_start, round_end, game_id="g1"):
    return RoundRecord(
        series_id="s1",
        game_id=game_id,
        round_number=n,
        round_segment_id=f"round-{n}",
        focus_team_id="79",
        focus_team_name="Cloud9",
        focus_side="defender",
        focus_won=True,
        focus_win_type=None,
        focus_money=1000,
        focus_loadout_value=16000,
        focus_net_worth=17000,
        opponent_team_id="97",
        opponent_team_name="NRG",
        opponent_side="attacker",
        opponent_money=1000,
        opponent_loadout_value=18000,
        opponent_net_worth=19000,
        focus_operator_holder_id=None,
        focus_operator_x=None,
        focus_operator_y=None,
        plant_player_id=None,
        plant_x=None,
        plant_y=None,
        plant_occurred_at=None,
        live_start_at=live_start,
        round_end_occurred_at=round_end,
    )


def test_cast_is_matched_to_the_right_round_team_and_side(tmp_path):
    data_dir = tmp_path
    (data_dir / "meta").mkdir()
    (data_dir / "val-ability-supplements").mkdir()

    with open(data_dir / "meta" / "rosters.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["title", "series_id", "game_id", "game_number", "team_id", "team_name",
                          "side", "player_id", "player_name", "character_id", "character_name",
                          "participation_status", "session"])
        writer.writerow(["val", "s1", "g1", "1", "79", "Cloud9", "defender", "p1", "Alice",
                          "omen", "omen", "active", "1"])
        writer.writerow(["val", "s1", "g1", "1", "97", "NRG", "attacker", "p2", "Bob",
                          "sova", "sova", "active", "1"])

    envelopes = [
        {
            "series_id": "s1", "game_id": "g1", "grid_event_id": "e1", "in_grid": True,
            "occurred_at": "2026-01-01T00:00:30.000Z", "player_id": "p1", "ability": "dark-cover",
            "interpolated": {"position": {"x": 7000.0, "y": -5000.0, "z": 0.0}}, "quality": "ok",
        },
        {
            # Falls inside round 2's window, not round 1's -- must land in round 2.
            "series_id": "s1", "game_id": "g1", "grid_event_id": "e2", "in_grid": True,
            "occurred_at": "2026-01-01T00:02:30.000Z", "player_id": "p2", "ability": "recon-bolt",
            "interpolated": {"position": {"x": 7000.0, "y": 6000.0, "z": 0.0}}, "quality": "ok",
        },
        {
            # in_grid false -- must be dropped entirely.
            "series_id": "s1", "game_id": "g1", "grid_event_id": None, "in_grid": False,
            "occurred_at": "2026-01-01T00:00:31.000Z", "player_id": "p1", "ability": "paranoia",
            "interpolated": {"position": {"x": 7000.0, "y": -5000.0, "z": 0.0}}, "quality": "ok",
        },
        {
            # Outside every round's window -- must be dropped, not guessed into one.
            "series_id": "s1", "game_id": "g1", "grid_event_id": "e3", "in_grid": True,
            "occurred_at": "2026-01-01T00:10:00.000Z", "player_id": "p1", "ability": "dark-cover",
            "interpolated": {"position": {"x": 7000.0, "y": -5000.0, "z": 0.0}}, "quality": "ok",
        },
    ]
    _write_supplement(data_dir / "val-ability-supplements" / "s1.jsonl.zst", envelopes)

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(
        con,
        [
            GameInfo(
                series_id="s1", game_id="g1", map_name="lotus", patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=0, bounds_min_y=-6000, bounds_max_x=12000, bounds_max_y=7000,
            )
        ],
    )
    write_rounds(
        con,
        [
            _round(1, "2026-01-01T00:00:00.000Z", "2026-01-01T00:01:00.000Z"),
            _round(2, "2026-01-01T00:02:00.000Z", "2026-01-01T00:03:00.000Z"),
        ],
    )

    roster = load_roster(data_dir)
    casts = extract_casts_for_series(con, data_dir, "s1", roster)

    assert len(casts) == 2  # the in_grid:false cast and the out-of-window one are both dropped

    by_round = {c.round_number: c for c in casts}
    assert by_round[1].team_name == "Cloud9"
    assert by_round[1].side == "defender"
    assert by_round[1].zone == "south"
    assert by_round[2].team_name == "NRG"
    assert by_round[2].side == "attacker"
    assert by_round[2].zone == "north"


def test_map_is_detected_per_round_haven_uses_x_axis(tmp_path):
    """The extractor reads each round's own map from the games join -- it isn't told
    which map it's looking at, and Haven separates on x (not y, like Lotus)."""
    data_dir = tmp_path
    (data_dir / "meta").mkdir()
    (data_dir / "val-ability-supplements").mkdir()

    with open(data_dir / "meta" / "rosters.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["title", "series_id", "game_id", "game_number", "team_id", "team_name",
                          "side", "player_id", "player_name", "character_id", "character_name",
                          "participation_status", "session"])
        writer.writerow(["val", "s1", "g_haven", "1", "79", "Cloud9", "defender", "p1", "Alice",
                          "omen", "omen", "active", "1"])

    envelopes = [
        {
            "series_id": "s1", "game_id": "g_haven", "grid_event_id": "e1", "in_grid": True,
            "occurred_at": "2026-01-01T00:00:30.000Z", "player_id": "p1", "ability": "dark-cover",
            "interpolated": {"position": {"x": -3057.47, "y": 0.0, "z": 0.0}}, "quality": "ok",
        },
    ]
    _write_supplement(data_dir / "val-ability-supplements" / "s1.jsonl.zst", envelopes)

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(
        con,
        [
            GameInfo(
                series_id="s1", game_id="g_haven", map_name="haven", patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=-5000, bounds_min_y=-11000, bounds_max_x=8000, bounds_max_y=-8000,
            )
        ],
    )
    write_rounds(
        con,
        [_round(1, "2026-01-01T00:00:00.000Z", "2026-01-01T00:01:00.000Z", game_id="g_haven")],
    )

    roster = load_roster(data_dir)
    casts = extract_casts_for_series(con, data_dir, "s1", roster)

    assert len(casts) == 1
    assert casts[0].zone == "west"  # Haven's x-axis boundary, not Lotus's y-axis one


def test_unsupported_map_is_skipped_not_misclassified(tmp_path):
    data_dir = tmp_path
    (data_dir / "meta").mkdir()
    (data_dir / "val-ability-supplements").mkdir()

    with open(data_dir / "meta" / "rosters.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["title", "series_id", "game_id", "game_number", "team_id", "team_name",
                          "side", "player_id", "player_name", "character_id", "character_name",
                          "participation_status", "session"])
        writer.writerow(["val", "s1", "g_ascent", "1", "79", "Cloud9", "defender", "p1", "Alice",
                          "omen", "omen", "active", "1"])

    envelopes = [
        {
            "series_id": "s1", "game_id": "g_ascent", "grid_event_id": "e1", "in_grid": True,
            "occurred_at": "2026-01-01T00:00:30.000Z", "player_id": "p1", "ability": "dark-cover",
            "interpolated": {"position": {"x": 0.0, "y": 0.0, "z": 0.0}}, "quality": "ok",
        },
    ]
    _write_supplement(data_dir / "val-ability-supplements" / "s1.jsonl.zst", envelopes)

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(
        con,
        [
            GameInfo(
                series_id="s1", game_id="g_ascent", map_name="ascent", patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=0, bounds_min_y=0, bounds_max_x=1, bounds_max_y=1,
            )
        ],
    )
    write_rounds(
        con,
        [_round(1, "2026-01-01T00:00:00.000Z", "2026-01-01T00:01:00.000Z", game_id="g_ascent")],
    )

    roster = load_roster(data_dir)
    casts = extract_casts_for_series(con, data_dir, "s1", roster)

    assert casts == []
