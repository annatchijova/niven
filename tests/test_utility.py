import duckdb

from niven.engine.canonical import seal
from niven.engine.utility import evaluate


def _seed(con, rows):
    con.executemany(
        "INSERT INTO ability_casts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            ("s", "g1", 1, "TID", name, side, "p1", "some-ability", zone, "2026-01-01T00:00:00.000Z")
            for name, side, zone in rows
        ],
    )


def _db():
    from niven.data.duckstore import _SCHEMA, write_games
    from niven.data.rounds import GameInfo

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    # utility.evaluate joins ability_casts to games (to filter by map), so every
    # synthetic game_id used below needs a matching games row.
    write_games(
        con,
        [
            GameInfo(
                series_id="s", game_id=gid, map_name="lotus", patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=0, bounds_min_y=-6000, bounds_max_x=12000, bounds_max_y=7000,
            )
            for gid in ("g1", "g2", "g3")
        ],
    )
    return con


def test_favored_zone_is_detected_against_a_clearly_different_field():
    con = _db()
    # Focus team: mostly "north". Field (everyone else): mostly "south".
    rows = [("Focus", "attacker", "north")] * 30 + [("Focus", "attacker", "south")] * 5
    rows += [("Other", "attacker", "south")] * 30 + [("Other", "attacker", "north")] * 5
    _seed(con, rows)

    verdict = evaluate(con, "Focus", "attacker")

    assert verdict["zones"]["north"]["verdict"] == "favored_vs_field"
    assert verdict["zones"]["south"]["verdict"] == "avoided_vs_field"
    assert seal(verdict) == seal(verdict)


def test_abstains_when_focus_and_field_look_alike():
    con = _db()
    rows = [("Focus", "attacker", "north")] * 15 + [("Focus", "attacker", "south")] * 15
    rows += [("Other", "attacker", "north")] * 15 + [("Other", "attacker", "south")] * 15
    _seed(con, rows)

    verdict = evaluate(con, "Focus", "attacker")

    assert all(f["verdict"] == "ABSTAIN" for f in verdict["zones"].values())


def test_below_floor_zone_abstains_without_crashing():
    con = _db()
    rows = [("Focus", "attacker", "north")] * 2 + [("Other", "attacker", "north")] * 20
    _seed(con, rows)

    verdict = evaluate(con, "Focus", "attacker")

    assert verdict["zones"]["north"]["verdict"] == "ABSTAIN"
    assert "below the" in verdict["zones"]["north"]["reason"]


def test_ability_filter_isolates_one_ability_from_the_pool():
    con = _db()
    # Focus team: "dark-cover" all north (a real signal); "paranoia" all south
    # (an opposite signal that pooling would wash out). Field: both abilities
    # evenly split, so only the filtered ability should show a real finding.
    rows = (
        [("s", "g1", 1, "T1", "Focus", "attacker", "p1", "dark-cover", "north", "t")] * 30
        + [("s", "g1", 1, "T1", "Focus", "attacker", "p1", "paranoia", "south", "t")] * 30
        + [("s", "g2", 1, "T2", "Other", "attacker", "p2", "dark-cover", "south", "t")] * 30
        + [("s", "g2", 1, "T2", "Other", "attacker", "p2", "dark-cover", "north", "t")] * 30
        + [("s", "g2", 1, "T2", "Other", "attacker", "p2", "paranoia", "south", "t")] * 30
        + [("s", "g2", 1, "T2", "Other", "attacker", "p2", "paranoia", "north", "t")] * 30
    )
    con.executemany("INSERT INTO ability_casts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", rows)

    pooled = evaluate(con, "Focus", "attacker")
    dark_cover_only = evaluate(con, "Focus", "attacker", ability="dark-cover")

    assert pooled["ability"] is None
    assert dark_cover_only["ability"] == "dark-cover"
    # Pooled (north from dark-cover + south from paranoia, 30 each) looks
    # like an even split against the field -- no finding.
    assert all(f["verdict"] == "ABSTAIN" for f in pooled["zones"].values())
    # Filtered to just dark-cover, the north bias is real and visible.
    assert dark_cover_only["zones"]["north"]["verdict"] == "favored_vs_field"


def test_only_game_ids_restricts_the_focus_team_but_not_the_field():
    con = _db()
    # Focus team: 30 casts in game g1 (all north), 30 more in g2 (all south).
    # Field (another team, game g3): 30 south, 30 north -- an even split.
    rows = (
        [("s", "g1", 1, "T1", "Focus", "attacker", "p1", "a", "north", "t")] * 30
        + [("s", "g2", 1, "T1", "Focus", "attacker", "p1", "a", "south", "t")] * 30
        + [("s", "g3", 1, "T2", "Other", "attacker", "p2", "a", "south", "t")] * 30
        + [("s", "g3", 1, "T2", "Other", "attacker", "p2", "a", "north", "t")] * 30
    )
    con.executemany("INSERT INTO ability_casts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", rows)

    only_g1 = frozenset({"g1"})
    verdict = evaluate(con, "Focus", "attacker", only_game_ids=only_g1)

    # Restricted to g1: focus is 100% north. Field (unrestricted) is 50/50.
    assert verdict["zones"]["north"]["focus_casts"] == 30
    assert verdict["zones"]["south"]["focus_casts"] == 0
    assert verdict["zones"]["north"]["field_casts"] == 30
    assert verdict["zones"]["south"]["field_casts"] == 30
    assert verdict["zones"]["north"]["verdict"] == "favored_vs_field"


def test_side_is_respected_not_pooled():
    con = _db()
    # Same team, wildly different pattern on each side -- must not blend.
    rows = [("Focus", "attacker", "north")] * 20 + [("Other", "attacker", "south")] * 20
    rows += [("Focus", "defender", "south")] * 20 + [("Other", "defender", "north")] * 20
    _seed(con, rows)

    attack = evaluate(con, "Focus", "attacker")
    defense = evaluate(con, "Focus", "defender")

    assert attack["zones"]["north"]["verdict"] == "favored_vs_field"
    assert defense["zones"]["south"]["verdict"] == "favored_vs_field"
