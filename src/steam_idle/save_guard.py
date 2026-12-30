"""Backs up the savegames of a game by itself after it was played (v3.3.4) – the rules, no window in here.

The person's own games are the ones Steam calls running although this program does not idle them (:mod:`play_detect`).
When one of them ends, its saves are packed a moment later, but only if they differ from the last backup. These copies
carry the tag ``auto`` and are counted, aged and limited apart from the backups made by hand, which are never touched.
"""
from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import savegames
from .savegames import TAG_AUTO, Backup

ALL, ONLY, EXCEPT = SCOPES = ("all", "only", "except")
TROUBLE, EVERY, NONE = TELL = ("trouble", "all", "none")
CHOICES = {"asv_scope": (SCOPES, ALL), "asv_tell": (TELL, TROUBLE)}
SWITCHES = {"asv_on": False, "asv_start": False, "asv_desktop": True, "asv_phone": True}
# key: (default, least, most)
LIMITS = {"asv_wait": (20, 5, 600), "asv_every": (0, 0, 240), "asv_min": (0, 0, 120), "asv_keep": (5, 0, 999),
          "asv_days": (0, 0, 3650), "asv_max_mb": (500, 1, 100_000), "asv_total_mb": (0, 0, 10_000_000)}
MB = 1024 * 1024
STALE = 86400.0         # an unfinished file this old was left behind by a crash


def options_from(source: Any) -> dict[str, Any]:
    """All ``asv_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    games = get("asv_games", [])
    out["asv_games"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    return out


def wanted(o: dict[str, Any], appid: int) -> bool:
    """Does the guard look after this game?"""
    return o["asv_scope"] == ALL or (appid in o["asv_games"]) == (o["asv_scope"] == ONLY)


class Watch:
    """Which game is due for a backup. Only knows times and AppIDs."""

    def __init__(self) -> None:
        self.playing: dict[int, float] = {}         # appid: since when
        self._copied: dict[int, float] = {}         # … when it was last due while it ran
        self._ended: dict[int, float] = {}          # appid: when to make the copy
        self.due: set[int] = set()

    def look(self, now: float, running: Iterable[int], o: dict[str, Any]) -> set[int]:
        """Called again and again. What is due stays in ``due`` until ``take``."""
        for games in (self.playing, self._copied, self._ended):
            for appid in [a for a in games if not wanted(o, a)]:       # taken off the list while it ran: that is not its end
                del games[appid]
        self.due = {a for a in self.due if wanted(o, a)}
        here = {a for a in running if wanted(o, a)}
        for appid in here - self.playing.keys():
            self.playing[appid] = self._copied[appid] = now
            self._ended.pop(appid, None)            # a launcher that handed over, or the game was started again
            if o["asv_start"]:
                self.due.add(appid)
        for appid in self.playing.keys() - here:
            since = self.playing.pop(appid)
            self._copied.pop(appid, None)
            if now - since >= o["asv_min"] * 60:
                self._ended[appid] = now + o["asv_wait"]
        for appid, at in list(self._ended.items()):
            if now >= at:
                del self._ended[appid]
                self.due.add(appid)
        if o["asv_every"]:
            for appid, last in self._copied.items():
                if now - last >= o["asv_every"] * 60:
                    self._copied[appid] = now
                    self.due.add(appid)
        return self.due

    def take(self) -> set[int]:
        due, self.due = self.due, set()
        return due

    @property
    def leaves(self) -> bool:
        """A game has ended and its copy is still to be made."""
        return bool(self._ended or self.due)

    @property
    def idle(self) -> bool:
        return not (self.playing or self._ended or self.due)

    def forget(self) -> None:
        self.playing, self._copied, self._ended, self.due = {}, {}, {}, set()


# -- cleaning up -------------------------------------------------------------------------------------------
def surplus(backups: Iterable[Backup], o: dict[str, Any], now: float) -> list[Backup]:
    """Automatic backups that are too old or too many. The newest one of every game and account always stays,
    and the newest complete one as well."""
    seen: set[tuple] = set()
    older: list[Backup] = []
    autos = sorted((b for b in backups if b.tag == TAG_AUTO), key=lambda b: b.created, reverse=True)
    for b in autos:
        if b.group in seen:
            older.append(b)
        seen.add(b.group)
    out = [b for b in older if o["asv_days"] and now - b.created > o["asv_days"] * 86400.0]
    if o["asv_total_mb"]:
        gone = {b.path for b in out}
        space = sum(disk_size(b.path) for b in autos if b.path not in gone)
        for b in reversed(older):
            if space <= o["asv_total_mb"] * MB:
                break
            if b.path not in gone:
                out.append(b)
                space -= disk_size(b.path)
    return out


def clean(root: Path, backups: list[Backup], o: dict[str, Any], now: float) -> list[Backup]:
    """Deletes what is surplus and files a crash left behind; what is still there afterwards."""
    gone = set()
    for b in surplus(backups, o, now):
        try:
            b.path.unlink()
            gone.add(b.path)
        except OSError:
            pass
    for folder in {b.path.parent for b in backups}:
        for part in folder.glob("*.part"):
            try:
                if now - part.stat().st_mtime > STALE:
                    part.unlink()
            except OSError:
                pass
    return [b for b in backups if b.path not in gone]


def disk_size(path: Path) -> int:
    try:
        return path.stat().st_size
    except OSError:
        return 0


# -- what the windows and the phone show ---------------------------------------------------------------------
@dataclass(frozen=True)
class Copy:
    """One backup, without its place on the disk."""
    at: float
    tag: str
    files: int
    size: int


@dataclass(frozen=True)
class Row:
    """One game and its backups, the newest first."""
    appid: int
    name: str
    copies: tuple[Copy, ...]

    @property
    def last(self) -> float:
        return self.copies[0].at

    @property
    def auto(self) -> int:
        return sum(c.tag == TAG_AUTO for c in self.copies)


def rows_of(backups: Iterable[Backup], name: Callable[[int], str]) -> tuple[Row, ...]:
    """The game with the newest backup first."""
    games: dict[int, list[Backup]] = {}
    for b in sorted(backups, key=lambda b: b.created, reverse=True):
        games.setdefault(b.appid, []).append(b)
    return tuple(Row(a, next((b.name for b in old if b.name), "") or name(a), tuple(Copy(b.created, b.tag, b.files, b.size) for b in old))
                 for a, old in games.items() if a)


def newest(root: Path, appid: int, account: int) -> Optional[Backup]:
    """The last backup of this game that belongs to this Steam account."""
    return next((b for b in savegames.list_backups(root, appid) if b.account == account), None)


def moment(stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))
