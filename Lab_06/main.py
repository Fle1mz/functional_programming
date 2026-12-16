from __future__ import annotations

from closures import make_memory_logger, make_tx_id_generator
from decorators import idempotent, retries, timed


def main() -> None:
    next_tx = make_tx_id_generator("PAY", start=500)
    log, logs = make_memory_logger("PAYMENT")
    attempts_state = {"count": 0}

    @timed("charge_customer", logger=log)
    @idempotent(key_arg="idempotency_key", logger=log)
    @retries(attempts=3, exceptions=(ConnectionError,), delay=0.0, logger=log)
    def charge_customer(idempotency_key: str, amount: float) -> dict[str, object]:
        attempts_state["count"] += 1
        if attempts_state["count"] < 2:
            raise ConnectionError("Тимчасовий збій платіжного шлюзу")
        return {"key": idempotency_key, "amount": amount, "status": "SUCCESS"}

    key1 = next_tx()
    res1 = charge_customer(idempotency_key=key1, amount=1250.0)
    res2 = charge_customer(idempotency_key=key1, amount=1250.0)

    print("Перший виклик (після ретраю):", res1)
    print("Повторний виклик (з ідемпотентного кешу):", res2)
    print("Фактичних викликів функції:", attempts_state["count"])
    print("Логи операцій:")
    for entry in logs:
        print(" ", entry)


if __name__ == "__main__":
    main()
