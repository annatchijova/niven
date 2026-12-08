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


def test_key_order_does_not_affect_the_seal():
    a = seal({"x": 1, "y": 2})
    b = seal({"y": 2, "x": 1})
    assert a == b


def test_seal_is_deterministic_across_calls():
    payload = {"n": 3, "label": "south", "p": Fraction(17, 35)}
    assert seal(payload) == seal(payload)
