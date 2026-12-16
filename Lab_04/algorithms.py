from __future__ import annotations

from functools import lru_cache
from typing import Sequence


def count_ways_recursive(amount: int, coins: Sequence[int]) -> int:
    if amount < 0:
        return 0
    if amount == 0:
        return 1
    if not coins:
        return 0
    first, rest = coins[0], coins[1:]
    return count_ways_recursive(amount - first, coins) + count_ways_recursive(
        amount, rest
    )


@lru_cache(maxsize=None)
def _count_ways_cached(amount: int, coins: tuple[int, ...]) -> int:
    if amount < 0:
        return 0
    if amount == 0:
        return 1
    if not coins:
        return 0
    first, rest = coins[0], coins[1:]
    return _count_ways_cached(amount - first, coins) + _count_ways_cached(amount, rest)


def count_ways_memoized(amount: int, coins: Sequence[int]) -> int:
    valid_coins = tuple(sorted({c for c in coins if c > 0}, reverse=True))
    if amount < 0:
        return 0
    if amount == 0:
        return 1
    if not valid_coins:
        return 0
    return _count_ways_cached(amount, valid_coins)


def count_ways_iterative(amount: int, coins: Sequence[int]) -> int:
    if amount < 0:
        return 0
    if amount == 0:
        return 1
    valid_coins = sorted({c for c in coins if c > 0})
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in valid_coins:
        for current in range(coin, amount + 1):
            dp[current] += dp[current - coin]
    return dp[amount]
