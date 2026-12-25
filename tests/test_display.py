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


def test_a_nonzero_p_value_is_never_displayed_as_zero():
    """1.196e-06 rendered at four fixed digits is "0.0000", which reads as exact zero.

    Both real figures here come from this project's own utility sweep on
    Haven, where the strongest effects sit far below the resolution of a
    fixed four-digit reading.
    """
    assert decimal_reading("1196", "1000000000") == "1.1960e-06"
    assert float(decimal_reading("2063", "1000000000000")) > 0

    # At or above the resolution, the fixed reading is kept -- a coach reads
    # "0.0086" more easily than "8.5900e-03".
    assert decimal_reading("86", "10000") == "0.0086"
    assert decimal_reading("1", "10000") == "0.0001"


def test_an_exact_zero_p_value_still_reads_as_zero():
    assert decimal_reading("0", "7") == "0.0000"


def test_annotations_cover_every_engine_shape_not_a_registered_list():
    """A whitelist of (group, field) pairs silently missed the utility engine.

    `utility` groups under "zones" like `site_concession` but names the field
    "p_value" like `zone_repetition`, matching neither registered pair -- so a
    whole engine's p-values got no decimal reading while the prompt kept
    telling the model to use one.
    """
    utility_shaped = {"zones": {"east": {"p_value": ["1", "8"]}}}
    concession_shaped = {"zones": {"mid": {"fisher_p_value": ["1", "4"]}}}
    repetition_shaped = {"games": {"g1": {"p_value": ["1", "2"]}}}
    top_level = {"question": "operator_pooled_buy_rate", "p_value": ["1", "5"]}

    assert p_value_annotations(utility_shaped) == {"east": "0.1250"}
    assert p_value_annotations(concession_shaped) == {"mid": "0.2500"}
    assert p_value_annotations(repetition_shaped) == {"g1": "0.5000"}
    assert p_value_annotations(top_level) == {"p_value": "0.2000"}


def test_a_repeated_unit_id_is_disambiguated_rather_than_overwritten():
    verdict = {
        "zones": {"east": {"p_value": ["1", "4"]}},
        "games": {"east": {"p_value": ["1", "2"]}},
    }

    annotations = p_value_annotations(verdict)

    assert len(annotations) == 2
    assert set(annotations.values()) == {"0.2500", "0.5000"}
