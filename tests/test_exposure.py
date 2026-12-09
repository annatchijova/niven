from fractions import Fraction

from niven.engine.exposure import _utility_fires
from niven.engine.site_concession import SIGNIFICANT_P


def test_utility_fires_respects_the_outer_prefix_correction():
    # p=0.03 clears the nominal alpha=0.05, and even a 1-zone inner
    # correction, but not 0.05 / (1 * 20 outer prefixes) = 0.0025.
    verdict = {
        "n_zones_tested": 1,
        "zones": {
            "mid": {"p_value": ["3", "100"], "verdict": "favored_vs_field"},
        },
    }
    assert Fraction(3, 100) > SIGNIFICANT_P / 20
    assert _utility_fires(verdict, extra_divisor=20) == []
    assert _utility_fires(verdict, extra_divisor=1) == ["mid"]


def test_utility_fires_ignores_abstained_zones():
    verdict = {
        "n_zones_tested": 1,
        "zones": {"mid": {"p_value": ["1", "1000"], "verdict": "ABSTAIN"}},
    }
    assert _utility_fires(verdict, extra_divisor=1) == []
