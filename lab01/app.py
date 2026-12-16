from __future__ import annotations

from typing import List
from core import RestaurantOrder, make_order_processor


def render_report(result: dict[str, object]) -> None:
    print("=== Звіт по оплачених замовленнях ресторану ===")
    orders = result["orders"]
    assert isinstance(orders, list)
    for order in orders:
        print(
            f"Чек #{order['id']}: базова сума = {order['subtotal']} грн, "
            f"до сплати = {order['total']} грн"
        )
    print(f"Оброблено чеків: {result['count']}")
    print(f"Загальна виручка: {result['revenue']} грн")


def main() -> None:
    sample_orders: List[RestaurantOrder] = [
        {
            "id": 101,
            "paid": True,
            "items": [
                {"name": "Борщ український", "price": 140.0, "qty": 2},
                {"name": "Узвар", "price": 45.0, "qty": 2},
            ],
        },
        {
            "id": 102,
            "paid": False,
            "items": [{"name": "Стейк Рібай", "price": 650.0, "qty": 1}],
        },
        {
            "id": 103,
            "paid": True,
            "items": [{"name": "Еспресо", "price": 55.0, "qty": 1}],
        },
        {
            "id": 104,
            "paid": True,
            "items": [
                {"name": "Бограч", "price": 180.0, "qty": 3},
                {"name": "Банош", "price": 160.0, "qty": 2},
            ],
        },
    ]

    processor = make_order_processor(
        accept_check=lambda subtotal: subtotal >= 150.0,
        apply_service_fee=lambda subtotal: subtotal * 1.10,
        apply_discount=lambda amount: amount * 0.95,
    )

    result = processor(sample_orders)
    render_report(result)


if __name__ == "__main__":
    main()
