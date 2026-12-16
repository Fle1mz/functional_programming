from copy import deepcopy
import pytest
from core import (
    CourseRecord,
    aggregate_stats,
    build_course_pipeline,
    compose,
    with_total_enrollments,
)


@pytest.fixture
def courses_fixture() -> list[CourseRecord]:
    return [
        {"id": 1, "title": " Python ", "category": "Programming", "enrollments": [100, 100]},
        {"id": 2, "title": "Design", "category": "Design", "enrollments": [150, 100]},
        {"id": 3, "title": "Rare", "category": "Art", "enrollments": [10, 20]},
        {"id": 4, "title": "C++", "category": "Programming", "enrollments": [100, 100]},
    ]


def test_pipeline_top_n_and_tie_breaker(courses_fixture: list[CourseRecord]) -> None:
    pipeline = build_course_pipeline(
        top_n=2, boost_cat="Programming", factor=1.5, min_enrollments=100.0
    )
    res = pipeline(courses_fixture)
    assert [c["id"] for c in res] == [1, 4]
    assert res[0]["title"] == "Python"
    assert res[0]["total_enrollments"] == 300.0


def test_no_mutation(courses_fixture: list[CourseRecord]) -> None:
    snapshot = deepcopy(courses_fixture)
    pipeline = build_course_pipeline()
    _ = pipeline(courses_fixture)
    assert courses_fixture == snapshot
    assert "total_enrollments" not in courses_fixture[0]


def test_aggregate_stats(courses_fixture: list[CourseRecord]) -> None:
    enriched = list(with_total_enrollments()(courses_fixture))
    stats = aggregate_stats(enriched)
    assert stats == {"count": 4.0, "enrollments": 680.0, "avg_enrollments": 170.0}
    assert aggregate_stats([]) == {"count": 0.0, "enrollments": 0.0, "avg_enrollments": 0.0}


def test_compose_order() -> None:
    fn = compose(lambda x: int(x) * 2, lambda x: int(x) + 3)
    assert fn(4) == 14
