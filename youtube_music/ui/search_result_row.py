from __future__ import annotations

from collections.abc import Callable

from gi.repository import Gdk, Pango, Gtk

from youtube_music.models.song import Song
from youtube_music.ui.thumbnails import load_thumbnail, placeholder_image


class SearchResultRow(Gtk.ListBoxRow):
    def __init__(
        self,
        song: Song,
        on_play: Callable[[Song], None],
        on_queue: Callable[[Song], None],
    ) -> None:
        super().__init__()
        self.song = song
        self.add_css_class("search-row")
        self.set_activatable(True)

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        outer.set_margin_top(8)
        outer.set_margin_bottom(8)
        outer.set_margin_start(12)
        outer.set_margin_end(12)

        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        self._image = placeholder_image()
        header.append(self._image)

        labels = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        labels.set_hexpand(True)
        labels.set_valign(Gtk.Align.CENTER)

        title = Gtk.Label(label=song.title)
        title.set_xalign(0)
        title.set_wrap(True)
        title.set_wrap_mode(Pango.WrapMode.WORD_CHAR)
        title.add_css_class("title")

        channel = Gtk.Label(label=song.channel)
        channel.set_xalign(0)
        channel.add_css_class("dim-label")
        channel.add_css_class("caption")

        labels.append(title)
        labels.append(channel)
        header.append(labels)

        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        actions.set_halign(Gtk.Align.START)
        actions.set_margin_start(THUMB_OFFSET)

        play_btn = Gtk.Button()
        play_btn.add_css_class("suggested-action")
        play_btn.set_child(_labeled_button_child("media-playback-start-symbolic", "Play"))
        play_btn.connect("clicked", lambda *_: on_play(song))

        queue_btn = Gtk.Button()
        queue_btn.set_child(_labeled_button_child("list-add-symbolic", "Add to Queue"))
        queue_btn.connect("clicked", lambda *_: on_queue(song))

        actions.append(play_btn)
        actions.append(queue_btn)

        self._revealer = Gtk.Revealer()
        self._revealer.set_transition_type(Gtk.RevealerTransitionType.SLIDE_DOWN)
        self._revealer.set_reveal_child(False)
        self._revealer.set_child(actions)

        outer.append(header)
        outer.append(self._revealer)
        self.set_child(outer)

        if song.thumbnail:
            load_thumbnail(song.thumbnail, self._set_thumb)

    def _set_thumb(self, texture: Gdk.Texture | None) -> None:
        if texture is None:
            return
        self._image.set_from_paintable(texture)

    def set_expanded(self, expanded: bool) -> None:
        self._revealer.set_reveal_child(expanded)
        if expanded:
            self.add_css_class("expanded")
        else:
            self.remove_css_class("expanded")

    def is_expanded(self) -> bool:
        return self._revealer.get_reveal_child()


def _labeled_button_child(icon_name: str, label: str) -> Gtk.Box:
    box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    icon = Gtk.Image.new_from_icon_name(icon_name)
    text = Gtk.Label(label=label)
    box.append(icon)
    box.append(text)
    return box


THUMB_OFFSET = 92
