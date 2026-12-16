from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Any, Mapping, Tuple


def make_profile(**kwargs: Any) -> Mapping[str, Any]:
    return MappingProxyType(dict(kwargs))


@dataclass(frozen=True, slots=True)
class MatchStat:
    match_id: str
    goals: int
    assists: int
    minutes_played: int


@dataclass(frozen=True, slots=True)
class Player:
    player_id: int
    name: str
    rating: float
    stats: Tuple[MatchStat, ...]
    roles: frozenset[str]
    profile: Mapping[str, Any]

    def __hash__(self) -> int:
        profile_items = tuple(sorted((k, str(v)) for k, v in self.profile.items()))
        return hash(
            (self.player_id, self.name, self.rating, self.stats, self.roles, profile_items)
        )
