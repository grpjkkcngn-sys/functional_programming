from __future__ import annotations

from typing import List

from model import Directory, File, FSNode, Link, Renderable


def node_label(item: Renderable) -> str:
    return item.name


def render_tree(node: FSNode, indent: int = 0) -> str:
    prefix = "  " * indent
    match node:
        case File(name=fname, size=fsize, permissions=perm):
            return f"{prefix}- {fname} ({fsize} B, {perm})"
        case Link(name=lname, target=target_path, permissions=perm):
            return f"{prefix}@ {lname} -> {target_path} ({perm})"
        case Directory(name=dname, children=entries, permissions=perm):
            lines: List[str] = [f"{prefix}[{dname}/] ({perm})"]
            for child in entries:
                lines.append(render_tree(child, indent + 1))
            sep = chr(10)
            return sep.join(lines)
