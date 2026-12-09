"""Cosmetic, non-sealed decimal readings of a verdict's exact fractions.

A verdict's `fisher_p_value` is an exact `Fraction`, stored as a
[numerator, denominator] string pair precisely so nothing is lost or
rounded in what gets sealed (CLAUDE.md §5.2: no float in the decision
path). But "p=15148775776/8639006660107" is not something a coach reads at
a glance, and asking an LLM to do that division itself risks it getting a
different answer from a different backend -- which would be a wording
difference bleeding into a *number* difference, exactly what the narrator
is not supposed to be able to do.

This module is the one place a `float` is allowed to exist: a display-only
rounding, computed once, handed to every backend identically, and never fed
back into `niven.engine.canonical.seal`.
"""

from __future__ import annotations

from fractions import Fraction


def decimal_reading(numerator: str, denominator: str, digits: int = 4) -> str:
    """Round an exact [numerator, denominator] pair to a display decimal."""
    value = Fraction(int(numerator), int(denominator))
    return f"{float(value):.{digits}f}"


_GROUPED_FIELDS = (
    ("zones", "fisher_p_value"),  # niven.engine.site_concession
    ("games", "p_value"),  # niven.engine.zone_repetition
)


def p_value_annotations(verdict: dict) -> dict[str, str]:
    """group key (zone name, or game id) -> decimal reading of its exact p-value.

    Different hypothesis engines group their per-unit findings under
    different keys ("zones" for site_concession, "games" for
    zone_repetition) and name the field itself differently
    ("fisher_p_value" vs "p_value") -- both are walked here so the narrator
    doesn't need one annotation function per question type.
    """
    annotations: dict[str, str] = {}
    for group_key, field_name in _GROUPED_FIELDS:
        for unit_id, finding in verdict.get(group_key, {}).items():
            pair = finding.get(field_name)
            if pair is not None:
                annotations[unit_id] = decimal_reading(pair[0], pair[1])
    return annotations
