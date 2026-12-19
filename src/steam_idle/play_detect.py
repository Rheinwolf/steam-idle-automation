"""Pause while you play yourself (checklist #16).

Steam marks every app that is running with ``Running = 1`` under
``HKCU\\Software\\Valve\\Steam\\Apps\\<appid>`` (Windows) or in
``~/.steam/registry.vdf`` (Linux). The games this tool idles show up there
too, so a game counts as "yours" only when it is running and this tool did
not start it (and did not run it in the last ``OWN_GRACE_SECONDS``, because
Steam clears the flag a few seconds after a worker stops).

Some apps run all the time without being "playing" (redistributables,
Wallpaper Engine, SteamVR, the Linux runtimes); they are ignored by default
and the person can add more AppIDs.
"""

from __future__ import annotations

import os
import re
import sys
import time
from pathlib import Path
from typing import Callable, Iterable, Optional

STEAM_APPS_REG_PATH = r"Software\Valve\Steam\Apps"
OWN_GRACE_SECONDS = 90.0
CHECK_SECONDS = 10.0
RESUME_AFTER_CHECKS = 2  # quiet checks in a row before resuming

# Apps that run without someone playing them.
DEFAULT_IGNORED = {
    228980,   # Steamworks Common Redistributables
    431960,   # Wallpaper Engine
    250820,   # SteamVR
    1070560,  # Steam Linux Runtime 1.0 (scout)
    1391110,  # Steam Linux Runtime 2.0 (soldier)
    1628350,  # Steam Linux Runtime 3.0 (sniper)
    1493710,  # Proton Experimental
    1826330,  # Proton EasyAntiCheat Runtime
}

_VDF_APP_RE = re.compile(r'"(\d+)"\s*\{([^{}]*)\}', re.S)
_VDF_RUNNING_RE = re.compile(r'"Running"\s*"1"', re.I)


def running_appids_windows() -> set[int]:
    try:
        import winreg  # type: ignore[import-not-found]
    except ImportError:
        return set()
    found: set[int] = set()
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, STEAM_APPS_REG_PATH) as key:
            idx = 0
            while True:
                try:
                    name = winreg.EnumKey(key, idx)
                except OSError:
                    break
                idx += 1
                if not name.isdigit():
                    continue
                try:
                    with winreg.OpenKey(key, name) as sub:
                        value, _ = winreg.QueryValueEx(sub, "Running")
                    if int(value) == 1:
                        found.add(int(name))
                except (OSError, ValueError, TypeError):
                    continue
    except OSError:
        return set()
    return found


def parse_registry_vdf(text: str) -> set[int]:
    """AppIDs with ``"Running" "1"`` in a Linux ``registry.vdf``."""
    lower = text.lower()
    start = lower.find('"apps"')
    if start < 0:
        return set()
    return {int(appid) for appid, body in _VDF_APP_RE.findall(text[start:]) if _VDF_RUNNING_RE.search(body)}


def running_appids_linux(home: Optional[Path] = None) -> set[int]:
    base = home or Path.home()
    for candidate in (base / ".steam" / "registry.vdf", base / ".steam" / "steam" / "registry.vdf"):
        try:
            return parse_registry_vdf(candidate.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
    return set()


def running_appids() -> set[int]:
    if sys.platform == "win32":
        return running_appids_windows()
    if sys.platform.startswith("linux"):
        return running_appids_linux()
    return set()


def parse_ignore_list(text: str) -> list[int]:
    return sorted({int(x) for x in re.findall(r"\d+", text or "") if int(x) > 0})


class PlayDetector:
    """Decides when to pause and when to resume.

    ``check(ours)`` returns ``("pause", appids)`` the first time a game of the
    person's own runs, ``("resume", set())`` after ``RESUME_AFTER_CHECKS`` quiet
    checks, otherwise ``("", appids)`` with the current state.
    """

    def __init__(self, ignored: Iterable[int] = (), reader: Callable[[], set[int]] = running_appids,
                 clock: Callable[[], float] = time.monotonic) -> None:
        self.ignored = set(DEFAULT_IGNORED) | set(ignored)
        self.reader = reader
        self.clock = clock
        self.paused = False
        self.playing: set[int] = set()
        self._recent_own: dict[int, float] = {}
        self._quiet = 0

    def foreign(self, ours: Iterable[int]) -> set[int]:
        now = self.clock()
        for appid in ours:
            self._recent_own[appid] = now
        for appid, seen in list(self._recent_own.items()):
            if now - seen > OWN_GRACE_SECONDS:
                del self._recent_own[appid]
        try:
            running = self.reader()
        except Exception:  # registry trouble: nothing to report
            running = set()
        return {a for a in running if a > 0 and a not in self.ignored and a not in self._recent_own}

    def check(self, ours: Iterable[int]) -> tuple[str, set[int]]:
        playing = self.foreign(ours)
        self.playing = playing
        if playing:
            self._quiet = 0
            if not self.paused:
                self.paused = True
                return "pause", playing
            return "", playing
        if self.paused:
            self._quiet += 1
            if self._quiet >= RESUME_AFTER_CHECKS:
                self.paused = False
                self._quiet = 0
                return "resume", set()
        return "", set()

    def reset(self) -> None:
        self.paused = False
        self.playing = set()
        self._quiet = 0


def env_disabled() -> bool:
    """``STEAM_IDLE_NO_PLAY_DETECT=1`` turns detection off (tests, special setups)."""
    return os.environ.get("STEAM_IDLE_NO_PLAY_DETECT", "") == "1"
