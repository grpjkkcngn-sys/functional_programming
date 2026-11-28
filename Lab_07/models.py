from __future__ import annotations

from dataclasses import dataclass
from functools import total_ordering


@total_ordering
@dataclass(frozen=True)
class TrackRank:
    title: str
    artist: str
    genre: str
    duration: int
    plays: int

    def _sort_key(self) -> tuple[int, int, str]:
        return (self.plays, -self.duration, self.title.lower())

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TrackRank):
            return NotImplemented
        return self._sort_key() == other._sort_key()

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, TrackRank):
            return NotImplemented
        return self._sort_key() < other._sort_key()
