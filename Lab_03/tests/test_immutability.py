from __future__ import annotations

from dataclasses import FrozenInstanceError
import pytest
from core import add_match_stat, add_role, create_player, update_rating
from model import MatchStat


def test_player_is_frozen_and_hashable() -> None:
    p1 = create_player(1, "Player One", 80.0, ["Midfielder"], profile={"city": "Lviv"})
    with pytest.raises(FrozenInstanceError):
        p1.rating = 99.0  # type: ignore[misc]
    with pytest.raises(TypeError):
        p1.profile["city"] = "Kyiv"  # type: ignore[index]

    p2 = add_role(p1, "Captain")
    p3 = add_match_stat(p2, MatchStat(10, 1, 1))
    p4 = update_rating(p3, 2.5)

    assert p1.roles == frozenset({"Midfielder"})
    assert p4.roles == frozenset({"Midfielder", "Captain"})
    assert len(p4.stats) == 1
    assert p4.rating == 82.5
    assert len({p1, p2, p3, p4}) == 4
