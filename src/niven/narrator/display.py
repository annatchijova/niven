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


def p_value_annotations(verdict: dict) -> dict[str, str]:
    """zone -> decimal reading of that zone's fisher_p_value, where present."""
    annotations = {}
    for zone, finding in verdict.get("zones", {}).items():
        pair = finding.get("fisher_p_value")
        if pair is not None:
            annotations[zone] = decimal_reading(pair[0], pair[1])
    return annotations
