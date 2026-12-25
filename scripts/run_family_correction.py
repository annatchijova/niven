"""Apply the family-wide correction to a full engine sweep and print the result.

Read-only diagnostic over the local NIVEN DuckDB. It re-runs the utility and
site-concession engines across every tracked team and every supported map,
collects one entry per distinct comparison, and applies Holm-Bonferroni to
the whole family -- the correction the per-invocation thresholds inside each
engine do not provide.

Usage:
    python scripts/run_family_correction.py
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

import duckdb

from niven.data.paths import niven_db_path
from niven.engine import site_concession, utility
from niven.engine.canonical import seal
from niven.engine.family import distinct_comparisons, holm_bonferroni
from niven.engine.zones import supported_maps

TRACKED_TEAMS = ("Cloud9", "Cloud9 GC", "Leviatan")


def utility_family(con: duckdb.DuckDBPyConnection) -> tuple[dict[str, Fraction], dict[str, bool]]:
    """Every distinct utility comparison, plus which ones the engine called a finding."""
    tests: dict[str, Fraction] = {}
    engine_called_it = {}
    for map_name in supported_maps():
        for team in TRACKED_TEAMS:
            for side in ("attacker", "defender"):
                verdict = utility.evaluate(con, team, side, map_name)
                for zone, p_value in distinct_comparisons(verdict["zones"]).items():
                    label = f"{map_name}/{team}/{side}/{zone}"
                    tests[label] = p_value
                    # Per zone, not per invocation: on a three-cluster map one
                    # zone can be a finding while the other two abstain, and
                    # marking all three as reported would overstate the damage.
                    engine_called_it[label] = verdict["zones"][zone]["verdict"] != "ABSTAIN"
    return tests, engine_called_it


def site_concession_family(
    con: duckdb.DuckDBPyConnection,
) -> tuple[dict[str, Fraction], dict[str, bool]]:
    tests: dict[str, Fraction] = {}
    engine_called_it = {}
    for map_name in supported_maps():
        for team in TRACKED_TEAMS:
            verdict = site_concession.evaluate(con, team, map_name)
            for zone, p_value in distinct_comparisons(verdict["zones"]).items():
                label = f"{map_name}/{team}/{zone}"
                tests[label] = p_value
                zone_payload = verdict["zones"][zone]
                engine_called_it[label] = (
                    zone_payload["h4_noise"] != "ABSTAIN"
                    or zone_payload.get("defended_longer_than_baseline") is not None
                )
    return tests, engine_called_it


def _report(name: str, tests: dict[str, Fraction], engine_called_it: dict[str, bool]) -> None:
    corrected = holm_bonferroni(tests)
    print(f"\n=== {name} ===")
    print(f"  family size: {corrected['family_size']} distinct comparisons")
    print(f"  survive the family-wide correction: {corrected['n_survived']}")
    print(f"  seal: {seal(corrected)['sha256'][:16]}...")

    disagreements = [
        (label, result)
        for label, result in corrected["tests"].items()
        if engine_called_it[label] and not result["survives_family_correction"]
    ]
    if not disagreements:
        print("  no result the engine reported fails the family correction")
        return
    print(f"  reported by the engine but NOT surviving the family correction ({len(disagreements)}):")
    for label, result in sorted(
        disagreements, key=lambda item: Fraction(int(item[1]["p_value"][0]), int(item[1]["p_value"][1]))
    ):
        p_value = Fraction(int(result["p_value"][0]), int(result["p_value"][1]))
        threshold = Fraction(int(result["holm_threshold"][0]), int(result["holm_threshold"][1]))
        print(f"    {label:40s} p={float(p_value):.3e}  threshold={float(threshold):.3e}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=niven_db_path())
    args = parser.parse_args()

    con = duckdb.connect(str(args.database), read_only=True)
    try:
        print(f"Database: {args.database} (read-only)")
        _report("utility zone bias", *utility_family(con))
        _report("site concession", *site_concession_family(con))
    finally:
        con.close()

    print(
        "\nA result that fails here is not disproved -- it is a result this project "
        "cannot claim\nat alpha=0.05 given how many comparisons it ran."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
