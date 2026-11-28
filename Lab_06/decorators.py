from __future__ import annotations

import functools
import time
from typing import Callable, Literal, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

TimeUnit = Literal["s", "ms", "us"]


def timed(
    label: str | None = None,
    *,
    unit: TimeUnit = "ms",
    logger: Callable[[str], None] = print,
    clock: Callable[[], float] = time.perf_counter,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    factors: dict[TimeUnit, float] = {"s": 1.0, "ms": 1e3, "us": 1e6}
    if unit not in factors:
        raise ValueError(f"Unsupported unit: {unit}")
    scale = factors[unit]

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        tag = label or func.__name__

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            start = clock()
            try:
                return func(*args, **kwargs)
            finally:
                elapsed = (clock() - start) * scale
                logger(f"[timed] {tag}: {elapsed:.3f} {unit}")

        return wrapper

    return decorator


def count_calls(
    start: int = 0,
    *,
    on_call: Callable[[str, int], None] | None = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        calls = start

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            nonlocal calls
            calls += 1
            if on_call is not None:
                on_call(func.__name__, calls)
            return func(*args, **kwargs)

        def get_calls() -> int:
            return calls

        def reset_calls() -> None:
            nonlocal calls
            calls = start

        setattr(wrapper, "get_calls", get_calls)
        setattr(wrapper, "reset_calls", reset_calls)
        return wrapper

    return decorator


def benchmark_mode(
    mode: Literal["strict", "lenient"] = "strict",
    *,
    logger: Callable[[str], None] = lambda _: None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            logger(f"[{mode}] start {func.__name__}")
            try:
                return func(*args, **kwargs)
            except Exception as exc:
                logger(f"[{mode}] error in {func.__name__}: {exc!r}")
                raise

        return wrapper

    return decorator
