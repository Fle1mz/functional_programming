from __future__ import annotations

from functools import reduce
from itertools import islice
from typing import Callable, Dict, Iterable, Iterator, List, TypedDict


class CourseRecord(TypedDict, total=False):
    id: int
    title: str
    category: str
    enrollments: List[int]
    total_enrollments: float


def compose(*funcs: Callable[[object], object]) -> Callable[[object], object]:
    def _composed(data: object) -> object:
        result = data
        for fn in reversed(funcs):
            result = fn(result)
        return result

    return _composed


def normalize_titles() -> Callable[[Iterable[CourseRecord]], Iterator[CourseRecord]]:
    return lambda courses: (
        {**c, "title": str(c.get("title", "")).strip()} for c in courses
    )


def with_total_enrollments() -> (
    Callable[[Iterable[CourseRecord]], Iterator[CourseRecord]]
):
    return lambda courses: (
        {
            **c,
            "total_enrollments": float(sum(c.get("enrollments", []) or [])),
        }
        for c in courses
    )


def boost_category(
    target_category: str, factor: float
) -> Callable[[Iterable[CourseRecord]], Iterator[CourseRecord]]:
    def _boost(courses: Iterable[CourseRecord]) -> Iterator[CourseRecord]:
        for c in courses:
            current = float(c.get("total_enrollments", 0.0))
            updated = (
                current * factor if c.get("category") == target_category else current
            )
            yield {**c, "total_enrollments": round(updated, 2)}

    return _boost


def filter_popular(
    min_enrollments: float,
) -> Callable[[Iterable[CourseRecord]], Iterator[CourseRecord]]:
    return lambda courses: filter(
        lambda c: float(c.get("total_enrollments", 0.0)) >= min_enrollments,
        courses,
    )


def sort_rating() -> Callable[[Iterable[CourseRecord]], List[CourseRecord]]:
    return lambda courses: sorted(
        courses,
        key=lambda c: (-float(c.get("total_enrollments", 0.0)), int(c.get("id", 0))),
    )


def take_top(n: int) -> Callable[[Iterable[CourseRecord]], List[CourseRecord]]:
    return lambda courses: list(islice(courses, max(0, n)))


def aggregate_stats(courses: Iterable[CourseRecord]) -> Dict[str, float]:
    initial = {"count": 0.0, "enrollments": 0.0}
    acc = reduce(
        lambda state, c: {
            "count": state["count"] + 1.0,
            "enrollments": state["enrollments"]
            + float(c.get("total_enrollments", 0.0)),
        },
        courses,
        initial,
    )
    avg = acc["enrollments"] / acc["count"] if acc["count"] > 0 else 0.0
    return {
        "count": acc["count"],
        "enrollments": round(acc["enrollments"], 2),
        "avg_enrollments": round(avg, 2),
    }


def build_course_pipeline(
    *,
    top_n: int = 3,
    boost_cat: str = "Programming",
    factor: float = 1.2,
    min_enrollments: float = 100.0,
) -> Callable[[Iterable[CourseRecord]], List[CourseRecord]]:
    pipeline = compose(
        take_top(top_n),
        sort_rating(),
        filter_popular(min_enrollments),
        boost_category(boost_cat, factor),
        with_total_enrollments(),
        normalize_titles(),
    )
    return pipeline  # type: ignore[return-value]
