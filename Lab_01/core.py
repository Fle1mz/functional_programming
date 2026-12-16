from __future__ import annotations

from typing import Callable, Dict, Iterable, List, TypedDict


class MenuItem(TypedDict):
    name: str
    price: float
    qty: int


class RestaurantOrder(TypedDict, total=False):
    id: int
    items: List[MenuItem]
    paid: bool
    subtotal: float
    total: float


FilterFn = Callable[[float], bool]
ServiceFeeFn = Callable[[float], float]
DiscountFn = Callable[[float], float]


def calculate_subtotal(order: RestaurantOrder) -> float:
    return sum(item["price"] * item["qty"] for item in order.get("items", []))


def with_amounts(
    order: RestaurantOrder, subtotal: float, total: float
) -> RestaurantOrder:
    return {**order, "subtotal": subtotal, "total": total}


def make_order_processor(
    *,
    accept_check: FilterFn,
    apply_service_fee: ServiceFeeFn,
    apply_discount: DiscountFn,
) -> Callable[[Iterable[RestaurantOrder]], Dict[str, object]]:
    def process(orders: Iterable[RestaurantOrder]) -> Dict[str, object]:
        processed_orders: List[RestaurantOrder] = []
        total_revenue = 0.0

        for order in orders:
            if not order.get("paid", False):
                continue

            subtotal = calculate_subtotal(order)
            if not accept_check(subtotal):
                continue

            with_fee = apply_service_fee(subtotal)
            final_total = round(apply_discount(with_fee), 2)

            new_order = with_amounts(order, round(subtotal, 2), final_total)
            processed_orders.append(new_order)
            total_revenue += final_total

        return {
            "count": len(processed_orders),
            "revenue": round(total_revenue, 2),
            "orders": processed_orders,
        }

    return process


def process_orders_pure(
    orders: Iterable[RestaurantOrder],
    *,
    min_check: float,
    service_fee_rate: float,
    discount_rate: float,
) -> Dict[str, object]:
    processor = make_order_processor(
        accept_check=lambda sub: sub >= min_check,
        apply_service_fee=lambda sub: sub * (1.0 + service_fee_rate),
        apply_discount=lambda amount: amount * (1.0 - discount_rate),
    )
    return processor(orders)
