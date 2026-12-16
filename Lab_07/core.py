from __future__ import annotations

from functools import partial, reduce
from operator import add, attrgetter, itemgetter, methodcaller
from typing import Any, Callable, Dict, Iterable, Iterator, List, Mapping
from models import TransactionRank


def pipeline(value: Any, *funcs: Callable[[Any], Any]) -> Any:
    return reduce(lambda acc, fn: fn(acc), funcs, value)


get_id = itemgetter("id")
get_type = itemgetter("type")
get_amount = itemgetter("amount")
get_currency = itemgetter("currency")
get_status = itemgetter("status")

strip_str = methodcaller("strip")
upper_str = methodcaller("upper")
lower_str = methodcaller("lower")


def normalize_tx(tx: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "id": strip_str(str(get_id(tx))),
        "type": lower_str(strip_str(str(get_type(tx)))),
        "amount": float(get_amount(tx)),
        "currency": upper_str(strip_str(str(get_currency(tx)))),
        "status": upper_str(strip_str(str(get_status(tx)))),
    }


def is_successful(tx: Mapping[str, Any]) -> bool:
    return str(get_status(tx)) == "SUCCESS"


def convert_to_uah(
    tx: Mapping[str, Any], *, rates: Mapping[str, float]
) -> Dict[str, Any]:
    currency = str(get_currency(tx))
    if currency not in rates:
        raise ValueError(f"Невідома валюта: {currency}")
    converted = round(float(get_amount(tx)) * rates[currency], 2)
    return {**tx, "amount_uah": converted}


def to_rank_model(tx: Mapping[str, Any]) -> TransactionRank:
    return TransactionRank(
        tx_id=str(tx["id"]),
        tx_type=str(tx["type"]),
        amount_uah=float(tx["amount_uah"]),
    )


def mapf(fn: Callable[[Any], Any]) -> Callable[[Iterable[Any]], Iterator[Any]]:
    return partial(map, fn)


def filtf(pred: Callable[[Any], bool]) -> Callable[[Iterable[Any]], Iterator[Any]]:
    return partial(filter, pred)


def process_transactions(
    raw_items: Iterable[Mapping[str, Any]],
    *,
    rates: Mapping[str, float],
    top_n: int = 3,
) -> tuple[List[TransactionRank], float]:
    convert_step = partial(convert_to_uah, rates=rates)
    sort_step = partial(
        sorted,
        key=attrgetter("amount_uah", "tx_id"),
        reverse=True,
    )

    ranked_all: List[TransactionRank] = pipeline(
        raw_items,
        mapf(normalize_tx),
        filtf(is_successful),
        mapf(convert_step),
        mapf(to_rank_model),
        sort_step,
        list,
    )

    total_uah = round(reduce(add, map(attrgetter("amount_uah"), ranked_all), 0.0), 2)
    return ranked_all[:top_n], total_uah
