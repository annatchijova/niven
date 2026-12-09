from fractions import Fraction

from niven.engine.zone_repetition import (
    clustering_p_value,
    count_runs,
    distinct_permutations,
)


def test_count_runs_on_known_sequences():
    assert count_runs(()) == 0
    assert count_runs(("a",)) == 1
    assert count_runs(("a", "a", "a")) == 1
    assert count_runs(("a", "b", "a", "b")) == 4
    assert count_runs(("a", "a", "b", "b")) == 2


def test_distinct_permutations_count_matches_the_multinomial_coefficient():
    # C(6; 3,2,1) = 6! / (3! 2! 1!) = 60
    seq = ("x", "x", "x", "y", "y", "z")
    perms = list(distinct_permutations(seq))
    assert len(perms) == 60
    assert len(set(perms)) == 60  # every one actually distinct, no repeats yielded


def test_clustering_p_value_matches_hand_computed_value():
    # Verified by hand: of the 6 distinct arrangements of AABB, exactly 2
    # (AABB, BBAA) achieve the minimum run count of 2.
    assert clustering_p_value(("A", "A", "B", "B")) == Fraction(1, 3)


def test_clustering_p_value_is_small_for_a_single_long_streak():
    # One long streak at the end is about as clustered as a sequence this
    # length can get.
    seq = ("north", "north", "mid", "north", "north") + ("south",) * 6
    p = clustering_p_value(seq)
    assert p is not None
    assert p < Fraction(1, 20)


def test_clustering_p_value_is_none_past_the_enumeration_guard():
    from niven.engine import zone_repetition

    big_seq = tuple(["a"] * 10 + ["b"] * 10)  # C(20;10,10) = 184,756 < guard, still exact
    assert clustering_p_value(big_seq) is not None

    old_guard = zone_repetition.MAX_ARRANGEMENTS
    try:
        zone_repetition.MAX_ARRANGEMENTS = 100  # force the guard to trip
        assert clustering_p_value(big_seq) is None
    finally:
        zone_repetition.MAX_ARRANGEMENTS = old_guard
