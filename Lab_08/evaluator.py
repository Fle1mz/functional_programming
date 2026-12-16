from __future__ import annotations

from types import MappingProxyType
from model import AddVar, Command, ExecState, Print, Sequence, SetVar


class UndefinedVariableError(NameError):
    pass


def execute(program: Command, state: ExecState | None = None) -> ExecState:
    current = state if state is not None else ExecState.empty()

    match program:
        case SetVar(name=name, value=val):
            new_vars = {**current.vars, name: val}
            return ExecState(vars=MappingProxyType(new_vars), output=current.output)

        case AddVar(name=name, delta=delta):
            if name not in current.vars:
                raise UndefinedVariableError(f"Змінну '{name}' не визначено")
            new_vars = {**current.vars, name: current.vars[name] + delta}
            return ExecState(vars=MappingProxyType(new_vars), output=current.output)

        case Print(expr=expr):
            if expr.startswith("'") and expr.endswith("'") and len(expr) >= 2:
                rendered_val = expr[1:-1]
            elif expr in current.vars:
                rendered_val = str(current.vars[expr])
            else:
                raise UndefinedVariableError(f"Змінну '{expr}' не визначено для Print")
            return ExecState(
                vars=current.vars,
                output=current.output + (rendered_val,),
            )

        case Sequence(commands=cmds):
            acc = current
            for cmd in cmds:
                acc = execute(cmd, acc)
            return acc
