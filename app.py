from __future__ import annotations

import time
from collections.abc import Callable

from core import Order, make_discount, make_order_processor, make_service_fee


def render_report(orders: list[Order], stamped_at: float) -> None:
    total_revenue = 0.0
    for order in orders:
        total_val = float(order.get("total", 0.0))
        total_revenue += total_val
        print(
            f"Order #{order.get('id')} (table {order.get('table')}): "
            f"subtotal={float(order.get('subtotal', 0.0)):.2f}, "
            f"fee={float(order.get('service_fee', 0.0)):.2f}, "
            f"discount={float(order.get('discount', 0.0)):.2f}, "
            f"total={total_val:.2f}"
        )
    print(f"Count: {len(orders)}")
    print(f"Revenue: {total_revenue:.2f}")
    print(f"Time: {time.ctime(stamped_at)}")


def run(
    orders: list[Order],
    clock: Callable[[], float] = time.time,
) -> list[Order]:
    processor = make_order_processor(
        accept_check=lambda o: bool(o.get("paid", False)) and float(o.get("subtotal", 0.0)) >= 0.0,
        apply_service_fee=make_service_fee(0.10),
        apply_discount=make_discount(min_subtotal=500.0, rate=0.05),
    )
    processed = processor(orders)
    render_report(processed, clock())
    return processed


def sample_orders() -> list[Order]:
    return [
        {
            "id": 1,
            "table": 4,
            "paid": True,
            "items": [
                {"name": "Steak", "price": 450.0, "qty": 1},
                {"name": "Wine", "price": 180.0, "qty": 1},
            ],
        },
        {
            "id": 2,
            "table": 2,
            "paid": False,
            "items": [{"name": "Espresso", "price": 60.0, "qty": 1}],
        },
        {
            "id": 3,
            "table": 7,
            "paid": True,
            "items": [{"name": "Pasta", "price": 220.0, "qty": 2}],
        },
    ]


if __name__ == "__main__":
    run(sample_orders())
