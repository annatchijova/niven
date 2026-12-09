from fractions import Fraction

from niven.narrator.display import decimal_reading, p_value_annotations


def test_decimal_reading_matches_the_exact_fraction():
    value = Fraction(17, 35)
    reading = decimal_reading(str(value.numerator), str(value.denominator))
    assert reading == f"{float(value):.4f}"
    assert reading == "0.4857"


def test_decimal_reading_never_raises_on_huge_integers():
    # The real shape this exists for: exact hypergeometric fractions with
    # astronomically large numerators/denominators, which a naive decimal
    # conversion in some languages could choke on.
    reading = decimal_reading("15148775776", "8639006660107")
    assert reading == "0.0018"


def test_p_value_annotations_only_covers_zones_that_have_a_p_value():
    verdict = {
        "zones": {
            "mid": {"fisher_p_value": ["1", "4"]},
            "tiny": {"n_rounds": 2},  # below MIN_ZONE_SAMPLE, no fisher_p_value key
        }
    }
    annotations = p_value_annotations(verdict)
    assert annotations == {"mid": "0.2500"}
