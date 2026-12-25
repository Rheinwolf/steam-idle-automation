"""Savegame tab (v3.9.0): every game of the library next to the saves found for it.

Pure logic only, so it is easy to test. The tab itself lives in ``app.py``.

A row joins three sources by AppID:

* the Steam library (``library.Game``: name + AppID),
* the saves found on this PC (``savegames.SaveSet`` from Steam Cloud folders and the Ludusavi places),
* the backups in the backup folder (``savegames.Backup``).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable, Iterable, Optional

from .ludusavi import is_own

SHOW_ALL = "all"          # every game of the library (+ saves of games not in it, see ``extra``)
SHOW_WITH = "with"        # only games with saves on this PC
SHOW_WITHOUT = "without"  # only games without saves found
SHOW_OTHER = "nonsteam"   # only games that are not from Steam
SHOWS = (SHOW_ALL, SHOW_WITH, SHOW_WITHOUT, SHOW_OTHER)

SORTS = ("name", "modified", "size", "appid")
DOUBLE_CLICKS = ("edit", "places", "folder", "backup")

DEFAULTS = {
    "savetab_show": SHOW_ALL,
    "savetab_autoscan": True,     # look for saves the first time the tab is opened
    "savetab_extra": True,        # also list saves of games that are not (or no longer) in the library
    "savetab_backups": True,      # show how many backups exist and when the last one was made
    "savetab_sort": "name",
    "savetab_double": "edit",     # what a double-click on a game does
}


@dataclass
class Row:
    appid: int
    name: str
    save: Optional[object] = None     # savegames.SaveSet or None (no saves found)
    in_library: bool = True
    backups: int = 0
    last_backup: float = 0.0

    @property
    def nonsteam(self) -> bool:
        return is_own(self.appid)

    @property
    def has_save(self) -> bool:
        return self.save is not None

    @property
    def files(self) -> int:
        return int(getattr(self.save, "files", 0) or 0)

    @property
    def size(self) -> int:
        return int(getattr(self.save, "size", 0) or 0)

    @property
    def modified(self) -> float:
        return float(getattr(self.save, "modified", 0.0) or 0.0)

    @property
    def source(self) -> str:
        """"cloud", "ludusavi", "both" or "" (no saves)."""
        return str(getattr(self.save, "source", "") or "") if self.save is not None else ""


def normalize_show(value) -> str:
    return value if value in SHOWS else SHOW_ALL


def normalize_sort(value) -> str:
    return value if value in SORTS else "name"


def normalize_double(value) -> str:
    return value if value in DOUBLE_CLICKS else "edit"


def options_from(obj) -> dict:
    """The tab's options from a Settings object (or a dict), always valid."""
    get = obj.get if isinstance(obj, dict) else (lambda k, d=None: getattr(obj, k, d))
    return {
        "savetab_show": normalize_show(get("savetab_show", SHOW_ALL)),
        "savetab_autoscan": bool(get("savetab_autoscan", True)),
        "savetab_extra": bool(get("savetab_extra", True)),
        "savetab_backups": bool(get("savetab_backups", True)),
        "savetab_sort": normalize_sort(get("savetab_sort", "name")),
        "savetab_double": normalize_double(get("savetab_double", "edit")),
    }


def _best_saves(saves: Iterable) -> dict[int, object]:
    """One save set per AppID: the one with the most files (several Steam accounts → several sets)."""
    best: dict[int, object] = {}
    for s in saves:
        appid = int(getattr(s, "appid", 0) or 0)
        if appid <= 0:
            continue
        cur = best.get(appid)
        if cur is None or int(getattr(s, "files", 0) or 0) > int(getattr(cur, "files", 0) or 0):
            best[appid] = s
    return best


def matches(row: Row, query: str) -> bool:
    """Search: every word must appear in the name or be (part of) the AppID; case and accents of ASCII ignored."""
    words = [w for w in re.split(r"\s+", (query or "").strip().casefold()) if w]
    if not words:
        return True
    hay = row.name.casefold() if row.nonsteam else f"{row.name.casefold()} {row.appid}"
    return all(w in hay for w in words)


def build_rows(games: Iterable, saves: Iterable, backups: Iterable = (), *, query: str = "",
               show: str = SHOW_ALL, extra: bool = True, sort: str = "name",
               names: Optional[Callable[[int], str]] = None) -> list[Row]:
    """Rows for the tab, filtered by ``query`` and ``show`` and sorted by ``sort``.

    ``games`` are library games (objects with ``appid`` and ``name``); ``saves`` are save sets;
    A game that is not from Steam may stand in ``games`` or only in ``saves``; it is always listed.
    ``backups`` are backups (``appid``, ``created``). ``names`` resolves names of games not in ``games``.
    """
    by_app = _best_saves(saves)
    counts: dict[int, int] = {}
    last: dict[int, float] = {}
    for b in backups:
        appid = int(getattr(b, "appid", 0) or 0)
        counts[appid] = counts.get(appid, 0) + 1
        last[appid] = max(last.get(appid, 0.0), float(getattr(b, "created", 0.0) or 0.0))
    rows: list[Row] = []
    seen: set[int] = set()
    for g in games:
        appid = int(getattr(g, "appid", 0) or 0)
        if appid <= 0 or appid in seen:
            continue
        seen.add(appid)
        rows.append(Row(appid, str(getattr(g, "name", "") or f"App {appid}"), by_app.get(appid), not is_own(appid),
                        counts.get(appid, 0), last.get(appid, 0.0)))
    if extra or any(is_own(a) for a in by_app):
        for appid, s in by_app.items():
            if appid in seen or not (extra or is_own(appid)):
                continue
            seen.add(appid)
            name = str(getattr(s, "name", "") or (names(appid) if names else "") or f"App {appid}")
            rows.append(Row(appid, name, s, False, counts.get(appid, 0), last.get(appid, 0.0)))
    show = normalize_show(show)
    if show == SHOW_WITH:
        rows = [r for r in rows if r.has_save]
    elif show == SHOW_WITHOUT:
        rows = [r for r in rows if not r.has_save]
    elif show == SHOW_OTHER:
        rows = [r for r in rows if r.nonsteam]
    rows = [r for r in rows if matches(r, query)]
    sort = normalize_sort(sort)
    if sort == "modified":
        rows.sort(key=lambda r: (-r.modified, r.name.casefold()))
    elif sort == "size":
        rows.sort(key=lambda r: (-r.size, r.name.casefold()))
    elif sort == "appid":
        rows.sort(key=lambda r: r.appid)
    else:
        rows.sort(key=lambda r: (r.name.casefold(), r.appid))
    return rows


def summary(rows: list[Row]) -> tuple[int, int, int]:
    """(games shown, games with saves, total save size in bytes)."""
    with_save = [r for r in rows if r.has_save]
    return len(rows), len(with_save), sum(r.size for r in with_save)
