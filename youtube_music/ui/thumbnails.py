from __future__ import annotations

from collections.abc import Callable

from gi.repository import Gdk, GdkPixbuf, Gio, GLib, Gtk

THUMB_WIDTH = 80
THUMB_HEIGHT = 45


def load_thumbnail(url: str, on_loaded: Callable[[Gdk.Texture | None], None]) -> None:
    if not url:
        GLib.idle_add(on_loaded, None)
        return

    def _finish(texture: Gdk.Texture | None) -> bool:
        on_loaded(texture)
        return False

    def _from_bytes(data: bytes) -> None:
        try:
            loader = GdkPixbuf.PixbufLoader()
            loader.write(data)
            loader.close()
            pixbuf = loader.get_pixbuf()
            if pixbuf is None:
                GLib.idle_add(_finish, None)
                return
            scaled = pixbuf.scale_simple(
                THUMB_WIDTH, THUMB_HEIGHT, GdkPixbuf.InterpType.BILINEAR
            )
            texture = Gdk.Texture.new_for_pixbuf(scaled or pixbuf)
            GLib.idle_add(_finish, texture)
        except Exception:
            GLib.idle_add(_finish, None)

    file = Gio.File.new_for_uri(url)

    def _done(source: Gio.File, result: Gio.AsyncResult) -> None:
        try:
            finished = source.load_contents_finish(result)
            if isinstance(finished, tuple) and finished and isinstance(finished[0], bool):
                success, contents = finished[0], finished[1]
                if not success:
                    GLib.idle_add(_finish, None)
                    return
            elif isinstance(finished, tuple):
                contents = finished[0]
            else:
                contents = finished
            _from_bytes(contents)
        except Exception:
            GLib.idle_add(_finish, None)

    file.load_contents_async(None, _done)


def placeholder_image() -> Gtk.Image:
    image = Gtk.Image.new_from_icon_name("audio-x-generic-symbolic")
    image.set_pixel_size(32)
    image.set_size_request(THUMB_WIDTH, THUMB_HEIGHT)
    image.add_css_class("thumbnail")
    return image
