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
    """Round an exact [numerator, denominator] pair to a display decimal.

    Below the resolution of `digits` the reading switches to scientific
    notation instead of flattening to "0.0000". That matters now that the
    strongest results in this dataset sit at 1e-06 and 1e-12: rendering them
    as 0.0000 reads as *exactly zero*, which is both wrong and the kind of
    wrong a coach would repeat out loud. A nonzero p-value must never be
    displayed as zero.
    """
    value = Fraction(int(numerator), int(denominator))
    if value != 0 and abs(value) < Fraction(1, 10**digits):
        return f"{float(value):.{digits}e}"
    return f"{float(value):.{digits}f}"


# Any field whose name is one of these, holding a [numerator, denominator]
# pair, is a p-value worth a display decimal -- whatever engine produced it
# and whatever it is grouped under.
_P_VALUE_FIELDS = frozenset({"p_value", "fisher_p_value"})


def _is_fraction_pair(value: object) -> bool:
    return (
        isinstance(value, (list, tuple))
        and len(value) == 2
        and all(isinstance(part, str) and part.lstrip("-").isdigit() for part in value)
    )


def _walk(node: object, unit_id: str, found: list[tuple[str, list[str]]]) -> None:
    """Collect every (unit id, fraction pair) a verdict carries, at any depth."""
    if isinstance(node, dict):
        for key in sorted(node):
            value = node[key]
            if key in _P_VALUE_FIELDS and _is_fraction_pair(value):
                found.append((unit_id, list(value)))
            else:
                # A dict's own key names whatever is inside it, so a pair found
                # under `zones -> east -> p_value` is labelled "east".
                _walk(value, key, found)
    elif isinstance(node, (list, tuple)):
        for item in node:
            _walk(item, unit_id, found)


def p_value_annotations(verdict: dict) -> dict[str, str]:
    """unit id (zone name, game id, ...) -> decimal reading of its exact p-value.

    This walks the whole payload rather than matching a list of known
    (group, field) pairs, and that is a deliberate correction: the previous
    allowlist knew `("zones", "fisher_p_value")` for `site_concession` and
    `("games", "p_value")` for `zone_repetition`, and therefore silently
    matched *nothing* for `utility`, which groups under "zones" but names the
    field "p_value". A whole engine's p-values got no decimal reading, while
    the prompt went on instructing the model to use a decimal block that was
    not there -- so a live model divided a hundred-digit fraction by hand and
    reported p=0.194 for a figure whose real value is 1.196e-06. Confirmed
    against a hosted model, not hypothesised.

    An allowlist fails closed-looking and open-acting: it degrades silently
    and the caller cannot tell an engine with no p-values from an engine whose
    shape it does not recognise. Walking every field removes the class, so a
    future engine with a third shape is annotated without anyone remembering
    to register it.
    """
    found: list[tuple[str, list[str]]] = []
    _walk(verdict, "p_value", found)

    # A unit id appearing twice would silently drop one reading, so disambiguate
    # rather than overwrite. Deterministic: `_walk` visits keys in sorted order.
    seen: dict[str, int] = {}
    annotations: dict[str, str] = {}
    for unit_id, pair in found:
        seen[unit_id] = seen.get(unit_id, 0) + 1
        label = unit_id if seen[unit_id] == 1 else f"{unit_id} ({seen[unit_id]})"
        annotations[label] = decimal_reading(pair[0], pair[1])
    return annotations
