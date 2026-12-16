from __future__ import annotations

import csv
import io
import json
from functools import singledispatch
from pathlib import Path
from typing import Any


@singledispatch
def load_transactions(source: Any) -> list[dict[str, Any]]:
    raise TypeError(f"Unsupported source type: {type(source)!r}")


@load_transactions.register
def _(source: list) -> list[dict[str, Any]]:
    return [dict(item) for item in source]


@load_transactions.register
def _(source: Path) -> list[dict[str, Any]]:
    if source.suffix.lower() == ".csv":
        with source.open("r", encoding="utf-8", newline="") as f:
            return load_transactions(f)
    data: list[dict[str, Any]] = json.loads(source.read_text(encoding="utf-8"))
    return data


@load_transactions.register
def _(source: str) -> list[dict[str, Any]]:
    stripped = source.strip()
    if stripped.startswith("["):
        data: list[dict[str, Any]] = json.loads(stripped)
        return data
    return load_transactions(Path(source))


@load_transactions.register
def _(source: io.TextIOBase) -> list[dict[str, Any]]:
    reader = csv.DictReader(source)
    rows: list[dict[str, Any]] = []
    for row in reader:
        rows.append(
            {
                "id": row["id"],
                "status": row["status"],
                "currency": row["currency"],
                "amount": float(row["amount"]),
            }
        )
    return rows
