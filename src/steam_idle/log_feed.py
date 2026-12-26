"""The last lines of the program for the phone, the browser and the AI interface (v4.8.6).

Every line has a number that only grows, so a phone can fetch the log piece by piece and show a true
percentage, and later ask only for what is new. The numbers start again with every start of the program;
``run`` tells a phone that they did. The end of the run before is read from ``steam_idle.log`` once, so
that the log is not empty after an update.

:class:`LogFile` (v5.1.2) numbers the lines of ``steam_idle.log`` itself in the same way, so a phone can fetch the whole
file and then hear every new line the moment it is written.
"""
from __future__ import annotations

import collections
import json
import os
import re
import secrets
import threading
import time
from pathlib import Path
from typing import Any, Callable, Optional

KEEP = 5000
OLD_LINES = 2000                # of the run before
OLD_BYTES = 1024 * 1024         # read at most this much of the file for them
MAX_PAGE = 5000                 # lines in one answer …
MAX_BYTES = 600_000             # … and about so many bytes, a letter through the mailbox holds 900,000
MAX_LINE = 2000                 # letters of one line
WAIT_MAX = 12                   # seconds one question may wait for news; the way through the mailbox allows 15
WAIT_STEP = 1.0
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
        self._lock = threading.Condition()

    def append(self, line: str) -> None:
        with self._lock:
            self.lines.append(line)
            self._end += 1
            self._lock.notify_all()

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

    def wait(self, after: int, seconds: float, alive: Callable[[], bool] = lambda: True) -> None:
        """Until there is a line with the number ``after``, at most ``seconds``."""
        until = time.monotonic() + seconds
        with self._lock:
            while self._end == after and (left := until - time.monotonic()) > 0 and alive():
                self._lock.wait(min(left, WAIT_STEP))


class _Part:
    """One file of the log. Only where every 256th line begins is kept, never the text."""
    STEP = 256
    CHUNK = 1024 * 1024

    def __init__(self, path: Path, first: int) -> None:
        self.path, self.first = path, first
        self.head = b""                 # its beginning holds a time to the millisecond: that tells files apart
        self.lines = 0
        self.read = 0                   # bytes counted so far, always up to the end of a line
        self.marks = [0]

    @property
    def end(self) -> int:
        return self.first + self.lines

    def grow(self, lock: Any) -> None:
        """Counts what was written since the last time. ``lock`` is the logger's: Windows cannot rename an open file."""
        while True:
            with lock, open(self.path, "rb") as f:
                f.seek(self.read)
                raw = f.read(self.CHUNK)
            at = 0
            while (nl := raw.find(b"\n", at)) >= 0:
                at = nl + 1
                self.lines += 1
                if self.lines % self.STEP == 0:
                    self.marks.append(self.read + at)
            if not at and len(raw) == self.CHUNK:       # one endless line: not a log of ours
                raise OSError("no lines")
            self.read += at
            if len(raw) < self.CHUNK:
                return

    def get(self, low: int, high: int, lock: Any) -> list[str]:
        a, b = low - self.first, high - self.first
        begin = self.marks[a // self.STEP]
        stop = b // self.STEP + 1
        with lock, open(self.path, "rb") as f:
            f.seek(begin)
            raw = f.read((self.marks[stop] if stop < len(self.marks) else self.read) - begin)
        skip = a % self.STEP
        return [line.decode("utf-8", "replace").rstrip("\r") for line in raw.split(b"\n")[skip:skip + b - a]]


_LINE = re.compile(r"(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\S* \[(\w+) *\] \[([^\]]*)\] ?(.*)", re.S)


def short_line(line: str) -> str:
    """A line of the file the way the phone shows it: time, part of the program (not for the usual one), text."""
    m = _LINE.match(line)
    if m is None:
        return line[:MAX_LINE]
    level = m[3] + " " if m[3] in ("WARN", "ERROR") else ""
    part = "" if m[4] == "server" else f"[{m[4]}] "
    day = f"{m[1]} " if m[5].startswith("===") else ""      # a start or an end of the program
    return f"{m[2]}  {level}{part}{day}{m[5]}"[:MAX_LINE]


class LogFile:
    """``steam_idle.log`` in numbered lines (v5.1.2). The numbers go on when the log is split, so a phone misses nothing.
    Any thread."""

    def __init__(self, logger: Any) -> None:
        self._logger = logger
        self.run = secrets.token_hex(4)
        self._lock = threading.Lock()
        self._now: Optional[_Part] = None
        self._old: Optional[_Part] = None       # the part before, until the next split
        self._bell = threading.Condition()
        self._rung = 0
        self._listening = False

    def _heard(self, *_entry: str) -> None:
        with self._bell:
            self._rung += 1
            self._bell.notify_all()

    def _look(self) -> Optional[_Part]:
        """Caller holds the lock. None = nothing is written into a file."""
        path = self._logger.path
        if path is None or self._logger.is_off():
            return None
        if not self._listening:
            self._listening = True
            self._logger.add_listener(self._heard)
        lock = self._logger.lock
        try:
            with lock, open(path, "rb") as f:
                head = f.read(200)
                size = f.seek(0, 2)
            now = self._now
            if now is None:
                now = self._now = _Part(path, 0)
            elif now.path != path or size < now.read or not head.startswith(now.head):
                self._old = self._put_away(now)
                now = self._now = _Part(path, now.end)
            now.head = head
            now.grow(lock)
        except OSError:
            return None
        return now

    def _put_away(self, part: _Part) -> Optional[_Part]:
        """The log was split: the part before is called ``.1`` now. Its last lines are counted there."""
        path = part.path.with_name(part.path.name + ".1")
        try:
            with self._logger.lock, open(path, "rb") as f:
                same = bool(part.head) and f.read(200).startswith(part.head)
            if not same:                # emptied by the user, or in another folder
                return None
            part.path = path
            part.grow(self._logger.lock)
        except OSError:
            return None
        return part

    def page(self, n: int, after: Optional[int] = None) -> Optional[dict[str, Any]]:
        """Like :meth:`LogFeed.page`; ``start`` is where the current file begins. None = there is no file."""
        with self._lock:
            now = self._look()
            if now is None:
                return None
            part, start, end, old = now, now.first, now.end, self._old
            if after is None:
                low = max(start, end - n)
            else:
                low = min(end, max(old.first if old is not None else start, after))
                if low < start and old is not None:
                    part = old
            high = min(part.end, low + n)
            try:
                raw = part.get(low, high, self._logger.lock) if high > low else []
            except OSError:
                return None
            size, level = now.read, self._logger.level
        lines, room = [], MAX_BYTES
        for line in raw:
            text = self._logger.redact(short_line(line))
            room -= len(json.dumps(text)) + 2
            if room < 0 and lines:
                break
            lines.append(text)
        return {"lines": lines[::-1], "from": low, "to": low + len(lines), "start": start, "end": end, "run": self.run,
                "size": size, "level": level}

    def wait(self, after: int, seconds: float, alive: Callable[[], bool] = lambda: True) -> None:
        until = time.monotonic() + seconds
        while True:
            with self._bell:
                rung = self._rung
            with self._lock:
                now = self._look()
            if now is None or now.end != after:
                return
            with self._bell:
                while self._rung == rung:
                    left = until - time.monotonic()
                    if left <= 0 or not alive():
                        return
                    self._bell.wait(min(left, WAIT_STEP))


class PhoneLog:
    """What a phone asks for: ``file`` = every line of the log file, else what the window shows."""

    def __init__(self, feed: LogFeed, logger: Any) -> None:
        self.feed, self.file = feed, LogFile(logger)

    def page(self, n: int, after: Optional[int] = None, src: str = "") -> dict[str, Any]:
        got = self.file.page(n, after) if src == "file" else None
        # without a file (the user switched it off) the lines of the window have to do; "run" tells the phone
        return {**got, "src": "file"} if got is not None else {**self.feed.page(n, after), "src": "app"}

    def wait(self, after: int, src: str, seconds: float, alive: Callable[[], bool] = lambda: True) -> None:
        (self.file if src == "file" and self.file.page(1) is not None else self.feed).wait(after, seconds, alive)
