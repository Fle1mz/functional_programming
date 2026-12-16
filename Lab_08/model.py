from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType
from typing import Literal, Protocol, TypeAlias

OpName: TypeAlias = Literal["print", "set", "add", "seq"]


class SupportsOp(Protocol):
    @property
    def op(self) -> OpName: ...


@dataclass(frozen=True)
class Print:
    var_name: str

    @property
    def op(self) -> OpName:
        return "print"


@dataclass(frozen=True)
class SetVar:
    var_name: str
    value: int

    @property
    def op(self) -> OpName:
        return "set"


@dataclass(frozen=True)
class AddVar:
    var_name: str
    delta: int

    @property
    def op(self) -> OpName:
        return "add"


@dataclass(frozen=True)
class Sequence:
    commands: tuple[Command, ...]

    @property
    def op(self) -> OpName:
        return "seq"


Command: TypeAlias = Print | SetVar | AddVar | Sequence


@dataclass(frozen=True)
class ExecState:
    env: Mapping[str, int]
    output: tuple[str, ...] = ()

    @staticmethod
    def empty() -> ExecState:
        return ExecState(env=MappingProxyType({}), output=())
