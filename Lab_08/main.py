from __future__ import annotations

from evaluator import execute
from model import AddVar, Print, Sequence, SetVar
from pretty import render


def main() -> None:
    prog = Sequence(
        (
            SetVar("x", 10),
            AddVar("x", 5),
            Print("x"),
            Sequence((SetVar("y", 3), AddVar("y", 7), Print("y"))),
        )
    )
    print("Програма:")
    print(render(prog))
    final_state = execute(prog)
    print("Вивід:", final_state.output)
    print("Стан змінних:", dict(final_state.env))


if __name__ == "__main__":
    main()
