from __future__ import annotations

import functools
import time
from collections.abc import Callable, Hashable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def retries(
    max_attempts: int = 3,
    delay: float = 0.1,
    exceptions: tuple[type[BaseException], ...] = (RuntimeError,),
    sleep_fn: Callable[[float], None] = time.sleep,
    logger: Callable[[str], None] | None = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_exc: BaseException | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exc = exc
                    if logger:
                        logger(f"Attempt {attempt} failed: {exc}")
                    if attempt < max_attempts:
                        sleep_fn(delay)
            assert last_exc is not None
            raise last_exc

        return wrapper

    return decorator


def idempotent(
    key_fn: Callable[..., Hashable],
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        seen: dict[Hashable, R] = {}

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key = key_fn(*args, **kwargs)
            if key not in seen:
                seen[key] = func(*args, **kwargs)
            return seen[key]

        return wrapper

    return decorator
