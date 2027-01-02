"""Is it a demo? Steam's own answer, never a guess from the name (v4.0.6).

A demo looks like any other game once it is in the library: it can be idled and collects hours. Names do not help: "Power of
Ten - Demo" is a full game for Steam, while plenty of demos do not say so. So every title is asked for its *type*:

1. what the Steam client on this PC has noted about it (``appinfo.vdf``), read with every library load,
2. Steam's product database (``steam_stream.py``), which also knows titles the Store no longer shows,
3. the Store.

Answers from the internet are kept in ``app_types.json``. What nobody can answer is *unclear*. As long as demos are
switched off (``include_demos``, the default), demos and unclear titles get no playtime, whatever wants to start them: every
run asks :func:`held`, and ``scheduler.Job``, through which every start goes, asks once more (:func:`guard`).
``include_unclear`` lets the unclear ones run. Switching demos off also ends the ones that run; an unclear title that already runs may finish.

Playtests are no demos for Steam (type "beta"), and neither are prologues ("game").
"""
from __future__ import annotations

import concurrent.futures
import os
import threading
import time
from dataclasses import replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import safe_store
from .debug_log import dlog_info, dlog_warn

FILE_NAME = "app_types.json"
VERSION = 1
DEMO, NOT_DEMO, UNCLEAR = "demo", "no", "unclear"
HOLD_DEMO, HOLD_UNCLEAR = "demo", "demo_unclear"        # reasons, see family.held
TOOLS, APPS = frozenset({"tool"}), frozenset({"application", "software"})
AGAIN_SECONDS = 30 * 86400.0        # an answer from the internet is asked for again after a month
RETRY_SECONDS = 3600.0              # a question nobody could answer
LINES, LINE_FROM = 3, 400           # so many connections side by side, once there is that much to ask
STORE_BATCH = 200

_lock = threading.RLock()
_folder: Optional[Path] = None
_local: dict[int, str] = {}                     # from the Steam client of this PC
_online: dict[int, tuple[str, float]] = {}      # type, when it was asked
_tried: dict[int, float] = {}                   # no answer, when it was asked
_packages: dict[int, tuple[int, ...]] = {}
_count = 0                                      # unclear titles in the library
_active = False                                 # the library was looked through: from now on "never heard of" means unclear
_demos = _unclear = False                       # include_demos, include_unclear


class DemoHeld(OSError):
    """A start that would have given a demo playtime. An OSError, because every caller of ``Job`` is ready for one."""

    def __init__(self, appid: int, why: str) -> None:
        super().__init__("this is a demo, and demos are switched off" if why == HOLD_DEMO
                         else "Steam does not say whether this is a demo, and demos are switched off")
        self.appid, self.why = appid, why


def env_disabled() -> bool:
    """``STEAM_IDLE_NO_STREAM=1`` keeps the program from asking (tests, special setups), as in free_live.py."""
    return os.environ.get("STEAM_IDLE_NO_STREAM", "") == "1"


# -- what is known -------------------------------------------------------------------------------------
def type_of(appid: int) -> str:
    """Steam's word for it in small letters, "" = unknown."""
    return _local.get(appid) or _online.get(appid, ("", 0.0))[0]


def verdict(appid: int) -> str:
    kind = type_of(appid)
    return UNCLEAR if not kind else DEMO if kind == "demo" else NOT_DEMO


def held(appid: int) -> str:
    """Why this title gets no playtime, "" = it may."""
    if _demos:
        return ""
    found = verdict(appid)
    if found == DEMO:
        return HOLD_DEMO
    return HOLD_UNCLEAR if found == UNCLEAR and _active and not _unclear else ""


def unsure(appid: int) -> bool:
    """Worth a question before somebody starts this title by hand: Steam was not asked yet, or had no answer."""
    return not (_demos or _unclear or env_disabled()) and verdict(appid) == UNCLEAR


def guard(appid: int) -> None:
    """The last door before a start: raises :class:`DemoHeld`."""
    why = held(appid)
    if why:
        raise DemoHeld(appid, why)


def update(settings: Any) -> None:
    """The switches have changed."""
    global _demos, _unclear
    _demos, _unclear = getattr(settings, "include_demos", False) is True, getattr(settings, "include_unclear", False) is True


def allowed() -> bool:
    """Are demos switched on?"""
    return _demos


def learn(types: Mapping[int, str]) -> None:
    """Types somebody has just read from Steam anyway."""
    now = time.time()
    with _lock:
        for appid, kind in types.items():
            if kind:
                _online[appid] = (str(kind).lower(), now)
                _tried.pop(appid, None)


def reset() -> None:
    """Forget everything in memory (tests)."""
    global _folder, _active, _count, _demos, _unclear
    with _lock:
        _folder, _active, _count, _demos, _unclear = None, False, 0, False, False
        for book in (_local, _online, _tried, _packages):
            book.clear()


# -- the file ----------------------------------------------------------------------------------------------
def use_folder(folder: Optional[Path]) -> None:
    global _folder
    with _lock:
        if folder is None or Path(folder) == _folder:
            return
        _folder = Path(folder)
        raw = safe_store.read_json(_folder / FILE_NAME, None, expect=dict) or {}
        rows = raw.get("types") if raw.get("version") == VERSION else None
        for key, row in rows.items() if isinstance(rows, dict) else ():
            try:
                _online.setdefault(int(key), (str(row[0]), float(row[1])))
            except (TypeError, ValueError, IndexError, KeyError):
                continue


def _save() -> None:
    with _lock:
        if _folder is None:
            return
        rows = {str(a): [kind, round(at)] for a, (kind, at) in sorted(_online.items())}
        path = _folder / FILE_NAME
    try:
        safe_store.atomic_write_json(path, {"version": VERSION, "types": rows}, keep_backup=False)
    except OSError as exc:
        dlog_warn("lib", f"{FILE_NAME} not saved: {exc.__class__.__name__}")


# -- asking Steam (never on the window's thread) -----------------------------------------------------------
def _ask_database(ids: list[int]) -> dict[int, str]:
    from .steam_stream import StreamError, SteamStream

    def part(rows: list[int]) -> dict[int, str]:
        try:
            with SteamStream.open() as stream:
                return {a: f["type"] for a, f in stream.app_facts(rows).items() if f.get("type")}
        except (OSError, StreamError) as exc:
            dlog_warn("lib", f"app types: {exc.__class__.__name__}: {exc}")
            return {}

    if len(ids) < LINE_FROM:
        return part(ids)
    out: dict[int, str] = {}
    with concurrent.futures.ThreadPoolExecutor(LINES) as pool:
        for found in pool.map(part, [ids[i::LINES] for i in range(LINES)]):
            out.update(found)
    return out


def _ask_store(ids: list[int]) -> dict[int, str]:
    from . import catalog
    out: dict[int, str] = {}
    for start in range(0, len(ids), STORE_BATCH):
        try:
            found = catalog.fetch_store_items(ids[start:start + STORE_BATCH])
        except (catalog.CatalogError, OSError, ValueError) as exc:
            dlog_warn("lib", f"app types from the Store: {exc.__class__.__name__}")
            break
        for appid, item in found.items():
            kind = catalog.APPDETAILS_TYPES.get(item["type"]) if isinstance(item.get("type"), int) else None
            if item.get("success") == 1 and kind:
                out[appid] = kind
    return out


def look(appids: Iterable[int], *, force: bool = False) -> None:
    """Ask Steam about every title whose type is unknown or was asked long ago. Takes as long as Steam does.

    ``force`` also asks again what had no answer a moment ago (somebody wants to start it now)."""
    if env_disabled():
        return
    now = time.time()
    with _lock:
        todo = sorted({a for a in appids if a > 0 and a not in _local
                       and not 0 <= now - _online.get(a, ("", -1e12))[1] < AGAIN_SECONDS
                       and (force or not 0 <= now - _tried.get(a, -1e12) < RETRY_SECONDS)})
    if not todo:
        return
    found = _ask_database(todo)
    rest = [a for a in todo if a not in found]
    if rest:
        found.update(_ask_store(rest))
    with _lock:
        learn(found)
        if found:                       # no answer at all means no connection: the next load asks again
            _tried.update({a: now for a in todo if a not in found})
    dlog_info("lib", f"app types: asked {len(todo)}, {len(found)} answers, {sum(k.lower() == 'demo' for k in found.values())} demo(s)")
    if found:
        _save()


def apps_of(subid: int) -> tuple[int, ...]:
    """What is in a package, () = Steam does not tell."""
    from .steam_stream import StreamError, SteamStream
    if subid in _packages or env_disabled():
        return _packages.get(subid, ())
    apps: list[int] = []
    try:
        with SteamStream.open() as stream:
            for rows, _known in stream.packages([subid]):
                for row in rows:
                    inside = row.get("appids")
                    apps += [int(a) for a in inside.values()] if isinstance(inside, dict) else []
    except (OSError, StreamError, TypeError, ValueError) as exc:
        dlog_warn("free", f"package {subid}: {exc.__class__.__name__}")
        return ()
    if apps:
        _packages[subid] = tuple(apps)
    return tuple(apps)


def package_verdict(appid: Optional[int], subid: Optional[int], store_type: str = "") -> str:
    """Is this free package a demo? A package with anything else in it is none. ``store_type``: what the Store said before."""
    ids = [appid] if appid is not None else list(apps_of(subid)) if subid is not None else []
    look(ids)
    found = {verdict(a) for a in ids}
    if NOT_DEMO in found:
        return NOT_DEMO
    if found == {DEMO}:
        return DEMO
    if appid is not None and store_type and store_type != "other":
        return DEMO if store_type == "demo" else NOT_DEMO
    return UNCLEAR


# -- the library -----------------------------------------------------------------------------------------------
def kind_for(kind: str, appid: int) -> str:
    """The kind a title is listed under: demos, tools and programs by Steam's word, the rest by where it comes from.

    What was borrowed from the family or typed in by hand stays there; :func:`held` looks at them all the same."""
    if kind in ("family", "extra"):
        return kind
    found = type_of(appid)
    if found == "demo":
        return "demo"
    if found in TOOLS:
        return "tool"
    if found in APPS:
        return "app"
    return kind


def sort_kinds(games: Iterable[Any]) -> list[Any]:
    return [g if (kind := kind_for(g.kind, g.appid)) == g.kind else replace(g, kind=kind) for g in games]


def classify(games: Iterable[Any], local: Mapping[int, str], folder: Optional[Path]) -> list[Any]:
    """Look through a freshly loaded library. ``local``: the types the Steam client of this PC knows."""
    global _active, _count
    rows = list(games)
    use_folder(folder)
    with _lock:
        _local.clear()
        _local.update({a: kind.lower() for a, kind in local.items() if kind})
    if not env_disabled():
        look([g.appid for g in rows])
        _active = True
    _count = len(unclear(rows))
    return sort_kinds(rows)


def unclear(games: Iterable[Any]) -> list[Any]:
    return [g for g in games if verdict(g.appid) == UNCLEAR] if _active else []


# -- texts -------------------------------------------------------------------------------------------------------
def tip(t: Callable[..., str], appid: int) -> str:
    why = held(appid)
    return t("demo_tip_held") if why == HOLD_DEMO else t("demo_tip_unclear") if why else ""


def refusal(t: Callable[..., str], appid: int, name: str) -> str:
    """The answer to "start this one", "" = nothing speaks against it."""
    why = tip(t, appid)
    return f"{name}: {why}" if why else ""


def warning(t: Callable[..., str], settings: Any) -> str:
    """The small line below the checkboxes, "" = all is well."""
    if getattr(settings, "include_demos", False):
        return t("demo_warn_on")
    if not _count:
        return ""
    return t("demo_warn_unclear_on" if getattr(settings, "include_unclear", False) else "demo_warn_unclear", count=_count)


def boom_note(t: Callable[..., str], settings: Any) -> str:
    """Below the kinds of the self-destruction: what ticking demos there does."""
    if "demo" not in (getattr(settings, "boom_kinds", None) or ()):
        return ""
    return t("demo_warn_on" if getattr(settings, "include_demos", False) else "demo_warn_locked")


def free_warning(t: Callable[..., str], settings: Any) -> str:
    """Free packages with demos: do they also collect playtime?"""
    if not getattr(settings, "free_include_demos", False):
        return ""
    return t("demo_warn_on" if getattr(settings, "include_demos", False) else "demo_warn_free")


def status_line(t: Callable[..., str], games: Iterable[Any], names: int = 5) -> str:
    """One line for the log after loading; empty when nothing is left out."""
    rows = list(games)
    lines = []
    for why, key in ((HOLD_DEMO, "demo_log"), (HOLD_UNCLEAR, "demo_log_unclear")):
        out = sorted((g.name for g in rows if held(g.appid) == why), key=str.lower)
        if out:
            lines.append(t(key, count=len(out), names=", ".join(out[:names]) + (" …" if len(out) > names else "")))
    return " ".join(lines)
