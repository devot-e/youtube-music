from __future__ import annotations

from gi.repository import Gtk


class Sidebar(Gtk.Box):
    def __init__(self) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.add_css_class("sidebar")
        self.set_valign(Gtk.Align.FILL)

        self.home_button = Gtk.ToggleButton()
        self.home_button.set_icon_name("user-home-symbolic")
        self.home_button.set_tooltip_text("Home")
        self.home_button.set_active(True)
        self.home_button.add_css_class("sidebar-button")
        self.home_button.set_can_focus(True)

        self.playlist_button = Gtk.ToggleButton()
        self.playlist_button.set_icon_name("view-list-symbolic")
        self.playlist_button.set_tooltip_text("Playlist")
        self.playlist_button.add_css_class("sidebar-button")

        self.append(self.home_button)
        self.append(self.playlist_button)
