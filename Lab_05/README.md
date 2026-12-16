# Лабораторна робота №5 (Варіант 10: Пакетна обробка записів)

## Опис
Лінива пакетна обробка довільного потоку записів:
- генератор `chunked(it, k)` на базі `itertools.islice` та протоколу ітератора;
- утиліти `take`, `drop`, `sliding_window`, `infinite_record_stream` (`itertools.count`, `itertools.accumulate`);
- підтвердження лінивості через лічильник звернень до джерела.

## Запуск
```bash
pip install -r requirements.txt
pytest -q
mypy --strict streams.py main.py tests/
python main.py
```
