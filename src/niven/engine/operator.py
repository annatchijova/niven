"""Operator profiler -- hackathon blueprint (b): buy discipline and held angles.

The Operator is the most expensive weapon in the game (4700 credits) and
the only one-shot-to-the-body rifle at range -- a single buy decision with
an outsized tactical footprint. This module asks two questions about a
team's own Operator purchases on a given map:

1. **Economic discipline.** A rational buy only happens on a full-buy
   round (there's no credit reason to spend 4700 on an eco/force round).
   Every Operator purchase is checked against the team's own loadout value
   that round and flagged if it happened off a full buy -- not a
   statistical test, just an enumeration of the facts, because the whole
   point is cheap to state exactly: "bought on round N, which was an eco
   round" is either true or it isn't.
2. **Held angle.** Among rounds an Operator was bought, which zone was the
   holder in.

Real Lotus volume checked in this project's own session: 4-19 Operator
rounds per team, out of 147-372 total Lotus rounds. Spread across three
zones, that is 1-10 observations per zone -- nowhere near
`site_concession`'s or `zone_repetition`'s sample floor for an exact test
to mean anything. Rather than force the same Fisher-test machinery onto a
sample that can't support it (which would ABSTAIN on almost every cell
anyway, for the right reason), the zone breakdown here is reported as a
plain count, explicitly labeled descriptive rather than a hypothesis test.
Scale this up to every map, or to a full season, before trusting a
zone-level claim about Operator positioning as more than a pattern to
watch.

What this module does NOT attempt: the rival's reaction to an Operator
(utility spent to contest it) needs the ability-cast supplement, a
separate dataset this project hasn't touched yet (see
`docs/investigacion/dominio-hackathon-y-perfilamiento.md` item 5's utility
engine) -- out of scope here, not silently assumed away.
"""

from __future__ import annotations

from dataclasses import dataclass

import duckdb

from niven.engine.site_concession import buy_type
from niven.engine.zones import zone_for


@dataclass(frozen=True)
class OperatorRound:
    game_id: str
    round_number: int
    buy_type: str
    zone: str | None  # None when the holder's position wasn't recorded


def _fetch_operator_rounds(
    con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str
) -> tuple[int, list[OperatorRound]]:
    total = con.execute(
        """
        SELECT count(*) FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ? AND r.focus_team_name = ?
        """,
        [map_name, focus_team_name],
    ).fetchone()[0]

    rows = con.execute(
        """
        SELECT r.game_id, r.round_number, r.focus_loadout_value,
               r.focus_operator_x, r.focus_operator_y
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ?
          AND r.focus_team_name = ?
          AND r.focus_operator_holder_id IS NOT NULL
        """,
        [map_name, focus_team_name],
    ).fetchall()

    operator_rounds = [
        OperatorRound(
            game_id=game_id,
            round_number=round_number,
            buy_type=buy_type(loadout_value),
            zone=zone_for(map_name, op_x, op_y) if op_y is not None else None,
        )
        for game_id, round_number, loadout_value, op_x, op_y in rows
    ]
    return total, operator_rounds


def evaluate(con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str = "lotus") -> dict:
    """Operator buy discipline and a descriptive held-angle count, for one team on `map_name`.

    Returns a payload ready for `niven.engine.canonical.seal`. There is no
    hypothesis test in the `zones` breakdown -- see the module docstring
    for why; it's counts, labeled as such.
    """
    total_rounds, operator_rounds = _fetch_operator_rounds(con, focus_team_name, map_name)

    off_economy_buys = [
        {"game_id": r.game_id, "round_number": r.round_number, "buy_type": r.buy_type}
        for r in operator_rounds
        if r.buy_type != "full_buy"
    ]

    zone_counts: dict[str, int] = {}
    for r in operator_rounds:
        if r.zone is not None:
            zone_counts[r.zone] = zone_counts.get(r.zone, 0) + 1

    return {
        "question": "operator_profile",
        "map": map_name,
        "focus_team_name": focus_team_name,
        "total_rounds": total_rounds,
        "n_operator_rounds": len(operator_rounds),
        "off_economy_buys": off_economy_buys,
        "held_zone_counts": {
            "descriptive_only": True,
            "note": "plain counts, not a hypothesis test -- the sample (at most a few dozen "
            "Operator rounds, split across three zones) is too small for any exact test "
            "here to mean anything; see the module docstring",
            "counts": zone_counts,
        },
    }
