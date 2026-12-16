from __future__ import annotations

from collections.abc import Iterable, Iterator
from itertools import accumulate, count, islice
from typing import TypeVar

T = TypeVar("T")


def chunked(it: Iterable[T], k: int) -> Iterator[list[T]]:
    if k <= 0:
        raise ValueError("Chunk size k must be positive")
    iterator = iter(it)
    while batch := list(islice(iterator, k)):
        yield batch


def take(n: int, it: Iterable[T]) -> list[T]:
    if n <= 0:
        return []
    return list(islice(it, n))


def drop(n: int, it: Iterable[T]) -> Iterator[T]:
    iterator = iter(it)
    if n > 0:
        next(islice(iterator, n, n), None)
    return iterator


def infinite_record_stream(prefix: str = "rec") -> Iterator[str]:
    return (f"{prefix}_{idx}" for idx in count(1))


def cumulative_batch_counts(batches: Iterable[list[T]]) -> Iterator[int]:
    return accumulate(len(b) for b in batches)
