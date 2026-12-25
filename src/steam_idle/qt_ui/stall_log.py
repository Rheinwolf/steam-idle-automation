"""Writes into the log when the window stood still, and what it was doing then (v4.7.7).

"Not responding" is over before anybody can look. So a small thread looks twice a second whether the window has
been working on one thing for too long, and notes the lines of the program it is in.
"""
from __future__ import annotations

import faulthandler
import re
import tempfile
import threading

from .. import give_way
from ..debug_log import dlog_warn

LOOK_S = 0.5
LONG_S = 1.5            # from here on a person notices
DEEP = 6                # innermost lines that are written down
APART_S = 0.05          # between the two looks that tell who else is at work
_THREAD = re.compile(r"hread 0x([0-9a-fA-F]+)")
_LINE = re.compile(r'  File "(.*)", line (\d+|\?\?\?) in (.*)$')


def stacks() -> dict[int, list[str]]:
    """What every thread is doing: ``["updates.py:225 show_log", …]``, innermost line first.

    Not with ``sys._current_frames()``: whoever holds a frame keeps its variables alive as well. A painter of the
    window then outlived its ``paintEvent`` and was taken apart in this thread, and Qt crashed (v4.7.8).
    ``faulthandler`` only writes the lines down and holds on to nothing.
    """
    with tempfile.TemporaryFile() as file:
        faulthandler.dump_traceback(file=file, all_threads=True)
        file.seek(0)
        text = file.read().decode("ascii", "replace")
    out: dict[int, list[str]] = {}
    lines: list[str] = []
    for line in text.splitlines():
        head = _THREAD.search(line)
        if head:
            lines = out.setdefault(int(head[1], 16), [])
        elif (found := _LINE.match(line)):
            lines.append(f"{re.split(r'[\\/]', found[1])[-1]}:{found[2]} {found[3]}")
    return out


def path_of(lines: list[str], deep: int = DEEP) -> str:
    return " > ".join(reversed(lines[:deep]))


def where(thread: int, deep: int = DEEP) -> str:
    """The innermost lines of a thread, outermost first: ``updates.py:225 show_log > …``."""
    return path_of(stacks().get(thread, []), deep)


def at_work(before: dict[int, list[str]], after: dict[int, list[str]], but: tuple[int, ...] = ()) -> list[str]:
    """The threads that moved between two looks; whoever waits stands at the same line both times.

    The window often stands still at a harmless line because somebody else has Python's lock (v4.9). Then this
    is the line that matters.
    """
    return [path_of(lines, 3) for thread, lines in after.items()
            if thread not in but and lines and before.get(thread, lines) != lines]


class StallLog:
    def __init__(self, long_s: float = LONG_S) -> None:
        self.long_s = long_s
        self._stop = threading.Event()
        self._since, self._places = 0.0, []     # the stall that is going on
        self._others: list[str] = []            # who else was at work then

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
            others = f"; at work meanwhile: {' | '.join(self._others)}" if self._others else ""
            dlog_warn("window", f"it answers again; it stood still at: {' | '.join(self._places)}{others}")
            self._places, self._others = [], []
        if seconds < self.long_s:
            return
        before = stacks()
        self._stop.wait(APART_S)
        after = stacks()
        place = path_of(before.get(thread, []))
        for other in at_work(before, after, (thread, threading.get_ident())):
            if other not in self._others and len(self._others) < 5:
                self._others.append(other)
        if not self._places:
            self._since = since
            dlog_warn("window", f"no answer for {seconds:.1f}s, in: {place}")
        if place and place not in self._places and len(self._places) < 5:
            self._places.append(place)
