"""The full sweep each engine runs, collected so it can be corrected as one family.

`niven.engine.family` knows how to correct a family; this module knows what
each engine's family *is*. Keeping them apart matters because the second
question is empirical and the first is not: Holm-Bonferroni is the same
arithmetic whatever you feed it, while "which comparisons did this project
actually run" is a fact about this codebase that changes every time a map or
a team is added.

Both `scripts/run_family_correction.py` and `scripts/check_demo_figures.py`
read their families from here, so the figure published on the demo page and
the figure printed by the diagnostic cannot drift apart -- the demo claiming
a threshold the diagnostic no longer computes is exactly the failure this
module exists to make impossible.

`detection_horizon` has no entry and needs none: it emits no p-value of its
own, only the position in a team's own match history where another engine's
test first fires. It inherits whichever status that engine's result has.
"""

from __future__ import annotations

from fractions import Fraction

import duckdb

from niven.engine import site_concession, utility, zone_repetition
from niven.engine.family import distinct_comparisons
from niven.engine.zones import supported_maps

TRACKED_TEAMS = ("Cloud9", "Cloud9 GC", "Leviatan")

# label -> exact p-value, and label -> whether the engine itself called it a finding.
Family = tuple[dict[str, Fraction], dict[str, bool]]


def utility_family(con: duckdb.DuckDBPyConnection) -> Family:
    """Every distinct utility comparison, over every team, side and map.

    Pooled over abilities, which is the question the sweep actually asks. A
    single ability-filtered test (`utility.evaluate(..., ability=...)`) is a
    different question and not a member of this family -- see
    `ability_filtered_is_outside_this_family` in the demo checker for why
    that distinction is load-bearing rather than convenient.
    """
    tests: dict[str, Fraction] = {}
    reported: dict[str, bool] = {}
    for map_name in supported_maps():
        for team in TRACKED_TEAMS:
            for side in ("attacker", "defender"):
                verdict = utility.evaluate(con, team, side, map_name)
                for zone, p_value in distinct_comparisons(verdict["zones"]).items():
                    label = f"{map_name}/{team}/{side}/{zone}"
                    tests[label] = p_value
                    # Per zone, not per invocation: on a three-cluster map one
                    # zone can be a finding while the other two abstain.
                    reported[label] = verdict["zones"][zone]["verdict"] != "ABSTAIN"
    return tests, reported


def site_concession_family(con: duckdb.DuckDBPyConnection) -> Family:
    tests: dict[str, Fraction] = {}
    reported: dict[str, bool] = {}
    for map_name in supported_maps():
        for team in TRACKED_TEAMS:
            verdict = site_concession.evaluate(con, team, map_name)
            for zone, p_value in distinct_comparisons(verdict["zones"]).items():
                label = f"{map_name}/{team}/{zone}"
                tests[label] = p_value
                zone_payload = verdict["zones"][zone]
                reported[label] = (
                    zone_payload["h4_noise"] != "ABSTAIN"
                    or zone_payload.get("defended_longer_than_baseline") is not None
                )
    return tests, reported


def zone_repetition_family(con: duckdb.DuckDBPyConnection) -> Family:
    """Every per-game clustering test, across every team and map.

    `zone_repetition` already corrects for the games inside one (team, map)
    -- the 1/320 threshold behind this project's retracted finding. It does
    not correct across the (team, map) pairs themselves, which is the same
    gap the other two engines had.
    """
    tests: dict[str, Fraction] = {}
    reported: dict[str, bool] = {}
    for map_name in supported_maps():
        for team in TRACKED_TEAMS:
            verdict = zone_repetition.evaluate(con, team, map_name)
            for game_id, finding in verdict.get("games", {}).items():
                pair = finding.get("p_value")
                if pair is None:
                    continue  # too few plants for an exact test; never a comparison
                label = f"{map_name}/{team}/{game_id}"
                tests[label] = Fraction(int(pair[0]), int(pair[1]))
                reported[label] = finding.get("verdict") == "evidence_of_clustering"
    return tests, reported


FAMILIES = {
    "utility zone bias": utility_family,
    "site concession": site_concession_family,
    "zone repetition": zone_repetition_family,
}
