"""Apply the family-wide correction to every engine sweep and print the result.

Read-only diagnostic over the local NIVEN DuckDB. Each engine corrects alpha
for the tests inside one invocation; this corrects across every comparison
the sweep actually ran, which is the family that applies when a set of swept
results is reported together.

The sweeps themselves live in `niven.engine.sweep`, shared with
`scripts/check_demo_figures.py`, so the published page and this diagnostic
cannot disagree about what survives.

Usage:
    python scripts/run_family_correction.py
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

import duckdb

from niven.data.paths import niven_db_path
from niven.engine.canonical import seal
from niven.engine.family import holm_bonferroni
from niven.engine.sweep import FAMILIES


def _as_fraction(pair: list[str]) -> Fraction:
    return Fraction(int(pair[0]), int(pair[1]))


def _report(name: str, tests: dict[str, Fraction], reported: dict[str, bool]) -> None:
    corrected = holm_bonferroni(tests)
    print(f"\n=== {name} ===")
    print(f"  family size: {corrected['family_size']} distinct comparisons")
    print(f"  survive the family-wide correction: {corrected['n_survived']}")
    print(f"  seal: {seal(corrected)['sha256'][:16]}...")

    disagreements = [
        (label, result)
        for label, result in corrected["tests"].items()
        if reported[label] and not result["survives_family_correction"]
    ]
    if not disagreements:
        print("  no result the engine reported fails the family correction")
        return
    print(
        f"  reported by the engine but NOT surviving the family correction "
        f"({len(disagreements)}):"
    )
    for label, result in sorted(disagreements, key=lambda item: _as_fraction(item[1]["p_value"])):
        p_value = _as_fraction(result["p_value"])
        threshold = _as_fraction(result["holm_threshold"])
        print(f"    {label:40s} p={float(p_value):.3e}  threshold={float(threshold):.3e}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=niven_db_path())
    args = parser.parse_args()

    con = duckdb.connect(str(args.database), read_only=True)
    try:
        print(f"Database: {args.database} (read-only)")
        for name, build_family in FAMILIES.items():
            _report(name, *build_family(con))
    finally:
        con.close()

    print(
        "\ndetection_horizon has no family of its own: it emits no p-value, only the "
        "position\nin a team's own match history where another engine's test first "
        "fires. It inherits\nwhichever status that engine's result has here."
    )
    print(
        "\nA result that fails here is not disproved -- it is a result this project "
        "cannot claim\nat alpha=0.05 given how many comparisons it ran."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
