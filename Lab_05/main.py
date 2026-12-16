from __future__ import annotations

from streams import chunked, cumulative_batch_counts, drop, infinite_record_stream, take


def main() -> None:
    stream = infinite_record_stream("tx")
    batches = chunked(stream, 4)
    selected = take(3, drop(2, batches))
    totals = list(cumulative_batch_counts(selected))

    print("Відібрані пакети (після пропуску 2 перших):", selected)
    print("Накопичувальна кількість записів:", totals)


if __name__ == "__main__":
    main()
