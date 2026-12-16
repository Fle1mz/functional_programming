from __future__ import annotations

from closures import make_memory_logger, make_tx_id_generator
from decorators import idempotent, retries


def main() -> None:
    next_tx = make_tx_id_generator("PAY", 100)
    log, get_logs = make_memory_logger()
    attempts = {"count": 0}

    @idempotent(key_fn=lambda tx_id, amount: tx_id)
    @retries(max_attempts=3, delay=0.0, logger=log)
    def execute_payment(tx_id: str, amount: float) -> str:
        attempts["count"] += 1
        if attempts["count"] == 1:
            raise RuntimeError("Temporary gateway timeout")
        return f"Confirmed {tx_id}: {amount:.2f} UAH"

    tx = next_tx()
    print("1-й виклик:", execute_payment(tx, 750.0))
    print("Повторний виклик (ідемпотентний):", execute_payment(tx, 750.0))
    print("Логи повторів:", get_logs())


if __name__ == "__main__":
    main()
