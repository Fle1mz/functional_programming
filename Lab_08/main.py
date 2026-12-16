from __future__ import annotations

from evaluator import execute
from model import AddVar, Print, Sequence, SetVar
from pretty import render


def main() -> None:
    program = Sequence(
        (
            SetVar("x", 10),
            AddVar("x", 5),
            Print("'Поточне значення x:'"),
            Print("x"),
            Sequence(
                (
                    SetVar("y", 100),
                    AddVar("y", -25),
                    Print("y"),
                )
            ),
        )
    )

    print("=== Код програми ===")
    print(render(program))

    final_state = execute(program)
    print("\n=== Вивід програми ===")
    for line in final_state.output:
        print(">", line)
    print("Фінальні змінні:", dict(final_state.vars))


if __name__ == "__main__":
    main()
