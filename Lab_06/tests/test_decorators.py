from __future__ import annotations

import pytest
from closures import make_memory_logger, make_tx_id_generator
from decorators import idempotent, retries


def test_retries_and_idempotent() -> None:
    gen = make_tx_id_generator("ORD", 1)
    log, get_logs = make_memory_logger()
    slept: list[float] = []
    calls = 0

    @idempotent(key_fn=lambda tx_id, val: tx_id)
    @retries(max_attempts=3, delay=0.5, sleep_fn=slept.append, logger=log)
    def process(tx_id: str, val: int) -> int:
        nonlocal calls
        calls += 1
        if calls < 2:
            raise RuntimeError("transient")
        return val * 10

    tx1 = gen()
    assert tx1 == "ORD-0001"
    assert process(tx1, 5) == 50
    assert process(tx1, 5) == 50
    assert calls == 2
    assert slept == [0.5]
    assert len(get_logs()) == 1


def test_retries_exhausted() -> None:
    @retries(max_attempts=2, delay=0.0)
    def always_fails() -> None:
        raise RuntimeError("down")

    with pytest.raises(RuntimeError):
        always_fails()
