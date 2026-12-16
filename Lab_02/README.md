# Лабораторна робота №2 (Варіант 10: Курси онлайн-платформи)

## Опис
Функціональний конвеєр обробки даних про онлайн-курси з використанням лінивих генераторів, `filter`, `lambda`, композиції `compose` та агрегації `functools.reduce`.

## Запуск та перевірка
```bash
pip install -r requirements.txt
pytest -q
mypy --strict core.py app.py tests/
python app.py --top 3 --category Programming --factor 1.2
```
