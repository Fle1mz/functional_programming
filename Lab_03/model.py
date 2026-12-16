from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class MatchStat:
    match_id: int
    goals: int
    assists: int


@dataclass(frozen=True, slots=True)
class Player:
    player_id: int
    name: str
    rating: float
    roles: frozenset[str]
    stats: tuple[MatchStat, ...]
    profile: Mapping[str, str]

    def __hash__(self) -> int:
        return hash((self.player_id, self.name, self.rating, self.roles, self.stats))
