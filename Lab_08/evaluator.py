from __future__ import annotations

from typing import Dict

from model import Directory, File, FSNode, Link, NodeKind


def total_size(node: FSNode) -> int:
    match node:
        case File(size=file_size):
            return file_size
        case Link():
            return 0
        case Directory(children=entries):
            return sum(total_size(child) for child in entries)


def count_nodes(node: FSNode) -> Dict[NodeKind, int]:
    match node:
        case File():
            return {"file": 1, "directory": 0, "link": 0}
        case Link():
            return {"file": 0, "directory": 0, "link": 1}
        case Directory(children=entries):
            totals: Dict[NodeKind, int] = {"file": 0, "directory": 1, "link": 0}
            for child in entries:
                sub = count_nodes(child)
                totals["file"] += sub["file"]
                totals["directory"] += sub["directory"]
                totals["link"] += sub["link"]
            return totals


def add_child(directory: Directory, child: FSNode) -> Directory:
    return Directory(
        name=directory.name,
        children=directory.children + (child,),
        permissions=directory.permissions,
    )
