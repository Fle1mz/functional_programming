from __future__ import annotations

from functools import partial
from pathlib import Path
from core import convert_to_uah, filter_succeeded, pipeline, rank_transactions, total_amount_uah
from loaders import load_transactions
from models import TransactionRank


def test_total_ordering() -> None:
    a = TransactionRank(100.0, "T1")
    b = TransactionRank(200.0, "T2")
    assert a < b
    assert b > a
    assert a <= b
    assert a != b


def test_singledispatch_loaders(tmp_path: Path) -> None:
    json_str = '[{"id": "T1", "status": "succeeded", "currency": "USD", "amount": 10.0}]'
    assert len(load_transactions(json_str)) == 1
    csv_file = tmp_path / "tx.csv"
    csv_file.write_text("id,status,currency,amount\nT2,succeeded,UAH,500\n", encoding="utf-8")
    loaded = load_transactions(csv_file)
    assert loaded[0]["amount"] == 500.0


def test_pipeline() -> None:
    rates = {"UAH": 1.0, "USD": 40.0}
    data = [
        {"id": "T1", "status": "succeeded", "currency": "USD", "amount": 10.0},
        {"id": "T2", "status": "failed", "currency": "USD", "amount": 50.0},
    ]
    pipe = pipeline(
        lambda xs: [partial(convert_to_uah, rates)(x) for x in xs],
        filter_succeeded,
        rank_transactions,
    )
    ranked = pipe(data)
    assert total_amount_uah(ranked) == 400.0
