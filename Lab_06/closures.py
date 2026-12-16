from __future__ import annotations

from typing import Callable, List


def make_tx_id_generator(prefix: str = "TX", start: int = 1000) -> Callable[[], str]:
    current = start

    def next_id() -> str:
        nonlocal current
        current += 1
        return f"{prefix}-{current}"

    return next_id


def make_memory_logger(prefix: str) -> tuple[Callable[[str], None], List[str]]:
    records: List[str] = []

    def log(message: str) -> None:
        records.append(f"[{prefix}] {message}")

    return log, records
