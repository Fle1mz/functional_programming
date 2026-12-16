from typing import Iterator
import pytest
from streams import (
    batch_sizes_cumulative,
    chunked,
    drop,
    infinite_record_stream,
    process_batches,
    sliding_window,
    take,
)


def test_chunked_basic_and_remainder() -> None:
    assert list(chunked([1, 2, 3, 4, 5], 2)) == [(1, 2), (3, 4), (5,)]
    assert list(chunked([], 3)) == []
    assert list(chunked([1, 2], 10)) == [(1, 2)]


def test_chunked_invalid_k() -> None:
    with pytest.raises(ValueError):
        list(chunked([1, 2, 3], 0))
    with pytest.raises(ValueError):
        list(chunked([1, 2, 3], -2))


def test_laziness_evaluation_count() -> None:
    evaluated = 0

    def tracked_source() -> Iterator[int]:
        nonlocal evaluated
        i = 1
        while True:
            evaluated += 1
            yield i
            i += 1

    res = process_batches(tracked_source(), batch_size=3, skip_batches=1, take_batches=2)
    assert res == [(4, 5, 6), (7, 8, 9)]
    assert evaluated == 9


def test_take_drop_and_sliding_window() -> None:
    assert take(0, infinite_record_stream()) == []
    assert take(2, drop(3, infinite_record_stream(1))) == ["REC-0004", "REC-0005"]
    assert list(sliding_window([1, 2, 3, 4], 3)) == [(1, 2, 3), (2, 3, 4)]
    assert list(sliding_window([1, 2], 5)) == []
    assert batch_sizes_cumulative([(1, 2), (3, 4, 5)]) == [2, 5]
