from __future__ import annotations

import pytest

from closures import make_call_tracker, make_counter, make_list_logger
from decorators import benchmark_mode, count_calls, timed


def test_closures_state_and_isolation() -> None:
    c1 = make_counter(10)
    c2 = make_counter(0)
    assert c1() == 11
    assert c1() == 12
    assert c2() == 1

    hit, total, reset = make_call_tracker("quicksort")
    assert total() == 0
    assert hit() == 1
    assert hit() == 2
    assert total() == 2
    reset()
    assert total() == 0


def test_timed_with_injected_clock_and_logger() -> None:
    ticks = iter([10.0, 10.025])
    logs: list[str] = []

    @timed("algo_step", unit="ms", logger=logs.append, clock=lambda: next(ticks))
    def compute(x: int) -> int:
        return x * x

    assert compute(6) == 36
    assert len(logs) == 1
    assert "algo_step: 25.000 ms" in logs[0]


def test_timed_logs_even_on_exception() -> None:
    ticks = iter([1.0, 1.5])
    logs: list[str] = []

    @timed("failing_step", unit="s", logger=logs.append, clock=lambda: next(ticks))
    def fail() -> None:
        raise RuntimeError("bad input")

    with pytest.raises(RuntimeError):
        fail()
    assert len(logs) == 1
    assert "failing_step: 0.500 s" in logs[0]


def test_count_calls_and_wraps_metadata() -> None:
    events: list[tuple[str, int]] = []

    @count_calls(start=0, on_call=lambda name, n: events.append((name, n)))
    def binary_search_step(target: int) -> int:
        """Sample documented function."""
        return target + 1

    assert binary_search_step.__name__ == "binary_search_step"
    assert binary_search_step.__doc__ == "Sample documented function."
    assert hasattr(binary_search_step, "__wrapped__")

    assert binary_search_step(4) == 5
    assert binary_search_step(9) == 10
    assert getattr(binary_search_step, "get_calls")() == 2
    assert events == [("binary_search_step", 1), ("binary_search_step", 2)]

    getattr(binary_search_step, "reset_calls")()
    assert getattr(binary_search_step, "get_calls")() == 0


def test_decorator_composition_and_edge_cases() -> None:
    ticks = iter([0.0, 0.002])
    log_fn, entries = make_list_logger("TEST")

    @timed("composed", unit="ms", logger=log_fn, clock=lambda: next(ticks))
    @benchmark_mode("strict", logger=log_fn)
    @count_calls()
    def sample_algo(n: int) -> int:
        return n * 2

    assert sample_algo(7) == 14
    assert getattr(sample_algo, "get_calls")() == 1
    assert len(entries) == 2
    assert "[TEST] [strict] start sample_algo" in entries[0]
    assert "[TEST] [timed] composed: 2.000 ms" in entries[1]

    with pytest.raises(ValueError):
        bad_unit: object = "ns"
        timed("bad", unit=bad_unit)
