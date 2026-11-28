from __future__ import annotations

from typing import List

from closures import make_list_logger
from decorators import count_calls, timed


def bubble_sort(items: List[int]) -> List[int]:
    data = list(items)
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def insertion_sort(items: List[int]) -> List[int]:
    data = list(items)
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


def main() -> None:
    print("=== Профілювання навчальних алгоритмів (Варіант 8) ===")
    log_fn, logs = make_list_logger("BENCH")

    @timed("bubble_sort", unit="ms", logger=log_fn)
    @count_calls()
    def run_bubble(arr: List[int]) -> List[int]:
        return bubble_sort(arr)

    @timed("insertion_sort", unit="ms", logger=log_fn)
    @count_calls()
    def run_insertion(arr: List[int]) -> List[int]:
        return insertion_sort(arr)

    sample = [42, 17, 8, 99, 23, 5, 61, 14, 30, 2]
    res_b: List[int] = []
    for _ in range(3):
        res_b = run_bubble(sample)
        run_insertion(sample)

    bubble_calls = getattr(run_bubble, "get_calls")()
    insertion_calls = getattr(run_insertion, "get_calls")()
    print(f"Відсортований масив: {res_b}")
    print(f"Викликів bubble_sort: {bubble_calls}")
    print(f"Викликів insertion_sort: {insertion_calls}")
    print(f"Зафіксовано записів профілювання: {len(logs)}")


if __name__ == "__main__":
    main()
