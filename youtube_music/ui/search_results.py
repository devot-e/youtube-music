from __future__ import annotations

from collections.abc import Callable

from gi.repository import Gtk

from youtube_music.models.song import Song
from youtube_music.ui.search_result_row import SearchResultRow


class SearchResults(Gtk.Box):
    def __init__(
        self,
        on_play: Callable[[Song], None],
        on_queue: Callable[[Song], None],
    ) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.set_hexpand(True)
        self.set_vexpand(True)
        self._on_play = on_play
        self._on_queue = on_queue
        self._rows: list[SearchResultRow] = []

        self._heading = Gtk.Label(label="Search Results")
        self._heading.set_xalign(0)
        self._heading.add_css_class("heading")
        self._heading.set_margin_start(4)

        self._status = Gtk.Label(label="Search YouTube to see tracks here.")
        self._status.add_css_class("dim-label")
        self._status.set_xalign(0)

        self._spinner = Gtk.Spinner()
        self._spinner.set_halign(Gtk.Align.START)
        self._spinner.set_visible(False)

        scrolled = Gtk.ScrolledWindow()
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)

        self._list = Gtk.ListBox()
        self._list.set_selection_mode(Gtk.SelectionMode.NONE)
        self._list.add_css_class("search-list")
        self._list.connect("row-activated", self._on_row_activated)
        scrolled.set_child(self._list)

        self.append(self._heading)
        self.append(self._status)
        self.append(self._spinner)
        self.append(scrolled)

    def set_loading(self, loading: bool) -> None:
        if loading:
            self._status.set_text("Searching…")
            self._spinner.start()
            self._spinner.set_visible(True)
        else:
            self._spinner.stop()
            self._spinner.set_visible(False)

    def show_error(self, message: str) -> None:
        self.set_loading(False)
        self._status.set_text(message)

    def show_results(self, songs: list[Song]) -> None:
        self.set_loading(False)
        while True:
            row = self._list.get_row_at_index(0)
            if row is None:
                break
            self._list.remove(row)
        self._rows.clear()

        if not songs:
            self._status.set_text("No results.")
            return

        self._status.set_text(f"{len(songs)} tracks")
        for song in songs:
            row = SearchResultRow(song, self._on_play, self._on_queue)
            self._rows.append(row)
            self._list.append(row)

    def _on_row_activated(self, _list: Gtk.ListBox, row: Gtk.ListBoxRow) -> None:
        if not isinstance(row, SearchResultRow):
            return
        expanding = not row.is_expanded()
        for other in self._rows:
            other.set_expanded(False)
        if expanding:
            row.set_expanded(True)
