from __future__ import annotations

import copy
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


def _courses() -> list[Course]:
    return [
        {"id": 1, "title": " python ", "category": "Python", "enrollments": [100, 50]},
        {"id": 2, "title": "sql", "category": "DB", "enrollments": [120, 80]},
        {"id": 3, "title": "fp", "category": "Python", "enrollments": [100, 50]},
        {"id": 4, "title": "css", "category": "Web", "enrollments": [30]},
    ]


def test_pipeline_and_tie_breaker() -> None:
    data = _courses()
    snap = copy.deepcopy(data)
    pipe = compose(
        normalize_titles,
        with_total_enrollments,
        boost_category("Python", 50),
        filter_popular(180),
        sort_rating,
        take_top(3),
    )
    res: list[Course] = pipe(data)
    assert [c["id"] for c in res] == [1, 2, 3]
    assert res[0]["title"] == "Python"
    assert data == snap


def test_aggregate_stats() -> None:
    items: list[Course] = [
        {"id": 1, "title": "A", "category": "X", "total_enrollments": 200},
        {"id": 2, "title": "B", "category": "X", "total_enrollments": 100},
    ]
    assert aggregate_stats(items) == {"count": 2, "enrollments": 300, "avg_enrollments": 150.0}
