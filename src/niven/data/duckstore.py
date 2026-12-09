"""Write extracted `GameInfo`/`RoundRecord` rows into a local DuckDB file.

The database file itself is a derivative of the licensed GRID data and must
never be committed (see `.gitignore`); it exists purely as a local, queryable
cache that DataGrip and the hypothesis engine both read.
"""

from __future__ import annotations

from pathlib import Path

import duckdb

from niven.data.ability_casts import AbilityCastRecord
from niven.data.rounds import GameInfo, RoundRecord

_SCHEMA = """
CREATE TABLE IF NOT EXISTS games (
    series_id       VARCHAR,
    game_id         VARCHAR PRIMARY KEY,
    map_name        VARCHAR,
    patch           VARCHAR,
    started_at      VARCHAR,
    bounds_min_x    DOUBLE,
    bounds_min_y    DOUBLE,
    bounds_max_x    DOUBLE,
    bounds_max_y    DOUBLE
);

CREATE TABLE IF NOT EXISTS rounds (
    series_id               VARCHAR,
    game_id                 VARCHAR,
    round_number            INTEGER,
    round_segment_id        VARCHAR,
    focus_team_id           VARCHAR,
    focus_team_name         VARCHAR,
    focus_side              VARCHAR,
    focus_won               BOOLEAN,
    focus_win_type          VARCHAR,
    focus_money             INTEGER,
    focus_loadout_value     INTEGER,
    focus_net_worth         INTEGER,
    opponent_team_id        VARCHAR,
    opponent_team_name      VARCHAR,
    opponent_side           VARCHAR,
    opponent_money          INTEGER,
    opponent_loadout_value  INTEGER,
    opponent_net_worth      INTEGER,
    focus_operator_holder_id VARCHAR,
    focus_operator_x        DOUBLE,
    focus_operator_y        DOUBLE,
    plant_player_id         VARCHAR,
    plant_x                 DOUBLE,
    plant_y                 DOUBLE,
    plant_occurred_at       VARCHAR,
    live_start_at           VARCHAR,
    round_end_occurred_at   VARCHAR,
    PRIMARY KEY (game_id, round_number)
);

CREATE TABLE IF NOT EXISTS ability_casts (
    series_id    VARCHAR,
    game_id      VARCHAR,
    round_number INTEGER,
    team_id      VARCHAR,
    team_name    VARCHAR,
    side         VARCHAR,
    player_id    VARCHAR,
    ability      VARCHAR,
    zone         VARCHAR,
    occurred_at  VARCHAR
);
"""


def open_store(db_path: Path | str) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect(str(db_path))
    con.execute(_SCHEMA)
    return con


def write_games(con: duckdb.DuckDBPyConnection, games: list[GameInfo]) -> None:
    if not games:
        return
    con.executemany(
        "INSERT OR REPLACE INTO games VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                g.series_id,
                g.game_id,
                g.map_name,
                g.patch,
                g.started_at,
                g.bounds_min_x,
                g.bounds_min_y,
                g.bounds_max_x,
                g.bounds_max_y,
            )
            for g in games
        ],
    )


def write_rounds(con: duckdb.DuckDBPyConnection, rounds: list[RoundRecord]) -> None:
    if not rounds:
        return
    con.executemany(
        "INSERT OR REPLACE INTO rounds VALUES"
        " (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r.series_id,
                r.game_id,
                r.round_number,
                r.round_segment_id,
                r.focus_team_id,
                r.focus_team_name,
                r.focus_side,
                r.focus_won,
                r.focus_win_type,
                r.focus_money,
                r.focus_loadout_value,
                r.focus_net_worth,
                r.opponent_team_id,
                r.opponent_team_name,
                r.opponent_side,
                r.opponent_money,
                r.opponent_loadout_value,
                r.opponent_net_worth,
                r.focus_operator_holder_id,
                r.focus_operator_x,
                r.focus_operator_y,
                r.plant_player_id,
                r.plant_x,
                r.plant_y,
                r.plant_occurred_at,
                r.live_start_at,
                r.round_end_occurred_at,
            )
            for r in rounds
        ],
    )


def write_ability_casts(con: duckdb.DuckDBPyConnection, casts: list[AbilityCastRecord]) -> None:
    if not casts:
        return
    con.executemany(
        "INSERT INTO ability_casts VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                c.series_id,
                c.game_id,
                c.round_number,
                c.team_id,
                c.team_name,
                c.side,
                c.player_id,
                c.ability,
                c.zone,
                c.occurred_at,
            )
            for c in casts
        ],
    )
