"""Regression tests for the multiple-comparisons bug this project's own session hit.

A real finding (Leviatan, series 2833563 vs VISA KRU Blaze, p=9/385~=0.023)
was first reported as significant, then shown not to survive correction
once the actual number of independent tests run (16 games, each at the
nominal alpha=0.05) was accounted for: 9/385 > 1/20/16. These tests pin
the corrected behavior down directly, without needing the real dataset.
"""

from fractions import Fraction

from niven.engine.exposure import _site_concession_fires
from niven.engine.site_concession import SIGNIFICANT_P
from niven.engine.zone_repetition import evaluate as zone_repetition_evaluate


def test_site_concession_bonferroni_blocks_a_borderline_zone():
    # p=9/385 ~= 0.0234 is the actual value from this project's real find
    # (Leviatan vs VISA KRU Blaze). It cleared the nominal alpha=0.05, and
    # even a 2-zone inner correction (0.025) -- but not the corrected
    # threshold a real detection_horizon run over 16 chronological looks
    # would actually apply (0.05 / (1 inner zone * 16 outer prefixes) =
    # 0.003125).
    verdict = {
        "n_zones_tested": 1,
        "zones": {
            "south": {
                "fisher_p_value": ["9", "385"],
                "h4_noise": "evidence_against",
                "defended_longer_than_baseline": None,
            }
        },
    }
    assert Fraction(9, 385) > SIGNIFICANT_P / 16  # fails once the real correction is applied
    assert _site_concession_fires(verdict, extra_divisor=16) == []


def test_site_concession_fires_survive_correction_when_truly_strong():
    verdict = {
        "n_zones_tested": 3,
        "zones": {
            "mid": {
                "fisher_p_value": ["1", "1000"],  # p=0.001, clears 0.05/3 easily
                "h4_noise": "ABSTAIN",
                "defended_longer_than_baseline": "mid resists longer than baseline",
            }
        },
    }
    assert _site_concession_fires(verdict, extra_divisor=1) == ["mid"]


def test_outer_prefix_correction_can_turn_an_inner_hit_into_a_non_hit():
    # Same p-value, same inner per-call correction (n_zones_tested=1 means
    # the inner threshold is the full nominal alpha) -- but looked at across
    # 20 chronological prefixes, 0.03 no longer clears 0.05/20=0.0025.
    verdict = {
        "n_zones_tested": 1,
        "zones": {
            "north": {
                "fisher_p_value": ["3", "100"],  # p=0.03
                "h4_noise": "evidence_against",
                "defended_longer_than_baseline": None,
            }
        },
    }
    assert _site_concession_fires(verdict, extra_divisor=1) == ["north"]
    assert _site_concession_fires(verdict, extra_divisor=20) == []


def test_zone_repetition_reports_its_own_correction_and_test_count():
    import duckdb

    from niven.data.duckstore import _SCHEMA, write_games, write_rounds
    from niven.data.rounds import GameInfo, RoundRecord

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(
        con,
        [
            GameInfo(
                series_id="s",
                game_id="g1",
                map_name="lotus",
                patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=0,
                bounds_min_y=-6000,
                bounds_max_x=12000,
                bounds_max_y=7000,
            )
        ],
    )
    base = "2026-01-01T00:{:02d}:00.000Z"
    rounds = []
    for n, zone_y in enumerate([-5000, -5000, 6000, 6000], start=1):
        rounds.append(
            RoundRecord(
                series_id="s",
                game_id="g1",
                round_number=n,
                round_segment_id=f"round-{n}",
                focus_team_id="T1",
                focus_team_name="TestTeam",
                focus_side="defender",
                focus_won=True,
                focus_win_type=None,
                focus_money=1000,
                focus_loadout_value=16000,
                focus_net_worth=17000,
                opponent_team_id="T2",
                opponent_team_name="Other",
                opponent_side="attacker",
                opponent_money=1000,
                opponent_loadout_value=18000,
                opponent_net_worth=19000,
                focus_operator_holder_id=None,
                focus_operator_x=None,
                focus_operator_y=None,
                plant_player_id="p1",
                plant_x=7000.0,
                plant_y=zone_y,
                plant_occurred_at=base.format(2 * n),
                live_start_at=base.format(2 * n - 1),
                round_end_occurred_at=base.format(2 * n + 1),
            )
        )
    write_rounds(con, rounds)

    verdict = zone_repetition_evaluate(con, "TestTeam")
    assert verdict["n_real_tests"] == 1
    assert verdict["bonferroni_alpha"] == [str(SIGNIFICANT_P.numerator), str(SIGNIFICANT_P.denominator)]
