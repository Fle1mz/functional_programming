from __future__ import annotations

from dataclasses import replace
from types import MappingProxyType
from typing import Any
from model import MatchStat, Player


def freeze(obj: Any) -> Any:
    if isinstance(obj, Mapping):
        return MappingProxyType({k: freeze(v) for k, v in obj.items()})
    if isinstance(obj, set):
        return frozenset(freeze(x) for x in obj)
    if isinstance(obj, (list, tuple)):
        return tuple(freeze(x) for x in obj)
    return obj


def add_match_stat(player: Player, stat: MatchStat) -> Player:
    return replace(player, stats=player.stats + (stat,))


def add_role(player: Player, role: str) -> Player:
    return replace(player, roles=player.roles | frozenset({role}))


def update_rating(player: Player, new_rating: float) -> Player:
    return replace(player, rating=round(new_rating, 2))


def total_goals(player: Player) -> int:
    return sum(s.goals for s in player.stats)
