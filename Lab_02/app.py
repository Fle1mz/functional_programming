from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List
from core import CourseRecord, aggregate_stats, build_course_pipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Рейтинг курсів онлайн-платформи")
    parser.add_argument("--data", type=Path, default=Path("sample_data.json"))
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--category", type=str, default="Programming")
    parser.add_argument("--factor", type=float, default=1.2)
    parser.add_argument("--min-enrollments", type=float, default=100.0)
    args = parser.parse_args()

    raw_data: List[CourseRecord] = json.loads(args.data.read_text(encoding="utf-8"))

    pipeline = build_course_pipeline(
        top_n=args.top,
        boost_cat=args.category,
        factor=args.factor,
        min_enrollments=args.min_enrollments,
    )
    top_courses = pipeline(raw_data)
    stats = aggregate_stats(top_courses)

    print(f"=== Топ-{args.top} курсів (підсилення '{args.category}' x{args.factor}) ===")
    for idx, course in enumerate(top_courses, start=1):
        print(
            f"{idx}. [{course['category']}] {course['title']} - "
            f"{course['total_enrollments']} балів популярності"
        )
    print("\nСтатистика вибірки:", stats)


if __name__ == "__main__":
    main()
