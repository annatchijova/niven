"""The site-concession hypothesis test: NIVEN's README example, made concrete.

Question: does a defending team give up one particular zone *early*,
repeatedly -- and if so, which of the rival explanations survive the
evidence? Four explanations compete (same four from the README and from
`docs/investigacion/f1-valorant-inteligencia-competitiva.md`):

    H1 weakness        -- can't defend that zone well
    H2 resource saving  -- deliberately not contesting it on low-economy rounds
    H3 conditioning     -- shown on purpose to set up a later punish
    H4 noise            -- small-sample variation, no real pattern

What this test can and can't distinguish, honestly:

- It only sees rounds where the attacker actually planted. A round the
  defense won outright (no plant) tells us nothing about which zone
  "would have" been conceded, so it's excluded from this analysis by
  construction -- not because the defense did nothing there.
- H4 (noise) is the one hypothesis this module can actually test: a
  two-sided exact Fisher test on whether a zone's "early" rate is
  disproportionate against the rest, computed as an exact Fraction (see
  `exact_stats`), never a float, so the sealed verdict is reproducible
  bit-for-bit.
- H2 (resource saving) gets partial evidence from the defender's own
  loadout value at the moment live play started: a zone conceded early
  mostly on low-buy rounds is consistent with H2; conceded early just as
  often on full-buy rounds is evidence against a *pure* resource-saving
  story.
- A zone can also come back significant in the *opposite* direction: held
  longer than the map average, not conceded faster. That's a real finding
  (confirmed against real Cloud9 data: zone "mid" at p=0.0018), just not
  the one H1-H4 here were built to test -- it's surfaced as
  `defended_longer_than_baseline` instead of being silently folded into an
  uninformative ABSTAIN, which is what a one-directional test would have
  done to it.
- H3 (conditioning) gets partial evidence too, from `round_value`: if a
  zone's early concessions cluster in high-value rounds (map/series point,
  including overtime) more than the team's own baseline rate of
  high-value rounds, that's evidence *consistent with* deliberate
  conditioning -- never proof of intent, since the same pattern is also
  what a team that simply plays worse under pressure would produce. The
  verdict says "evidence_consistent_with", not "confirmed", for exactly
  that reason.
- H1 (weakness) is still explicitly ABSTAIN: it would need a skill
  baseline this dataset doesn't have (what a competent defense looks
  like, independent of this team). Abstaining is the honest output, not
  a gap to be hidden -- see `docs/investigacion/teoria-de-la-mente.md`'s
  ABSTAIN discipline.

"Early" is defined as faster than the median plant time across every
Lotus round with a plant in this dataset (53.606 s from freezetime-end to
plant, n=595, computed in this project's own session) -- a data-derived
split, not a guessed number.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction

import duckdb

from niven.engine.exact_stats import fisher_exact_two_sided
from niven.engine.round_value import high_value_round_numbers
from niven.engine.zones import lotus_zone

EARLY_THRESHOLD_SECONDS = 54  # ceil(median of 595 real Lotus plant times = 53.606s)
MIN_ZONE_SAMPLE = 5  # below this, a zone's rate isn't worth testing at all
SIGNIFICANT_P = Fraction(1, 20)  # alpha = 0.05, as an exact fraction

# Team loadout value thresholds (credits), averaged per player: full buy >= 3000/player,
# eco < 1000/player. Rough and documented as such -- not calibrated against a buy-phase
# dataset of its own; good enough to tell "clearly saving" from "clearly not."
FULL_BUY_MIN = 15000
ECO_MAX = 5000


def _parse(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def _buy_type(loadout_value: int | None) -> str:
    if loadout_value is None:
        return "unknown"
    if loadout_value >= FULL_BUY_MIN:
        return "full_buy"
    if loadout_value <= ECO_MAX:
        return "eco"
    return "force_buy"


@dataclass(frozen=True)
class ZoneRow:
    zone: str
    early: bool
    buy_type: str
    is_high_value: bool


def _fetch_defense_rounds(con: duckdb.DuckDBPyConnection, focus_team_name: str) -> list[ZoneRow]:
    rows = con.execute(
        """
        SELECT r.game_id, r.round_number, r.plant_y, r.live_start_at,
               r.plant_occurred_at, r.focus_loadout_value
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = 'lotus'
          AND r.focus_side = 'defender'
          AND r.focus_team_name = ?
          AND r.plant_x IS NOT NULL
        """,
        [focus_team_name],
    ).fetchall()

    high_value_by_game: dict[str, set[int]] = {}
    out = []
    for game_id, round_number, plant_y, live_start_at, plant_occurred_at, loadout_value in rows:
        if game_id not in high_value_by_game:
            high_value_by_game[game_id] = high_value_round_numbers(con, game_id)
        time_to_plant = (_parse(plant_occurred_at) - _parse(live_start_at)).total_seconds()
        out.append(
            ZoneRow(
                zone=lotus_zone(plant_y),
                early=time_to_plant < EARLY_THRESHOLD_SECONDS,
                buy_type=_buy_type(loadout_value),
                is_high_value=round_number in high_value_by_game[game_id],
            )
        )
    return out


def _test_conditioning(
    rows: list[ZoneRow], early_rows: list[ZoneRow], zone: str
) -> tuple[str, str]:
    """H3: are this zone's early concessions concentrated in high-value rounds?

    Compares the high-value rate among `early_rows` (already filtered to
    this zone) against the high-value rate among every other round in the
    sample, via the same exact Fisher test used for H4. A concentration
    here is *consistent with* deliberate conditioning -- it is also exactly
    what a team that plays worse under pressure for unrelated reasons would
    produce, so the verdict says "evidence_consistent_with", never
    "confirmed".
    """
    if len(early_rows) < MIN_ZONE_SAMPLE:
        return (
            "ABSTAIN",
            f"only {len(early_rows)} early concessions in {zone}, below the "
            f"{MIN_ZONE_SAMPLE}-round floor for testing high-value concentration",
        )

    a = sum(1 for r in early_rows if r.is_high_value)
    b = len(early_rows) - a
    # Filtered by condition (zone + early), not by `r not in early_rows`: this
    # gives the same answer today, since early_rows is always exactly the
    # subset of `rows` matching that condition, but it stays correct without
    # relying on that invariant holding at every call site.
    rest = [r for r in rows if not (r.zone == zone and r.early)]
    c = sum(1 for r in rest if r.is_high_value)
    d = len(rest) - c

    p_value = fisher_exact_two_sided(a, b, c, d)
    rate_in = Fraction(a, len(early_rows))
    rate_out = Fraction(c, len(rest)) if rest else Fraction(0)

    if rate_in > rate_out and p_value <= SIGNIFICANT_P:
        return (
            "evidence_consistent_with",
            f"{a}/{len(early_rows)} early concessions in {zone} are high-value rounds "
            f"(map/series point or overtime), versus {c}/{len(rest)} in the rest of the "
            f"sample, p={p_value} <= {SIGNIFICANT_P} two-sided exact -- consistent with "
            "deliberate conditioning, but equally consistent with the defense simply "
            "playing worse under pressure; this test cannot tell those apart",
        )
    return (
        "ABSTAIN",
        f"high-value concentration among {zone}'s early concessions ({a}/{len(early_rows)}) "
        f"isn't distinguishable from the baseline rate ({c}/{len(rest)}) at p={p_value}",
    )


def evaluate(con: duckdb.DuckDBPyConnection, focus_team_name: str) -> dict:
    """Run the site-concession test for one team's Lotus defense rounds.

    Returns a payload ready for `niven.engine.canonical.seal` -- every
    number in it is an int, a str, or a Fraction-as-[numerator,
    denominator] pair, never a float.
    """
    rows = _fetch_defense_rounds(con, focus_team_name)
    zones = sorted({r.zone for r in rows})

    zone_findings: dict[str, dict] = {}
    for zone in zones:
        in_zone = [r for r in rows if r.zone == zone]
        out_zone = [r for r in rows if r.zone != zone]
        a = sum(1 for r in in_zone if r.early)
        b = len(in_zone) - a
        c = sum(1 for r in out_zone if r.early)
        d = len(out_zone) - c

        if len(in_zone) < MIN_ZONE_SAMPLE:
            zone_findings[zone] = {
                "n_rounds": len(in_zone),
                "n_early": a,
                "h4_noise": "ABSTAIN",
                "h4_reason": f"only {len(in_zone)} rounds with a plant in this zone, "
                f"below the {MIN_ZONE_SAMPLE}-round floor for any exact test to mean anything",
            }
            continue

        p_value = fisher_exact_two_sided(a, b, c, d)
        rate_in = Fraction(a, len(in_zone))
        rate_out = Fraction(c, len(out_zone)) if out_zone else Fraction(0)
        significant = p_value <= SIGNIFICANT_P
        disproportionate_early = significant and rate_in > rate_out
        defended_longer = significant and rate_in < rate_out

        early_rows = [r for r in in_zone if r.early]
        buy_counts = {
            bt: sum(1 for r in early_rows if r.buy_type == bt)
            for bt in ("full_buy", "force_buy", "eco", "unknown")
        }

        if disproportionate_early:
            h4_verdict = "evidence_against"
            h4_reason = (
                f"early-concession rate in {zone} ({a}/{len(in_zone)}) is higher than the "
                f"rest of the map ({c}/{len(out_zone)}), p={p_value} <= {SIGNIFICANT_P} "
                "two-sided exact -- not explained by chance alone at this sample size"
            )
            if buy_counts["full_buy"] > 0 and buy_counts["full_buy"] >= buy_counts["eco"]:
                h2_verdict = "evidence_against"
                h2_reason = (
                    f"{buy_counts['full_buy']} of {len(early_rows)} early concessions in "
                    f"{zone} happened on full-buy rounds -- not purely a resource-saving "
                    "pattern, since a fully-bought defense has no credits reason to not "
                    "contest the zone"
                )
            else:
                h2_verdict = "ABSTAIN"
                h2_reason = (
                    f"early concessions in {zone} skew toward eco/force-buy rounds "
                    f"({buy_counts}); consistent with resource-saving but not distinguished "
                    "from weakness or conditioning without more observations"
                )

            h3_verdict, h3_reason = _test_conditioning(rows, early_rows, zone)
            defended_longer_note = None
        elif defended_longer:
            # A real, significant pattern -- just not the one H1-H4 here were built to
            # test. The question this test set out to answer ("is a zone conceded
            # early") doesn't apply when the zone is held *longer* than the map
            # average; that's a different, mirror-image question (why is this zone
            # defended harder?) that this module doesn't have a hypothesis set for.
            # Surfacing it rather than folding it into an uninformative ABSTAIN.
            h4_verdict = "ABSTAIN"
            h4_reason = (
                f"{zone} is held significantly *longer* than the rest of the map "
                f"({a}/{len(in_zone)} early vs {c}/{len(out_zone)}, p={p_value} "
                f"<= {SIGNIFICANT_P}) -- that's a real pattern, but it's the opposite "
                "of concession, so H1-H4 here (built for early concession) don't apply"
            )
            h2_verdict = "ABSTAIN"
            h2_reason = "not applicable: this zone isn't conceded early, it's defended longer"
            h3_verdict = "ABSTAIN"
            h3_reason = "not applicable: this zone isn't conceded early, it's defended longer"
            defended_longer_note = (
                f"{zone} resists significantly longer than the map average "
                f"({a}/{len(in_zone)} early vs {c}/{len(out_zone)} elsewhere, "
                f"p={p_value}) -- worth a coaching note on its own, outside this test's scope"
            )
        else:
            h4_verdict = "ABSTAIN"
            h4_reason = (
                f"{zone}'s early-concession rate ({a}/{len(in_zone)}) isn't distinguishable "
                f"from the rest of the map ({c}/{len(out_zone)}) at p={p_value} -- "
                "noise remains a live explanation"
            )
            h2_verdict = "ABSTAIN"
            h2_reason = "H4 (noise) wasn't ruled out, so testing H2 against it is premature"
            h3_verdict = "ABSTAIN"
            h3_reason = "H4 (noise) wasn't ruled out, so testing H3 against it is premature"
            defended_longer_note = None

        zone_findings[zone] = {
            "n_rounds": len(in_zone),
            "n_early": a,
            "early_buy_types": buy_counts,
            "fisher_p_value": [str(p_value.numerator), str(p_value.denominator)],
            "h4_noise": h4_verdict,
            "h4_reason": h4_reason,
            "h2_resource_saving": h2_verdict,
            "h2_reason": h2_reason,
            "h1_weakness": "ABSTAIN",
            "h1_reason": "no skill baseline independent of this team is available in this dataset",
            "h3_conditioning": h3_verdict,
            "h3_reason": h3_reason,
            "defended_longer_than_baseline": defended_longer_note,
        }

    return {
        "question": "site_concession",
        "map": "lotus",
        "focus_team_name": focus_team_name,
        "early_threshold_seconds": EARLY_THRESHOLD_SECONDS,
        "total_defense_rounds_with_plant": len(rows),
        "zones": zone_findings,
    }
