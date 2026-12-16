from __future__ import annotations

import pytest
from evaluator import execute
from model import AddVar, ExecState, Print, Sequence, SetVar
from pretty import render


def test_execute_and_immutability() -> None:
    initial = ExecState.empty()
    prog = Sequence((SetVar("a", 4), AddVar("a", 6), Print("a")))
    result = execute(prog, initial)

    assert dict(initial.env) == {}
    assert initial.output == ()
    assert dict(result.env) == {"a": 10}
    assert result.output == ("a = 10",)
    assert "SET a = 4" in render(prog)


def test_undefined_variable_raises() -> None:
    with pytest.raises(KeyError):
        execute(AddVar("missing", 1))
