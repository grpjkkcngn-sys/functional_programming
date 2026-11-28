from __future__ import annotations

from functools import partial, reduce
from operator import attrgetter, itemgetter, methodcaller
from typing import Any, Callable, Dict, Iterable, List, TypeVar

from models import TrackRank

T = TypeVar("T")

get_title = itemgetter("title")
get_artist = itemgetter("artist")
get_genre = itemgetter("genre")
get_duration = itemgetter("duration")
get_plays = itemgetter("plays")

strip_text = methodcaller("strip")
lower_text = methodcaller("lower")
title_text = methodcaller("title")


def pipeline(value: Any, *steps: Callable[[Any], Any]) -> Any:
    return reduce(lambda acc, fn: fn(acc), steps, value)


def normalize_track(raw: Dict[str, Any]) -> Dict[str, Any]:
    clean_title = title_text(strip_text(str(get_title(raw))))
    clean_artist = title_text(strip_text(str(get_artist(raw))))
    clean_genre = lower_text(strip_text(str(get_genre(raw))))
    return {
        "title": clean_title,
        "artist": clean_artist,
        "genre": clean_genre,
        "duration": int(get_duration(raw)),
        "plays": int(get_plays(raw)),
    }


def matches_genre(target_genre: str, track: Dict[str, Any]) -> bool:
    expected = lower_text(strip_text(target_genre))
    return str(get_genre(track)) == expected


def take_top_n(top_n: int, items: Iterable[T]) -> List[T]:
    if top_n < 0:
        raise ValueError("top_n must be non-negative")
    return list(items)[:top_n]


def to_track_rank(item: Dict[str, Any]) -> TrackRank:
    return TrackRank(
        title=str(get_title(item)),
        artist=str(get_artist(item)),
        genre=str(get_genre(item)),
        duration=int(get_duration(item)),
        plays=int(get_plays(item)),
    )


def rank_tracks(
    records: Iterable[Dict[str, Any]],
    genre: str = "rock",
    top_n: int = 3,
) -> List[TrackRank]:
    genre_filter = partial(matches_genre, genre)
    top_slice = partial(take_top_n, top_n)
    ranked_all: List[TrackRank] = pipeline(
        records,
        partial(map, normalize_track),
        partial(filter, genre_filter),
        partial(map, to_track_rank),
        list,
        partial(sorted, reverse=True),
    )
    return top_slice(ranked_all)


def total_plays_by_reduce(tracks: Iterable[TrackRank]) -> int:
    get_plays_attr = attrgetter("plays")
    return reduce(lambda acc, tr: acc + int(get_plays_attr(tr)), tracks, 0)
