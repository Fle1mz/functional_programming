# Лабораторна робота №7 (Варіант 10: Банківські транзакції)

## Опис
- `pipeline(value, *funcs)` на основі `functools.reduce`;
- `functools.partial` для конвертації валют та налаштування кроків конвеєра;
- засоби модуля `operator`: `itemgetter`, `attrgetter`, `methodcaller`;
- поліморфне завантаження транзакцій `load_transactions` через `@singledispatch` (JSON-рядок, `.json`/`.csv` файл через `str` або `Path`, відкритий потік `io.TextIOBase`, `list`);
- модель `TransactionRank` з `@total_ordering`.

## Запуск
```bash
pip install -r requirements.txt
pytest -q
mypy --strict models.py loaders.py core.py main.py tests/
python main.py
```
