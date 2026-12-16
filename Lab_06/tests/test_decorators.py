import pytest
from closures import make_memory_logger, make_tx_id_generator
from decorators import idempotent, retries, timed


def test_closure_tx_generator() -> None:
    gen = make_tx_id_generator("ORD", start=10)
    assert gen() == "ORD-11"
    assert gen() == "ORD-12"


def test_idempotent_prevents_duplicate_execution() -> None:
    executed = 0
    log, _ = make_memory_logger("TEST")

    @idempotent(key_arg="tx_key", logger=log)
    def transfer(tx_key: str, amount: int) -> str:
        """Transfers money once."""
        nonlocal executed
        executed += 1
        return f"DONE:{tx_key}:{amount}"

    assert transfer.__name__ == "transfer"
    assert transfer.__doc__ == "Transfers money once."
    assert hasattr(transfer, "__wrapped__")

    r1 = transfer(tx_key="K-1", amount=500)
    r2 = transfer(tx_key="K-1", amount=500)
    r3 = transfer(tx_key="K-2", amount=300)

    assert r1 == r2 == "DONE:K-1:500"
    assert r3 == "DONE:K-2:300"
    assert executed == 2


def test_retries_with_fake_sleep() -> None:
    sleeps: list[float] = []
    calls = 0

    @retries(
        attempts=3,
        exceptions=(RuntimeError,),
        delay=1.0,
        backoff=2.0,
        sleep=sleeps.append,
    )
    def unstable() -> str:
        nonlocal calls
        calls += 1
        if calls < 3:
            raise RuntimeError("temporary")
        return "OK"

    assert unstable() == "OK"
    assert calls == 3
    assert sleeps == [1.0, 2.0]


def test_retries_exhausted_and_timed_fake_clock() -> None:
    ticks = iter([10.0, 10.025])
    log, logs = make_memory_logger("CLK")

    @timed("failing_op", unit="ms", logger=log, clock=lambda: next(ticks))
    @retries(attempts=2, exceptions=(ValueError,), delay=0.0, sleep=lambda _: None)
    def always_fails() -> None:
        raise ValueError("bad")

    with pytest.raises(ValueError):
        always_fails()

    assert any("25.000 ms" in line for line in logs)
