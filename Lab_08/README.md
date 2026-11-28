# Лабораторна робота №8 (Варіант 8: Файлова система)

## Опис
Проєкт реалізує алгебраїчний тип даних (ADT) для моделі файлової системи (`FSNode = File | Directory | Link`) із використанням незмінних `dataclass(frozen=True)`, обмежень `Literal`, структурного контракту `Protocol` та рекурсивного зіставлення зі зразком `match/case`.

## Структура проєкту
- `model.py` — опис вузлів `File`, `Directory`, `Link`, псевдоніму `FSNode`, `Literal` та `Renderable(Protocol)`.
- `evaluator.py` — чисті рекурсивні функції `total_size`, `count_nodes` та `add_child` на базі `match/case`.
- `pretty.py` — форматування дерева каталогу `render_tree` через `match/case`.
- `main.py` — демонстраційний запуск на вкладеному дереві директорій.
- `tests/test_fs_adt.py` — модульні тести `pytest`.
- `report/lab8.pdf` — оформлений PDF-звіт до лабораторної роботи №8.

## Команди запуску та перевірки
```bash
python3 main.py
python3 -m pytest -q
mypy --strict model.py evaluator.py pretty.py main.py
ruff check .
black --check .
```
