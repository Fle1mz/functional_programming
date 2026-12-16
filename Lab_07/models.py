from __future__ import annotations

from dataclasses import dataclass
from functools import total_ordering


@total_ordering
@dataclass(frozen=True)
class TransactionRank:
    tx_id: str
    tx_type: str
    amount_uah: float

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TransactionRank):
            return NotImplemented
        return (self.amount_uah, self.tx_id) == (other.amount_uah, other.tx_id)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, TransactionRank):
            return NotImplemented
        return (self.amount_uah, self.tx_id) < (other.amount_uah, other.tx_id)
