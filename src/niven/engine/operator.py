"""Operator profiler -- hackathon blueprint (b): buy discipline and held angles.

The Operator is the most expensive weapon in the game (4700 credits) and
the only one-shot-to-the-body rifle at range -- a single buy decision with
an outsized tactical footprint. This module asks two questions about a
team's own Operator purchases on a given map:

1. **Economic discipline.** A rational buy only happens on a full-buy
   round (there's no credit reason to spend 4700 on an eco/force round).
   Every Operator purchase is checked against the team's own loadout value
   that round and flagged if it happened off a full buy -- not a
   statistical test, just an enumeration of the facts, because the whole
   point is cheap to state exactly: "bought on round N, which was an eco
   round" is either true or it isn't.
2. **Held angle.** Among rounds an Operator was bought, which zone was the
   holder in.

Real Lotus volume checked in this project's own session: 4-19 Operator
rounds per team, out of 147-372 total Lotus rounds. Spread across three
zones, that is 1-10 observations per zone -- nowhere near
`site_concession`'s or `zone_repetition`'s sample floor for an exact test
to mean anything. Rather than force the same Fisher-test machinery onto a
sample that can't support it (which would ABSTAIN on almost every cell
anyway, for the right reason), the zone breakdown here is reported as a
plain count, explicitly labeled descriptive rather than a hypothesis test.
Scale this up to every map, or to a full season, before trusting a
zone-level claim about Operator positioning as more than a pattern to
watch.

What this module does NOT attempt: the rival's reaction to an Operator
(utility spent to contest it) needs the ability-cast supplement, a
separate dataset this project hasn't touched yet (see
`docs/investigacion/dominio-hackathon-y-perfilamiento.md` item 5's utility
engine) -- out of scope here, not silently assumed away.

**Pooled across maps, the floor clears -- for one specific, already-
observed comparison.** A single map's Operator sample is too thin (above),
but pooling the same team's rounds across every map tested gives real
volume: Cloud9 GC bought one in 58 of 332 rounds (17.5%) against 205 of
1825 for Cloud9 and Leviatan combined (11.2%) -- p~=0.0025, comfortably
significant even unadjusted.

Two things qualify that number, both of which only became visible once
maps beyond the original three were added, and both of which the sealed
verdict now carries rather than leaving to a reader to recompute:

- The pooled rate is not homogeneous. Cloud9 GC runs *lower* than the
  field on Haven while running higher on four other maps, and it plays
  44% of its rounds on Lotus, the one map where the field almost never
  buys an Operator (2.4%, against 17.9% on Ascent). `per_map` and
  `direction_holds_on_every_map` say so in the payload; for this team the
  flag is false, so the pooled verdict describes an aggregate that no
  single map reproduces on its own.
- Maps only one side has played are excluded from the pooled counts
  (`maps_excluded_no_rounds`). Cloud9 GC has no Bind or Icebox rounds at
  all, and pooling the field's rounds there compared two different map
  portfolios. Exclusion is decided by data availability, never by the
  result; here it moved p from 0.0079 to 0.0025, which is stated plainly
  because a restriction that helps the claim is the one worth checking.

Ascent, added as the holdout this comparison was waiting for, came back
ABSTAIN (4/21 vs 40/224, p=1.0) -- but with no power to do anything else:
against that field nothing below 8 of 21 reaches p<0.05, while the claimed
rate predicts about 3. That ABSTAIN is "undecided", not "refuted".

Said plainly, because it matters for how much to trust that number: this
wasn't a pre-registered hypothesis tested once. It's a rate that stood
out by eye on three separate per-map, purely-descriptive looks (Lotus,
then Haven, then Split), *then* got a real test run on it. That's closer
to "noticed a pattern, confirmed it" than to an independent check -- the
honest read is "suggestive, worth a holdout map before treating as
settled," not "proven." `evaluate_pooled_buy_rate` runs the one comparison
this pattern actually motivated (this team vs. the other two focus teams
combined, pooled across maps) -- it does not re-test all three teams
pairwise, which would reopen the multiple-comparisons problem this
project has already been burned by once (see `zone_repetition`'s
retracted finding).
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

import duckdb

from niven.engine.exact_stats import fisher_exact_two_sided
from niven.engine.site_concession import FULL_BUY_MIN, buy_type
from niven.engine.zones import supported_maps, zone_for

# The only "field" available for this comparison: our own three tracked
# teams. Unlike `utility`'s field (every opponent in the ability-cast
# dataset), this is not a league-wide baseline -- said explicitly in every
# verdict this produces, not just here.
_TRACKED_TEAMS = ("Cloud9", "Cloud9 GC", "Leviatan")


@dataclass(frozen=True)
class OperatorRound:
    game_id: str
    round_number: int
    buy_type: str
    loadout_value: int | None
    zone: str | None  # None when the holder's position wasn't recorded


def _fetch_operator_rounds(
    con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str
) -> tuple[int, list[OperatorRound]]:
    total = con.execute(
        """
        SELECT count(*) FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ? AND r.focus_team_name = ?
        """,
        [map_name, focus_team_name],
    ).fetchone()[0]

    rows = con.execute(
        """
        SELECT r.game_id, r.round_number, r.focus_loadout_value,
               r.focus_operator_x, r.focus_operator_y
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ?
          AND r.focus_team_name = ?
          AND r.focus_operator_holder_id IS NOT NULL
        """,
        [map_name, focus_team_name],
    ).fetchall()

    operator_rounds = [
        OperatorRound(
            game_id=game_id,
            round_number=round_number,
            buy_type=buy_type(loadout_value),
            loadout_value=loadout_value,
            zone=zone_for(map_name, op_x, op_y) if op_y is not None else None,
        )
        for game_id, round_number, loadout_value, op_x, op_y in rows
    ]
    return total, operator_rounds


def evaluate(con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str = "lotus") -> dict:
    """Operator buy discipline and a descriptive held-angle count, for one team on `map_name`.

    Returns a payload ready for `niven.engine.canonical.seal`. There is no
    hypothesis test in the `zones` breakdown -- see the module docstring
    for why; it's counts, labeled as such.
    """
    total_rounds, operator_rounds = _fetch_operator_rounds(con, focus_team_name, map_name)

    # Each flag carries its own distance from the full-buy line. FULL_BUY_MIN is
    # a rough, uncalibrated constant (see `site_concession`), so a buy 600
    # credits under it and a buy on a genuine save round are not the same
    # observation, and a flag list that renders them identically invites a
    # reader to treat a threshold artifact as a discipline failure.
    off_economy_buys = [
        {
            "game_id": r.game_id,
            "round_number": r.round_number,
            "buy_type": r.buy_type,
            "loadout_value": r.loadout_value,
            "credits_below_full_buy": (
                FULL_BUY_MIN - r.loadout_value if r.loadout_value is not None else None
            ),
        }
        for r in operator_rounds
        if r.buy_type != "full_buy"
    ]

    zone_counts: dict[str, int] = {}
    for r in operator_rounds:
        if r.zone is not None:
            zone_counts[r.zone] = zone_counts.get(r.zone, 0) + 1

    return {
        "question": "operator_profile",
        "map": map_name,
        "focus_team_name": focus_team_name,
        "total_rounds": total_rounds,
        "n_operator_rounds": len(operator_rounds),
        "off_economy_buys": off_economy_buys,
        "held_zone_counts": {
            "descriptive_only": True,
            "note": "plain counts, not a hypothesis test -- the sample (at most a few dozen "
            "Operator rounds, split across three zones) is too small for any exact test "
            "here to mean anything; see the module docstring",
            "counts": zone_counts,
        },
    }


def _pooled_counts(con: duckdb.DuckDBPyConnection, team_name: str, maps: tuple[str, ...]) -> tuple[int, int]:
    """(operator_rounds, total_rounds) for `team_name`, summed across `maps`."""
    op_total = 0
    round_total = 0
    for map_name in maps:
        total, operator_rounds = _fetch_operator_rounds(con, team_name, map_name)
        round_total += total
        op_total += len(operator_rounds)
    return op_total, round_total


def _per_map_breakdown(
    con: duckdb.DuckDBPyConnection,
    focus_team_name: str,
    other_teams: list[str],
    maps: tuple[str, ...],
) -> dict:
    """Per-map focus-vs-field rates, plus how many maps run each direction.

    A pooled rate can be significant while being driven by a single map --
    or while running the *opposite* way on another map. The pooled number
    alone cannot show that, so the breakdown travels inside the sealed
    verdict rather than being left for a reader to recompute.

    Each map also records which of the field's teams actually played it. A
    verdict that says "vs the other tracked teams", plural, must not be
    computed on maps where the field is in fact one team -- that is the same
    portfolio-mismatch defect as comparing a focus team against maps it never
    played, one level further down, and it is why `field_teams_present` is
    part of the payload rather than an internal detail.
    """
    breakdown: dict[str, dict] = {}
    for map_name in maps:
        focus_op, focus_total = _pooled_counts(con, focus_team_name, (map_name,))
        field_op = field_total = 0
        field_teams_present = []
        for team in other_teams:
            op, total = _pooled_counts(con, team, (map_name,))
            field_op += op
            field_total += total
            if total:
                field_teams_present.append(team)

        if not focus_total or not field_total:
            direction = "no_rounds"
        else:
            focus_rate = Fraction(focus_op, focus_total)
            field_rate = Fraction(field_op, field_total)
            if focus_rate > field_rate:
                direction = "focus_higher"
            elif focus_rate < field_rate:
                direction = "focus_lower"
            else:
                # A tie is not the pooled direction holding -- it is the
                # pooled direction being absent on this map. Counting it as
                # neither higher nor lower would let
                # `direction_holds_on_every_map` read true over a map that
                # does not show the direction at all.
                direction = "tied"

        breakdown[map_name] = {
            "focus_operator_rounds": focus_op,
            "focus_total_rounds": focus_total,
            "field_operator_rounds": field_op,
            "field_total_rounds": field_total,
            "field_teams_present": field_teams_present,
            "direction": direction,
        }
    return breakdown


def evaluate_pooled_buy_rate(
    con: duckdb.DuckDBPyConnection,
    focus_team_name: str,
    maps: tuple[str, ...] | None = None,
) -> dict:
    """Is `focus_team_name`'s Operator buy rate different from the other two tracked teams,
    pooled across every map tested?

    See the module docstring for why this one specific comparison exists
    (a rate that stood out by eye across three per-map descriptive looks,
    then got a single confirmatory test) and why it should be read as
    suggestive pending a holdout map, not as independent proof. Returns a
    payload ready for `niven.engine.canonical.seal`.
    """
    if focus_team_name not in _TRACKED_TEAMS:
        raise ValueError(f"no field defined for {focus_team_name!r}; tracked teams are {_TRACKED_TEAMS}")
    maps = maps or tuple(supported_maps())

    other_teams = [t for t in _TRACKED_TEAMS if t != focus_team_name]
    per_map = _per_map_breakdown(con, focus_team_name, other_teams, maps)

    # Pool only the maps where both sides actually have rounds. A map the
    # focus team never played contributes field rounds against a focus
    # denominator of zero, which silently compares two different map
    # portfolios -- and map choice is itself one of the strongest drivers of
    # Operator rate in this data (the field buys one on 2.4% of Lotus rounds
    # and 17.9% of Ascent rounds). Which maps drop out is decided by data
    # availability alone, never by the result: for Cloud9 GC this drops Bind
    # and Icebox, and it moves the pooled p-value *toward* significance
    # (0.0079 -> 0.0025), which is said here precisely because a restriction
    # that helps the claim is the kind a reader should get to check.
    pooled_maps = tuple(
        map_name
        for map_name, counts in per_map.items()
        if counts["focus_total_rounds"]
        and len(counts["field_teams_present"]) == len(other_teams)
    )
    excluded_maps = {
        map_name: (
            "focus team has no rounds"
            if not counts["focus_total_rounds"]
            else "field is not all of " + ", ".join(other_teams)
        )
        for map_name, counts in per_map.items()
        if map_name not in pooled_maps
    }

    # Count directions over the pooled maps only. The flag qualifies the
    # pooled verdict, so a map this verdict explicitly disclaims must not
    # contribute to whether that verdict's direction holds -- `per_map` still
    # carries every requested map, so nothing is hidden by the narrower count.
    directions = [per_map[map_name]["direction"] for map_name in pooled_maps]
    maps_focus_higher = directions.count("focus_higher")
    maps_focus_lower = directions.count("focus_lower")
    maps_tied = directions.count("tied")

    focus_op, focus_total = _pooled_counts(con, focus_team_name, pooled_maps)
    field_op = field_total = 0
    for team in other_teams:
        op, total = _pooled_counts(con, team, pooled_maps)
        field_op += op
        field_total += total

    a, b = focus_op, focus_total - focus_op
    c, d = field_op, field_total - field_op
    p_value = fisher_exact_two_sided(a, b, c, d)
    rate_focus = Fraction(a, focus_total) if focus_total else Fraction(0)
    rate_field = Fraction(c, field_total) if field_total else Fraction(0)

    # Whether the per-map directions agree with the pooled one, in whichever
    # direction the pooled rate actually runs. Hardcoding this to
    # "focus_higher" would report a team that runs lower on every single
    # pooled map as inconsistent, which is the opposite of the truth.
    if rate_focus > rate_field:
        pooled_direction = "focus_higher"
    elif rate_focus < rate_field:
        pooled_direction = "focus_lower"
    else:
        pooled_direction = "tied"
    direction_holds = bool(directions) and all(
        direction == pooled_direction for direction in directions
    )

    significant = p_value <= Fraction(1, 20)
    if significant and rate_focus > rate_field:
        verdict = "elevated_vs_other_tracked_teams"
    elif significant and rate_focus < rate_field:
        verdict = "suppressed_vs_other_tracked_teams"
    else:
        verdict = "ABSTAIN"

    return {
        "question": "operator_pooled_buy_rate",
        "maps": list(maps),
        "maps_pooled": list(pooled_maps),
        "maps_excluded_with_reason": excluded_maps,
        "focus_team_name": focus_team_name,
        "other_tracked_teams": other_teams,
        "focus_operator_rounds": focus_op,
        "focus_total_rounds": focus_total,
        "focus_rate": [str(rate_focus.numerator), str(rate_focus.denominator)],
        "field_operator_rounds": field_op,
        "field_total_rounds": field_total,
        "field_rate": [str(rate_field.numerator), str(rate_field.denominator)],
        "p_value": [str(p_value.numerator), str(p_value.denominator)],
        "verdict": verdict,
        "per_map": per_map,
        "maps_focus_higher": maps_focus_higher,
        "maps_focus_lower": maps_focus_lower,
        "maps_tied": maps_tied,
        "pooled_direction": pooled_direction,
        "direction_holds_on_every_map": direction_holds,
        "methodology_note": "this compares one team against the other two tracked teams only, "
        "not a league-wide field, and tests the single comparison that an informal three-map "
        "visual pattern already motivated -- read as suggestive pending a holdout map, not as "
        "independent confirmation",
        "portfolio_note": "the pooled counts cover `maps_pooled` only -- maps the focus team "
        "played and every one of the field's teams played too; `maps_excluded_with_reason` "
        "names each dropped map and which side was missing. Both exclusions guard the same "
        "thing: a map only one side played would compare two different portfolios, and a map "
        "only one field team played would make a verdict phrased against the other tracked "
        "teams, plural, actually rest on one of them",
        "direction_note": "`direction_holds_on_every_map` asks whether every pooled map runs "
        "the same way as the pooled rate, in whichever direction that is -- a team running "
        "lower than the field on every map it is pooled over is perfectly consistent, even "
        "when the pooled test abstains for want of volume",
        "heterogeneity_note": "a pooled rate is not a per-map trait: `per_map` carries each "
        "map's own focus-vs-field counts, and `direction_holds_on_every_map` is false whenever "
        "at least one map runs the opposite way, in which case the pooled verdict describes an "
        "aggregate that no single map reproduces on its own",
    }
