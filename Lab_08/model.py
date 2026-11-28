from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol, Tuple, TypeAlias

PermissionMode: TypeAlias = Literal["r", "rw", "rx", "rwx"]
NodeKind: TypeAlias = Literal["file", "directory", "link"]


class Renderable(Protocol):
    @property
    def name(self) -> str: ...


@dataclass(frozen=True)
class File:
    name: str
    size: int
    permissions: PermissionMode = "rw"

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("File name cannot be empty")
        if self.size < 0:
            raise ValueError("File size cannot be negative")


@dataclass(frozen=True)
class Link:
    name: str
    target: str
    permissions: PermissionMode = "rx"

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Link name cannot be empty")
        if not self.target.strip():
            raise ValueError("Link target cannot be empty")


@dataclass(frozen=True)
class Directory:
    name: str
    children: Tuple[FSNode, ...] = ()
    permissions: PermissionMode = "rwx"

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Directory name cannot be empty")


FSNode: TypeAlias = File | Directory | Link
