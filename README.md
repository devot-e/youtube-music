# YouTube Music Player (everything is AI made)

A GTK4 music player that searches YouTube with **yt-dlp** and plays audio with **mpv**.

## Requirements

Ubuntu / Debian system packages:

```bash
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 libmpv2 mpv
```

Python packages (from this directory):

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`--system-site-packages` lets the venv use distro PyGObject (`python3-gi`). You also need `libmpv2` on the system for playback.

## Run

```bash
source .venv/bin/activate
python -m youtube_music
```

## Features (this version)

- Search YouTube and browse results
- Expand a result to Play or Add to Queue
- Bottom bar with play/pause, title, and channel
- Playlist side panel with drag-and-drop reorder
- Auto-advance to the next queued track

Playlists are in-memory only; they are not saved on quit.
