from __future__ import annotations
from gi.repository import Gtk
import gi
gi.require_version("Gtk", "4.0")

from youtube_music.models.playlist import Playlist
from youtube_music.services.player import Player
from youtube_music.ui.player_bar import PlayerBar
from youtube_music.ui.playlist_panel import PlaylistPanel
from youtube_music.ui.search_bar import SearchBar
from youtube_music.ui.search_results import SearchResults
from youtube_music.ui.sidebar import Sidebar
from youtube_music.ui.style import CSS


class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, application: Gtk.Application, player: Player, playlist: Playlist) -> None:
        super().__init__(application=application, title="YouTube Music")
        self.add_css_class("music-window")
        self.set_default_size(960, 640)
        self._load_css()

        self.sidebar = Sidebar()
        self.search_results = SearchResults(
            on_play=application.play_song,
            on_queue=application.queue_song,
        )
        self.search_bar = SearchBar(on_search=application.search)
        self.playlist_panel = PlaylistPanel(playlist
                                            ,
            on_play=application.play_song,
            # on_queue=application.queue_song,
        )
        self.player_bar = PlayerBar(player, on_toggle=application.toggle_pause)

        main_column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        main_column.set_hexpand(True)
        main_column.set_vexpand(True)
        main_column.append(self.search_bar)
        main_column.append(self.search_results)

        revealer = Gtk.Revealer()
        revealer.set_transition_type(Gtk.RevealerTransitionType.SLIDE_LEFT)
        revealer.set_halign(Gtk.Align.END)
        revealer.set_valign(Gtk.Align.FILL)
        revealer.set_reveal_child(False)
        revealer.set_child(self.playlist_panel)
        self._playlist_revealer = revealer

        overlay = Gtk.Overlay()
        overlay.set_hexpand(True)
        overlay.set_vexpand(True)
        overlay.set_child(main_column)
        overlay.add_overlay(revealer)

        body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        body.set_vexpand(True)
        body.append(self.sidebar)
        body.append(overlay)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        root.append(body)
        root.append(self.player_bar)
        self.set_child(root)

        self.sidebar.home_button.connect("toggled", self._on_home)
        self.sidebar.playlist_button.connect("toggled", self._on_playlist)

    def _load_css(self) -> None:
        from gi.repository import Gdk

        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _on_home(self, button: Gtk.ToggleButton) -> None:
        if button.get_active():
            self._playlist_revealer.set_reveal_child(False)
            self.sidebar.playlist_button.set_active(False)
        elif not self.sidebar.playlist_button.get_active():
            button.set_active(True)

    def _on_playlist(self, button: Gtk.ToggleButton) -> None:
        revealed = button.get_active()
        self._playlist_revealer.set_reveal_child(revealed)
        if revealed:
            self.sidebar.home_button.set_active(False)
        else:
            self.sidebar.home_button.set_active(True)
