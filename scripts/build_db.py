"""Build the whole local DuckDB cache in one command: rounds, then ability casts.

The second step depends on the first (it joins ability casts to the
`rounds`/`games` tables), but doesn't need the first to be *clean* --
today's two known-limitation round-count mismatches (see
`build_rounds_db`'s module docstring) are both on non-Lotus, non-Haven
maps and don't stop ability-cast matching from working correctly on the
maps this project actually tests. So this script always runs both steps
and reports both results, rather than treating step 1's exit code as a
reason to abort step 2.

Usage:
    STL_DATA_DIR=/path/to/stl-hackathon-2026-grid-starter python scripts/build_db.py
"""

from __future__ import annotations

import sys

import build_ability_casts_db
import build_rounds_db


def main() -> int:
    print("=== Step 1/2: rounds and games ===")
    rounds_status = build_rounds_db.main()

    print("\n=== Step 2/2: ability casts ===")
    casts_status = build_ability_casts_db.main()

    if rounds_status != 0:
        print(
            "\nStep 1 reported verification problems (see above) -- expected for the two "
            "known-limitation games, a regression otherwise. Step 2 still ran: it only needs "
            "the tables to exist, not to be perfectly clean.",
            file=sys.stderr,
        )
    return rounds_status or casts_status


if __name__ == "__main__":
    sys.exit(main())
