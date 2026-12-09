"""Shared environment-variable conventions for the build scripts.

Both `scripts/build_rounds_db.py` and `scripts/build_ability_casts_db.py`
read the same two environment variables; this used to be copy-pasted in
each, which is exactly the kind of duplication that drifts quietly (one
script's check for "does this look like the GRID starter" and not the
other's, for instance).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


def stl_data_dir() -> Path:
    """`STL_DATA_DIR`, validated to actually look like the GRID starter clone."""
    raw = os.environ.get("STL_DATA_DIR")
    if not raw:
        print(
            "STL_DATA_DIR is not set. Point it at the GRID starter clone, e.g.\n"
            "  STL_DATA_DIR=/home/you/hackathon-data/stl-hackathon-2026-grid-starter"
            " python scripts/build_db.py",
            file=sys.stderr,
        )
        sys.exit(1)
    path = Path(raw)
    if not (path / "README.md").exists():
        print(f"{path} doesn't look like the GRID starter repo (no README.md).", file=sys.stderr)
        sys.exit(1)
    return path


def niven_db_path() -> Path:
    """`NIVEN_DB_PATH`, defaulting to `niven.duckdb` in the current directory."""
    return Path(os.environ.get("NIVEN_DB_PATH", "niven.duckdb"))
