"""Refund protection: do not idle games that might still be refunded.

Steam refunds a game bought less than 14 days ago with less than 2 hours of
playtime. Idling such a game would quietly cost that right. Steam offers no
purchase date to third-party tools, so the app remembers when it saw each game
in the library for the first time (``first_seen.json``, shared with the Flutter
app). The very first scan marks every game as "old", so nothing is blocked on a
fresh install; only games that show up later count as new.

A game is held back while all of this is true:

* it is a bought game (``kind == "game"``, not a free license, tool or extra ID),
* it was first seen less than ``days`` ago,
* it has less than ``hours`` of playtime.

Starting a single game by hand still works: the guard only filters the automatic
queues.
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Iterable, Mapping, Optional

FIRST_SEEN_FILE_NAME = "first_seen.json"
DEFAULT_DAYS = 14
DEFAULT_HOURS = 2.0

# appid -> unix time until which the game is held back; set by the app after each library load
_held: dict[int, float] = {}


def load_first_seen(path: Path) -> Optional[dict[int, float]]:
    """``appid -> first seen (unix seconds)``; ``None`` when the file does not exist yet."""
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return {}
    apps = raw.get("apps", {}) if isinstance(raw, dict) else {}
    out: dict[int, float] = {}
    if isinstance(apps, dict):
        for key, value in apps.items():
            try:
                out[int(key)] = float(value)
            except (TypeError, ValueError):
                continue
    return out


def save_first_seen(path: Path, first_seen: Mapping[int, float]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    data = {"version": 1, "apps": {str(k): round(v, 3) for k, v in sorted(first_seen.items())}}
    tmp.write_text(json.dumps(data, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def update_first_seen(existing: Optional[Mapping[int, float]], appids: Iterable[int],
                      now: Optional[float] = None) -> tuple[dict[int, float], bool]:
    """Add the games that are new since the last scan.

    On the very first scan (``existing is None``) every game counts as old (time 0),
    so a fresh install does not block the whole library. Returns ``(map, changed)``.
    """
    stamp = time.time() if now is None else now
    first_run = existing is None
    out = dict(existing or {})
    changed = first_run
    for appid in appids:
        if appid not in out:
            out[appid] = 0.0 if first_run else stamp
            changed = True
    return out, changed


def held_until(first_seen_at: float, playtime_minutes: float, *, days: float = DEFAULT_DAYS,
               hours: float = DEFAULT_HOURS, now: Optional[float] = None) -> Optional[float]:
    """Unix time until which a game is held back, or ``None`` when it may be idled."""
    if first_seen_at <= 0 or days <= 0 or hours <= 0:
        return None
    stamp = time.time() if now is None else now
    until = first_seen_at + days * 86400.0
    if stamp >= until or playtime_minutes >= hours * 60.0:
        return None
    return until


def compute_held(games: Iterable, first_seen: Mapping[int, float], *, days: float = DEFAULT_DAYS,
                 hours: float = DEFAULT_HOURS, now: Optional[float] = None) -> dict[int, float]:
    """``appid -> held until`` for every bought game that still qualifies for a refund."""
    out: dict[int, float] = {}
    for game in games:
        if getattr(game, "kind", "game") != "game":
            continue
        until = held_until(first_seen.get(game.appid, 0.0), float(getattr(game, "playtime_minutes", 0) or 0),
                           days=days, hours=hours, now=now)
        if until is not None:
            out[game.appid] = until
    return out


def set_held(held: Mapping[int, float]) -> None:
    """Replace the list of held-back games (empty = guard off)."""
    _held.clear()
    _held.update(held)


def is_held(appid: int, now: Optional[float] = None) -> bool:
    until = _held.get(appid)
    if until is None:
        return False
    return (time.time() if now is None else now) < until


def held_count() -> int:
    return len(_held)


def held_until_for(appid: int) -> Optional[float]:
    return _held.get(appid)
