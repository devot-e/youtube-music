from __future__ import annotations

import yt_dlp

from youtube_music.models.song import Song

SEARCH_COUNT = 15


def search_youtube(query: str, limit: int = SEARCH_COUNT) -> list[Song]:
    query = query.strip()
    if not query:
        return []

    opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "skip_download": True,
        "noplaylist": True,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch{limit}:{query}", download=False)

    entries = (info or {}).get("entries") or []
    songs: list[Song] = []
    for entry in entries:
        if not entry:
            continue
        video_id = entry.get("id") or ""
        title = entry.get("title") or "Unknown title"
        channel = entry.get("uploader") or entry.get("channel") or "Unknown channel"
        url = entry.get("url") or entry.get("webpage_url") or ""
        if video_id and not url.startswith("http"):
            url = f"https://www.youtube.com/watch?v={video_id}"
        thumbnail = _thumbnail(entry)
        duration = entry.get("duration")
        if duration is not None:
            try:
                duration = int(duration)
            except (TypeError, ValueError):
                duration = None
        songs.append(
            Song(
                id=str(video_id or url),
                title=title,
                channel=channel,
                thumbnail=thumbnail,
                url=url,
                duration=duration,
            )
        )
    return songs


def _thumbnail(entry: dict) -> str:
    thumb = entry.get("thumbnail")
    if thumb:
        return str(thumb)
    thumbs = entry.get("thumbnails") or []
    if thumbs:
        return str(thumbs[-1].get("url") or "")
    video_id = entry.get("id")
    if video_id:
        return f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"
    return ""
