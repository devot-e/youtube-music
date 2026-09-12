from __future__ import annotations

import threading
from collections.abc import Callable
from typing import TypeVar

from gi.repository import GLib

T = TypeVar("T")


def run_async(
    work: Callable[[], T],
    on_success: Callable[[T], None],
    on_error: Callable[[BaseException], None] | None = None,
) -> None:
    def wrapper() -> None:
        try:
            result = work()
        except BaseException as exc:  # noqa: BLE001 — marshalled to UI thread
            if on_error is not None:
                GLib.idle_add(on_error, exc)
            return
        GLib.idle_add(on_success, result)

    threading.Thread(target=wrapper, daemon=True).start()
