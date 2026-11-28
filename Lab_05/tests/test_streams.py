from __future__ import annotations

from itertools import count
from typing import Iterator

import pytest

from streams import (
    analyze_log_windows,
    cumulative_severity,
    drop,
    filter_logs,
    sample_infinite_logs,
    skip_until_first_alert,
    sliding_window,
    take,
    take_while_not_critical,
)


def test_filter_and_windows_on_infinite_stream() -> None:
    stream = sample_infinite_logs()
    windows = list(analyze_log_windows(stream, limit=4, window_size=2))
    assert len(windows) == 3
    assert windows[0] == (
        "[0002] WARNING: High memory usage detected",
        "[0004] ERROR: Database connection timeout",
    )
    assert windows[2] == (
        "[0006] WARNING: Slow disk response",
        "[0007] ERROR: Failed to parse payload",
    )


def test_laziness_consumes_minimal_elements() -> None:
    consumed = 0

    def tracked_logs() -> Iterator[str]:
        nonlocal consumed
        for i in count(1):
            consumed += 1
            if i % 2 == 0:
                yield f"[{i}] ERROR: failure"
            else:
                yield f"[{i}] INFO: ok"

    windows = list(analyze_log_windows(tracked_logs(), limit=3, window_size=2))
    assert len(windows) == 2
    assert consumed == 6


def test_take_and_drop_behavior() -> None:
    numbers = count(1)
    assert take(4, numbers) == [1, 2, 3, 4]
    assert take(3, drop(2, numbers)) == [7, 8, 9]


def test_cumulative_severity_and_while_helpers() -> None:
    logs = [
        "INFO: boot",
        "DEBUG: init",
        "WARNING: slow network",
        "ERROR: disk full",
        "CRITICAL: system halt",
        "ERROR: unreachable",
    ]
    before_crit = list(take_while_not_critical(logs))
    assert len(before_crit) == 4
    after_noise = list(skip_until_first_alert(logs))
    assert after_noise[0] == "WARNING: slow network"
    assert list(cumulative_severity(before_crit, limit=5)) == [1, 3]


def test_edge_cases_and_validation() -> None:
    assert list(filter_logs([])) == []
    assert list(analyze_log_windows([], limit=5, window_size=2)) == []
    empty_win = list(
        analyze_log_windows(sample_infinite_logs(), limit=0, window_size=2)
    )
    assert empty_win == []
    assert list(sliding_window(["only_one"], k=3)) == []
    assert take(0, count(1)) == []

    with pytest.raises(ValueError):
        take(-1, count(1))
    with pytest.raises(ValueError):
        list(drop(-2, count(1)))
    with pytest.raises(ValueError):
        list(sliding_window([1, 2, 3], k=0))
    with pytest.raises(ValueError):
        analyze_log_windows([], limit=-1)
