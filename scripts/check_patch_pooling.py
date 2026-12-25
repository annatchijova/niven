"""Compare plant geometry and timing between early and late patches.

This is a read-only diagnostic over the local NIVEN DuckDB. It compares 10.x
against 13.x on each map's configured plant-position axis; it does not test
internal zone boundaries or tactical-meta stability.
"""

from __future__ import annotations

import argparse
import itertools
import random
import statistics
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import duckdb

from niven.data.paths import niven_db_path
from niven.engine.zones import map_axis, supported_maps

# Read per map from the single derivation in `niven.engine.zones`, so this
# diagnostic cannot drift onto a coordinate the engines do not use.
MAP_AXES = {map_name: map_axis(map_name) for map_name in supported_maps()}
PERMUTATION_SEED = 20261211
PERMUTATION_ITERATIONS = 20_000
ALPHA = 0.05
MIN_SERIES_PER_GROUP = 3


@dataclass(frozen=True)
class PlantSample:
    map_name: str
    patch: str | None
    series_id: str | None
    game_id: str
    teams: tuple[str, ...]
    axis_value: float | None
    seconds: float | None


def patch_period(patch: str | None) -> str | None:
    if patch is None:
        return None
    if patch.startswith("10."):
        return "early"
    if patch.startswith("13."):
        return "late"
    return None


def median_permutation_p_value(
    early: list[float], late: list[float], *, seed: int, iterations: int
) -> float:
    """Return a seeded, row-level Monte Carlo p-value for a median difference."""
    if not early or not late:
        raise ValueError("both patch groups need at least one plant time")
    if iterations < 1:
        raise ValueError("iterations must be positive")

    observed = abs(statistics.median(early) - statistics.median(late))
    pooled = early + late
    rng = random.Random(seed)
    extreme = 0
    for _ in range(iterations):
        permuted = pooled.copy()
        rng.shuffle(permuted)
        difference = abs(
            statistics.median(permuted[: len(early)])
            - statistics.median(permuted[len(early) :])
        )
        extreme += difference >= observed
    return (extreme + 1) / (iterations + 1)


def exact_series_permutation_p_value(
    early_by_series: dict[str, list[float]], late_by_series: dict[str, list[float]]
) -> float:
    """Permute series labels exactly, using each series' median plant time."""
    if not early_by_series or not late_by_series:
        raise ValueError("both patch groups need at least one series")

    early = [statistics.median(values) for values in early_by_series.values()]
    late = [statistics.median(values) for values in late_by_series.values()]
    pooled = early + late
    early_count = len(early)
    observed = abs(statistics.median(early) - statistics.median(late))
    assignments = itertools.combinations(range(len(pooled)), early_count)
    extreme = total = 0
    for selected in assignments:
        selected_indices = set(selected)
        permuted_early = [value for index, value in enumerate(pooled) if index in selected_indices]
        permuted_late = [value for index, value in enumerate(pooled) if index not in selected_indices]
        difference = abs(statistics.median(permuted_early) - statistics.median(permuted_late))
        extreme += difference >= observed
        total += 1
    return extreme / total


def time_check_status(
    row_p: float | None,
    series_p: float | None,
    early_series_count: int,
    late_series_count: int,
) -> str:
    if row_p is None or series_p is None:
        return "WARN"
    if series_p < ALPHA:
        return "FAIL"
    if row_p < ALPHA or min(early_series_count, late_series_count) < MIN_SERIES_PER_GROUP:
        return "WARN"
    return "PASS"


def load_samples(con: duckdb.DuckDBPyConnection) -> list[PlantSample]:
    map_placeholders = ", ".join("?" for _ in MAP_AXES)
    rows = con.execute(
        f"""
        SELECT lower(g.map_name), g.patch, r.series_id, r.game_id,
               r.focus_team_name, r.opponent_team_name, r.plant_x, r.plant_y,
               date_diff(
                   'millisecond',
                   TRY_CAST(r.live_start_at AS TIMESTAMPTZ),
                   TRY_CAST(r.plant_occurred_at AS TIMESTAMPTZ)
               ) / 1000.0
        FROM games g
        JOIN rounds r USING (game_id)
        WHERE lower(g.map_name) IN ({map_placeholders})
          AND r.plant_occurred_at IS NOT NULL
        ORDER BY lower(g.map_name), g.patch, r.series_id, r.game_id, r.round_number
        """,
        list(MAP_AXES),
    ).fetchall()

    samples = []
    for map_name, patch, series_id, game_id, focus_team, opponent, plant_x, plant_y, seconds in rows:
        teams = tuple(sorted({name for name in (focus_team, opponent) if name}))
        axis_value = plant_y if MAP_AXES[map_name] == "y" else plant_x
        samples.append(
            PlantSample(
                map_name=map_name,
                patch=patch,
                series_id=series_id,
                game_id=game_id,
                teams=teams,
                axis_value=axis_value,
                seconds=seconds,
            )
        )
    return samples


def _usable(sample: PlantSample) -> bool:
    return sample.axis_value is not None and sample.seconds is not None


def _series_times(samples: list[PlantSample]) -> dict[str, list[float]]:
    grouped: dict[str, list[float]] = defaultdict(list)
    for sample in samples:
        if sample.seconds is not None:
            series_key = sample.series_id or sample.game_id
            grouped[series_key].append(sample.seconds)
    return dict(grouped)


def _range(samples: list[PlantSample]) -> tuple[float, float] | None:
    values = [sample.axis_value for sample in samples if sample.axis_value is not None]
    if not values:
        return None
    return min(values), max(values)


def _describe_map(map_name: str, samples: list[PlantSample]) -> None:
    print(f"\n{map_name.title()} (axis={MAP_AXES[map_name]})")
    map_samples = [sample for sample in samples if sample.map_name == map_name]
    patches: dict[str, list[PlantSample]] = defaultdict(list)
    for sample in map_samples:
        patches[sample.patch or "(missing patch)"].append(sample)

    for patch, patch_samples in sorted(patches.items()):
        usable_count = sum(_usable(sample) for sample in patch_samples)
        games = {sample.game_id for sample in patch_samples}
        teams = sorted({team for sample in patch_samples for team in sample.teams})
        print(
            f"  patch {patch}: n={usable_count} plants, games={len(games)}, "
            f"teams={', '.join(teams) or '(unknown)'}"
        )

    groups = {
        period: [
            sample
            for sample in map_samples
            if patch_period(sample.patch) == period and _usable(sample)
        ]
        for period in ("early", "late")
    }
    early_range = _range(groups["early"])
    late_range = _range(groups["late"])
    if early_range is None or late_range is None:
        print("  outer-coordinate range: WARN (one comparison group has no usable positions)")
    else:
        overlap = max(early_range[0], late_range[0]) <= min(early_range[1], late_range[1])
        status = "PASS" if overlap else "FAIL"
        print(
            f"  outer-coordinate range: {status}; 10.x=[{early_range[0]:.3f}, "
            f"{early_range[1]:.3f}], 13.x=[{late_range[0]:.3f}, {late_range[1]:.3f}], "
            f"endpoint deltas=({abs(early_range[0] - late_range[0]):.3f}, "
            f"{abs(early_range[1] - late_range[1]):.3f})"
        )

    early_times = [sample.seconds for sample in groups["early"] if sample.seconds is not None]
    late_times = [sample.seconds for sample in groups["late"] if sample.seconds is not None]
    early_series = _series_times(groups["early"])
    late_series = _series_times(groups["late"])
    early_teams = sorted({team for sample in groups["early"] for team in sample.teams})
    late_teams = sorted({team for sample in groups["late"] for team in sample.teams})
    if not early_times or not late_times:
        print("  plant-time comparison: WARN (one comparison group has no usable times)")
        return

    row_p = median_permutation_p_value(
        early_times,
        late_times,
        seed=PERMUTATION_SEED,
        iterations=PERMUTATION_ITERATIONS,
    )
    series_p = exact_series_permutation_p_value(early_series, late_series)
    status = time_check_status(row_p, series_p, len(early_series), len(late_series))
    print(
        f"  plant time: {status}; 10.x n={len(early_times)} plants/{len(early_series)} series, "
        f"median={statistics.median(early_times):.4f}s, max={max(early_times):.3f}s; "
        f"13.x n={len(late_times)} plants/{len(late_series)} series, "
        f"median={statistics.median(late_times):.4f}s, max={max(late_times):.3f}s"
    )
    print(
        f"    row-level Monte Carlo p={row_p:.4f} (seed={PERMUTATION_SEED}, "
        f"iterations={PERMUTATION_ITERATIONS}); series-block exact p={series_p:.4f}"
    )
    print(f"    10.x teams: {', '.join(early_teams) or '(unknown)'}")
    print(f"    13.x teams: {', '.join(late_teams) or '(unknown)'}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=niven_db_path())
    args = parser.parse_args()

    con = duckdb.connect(str(args.database), read_only=True)
    try:
        samples = load_samples(con)
    finally:
        con.close()

    print(f"Database: {args.database} (read-only)")
    print("Comparison: patches 10.x vs 13.x; time status is not an equivalence claim.")
    for map_name in MAP_AXES:
        _describe_map(map_name, samples)
    print("\nGeometry PASS means only that the outer coordinate ranges overlap.")
    print(
        "Time WARN means row- and series-level tests disagree or either group has fewer "
        f"than {MIN_SERIES_PER_GROUP} series; FAIL means series-level p < 0.05."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())