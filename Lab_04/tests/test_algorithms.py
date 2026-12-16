from algorithms import (
    _count_ways_cached,
    count_ways_iterative,
    count_ways_memoized,
    count_ways_recursive,
)


def test_coin_change_basic() -> None:
    coins = [1, 2, 5]
    assert count_ways_recursive(5, coins) == 4
    assert count_ways_memoized(5, coins) == 4
    assert count_ways_iterative(5, coins) == 4


def test_edge_cases() -> None:
    assert count_ways_memoized(0, [1, 2, 5]) == 1
    assert count_ways_memoized(-10, [1, 2, 5]) == 0
    assert count_ways_memoized(10, []) == 0
    assert count_ways_iterative(0, []) == 1


def test_input_not_mutated() -> None:
    coins = [5, 1, 2]
    _ = count_ways_memoized(10, coins)
    assert coins == [5, 1, 2]


def test_cache_api_and_parity() -> None:
    _count_ways_cached.cache_clear()
    assert _count_ways_cached.cache_info().currsize == 0

    for amount in (15, 30, 50):
        assert count_ways_memoized(amount, (1, 2, 5, 10)) == count_ways_iterative(
            amount, (1, 2, 5, 10)
        )
    assert _count_ways_cached.cache_info().hits > 0


def test_large_amount_iterative_vs_memoized() -> None:
    assert count_ways_memoized(200, (1, 5, 10, 25, 50)) == count_ways_iterative(
        200, (1, 5, 10, 25, 50)
    )
