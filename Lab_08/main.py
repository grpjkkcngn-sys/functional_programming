from __future__ import annotations

from evaluator import add_child, count_nodes, total_size
from model import Directory, File, Link
from pretty import render_tree


def build_sample_tree() -> Directory:
    docs = Directory(
        name="docs",
        children=(
            File(name="report.pdf", size=4096, permissions="r"),
            File(name="notes.txt", size=512, permissions="rw"),
        ),
    )
    src = Directory(
        name="src",
        children=(
            File(name="main.py", size=1024, permissions="rwx"),
            Link(name="latest_report", target="docs/report.pdf"),
        ),
    )
    root = Directory(name="project", children=(docs, src))
    return add_child(root, File(name="README.md", size=768, permissions="r"))


def main() -> None:
    print("=== Модель файлової системи на ADT (Варіант 8) ===")
    tree = build_sample_tree()
    print(render_tree(tree))
    print(f"Загальний розмір дерева: {total_size(tree)} B")
    stats = count_nodes(tree)
    print(
        f"Вузли: файлів={stats['file']}, "
        f"каталогів={stats['directory']}, посилань={stats['link']}"
    )


if __name__ == "__main__":
    main()
