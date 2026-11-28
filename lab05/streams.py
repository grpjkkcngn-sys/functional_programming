from __future__ import annotations

from collections import deque
from itertools import accumulate, count, dropwhile, islice, repeat, takewhile
from typing import Iterable, Iterator, Sequence, Tuple, TypeVar

T = TypeVar("T")

DEFAULT_LEVELS: Tuple[str, ...] = ("ERROR", "WARNING")


def log_stream(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        cleaned = line.strip()
        if cleaned:
            yield cleaned


def sample_infinite_logs(
    templates: Sequence[str] | None = None,
) -> Iterator[str]:
    base_templates = templates or (
        "INFO: Service heartbeat ok",
        "WARNING: High memory usage detected",
        "DEBUG: Cache lookup miss",
        "ERROR: Database connection timeout",
        "INFO: Request processed",
        "WARNING: Slow disk response",
        "ERROR: Failed to parse payload",
    )
    size = len(base_templates)
    for idx in count(1):
        msg = base_templates[(idx - 1) % size]
        yield f"[{idx:04d}] {msg}"


def take(n: int, it: Iterable[T]) -> list[T]:
    if n < 0:
        raise ValueError("n must be non-negative")
    return list(islice(it, n))


def drop(n: int, it: Iterable[T]) -> Iterator[T]:
    if n < 0:
        raise ValueError("n must be non-negative")
    iterator = iter(it)
    next(islice(iterator, n, n), None)
    return iterator


def sliding_window(it: Iterable[T], k: int) -> Iterator[Tuple[T, ...]]:
    if k <= 0:
        raise ValueError("window size k must be positive")
    iterator = iter(it)
    window: deque[T] = deque(maxlen=k)
    for _ in range(k):
        try:
            window.append(next(iterator))
        except StopIteration:
            return
    yield tuple(window)
    for item in iterator:
        window.append(item)
        yield tuple(window)


def is_alert_log(
    line: str, levels: Tuple[str, ...] = DEFAULT_LEVELS
) -> bool:
    upper_line = line.upper()
    return any(level in upper_line for level in levels)


def filter_logs(
    lines: Iterable[str],
    levels: Tuple[str, ...] = DEFAULT_LEVELS,
) -> Iterator[str]:
    return (
        line
        for line in log_stream(lines)
        if is_alert_log(line, levels)
    )


def analyze_log_windows(
    lines: Iterable[str],
    limit: int,
    window_size: int = 2,
    levels: Tuple[str, ...] = DEFAULT_LEVELS,
) -> Iterator[Tuple[str, ...]]:
    if limit < 0:
        raise ValueError("limit must be non-negative")
    filtered = filter_logs(lines, levels)
    limited = islice(filtered, limit)
    return sliding_window(limited, window_size)


def error_weights(
    lines: Iterable[str],
    levels: Tuple[str, ...] = DEFAULT_LEVELS,
) -> Iterator[int]:
    for line in filter_logs(lines, levels):
        yield 2 if "ERROR" in line.upper() else 1


def cumulative_severity(
    lines: Iterable[str],
    limit: int,
    levels: Tuple[str, ...] = DEFAULT_LEVELS,
) -> Iterator[int]:
    if limit < 0:
        raise ValueError("limit must be non-negative")
    weights = islice(error_weights(lines, levels), limit)
    return accumulate(weights)


def skip_until_first_alert(
    lines: Iterable[str],
    levels: Tuple[str, ...] = DEFAULT_LEVELS,
) -> Iterator[str]:
    return dropwhile(
        lambda line: not is_alert_log(line, levels),
        log_stream(lines),
    )


def take_while_not_critical(
    lines: Iterable[str],
    critical_marker: str = "CRITICAL",
) -> Iterator[str]:
    marker = critical_marker.upper()
    return takewhile(
        lambda line: marker not in line.upper(),
        log_stream(lines),
    )


def repeated_header(title: str, times: int) -> Iterator[str]:
    if times < 0:
        raise ValueError("times must be non-negative")
    return repeat(title, times)
