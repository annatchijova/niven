from fractions import Fraction

import pytest

from niven.engine.canonical import NonCanonicalValueError, canonical_bytes, seal


def test_bool_and_int_do_not_collide():
    """True == 1 in Python; the canonical encoding must not conflate them."""
    assert canonical_bytes({"v": True}) != canonical_bytes({"v": 1})


def test_str_and_int_do_not_collide():
    assert canonical_bytes({"v": "1"}) != canonical_bytes({"v": 1})


def test_fraction_is_encoded_exactly():
    payload = {"p": Fraction(1, 3)}
    encoded = canonical_bytes(payload)
    assert b'"1"' in encoded and b'"3"' in encoded


def test_bare_float_is_rejected():
    with pytest.raises(NonCanonicalValueError):
        canonical_bytes({"v": 1.5})


@pytest.mark.parametrize(
    "payload",
    [
        {"nested": {"value": 1.5}},
        {"nested": [1.5]},
        {"nested": (1.5,)},
    ],
)
def test_nested_floats_are_rejected(payload):
    with pytest.raises(NonCanonicalValueError, match="bare float"):
        canonical_bytes(payload)


def test_float_subclass_is_rejected():
    class Coordinate(float):
        pass

    with pytest.raises(NonCanonicalValueError, match="bare float"):
        canonical_bytes({"v": Coordinate(1.5)})


def test_canonical_bytes_match_the_versioned_golden():
    assert canonical_bytes({"a": 1, "b": True}) == (
        b'{"canonicalize_version":1,"payload":{"t":"dict","v":'
        b'{"a":{"t":"int","v":"1"},"b":{"t":"bool","v":true}}}}'
    )


def test_key_order_does_not_affect_the_seal():
    a = seal({"x": 1, "y": 2})
    b = seal({"y": 2, "x": 1})
    assert a == b


def test_seal_is_deterministic_across_calls():
    payload = {"n": 3, "label": "south", "p": Fraction(17, 35)}
    assert seal(payload) == seal(payload)
