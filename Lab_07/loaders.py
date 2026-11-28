from __future__ import annotations

import csv
import io
import json
from functools import singledispatch
from pathlib import Path
from typing import Any, Dict, List, Sequence


def _parse_csv_text(raw_text: str) -> List[Dict[str, Any]]:
    reader = csv.DictReader(io.StringIO(raw_text))
    return [dict(row) for row in reader]


def _parse_json_text(raw_text: str) -> List[Dict[str, Any]]:
    parsed = json.loads(raw_text)
    if not isinstance(parsed, list):
        raise ValueError("Expected JSON array of track records")
    return [dict(item) for item in parsed]


def _parse_file_by_path(path: Path) -> List[Dict[str, Any]]:
    content = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".csv":
        return _parse_csv_text(content)
    return _parse_json_text(content)


@singledispatch
def load_tracks(source: Any) -> List[Dict[str, Any]]:
    raise TypeError(f"Unsupported track source type: {type(source).__name__}")


@load_tracks.register
def _(source: str) -> List[Dict[str, Any]]:
    text = source.strip()
    if not text:
        raise ValueError("Empty string source")
    if text.startswith("["):
        return _parse_json_text(text)
    path = Path(text)
    if path.exists() or path.suffix.lower() in {".json", ".csv"}:
        return _parse_file_by_path(path)
    return _parse_csv_text(text)


@load_tracks.register
def _(source: Path) -> List[Dict[str, Any]]:
    return _parse_file_by_path(source)


@load_tracks.register
def _(source: io.TextIOBase) -> List[Dict[str, Any]]:
    content = source.read()
    name = getattr(source, "name", "")
    if isinstance(name, str) and name.lower().endswith(".csv"):
        return _parse_csv_text(content)
    stripped = content.strip()
    if stripped.startswith("["):
        return _parse_json_text(stripped)
    return _parse_csv_text(stripped)


@load_tracks.register
def _(source: list) -> List[Dict[str, Any]]:
    return [dict(item) for item in source]


@load_tracks.register
def _(source: tuple) -> List[Dict[str, Any]]:
    return [dict(item) for item in source]


def validate_sequence_source(records: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [dict(r) for r in records]
