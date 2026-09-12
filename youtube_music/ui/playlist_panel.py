from __future__ import annotations

from collections.abc import Callable
from youtube_music.models.song import Song

from gi.repository import Gtk

from youtube_music.models.playlist import Playlist
from youtube_music.ui.playlist_row import PlaylistRow


class PlaylistPanel(Gtk.ListBox):
    def __init__(self, 
                playlist: Playlist,
                on_play: Callable[[Song], None],
                # on_queue: Callable[[Song], None],
                ) -> None:
        # super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        super().__init__()
        self.on_play = on_play
        self.add_css_class("playlist-panel")
        self.set_size_request(300, -1)
        self._playlist = playlist
        playlist.add_listener(self.refresh)

        heading = Gtk.Label(label="Playlist")
        heading.add_css_class("heading")
        heading.set_xalign(0)
        heading.set_margin_start(8)
        heading.set_margin_top(8)
        heading.set_margin_end(8)

        self._empty = Gtk.Label(label="Queue is empty.\nAdd tracks from search.")
        self._empty.add_css_class("dim-label")
        self._empty.set_wrap(True)
        self._empty.set_margin_start(8)
        self._empty.set_margin_end(8)
        self._empty.set_xalign(0)

        scrolled = Gtk.ScrolledWindow()
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)

        self._list = Gtk.ListBox()
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        self._list.add_css_class("playlist-list")
        self._list.connect("row-activated", self.on_row_activated)
        scrolled.set_child(self._list)
        print(type(self._list),type(self))
        self.append(heading)
        self.append(self._empty)
        self.append(scrolled)
        self.refresh()

    def refresh(self) -> None:
        while True:
            row = self._list.get_row_at_index(0)
            if row is None:
                break
            self._list.remove(row)

        songs = self._playlist.songs
        self._empty.set_visible(len(songs) == 0)
        for i, song in enumerate(songs):
            row = PlaylistRow(song, i, self._playlist,
                            # on_play=self.on_play,
                            # on_queue=self._playlist.queue_song,
            )
            if i == self._playlist.index:
                row.add_css_class("current")
            self._list.append(row)

    def on_row_activated(self, list, row: PlaylistRow) -> None:
        # self._playlist.set_current(row.song)
        self.on_play(row.song)
