from __future__ import annotations

from dataclasses import dataclass
from gi.repository import GObject, Gtk

@dataclass(frozen=True)
class Song:
    id: str
    title: str
    channel: str
    thumbnail: str
    url: str
    duration: int | None = None


# @dataclass(frozen=True)
# class GSong(GObject.Object):
#     def __init__(self, title: str, artist: str, **kwargs):
#         super().__init__(**kwargs)
#         self.id = id
#         self.title = title
#         self.channel = artist
#         self.thumbnail = thumbnail
#         self.url = url
#         self.duration = duration