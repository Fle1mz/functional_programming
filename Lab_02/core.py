from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from functools import reduce
from typing import Any, TypedDict


class Course(TypedDict, total=False):
    id: int
    title: str
    category: str
    enrollments: list[int]
    total_enrollments: int


def compose(*funcs: Callable[[Any], Any]) -> Callable[[Any], Any]:
    def composed(value: Any) -> Any:
        acc = value
        for fn in funcs:
            acc = fn(acc)
        return acc

    return composed


def normalize_titles(courses: Iterable[Course]) -> Iterator[Course]:
    for c in courses:
        yield {**c, "title": c["title"].strip().title()}


def with_total_enrollments(courses: Iterable[Course]) -> Iterator[Course]:
    for c in courses:
        yield {**c, "total_enrollments": sum(c.get("enrollments", []))}


def boost_category(category: str, bonus: int) -> Callable[[Iterable[Course]], Iterator[Course]]:
    def transform(courses: Iterable[Course]) -> Iterator[Course]:
        for c in courses:
            base = c.get("total_enrollments", sum(c.get("enrollments", [])))
            boosted = base + bonus if c["category"].lower() == category.lower() else base
            yield {**c, "total_enrollments": boosted}

    return transform


def filter_popular(min_enrollments: int) -> Callable[[Iterable[Course]], Iterator[Course]]:
    return lambda courses: filter(lambda c: c.get("total_enrollments", 0) >= min_enrollments, courses)


def sort_rating(courses: Iterable[Course]) -> list[Course]:
    return sorted(courses, key=lambda c: (-c.get("total_enrollments", 0), c["id"]))


def take_top(n: int) -> Callable[[list[Course]], list[Course]]:
    return lambda courses: courses[:n]


def aggregate_stats(courses: Iterable[Course]) -> dict[str, float | int]:
    items = list(courses)
    total = reduce(lambda acc, c: acc + int(c.get("total_enrollments", 0)), items, 0)
    count = len(items)
    avg = round(total / count, 2) if count else 0.0
    return {"count": count, "enrollments": total, "avg_enrollments": avg}
