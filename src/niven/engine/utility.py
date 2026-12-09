"""Utility-as-signal engine -- hackathon blueprint (a), honestly scoped.

Question: does a team cast ability utility disproportionately in one zone
of a given map, on a given side, compared to the field (every other team that shows
up in this dataset's ability casts -- every opponent Cloud9, Cloud9 GC, or
Leviatan actually played, not a full league, but real data, not an
assumed uniform baseline)?

What this measures, and what it explicitly does not:

- The position used is the *caster's* position at the moment of the cast
  -- not where the ability lands or takes effect. Confirmed, against real
  data, that landing position isn't recoverable from this dataset (see
  `niven.data.ability_casts`'s module docstring for the full chain: the
  ability supplement never carries it, and GRID's `structures` field,
  which could have, is empty throughout for VALORANT). A team "casting
  utility in zone Z" is evidence they were standing and engaging with Z,
  not proof of where the smoke/wall/dart ended up.
- By default every ability is pooled together -- a flash, a smoke, and a
  recon dart all count the same. That's a real simplification: a
  controller's smoke placement and a duelist's flash serve different
  tactical purposes, and collapsing them loses that distinction. `ability`
  lets a caller narrow to one specific ability instead; checked against
  real data before using it this way -- the most-cast ability
  ("dark-cover", Omen's smoke) has 84-577 casts per team/map/side cell in
  this dataset, comfortably above the sample floor, so a per-ability test
  is honest here, not forced the way it would be for Operator's far
  thinner sample.
- No causal or intent claim: a zone being favored for utility usage is a
  descriptive fact about where a team operates, not evidence of deception,
  weakness, or any of the H1-H4 vocabulary `site_concession` uses -- this
  module doesn't borrow that framing because it isn't testing the same
  question.
"""

from __future__ import annotations

from fractions import Fraction

import duckdb

from niven.engine.exact_stats import fisher_exact_two_sided

MIN_ZONE_SAMPLE = 5
SIGNIFICANT_P = Fraction(1, 20)


def _zone_counts(
    con: duckdb.DuckDBPyConnection,
    map_name: str,
    side: str,
    team_name: str | None,
    exclude: bool,
    ability: str | None = None,
    only_game_ids: frozenset[str] | None = None,
) -> dict[str, int]:
    op = "!=" if exclude else "="
    query = (
        "SELECT ac.zone, count(*) FROM ability_casts ac JOIN games g ON ac.game_id = g.game_id "
        f"WHERE g.map_name = ? AND ac.side = ? AND ac.team_name {op} ?"
    )
    params: list = [map_name, side, team_name]
    if ability is not None:
        query += " AND ac.ability = ?"
        params.append(ability)
    if only_game_ids is not None:
        placeholders = ", ".join("?" for _ in only_game_ids)
        query += f" AND ac.game_id IN ({placeholders})"
        params.extend(only_game_ids)
    query += " GROUP BY ac.zone"
    return dict(con.execute(query, params).fetchall())


def evaluate(
    con: duckdb.DuckDBPyConnection,
    focus_team_name: str,
    side: str,
    map_name: str = "lotus",
    ability: str | None = None,
    only_game_ids: frozenset[str] | None = None,
) -> dict:
    """Zone-disproportion test for one team's utility casts, on one side, vs the field.

    `ability`, when given, narrows the test to that one ability (e.g.
    "dark-cover") instead of pooling every ability together -- see the
    module docstring for the sample-size check behind this.

    `only_game_ids`, when given, restricts *only* the focus team's own casts
    to that subset of games -- the field baseline stays unrestricted, since
    `niven.engine.exposure`'s detection-horizon question is "how much of our
    own history would a rival need," not "what if the rest of the league
    were also smaller." Returns a payload ready for
    `niven.engine.canonical.seal`.
    """
    focus_counts = _zone_counts(
        con, map_name, side, focus_team_name, exclude=False, ability=ability,
        only_game_ids=only_game_ids,
    )
    field_counts = _zone_counts(con, map_name, side, focus_team_name, exclude=True, ability=ability)

    zones = sorted(set(focus_counts) | set(field_counts))
    n_tests = sum(1 for z in zones if focus_counts.get(z, 0) >= MIN_ZONE_SAMPLE)
    corrected_alpha = SIGNIFICANT_P / n_tests if n_tests else SIGNIFICANT_P

    zone_findings: dict[str, dict] = {}
    for zone in zones:
        a = focus_counts.get(zone, 0)
        b = sum(v for z, v in focus_counts.items() if z != zone)
        c = field_counts.get(zone, 0)
        d = sum(v for z, v in field_counts.items() if z != zone)

        if a < MIN_ZONE_SAMPLE:
            # Same key set as the branch below, even though most of these can't be
            # computed yet -- a caller (niven.engine.exposure included) should never
            # have to branch on which keys happen to be present (this is the same
            # schema-consistency bug already found and fixed once in site_concession.py).
            zone_findings[zone] = {
                "focus_casts": a,
                "focus_rate": None,
                "field_casts": c,
                "field_rate": None,
                "p_value": None,
                "verdict": "ABSTAIN",
                "reason": f"only {a} casts in {zone}, below the {MIN_ZONE_SAMPLE}-cast floor",
            }
            continue

        p_value = fisher_exact_two_sided(a, b, c, d)
        rate_focus = Fraction(a, a + b)
        rate_field = Fraction(c, c + d) if (c + d) else Fraction(0)
        significant = p_value <= corrected_alpha

        if significant and rate_focus > rate_field:
            verdict = "favored_vs_field"
        elif significant and rate_focus < rate_field:
            verdict = "avoided_vs_field"
        else:
            verdict = "ABSTAIN"

        zone_findings[zone] = {
            "focus_casts": a,
            "focus_rate": [str(rate_focus.numerator), str(rate_focus.denominator)],
            "field_casts": c,
            "field_rate": [str(rate_field.numerator), str(rate_field.denominator)],
            "p_value": [str(p_value.numerator), str(p_value.denominator)],
            "verdict": verdict,
            "reason": (
                f"{zone}: {a}/{a + b} of this team's casts vs {c}/{c + d} of the field's, "
                f"p={p_value} against corrected threshold {corrected_alpha} "
                f"({n_tests} zones tested)"
                if verdict != "ABSTAIN"
                else f"{zone}: {a}/{a + b} vs field {c}/{c + d}, p={p_value}, "
                f"not distinguishable from the field's own rate at {corrected_alpha}"
            ),
        }

    return {
        "question": "utility_zone_bias",
        "map": map_name,
        "ability": ability,  # None means pooled across every ability, as before
        "focus_team_name": focus_team_name,
        "side": side,
        "n_zones_tested": n_tests,
        "bonferroni_alpha": [str(corrected_alpha.numerator), str(corrected_alpha.denominator)],
        "zones": zone_findings,
    }
