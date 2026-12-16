from __future__ import annotations

from collections.abc import Iterator
import pytest
from streams import chunked, cumulative_batch_counts, drop, infinite_record_stream, take


def test_chunked_and_drop_take() -> None:
    batches = chunked(range(1, 11), 3)
    res = take(2, drop(1, batches))
    assert res == [[4, 5, 6], [7, 8, 9]]
    assert list(cumulative_batch_counts(res)) == [3, 6]


def test_invalid_chunk_size() -> None:
    with pytest.raises(ValueError):
        list(chunked([1, 2, 3], 0))


def test_laziness_pulls_only_needed_items() -> None:
    pulled = 0

    def tracked_source() -> Iterator[int]:
        nonlocal pulled
        for item in infinite_record_stream("item"):
            pulled += 1
            yield pulled

    batches = chunked(tracked_source(), 3)
    first_two = take(2, batches)
    assert first_two == [[1, 2, 3], [4, 5, 6]]
    assert pulled == 6
