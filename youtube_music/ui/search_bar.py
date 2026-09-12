from __future__ import annotations

from collections.abc import Callable

from gi.repository import Gtk


class SearchBar(Gtk.Box):
    def __init__(self, on_search: Callable[[str], None]) -> None:
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.add_css_class("search-bar")
        self._on_search = on_search

        self.entry = Gtk.SearchEntry()
        self.entry.set_hexpand(True)
        self.entry.set_placeholder_text("Search YouTube...")
        self.entry.connect("activate", self._submit)

        self.button = Gtk.Button(label="Search")
        self.button.add_css_class("suggested-action")
        self.button.connect("clicked", self._submit)

        self.append(self.entry)
        self.append(self.button)

    def _submit(self, *_args) -> None:
        query = self.entry.get_text().strip()
        if query:
            self._on_search(query)
