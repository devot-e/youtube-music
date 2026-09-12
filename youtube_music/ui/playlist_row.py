from __future__ import annotations
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gdk, GObject, Pango, Gtk
from collections.abc import Callable

from youtube_music.models.playlist import Playlist
from youtube_music.models.song import Song
from youtube_music.ui.thumbnails import load_thumbnail, placeholder_image

# @GObject.registerClass
class PlaylistRow(Gtk.ListBoxRow):
    __gtype_name__ = 'PlaylistRow'
    def __init__(self, song: Song, index: int, playlist: Playlist,
                # on_play: Callable[[Song], None],
                # on_queue: Callable[[Song], None],
                ) -> None:
        print(type(self))
        super().__init__()
        print(type(self))
        self.song = song
        self._index = index
        self._playlist = playlist
        self.add_css_class("playlist-row")
        # self.set_activatable(False)

        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        box.set_margin_top(6)
        box.set_margin_bottom(6)
        box.set_margin_start(8)
        box.set_margin_end(8)

        handle = Gtk.Image.new_from_icon_name("list-drag-handle-symbolic")
        handle.set_pixel_size(16)
        handle.add_css_class("dim-label")
        handle.set_tooltip_text("Drag to reorder")

        self._image = placeholder_image()
        self._image.set_size_request(56, 32)
        self._image.set_pixel_size(24)

        labels = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        labels.set_hexpand(True)
        title = Gtk.Label(label=song.title)
        title.set_xalign(0)
        title.set_ellipsize(Pango.EllipsizeMode.END)
        channel = Gtk.Label(label=song.channel)
        channel.set_xalign(0)
        channel.add_css_class("dim-label")
        channel.add_css_class("caption")
        labels.append(title)
        labels.append(channel)

        box.append(handle)
        box.append(self._image)
        box.append(labels)
        self.set_child(box)

        drag = Gtk.DragSource()
        drag.set_actions(Gdk.DragAction.MOVE)
        drag.connect("prepare", self._on_drag_prepare)
        drag.connect("drag-begin", self._on_drag_begin)
        handle.add_controller(drag)
        # Also allow dragging from the row body.
        row_drag = Gtk.DragSource()
        row_drag.set_actions(Gdk.DragAction.MOVE)
        row_drag.connect("prepare", self._on_drag_prepare)
        row_drag.connect("drag-begin", self._on_drag_begin)
        self.add_controller(row_drag)

        drop = Gtk.DropTarget.new(GObject.TYPE_STRING, Gdk.DragAction.MOVE)
        drop.connect("drop", self._on_drop)
        self.add_controller(drop)

        if song.thumbnail:
            load_thumbnail(song.thumbnail, self._set_thumb)

    def _set_thumb(self, texture: Gdk.Texture | None) -> None:
        if texture is None:
            return
        self._image.set_from_paintable(texture)

    def _on_drag_prepare(self, _source: Gtk.DragSource, _x: float, _y: float):
        return Gdk.ContentProvider.new_for_value(str(self._index))

    def _on_drag_begin(self, source: Gtk.DragSource, _drag) -> None:
        paintable = Gtk.WidgetPaintable.new(self)
        source.set_icon(paintable, 0, 0)

    def _on_drop(self, _target, value, _x: float, _y: float) -> bool:
        try:
            old_index = int(value)
        except (TypeError, ValueError):
            return False
        self._playlist.move(old_index, self._index)
        return True
