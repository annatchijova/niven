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
    from niven.data.duckstore import _SCHEMA

    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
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
