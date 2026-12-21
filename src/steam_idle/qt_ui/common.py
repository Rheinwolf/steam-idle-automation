"""Small helpers shared by the pages of the Qt interface."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from ..config import Settings
from . import scrolling


def plain(text: str) -> str:
    """Label without the leading emoji the Tk version uses (Fluent shows real icons)."""
    text = (text or "").strip()
    while text and not (text[0].isalnum() or text[0] in "([\"'"):
        text = text[1:].lstrip()
    return text


def mnemonic_safe(text: str) -> str:
    return text.replace("&", "&&")   # Qt would turn "&" into a keyboard shortcut


def clamp(value, low, high, default):
    try:
        return max(low, min(high, int(value)))
    except (TypeError, ValueError):
        return default


def apply_scrolling(s: Settings, delegate, widget, row_px: int = 0) -> None:
    snap = row_px if (row_px and s.qt_scroll_snap != "pixel") else 0
    scrolling.apply(delegate, widget, enabled=bool(s.qt_smooth_scroll),
                    duration_ms=clamp(s.qt_scroll_ms, 0, 600, scrolling.DEFAULT_MS),
                    fps=clamp(s.qt_scroll_fps, 0, 360, 0), acceleration=bool(s.qt_scroll_accel),
                    snap_px=snap, rows_per_notch=clamp(s.qt_scroll_rows, 1, 10, 3))


def open_path(target: Path) -> None:
    """Open a file or folder with the system's own program."""
    if sys.platform == "win32":
        import os
        os.startfile(str(target))  # type: ignore[attr-defined]
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", str(target)])
