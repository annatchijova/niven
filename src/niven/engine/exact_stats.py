"""Exact (not asymptotic) statistics for small, discrete samples.

Round counts per zone/economy cell are in the tens, not thousands (see the
level-1 scope decision: only Lotus has enough volume, and even there the
cells are small). A hypergeometric probability over integer counts is
already an exact rational number -- computing it with `math.comb` and
`Fraction` costs nothing extra at this scale and keeps the whole decision
path free of `float`, as the project's determinism rule requires. No
`scipy` dependency: brute-force exact combinatorics over a few dozen rounds
is cheap in any language, which is the whole reason this project didn't
reach for R's more specialized exact-test packages either (see the
language-selection decision in session notes).
"""

from __future__ import annotations

from fractions import Fraction
from math import comb


def hypergeometric_pmf(k: int, good: int, bad: int, draws: int) -> Fraction:
    """P(exactly k successes) drawing `draws` items from `good`+`bad`, no replacement."""
    total = good + bad
    denom = comb(total, draws)
    if denom == 0:
        return Fraction(0)
    return Fraction(comb(good, k) * comb(bad, draws - k), denom)


def fisher_exact_two_sided(a: int, b: int, c: int, d: int) -> Fraction:
    """Two-sided Fisher exact test p-value for a 2x2 table, as an exact Fraction.

        |        | event | no event |
        | zone Z |   a   |    b     |
        | other  |   c   |    d     |

    Sums the probability of every table with the same margins that is at
    least as extreme as the observed one (probability <= observed
    probability), which is the standard definition of the two-sided exact
    p-value.
    """
    row1 = a + b
    row2 = c + d
    col1 = a + c
    draws = row1
    good = col1
    bad = row1 + row2 - col1

    observed = hypergeometric_pmf(a, good, bad, draws)
    k_min = max(0, draws - bad)
    k_max = min(draws, good)

    p_value = Fraction(0)
    for k in range(k_min, k_max + 1):
        p_k = hypergeometric_pmf(k, good, bad, draws)
        if p_k <= observed:
            p_value += p_k
    return p_value
