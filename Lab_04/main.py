from __future__ import annotations

import time
from algorithms import count_ways_iterative, count_ways_memoized, count_ways_recursive


def main() -> None:
    coins = (1, 2, 5, 10, 25)
    amount = 65

    t0 = time.perf_counter()
    res_rec = count_ways_recursive(amount, coins)
    dt_rec = (time.perf_counter() - t0) * 1000

    count_ways_memoized.cache_clear()
    t1 = time.perf_counter()
    res_memo = count_ways_memoized(amount, coins)
    dt_memo = (time.perf_counter() - t1) * 1000

    t2 = time.perf_counter()
    res_iter = count_ways_iterative(amount, coins)
    dt_iter = (time.perf_counter() - t2) * 1000

    print(f"Сума = {amount}, монети = {coins}")
    print(f"Рекурсія:    {res_rec} способів ({dt_rec:.3f} мс)")
    print(f"Мемоізація:  {res_memo} способів ({dt_memo:.3f} мс), cache={count_ways_memoized.cache_info()}")
    print(f"Ітеративно:  {res_iter} способів ({dt_iter:.3f} мс)")


if __name__ == "__main__":
    main()
