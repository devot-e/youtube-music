from __future__ import annotations

from collections.abc import Callable

from gi.repository import Pango, Gtk

from youtube_music.services.player import Player


class PlayerBar(Gtk.Box):
    def __init__(self, player: Player, on_toggle: Callable[[], None]) -> None:
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        self.add_css_class("player-bar")
        self._player = player
        self._on_toggle = on_toggle
        player.add_state_listener(self.refresh)

        self._play = Gtk.Button()
        self._play.set_icon_name("media-playback-start-symbolic")
        self._play.add_css_class("player-play")
        self._play.set_valign(Gtk.Align.CENTER)
        self._play.connect("clicked", lambda *_: self._on_toggle())

        labels = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        labels.set_hexpand(True)
        labels.set_valign(Gtk.Align.CENTER)

        self._title = Gtk.Label(label="Not playing")
        self._title.set_xalign(0)
        self._title.set_ellipsize(Pango.EllipsizeMode.END)
        self._title.add_css_class("title")

        self._channel = Gtk.Label(label="")
        self._channel.set_xalign(0)
        self._channel.add_css_class("dim-label")
        self._channel.add_css_class("caption")

        labels.append(self._title)
        labels.append(self._channel)

        self.append(self._play)
        self.append(labels)
        self.refresh()

    def refresh(self) -> None:
        song = self._player.current_song
        if self._player.loading and song:
            self._title.set_text(song.title)
            self._channel.set_text("Loading…")
            self._play.set_sensitive(False)
            return

        self._play.set_sensitive(song is not None and not self._player.loading)
        if self._player.playing:
            self._play.set_icon_name("media-playback-pause-symbolic")
            self._play.set_tooltip_text("Pause")
        else:
            self._play.set_icon_name("media-playback-start-symbolic")
            self._play.set_tooltip_text("Play")

        if song is None:
            self._title.set_text("Not playing")
            self._channel.set_text("")
            return

        self._title.set_text(song.title)
        if self._player.error:
            self._channel.set_text(self._player.error)
        else:
            self._channel.set_text(song.channel)
