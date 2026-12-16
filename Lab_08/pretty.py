from __future__ import annotations

from model import AddVar, Command, Print, Sequence, SetVar


def render(program: Command, indent: int = 0) -> str:
    pad = "  " * indent
    match program:
        case SetVar(var_name=name, value=val):
            return f"{pad}SET {name} = {val}"
        case AddVar(var_name=name, delta=delta):
            return f"{pad}ADD {name} += {delta}"
        case Print(var_name=name):
            return f"{pad}PRINT {name}"
        case Sequence(commands=cmds):
            inner = "\n".join(render(c, indent + 1) for c in cmds)
            return f"{pad}SEQ:\n{inner}"
