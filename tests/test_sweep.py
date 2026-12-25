"""The sweep families, and the demo page's family-threshold guard.

The page is allowed to display a per-invocation threshold for a question
asked once, and must display the family threshold for a result selected out
of a sweep. Both numbers are read from `niven.engine.sweep`, so a thirteenth
map cannot change the family size without the demo check failing -- these
tests cover the machinery that makes that true.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from pathlib import Path

import duckdb
import pytest

from niven.data.duckstore import _SCHEMA, write_games, write_rounds
from niven.data.rounds import GameInfo, RoundRecord
from niven.engine.sweep import FAMILIES, TRACKED_TEAMS, site_concession_family
from niven.engine.zones import supported_maps

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "check_demo_figures.py"
SPEC = importlib.util.spec_from_file_location("check_demo_figures", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
CHECK_DEMO_FIGURES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK_DEMO_FIGURES)


def test_families_cover_every_engine_that_emits_a_p_value():
    """detection_horizon is absent on purpose: it emits no p-value of its own.

    It reports the point in a team's own history where another engine's test
    first fires, so it inherits that engine's status rather than having a
    family to correct.
    """
    assert set(FAMILIES) == {"utility zone bias", "site concession", "zone repetition"}


def test_family_status_returns_the_holm_threshold_and_survival():
    tests = {
        "a": Fraction(1, 1000),
        "b": Fraction(3, 100),
        "c": Fraction(4, 100),
    }

    threshold, survives, family_size = CHECK_DEMO_FIGURES.family_status(tests, "a")

    assert family_size == 3
    assert threshold == Fraction(1, 20) / 3  # alpha / (n - rank)
    assert survives is True

    threshold_b, survives_b, _ = CHECK_DEMO_FIGURES.family_status(tests, "b")
    assert threshold_b == Fraction(1, 20) / 2
    assert survives_b is False


def test_family_status_rejects_a_label_outside_the_family():
    """A typo'd label must fail loudly, not silently report "does not survive"."""
    with pytest.raises(ValueError):
        CHECK_DEMO_FIGURES.family_status({"a": Fraction(1, 2)}, "lotus/Nobody/mid")


def _game(game_id: str, map_name: str) -> GameInfo:
    return GameInfo(
        series_id="s",
        game_id=game_id,
        map_name=map_name,
        patch="1.0",
        started_at="2026-01-01T00:00:00.000Z",
        bounds_min_x=0,
        bounds_min_y=-6000,
        bounds_max_x=12000,
        bounds_max_y=7000,
    )


def _plant_round(n: int, game_id: str, team: str, plant_y: float, early: bool) -> RoundRecord:
    start = f"2026-01-01T00:{n:02d}:00.000Z"
    plant = f"2026-01-01T00:{n:02d}:{10 if early else 59}.000Z"
    return RoundRecord(
        series_id="s",
        game_id=game_id,
        round_number=n,
        round_segment_id=f"round-{n}",
        focus_team_id="T1",
        focus_team_name=team,
        focus_side="defender",
        focus_won=False,
        focus_win_type=None,
        focus_money=1000,
        focus_loadout_value=16000,
        focus_net_worth=17000,
        opponent_team_id="T2",
        opponent_team_name="Other",
        opponent_side="attacker",
        opponent_money=1000,
        opponent_loadout_value=16000,
        opponent_net_worth=17000,
        focus_operator_holder_id=None,
        focus_operator_x=None,
        focus_operator_y=None,
        plant_player_id="p1",
        plant_x=0.0,
        plant_y=plant_y,
        plant_occurred_at=plant,
        live_start_at=start,
        round_end_occurred_at=plant,
    )


def test_site_concession_family_labels_every_tested_zone_once():
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    team = TRACKED_TEAMS[0]
    game_id = "g1"
    write_games(con, [_game(game_id, "lotus")])
    # Enough plants in two Lotus zones to clear the per-zone sample floor.
    rounds = [_plant_round(n, game_id, team, -5000.0, n % 2 == 0) for n in range(1, 9)]
    rounds += [_plant_round(n, game_id, team, 6000.0, n % 2 == 0) for n in range(9, 17)]
    write_rounds(con, rounds)

    tests, reported = site_concession_family(con)

    assert set(tests) == set(reported), "every test needs a reported flag and vice versa"
    assert all(label.count("/") == 2 for label in tests), "labels are map/team/zone"
    assert any(label.startswith(f"lotus/{team}/") for label in tests)
    # Zones below the sample floor carry no p-value and are not comparisons.
    assert f"lotus/{team}/mid" not in tests
    # Nothing was seeded for the other maps, so they contribute no comparisons.
    for map_name in supported_maps():
        if map_name != "lotus":
            assert not any(label.startswith(f"{map_name}/") for label in tests)
