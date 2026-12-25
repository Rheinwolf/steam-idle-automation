"""The last lines of the program for the phone, the browser and the AI interface (v4.8.6).

Every line has a number that only grows, so a phone can fetch the log piece by piece and show a true
percentage, and later ask only for what is new. The numbers start again with every start of the program;
``run`` tells a phone that they did. The end of the run before is read from ``steam_idle.log`` once, so
that the log is not empty after an update.
"""
from __future__ import annotations

import collections
import os
import re
import secrets
import threading
from pathlib import Path
from typing import Any, Optional

KEEP = 1000
OLD_LINES = 300                 # of the run before
OLD_BYTES = 256 * 1024          # read at most this much of the file for them
_ENTRY = re.compile(r"(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\S* \[(?:INFO|WARN|ERROR) *\] \[server\] ?(.*)")


def old_lines(path: Path, limit: int = OLD_LINES) -> list[str]:
    """The end of the log file the way :class:`LogFeed` keeps lines, under a line with the day. No file = []."""
    base = os.path.realpath(os.path.dirname(path))
    full = os.path.realpath(os.path.join(base, os.path.basename(path)))
    if not full.startswith(base.rstrip(os.sep) + os.sep):       # a link out of the log folder
        return []
    try:
        with open(full, "rb") as f:
            size = f.seek(0, 2)
            f.seek(max(0, size - OLD_BYTES))
            raw = f.read(OLD_BYTES)
    except OSError:
        return []
    found = [m for m in map(_ENTRY.match, raw.decode("utf-8", "replace").splitlines()) if m][-limit:]
    out, day = [], ""
    for m in found:
        if m[1] != day:
            day = m[1]
            out.append(f"──── {day} ────")
        out.append(f"{m[2]}  {m[3]}")
    return out


class LogFeed:
    """Any thread."""

    def __init__(self, keep: int = KEEP) -> None:
        self.lines: "collections.deque[str]" = collections.deque(maxlen=keep)
        self.run = secrets.token_hex(4)
        self._end = 0                   # number of the next line
        self._lock = threading.Lock()

    def append(self, line: str) -> None:
        with self._lock:
            self.lines.append(line)
            self._end += 1

    def newest(self, n: int) -> list[str]:
        """Newest first."""
        with self._lock:
            return list(self.lines)[-n:][::-1]

    def page(self, n: int, after: Optional[int] = None) -> dict[str, Any]:
        """``n`` lines from number ``after`` on, or the newest ``n``. ``from`` … ``to`` are the numbers sent
        (``to`` is not included), ``start`` … ``end`` the numbers there are."""
        with self._lock:
            lines, end = list(self.lines), self._end
        start = end - len(lines)
        low = max(start, end - n) if after is None else min(end, max(start, after))
        high = min(end, low + n)
        return {"lines": lines[low - start:high - start][::-1], "from": low, "to": high,
                "start": start, "end": end, "run": self.run}
