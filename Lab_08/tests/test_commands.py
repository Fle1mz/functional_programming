from dataclasses import FrozenInstanceError
from types import MappingProxyType
import pytest
from evaluator import UndefinedVariableError, execute
from model import AddVar, ExecState, Print, Sequence, SetVar, SupportsOp
from pretty import render


def test_protocol_structural_typing() -> None:
    cmd: SupportsOp = SetVar("a", 1)
    assert cmd.op == "set"


def test_execute_nested_sequence_and_immutability() -> None:
    initial = ExecState(vars=MappingProxyType({"base": 5}), output=("start",))
    prog = Sequence(
        (
            SetVar("x", 10),
            AddVar("x", 7),
            Sequence((AddVar("base", -2), Print("x"), Print("base"))),
        )
    )

    result = execute(prog, initial)

    assert dict(initial.vars) == {"base": 5}
    assert initial.output == ("start",)

    assert dict(result.vars) == {"base": 3, "x": 17}
    assert result.output == ("start", "17", "3")


def test_undefined_variable_errors() -> None:
    with pytest.raises(UndefinedVariableError):
        execute(AddVar("missing", 1))

    with pytest.raises(UndefinedVariableError):
        execute(Print("missing"))


def test_frozen_nodes() -> None:
    node = SetVar("x", 1)
    with pytest.raises(FrozenInstanceError):
        node.value = 2  # type: ignore[misc]


def test_render_output() -> None:
    prog = Sequence((SetVar("a", 1), AddVar("a", -3), Print("'ok'")))
    text = render(prog)
    assert "SEQ {" in text
    assert "SET a = 1" in text
    assert "ADD a -= 3" in text
    assert "PRINT 'ok'" in text
