from copy import deepcopy
import pytest
from core import (
    RestaurantOrder,
    calculate_subtotal,
    make_order_processor,
    process_orders_pure,
)


@pytest.fixture
def sample_orders() -> list[RestaurantOrder]:
    return [
        {
            "id": 1,
            "paid": True,
            "items": [{"name": "Піца", "price": 250.0, "qty": 2}],
        },
        {
            "id": 2,
            "paid": False,
            "items": [{"name": "Паста", "price": 220.0, "qty": 2}],
        },
        {
            "id": 3,
            "paid": True,
            "items": [{"name": "Чай", "price": 60.0, "qty": 1}],
        },
    ]


def test_referential_transparency(sample_orders: list[RestaurantOrder]) -> None:
    kwargs = {"min_check": 100.0, "service_fee_rate": 0.1, "discount_rate": 0.05}
    res1 = process_orders_pure(sample_orders, **kwargs)
    res2 = process_orders_pure(sample_orders, **kwargs)
    assert res1 == res2


def test_no_input_mutation(sample_orders: list[RestaurantOrder]) -> None:
    snapshot = deepcopy(sample_orders)
    process_orders_pure(
        sample_orders, min_check=0.0, service_fee_rate=0.15, discount_rate=0.1
    )
    assert sample_orders == snapshot
    assert "total" not in sample_orders[0]


def test_callable_policies(sample_orders: list[RestaurantOrder]) -> None:
    processor = make_order_processor(
        accept_check=lambda s: s >= 100.0,
        apply_service_fee=lambda s: s + 50.0,
        apply_discount=lambda a: a * 0.9,
    )
    result = processor(sample_orders)
    assert result["count"] == 1
    assert result["revenue"] == 495.0
    orders = result["orders"]
    assert isinstance(orders, list)
    assert orders[0]["subtotal"] == 500.0
    assert orders[0]["total"] == 495.0


def test_calculate_subtotal_empty() -> None:
    assert calculate_subtotal({"id": 99, "paid": True, "items": []}) == 0.0
