"""Counterintelligence: when would an outside observer have detected our own pattern?

The README's inversion ("if we can infer this about a rival, what could a
rival infer about us?") only means something if it's measured, not just
asserted. This module reuses the exact same tested engines
(`site_concession`, `zone_repetition`, `utility`) -- not a separate
implementation -- and runs each one over a growing, chronologically-
ordered prefix of a team's own public matches: the first game, the first
two, the first three, and so on. The smallest prefix size at which a
finding first turns significant is the *detection horizon*: how many of
our own public maps on that map would a rival studying us, with the same
tools we use on them, have needed before this pattern became visible.

`operator` has no detection-horizon entry here on purpose: it has no
hypothesis test to re-run incrementally (4-19 Operator rounds per team,
total, reported descriptively for exactly that reason -- see its module
docstring), so there is nothing for this module to threshold.

This reuses the same statistical machinery already verified against real
data elsewhere in this project -- but running it incrementally introduces
its own new multiple-comparisons problem, caught in this project's own
session: testing 13 chronological prefixes sequentially and stopping at
the first one that fires means the real chance of firing *somewhere* is
far higher than any single look's alpha, even after `site_concession`'s
own internal per-call correction across zones. `_site_concession_fires`
applies a second, outer correction for the number of prefixes looked at,
on top of the inner one.
"""

from __future__ import annotations

from fractions import Fraction

import duckdb

from niven.engine import site_concession, utility, zone_repetition
from niven.engine.site_concession import SIGNIFICANT_P


def _chronological_game_ids(
    con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str
) -> list[str]:
    """Games with a defense-round plant -- the unit `site_concession`/`zone_repetition` test."""
    rows = con.execute(
        """
        SELECT DISTINCT g.game_id, g.started_at
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ?
          AND r.focus_side = 'defender'
          AND r.focus_team_name = ?
          AND r.plant_x IS NOT NULL
        ORDER BY g.started_at
        """,
        [map_name, focus_team_name],
    ).fetchall()
    return [game_id for game_id, _started_at in rows]


def _chronological_map_game_ids(
    con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str
) -> list[str]:
    """Every game on `map_name` this team played, either side -- the unit `utility` tests."""
    rows = con.execute(
        """
        SELECT DISTINCT g.game_id, g.started_at
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ? AND r.focus_team_name = ?
        ORDER BY g.started_at
        """,
        [map_name, focus_team_name],
    ).fetchall()
    return [game_id for game_id, _started_at in rows]


def _site_concession_fires(verdict: dict, extra_divisor: int) -> list[str]:
    """Which zones, if any, clear a threshold corrected for *this whole procedure*.

    `verdict["zones"][z]["h4_noise"]`/`defended_longer_than_baseline` were
    already decided by `site_concession.evaluate` itself, but only
    corrected for the zones tested *within that one call*
    (`verdict["n_zones_tested"]`). `detection_horizon` calls `evaluate`
    once per chronological prefix -- `extra_divisor` more looks -- which is
    its own, separate multiple-comparisons problem the inner correction
    knows nothing about. A zone only counts as firing here if its raw
    p-value clears the *additionally* corrected threshold, not just the
    inner one.
    """
    inner_n = verdict["n_zones_tested"] or 1
    threshold = SIGNIFICANT_P / (inner_n * extra_divisor)

    hits = []
    for zone, finding in verdict["zones"].items():
        pair = finding.get("fisher_p_value")
        if pair is None:
            continue
        if finding["h4_noise"] != "evidence_against" and not finding["defended_longer_than_baseline"]:
            continue
        p_value = Fraction(int(pair[0]), int(pair[1]))
        if p_value <= threshold:
            hits.append(zone)
    return hits


def _zone_repetition_fires(verdict: dict) -> list[str]:
    return [gid for gid, g in verdict["games"].items() if g["verdict"] == "evidence_of_clustering"]


def _utility_fires(verdict: dict, extra_divisor: int) -> list[str]:
    """Same double correction as `_site_concession_fires`, for the utility engine."""
    inner_n = verdict["n_zones_tested"] or 1
    threshold = SIGNIFICANT_P / (inner_n * extra_divisor)

    hits = []
    for zone, finding in verdict["zones"].items():
        pair = finding.get("p_value")
        if pair is None or finding["verdict"] == "ABSTAIN":
            continue
        p_value = Fraction(int(pair[0]), int(pair[1]))
        if p_value <= threshold:
            hits.append(zone)
    return hits


def detection_horizon(
    con: duckdb.DuckDBPyConnection, focus_team_name: str, map_name: str = "lotus"
) -> dict:
    """For each test, the smallest chronological prefix of our own games where it fires.

    Returns a payload ready for `niven.engine.canonical.seal`. A `None`
    horizon means the pattern never became detectable within the data
    available today -- an honest result, not a missing one.

    site_concession pools rounds across every game in a prefix (it's a
    marginal rate over all of them), so its result genuinely can change as
    more games are added -- it has to be re-run once per prefix size.
    zone_repetition tests each game entirely on its own sequence, so a
    given game's result never depends on which other games are in scope;
    running it once per prefix size would just recompute the same answer
    for every game over and over. It's run exactly once, over every game,
    and the horizon is simply the chronological position of the earliest
    game that already fires on its own.
    """
    game_ids = _chronological_game_ids(con, focus_team_name, map_name)

    n_prefixes = len(game_ids)
    site_concession_horizon = None
    site_concession_zone = None
    for prefix_size in range(1, n_prefixes + 1):
        prefix = frozenset(game_ids[:prefix_size])
        sc_verdict = site_concession.evaluate(con, focus_team_name, map_name, only_game_ids=prefix)
        fired = _site_concession_fires(sc_verdict, extra_divisor=n_prefixes)
        if fired:
            site_concession_horizon = prefix_size
            site_concession_zone = fired[0]
            break

    zr_verdict = zone_repetition.evaluate(con, focus_team_name, map_name)
    hit_games = set(_zone_repetition_fires(zr_verdict))
    zone_repetition_horizon = None
    zone_repetition_game = None
    for prefix_size, game_id in enumerate(game_ids, start=1):
        if game_id in hit_games:
            zone_repetition_horizon = prefix_size
            zone_repetition_game = game_id
            break

    utility_game_ids = _chronological_map_game_ids(con, focus_team_name, map_name)
    utility_n_prefixes = len(utility_game_ids)
    utility_results: dict[str, dict] = {}
    for side in ("attacker", "defender"):
        horizon = None
        zone = None
        for prefix_size in range(1, utility_n_prefixes + 1):
            prefix = frozenset(utility_game_ids[:prefix_size])
            u_verdict = utility.evaluate(
                con, focus_team_name, side, map_name, only_game_ids=prefix
            )
            fired = _utility_fires(u_verdict, extra_divisor=utility_n_prefixes)
            if fired:
                horizon = prefix_size
                zone = fired[0]
                break
        utility_results[side] = {
            "games_needed": horizon,
            "first_zone": zone,
            "reason": (
                f"a rival testing the same utility-zone-bias question against our own public "
                f"{side} rounds, in chronological order, would have needed {horizon} of our "
                f"{utility_n_prefixes} {map_name} maps before zone '{zone}' turned up "
                "significant against the field"
                if horizon is not None
                else f"never turned significant against the field across all "
                f"{utility_n_prefixes} of our {map_name} maps available today"
            ),
        }

    return {
        "question": "detection_horizon",
        "map": map_name,
        "focus_team_name": focus_team_name,
        "n_games_total": len(game_ids),
        "site_concession": {
            "games_needed": site_concession_horizon,
            "first_zone": site_concession_zone,
            "reason": (
                f"a rival testing the same marginal-rate question against our own public "
                f"matches, in chronological order, would have needed {site_concession_horizon} "
                f"of our {len(game_ids)} {map_name} maps before zone '{site_concession_zone}' "
                "turned up significant"
                if site_concession_horizon is not None
                else f"never turned significant across all {len(game_ids)} of our {map_name} "
                "maps available today"
            ),
        },
        "zone_repetition": {
            "games_needed": zone_repetition_horizon,
            "first_game": zone_repetition_game,
            "reason": (
                f"a rival testing the same clustering question would have needed to see our "
                f"{zone_repetition_horizon}th {map_name} map specifically before a same-zone "
                "streak turned up significant"
                if zone_repetition_horizon is not None
                else f"no single map, of the {len(game_ids)} available today, showed a "
                "significant same-zone streak"
            ),
        },
        "utility": utility_results,
    }
