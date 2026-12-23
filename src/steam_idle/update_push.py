"""Hear about a new version at once instead of asking again and again (v4.2.8).

Analogy: a doorbell. Until now the program walked to the letter box every few hours. With push it
keeps a line open to the free service ntfy (https://ntfy.sh, no account), and the release run on
GitHub rings there as soon as every Windows file is attached (``.github/workflows/release.yml``).

The bell is public, so anybody could ring it. That is harmless: a ring carries nothing but a number
and only makes the program look at GitHub, as it always does, where the files come from and are
checked. :class:`update_watch.Watch` decides what a ring is worth and keeps looking now and then,
in case the line is down or a ring got lost. The Flutter edition
(``flutter_preview/lib/core/update_push.dart``) works the same way.
"""
from __future__ import annotations

import json
import random
import re
import threading
import time
import urllib.request
from datetime import datetime, timedelta
from typing import Callable, Optional

from . import __version__
from .debug_log import dlog_info

URL = "https://ntfy.sh/steam-idle-automation-releases-x7q4m2/json"     # the same topic as in release.yml
SILENCE = 120.0             # ntfy sends a sign of life every 45 seconds
MAX_LINE = 8192
KEPT = timedelta(hours=11)  # ntfy keeps a message for 12 hours; a shorter gap misses nothing
WAIT_FIRST, WAIT_MOST = 10.0, 900.0
_NUMBER = re.compile(r"\d{1,4}\.\d{1,4}\.\d{1,4}", re.ASCII)


def read(line: bytes) -> tuple[str, int, str]:
    """``(event, time of the server, version)`` of one line; ``("", 0, "")`` if it is not understood."""
    try:
        data = json.loads(line.decode("utf-8"))
        event, at = data["event"], data["time"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return "", 0, ""
    if not isinstance(event, str) or type(at) is not int or at <= 0:
        return "", 0, ""
    text = data.get("message") if event == "message" else ""
    version = text.strip() if isinstance(text, str) else ""
    return event, at, version if _NUMBER.fullmatch(version) else ""


class Line:
    """One per window. :meth:`want` switches it on and off, :meth:`take` hands the last ring over."""

    def __init__(self, *, clock: Callable[[], datetime] = datetime.now,
                 opener: Callable[..., object] = urllib.request.urlopen,
                 sleep: Callable[[float], None] = time.sleep) -> None:
        self.clock, self.opener, self.sleep = clock, opener, sleep
        self.open = False
        self.covered: Optional[datetime] = None     # since then no ring can have been missed
        self._run: Optional[object] = None          # the thread that may speak; an older one falls silent
        self._news = ""
        self._heard: Optional[datetime] = None
        self._since = 0

    def want(self, on: bool) -> None:
        if on == (self._run is not None):
            return
        self.open, self._news, self.covered, self._heard, self._since = False, "", None, None, 0
        self._run = run = object() if on else None
        if on:
            threading.Thread(target=self._work, args=(run,), name="update-push", daemon=True).start()

    def take(self) -> str:
        news, self._news = self._news, ""
        return news

    def _work(self, run: object) -> None:
        wait = WAIT_FIRST
        while self._run is run:
            started = time.monotonic()
            try:
                self.listen(run)
                why = "closed"
            except Exception as exc:  # noqa: BLE001 - no internet, ntfy is busy …: try again later
                why = str(exc) or type(exc).__name__
            if self._run is not run:
                return
            if self.open:
                dlog_info("update", f"push: the line is down ({why}), trying again")
            self.open = False
            wait = WAIT_FIRST if time.monotonic() - started > SILENCE else min(wait * 2, WAIT_MOST)
            self.sleep(wait * random.uniform(0.5, 1.0))

    def listen(self, run: Optional[object] = None) -> None:
        """Read one connection until it ends."""
        url = f"{URL}?since={self._since}" if self._since else URL
        req = urllib.request.Request(url, headers={"User-Agent": f"SteamIdleAutomation/{__version__}"})
        with self.opener(req, timeout=SILENCE) as resp:  # type: ignore[attr-defined]
            while True:
                line = resp.readline(MAX_LINE)
                if not line or self._run is not run:
                    return
                self.hear(line)

    def hear(self, line: bytes) -> None:
        event, at, version = read(line)
        if not event:
            return
        now = self.clock()
        if not self.open:
            if self.covered is None or self._heard is None or not timedelta(0) <= now - self._heard < KEPT:
                self.covered = now
            self.open = True
            dlog_info("update", "push: the line to ntfy.sh is open")
        self._heard, self._since = now, max(self._since, at)
        if version:
            dlog_info("update", f"push: v{version} is out")
            self._news = version
