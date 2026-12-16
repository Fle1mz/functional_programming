from __future__ import annotations

from collections.abc import Mapping
from dataclasses import replace
from types import MappingProxyType
from typing import Any
from model import MatchStat, Player


def freeze_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return MappingProxyType({k: freeze_value(v) for k, v in value.items()})
    if isinstance(value, list | tuple):
        return tuple(freeze_value(v) for v in value)
    if isinstance(value, set | frozenset):
        return frozenset(freeze_value(v) for v in value)
    return value


def create_player(
    player_id: int,
    name: str,
    rating: float,
    roles: list[str] | set[str],
    stats: list[MatchStat] | tuple[MatchStat, ...] = (),
    profile: dict[str, str] | None = None,
) -> Player:
    frozen_profile: Mapping[str, str] = MappingProxyType(dict(profile or {}))
    return Player(
        player_id=player_id,
        name=name,
        rating=rating,
        roles=frozenset(roles),
        stats=tuple(stats),
        profile=frozen_profile,
    )


def add_match_stat(player: Player, stat: MatchStat) -> Player:
    return replace(player, stats=(*player.stats, stat))


def add_role(player: Player, role: str) -> Player:
    return replace(player, roles=player.roles | {role})


def update_rating(player: Player, delta: float) -> Player:
    return replace(player, rating=round(player.rating + delta, 2))
