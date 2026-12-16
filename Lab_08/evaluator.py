from __future__ import annotations

from types import MappingProxyType
from model import AddVar, Command, ExecState, Print, Sequence, SetVar


def execute(program: Command, state: ExecState | None = None) -> ExecState:
    current = state if state is not None else ExecState.empty()
    match program:
        case SetVar(var_name=name, value=val):
            new_env = MappingProxyType({**current.env, name: val})
            return ExecState(env=new_env, output=current.output)
        case AddVar(var_name=name, delta=delta):
            if name not in current.env:
                raise KeyError(f"Undefined variable: {name}")
            new_env = MappingProxyType({**current.env, name: current.env[name] + delta})
            return ExecState(env=new_env, output=current.output)
        case Print(var_name=name):
            if name not in current.env:
                raise KeyError(f"Undefined variable: {name}")
            line = f"{name} = {current.env[name]}"
            return ExecState(env=current.env, output=(*current.output, line))
        case Sequence(commands=cmds):
            acc = current
            for cmd in cmds:
                acc = execute(cmd, acc)
            return acc
