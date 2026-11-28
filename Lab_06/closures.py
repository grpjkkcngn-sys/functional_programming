from __future__ import annotations

from typing import Callable, Dict, Tuple


def make_counter(start: int = 0) -> Callable[[], int]:
    count = start

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def make_call_tracker(
    name: str,
) -> Tuple[Callable[[], int], Callable[[], int], Callable[[], None]]:
    calls = 0

    def hit() -> int:
        nonlocal calls
        calls += 1
        return calls

    def total() -> int:
        return calls

    def reset() -> None:
        nonlocal calls
        calls = 0

    return hit, total, reset


def make_list_logger(
    prefix: str = "PROFILE",
) -> Tuple[Callable[[str], None], list[str]]:
    entries: list[str] = []

    def log(message: str) -> None:
        entries.append(f"[{prefix}] {message}")

    return log, entries


def summarize_profiles(
    counters: Dict[str, Callable[[], int]],
) -> Dict[str, int]:
    return {algo: getter() for algo, getter in counters.items()}
