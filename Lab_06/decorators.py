from __future__ import annotations

import functools
import time
from typing import Callable, Dict, Literal, ParamSpec, Tuple, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def timed(
    label: str | None = None,
    *,
    unit: Literal["s", "ms", "us"] = "ms",
    logger: Callable[[str], None] = lambda _: None,
    clock: Callable[[], float] = time.perf_counter,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    factor = {"s": 1.0, "ms": 1e3, "us": 1e6}[unit]

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        name = label or func.__name__

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            t0 = clock()
            try:
                return func(*args, **kwargs)
            finally:
                elapsed = (clock() - t0) * factor
                logger(f"[timed] {name}: {elapsed:.3f} {unit}")

        return wrapper

    return decorator


def retries(
    attempts: int = 3,
    exceptions: Tuple[type[BaseException], ...] = (Exception,),
    delay: float = 0.0,
    backoff: float = 1.0,
    *,
    sleep: Callable[[float], None] = time.sleep,
    logger: Callable[[str], None] = lambda _: None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    if attempts < 1:
        raise ValueError("attempts має бути >= 1")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_exc: BaseException | None = None
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_exc = exc
                    if attempt == attempts:
                        logger(f"[retries] {func.__name__} failed after {attempt} tries")
                        break
                    wait = delay * (backoff ** (attempt - 1))
                    logger(f"[retries] attempt {attempt} error: {exc!r}, wait={wait}s")
                    sleep(wait)
            assert last_exc is not None
            raise last_exc

        return wrapper

    return decorator


def idempotent(
    key_arg: str = "idempotency_key",
    *,
    logger: Callable[[str], None] = lambda _: None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        completed: Dict[str, R] = {}

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            raw_key = kwargs.get(key_arg)
            if raw_key is None and args:
                raw_key = args[0]
            key = str(raw_key)

            if key in completed:
                logger(f"[idempotent] hit for key={key}")
                return completed[key]

            result = func(*args, **kwargs)
            completed[key] = result
            logger(f"[idempotent] stored result for key={key}")
            return result

        def clear_store() -> None:
            completed.clear()

        wrapper.clear_store = clear_store  # type: ignore[attr-defined]
        return wrapper

    return decorator
