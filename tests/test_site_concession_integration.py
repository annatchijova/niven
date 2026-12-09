"""End-to-end tests for `evaluate()` against a synthetic in-memory DuckDB.

Exercises the full path (DB -> zone classification -> Fisher test -> H2/H3
-> sealed verdict), not just the pure helper functions, because the
`defended_longer` branch (a zone held significantly longer than the map
average, the opposite of concession) was only caught by looking at real
output, not by a unit test -- so it gets direct coverage here rather than
staying exercised only by chance against whatever the real dataset shows.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import duckdb
import pytest

from niven.data.duckstore import _SCHEMA, write_games, write_rounds
from niven.data.rounds import GameInfo, RoundRecord
from niven.engine.canonical import NonCanonicalValueError, seal
from niven.engine.site_concession import evaluate

_SOUTH_Y = -5000.0  # inside the "south" zone (see niven.engine.zones)
_NORTH_Y = 6000.0  # inside the "north" zone


def _iso(base: datetime, seconds: float) -> str:
    return (base + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def _round(game_id, n, plant_y, time_to_plant, loadout_value, focus_won=True):
    base = datetime(2026, 1, 1, tzinfo=UTC)
    live_start = _iso(base, n * 200)
    plant_at = _iso(base, n * 200 + time_to_plant)
    return RoundRecord(
        series_id="synthetic",
        game_id=game_id,
        round_number=n,
        round_segment_id=f"round-{n}",
        focus_team_id="T1",
        focus_team_name="TestTeam",
        focus_side="defender",
        focus_won=focus_won,
        focus_win_type=None,
        focus_money=1000,
        focus_loadout_value=loadout_value,
        focus_net_worth=loadout_value + 1000,
        opponent_team_id="T2",
        opponent_team_name="OtherTeam",
        opponent_side="attacker",
        opponent_money=1000,
        opponent_loadout_value=18000,
        opponent_net_worth=19000,
        focus_operator_holder_id=None,
        focus_operator_x=None,
        focus_operator_y=None,
        plant_player_id="p1",
        plant_x=7000.0,
        plant_y=plant_y,
        plant_occurred_at=plant_at,
        live_start_at=live_start,
        round_end_occurred_at=_iso(base, n * 200 + time_to_plant + 10),
    )


def _build_db(con: duckdb.DuckDBPyConnection, rounds: list[RoundRecord]) -> None:
    write_games(
        con,
        [
            GameInfo(
                series_id="synthetic",
                game_id="g1",
                map_name="lotus",
                patch="1.0",
                started_at="2026-01-01T00:00:00.000Z",
                bounds_min_x=0,
                bounds_min_y=-6000,
                bounds_max_x=12000,
                bounds_max_y=7000,
            )
        ],
    )
    write_rounds(con, rounds)


def _full_rounds() -> list[RoundRecord]:
    rounds = []
    # South: 15 rounds, all late plants (90s, well above the 54s threshold).
    for n in range(1, 16):
        rounds.append(_round("g1", n, _SOUTH_Y, time_to_plant=90.0, loadout_value=16000))
    # North: 15 rounds, all early plants (20s).
    for n in range(16, 31):
        rounds.append(_round("g1", n, _NORTH_Y, time_to_plant=20.0, loadout_value=16000))
    return rounds


def _evaluate(rounds: list[RoundRecord]) -> dict:
    con = duckdb.connect(":memory:")
    try:
        con.execute(_SCHEMA)
        _build_db(con, rounds)
        return evaluate(con, "TestTeam")
    finally:
        con.close()


def _contains_float(value) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_contains_float(key) or _contains_float(item) for key, item in value.items())
    if isinstance(value, (list, tuple)):
        return any(_contains_float(item) for item in value)
    return False


def test_defended_longer_surfaces_instead_of_collapsing_to_an_uninformative_abstain():
    """South held well past the early threshold; north conceded fast and often."""
    rounds = _full_rounds()
    verdict = _evaluate(rounds)

    south = verdict["zones"]["south"]
    north = verdict["zones"]["north"]

    assert south["defended_longer_than_baseline"] is not None
    assert south["h4_noise"] == "ABSTAIN"
    assert south["h2_resource_saving"] == "ABSTAIN"
    assert south["h3_conditioning"] == "ABSTAIN"

    assert north["h4_noise"] == "evidence_against"
    assert north["defended_longer_than_baseline"] is None

    # Inserting the same observations in reverse order must preserve the seal.
    assert seal(_evaluate(list(reversed(rounds)))) == seal(verdict)


def test_seal_reproduces_across_fresh_processes_and_hash_seeds():
    expected_digest = seal(_evaluate(_full_rounds()))["sha256"]
    project_root = Path(__file__).resolve().parents[1]
    test_directory = Path(__file__).resolve().parent
    python_paths = [
        str(project_root / "src"),
        str(test_directory),
        *(path for path in sys.path if path),
    ]
    base_env = os.environ.copy()
    base_env["PYTHONPATH"] = os.pathsep.join(dict.fromkeys(python_paths))
    child_script = """
from test_site_concession_integration import _evaluate, _full_rounds
from niven.engine.canonical import seal

print(seal(_evaluate(_full_rounds()))["sha256"])
"""

    digests = []
    for seed in ("0", "1", "4242"):
        child_env = base_env.copy()
        child_env["PYTHONHASHSEED"] = seed
        result = subprocess.run(
            [sys.executable, "-c", child_script],
            check=True,
            capture_output=True,
            cwd=project_root,
            env=child_env,
            text=True,
            timeout=60,
        )
        digests.append(result.stdout.strip())

    assert digests == [expected_digest] * 3


def test_float_coordinates_are_classified_before_the_verdict_is_sealed():
    verdict = _evaluate(_full_rounds())

    assert not _contains_float(verdict)

    verdict["zones"]["south"]["plant_y"] = _SOUTH_Y
    with pytest.raises(NonCanonicalValueError, match="bare float"):
        seal(verdict)


def test_small_sample_zone_abstains_without_crashing():
    rounds = [_round("g1", n, _SOUTH_Y, time_to_plant=30.0, loadout_value=16000) for n in range(1, 4)]
    con = duckdb.connect(":memory:")
    con.execute(_SCHEMA)
    _build_db(con, rounds)

    verdict = evaluate(con, "TestTeam")

    assert verdict["zones"]["south"]["h4_noise"] == "ABSTAIN"
    assert "below the" in verdict["zones"]["south"]["h4_reason"]
