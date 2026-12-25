"""Canonical round extraction from a GRID VALORANT event feed.

Scope and the evidence behind it (verified against real feed files in this
project's session, not assumed from the starter README):

- The three event types this module reads (``round-ended-freezetime``,
  ``player-completed-plantBomb``, ``game-ended-round``) carry a full state
  snapshot (``includesFullState: true``) every time, across every series
  checked. That means no generic partial-state merger is needed for this
  extractor -- each of these events is self-contained.
- ``seriesState["games"][-1]`` is always the map currently being played: a
  finished map's entry stays in place and the next map is appended, verified
  across a map transition (fracture -> lotus) in series 2748746.
- A team's ``money`` / ``loadoutValue`` / ``netWorth`` fields are already the
  team-level aggregate (confirmed equal to the sum of its five players'
  fields) -- no need to sum player rows by hand.
- The spike's plant *position* is not on the ``player-completed-plantBomb``
  event itself; it has to be looked up by player ID in that same event's live
  game-state player list, which does carry ``position``.

No site label (A/B/C) is extracted. Naming a site from raw coordinates needs
a per-map zone calibration against the map image -- the exact step that cost
two prior hackathon entries (Spector, C9 StratOS) calibration bugs. The plant
position is kept as raw `{x, y}`; clustering or labeling it is the hypothesis
engine's job, downstream of this module, where it can be inspected and
falsified rather than hard-coded here.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from niven.data.feed import iter_events


@dataclass(frozen=True)
class GameInfo:
    series_id: str
    game_id: str
    map_name: str
    patch: str | None
    started_at: str | None
    bounds_min_x: float | None
    bounds_min_y: float | None
    bounds_max_x: float | None
    bounds_max_y: float | None


@dataclass(frozen=True)
class RoundRecord:
    series_id: str
    game_id: str
    round_number: int
    round_segment_id: str

    focus_team_id: str
    focus_team_name: str
    focus_side: str
    focus_won: bool
    focus_win_type: str | None
    focus_money: int | None
    focus_loadout_value: int | None
    focus_net_worth: int | None

    opponent_team_id: str
    opponent_team_name: str
    opponent_side: str
    opponent_money: int | None
    opponent_loadout_value: int | None
    opponent_net_worth: int | None

    focus_operator_holder_id: str | None
    focus_operator_x: float | None
    focus_operator_y: float | None
    """Position of whichever focus-team player is holding (equipped) an Operator,
    captured at the same freezetime-end moment as the economy snapshot. `None`
    when nobody on the focus team bought/equipped one this round. If more than
    one player somehow equips one in the same snapshot, the first one found in
    team order is kept -- not observed in practice, but documented rather than
    silently arbitrary.
    """

    plant_player_id: str | None
    plant_x: float | None
    plant_y: float | None
    plant_occurred_at: str | None

    live_start_at: str
    """When freezetime (the buy phase) ended -- the start of live, playable round time.

    Not the same as `round-started-freezetime`'s own timestamp, which only
    marks the start of the buy phase, not of actual play.
    """

    round_end_occurred_at: str


@dataclass
class _GameAccumulator:
    info: GameInfo | None = None
    pending_economy: dict[str, dict[str, Any]] = field(default_factory=dict)
    pending_operator: dict[str, tuple[str, float | None, float | None] | None] = field(
        default_factory=dict
    )
    pending_plant: tuple[str, float | None, float | None, str] | None = None
    freezetime_end_at: str | None = None
    round_counter: int = 0


def _team_economy(team: dict[str, Any]) -> dict[str, Any]:
    return {
        "money": team.get("money"),
        "loadoutValue": team.get("loadoutValue"),
        "netWorth": team.get("netWorth"),
    }


def _operator_holder(team: dict[str, Any]) -> tuple[str, float | None, float | None] | None:
    """The first player on `team` with an equipped "operator" inventory item."""
    for player in team.get("players", []):
        for item in player.get("inventory", {}).get("items", []):
            if item.get("id") == "operator" and item.get("equipped"):
                position = player.get("position") or {}
                return player["id"], position.get("x"), position.get("y")
    return None


def _game_info(series_id: str, game: dict[str, Any]) -> GameInfo:
    bounds = game.get("map", {}).get("bounds") or {}
    bmin = bounds.get("min") or {}
    bmax = bounds.get("max") or {}
    return GameInfo(
        series_id=series_id,
        game_id=game["id"],
        map_name=game.get("map", {}).get("name", ""),
        patch=(game.get("titleVersion") or {}).get("name"),
        started_at=game.get("startedAt"),
        bounds_min_x=bmin.get("x"),
        bounds_min_y=bmin.get("y"),
        bounds_max_x=bmax.get("x"),
        bounds_max_y=bmax.get("y"),
    )


def extract_games_and_rounds(
    path: Path | str, focus_team_ids: set[str]
) -> tuple[list[GameInfo], list[RoundRecord], list[str]]:
    """Extract per-game metadata and per-round records for the focus team(s).

    A game is kept only if one of its two teams is in ``focus_team_ids``.
    Both sides of a round are recorded either way: ``focus_*`` for the team
    of interest, ``opponent_*`` for the other one.

    Returns ``(games, rounds, anomalies)``. ``anomalies`` describes rounds
    that were seen in the feed but excluded: specifically, a round where
    ``round-ended-freezetime`` and ``game-ended-round`` land on the exact
    same timestamp has zero elapsed live play -- confirmed, by cross-
    checking against `meta/games.csv`, to be a technical/administrative
    artifact that GRID itself does not count toward the official score. It
    is excluded rather than silently kept, because a round with no buy-to-
    outcome play carries no tactical signal for the hypothesis engine and
    would corrupt its round counts.
    """
    games: dict[str, _GameAccumulator] = {}
    finished_rounds: list[RoundRecord] = []
    anomalies: list[str] = []
    rolled_back: set[str] = set()

    for event in iter_events(path):
        event_type = event["type"]
        if event_type == "series-!started-game":
            # A map started, abandoned after a technical issue, and replayed
            # under a new game id. The abandoned attempt's events stay in the
            # stream and GRID rolls them back with this event; `meta/games.csv`
            # and the final series state list only the game actually played.
            # Accumulating its rounds anyway puts abandoned play into the
            # dataset as if it had happened -- which it did, for ten rounds
            # across two series, until a box-score check found them.
            target = event.get("target") or {}
            if target.get("id"):
                rolled_back.add(target["id"])
            continue
        if event_type not in (
            "round-ended-freezetime",
            "player-completed-plantBomb",
            "game-ended-round",
        ):
            continue
        if not event.get("includesFullState"):
            # Verified not to happen for these three event types across the
            # series checked in this session -- if it ever does, skip rather
            # than extract from a partial (and therefore misleading) state.
            continue

        series_id = event["_seriesId"]
        game = event["seriesState"]["games"][-1]
        game_id = game["id"]
        team_ids = {team["id"] for team in game["teams"]}
        if not team_ids & focus_team_ids:
            continue

        acc = games.setdefault(game_id, _GameAccumulator())
        if acc.info is None:
            acc.info = _game_info(series_id, game)

        if event_type == "round-ended-freezetime":
            acc.pending_economy = {team["id"]: _team_economy(team) for team in game["teams"]}
            acc.pending_operator = {team["id"]: _operator_holder(team) for team in game["teams"]}
            acc.freezetime_end_at = event["_occurredAt"]

        elif event_type == "player-completed-plantBomb":
            actor_id = event["actor"]["id"]
            position = None
            for team in game["teams"]:
                for player in team["players"]:
                    if player["id"] == actor_id:
                        position = player.get("position")
                        break
            acc.pending_plant = (
                actor_id,
                position.get("x") if position else None,
                position.get("y") if position else None,
                event["_occurredAt"],
            )

        elif event_type == "game-ended-round":
            if event["_occurredAt"] == acc.freezetime_end_at:
                anomalies.append(
                    f"series {series_id} game {game_id}: zero-play round at "
                    f"{event['_occurredAt']} (freezetime-end and round-end on the same "
                    "timestamp) -- excluded, not counted in meta/games.csv either"
                )
                acc.pending_plant = None
                continue

            segment = game["segments"][-1]
            acc.round_counter += 1
            round_number = acc.round_counter
            seg_teams = {t["id"]: t for t in segment["teams"]}

            focus_id = next(iter(team_ids & focus_team_ids))
            opponent_id = next(iter(team_ids - {focus_id}))

            focus_live = next(t for t in game["teams"] if t["id"] == focus_id)
            opponent_live = next(t for t in game["teams"] if t["id"] == opponent_id)
            focus_seg = seg_teams.get(focus_id, {})
            opponent_seg = seg_teams.get(opponent_id, {})

            focus_econ = acc.pending_economy.get(focus_id, {})
            opponent_econ = acc.pending_economy.get(opponent_id, {})
            focus_operator = acc.pending_operator.get(focus_id)
            op_holder_id, op_x, op_y = focus_operator if focus_operator else (None, None, None)

            plant_player_id = plant_x = plant_y = plant_time = None
            if acc.pending_plant is not None:
                plant_player_id, plant_x, plant_y, plant_time = acc.pending_plant

            finished_rounds.append(
                RoundRecord(
                    series_id=series_id,
                    game_id=game_id,
                    round_number=round_number,
                    round_segment_id=segment["id"],
                    focus_team_id=focus_id,
                    focus_team_name=focus_live.get("name", ""),
                    focus_side=focus_seg.get("side", focus_live.get("side", "")),
                    focus_won=bool(focus_seg.get("won", False)),
                    focus_win_type=focus_seg.get("winType") or None,
                    focus_money=focus_econ.get("money"),
                    focus_loadout_value=focus_econ.get("loadoutValue"),
                    focus_net_worth=focus_econ.get("netWorth"),
                    opponent_team_id=opponent_id,
                    opponent_team_name=opponent_live.get("name", ""),
                    opponent_side=opponent_seg.get("side", opponent_live.get("side", "")),
                    opponent_money=opponent_econ.get("money"),
                    opponent_loadout_value=opponent_econ.get("loadoutValue"),
                    opponent_net_worth=opponent_econ.get("netWorth"),
                    focus_operator_holder_id=op_holder_id,
                    focus_operator_x=op_x,
                    focus_operator_y=op_y,
                    plant_player_id=plant_player_id,
                    plant_x=plant_x,
                    plant_y=plant_y,
                    plant_occurred_at=plant_time,
                    live_start_at=acc.freezetime_end_at,
                    round_end_occurred_at=event["_occurredAt"],
                )
            )
            acc.pending_plant = None

    # Dropped at the end rather than skipped inline: the rollback event can
    # arrive after the abandoned attempt's own rounds, so there is no point in
    # the stream at which skipping forward is enough.
    for game_id in sorted(rolled_back & set(games)):
        dropped = sum(1 for r in finished_rounds if r.game_id == game_id)
        anomalies.append(
            f"game {game_id}: rolled back by series-!started-game (abandoned map "
            f"attempt, replayed under a new id) -- dropped with its {dropped} round(s), "
            "as meta/games.csv does not list it either"
        )
        del games[game_id]
    finished_rounds = [r for r in finished_rounds if r.game_id not in rolled_back]

    game_infos = [acc.info for acc in games.values() if acc.info is not None]
    return game_infos, finished_rounds, anomalies
