from __future__ import annotations

import time
from algorithms import (
    _count_ways_cached,
    count_ways_iterative,
    count_ways_memoized,
    count_ways_recursive,
)


def main() -> None:
    coins = (1, 2, 5, 10, 25, 50)
    amount = 120

    _count_ways_cached.cache_clear()

    t0 = time.perf_counter()
    res_naive = count_ways_recursive(amount, coins)
    t_naive = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    res_memo = count_ways_memoized(amount, coins)
    t_memo = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    res_iter = count_ways_iterative(amount, coins)
    t_iter = (time.perf_counter() - t0) * 1000

    print(f"Сума: {amount}, монети: {coins}")
    print(f"Наївна рекурсія:   {res_naive} способів ({t_naive:.3f} ms)")
    print(f"Мемоізація:        {res_memo} способів ({t_memo:.3f} ms)")
    print(f"Ітеративний DP:    {res_iter} способів ({t_iter:.3f} ms)")
    print("Cache info:", _count_ways_cached.cache_info())


if __name__ == "__main__":
    main()
