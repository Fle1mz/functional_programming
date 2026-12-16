from __future__ import annotations

from functools import lru_cache


def count_ways_recursive(amount: int, coins: tuple[int, ...]) -> int:
    if amount == 0:
        return 1
    if amount < 0 or not coins:
        return 0
    first, rest = coins[0], coins[1:]
    return count_ways_recursive(amount - first, coins) + count_ways_recursive(amount, rest)


@lru_cache(maxsize=None)
def count_ways_memoized(amount: int, coins: tuple[int, ...]) -> int:
    if amount == 0:
        return 1
    if amount < 0 or not coins:
        return 0
    first, rest = coins[0], coins[1:]
    return count_ways_memoized(amount - first, coins) + count_ways_memoized(amount, rest)


def count_ways_iterative(amount: int, coins: tuple[int, ...]) -> int:
    if amount < 0:
        return 0
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        if coin <= 0:
            continue
        for current in range(coin, amount + 1):
            dp[current] += dp[current - coin]
    return dp[amount]
