from __future__ import annotations

from pathlib import Path
from core import process_transactions
from loaders import load_transactions


def main() -> None:
    rates = {"UAH": 1.0, "USD": 41.5, "EUR": 45.0}
    txs_json = load_transactions(Path("sample_data.json"))
    txs_csv = load_transactions("sample_data.csv")

    top_txs, total = process_transactions(txs_json + txs_csv, rates=rates, top_n=4)
    print("=== Top-4 успішних банківських транзакцій (у UAH) ===")
    for item in top_txs:
        print(f"  {item.tx_id} ({item.tx_type}): {item.amount_uah} UAH")
    print(f"Загальна сума всіх успішних транзакцій: {total} UAH")


if __name__ == "__main__":
    main()
