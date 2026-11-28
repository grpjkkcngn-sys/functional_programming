from __future__ import annotations

from pathlib import Path

from core import rank_tracks, total_plays_by_reduce
from loaders import load_tracks


def main() -> None:
    print("=== Музичний каталог: конвеєр і поліморфне завантаження (Варіант 8) ===")
    data_path = Path(__file__).resolve().parent / "sample_data.json"
    raw_tracks = load_tracks(data_path)
    top_rock = rank_tracks(raw_tracks, genre="rock", top_n=3)
    for idx, track in enumerate(top_rock, start=1):
        print(
            f"  {idx}. {track.title} - {track.artist} "
            f"[{track.genre}, {track.duration}s]: {track.plays} plays"
        )
    total = total_plays_by_reduce(top_rock)
    print(f"Сумарна кількість прослуховувань (top-3): {total}")


if __name__ == "__main__":
    main()
