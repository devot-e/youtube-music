CSS = """
window.music-window {
  background: @theme_bg_color;
}

.sidebar {
  padding: 12px 8px;
  border-right: 1px solid alpha(@theme_fg_color, 0.12);
  min-width: 56px;
}

.sidebar-button {
  padding: 10px;
  min-width: 40px;
  min-height: 40px;
}

.search-bar {
  padding: 12px 16px 8px 16px;
}

.search-list {
  background: transparent;
}

.search-row {
  border-radius: 8px;
  margin: 2px 8px;
}

.search-row.expanded {
  background: alpha(@theme_fg_color, 0.06);
}

.playlist-panel {
  background: @theme_bg_color;
  border-left: 1px solid alpha(@theme_fg_color, 0.12);
  padding-bottom: 8px;
}

.playlist-row.current {
  background: alpha(@theme_fg_color, 0.08);
}

.player-bar {
  padding: 10px 16px;
  border-top: 1px solid alpha(@theme_fg_color, 0.15);
}

.player-play {
  min-width: 44px;
  min-height: 44px;
}

.caption {
  font-size: 0.9em;
}

.thumbnail {
  border-radius: 4px;
}
"""
