from __future__ import annotations

import copy
from core import (
    Order,
    calculate_subtotal,
    make_discount,
    make_order_processor,
    make_service_fee,
    with_amounts,
)


def test_calculate_subtotal() -> None:
    items = [
        {"name": "Soup", "price": 120.0, "qty": 2},
        {"name": "Tea", "price": 50.0, "qty": 1},
    ]
    assert calculate_subtotal(items) == 290.0


def test_with_amounts_does_not_mutate_input() -> None:
    original: Order = {
        "id": 10,
        "table": 1,
        "paid": True,
        "items": [{"name": "Pizza", "price": 300.0, "qty": 2}],
    }
    snapshot = copy.deepcopy(original)

    updated = with_amounts(
        original,
        apply_service_fee=make_service_fee(0.1),
        apply_discount=make_discount(min_subtotal=500.0, rate=0.1),
    )

    assert original == snapshot
    assert updated["subtotal"] == 600.0
    assert updated["service_fee"] == 60.0
    assert updated["discount"] == 60.0
    assert updated["total"] == 600.0


def test_make_order_processor_filters_paid_orders() -> None:
    orders: list[Order] = [
        {"id": 1, "table": 1, "paid": True, "items": [{"name": "Salad", "price": 200.0, "qty": 1}]},
        {"id": 2, "table": 2, "paid": False, "items": [{"name": "Burger", "price": 250.0, "qty": 1}]},
    ]
    processor = make_order_processor(
        accept_check=lambda o: bool(o.get("paid", False)),
        apply_service_fee=make_service_fee(0.0),
        apply_discount=make_discount(min_subtotal=1000.0, rate=0.1),
    )
    res = processor(orders)
    assert len(res) == 1
    assert res[0]["id"] == 1
    assert res[0]["total"] == 200.0
