from __future__ import annotations

from collections import deque
from itertools import accumulate, count, islice
from typing import Iterable, Iterator, TypeVar

T = TypeVar("T")


def take(n: int, it: Iterable[T]) -> list[T]:
    if n <= 0:
        return []
    return list(islice(it, n))


def drop(n: int, it: Iterable[T]) -> Iterator[T]:
    iterator = iter(it)
    if n > 0:
        next(islice(iterator, n, n), None)
    return iterator


def sliding_window(it: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    if k <= 0:
        raise ValueError("Розмір вікна k має бути > 0")
    iterator = iter(it)
    dq: deque[T] = deque(maxlen=k)
    for _ in range(k):
        try:
            dq.append(next(iterator))
        except StopIteration:
            return
    yield tuple(dq)
    for item in iterator:
        dq.append(item)
        yield tuple(dq)


def chunked(it: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    if k <= 0:
        raise ValueError("Розмір пакета k має бути > 0")
    iterator = iter(it)
    while True:
        batch = tuple(islice(iterator, k))
        if not batch:
            break
        yield batch


def infinite_record_stream(start: int = 1) -> Iterator[str]:
    for idx in count(start):
        yield f"REC-{idx:04d}"


def process_batches(
    records: Iterable[T],
    *,
    batch_size: int,
    skip_batches: int,
    take_batches: int,
) -> list[tuple[T, ...]]:
    batches = chunked(records, batch_size)
    after_skip = drop(skip_batches, batches)
    return take(take_batches, after_skip)


def batch_sizes_cumulative(batches: Iterable[tuple[T, ...]]) -> list[int]:
    return list(accumulate(len(b) for b in batches))
