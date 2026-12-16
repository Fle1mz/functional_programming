from __future__ import annotations

import json
from pathlib import Path
from core import (
    Course,
    aggregate_stats,
    boost_category,
    compose,
    filter_popular,
    normalize_titles,
    sort_rating,
    take_top,
    with_total_enrollments,
)


def load_courses(path: Path) -> list[Course]:
    data: list[Course] = json.loads(path.read_text(encoding="utf-8"))
    return data


def run() -> None:
    raw = load_courses(Path(__file__).with_name("sample_data.json"))
    pipeline = compose(
        normalize_titles,
        with_total_enrollments,
        boost_category("Python", 50),
        filter_popular(150),
        sort_rating,
        take_top(3),
    )
    top_courses: list[Course] = pipeline(raw)
    stats = aggregate_stats(top_courses)
    print("=== Top-3 курсів платформи ===")
    for idx, c in enumerate(top_courses, start=1):
        print(f"{idx}. [{c['id']}] {c['title']} ({c['category']}) — {c['total_enrollments']} слухачів")
    print(f"Статистика: {stats}")


if __name__ == "__main__":
    run()
