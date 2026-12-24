"""v4.5.7: what Steam and GitHub said last, kept in ``steam_cache.db`` for the next start.

The library, the wishlist, the inventory and the newest versions of the mods used to be asked for again
after every start. They are kept like every other cache now: shown at once, refreshed by the rules of the
cache overview, deleted there. No sign-in, cookie or key is ever written here.

What belongs to an account carries its Steam ID and is ignored for any other one. The kept library is only
*shown*: runs, the refund guard and the family rules wait for Steam's own fresh answer.

It is checked with ``tests/fixtures/shared/kept.json``.
"""

from __future__ import annotations

import dataclasses
import sqlite3
import time
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import cache_manager, cache_store, config as cfg
from .debug_log import dlog_warn
from .library import Game, detect_local_steam_id, find_steam_folder
from .wishlist import WishItem

VERSION = 1
LIBRARY, WISHLIST, INVENTORY, MODS = "library_cache", "wishlist_cache", "inventory_cache", "mod_releases"
WISHLIST_HOURS, INVENTORY_HOURS, MODS_HOURS = 24.0, 6.0, 12.0       # "automatic"


def _path(doc: str, folder: Optional[Path] = None) -> Path:
    return (folder or cfg.CACHE_DIR) / f"{doc}.json"


def _read(doc: str, folder: Optional[Path] = None) -> dict:
    """The document, or ``{}``: a broken cache is only a slower start."""
    try:
        raw = cache_store.load(_path(doc, folder), {})
    except (OSError, ValueError, sqlite3.Error) as exc:
        dlog_warn("cache", f"{doc} not read: {exc.__class__.__name__}")
        return {}
    return raw if isinstance(raw, dict) and raw.get("version") == VERSION else {}


def _write(doc: str, payload: dict, folder: Optional[Path] = None) -> bool:
    try:
        cache_store.save(_path(doc, folder), {"version": VERSION, **payload})
    except (OSError, ValueError, sqlite3.Error) as exc:
        dlog_warn("cache", f"{doc} not saved: {exc.__class__.__name__}")
        return False
    return True


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


def _build(kind: type, raw: Any) -> Any:
    """A dataclass from its map. Unknown fields are ignored, a field of the wrong kind raises."""
    if not isinstance(raw, Mapping):
        raise TypeError(kind.__name__)
    out = {}
    for f in dataclasses.fields(kind):
        if f.name not in raw:
            continue
        value, default = raw[f.name], f.default
        if isinstance(value, list):
            value = tuple(value)
        if default is not dataclasses.MISSING and default is not None and value is not None \
                and not isinstance(value, (int, float) if isinstance(default, float) else type(default)):
            raise TypeError(f.name)
        out[f.name] = value
    return kind(**out)


def _plain(item: Any) -> dict:
    """The map of a dataclass without the fields that say nothing."""
    out = {}
    for f in dataclasses.fields(item):
        value = getattr(item, f.name)
        if f.default is dataclasses.MISSING or value != f.default:
            out[f.name] = list(value) if isinstance(value, tuple) else value
    return out


def _all(kind: type, rows: Any) -> list:
    out = []
    for raw in rows if isinstance(rows, list) else []:
        try:
            out.append(_build(kind, raw))
        except (TypeError, ValueError):
            continue
    return out


def hours_for(settings: Any, doc: str, automatic: float) -> float:
    """How old the answer may be by the rule of the cache overview."""
    age = cache_manager.max_age_for(cache_manager.rule_for(getattr(settings, "cache_refresh", {}), doc), doc)
    return automatic if age is None else age / 3600.0


def is_young(fetched: float, hours: float, now: Optional[float] = None) -> bool:
    return 0 <= (time.time() if now is None else now) - fetched < hours * 3600


def owner(settings: Any) -> str:
    """Whose library it is. Reads a file of the Steam client: not for the window's thread."""
    steam_id = str(getattr(settings, "steam_id", "") or "").strip()
    return steam_id if steam_id.isdigit() else detect_local_steam_id(find_steam_folder(settings.steam_path)) or ""


# -- library -------------------------------------------------------------------------------------
@dataclasses.dataclass(frozen=True)
class Library:
    games: list[Game] = dataclasses.field(default_factory=list)
    fetched: float = 0.0


def library_to_json(steam_id: str, games: Iterable[Game], now: float) -> dict:
    return {"steam_id": steam_id, "fetched": round(now, 3), "games": {
        str(g.appid): {"name": g.name, "kind": g.kind, "minutes": g.playtime_minutes, "recent": g.recent_minutes,
                       "stats": g.has_stats, "unlocked": g.achievements_unlocked, "total": g.achievements_total,
                       "protected": g.achievements_protected} for g in games}}


def library_from_json(raw: Mapping[str, Any], steam_id: str) -> Library:
    if not steam_id or raw.get("steam_id") != steam_id or not isinstance(raw.get("games"), Mapping):
        return Library()
    games = []
    for key, g in raw["games"].items():
        if not str(key).isdigit() or not isinstance(g, Mapping):
            continue
        total = g.get("total")
        games.append(Game(
            int(key), str(g.get("name") or f"App {key}"), int(_number(g.get("minutes"))), g.get("stats") is not False,
            str(g.get("kind") or "game"), int(_number(g.get("unlocked"))),
            None if total is None else int(_number(total)), int(_number(g.get("protected"))),
            int(_number(g.get("recent")))))
    return Library(sorted(games, key=lambda g: g.name.lower()), _number(raw.get("fetched")))


def save_library(settings: Any, games: Iterable[Game], now: Optional[float] = None) -> bool:
    rows, steam_id = list(games), owner(settings)
    if not rows or not steam_id:
        return False
    # the achievements are counted later than the hours are read: until then the last count stands
    last = {g.appid: g for g in library_from_json(_read(LIBRARY), steam_id).games if g.achievements_total is not None}
    rows = [dataclasses.replace(g, achievements_total=was.achievements_total,
                                achievements_unlocked=max(g.achievements_unlocked, was.achievements_unlocked),
                                achievements_protected=max(g.achievements_protected, was.achievements_protected))
            if g.achievements_total is None and (was := last.get(g.appid)) is not None else g for g in rows]
    return _write(LIBRARY, library_to_json(steam_id, rows, time.time() if now is None else now))


def load_library(settings: Any) -> Library:
    raw = _read(LIBRARY)
    return library_from_json(raw, owner(settings)) if raw else Library()


# -- wishlist ------------------------------------------------------------------------------------
@dataclasses.dataclass(frozen=True)
class Wishes:
    items: list[WishItem] = dataclasses.field(default_factory=list)
    fetched: float = 0.0


def save_wishlist(steam_id: str, items: Iterable[WishItem], now: Optional[float] = None) -> bool:
    rows = {str(i.appid): {k: v for k, v in _plain(i).items() if k != "appid"} for i in items}
    return _write(WISHLIST, {"steam_id": str(steam_id), "fetched": round(time.time() if now is None else now, 3),
                             "items": rows})


def load_wishlist(steam_id: str) -> Wishes:
    raw = _read(WISHLIST)
    if not steam_id or raw.get("steam_id") != str(steam_id) or not isinstance(raw.get("items"), Mapping):
        return Wishes()
    rows = [{**i, "appid": int(k)} for k, i in raw["items"].items() if str(k).isdigit() and isinstance(i, Mapping)]
    return Wishes(_all(WishItem, rows), _number(raw.get("fetched")))


# -- newest versions of the mods -----------------------------------------------------------------
def save_mod(mod_id: str, release: Any, now: Optional[float] = None) -> bool:
    raw = _read(MODS)
    known = raw.get("releases") if isinstance(raw.get("releases"), dict) else {}
    return _write(MODS, {"releases": {**known, mod_id: {**dataclasses.asdict(release),
                                                        "fetched": round(time.time() if now is None else now, 3)}}})


def load_mod(mod_id: str, kind: type, hours: float, now: Optional[float] = None) -> Any:
    """The kept release (a ``kind``), or ``None`` when there is none or it is too old."""
    known = _read(MODS).get("releases")
    raw = known.get(mod_id) if isinstance(known, dict) else None
    if not isinstance(raw, dict) or not is_young(_number(raw.get("fetched")), hours, now):
        return None
    try:
        return _build(kind, raw)
    except (TypeError, ValueError):
        return None


# -- inventory, badges, own listings and booster packs --------------------------------------------
class Shelf:
    """The lists of the market and the inventory of one account."""

    def __init__(self, steam_id: Any, folder: Optional[Path] = None) -> None:
        self.steam_id, self.folder = str(steam_id), folder

    def _raw(self) -> dict:
        raw = _read(INVENTORY, self.folder)
        return raw if raw.get("steam_id") == self.steam_id else {}

    def lists(self, kinds: Mapping[str, type]) -> dict[str, tuple[list, float]]:
        """``{name: (rows, when Steam said so)}`` for every kept list."""
        parts = self._raw().get("lists")
        out = {}
        for name, kind in kinds.items():
            part = parts.get(name) if isinstance(parts, dict) else None
            if isinstance(part, dict):
                out[name] = (_all(kind, part.get("rows")), _number(part.get("fetched")))
        return out

    def put(self, now: Optional[float] = None, **lists: Iterable[Any]) -> bool:
        raw = self._raw()
        parts = dict(raw["lists"]) if isinstance(raw.get("lists"), dict) else {}
        stamp = round(time.time() if now is None else now, 3)
        for name, rows in lists.items():
            parts[name] = {"fetched": stamp, "rows": [_plain(r) for r in rows]}
        return _write(INVENTORY, {"steam_id": self.steam_id, "lists": parts}, self.folder)


def own_things(folder: Optional[Path] = None) -> list[str]:
    """v4.8.2: the market names (:func:`market.market_key`) of what the inventory read last can be sold."""
    from . import market
    parts = _read(INVENTORY, folder).get("lists")
    part = parts.get("items") if isinstance(parts, dict) else None
    items = _all(market.Item, part.get("rows")) if isinstance(part, dict) else []
    return sorted({i.market_key for i in items if i.marketable and i.hash_name})
