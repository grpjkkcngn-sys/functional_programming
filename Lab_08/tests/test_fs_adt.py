from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from evaluator import add_child, count_nodes, total_size
from model import Directory, File, Link
from pretty import node_label, render_tree


def test_single_nodes_and_protocol() -> None:
    f = File(name="data.bin", size=2048, permissions="r")
    lnk = Link(name="shortcut", target="/tmp/data.bin")
    d = Directory(name="empty")

    assert total_size(f) == 2048
    assert total_size(lnk) == 0
    assert total_size(d) == 0

    assert node_label(f) == "data.bin"
    assert node_label(lnk) == "shortcut"
    assert node_label(d) == "empty"


def test_nested_tree_size_counts_and_render() -> None:
    sub = Directory(
        name="sub",
        children=(
            File(name="a.py", size=300),
            Link(name="ref", target="a.py"),
        ),
    )
    root = Directory(
        name="root",
        children=(
            File(name="init.py", size=100),
            sub,
        ),
    )

    assert total_size(root) == 400
    assert count_nodes(root) == {"file": 2, "directory": 2, "link": 1}

    rendered = render_tree(root)
    sep = chr(10)
    expected = sep.join(
        [
            "[root/] (rwx)",
            "  - init.py (100 B, rw)",
            "  [sub/] (rwx)",
            "    - a.py (300 B, rw)",
            "    @ ref -> a.py (rx)",
        ]
    )
    assert rendered == expected


def test_immutability_and_pure_update() -> None:
    f = File(name="config.ini", size=64)
    base_dir = Directory(name="etc", children=(f,))
    updated_dir = add_child(base_dir, File(name="hosts", size=128))

    assert len(base_dir.children) == 1
    assert len(updated_dir.children) == 2
    assert total_size(base_dir) == 64
    assert total_size(updated_dir) == 192

    with pytest.raises(FrozenInstanceError):
        setattr(f, "size", 999)


def test_invalid_node_parameters() -> None:
    with pytest.raises(ValueError):
        File(name="   ", size=10)
    with pytest.raises(ValueError):
        File(name="bad.bin", size=-5)
    with pytest.raises(ValueError):
        Link(name="broken", target="")
    with pytest.raises(ValueError):
        Directory(name="")
