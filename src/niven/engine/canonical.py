"""Canonical encoding and sealing for NIVEN verdicts.

`json.dumps(obj, sort_keys=True)` is not a canonical encoder: it does not
distinguish `1` from `"1"` from `1.0` from `True` (`True == 1` in Python, and
`bool` is a subclass of `int`, so a naive encoder serializes both as `1`).
This module tags every value's type explicitly before hashing, so two
verdicts with different types but equal-looking values never collide, and
checks `bool` before `int` for exactly that reason.

No `float` is accepted anywhere in a sealed payload -- only `int`, `str`,
`bool`, `None`, `fractions.Fraction`, lists, and dicts with string keys. A
`Fraction` is encoded as its exact numerator/denominator pair, never as a
decimal approximation.

The float boundary is explicit. Provider data legitimately arrives as
floats (`plant_x`, `plant_y`, Operator positions): those are geometric
observations, allowed only upstream of classification. Engines must turn
them into discrete values (a zone label, a bool, an int count, a Fraction)
before building a verdict:

    provider float  -> allowed as a geometric observation
        | classification (e.g. `niven.engine.zones.zone_for`)
    sealed verdict  -> float forbidden, at any nesting depth

This module is the enforcement point: a raw coordinate that leaks into a
verdict -- top-level or nested in a dict/list/tuple, including a `float`
subclass -- raises `NonCanonicalValueError` at `seal()` time instead of
being hashed. It cannot see a float already formatted into a `str` (e.g.
inside a reason sentence); that stays the engine's responsibility.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from typing import Any

CANONICALIZE_VERSION = 1


class NonCanonicalValueError(TypeError):
    """Raised when a value can't be canonically encoded (e.g. a bare `float`)."""


def _canonicalize(value: Any) -> Any:
    if value is None:
        return {"t": "null", "v": None}
    if isinstance(value, bool):  # must come before `int`: bool is an int subclass
        return {"t": "bool", "v": value}
    if isinstance(value, int):
        return {"t": "int", "v": str(value)}
    if isinstance(value, Fraction):
        return {"t": "fraction", "v": [str(value.numerator), str(value.denominator)]}
    if isinstance(value, str):
        return {"t": "str", "v": value}
    if isinstance(value, float):
        raise NonCanonicalValueError(
            f"bare float {value!r} is not allowed in a sealed payload; use Fraction or int"
        )
    if isinstance(value, (list, tuple)):
        return {"t": "list", "v": [_canonicalize(item) for item in value]}
    if isinstance(value, dict):
        if not all(isinstance(k, str) for k in value):
            raise NonCanonicalValueError(f"dict keys must be str, got {list(value.keys())!r}")
        return {
            "t": "dict",
            "v": {k: _canonicalize(v) for k, v in sorted(value.items())},
        }
    raise NonCanonicalValueError(f"unsupported type for canonical encoding: {type(value)!r}")


def canonical_bytes(payload: dict[str, Any]) -> bytes:
    """Encode a payload into deterministic, type-tagged, versioned JSON bytes."""
    tagged = _canonicalize(payload)
    envelope = {"canonicalize_version": CANONICALIZE_VERSION, "payload": tagged}
    return json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("utf-8")


def seal(payload: dict[str, Any]) -> dict[str, str]:
    """Hash a payload's canonical bytes with SHA-256.

    Returns a small dict with the digest and the canonicalizer version, meant
    to be stored *beside* the payload (verdict), never merged into it -- the
    seal has to be computed from the payload as it existed, not from a
    structure that already contains its own hash.
    """
    digest = hashlib.sha256(canonical_bytes(payload)).hexdigest()
    return {"sha256": digest, "canonicalize_version": str(CANONICALIZE_VERSION)}
