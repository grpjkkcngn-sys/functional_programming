# Лабораторна робота №7 (Варіант 8: Музичний каталог)

## Опис
Проєкт реалізує функціональний конвеєр обробки музичних треків на базі `functools.reduce`, `functools.partial`, засобів модуля `operator` (`itemgetter`, `methodcaller`, `attrgetter`), поліморфного завантажувача `@singledispatch` для JSON/CSV/шляхів/потоків/списків та класу `TrackRank` із декоратором `@total_ordering`.

## Структура проєкту
- `models.py` — модель треку `TrackRank` із повним порядком `@total_ordering`.
- `loaders.py` — поліморфна функція `load_tracks` на базі `@singledispatch` з підтримкою JSON та CSV.
- `core.py` — конвеєр `pipeline`, нормалізація, фільтрація, багатокритеріальне ранжування та агрегація.
- `main.py` — демонстраційний запуск конвеєра на `sample_data.json`.
- `tests/test_lab07.py` — модульні тести `pytest`.
- `report/lab7.pdf` — оформлений PDF-звіт до лабораторної роботи №7.

## Команди запуску та перевірки
```bash
python3 main.py
python3 -m pytest -q
mypy --strict models.py loaders.py core.py main.py
ruff check .
black --check .
```
