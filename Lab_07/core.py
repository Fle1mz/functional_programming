from __future__ import annotations

from collections.abc import Callable
from functools import partial, reduce
from operator import attrgetter, itemgetter, methodcaller
from typing import Any
from models import TransactionRank


def pipeline(*funcs: Callable[[Any], Any]) -> Callable[[Any], Any]:
    return lambda data: reduce(lambda acc, fn: fn(acc), funcs, data)


def convert_to_uah(rates: dict[str, float], tx: dict[str, Any]) -> dict[str, Any]:
    norm_status = methodcaller("upper")(str(tx["status"]))
    currency = str(tx["currency"]).upper()
    amount_uah = round(float(tx["amount"]) * rates.get(currency, 1.0), 2)
    return {**tx, "status": norm_status, "amount_uah": amount_uah}


def filter_succeeded(txs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    get_status = itemgetter("status")
    return [tx for tx in txs if get_status(tx) == "SUCCEEDED"]


def rank_transactions(txs: list[dict[str, Any]]) -> list[TransactionRank]:
    ranked = [TransactionRank(amount_uah=float(tx["amount_uah"]), tx_id=str(tx["id"])) for tx in txs]
    return sorted(ranked, key=attrgetter("amount_uah", "tx_id"), reverse=True)


def total_amount_uah(ranked: list[TransactionRank]) -> float:
    return round(reduce(lambda acc, r: acc + r.amount_uah, ranked, 0.0), 2)
