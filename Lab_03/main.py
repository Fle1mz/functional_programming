from __future__ import annotations

from core import add_match_stat, add_role, total_goals, update_rating
from model import MatchStat, Player, make_profile


def main() -> None:
    p1 = Player(
        player_id=10,
        name="Михайло Мудрик",
        rating=81.5,
        stats=(MatchStat("M-01", goals=1, assists=1, minutes_played=90),),
        roles=frozenset({"left_winger"}),
        profile=make_profile(number=10, club="Chelsea", foot="right"),
    )

    p2 = add_match_stat(p1, MatchStat("M-02", goals=2, assists=0, minutes_played=85))
    p3 = add_role(p2, "penalty_taker")
    p4 = update_rating(p3, 84.0)

    print("Початковий гравець:", p1)
    print("Оновлений гравець:", p4)
    print("Всього голів (оновлений):", total_goals(p4))
    print("Хеш гравця збережено:", hash(p4))


if __name__ == "__main__":
    main()
