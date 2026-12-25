"""Order and pauses of a public Steam profile as a template for one game (v4.9.2).

Several profiles can be asked. One that does not help is passed over: private, without this game, too few
unlock times, or everything unlocked in the same moment. A template is kept for some days in
``<cache>/pace_templates/<AppID>.json``, so a paused game goes on with the same one, also offline.

Kept is only what the pace needs: the achievement names and the seconds since the first unlock. No name,
no SteamID and no date of the other person; a short check value tells which setting a template belongs to.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Callable, Iterable, NamedTuple, Optional

from . import config as cfg, safe_store, unlock_pacing as up

FOLDER = "pace_templates"
DIR_ENV = "SIA_PACING_DIR"              # where the worker keeps them; not set = do not keep any
VERSION = 1
SAME_MOMENT = 2                         # seconds
FEW, BULK = "few", "bulk"               # reasons besides the codes of unlock_pacing.FriendError
SMALL = 5                               # up to that many times nothing is said about "the same moment"


class Answer(NamedTuple):
    """``times``: ``{API name: seconds since the first unlock + 1, 0 = unlocked, but unknown when}`` or None."""
    times: Optional[dict[str, int]]
    number: int                         # which of the profiles, from 1; 0 = none
    cover: int                          # % of the achievements with a time
    reasons: tuple[tuple[int, str], ...]  # (profile number, why not)
    kept: bool = False                  # from the own disk


def relative(times: dict[str, int]) -> dict[str, int]:
    """Only distances, no dates."""
    first = min((v for v in times.values() if v > 0), default=0)
    return {name: v - first + 1 if v > 0 else 0 for name, v in times.items()}


def coverage(names: Iterable[str], times: dict[str, int]) -> int:
    names = list(names)
    return int(100 * sum(1 for n in names if times.get(n, 0) > 0) / len(names)) if names else 0


def bulk_share(names: Iterable[str], times: dict[str, int]) -> int:
    """% of the timed achievements that came in the same moment as another one, in the largest such heap."""
    stamps = sorted(times[n] for n in names if times.get(n, 0) > 0)
    if len(stamps) <= SMALL:
        return 0
    most = run = 1
    for before, now in zip(stamps, stamps[1:]):
        run = run + 1 if now - before <= SAME_MOMENT else 1
        most = max(most, run)
    return int(100 * most / len(stamps)) if most > 1 else 0


def judge(names: Iterable[str], times: dict[str, int], options: dict) -> str:
    """Why these times are no good template ("" = they are)."""
    names = list(names)
    cover = coverage(names, times)
    if cover < options["ach_pace_min_cover"] or not any(times.get(n, 0) > 0 for n in names):
        return FEW
    if options["ach_pace_max_bulk"] < 100 and bulk_share(names, times) > options["ach_pace_max_bulk"]:
        return BULK
    return ""


# -- on the disk -----------------------------------------------------------------------------------
def folder() -> Path:
    return cfg.CACHE_DIR / FOLDER


def _mark(profile: str) -> str:
    return hashlib.sha256(("pace:" + profile.lower()).encode("utf-8")).hexdigest()[:12]


def _path(folder: Path, appid: int) -> str:
    """The file of one game, always directly inside ``folder``."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, f"{int(appid)}.json"))
    if not full.startswith(base.rstrip(os.sep) + os.sep):
        raise OSError("outside of the folder for pace templates")
    return full


def _read(folder: Path, appid: int) -> dict:
    try:
        with open(_path(folder, appid), encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        return {}
    return data["profiles"] if isinstance(data, dict) and isinstance(data.get("profiles"), dict) else {}


def load(folder: Optional[Path], appid: int, profile: str) -> Optional[tuple[float, dict[str, int]]]:
    """``(when it was read, times)`` or None."""
    entry = _read(folder, appid).get(_mark(profile)) if folder else None
    try:
        times = {str(k): max(0, int(v)) for k, v in entry["times"].items()}
        return (float(entry["read"]), times) if times else None
    except (AttributeError, KeyError, TypeError, ValueError):
        return None


def save(folder: Path, appid: int, profile: str, times: dict[str, int], now: float) -> None:
    """Keep a template. A full disk or a locked file costs nothing but the next question to Steam."""
    entries = _read(folder, appid)
    entries[_mark(profile)] = {"read": int(now), "times": relative(times)}
    newest = sorted(entries, key=lambda k: -float((entries[k] or {}).get("read") or 0)
                    if isinstance(entries[k], dict) else 0.0)[:up.MAX_PROFILES]
    try:
        path = _path(folder, appid)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        safe_store.atomic_write_json(Path(path), {"version": VERSION, "profiles": {k: entries[k] for k in newest}},
                                     indent=None, keep_backup=False)
    except OSError:
        pass


def kept(folder: Path) -> list[Path]:
    try:
        return sorted(p for p in Path(folder).iterdir() if p.suffix == ".json" and p.stem.isdecimal())
    except OSError:
        return []


def forget(folder: Path) -> int:
    """Delete every kept template; how many games had one."""
    gone = 0
    for path in kept(folder):
        try:
            path.unlink()
            gone += 1
        except OSError:
            continue
    return gone


# -- asking ----------------------------------------------------------------------------------------
def find(options: dict, key: str, appid: int, names: Iterable[str], folder: Optional[Path] = None,
         now: Optional[float] = None, fetch: Optional[Callable[..., dict[str, int]]] = None) -> Answer:
    """The template for one game from the profiles in ``options``.

    A kept one is used while it is young enough. When Steam does not answer, an older one is better than
    none. ``names`` are the achievements of this game that can be unlocked.
    """
    now = time.time() if now is None else now
    fetch = fetch or up.fetch_friend_times
    names = list(names)
    folder = folder if options["ach_pace_keep_days"] > 0 else None
    best = Answer(None, 0, 0, ())
    reasons: list[tuple[int, str]] = []
    for number, profile in enumerate(up.profiles(options), 1):
        old = load(folder, appid, profile)
        stored = old is not None and 0 <= now - old[0] < options["ach_pace_keep_days"] * 86_400
        if stored:
            times = old[1]
        else:
            try:
                times = relative(fetch(key, profile, appid))
                if folder:
                    save(folder, appid, profile, times, now)
            except up.FriendError as exc:
                if old is None or exc.code not in ("network", "no_key"):
                    reasons.append((number, exc.code))
                    continue
                times, stored = old[1], True
        why = judge(names, times, options)
        if why:
            reasons.append((number, why))
            continue
        cover = coverage(names, times)
        if best.times is None or cover > best.cover:
            best = Answer(times, number, cover, (), stored)
        if options["ach_pace_pick"] == "first":
            break
    if not reasons and best.times is None:
        reasons.append((1, "invalid"))
    return best._replace(reasons=tuple(reasons))


def env_folder() -> Optional[Path]:
    value = os.environ.get(DIR_ENV, "")
    return Path(value) if value else None
