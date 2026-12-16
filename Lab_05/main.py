from __future__ import annotations

from streams import (
    batch_sizes_cumulative,
    infinite_record_stream,
    process_batches,
    sliding_window,
    take,
)


def main() -> None:
    stream = infinite_record_stream(1)
    selected_batches = process_batches(
        stream, batch_size=4, skip_batches=2, take_batches=3
    )
    print("Відібрані пакети (після пропуску 2 пакетів по 4 записи):")
    for idx, batch in enumerate(selected_batches, start=1):
        print(f"  Пакет {idx}: {batch}")

    print("Накопичувальна кількість записів:", batch_sizes_cumulative(selected_batches))

    windows = take(4, sliding_window(infinite_record_stream(10), 3))
    print("Перші 4 ковзні вікна по 3 записи:", windows)


if __name__ == "__main__":
    main()
