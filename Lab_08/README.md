# Лабораторна робота №8 (Варіант 10: Міні-мова команд)

## Опис
Алгебраїчні типи даних (ADT) у Python для міні-мови команд:
- незмінні `@dataclass(frozen=True)` вузли: `Print`, `SetVar`, `AddVar`, `Sequence`;
- `TypeAlias` (`Command`), `Literal` для імен операцій (`OpName = Literal["print", "set", "add", "seq"]`);
- структурний контракт `Protocol` (`SupportsOp`);
- чистий інтерпретатор `execute(program, state)` та форматувальник `render(program)` через структурний pattern matching (`match/case`) без мутації стану.

## Запуск
```bash
pip install -r requirements.txt
pytest -q
mypy --strict model.py evaluator.py pretty.py main.py tests/
python main.py
```
