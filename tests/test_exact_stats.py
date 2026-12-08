from fractions import Fraction

from niven.engine.exact_stats import fisher_exact_two_sided


def test_matches_the_textbook_lady_tasting_tea_table():
    # R. A. Fisher's own example: a well-known, independently verifiable value.
    assert fisher_exact_two_sided(3, 1, 1, 3) == Fraction(17, 35)


def test_identical_rates_give_p_equal_to_one():
    assert fisher_exact_two_sided(5, 5, 5, 5) == Fraction(1)


def test_extreme_separation_gives_a_small_p_value():
    p = fisher_exact_two_sided(20, 0, 0, 20)
    assert p < Fraction(1, 1000)
