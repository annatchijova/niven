from fractions import Fraction

import pytest

from niven.engine.canonical import seal
from niven.engine.family import DEFAULT_ALPHA, distinct_comparisons, holm_bonferroni


def test_two_cluster_zones_sharing_one_p_value_count_as_one_comparison():
    """A 2x2 Fisher test is symmetric, so both zones carry the identical p.

    Counting them twice would inflate the family with a duplicate and make
    the correction harsher than the evidence warrants.
    """
    zones = {
        "east": {"p_value": ["1", "100"]},
        "west": {"p_value": ["1", "100"]},
    }

    assert distinct_comparisons(zones) == {"east": Fraction(1, 100)}


def test_three_cluster_zones_with_distinct_p_values_count_separately():
    zones = {
        "south": {"p_value": ["1", "100"]},
        "mid": {"p_value": ["1", "50"]},
        "north": {"p_value": ["1", "100"]},  # ties with south -- one comparison
    }

    assert distinct_comparisons(zones) == {
        "mid": Fraction(1, 50),
        "north": Fraction(1, 100),  # "north" sorts before "south"
    }


def test_zones_below_the_sample_floor_are_not_comparisons():
    zones = {"east": {"p_value": None}, "west": {}}

    assert distinct_comparisons(zones) == {}


def test_site_concession_payloads_use_their_own_p_value_key():
    zones = {"mid": {"fisher_p_value": ["3", "4"]}}

    assert distinct_comparisons(zones) == {"mid": Fraction(3, 4)}


def test_holm_steps_down_and_stops_at_the_first_failure():
    tests = {
        "a": Fraction(1, 1000),  # 0.001  vs 0.05/3 = 0.0167 -> survives
        "b": Fraction(3, 100),  # 0.03   vs 0.05/2 = 0.025  -> fails, stops here
        "c": Fraction(4, 100),  # 0.04   vs 0.05/1 = 0.05   -> retained anyway
    }

    result = holm_bonferroni(tests)

    assert result["family_size"] == 3
    assert result["tests"]["a"]["survives_family_correction"] is True
    assert result["tests"]["b"]["survives_family_correction"] is False
    # c would clear its own threshold, but Holm stops at the first failure --
    # continuing would be per-test Bonferroni, not family-wise control.
    assert result["tests"]["c"]["survives_family_correction"] is False
    assert result["n_survived"] == 1


def test_a_lone_test_is_judged_against_alpha_itself():
    result = holm_bonferroni({"only": Fraction(4, 100)})

    assert result["tests"]["only"]["holm_threshold"] == ["1", "20"]
    assert result["tests"]["only"]["survives_family_correction"] is True


def test_holm_is_never_harsher_than_plain_bonferroni():
    tests = {f"t{i}": Fraction(i + 1, 10_000) for i in range(20)}

    holm = holm_bonferroni(tests)
    bonferroni_threshold = DEFAULT_ALPHA / len(tests)

    for label, p_value in tests.items():
        if p_value <= bonferroni_threshold:
            assert holm["tests"][label]["survives_family_correction"] is True


def test_ties_order_deterministically_so_the_payload_seals_reproducibly():
    tied = {"zebra": Fraction(1, 100), "alpha": Fraction(1, 100), "mid": Fraction(1, 100)}
    reordered = {"mid": Fraction(1, 100), "zebra": Fraction(1, 100), "alpha": Fraction(1, 100)}

    assert seal(holm_bonferroni(tied)) == seal(holm_bonferroni(reordered))
    assert holm_bonferroni(tied)["tests"]["alpha"]["rank"] == 1


def test_an_empty_family_is_not_an_error():
    result = holm_bonferroni({})

    assert result["family_size"] == 0
    assert result["n_survived"] == 0
    assert seal(result) == seal(result)


def test_a_float_p_value_is_rejected_rather_than_silently_converted():
    with pytest.raises(TypeError):
        holm_bonferroni({"a": 0.01})


@pytest.mark.parametrize("bad", [Fraction(-1, 100), Fraction(101, 100)])
def test_a_p_value_outside_the_unit_interval_is_rejected(bad):
    with pytest.raises(ValueError):
        holm_bonferroni({"a": bad})


@pytest.mark.parametrize("bad", [Fraction(0), Fraction(1), Fraction(2)])
def test_an_alpha_outside_the_open_unit_interval_is_rejected(bad):
    with pytest.raises(ValueError):
        holm_bonferroni({"a": Fraction(1, 100)}, alpha=bad)


def test_the_corrected_payload_contains_no_float_and_seals():
    result = holm_bonferroni({"a": Fraction(1, 1000), "b": Fraction(1, 2)})

    assert seal(result) == seal(result)
