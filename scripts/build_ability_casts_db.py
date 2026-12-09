"""Populate the ability_casts table: utility casts for Cloud9/Cloud9 GC/Leviatan.

Scans every series that has a game on any map `niven.engine.zones` has
derived zone boundaries for (today: Lotus, Haven) -- `extract_casts_for_series`
itself skips any round whose map isn't supported, so this script doesn't
need to filter per map; it just needs to know which series are worth
opening at all.

Requires `rounds`/`games` to already be built (run `build_rounds_db.py`
first) -- round matching is a SQL join against the existing `rounds`
table, not reimplemented here.

Usage:
    STL_DATA_DIR=/path/to/stl-hackathon-2026-grid-starter python scripts/build_ability_casts_db.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from niven.data.ability_casts import extract_casts_for_series, load_roster
from niven.data.duckstore import open_store, write_ability_casts
from niven.engine.zones import supported_maps


def _data_dir() -> Path:
    raw = os.environ.get("STL_DATA_DIR")
    if not raw:
        print("STL_DATA_DIR is not set.", file=sys.stderr)
        sys.exit(1)
    return Path(raw)


def main() -> None:
    data_dir = _data_dir()
    db_path = Path(os.environ.get("NIVEN_DB_PATH", "niven.duckdb"))
    con = open_store(db_path)

    maps = supported_maps()
    placeholders = ", ".join("?" for _ in maps)
    series_ids = [
        row[0]
        for row in con.execute(
            f"SELECT DISTINCT series_id FROM games WHERE map_name IN ({placeholders})", maps
        ).fetchall()
    ]
    print(f"{len(series_ids)} series to scan for ability casts, across maps {maps}.")

    con.execute("DELETE FROM ability_casts")  # idempotent re-run, not an accumulating append

    roster = load_roster(data_dir)
    total = 0
    for series_id in sorted(series_ids):
        casts = extract_casts_for_series(con, data_dir, series_id, roster)
        write_ability_casts(con, casts)
        total += len(casts)

    print(f"Wrote {total} ability casts across {len(series_ids)} series to {db_path}")


if __name__ == "__main__":
    main()
