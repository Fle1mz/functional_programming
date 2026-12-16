from __future__ import annotations

from functools import partial
from pathlib import Path
from core import convert_to_uah, filter_succeeded, pipeline, rank_transactions, total_amount_uah
from loaders import load_transactions


def main() -> None:
    rates = {"UAH": 1.0, "USD": 41.5, "EUR": 45.0}
    raw = load_transactions(Path(__file__).with_name("sample_data.json"))
    process = pipeline(
        lambda items: [partial(convert_to_uah, rates)(tx) for tx in items],
        filter_succeeded,
        rank_transactions,
    )
    ranked = process(raw)
    print("Рейтинг успішних транзакцій:", ranked)
    print("Загальна сума (UAH):", total_amount_uah(ranked))


if __name__ == "__main__":
    main()
