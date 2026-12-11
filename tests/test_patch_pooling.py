import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.check_patch_pooling import (
    exact_series_permutation_p_value,
    median_permutation_p_value,
    patch_period,
    time_check_status,
)


def test_patch_period_selects_only_the_compared_eras():
    assert patch_period("10.07") == "early"
    assert patch_period("13.02") == "late"
    assert patch_period("12.09") is None
    assert patch_period(None) is None


def test_row_permutation_is_reproducible_and_returns_a_probability():
    first = median_permutation_p_value([1, 2, 2], [4, 5, 6], seed=7, iterations=500)
    second = median_permutation_p_value([1, 2, 2], [4, 5, 6], seed=7, iterations=500)

    assert first == second
    assert 0 < first <= 1


def test_series_permutation_uses_the_exact_assignment_space():
    p_value = exact_series_permutation_p_value(
        {"early-1": [1, 1], "early-2": [2, 2]},
        {"late-1": [10, 10], "late-2": [11, 11]},
    )

    assert p_value == pytest.approx(1 / 3)


def test_small_series_group_is_warned_even_without_a_detected_shift():
    assert time_check_status(0.12, 0.13, 2, 4) == "WARN"
    assert time_check_status(0.26, 0.90, 14, 7) == "PASS"
    assert time_check_status(0.30, 0.04, 14, 7) == "FAIL"