from __future__ import annotations

import csv
from functools import singledispatch
import io
import json
from pathlib import Path
from typing import Any, Dict, List


def _parse_csv_text(text: str) -> List[Dict[str, Any]]:
    reader = csv.DictReader(io.StringIO(text))
    rows: List[Dict[str, Any]] = []
    for row in reader:
        rows.append(
            {
                "id": row["id"],
                "type": row["type"],
                "amount": float(row["amount"]),
                "currency": row["currency"],
                "status": row["status"],
            }
        )
    return rows


@singledispatch
def load_transactions(src: Any) -> List[Dict[str, Any]]:
    raise TypeError(f"Unsupported source type: {type(src)!r}")


@load_transactions.register
def _(src: str) -> List[Dict[str, Any]]:
    stripped = src.strip()
    if stripped.startswith("["):
        data = json.loads(stripped)
        assert isinstance(data, list)
        return data
    if "\n" in stripped and "," in stripped.splitlines()[0]:
        return _parse_csv_text(stripped)
    return load_transactions(Path(stripped))


@load_transactions.register
def _(src: Path) -> List[Dict[str, Any]]:
    content = src.read_text(encoding="utf-8")
    if src.suffix.lower() == ".csv":
        return _parse_csv_text(content)
    data = json.loads(content)
    assert isinstance(data, list)
    return data


@load_transactions.register
def _(src: io.TextIOBase) -> List[Dict[str, Any]]:
    content = src.read()
    stripped = content.strip()
    if stripped.startswith("["):
        data = json.loads(stripped)
        assert isinstance(data, list)
        return data
    return _parse_csv_text(stripped)


@load_transactions.register
def _(src: list) -> List[Dict[str, Any]]:
    for item in src:
        if not isinstance(item, dict):
            raise ValueError("Expected list of dicts")
    return list(src)
