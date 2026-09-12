from __future__ import annotations

import yt_dlp


def extract_stream_url(watch_url: str) -> str:
    opts = {
        "format": "bestaudio/best",
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "skip_download": True,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(watch_url, download=False)
    if not info:
        raise RuntimeError("Could not extract stream information")
    url = info.get("url")
    if url:
        return str(url)
    formats = info.get("requested_formats") or info.get("formats") or []
    for fmt in reversed(formats):
        if fmt.get("url") and (fmt.get("acodec") or "none") != "none":
            return str(fmt["url"])
    for fmt in reversed(formats):
        if fmt.get("url"):
            return str(fmt["url"])
    raise RuntimeError("No playable audio URL found")
