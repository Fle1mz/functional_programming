from __future__ import annotations

from collections.abc import Callable


def make_tx_id_generator(prefix: str = "TX", start: int = 1) -> Callable[[], str]:
    current = start

    def next_id() -> str:
        nonlocal current
        tx_id = f"{prefix}-{current:04d}"
        current += 1
        return tx_id

    return next_id


def make_memory_logger() -> tuple[Callable[[str], None], Callable[[], list[str]]]:
    records: list[str] = []

    def log(message: str) -> None:
        records.append(message)

    def get_logs() -> list[str]:
        return list(records)

    return log, get_logs
