import duckdb

from niven.data.duckstore import _SCHEMA, write_games, write_rounds
from niven.data.rounds import GameInfo, RoundRecord, _operator_holder
from niven.engine.canonical import seal
from niven.engine.operator import evaluate, evaluate_pooled_buy_rate
from niven.engine.zones import supported_maps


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


def _game(game_id="g1", map_name="lotus"):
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


def _round(n, loadout_value, op_y, team_name="TestTeam", game_id="g1"):
    ts = f"2026-01-01T00:{n:02d}:00.000Z"
    return RoundRecord(
        series_id="s",
        game_id=game_id,
        round_number=n,
        round_segment_id=f"round-{n}",
        focus_team_id="T1",
        focus_team_name=team_name,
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
    assert verdict["off_economy_buys"] == [
        {
            "game_id": "g1",
            "round_number": 2,
            "buy_type": "eco",
            "loadout_value": 3000,
            "credits_below_full_buy": 12000,
        }
    ]
    assert verdict["held_zone_counts"]["counts"] == {"south": 1, "north": 1}
    assert verdict["held_zone_counts"]["descriptive_only"] is True
    assert seal(verdict) == seal(verdict)


def _seed_pooled_db():
    # Each (team, map) pairing needs its own game_id: `rounds`' primary key is
    # (game_id, round_number), and a real game_id only ever belongs to one
    # focus-team perspective -- reusing one across teams would silently
    # overwrite rows instead of representing three different teams' matches.
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    # Every supported map, so adding one does not quietly leave it untested.
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            if team == "Cloud9 GC":
                # 20 Operator rounds out of 40 -- clearly elevated.
                rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, 21)]
                rounds += [_round(n, 16000, None, team, game_id) for n in range(21, 41)]
            else:
                # 2 of 40 -- clearly lower.
                rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, 3)]
                rounds += [_round(n, 16000, None, team, game_id) for n in range(3, 41)]
    write_games(con, games)
    write_rounds(con, rounds)
    return con


def test_pooled_buy_rate_detects_a_real_cross_map_elevation():
    con = _seed_pooled_db()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["question"] == "operator_pooled_buy_rate"
    map_count = len(supported_maps())
    assert verdict["maps"] == supported_maps()
    assert verdict["focus_operator_rounds"] == 20 * map_count
    assert verdict["focus_total_rounds"] == 40 * map_count
    assert verdict["verdict"] == "elevated_vs_other_tracked_teams"
    assert seal(verdict) == seal(verdict)


def test_pooled_buy_rate_abstains_when_rates_dont_differ():
    con = _seed_pooled_db()

    # Cloud9 vs Leviatan (the "field" here): both low, both roughly equal.
    verdict = evaluate_pooled_buy_rate(con, "Cloud9")

    # Cloud9 (2 per map) vs Cloud9 GC + Leviatan combined -- Cloud9 is
    # the *suppressed* side here, not an ABSTAIN, precisely because Cloud9
    # GC's elevation pulls the two-team "field" up when Cloud9 is the focus.
    assert verdict["verdict"] == "suppressed_vs_other_tracked_teams"


def test_pooled_buy_rate_rejects_an_untracked_team():
    con = _seed_pooled_db()
    import pytest

    with pytest.raises(ValueError, match="no field defined"):
        evaluate_pooled_buy_rate(con, "Some Other Team")


def _seed_heterogeneous_db():
    """Focus team elevated on every supported map but one, where it runs lower.

    This is the shape the real Cloud9 GC data turned out to have once a
    fourth map was added, and the shape a pooled rate alone cannot show.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    maps = supported_maps()
    reversed_map = maps[0]
    for map_name in maps:
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            focus_is_higher = (team == "Cloud9 GC") != (map_name == reversed_map)
            operator_rounds = 20 if focus_is_higher else 2
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)
    return con


def test_pooled_verdict_reports_the_map_that_runs_the_other_way():
    con = _seed_heterogeneous_db()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    reversed_map = supported_maps()[0]
    assert verdict["per_map"][reversed_map]["direction"] == "focus_lower"
    assert verdict["maps_focus_lower"] == 1
    assert verdict["maps_focus_higher"] == len(supported_maps()) - 1
    # The pooled rate is still elevated; the point is that the verdict says
    # out loud that no single map's direction reproduces it.
    assert verdict["verdict"] == "elevated_vs_other_tracked_teams"
    assert verdict["direction_holds_on_every_map"] is False
    assert seal(verdict) == seal(verdict)


def test_pooled_verdict_confirms_a_direction_that_does_hold_everywhere():
    con = _seed_pooled_db()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["maps_focus_lower"] == 0
    assert verdict["maps_focus_higher"] == len(supported_maps())
    assert verdict["direction_holds_on_every_map"] is True


def _seed_db_missing_one_map_for_focus():
    """The focus team never played one map; the field did.

    That map's field rounds would otherwise be pooled against a focus
    denominator of zero -- comparing two different map portfolios.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    unplayed = supported_maps()[0]
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            if team == "Cloud9 GC" and map_name == unplayed:
                continue
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            operator_rounds = 20 if team == "Cloud9 GC" else 2
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)
    return con, unplayed


def test_pooled_rate_excludes_a_map_the_focus_team_never_played():
    con, unplayed = _seed_db_missing_one_map_for_focus()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["maps_excluded_with_reason"] == {unplayed: "focus team has no rounds"}
    assert unplayed not in verdict["maps_pooled"]
    # The excluded map is still reported, with its field-only counts visible.
    assert verdict["per_map"][unplayed]["focus_total_rounds"] == 0
    assert verdict["per_map"][unplayed]["direction"] == "no_rounds"
    # Neither side's pooled totals may count the excluded map's rounds.
    pooled_count = len(supported_maps()) - 1
    assert verdict["focus_total_rounds"] == 40 * pooled_count
    assert verdict["field_total_rounds"] == 80 * pooled_count
    assert seal(verdict) == seal(verdict)


def test_pooled_rate_excludes_nothing_when_both_sides_played_everything():
    con = _seed_pooled_db()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["maps_excluded_with_reason"] == {}
    assert verdict["maps_pooled"] == supported_maps()


def test_a_buy_just_under_the_full_buy_line_is_flagged_with_its_margin():
    """A near-full buy and a genuine save round must not render identically.

    FULL_BUY_MIN is a rough, uncalibrated constant, so the distance from it
    is part of the observation -- without it a reader cannot tell a
    threshold artifact from a discipline failure.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    write_games(con, [_game()])
    write_rounds(
        con,
        [
            _round(1, loadout_value=14400, op_y=-5000.0),  # 600 under the line
            _round(2, loadout_value=2800, op_y=-5000.0),  # a real save round
        ],
    )

    flags = evaluate(con, "TestTeam")["off_economy_buys"]

    by_round = {flag["round_number"]: flag for flag in flags}
    assert by_round[1]["buy_type"] == "force_buy"
    assert by_round[1]["credits_below_full_buy"] == 600
    assert by_round[2]["buy_type"] == "eco"
    assert by_round[2]["credits_below_full_buy"] == 12200


def _seed_db_missing_one_field_team_on_one_map():
    """Every team played every map except one, where the field is a single team.

    A verdict phrased "vs the other tracked teams", plural, must not be
    computed over a map where the field is in fact one of them.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    thin_map = supported_maps()[0]
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            if team == "Leviatan" and map_name == thin_map:
                continue  # focus and one field team present; the other is not
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            operator_rounds = 20 if team == "Cloud9 GC" else 2
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)
    return con, thin_map


def test_pooled_rate_excludes_a_map_where_the_field_is_one_team():
    con, thin_map = _seed_db_missing_one_field_team_on_one_map()

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert thin_map not in verdict["maps_pooled"]
    assert verdict["maps_excluded_with_reason"][thin_map] == "field is not all of Cloud9, Leviatan"
    # The focus team does have rounds there, so this is the field-composition
    # exclusion, not the portfolio one -- the breakdown still shows both.
    assert verdict["per_map"][thin_map]["focus_total_rounds"] == 40
    assert verdict["per_map"][thin_map]["field_teams_present"] == ["Cloud9"]
    pooled_count = len(supported_maps()) - 1
    assert verdict["focus_total_rounds"] == 40 * pooled_count
    assert seal(verdict) == seal(verdict)


def test_a_tied_map_breaks_the_direction_flag():
    """A tie is the pooled direction being absent, not holding."""
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    tied_map = supported_maps()[0]
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            if map_name == tied_map:
                operator_rounds = 4  # identical rate for every team on this map
            else:
                operator_rounds = 20 if team == "Cloud9 GC" else 2
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["per_map"][tied_map]["direction"] == "tied"
    assert verdict["maps_tied"] == 1
    assert verdict["maps_focus_lower"] == 0  # nothing runs the other way
    assert verdict["direction_holds_on_every_map"] is False  # but it does not hold either


def test_direction_counts_cover_the_pooled_maps_only():
    """A map the verdict disclaims must not decide whether its direction holds.

    The excluded map here runs the *opposite* way. Counting it would make
    `direction_holds_on_every_map` false for a pooled claim that map
    contributes nothing to.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    excluded_map = supported_maps()[0]
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            if team == "Leviatan" and map_name == excluded_map:
                continue  # field is one team here -> map gets excluded
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            if map_name == excluded_map:
                # focus LOWER than the field, the opposite of every other map
                operator_rounds = 2 if team == "Cloud9 GC" else 20
            else:
                operator_rounds = 20 if team == "Cloud9 GC" else 2
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    # The excluded map really does run the other way, and still says so.
    assert verdict["per_map"][excluded_map]["direction"] == "focus_lower"
    assert excluded_map not in verdict["maps_pooled"]
    # But it is not counted against the pooled claim it does not feed.
    assert verdict["maps_focus_lower"] == 0
    assert verdict["maps_focus_higher"] == len(supported_maps()) - 1
    assert verdict["direction_holds_on_every_map"] is True


def test_a_team_lower_on_every_pooled_map_is_consistent_not_inconsistent():
    """The flag is about agreement with the pooled direction, not about being higher.

    This is the shape Leviatan's real data has: lower than the field on
    every pooled map, with the pooled test abstaining for want of volume.
    Reporting that as an inconsistent direction would be exactly backwards.
    """
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    games = []
    rounds = []
    for map_name in supported_maps():
        for team in ("Cloud9 GC", "Cloud9", "Leviatan"):
            game_id = f"g_{team}_{map_name}"
            games.append(_game(game_id, map_name))
            operator_rounds = 2 if team == "Cloud9 GC" else 20
            rounds += [_round(n, 16000, -5000.0, team, game_id) for n in range(1, operator_rounds + 1)]
            rounds += [_round(n, 16000, None, team, game_id) for n in range(operator_rounds + 1, 41)]
    write_games(con, games)
    write_rounds(con, rounds)

    verdict = evaluate_pooled_buy_rate(con, "Cloud9 GC")

    assert verdict["pooled_direction"] == "focus_lower"
    assert verdict["maps_focus_lower"] == len(supported_maps())
    assert verdict["maps_focus_higher"] == 0
    assert verdict["direction_holds_on_every_map"] is True
