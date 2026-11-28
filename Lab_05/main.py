from __future__ import annotations

from streams import (
    analyze_log_windows,
    cumulative_severity,
    drop,
    sample_infinite_logs,
    take,
)


def main() -> None:
    print("=== Лінивий аналіз потоку логів (Варіант 8) ===")
    raw_stream = sample_infinite_logs()
    skipped_stream = drop(3, raw_stream)

    windows = list(analyze_log_windows(skipped_stream, limit=5, window_size=2))
    print("Вікна сусідніх ERROR/WARNING (перші 5 збігів, k=2):")
    for idx, win in enumerate(windows, start=1):
        print(f"  Вікно #{idx}: {win[0]}  ||  {win[1]}")

    severity = take(5, cumulative_severity(sample_infinite_logs(), limit=5))
    print(f"Накопичена критичність подій (accumulate): {severity}")


if __name__ == "__main__":
    main()
