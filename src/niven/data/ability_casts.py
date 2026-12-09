"""Joins the VALORANT ability supplement to already-extracted rounds.

The ability supplement (a separate dataset from the main GRID event feed,
one file per series under `val-ability-supplements/`) gives each ability
cast's caster position -- never its landing location (confirmed against
the supplement's own README before writing any of this: there is no
feed of where an ability lands, and the README's own suggestion --
fit a per-ability throw model against GRID's damage events -- doesn't
apply to non-damaging abilities like most Controller smokes, which are
exactly the most common casts in this dataset). `structures`, the one
field in the main GRID feed that could have given a placed object's real
position, was checked against real data and confirmed empty throughout a
series that did feature Killjoy's turret and alarmbot -- not populated for
VALORANT in this dataset.

So every position here is the *caster's* position at the moment of the
cast, used as an honest, explicitly-labeled proxy for "where they were
engaging with the map" -- not where the ability actually took effect.
`niven.engine.utility` treats it as exactly that, no stronger.

A cast is matched to a round by timestamp: `live_start_at <= occurred_at
<= round_end_occurred_at`, both already stored in the `rounds` table from
the main extractor. A cast with `in_grid: false` (mostly pre-round casts
during the buy phase, per the supplement's own README) or whose timestamp
falls in no round's window is dropped rather than guessed into one.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

import duckdb

from niven.data.feed import iter_envelopes
from niven.engine.zones import supported_maps, zone_for


@dataclass(frozen=True)
class AbilityCastRecord:
    series_id: str
    game_id: str
    round_number: int
    team_id: str
    team_name: str
    side: str
    player_id: str
    ability: str | None
    zone: str
    occurred_at: str


def load_roster(data_dir: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """(game_id, player_id) -> (team_id, team_name), for VALORANT games only."""
    roster: dict[tuple[str, str], tuple[str, str]] = {}
    with open(data_dir / "meta" / "rosters.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["title"] == "val":
                roster[(row["game_id"], row["player_id"])] = (row["team_id"], row["team_name"])
    return roster


def extract_casts_for_series(
    con: duckdb.DuckDBPyConnection,
    data_dir: Path,
    series_id: str,
    roster: dict[tuple[str, str], tuple[str, str]],
) -> list[AbilityCastRecord]:
    """Extract every in-grid ability cast for `series_id`, matched to its round.

    `con` must already have `series_id`'s rounds loaded (from
    `niven.data.rounds`/`niven.data.duckstore`) -- round matching is a SQL
    range join against the existing `rounds` table, not a reimplementation
    of round boundaries.
    """
    supplement_path = data_dir / "val-ability-supplements" / f"{series_id}.jsonl.zst"
    if not supplement_path.exists():
        return []

    records = []
    for envelope in iter_envelopes(supplement_path):
        if not envelope.get("in_grid"):
            continue
        interpolated = envelope.get("interpolated")
        if not interpolated or interpolated.get("position") is None:
            continue

        game_id = envelope["game_id"]
        player_id = envelope["player_id"]
        team = roster.get((game_id, player_id))
        if team is None:
            continue
        team_id, team_name = team

        match = con.execute(
            """
            SELECT r.round_number, g.map_name,
                   CASE WHEN r.focus_team_id = ? THEN r.focus_side ELSE r.opponent_side END AS side
            FROM rounds r JOIN games g ON r.game_id = g.game_id
            WHERE r.game_id = ?
              AND (r.focus_team_id = ? OR r.opponent_team_id = ?)
              AND r.live_start_at <= ?
              AND ? <= r.round_end_occurred_at
            LIMIT 1
            """,
            [team_id, game_id, team_id, team_id, envelope["occurred_at"], envelope["occurred_at"]],
        ).fetchone()
        if match is None:
            continue
        round_number, map_name, side = match
        if map_name not in supported_maps():
            continue  # no derived zone boundaries for this map yet -- skip, don't guess

        position = interpolated["position"]
        records.append(
            AbilityCastRecord(
                series_id=series_id,
                game_id=game_id,
                round_number=round_number,
                team_id=team_id,
                team_name=team_name,
                side=side,
                player_id=player_id,
                ability=envelope.get("ability"),
                zone=zone_for(map_name, position["x"], position["y"]),
                occurred_at=envelope["occurred_at"],
            )
        )
    return records
