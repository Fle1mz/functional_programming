from __future__ import annotations

from model import AddVar, Command, Print, Sequence, SetVar


def render(program: Command, indent: int = 0) -> str:
    pad = "  " * indent
    match program:
        case Print(expr=expr):
            return f"{pad}PRINT {expr}"
        case SetVar(name=name, value=val):
            return f"{pad}SET {name} = {val}"
        case AddVar(name=name, delta=delta):
            sign = "+" if delta >= 0 else "-"
            return f"{pad}ADD {name} {sign}= {abs(delta)}"
        case Sequence(commands=cmds):
            if not cmds:
                return f"{pad}SEQ {{}}"
            inner = "\n".join(render(c, indent + 1) for c in cmds)
            return f"{pad}SEQ {{\n{inner}\n{pad}}}"
