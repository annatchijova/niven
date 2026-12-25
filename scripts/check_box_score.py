"""Check the extracted rounds against GRID's own official box score.

The README has long claimed this extractor was "verified against the official
box score for every series ... not spot-checked". That claim had no code
behind it: it described a session activity, and a verification nobody can
re-run is an assertion, not evidence. This script is that claim made
reproducible, and running it is what found the two defects it now guards
against.

`meta/games.csv` is GRID's own per-game result table, built from the final
state of every feed, so it is independent of how this project walks the
event stream. For every game involving a tracked team it compares:

  * coverage      -- is every eligible game present, and is every game we
                     hold actually listed there?
  * round count   -- our rounds for the game vs team1_score + team2_score
  * focus score   -- our focus-team round wins vs that team's official score
  * opponent name, map, patch

What it does not check: per-round side, economy, plant position, Operator
holder. `meta/games.csv` does not carry them, so no claim about those fields
rests on this script -- stating that is part of the point.

Two findings came out of the first run, both now expected rather than
surprising:

  * Two games in the local database appear nowhere in `meta/games.csv`:
    abandoned map attempts that GRID rolls back with `series-!started-game`
    and replays under a new id. The extractor was keeping them, putting ten
    rounds of abandoned play into the dataset. Fixed in
    `niven.data.rounds`; this script fails if they ever return.
  * Nine eligible games come from sessions GRID marks `session_valid=False`,
    and two of those disagree with the official score. They are reported
    separately rather than folded into the pass/fail, because a broken feed
    disagreeing with the box score is a fact about the feed, not about this
    extractor -- but it is a fact anyone pooling those rounds should see.

Usage:
    STL_DATA_DIR=/path/to/stl-hackathon-2026-grid-starter python scripts/check_box_score.py
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import duckdb

from niven.data.paths import niven_db_path, stl_data_dir

# GRID team ids, not names: "Leviatan" (3773, Game Changers LATAM) and
# "Leviatán Esports" (1611, VCT Americas) are different organisations whose
# names differ by one accent and one word, and matching on the string would
# quietly pull in the wrong team's matches.
TRACKED_TEAM_IDS = {"79": "Cloud9", "3429": "Cloud9 GC", "3773": "Leviatan"}


@dataclass
class Mismatch:
    game_id: str
    field: str
    ours: object
    official: object
    session_valid: bool

    def __str__(self) -> str:
        flag = "" if self.session_valid else "  [GRID marks this session invalid]"
        return (
            f"{self.game_id[:8]}  {self.field}: ours={self.ours!r} "
            f"official={self.official!r}{flag}"
        )


def official_games(data_dir: Path) -> dict[str, dict]:
    """Every VALORANT game row in `meta/games.csv`, keyed by game id."""
    with open(data_dir / "meta" / "games.csv", encoding="utf-8") as fh:
        return {row["game_id"]: row for row in csv.DictReader(fh) if row["title"] == "val"}


def eligible_game_ids(official: dict[str, dict]) -> set[str]:
    return {
        game_id
        for game_id, row in official.items()
        if row["team1_id"] in TRACKED_TEAM_IDS or row["team2_id"] in TRACKED_TEAM_IDS
    }


def compare(con: duckdb.DuckDBPyConnection, official: dict[str, dict]) -> tuple[list[Mismatch], dict]:
    eligible = eligible_game_ids(official)
    ours = {
        row[0]: row
        for row in con.execute(
            "SELECT game_id, lower(map_name), patch FROM games"
        ).fetchall()
    }

    mismatches: list[Mismatch] = []
    summary = {
        "eligible": len(eligible),
        "in_database": len(ours),
        "missing_from_database": sorted(eligible - set(ours)),
        "absent_from_official": sorted(set(ours) - set(official)),
        "invalid_session": 0,
        "compared": 0,
    }

    for game_id in sorted(eligible & set(ours)):
        row = official[game_id]
        valid = row["session_valid"] == "True"
        summary["invalid_session"] += not valid
        summary["compared"] += 1

        count, focus_wins, focus_name, opponent_name = con.execute(
            """
            SELECT count(*), sum(CASE WHEN focus_won THEN 1 ELSE 0 END),
                   min(focus_team_name), min(opponent_team_name)
            FROM rounds WHERE game_id = ?
            """,
            [game_id],
        ).fetchone()

        # Which of the two official columns is our focus team?
        if TRACKED_TEAM_IDS.get(row["team1_id"]) == focus_name:
            focus_score, opponent_score = int(row["team1_score"]), int(row["team2_score"])
            official_opponent = row["team2_name"]
        elif TRACKED_TEAM_IDS.get(row["team2_id"]) == focus_name:
            focus_score, opponent_score = int(row["team2_score"]), int(row["team1_score"])
            official_opponent = row["team1_name"]
        else:
            mismatches.append(
                Mismatch(game_id, "focus team", focus_name, f'{row["team1_name"]} / {row["team2_name"]}', valid)
            )
            continue

        checks = (
            ("round count", count, focus_score + opponent_score),
            ("focus round wins", focus_wins, focus_score),
            ("opponent name", opponent_name, official_opponent),
            ("map", ours[game_id][1], row["map"].lower()),
            ("patch", ours[game_id][2], row["patch"]),
        )
        for field, mine, theirs in checks:
            if mine != theirs:
                mismatches.append(Mismatch(game_id, field, mine, theirs, valid))

    return mismatches, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=niven_db_path())
    parser.add_argument("--data-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    data_dir = args.data_dir or stl_data_dir()
    official = official_games(data_dir)
    con = duckdb.connect(str(args.database), read_only=True)
    try:
        mismatches, summary = compare(con, official)
    finally:
        con.close()

    print(f"Official table: {data_dir / 'meta' / 'games.csv'}")
    print(f"Database: {args.database} (read-only)")
    print(
        f"\nEligible games (a tracked team on one side): {summary['eligible']}; "
        f"games held locally: {summary['in_database']}; compared: {summary['compared']}"
    )
    print(f"  of those compared, {summary['invalid_session']} come from a session GRID marks invalid")

    failed = False
    if summary["missing_from_database"]:
        failed = True
        print(f"\nFAIL -- eligible games missing from the database ({len(summary['missing_from_database'])}):")
        for game_id in summary["missing_from_database"]:
            print(f"  {game_id}")
    if summary["absent_from_official"]:
        failed = True
        print(
            f"\nFAIL -- games held locally that meta/games.csv does not list "
            f"({len(summary['absent_from_official'])}). A rolled-back, abandoned map "
            f"attempt looks exactly like this:"
        )
        for game_id in summary["absent_from_official"]:
            print(f"  {game_id}")

    by_validity = defaultdict(list)
    for mismatch in mismatches:
        by_validity[mismatch.session_valid].append(mismatch)

    if by_validity[True]:
        failed = True
        print(f"\nFAIL -- disagreements on valid sessions ({len(by_validity[True])}):")
        for mismatch in by_validity[True]:
            print(f"  {mismatch}")
    else:
        print("\nPASS -- every valid-session game matches the official box score")

    if by_validity[False]:
        print(
            f"\nWARN -- disagreements confined to sessions GRID marks invalid "
            f"({len(by_validity[False])}). Not counted as failures: a feed GRID flags as "
            f"broken disagreeing with its own box score says nothing about this extractor. "
            f"It does say something about pooling those rounds."
        )
        for mismatch in by_validity[False]:
            print(f"  {mismatch}")

    print(
        "\nNot checked here: per-round side, economy, plant position, Operator holder --"
        "\nmeta/games.csv does not carry them, so this script supports no claim about them."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
