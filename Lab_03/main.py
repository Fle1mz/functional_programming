from __future__ import annotations

from core import add_match_stat, add_role, create_player, update_rating
from model import MatchStat


def main() -> None:
    p1 = create_player(
        player_id=7,
        name="Олександр Продан",
        rating=82.5,
        roles=["Forward"],
        stats=[MatchStat(match_id=1, goals=2, assists=1)],
        profile={"foot": "right", "club": "LNU"},
    )
    p2 = add_match_stat(p1, MatchStat(match_id=2, goals=1, assists=2))
    p3 = add_role(p2, "Captain")
    p4 = update_rating(p3, 1.5)

    print("Початковий гравець:", p1)
    print("Оновлений гравець:", p4)
    print("Унікальних станів у множині:", len({p1, p2, p3, p4}))


if __name__ == "__main__":
    main()
