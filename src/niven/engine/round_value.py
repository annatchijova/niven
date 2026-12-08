"""Classifies which rounds are "high value": a map point, for either team.

Deliberately not part of `niven.data.rounds`: this is an interpretation
(what counts as high-stakes) layered on top of the canonical facts (who won
each round, in what order), not a canonical fact itself. Keeping it in the
engine means changing the definition later doesn't touch the extractor or
require re-running it against the licensed data.

Definition: a round is high-value if, going into it, either team's running
score within that game is already 12 or more. That covers both a regular
map-point round (score 12-x, the leader closes the map at 13) and every
round of overtime (which starts at 12-12 and stays at or above 12 for both
sides for the rest of the game) -- without needing separate overtime logic.
"""

from __future__ import annotations

import duckdb


def high_value_round_numbers(con: duckdb.DuckDBPyConnection, game_id: str) -> set[int]:
    """Round numbers in `game_id` where either team already has >= 12 wins."""
    rows = con.execute(
        "SELECT round_number, focus_won FROM rounds WHERE game_id = ? ORDER BY round_number",
        [game_id],
    ).fetchall()

    high_value: set[int] = set()
    focus_score = 0
    opponent_score = 0
    for round_number, focus_won in rows:
        if max(focus_score, opponent_score) >= 12:
            high_value.add(round_number)
        if focus_won:
            focus_score += 1
        else:
            opponent_score += 1
    return high_value
