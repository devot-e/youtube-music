from __future__ import annotations

from collections.abc import Callable, Sequence

from youtube_music.models.song import Song

Listener = Callable[[], None]


class Playlist:
    """In-memory queue. UI order and playback order share this model."""

    def __init__(self) -> None:
        self._songs: list[Song] = []
        self._index: int = -1
        self._listeners: list[Listener] = []

    def add_listener(self, callback: Listener) -> None:
        self._listeners.append(callback)

    def _notify(self) -> None:
        for callback in list(self._listeners):
            callback()

    @property
    def songs(self) -> Sequence[Song]:
        return tuple(self._songs)

    @property
    def index(self) -> int:
        return self._index

    @property
    def current(self) -> Song | None:
        if 0 <= self._index < len(self._songs):
            return self._songs[self._index]
        return None

    def __len__(self) -> int:
        return len(self._songs)

    def add(self, song: Song) -> int:
        self._songs.append(song)
        if self._index < 0:
            self._index = 0
        self._notify()
        return len(self._songs) - 1

    def index_of(self, song: Song) -> int:
        for i, existing in enumerate(self._songs):
            if existing.id == song.id:
                return i
        return -1

    def ensure(self, song: Song) -> int:
        found = self.index_of(song)
        if found >= 0:
            return found
        return self.add(song)

    def set_current(self, song: Song) -> int:
        idx = self.ensure(song)
        self._index = idx
        self._notify()
        return idx

    def move(self, old_index: int, new_index: int) -> None:
        if old_index == new_index:
            return
        if not (0 <= old_index < len(self._songs)):
            return
        new_index = max(0, min(new_index, len(self._songs) - 1))
        song = self._songs.pop(old_index)
        self._songs.insert(new_index, song)
        if self._index == old_index:
            self._index = new_index
        elif old_index < self._index <= new_index:
            self._index -= 1
        elif new_index <= self._index < old_index:
            self._index += 1
        self._notify()

    def next(self) -> Song | None:
        if self._index + 1 < len(self._songs):
            self._index += 1
            self._notify()
            return self.current
        return None

    def previous(self) -> Song | None:
        if self._index > 0:
            self._index -= 1
            self._notify()
            return self.current
        return None
