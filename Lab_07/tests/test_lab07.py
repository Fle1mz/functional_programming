import io
from pathlib import Path
import pytest
from core import pipeline, process_transactions
from loaders import load_transactions
from models import TransactionRank


def test_total_ordering_transaction_rank() -> None:
    t1 = TransactionRank("TX-1", "payment", 100.0)
    t2 = TransactionRank("TX-2", "payment", 200.0)
    t3 = TransactionRank("TX-1", "refund", 100.0)

    assert t1 < t2
    assert t2 > t1
    assert t1 <= t3
    assert t1 >= t3
    assert t1 == t3
    assert (t1 == "other") is False


def test_singledispatch_loaders(tmp_path: Path) -> None:
    json_str = '[{"id": "1", "type": "pay", "amount": 10, "currency": "USD", "status": "SUCCESS"}]'
    csv_str = "id,type,amount,currency,status\n1,pay,10,USD,SUCCESS\n"

    p_json = tmp_path / "data.json"
    p_json.write_text(json_str, encoding="utf-8")

    p_csv = tmp_path / "data.csv"
    p_csv.write_text(csv_str, encoding="utf-8")

    from_str = load_transactions(json_str)
    from_path_json = load_transactions(p_json)
    from_path_csv = load_transactions(p_csv)
    with p_json.open("r", encoding="utf-8") as fh:
        from_file = load_transactions(fh)
    from_io = load_transactions(io.StringIO(csv_str))
    from_list = load_transactions(from_str)

    assert from_str == from_path_json == from_path_csv == from_file == from_io == from_list

    with pytest.raises(TypeError):
        load_transactions(12345)


def test_pipeline_and_aggregation() -> None:
    assert pipeline(2, lambda x: x + 3, lambda x: x * 4) == 20

    raw = [
        {"id": "1", "type": " pay ", "amount": 10.0, "currency": "USD", "status": "SUCCESS"},
        {"id": "2", "type": "pay", "amount": 50.0, "currency": "USD", "status": "FAILED"},
        {"id": "3", "type": "pay", "amount": 10.0, "currency": "EUR", "status": "SUCCESS"},
    ]
    rates = {"USD": 40.0, "EUR": 45.0}
    top, total = process_transactions(raw, rates=rates, top_n=1)
    assert total == 850.0
    assert len(top) == 1
    assert top[0] == TransactionRank("3", "pay", 450.0)
