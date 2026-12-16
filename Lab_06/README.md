# Лабораторна робота №6 (Варіант 10: Транзакційний повтор операцій)

## Опис
Реалізовано:
- замикання зі станом (`make_tx_id_generator`) для генерації унікальних ідентифікаторів транзакцій;
- замикання-логер (`make_memory_logger`);
- параметризований декоратор `@retries` з ін'єкцією `sleep` та `logger`;
- параметризований декоратор `@idempotent` з ізольованим станом виконаних ключів у closure;
- параметризований декоратор `@timed`.

## Запуск
```bash
pip install -r requirements.txt
pytest -q
mypy --strict closures.py decorators.py main.py tests/
python main.py
```
