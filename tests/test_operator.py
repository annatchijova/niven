import duckdb

from niven.data.duckstore import _SCHEMA, write_games, write_rounds
from niven.data.rounds import GameInfo, RoundRecord, _operator_holder
from niven.engine.canonical import seal
from niven.engine.operator import evaluate


def test_operator_holder_requires_equipped_not_just_owned():
    team = {
        "players": [
            {
                "id": "p1",
                "position": {"x": 1.0, "y": 2.0},
                "inventory": {"items": [{"id": "operator", "equipped": 0, "quantity": 1}]},
            },
            {
                "id": "p2",
                "position": {"x": 3.0, "y": 4.0},
                "inventory": {"items": [{"id": "operator", "equipped": 1, "quantity": 1}]},
            },
        ]
    }
    assert _operator_holder(team) == ("p2", 3.0, 4.0)


def test_operator_holder_is_none_when_nobody_has_one():
    team = {"players": [{"id": "p1", "position": {"x": 0, "y": 0}, "inventory": {"items": []}}]}
    assert _operator_holder(team) is None


def _game(game_id="g1"):
    return GameInfo(
        series_id="s",
        game_id=game_id,
        map_name="lotus",
        patch="1.0",
        started_at="2026-01-01T00:00:00.000Z",
        bounds_min_x=0,
        bounds_min_y=-6000,
        bounds_max_x=12000,
        bounds_max_y=7000,
    )


def _round(n, loadout_value, op_y):
    ts = f"2026-01-01T00:{n:02d}:00.000Z"
    return RoundRecord(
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
        focus_loadout_value=loadout_value,
        focus_net_worth=(loadout_value + 1000) if loadout_value is not None else None,
        opponent_team_id="T2",
        opponent_team_name="Other",
        opponent_side="attacker",
        opponent_money=1000,
        opponent_loadout_value=18000,
        opponent_net_worth=19000,
        focus_operator_holder_id="p1" if op_y is not None else None,
        focus_operator_x=7000.0 if op_y is not None else None,
        focus_operator_y=op_y,
        plant_player_id=None,
        plant_x=None,
        plant_y=None,
        plant_occurred_at=None,
        live_start_at=ts,
        round_end_occurred_at=ts,
    )


def test_evaluate_flags_an_off_economy_operator_buy_and_counts_zones():
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(con, [_game()])
    write_rounds(
        con,
        [
            _round(1, loadout_value=16000, op_y=-5000.0),  # full buy, south -> not flagged
            _round(2, loadout_value=3000, op_y=6000.0),  # eco buy with an Operator -> flagged
            _round(3, loadout_value=None, op_y=None),  # no Operator this round
        ],
    )

    verdict = evaluate(con, "TestTeam")

    assert verdict["total_rounds"] == 3
    assert verdict["n_operator_rounds"] == 2
    assert verdict["off_economy_buys"] == [{"game_id": "g1", "round_number": 2, "buy_type": "eco"}]
    assert verdict["held_zone_counts"]["counts"] == {"south": 1, "north": 1}
    assert verdict["held_zone_counts"]["descriptive_only"] is True
    assert seal(verdict) == seal(verdict)
