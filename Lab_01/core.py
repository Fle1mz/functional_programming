from __future__ import annotations

from collections.abc import Callable
from typing import TypedDict


class OrderItem(TypedDict):
    name: str
    price: float
    qty: int


class Order(TypedDict, total=False):
    id: int
    table: int
    paid: bool
    items: list[OrderItem]
    subtotal: float
    service_fee: float
    discount: float
    total: float


AcceptFn = Callable[[Order], bool]
MoneyFn = Callable[[Order, float], float]


def calculate_subtotal(items: list[OrderItem]) -> float:
    return sum(item["price"] * item["qty"] for item in items)


def make_service_fee(rate: float) -> MoneyFn:
    def apply(_order: Order, amount: float) -> float:
        return amount * rate

    return apply


def make_discount(min_subtotal: float, rate: float) -> MoneyFn:
    def apply(_order: Order, amount: float) -> float:
        if amount >= min_subtotal:
            return amount * rate
        return 0.0

    return apply


def with_amounts(
    order: Order,
    apply_service_fee: MoneyFn,
    apply_discount: MoneyFn,
) -> Order:
    subtotal = calculate_subtotal(order["items"])
    service_fee = apply_service_fee(order, subtotal)
    discount = apply_discount(order, subtotal)
    total = subtotal + service_fee - discount
    return {
        **order,
        "items": [dict(item) for item in order["items"]],  # type: ignore[list-item]
        "subtotal": subtotal,
        "service_fee": service_fee,
        "discount": discount,
        "total": total,
    }


def make_order_processor(
    accept_check: AcceptFn,
    apply_service_fee: MoneyFn,
    apply_discount: MoneyFn,
) -> Callable[[list[Order]], list[Order]]:
    def process(orders: list[Order]) -> list[Order]:
        result: list[Order] = []
        for order in orders:
            if accept_check(order):
                result.append(with_amounts(order, apply_service_fee, apply_discount))
        return result

    return process
