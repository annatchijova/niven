"""Tests the README's actual claim: the *same* zone conceded, round after round.

`site_concession.py` tests a marginal rate -- is zone Z's early-concession
rate higher than the rest of the map, pooled across every round. That is a
different question from "do they keep giving up the same zone in a row,"
which is about the *order* of a game's zone sequence, not just its
frequencies. A team can have a perfectly ordinary marginal rate for a zone
and still concede it in long, suspicious streaks within individual maps --
exactly what a marginal test cannot see and a real Leviatan game shows:
sequence N S S S S S N M S N has a 5-long run of "S" that a frequency count
alone would never surface.

The null model: within one game, the order of that game's own zone labels
is exchangeable -- every distinct arrangement of the same multiset of
zones (e.g. 3 N's, 6 S's, 1 M) is equally likely. Fewer runs than a typical
random arrangement means the zones clustered into streaks more than chance
would produce. The p-value is computed by enumerating every distinct
arrangement exactly -- no normal approximation, no float -- which is only
tractable because a single map's round count is small (the same reason
this project didn't reach for scipy or R: see the language-selection
decision and `exact_stats.py`).
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from math import comb, factorial

import duckdb

from niven.engine.zones import zone_for

MIN_SEQUENCE_LEN = 4
MAX_ARRANGEMENTS = 200_000  # guards against an expensive exact enumeration; ABSTAIN instead
SIGNIFICANT_P = Fraction(1, 20)


def count_runs(seq: tuple[str, ...]) -> int:
    """Number of maximal blocks of consecutive identical labels."""
    if not seq:
        return 0
    runs = 1
    for i in range(1, len(seq)):
        if seq[i] != seq[i - 1]:
            runs += 1
    return runs


def longest_run(seq: tuple[str, ...]) -> tuple[str, int]:
    """(label, length) of the longest block of consecutive identical labels.

    A tie is broken by whichever block appears first -- documented, not
    hidden, since "the longest streak" is otherwise ambiguous when two
    zones tie. Exists mainly so this number is an explicit, sealed field
    rather than something a narrator has to count off the raw `sequence`
    itself -- which is exactly the count a weak local model got wrong in
    this project's own session (see `niven.narrator.fidelity`).
    """
    if not seq:
        return "", 0
    best_label, best_len = seq[0], 1
    current_label, current_len = seq[0], 1
    for label in seq[1:]:
        if label == current_label:
            current_len += 1
        else:
            current_label, current_len = label, 1
        if current_len > best_len:
            best_label, best_len = current_label, current_len
    return best_label, best_len


def _multinomial_coefficient(counts: Counter) -> int:
    n = sum(counts.values())
    denom = 1
    for c in counts.values():
        denom *= factorial(c)
    return factorial(n) // denom


def distinct_permutations(seq: tuple[str, ...]) -> Iterator[tuple[str, ...]]:
    """Every distinct arrangement of `seq`'s multiset, each yielded exactly once."""
    counts = Counter(seq)
    symbols = sorted(counts)
    n = len(seq)

    def backtrack(remaining: dict[str, int], prefix: list[str]) -> Iterator[tuple[str, ...]]:
        if len(prefix) == n:
            yield tuple(prefix)
            return
        for s in symbols:
            if remaining[s] > 0:
                remaining[s] -= 1
                prefix.append(s)
                yield from backtrack(remaining, prefix)
                prefix.pop()
                remaining[s] += 1

    yield from backtrack(dict(counts), [])


def clustering_p_value(seq: tuple[str, ...]) -> Fraction | None:
    """P(a random arrangement of this game's own zones has <= this many runs).

    A small value means the observed sequence is clustered into streaks
    more than chance would produce under exchangeable order. Returns None
    (not a verdict -- a refusal to compute) if the exact enumeration would
    be too expensive; the caller is responsible for turning that into an
    explicit ABSTAIN rather than skipping it silently.
    """
    counts = Counter(seq)
    total = _multinomial_coefficient(counts)
    if total > MAX_ARRANGEMENTS:
        return None

    observed = count_runs(seq)
    favorable = sum(1 for perm in distinct_permutations(seq) if count_runs(perm) <= observed)
    return Fraction(favorable, total)


def _fetch_zone_sequences(
    con: duckdb.DuckDBPyConnection,
    focus_team_name: str,
    map_name: str,
    only_game_ids: frozenset[str] | None = None,
) -> dict[str, tuple[str, ...]]:
    query = """
        SELECT r.game_id, r.round_number, r.plant_x, r.plant_y
        FROM rounds r JOIN games g ON r.game_id = g.game_id
        WHERE g.map_name = ?
          AND r.focus_side = 'defender'
          AND r.focus_team_name = ?
          AND r.plant_x IS NOT NULL
    """
    params: list = [map_name, focus_team_name]
    if only_game_ids is not None:
        placeholders = ", ".join("?" for _ in only_game_ids)
        query += f" AND r.game_id IN ({placeholders})"
        params.extend(only_game_ids)
    query += " ORDER BY r.game_id, r.round_number"
    rows = con.execute(query, params).fetchall()

    sequences: dict[str, list[str]] = {}
    for game_id, _round_number, plant_x, plant_y in rows:
        sequences.setdefault(game_id, []).append(zone_for(map_name, plant_x, plant_y))
    return {game_id: tuple(zones) for game_id, zones in sequences.items()}


def evaluate(
    con: duckdb.DuckDBPyConnection,
    focus_team_name: str,
    map_name: str = "lotus",
    only_game_ids: frozenset[str] | None = None,
) -> dict:
    """Per-game exact clustering test, for one team's defense rounds on `map_name`.

    Each game is tested on its own, against its *own* zone counts as the
    null -- not pooled across games or maps, which would mix patches,
    opponents, and map-halves into one misleading number (the same caution
    `f1-valorant-inteligencia-competitiva.md` §7 raises about aggregating
    across patches).

    `only_game_ids`, when given, restricts the test to that subset of
    games -- see `niven.engine.exposure`.
    """
    sequences = _fetch_zone_sequences(con, focus_team_name, map_name, only_game_ids)

    # Pass 1: find every game that actually gets a real exact test (as opposed
    # to an ABSTAIN for being too short, or too expensive to enumerate), before
    # deciding significance for any of them. Testing N games independently at
    # the nominal alpha=0.05 each means the chance that *some* game clears it
    # by pure chance is roughly 1-(0.95)^N, not 5% -- a classic multiple-
    # comparisons inflation this project's own session walked into (a result
    # first reported as a real finding at p=0.023 across 16 real tests does
    # not survive this correction: 0.023 > 0.05/16). The Bonferroni-corrected
    # threshold below is conservative but auditable, which matters more here
    # than statistical power.
    p_values: dict[str, Fraction] = {}
    abstain_reasons: dict[str, str] = {}
    for game_id, seq in sequences.items():
        if len(seq) < MIN_SEQUENCE_LEN or len(set(seq)) < 2:
            abstain_reasons[game_id] = (
                f"only {len(seq)} plants with {len(set(seq))} distinct zone(s) -- "
                "too short, or only one zone ever appears, for a clustering test to mean anything"
            )
            continue
        p_value = clustering_p_value(seq)
        if p_value is None:
            abstain_reasons[game_id] = (
                f"exact enumeration would exceed {MAX_ARRANGEMENTS} arrangements "
                "for this game's zone counts -- refusing to approximate"
            )
            continue
        p_values[game_id] = p_value

    n_tests = len(p_values)
    corrected_alpha = SIGNIFICANT_P / n_tests if n_tests else SIGNIFICANT_P

    # Pass 2: decide significance for every actually-tested game against the
    # corrected threshold.
    games: dict[str, dict] = {}
    for game_id, seq in sequences.items():
        if game_id in abstain_reasons:
            games[game_id] = {"sequence": list(seq), "verdict": "ABSTAIN", "reason": abstain_reasons[game_id]}
            continue

        p_value = p_values[game_id]
        observed_runs = count_runs(seq)
        if p_value <= corrected_alpha:
            streak_zone, streak_len = longest_run(seq)
            games[game_id] = {
                "sequence": list(seq),
                "n_rounds": len(seq),
                "observed_runs": observed_runs,
                "longest_streak_zone": streak_zone,
                "longest_streak": streak_len,
                "p_value": [str(p_value.numerator), str(p_value.denominator)],
                "verdict": "evidence_of_clustering",
                "reason": f"{observed_runs} runs across {len(seq)} plants is clustered beyond "
                f"chance (p={p_value} <= {corrected_alpha} Bonferroni-corrected across "
                f"{n_tests} games tested, nominal alpha {SIGNIFICANT_P}, exact against every "
                "distinct arrangement of this game's own zone counts) -- the same zone repeats "
                "in a row more than an exchangeable order would produce. The longest streak is "
                f"{streak_len} consecutive plants in zone {streak_zone}. This says nothing "
                "about why: weakness, resource-saving, conditioning, and noise concentrated in "
                "one map are all still open.",
            }
        else:
            games[game_id] = {
                "sequence": list(seq),
                "n_rounds": len(seq),
                "observed_runs": observed_runs,
                "p_value": [str(p_value.numerator), str(p_value.denominator)],
                "verdict": "ABSTAIN",
                "reason": f"{observed_runs} runs across {len(seq)} plants isn't distinguishable "
                f"from a random arrangement of this game's own zone counts at p={p_value} "
                f"(corrected threshold {corrected_alpha} across {n_tests} games tested)",
            }

    return {
        "question": "zone_repetition",
        "map": map_name,
        "focus_team_name": focus_team_name,
        "n_games_tested": len(games),
        "n_real_tests": n_tests,
        "bonferroni_alpha": [str(corrected_alpha.numerator), str(corrected_alpha.denominator)],
        "games": games,
    }
