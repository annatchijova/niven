"""Build the level-1 canonical rounds database: Cloud9 and Leviatan, Lotus.

Reads the GRID starter data from ``STL_DATA_DIR`` (never committed -- see
``.gitignore`` and the starter's own license), extracts every round for the
two focus teams across every map they played (not just Lotus: the broader
set is kept so the per-game round/win counts can be cross-checked against
``meta/games.csv`` as a correctness check on the extractor itself, per
`audit-before-patch`/determinism discipline -- trust the extractor because it
was verified, not because it compiles), and writes the result to a local
DuckDB file.

Usage:
    STL_DATA_DIR=/path/to/stl-hackathon-2026-grid-starter python scripts/build_rounds_db.py

KNOWN_LIMITATION: two non-Lotus games (series 2890330/split and
2890336/breeze -- the latter one of the three files the starter's own README
flags as having two feed sessions recorded days apart) still mismatch
meta/games.csv by one round each, even after excluding the zero-play-round
artifact (see `niven.data.rounds` module docstring). At the mismatch site in
2890336 there is a `grid-invalidated-series` event at the exact same
timestamp, so the general mechanism is understood (a technical
pause/resume produces a round whose bookkeeping GRID itself does not count),
but the exact extraction fix for a resumed session isn't implemented.

A later box-score pass added the simpler fact that note was missing: *both*
affected sessions are ones GRID itself marks `session_valid=False` in
meta/games.csv. That does not replace the mechanism above, but it does mean
the disagreement is confined to feeds GRID flags as broken, and that every
one of the 138 valid-session games agrees with the official box score
exactly -- on round count, on the focus team's round wins, and on opponent,
map and patch. See `scripts/check_box_score.py`, which reports the two
classes separately for that reason.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from niven.data.duckstore import open_store, write_games, write_rounds
from niven.data.paths import niven_db_path, stl_data_dir
from niven.data.rounds import extract_games_and_rounds

FOCUS_TEAM_NAMES = {
    "cloud9": ["Cloud9", "Cloud9 GC"],
    "leviatan": ["Leviatan"],
}


def _resolve_focus_team_ids(data_dir: Path) -> dict[str, str]:
    """Map team name -> team_id, read fresh from meta/teams.csv every run.

    Resolved by name rather than hard-coded IDs so this keeps working if the
    starter data is ever regenerated with different internal IDs.
    """
    wanted = {name for names in FOCUS_TEAM_NAMES.values() for name in names}
    found: dict[str, str] = {}
    with open(data_dir / "meta" / "teams.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["title"] == "val" and row["name"] in wanted:
                found[row["name"]] = row["team_id"]
    missing = wanted - found.keys()
    if missing:
        print(f"Could not find team IDs for: {missing}", file=sys.stderr)
        sys.exit(1)
    return found


def _series_for_teams(data_dir: Path, team_ids: set[str]) -> dict[str, dict]:
    """series_id -> {games: [csv rows]} for every series involving these teams."""
    by_series: dict[str, dict] = {}
    with open(data_dir / "meta" / "games.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["title"] != "val":
                continue
            if row["team1_id"] in team_ids or row["team2_id"] in team_ids:
                by_series.setdefault(row["series_id"], {"games": []})
                by_series[row["series_id"]]["games"].append(row)
    return by_series


def _verify_against_csv(
    series_id: str, csv_games: list[dict], rounds_by_game: dict[str, list]
) -> list[str]:
    """Compare extraction against meta/games.csv, in both directions.

    Iterating the CSV alone answers "does every official game have the right
    round count" and cannot answer "is every game we extracted official".
    That second direction is where an abandoned, rolled-back map attempt
    hides: it has no CSV row at all, so a CSV-driven loop never looks at it.
    Two of them sat in the dataset until `scripts/check_box_score.py` asked
    the question the other way round.
    """
    problems = []
    official_ids = {g["game_id"] for g in csv_games}
    for g in csv_games:
        rounds = rounds_by_game.get(g["game_id"], [])
        expected_total = int(g["team1_score"]) + int(g["team2_score"])
        if len(rounds) != expected_total:
            problems.append(
                f"series {series_id} game {g['game_id']} ({g['map']}): "
                f"extracted {len(rounds)} rounds, games.csv has {expected_total}"
            )
    for game_id, rounds in sorted(rounds_by_game.items()):
        if game_id not in official_ids:
            problems.append(
                f"series {series_id} game {game_id}: extracted {len(rounds)} rounds for a "
                "game meta/games.csv does not list -- an abandoned attempt that was rolled "
                "back should have been dropped, not extracted"
            )
    return problems


def main() -> int:
    """Build the rounds/games tables. Returns 0 if clean, 1 if any verification failed.

    A non-zero return is not automatically fatal to a caller: see
    `scripts/build_db.py`, which still runs the ability-casts step
    afterward, because today's two known-limitation mismatches (documented
    above) don't block it -- it only needs the tables to exist.
    """
    data_dir = stl_data_dir()
    team_ids_by_name = _resolve_focus_team_ids(data_dir)
    print("Resolved team IDs:", team_ids_by_name)
    all_focus_ids = set(team_ids_by_name.values())

    series_index = _series_for_teams(data_dir, all_focus_ids)
    print(f"{len(series_index)} series involve the focus teams.")

    db_path = niven_db_path()
    con = open_store(db_path)

    # Rebuild, not accumulate. `write_games`/`write_rounds` are INSERT OR
    # REPLACE, so a row that stops being produced is never removed: after the
    # fix that started dropping rolled-back games, both abandoned attempts
    # were still sitting in `games` from the previous run, and only the
    # box-score check noticed. Clearing first makes a re-run mean what it
    # says. `ability_casts` is left alone here -- it clears and rewrites
    # itself in step 2, and is stale in between if this script is run alone.
    con.execute("DELETE FROM rounds")
    con.execute("DELETE FROM games")

    total_rounds = 0
    total_problems: list[str] = []
    all_anomalies: list[str] = []
    for series_id, info in sorted(series_index.items()):
        feed_path = data_dir / "val" / f"events_{series_id}_grid.jsonl.zst"
        if not feed_path.exists():
            total_problems.append(f"series {series_id}: feed file missing")
            continue

        games, rounds, anomalies = extract_games_and_rounds(feed_path, all_focus_ids)
        all_anomalies.extend(anomalies)
        rounds_by_game: dict[str, list] = {}
        for r in rounds:
            rounds_by_game.setdefault(r.game_id, []).append(r)

        total_problems.extend(_verify_against_csv(series_id, info["games"], rounds_by_game))

        write_games(con, games)
        write_rounds(con, rounds)
        total_rounds += len(rounds)

    print(f"Wrote {total_rounds} rounds across {len(series_index)} series to {db_path}")
    if all_anomalies:
        print(f"\n{len(all_anomalies)} rounds excluded as zero-play anomalies:")
        for a in all_anomalies:
            print(" -", a)
    if total_problems:
        print(f"\n{len(total_problems)} verification problems against meta/games.csv:")
        for p in total_problems:
            print(" -", p)
        return 1
    print("All per-game round counts match meta/games.csv exactly. No ABSTAIN here needed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
