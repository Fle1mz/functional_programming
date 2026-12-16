from dataclasses import FrozenInstanceError
import pytest
from core import add_match_stat, add_role, freeze, total_goals, update_rating
from model import MatchStat, Player, make_profile


@pytest.fixture
def base_player() -> Player:
    return Player(
        player_id=7,
        name="Андрій Шевченко",
        rating=90.0,
        stats=(MatchStat("UCL-1", 2, 1, 90),),
        roles=frozenset({"striker"}),
        profile=make_profile(country="Ukraine", captain=True),
    )


def test_pure_updates_do_not_mutate(base_player: Player) -> None:
    p_with_stat = add_match_stat(base_player, MatchStat("UCL-2", 1, 0, 75))
    p_with_role = add_role(p_with_stat, "captain")
    p_final = update_rating(p_with_role, 92.5)

    assert len(base_player.stats) == 1
    assert base_player.roles == frozenset({"striker"})
    assert base_player.rating == 90.0

    assert len(p_final.stats) == 2
    assert total_goals(p_final) == 3
    assert "captain" in p_final.roles
    assert p_final.rating == 92.5
    assert base_player is not p_final


def test_frozen_and_mappingproxy_readonly(base_player: Player) -> None:
    with pytest.raises(FrozenInstanceError):
        base_player.rating = 99.0  # type: ignore[misc]

    with pytest.raises(TypeError):
        base_player.profile["country"] = "Italy"  # type: ignore[index]


def test_player_remains_hashable_after_updates(base_player: Player) -> None:
    p2 = add_role(add_match_stat(base_player, MatchStat("M2", 1, 1, 90)), "forward")
    players_set = {base_player, p2}
    assert len(players_set) == 2
    assert p2 in players_set


def test_deep_freeze() -> None:
    raw = {"nested": [{"tags": {"a", "b"}}]}
    frozen = freeze(raw)
    assert isinstance(frozen["nested"], tuple)
    assert isinstance(frozen["nested"][0]["tags"], frozenset)
