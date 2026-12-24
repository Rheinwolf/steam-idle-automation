"""Writes into the log when the window stood still, and what it was doing then (v4.7.7).

"Not responding" is over before anybody can look. So a small thread looks twice a second whether the window has
been working on one thing for too long, and notes the lines of the program it is in.
"""
from __future__ import annotations

import sys
import threading
import traceback
from pathlib import Path

from .. import give_way
from ..debug_log import dlog_warn

LOOK_S = 0.5
LONG_S = 1.5            # from here on a person notices
DEEP = 6                # innermost lines that are written down


def where(thread: int, deep: int = DEEP) -> str:
    """The innermost lines of a thread, outermost first: ``updates.py:225 show_log > …``."""
    frame = sys._current_frames().get(thread)
    lines = traceback.extract_stack(frame)[-deep:] if frame is not None else []
    return " > ".join(f"{Path(f.filename).name}:{f.lineno} {f.name}" for f in lines)


class StallLog:
    def __init__(self, long_s: float = LONG_S) -> None:
        self.long_s = long_s
        self._stop = threading.Event()
        self._since, self._places = 0.0, []     # the stall that is going on

    def start(self) -> None:
        threading.Thread(target=self._run, name="stall-log", daemon=True).start()

    def stop(self) -> None:
        self._stop.set()

    def _run(self) -> None:
        while not self._stop.wait(LOOK_S):
            self.look()

    def look(self) -> None:
        since, thread, seconds = give_way.busy()
        if self._places and (not seconds or since != self._since):
            dlog_warn("window", f"it answers again; it stood still at: {' | '.join(self._places)}")
            self._places = []
        if seconds < self.long_s:
            return
        place = where(thread)
        if not self._places:
            self._since = since
            dlog_warn("window", f"no answer for {seconds:.1f}s, in: {place}")
        if place and place not in self._places and len(self._places) < 5:
            self._places.append(place)
