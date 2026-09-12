from __future__ import annotations

from collections.abc import Callable

from youtube_music.models.song import Song

try:
    import mpv
except (ImportError, OSError):  # pragma: no cover
    mpv = None  # type: ignore[assignment]


StateCallback = Callable[[], None]
EndCallback = Callable[[], None]


class Player:
    def __init__(self) -> None:
        self.current_song: Song | None = None
        self.playing = False
        self.loading = False
        self.error: str | None = None
        self._on_state: list[StateCallback] = []
        self._on_end: list[EndCallback] = []
        self._mpv = None
        if mpv is not None:
            try:
                self._mpv = mpv.MPV(
                    video=False,
                    ytdl=False,
                    idle=True,
                    quiet=True,
                    terminal=False,
                )
            except Exception:
                self._mpv = None
            else:

                @self._mpv.event_callback("end-file")
                def _on_end_file(event) -> None:
                    reason = _end_reason(event)
                    if reason == 0:
                        from gi.repository import GLib

                        GLib.idle_add(self._handle_eof)

    def add_state_listener(self, callback: StateCallback) -> None:
        self._on_state.append(callback)

    def add_end_listener(self, callback: EndCallback) -> None:
        self._on_end.append(callback)

    def _notify(self) -> None:
        for callback in list(self._on_state):
            callback()

    def _handle_eof(self) -> bool:
        self.playing = False
        self._notify()
        for callback in list(self._on_end):
            callback()
        return False

    def play_url(self, song: Song, stream_url: str) -> None:
        if self._mpv is None:
            raise RuntimeError("mpv is unavailable (install python-mpv and libmpv)")
        self.current_song = song
        self.loading = False
        self.error = None
        self._mpv.play(stream_url)
        self._mpv.pause = False
        self.playing = True
        self._notify()

    def set_loading(self, song: Song) -> None:
        self.current_song = song
        self.loading = True
        self.error = None
        self._notify()

    def set_error(self, message: str) -> None:
        self.loading = False
        self.playing = False
        self.error = message
        self._notify()

    def toggle_pause(self) -> None:
        if self._mpv is None or self.current_song is None:
            return
        if self.loading:
            return
        self._mpv.pause = not self._mpv.pause
        self.playing = not self._mpv.pause
        self._notify()

    def pause(self) -> None:
        if self._mpv is None:
            return
        self._mpv.pause = True
        self.playing = False
        self._notify()

    def resume(self) -> None:
        if self._mpv is None or self.current_song is None:
            return
        self._mpv.pause = False
        self.playing = True
        self._notify()

    def stop(self) -> None:
        if self._mpv is None:
            return
        self._mpv.stop()
        self.playing = False
        self.loading = False
        self._notify()


def _end_reason(event) -> int:
    data = getattr(event, "as_dict", lambda: {})()
    if isinstance(data, dict):
        inner = data.get("event") or data
        reason = inner.get("reason")
        if reason is not None:
            return int(reason)
    reason = getattr(event, "reason", None)
    if reason is not None:
        return int(reason)
    return -1
