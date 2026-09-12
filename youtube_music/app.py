from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Gdk", "4.0")
gi.require_version("GdkPixbuf", "2.0")

from gi.repository import Gtk  # noqa: E402

from youtube_music.models.playlist import Playlist
from youtube_music.models.song import Song
from youtube_music.services.downloader import extract_stream_url
from youtube_music.services.player import Player
from youtube_music.services.worker import run_async
from youtube_music.services.youtube import search_youtube
from youtube_music.ui.main_window import MainWindow


class Application(Gtk.Application):
    def __init__(self) -> None:
        super().__init__(application_id="dev.local.youtube-music")
        self.playlist = Playlist()
        self.player = Player()
        self.window: MainWindow | None = None
        self._search_generation = 0
        self.player.add_end_listener(self._on_track_ended)

    def do_activate(self) -> None:
        if self.window is None:
            self.window = MainWindow(self, self.player, self.playlist)
        self.window.present()

    def search(self, query: str) -> None:
        if self.window is None:
            return
        self._search_generation += 1
        generation = self._search_generation
        self.window.search_results.set_loading(True)

        def success(songs: list[Song]) -> None:
            if generation != self._search_generation or self.window is None:
                return
            self.window.search_results.show_results(songs)

        def error(exc: BaseException) -> None:
            if generation != self._search_generation or self.window is None:
                return
            self.window.search_results.show_error(f"Search failed: {exc}")

        run_async(lambda: search_youtube(query), success, error)

    def play_song(self, song: Song) -> None:
        self.playlist.set_current(song)
        self._start_playback(song)

    def queue_song(self, song: Song) -> None:
        self.playlist.add(song)

    def toggle_pause(self) -> None:
        if self.player.current_song is None:
            current = self.playlist.current
            if current is not None:
                self._start_playback(current)
            return
        self.player.toggle_pause()

    def _start_playback(self, song: Song) -> None:
        self.player.set_loading(song)

        def success(stream_url: str) -> None:
            if self.player.current_song and self.player.current_song.id != song.id:
                return
            try:
                self.player.play_url(song, stream_url)
            except Exception as exc:  # noqa: BLE001
                self.player.set_error(str(exc))

        def error(exc: BaseException) -> None:
            if self.player.current_song and self.player.current_song.id != song.id:
                return
            self.player.set_error(str(exc))

        run_async(lambda: extract_stream_url(song.url), success, error)

    def _on_track_ended(self) -> None:
        nxt = self.playlist.next()
        if nxt is not None:
            self._start_playback(nxt)
