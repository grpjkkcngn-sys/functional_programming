# Лабораторна робота №6 (Варіант 8: Профілювання навчальних алгоритмів)

## Опис
Проєкт демонструє роботу замикань зі збереженням стану (`make_counter`, `make_call_tracker`, `make_list_logger`) та параметризованих декораторів (`@timed`, `@count_calls`, `@benchmark_mode`) із використанням `functools.wraps`, `ParamSpec`, `TypeVar` та інʼєкції залежностей (`clock`, `logger`, `on_call`).

## Структура проєкту
- `closures.py` — фабрики замикань зі станом на базі `nonlocal`.
- `decorators.py` — параметризовані декоратори для вимірювання часу та підрахунку викликів.
- `main.py` — порівняльне профілювання навчальних алгоритмів сортування (`bubble_sort`, `insertion_sort`).
- `tests/test_decorators.py` — детерміновані тести `pytest` без реальних затримок часу.
- `report/Lab6_Lekhnovskyi.pdf` — оформлений PDF-звіт до лабораторної роботи №6.

## Команди запуску та перевірки
```bash
python3 main.py
python3 -m pytest -q
mypy --strict closures.py decorators.py main.py
ruff check .
black --check .
```
