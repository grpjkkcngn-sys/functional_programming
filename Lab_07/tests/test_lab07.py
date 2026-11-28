from __future__ import annotations

import json
from pathlib import Path

import pytest

from core import normalize_track, pipeline, rank_tracks, total_plays_by_reduce
from loaders import load_tracks
from models import TrackRank


def sample_rows() -> list[dict[str, object]]:
    return [
        {
            "title": "  echoes of dawn  ",
            "artist": "  aria pulse ",
            "genre": " ROCK ",
            "duration": "215",
            "plays": "18400",
        },
        {
            "title": "neon drift",
            "artist": "synth wave",
            "genre": "electronic",
            "duration": "190",
            "plays": "25000",
        },
        {
            "title": "iron horizon",
            "artist": "steel chord",
            "genre": "rock",
            "duration": "240",
            "plays": "18400",
        },
        {
            "title": "amber sky",
            "artist": "solaris",
            "genre": "rock",
            "duration": "180",
            "plays": "32000",
        },
    ]


def test_pipeline_and_partial_operator_ranking() -> None:
    ranked = rank_tracks(sample_rows(), genre="rock", top_n=2)
    assert [t.title for t in ranked] == ["Amber Sky", "Echoes Of Dawn"]
    assert total_plays_by_reduce(ranked) == 50400

    step_res = pipeline(3, lambda x: x + 2, lambda x: x * 4)
    assert step_res == 20

    norm = normalize_track(sample_rows()[0])
    assert norm["title"] == "Echoes Of Dawn"
    assert norm["genre"] == "rock"
    assert isinstance(norm["plays"], int)


def test_singledispatch_json_csv_path_file_list(tmp_path: Path) -> None:
    rows = sample_rows()
    json_str = json.dumps(rows)
    json_file = tmp_path / "tracks.json"
    json_file.write_text(json_str, encoding="utf-8")

    csv_file = tmp_path / "tracks.csv"
    csv_lines = [
        "title,artist,genre,duration,plays",
        "Echoes,Aria,rock,215,18400",
        "Amber Sky,Solaris,rock,180,32000",
    ]
    sep = chr(10)
    csv_file.write_text(sep.join(csv_lines) + sep, encoding="utf-8")

    from_str = load_tracks(json_str)
    from_path = load_tracks(json_file)
    from_list = load_tracks(rows)
    from_csv = load_tracks(csv_file)

    with json_file.open("r", encoding="utf-8") as fh:
        from_stream = load_tracks(fh)

    assert len(from_str) == 4
    assert len(from_path) == 4
    assert len(from_stream) == 4
    assert len(from_list) == 4
    assert len(from_csv) == 2
    assert from_csv[1]["title"] == "Amber Sky"


def test_total_ordering_all_comparisons_and_not_implemented() -> None:
    t_high = TrackRank("Alpha", "Band", "rock", 200, 5000)
    t_mid = TrackRank("Beta", "Band", "rock", 200, 3000)
    t_low = TrackRank("Gamma", "Band", "rock", 200, 3000)

    assert t_low < t_mid < t_high
    assert t_mid > t_low
    assert t_low <= t_mid
    assert t_high >= t_mid
    assert t_low != t_mid

    assert t_low.__eq__("not_a_track") is NotImplemented
    assert t_low.__lt__(12345) is NotImplemented


def test_invalid_inputs_and_empty_source() -> None:
    assert rank_tracks([], genre="rock", top_n=3) == []
    with pytest.raises(ValueError):
        rank_tracks(sample_rows(), genre="rock", top_n=-1)
    with pytest.raises(TypeError):
        load_tracks(999)
