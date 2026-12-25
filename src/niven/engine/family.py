"""Family-wide multiple-comparisons correction across a whole engine sweep.

Each engine corrects alpha for the tests inside *one* invocation -- the
zones of one (team, side, map). That is the right correction for a coach
asking one question about one map before one match. It is not the right
correction for this project reporting every combination it swept, and the
difference is exactly the error behind `zone_repetition`'s retracted
finding: testing many things at a nominal alpha each means the chance that
*something* clears it by luck is far higher than alpha.

Going from three maps to twelve took the utility sweep past fifty
independent comparisons. At that size the per-invocation threshold (0.025)
and the family-wide one (about 0.0009) disagree about a third of the
reported hits, so which one a claim was measured against has to be stated,
not left for a reader to work out.

**The unit of correction is a distinct comparison, not a reported zone.**
On a two-cluster map, "zone A vs the rest" and "zone B vs the rest" are the
same 2x2 contingency table transposed, so an exact Fisher test returns the
*identical* p-value for both. Counting them as two tests would inflate the
family with a duplicate and make the correction harsher than the evidence
warrants. Callers pass one entry per distinct comparison;
`distinct_comparisons` does that deduplication for a zone payload.

Holm-Bonferroni rather than plain Bonferroni: it controls the same
family-wise error rate while being uniformly less conservative, so a real
effect is less likely to be discarded. On this dataset the two agree on
every verdict, which is worth knowing -- the conclusion does not depend on
the choice.

Every threshold is an exact `Fraction`, never a float, so a sweep verdict
seals and re-verifies like any other (`niven.engine.canonical`).
"""

from __future__ import annotations

from collections.abc import Mapping
from fractions import Fraction

DEFAULT_ALPHA = Fraction(1, 20)


def distinct_comparisons(zones: Mapping[str, Mapping]) -> dict[str, Fraction]:
    """Collapse a zone payload to one entry per distinct p-value.

    Keyed by the alphabetically first zone sharing that p-value, so the
    choice of representative is deterministic rather than dict-order
    dependent. Zones with no test (`p_value` absent or `None`) are dropped:
    a zone below the sample floor was never a comparison.
    """
    by_p: dict[Fraction, str] = {}
    for zone_name in sorted(zones):
        pair = zones[zone_name].get("p_value") or zones[zone_name].get("fisher_p_value")
        if pair is None:
            continue
        p_value = Fraction(int(pair[0]), int(pair[1]))
        if p_value not in by_p:
            by_p[p_value] = zone_name
    return {zone_name: p_value for p_value, zone_name in by_p.items()}


def holm_bonferroni(
    tests: Mapping[str, Fraction], alpha: Fraction = DEFAULT_ALPHA
) -> dict:
    """Holm-Bonferroni over a whole family of tests, as a sealable payload.

    `tests` maps a label (anything that identifies the comparison -- this
    project uses "map/team/side/zone") to its exact p-value. Labels are
    the caller's to make unique; two comparisons sharing a label would
    silently become one test.

    Returns the per-test threshold and whether it survived, plus the
    family size the correction was computed against, so a reader can
    re-derive every number. Ordering is by (p_value, label), which is a
    total order even when several tests tie on p -- without the label
    tiebreak the step-down sequence would depend on dict insertion order
    and the payload would not seal reproducibly.
    """
    if alpha <= 0 or alpha >= 1:
        raise ValueError(f"alpha must lie in (0, 1), got {alpha}")
    for label, p_value in tests.items():
        if not isinstance(p_value, Fraction):
            raise TypeError(f"p-value for {label!r} must be a Fraction, got {type(p_value)!r}")
        if not 0 <= p_value <= 1:
            raise ValueError(f"p-value for {label!r} is outside [0, 1]: {p_value}")

    ordered = sorted(tests.items(), key=lambda item: (item[1], item[0]))
    family_size = len(ordered)

    results: dict[str, dict] = {}
    still_rejecting = True
    for rank, (label, p_value) in enumerate(ordered):
        threshold = alpha / (family_size - rank)
        # Holm steps down: the first test that fails its threshold stops the
        # sequence, and every test after it is retained regardless of its own
        # p-value. Continuing past that point would not control the
        # family-wise error rate -- it would just be per-test Bonferroni with
        # extra steps.
        if still_rejecting and p_value <= threshold:
            survives = True
        else:
            still_rejecting = False
            survives = False
        results[label] = {
            "rank": rank + 1,
            "p_value": [str(p_value.numerator), str(p_value.denominator)],
            "holm_threshold": [str(threshold.numerator), str(threshold.denominator)],
            "survives_family_correction": survives,
        }

    return {
        "question": "family_wide_correction",
        "method": "holm_bonferroni",
        "alpha": [str(alpha.numerator), str(alpha.denominator)],
        "family_size": family_size,
        "n_survived": sum(r["survives_family_correction"] for r in results.values()),
        "tests": results,
        "unit_note": "one entry per distinct comparison, not per reported zone -- on a "
        "two-cluster map both zones share one 2x2 table and therefore one p-value, and "
        "counting it twice would inflate the family with a duplicate",
        "scope_note": "this corrects for every comparison the sweep ran, which is the right "
        "family for reporting a swept set of results together; a single pre-registered "
        "question about one map is correctly judged against that engine's own "
        "per-invocation threshold instead",
    }
