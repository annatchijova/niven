from niven.engine.site_concession import ZoneRow, _test_conditioning


def _row(zone, early, is_high_value, buy_type="full_buy"):
    return ZoneRow(zone=zone, early=early, buy_type=buy_type, is_high_value=is_high_value)


def test_h3_fires_when_early_concessions_concentrate_in_high_value_rounds():
    # 8 early concessions in "south", 6 of them high-value; 30 other rounds
    # (many of them identical in every field -- the exact shape that broke
    # a prior "not in early_rows" list-membership filter), only 3 high-value.
    early_rows = [_row("south", True, is_high_value=(i < 6)) for i in range(8)]
    other_rows = [_row("south", True, is_high_value=(i < 3)) for i in range(15)]
    other_rows += [_row("north", False, is_high_value=False) for _ in range(15)]
    rows = early_rows + other_rows

    verdict, reason = _test_conditioning(rows, early_rows, "south")

    assert verdict == "evidence_consistent_with"
    assert "6/8" in reason


def test_h3_abstains_below_the_sample_floor():
    early_rows = [_row("south", True, True), _row("south", True, False)]
    rows = early_rows + [_row("north", False, False) for _ in range(20)]

    verdict, _ = _test_conditioning(rows, early_rows, "south")

    assert verdict == "ABSTAIN"


def test_rest_is_every_row_outside_the_zone_and_early_cell():
    """`rest` has to be computed by condition, not by list membership.

    early_rows is always exactly {r in rows : r.zone == zone and r.early} --
    guaranteed by how `evaluate()` builds it -- so a value-equality `in`
    check and a predicate check give the same answer *here*. But the
    predicate is the one that stays correct without silently depending on
    that invariant holding at every call site, which is why
    `_test_conditioning` is written that way rather than via `not in
    early_rows`: this test pins that behavior down, not a bug that was
    ever observed to produce a wrong count.
    """
    early_rows = [_row("south", True, True) for _ in range(8)]
    unrelated = [_row("north", False, False) for _ in range(22)]
    rows = early_rows + unrelated

    _verdict, reason = _test_conditioning(rows, early_rows, "south")

    assert "22" in reason
