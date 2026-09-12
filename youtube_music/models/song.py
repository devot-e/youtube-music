from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Song:
    id: str
    title: str
    channel: str
    thumbnail: str
    url: str
    duration: int | None = None
