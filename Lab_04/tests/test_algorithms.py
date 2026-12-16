from __future__ import annotations

from algorithms import count_ways_iterative, count_ways_memoized, count_ways_recursive


def test_coin_change_implementations_match() -> None:
    coins = (1, 2, 5, 10)
    for amount in (0, 1, 5, 12, 25):
        r1 = count_ways_recursive(amount, coins)
        r2 = count_ways_memoized(amount, coins)
        r3 = count_ways_iterative(amount, coins)
        assert r1 == r2 == r3


def test_edge_cases_and_cache() -> None:
    count_ways_memoized.cache_clear()
    assert count_ways_memoized(-5, (1, 2)) == 0
    assert count_ways_memoized(10, ()) == 0
    assert count_ways_iterative(0, (1, 5)) == 1
    assert count_ways_memoized(20, (1, 2, 5)) == 29
    assert count_ways_memoized.cache_info().hits > 0
