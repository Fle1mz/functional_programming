from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Literal, Mapping, Protocol, Tuple, TypeAlias, Union

OpName: TypeAlias = Literal["print", "set", "add", "seq"]


class SupportsOp(Protocol):
    @property
    def op(self) -> OpName: ...


@dataclass(frozen=True)
class Print:
    expr: str
    op: Literal["print"] = "print"


@dataclass(frozen=True)
class SetVar:
    name: str
    value: int
    op: Literal["set"] = "set"


@dataclass(frozen=True)
class AddVar:
    name: str
    delta: int
    op: Literal["add"] = "add"


@dataclass(frozen=True)
class Sequence:
    commands: Tuple[Command, ...]
    op: Literal["seq"] = "seq"


Command: TypeAlias = Union[Print, SetVar, AddVar, Sequence]


@dataclass(frozen=True)
class ExecState:
    vars: Mapping[str, int]
    output: Tuple[str, ...] = ()

    @staticmethod
    def empty() -> ExecState:
        return ExecState(vars=MappingProxyType({}), output=())
