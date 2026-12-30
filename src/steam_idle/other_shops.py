"""Games from other shops (v3.5.6) – rules only, no window and no thread in here.

Epic, GOG, Amazon and Heroic keep a list of the games on the computer. This program reads these files and nothing else: no login, no
question to a shop, and nothing is ever written there. GOG Galaxy also knows the games of every account that is linked to it.

The names are compared with the Steam library and with the Steam wishlist. Names are all there is, so a game with "Ultimate Edition"
behind its name is only *probably* the same one, and somebody can say that a pair is wrong.
"""
from __future__ import annotations

import base64
import binascii
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import safe_store
from .ludusavi import norm_title

FILE = "other_shops.json"
VERSION = 1
FILE_MAX = 256 * 1024 * 1024                        # a launcher's file beyond that is not read
GAMES_MAX = 20_000
TOLD_MAX = 5_000

EPIC, GOG, AMAZON = "epic", "gog", "amazon"
OTHER = "other"
# the shops by their own names, which are the same in every language
SHOPS = {EPIC: "Epic Games", GOG: "GOG", AMAZON: "Amazon Games", "xbox": "Xbox", "ubisoft": "Ubisoft Connect", "ea": "EA app", "battlenet": "Battle.net",
         "humble": "Humble", "itch": "itch.io", "rockstar": "Rockstar", "psn": "PlayStation", OTHER: "?"}
# GOG Galaxy's name of a shop, in front of the "_" of every key
LINKED = {"gog": GOG, "epic": EPIC, "amazon": AMAZON, "xboxone": "xbox", "uplay": "ubisoft", "origin": "ea", "battlenet": "battlenet",
          "humble": "humble", "itch": "itch", "rockstar": "rockstar", "psn": "psn"}
LAUNCHERS = ("epic", "galaxy", "heroic", "amazon")
LAUNCHER_NAMES = {"epic": "Epic Games Launcher", "galaxy": "GOG Galaxy", "heroic": "Heroic", "amazon": "Amazon Games"}
OK, MISSING, BROKEN = STATES = ("ok", "missing", "broken")

NONE, DOUBLE, WISH, BOTH = TELL = ("none", "double", "wish", "both")
NAME, SHOP, HOURS = ORDERS = ("name", "shop", "hours")
ALL, STEAM, WISHED, ONLY, TWICE, HERE = SHOWN = ("all", "steam", "wish", "only", "twice", "here")

SWITCHES = {"shops_on": False, "shops_epic": True, "shops_galaxy": True, "shops_linked": True, "shops_heroic": True, "shops_amazon": True,
            "shops_loose": True, "shops_family": False, "shops_wishes": True, "shops_desktop": True, "shops_phone": True}
CHOICES = {"shops_tell": (TELL, NONE), "shops_order": (ORDERS, NAME)}
LIMITS = {"shops_hours": (24, 1, 336)}              # key: (default, least, most)


def options_from(source: Any) -> dict[str, Any]:
    """All ``shops_*`` settings, checked. ``source`` = Settings or a map."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (allowed, choice) in CHOICES.items():
        value = get(key, choice)
        out[key] = value if isinstance(value, str) and value in allowed else choice
    for key, (standard, low, high) in LIMITS.items():
        try:
            number = float(get(key, standard))
            out[key] = max(low, min(high, int(number))) if number == number else standard     # not NaN
        except (TypeError, ValueError, OverflowError):
            out[key] = standard
    out["shops_apart"] = parse_names(get("shops_apart", []))
    return out


def parse_names(value: Any) -> list[str]:
    """Names from a list or from one line with commas, each of them once."""
    parts = value.split(",") if isinstance(value, str) else value if isinstance(value, (list, tuple)) else ()
    out: dict[str, str] = {}
    for part in parts:
        name = " ".join(part.replace(",", " ").split())[:200] if isinstance(part, str) else ""
        if name:
            out.setdefault(norm_title(name), name)
    return list(out.values())


# -- what the launchers know ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Found:
    """One game of one shop."""
    shop: str
    name: str
    here: bool = False          # installed on this computer
    minutes: int = 0            # played, if the launcher says so
    via: str = ""               # the launcher that knows it


class Unreadable(Exception):
    """The launcher is there, but its file cannot be read just now. The text never holds a path. ``found``: what could be read all the same."""

    def __init__(self, text: str, found: Iterable[Found] = ()) -> None:
        super().__init__(text)
        self.found = list(found)


@dataclass(frozen=True)
class Places:
    """Where the launchers keep their files on this computer."""
    epic: tuple[Path, ...] = ()
    galaxy: tuple[Path, ...] = ()
    heroic: tuple[Path, ...] = ()
    amazon: tuple[Path, ...] = ()


def places(platform: Optional[str] = None, env: Optional[Mapping[str, str]] = None, home: Optional[Path] = None) -> Places:
    system, env, home = platform or sys.platform, os.environ if env is None else env, home or Path.home()
    if system.startswith("win"):
        shared, roaming, local = (Path(env.get(k) or d) for k, d in (
            ("PROGRAMDATA", r"C:\ProgramData"), ("APPDATA", str(home / "AppData/Roaming")), ("LOCALAPPDATA", str(home / "AppData/Local"))))
        return Places((shared / "Epic/EpicGamesLauncher/Data",), (shared / "GOG.com/Galaxy/storage/galaxy-2.0.db",), (roaming / "heroic",),
                      (local / "Amazon Games/Data/Games/Sql",))
    if system == "darwin":
        support = home / "Library/Application Support"
        return Places((support / "Epic/EpicGamesLauncher/Data",), (Path("/Users/Shared/GOG.com/Galaxy/Storage/galaxy-2.0.db"),), (support / "heroic",))
    config = Path(env.get("XDG_CONFIG_HOME") or home / ".config")
    return Places(heroic=tuple(dict.fromkeys((config / "heroic", home / ".config/heroic", home / ".var/app/com.heroicgameslauncher.hgl/config/heroic"))))


def _bytes(path: Path) -> bytes:
    """The whole file. Raises FileNotFoundError when there is none, :class:`Unreadable` for everything else."""
    try:
        if path.stat().st_size > FILE_MAX:
            raise Unreadable("too large")
        return path.read_bytes()
    except (FileNotFoundError, NotADirectoryError):
        raise FileNotFoundError from None
    except OSError as exc:
        raise Unreadable(exc.__class__.__name__) from None


def _json(raw: bytes) -> Any:
    try:
        return json.loads(raw.decode("utf-8-sig"))
    except (ValueError, RecursionError) as exc:
        raise Unreadable(exc.__class__.__name__) from None


def _there(path: Path) -> bool:
    try:
        return path.exists()
    except OSError as exc:          # a folder that nobody may look into: not gone, so what is known of it stays
        raise Unreadable(exc.__class__.__name__) from None


def _name(value: Any) -> str:
    return " ".join(value.split())[:200] if isinstance(value, str) else ""


def _whole(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def _maps(value: Any) -> list[Mapping[str, Any]]:
    return [x for x in value if isinstance(x, Mapping)] if isinstance(value, list) else []


def read_epic(folder: Path) -> Optional[list[Found]]:
    """The installed games (``Manifests/*.item``) and the rest of the library (``Catalog/catcache.bin``). ``None`` = no Epic launcher."""
    if not _there(folder):
        return None
    out: dict[str, Found] = {}
    broken = 0
    try:
        items = sorted((folder / "Manifests").glob("*.item"))
    except OSError as exc:
        raise Unreadable(exc.__class__.__name__) from None
    for path in items:
        try:
            item = _json(_bytes(path))
        except (FileNotFoundError, Unreadable):
            broken += 1                 # one broken file is no reason to leave the others out
            continue
        if not isinstance(item, Mapping):
            continue
        app, name, kinds = item.get("AppName"), _name(item.get("DisplayName")), item.get("AppCategories")
        main = item.get("MainGameAppName")
        if not name or not isinstance(app, str) or isinstance(main, str) and main and main != app \
                or isinstance(kinds, list) and kinds and "games" not in kinds:
            continue                    # an add-on, or a tool such as the Unreal Engine
        out[app] = Found(EPIC, name, item.get("bIsIncompleteInstall") is not True, via="epic")
    try:
        raw = _bytes(folder / "Catalog/catcache.bin")
        rows = _json(base64.b64decode(raw, validate=False))
    except FileNotFoundError:
        rows = None                     # never signed in, or an old launcher
    except (binascii.Error, ValueError, Unreadable):
        raise Unreadable("catalogue", out.values()) from None       # the installed games are known all the same
    for row in _maps(rows):
        paths = {p for c in _maps(row.get("categories")) if isinstance(p := c.get("path"), str)}
        name, apps = _name(row.get("title")), [a for r in _maps(row.get("releaseInfo")) if isinstance(a := r.get("appId"), str)]
        if not name or "games" not in paths or any(p.split("/")[0] in ("addons", "digitalextras") for p in paths) or row.get("mainGameItem"):
            continue
        if not any(a in out for a in apps):
            out[apps[0] if apps else "=" + name] = Found(EPIC, name, via="epic")
    if broken and rows is None:         # the catalogue would have named that game as well
        raise Unreadable("manifests", out.values())
    return list(out.values())


def _copied(path: Path, read: Callable[[sqlite3.Connection], list[Found]]) -> list[Found]:
    """Reads a copy of the database: the launcher may be writing to its own, and nothing is to be touched there."""
    with tempfile.TemporaryDirectory(prefix="sia-shops-", ignore_cleanup_errors=True) as folder:
        copy = Path(folder) / "copy.db"
        try:
            if path.stat().st_size > FILE_MAX:
                raise Unreadable("too large")
            shutil.copyfile(path, copy)
            log = path.with_name(path.name + "-wal")
            if _there(log):             # what is not in the main file yet
                shutil.copyfile(log, copy.with_name(copy.name + "-wal"))
        except OSError as exc:
            raise Unreadable(exc.__class__.__name__) from None
        con: Optional[sqlite3.Connection] = None
        try:
            con = sqlite3.connect(copy)
            con.text_factory = lambda b: b.decode("utf-8", "replace")
            return read(con)
        except sqlite3.Error as exc:
            raise Unreadable(exc.__class__.__name__) from None
        finally:
            if con is not None:
                con.close()             # Windows cannot delete the copy before that


def _columns(con: sqlite3.Connection, table: str) -> set[str]:
    return {str(row[1]) for row in con.execute(f'PRAGMA table_info("{table}")')}


def _titled(value: Any, key: str) -> Any:
    try:
        found = json.loads(value)
    except (TypeError, ValueError, RecursionError):
        return None
    return found.get(key) if isinstance(found, Mapping) else None


def read_galaxy(path: Path, linked: bool = True) -> Optional[list[Found]]:
    """GOG's games and, with ``linked``, those of the other accounts in Galaxy. Steam's own are left out: they are in the library anyway."""
    if not _there(path):
        return None

    def read(con: sqlite3.Connection) -> list[Found]:
        keys = [k for (k,) in con.execute("SELECT DISTINCT releaseKey FROM LibraryReleases") if isinstance(k, str)]
        names: dict[str, dict[str, str]] = {}
        extras: set[str] = set()
        for key, kind, value in con.execute("SELECT p.releaseKey, t.type, p.value FROM GamePieces p JOIN GamePieceTypes t ON t.id = p.gamePieceTypeId "
                                            "WHERE t.type IN ('title', 'originalTitle', 'dlcs')"):
            if kind == "dlcs":
                more = _titled(value, "dlcs")
                extras.update(x for x in more if isinstance(x, str)) if isinstance(more, list) else None
            elif name := _name(_titled(value, "title")):
                names.setdefault(key, {})[kind] = name
        if {"releaseKey", "isDlc"} <= _columns(con, "ReleaseProperties"):
            extras.update(k for (k,) in con.execute("SELECT releaseKey FROM ReleaseProperties WHERE isDlc = 1"))
        if {"releaseKey", "isHidden"} <= _columns(con, "UserReleaseProperties"):        # hidden there, so not wanted here either
            extras.update(k for (k,) in con.execute("SELECT releaseKey FROM UserReleaseProperties WHERE isHidden = 1"))
        here = {f"gog_{p}" for (p,) in con.execute("SELECT productId FROM InstalledBaseProducts")} if "productId" in _columns(con, "InstalledBaseProducts") else set()
        played = {k: _whole(m) for k, m in con.execute("SELECT releaseKey, MAX(minutesInGame) FROM GameTimes GROUP BY releaseKey")} \
            if {"releaseKey", "minutesInGame"} <= _columns(con, "GameTimes") else {}
        out = []
        for key in keys:
            shop = LINKED.get(key.partition("_")[0], "")
            name = names.get(key, {})
            if shop and name and key not in extras and (linked or shop == GOG):     # the name the shop gave it, not one somebody typed in
                out.append(Found(shop, name.get("originalTitle") or name["title"], key in here, played.get(key, 0), "galaxy"))
        return out

    return _copied(path, read)


HEROIC = ((EPIC, ("store_cache/legendary_library.json",)), (GOG, ("store_cache/gog_library.json", "gog_store/library.json")),
          (AMAZON, ("store_cache/nile_library.json",)))
HEROIC_SETUP = frozenset({"gog-redist"})            # not a game, only what other games need


def read_heroic(folder: Path) -> Optional[list[Found]]:
    """The libraries Heroic keeps for Epic, GOG and Amazon."""
    if not _there(folder):
        return None
    out: list[Found] = []
    broken = lost = False

    def load(name: str) -> Any:
        nonlocal broken
        try:
            return _json(_bytes(folder / name))
        except FileNotFoundError:
            return None
        except Unreadable:
            broken = True
            return None

    times = load("store/timestamp.json")
    marks = load("gog_store/installed.json")
    here = {str(x.get("appName")) for x in _maps(marks.get("installed"))} if isinstance(marks, Mapping) else set()
    for shop, files in HEROIC:
        broken = False              # without the two files above only the hours are missing, or what is installed
        doc = next((d for d in map(load, files) if isinstance(d, Mapping)), None)
        lost, doc = lost or broken and doc is None, doc or {}
        rows = _maps(doc.get("library")) or _maps(doc.get("games"))
        for row in rows:
            app, name, install = str(row.get("app_name") or ""), _name(row.get("title")), row.get("install")
            if not name or app in HEROIC_SETUP or isinstance(install, Mapping) and install.get("is_dlc") is True:
                continue
            time = times.get(app) if isinstance(times, Mapping) else None
            out.append(Found(shop, name, row.get("is_installed") is True or shop == GOG and app in here,
                             _whole(time.get("totalPlayed")) if isinstance(time, Mapping) else 0, "heroic"))
    if lost:
        raise Unreadable("library", out)
    return out


def read_amazon(folder: Path) -> Optional[list[Found]]:
    """Amazon's launcher: what belongs to the account, and what is installed."""
    out: dict[str, Found] = {}
    seen = broken = False
    for file in ("GameProductInfo.sqlite", "GameInstallInfo.sqlite"):
        path = folder / file
        if not _there(path):
            continue
        seen = True

        def read(con: sqlite3.Connection) -> list[Found]:
            columns = _columns(con, "DbSet")
            if "ProductTitle" not in columns:
                return []
            there = "Installed" if "Installed" in columns else "0"
            return [Found(AMAZON, name, bool(got), via="amazon") for title, got in con.execute(f"SELECT ProductTitle, {there} FROM DbSet") if (name := _name(title))]

        try:
            for g in _copied(path, read):
                old = out.get(norm_title(g.name))
                out[norm_title(g.name)] = replace(g, here=g.here or old is not None and old.here)
        except Unreadable:
            broken = True
    if broken:
        raise Unreadable("database", out.values())
    return list(out.values()) if seen else None


def look(o: Mapping[str, Any], where: Places, stopped: Callable[[], bool] = lambda: False) -> Optional[dict[str, tuple[str, list[Found]]]]:
    """launcher -> how it went and what it knows, only for those that are switched on. ``None`` = stopped."""
    readers: dict[str, tuple[Iterable[Path], Callable[[Path], Optional[list[Found]]]]] = {
        "epic": (where.epic, read_epic), "galaxy": (where.galaxy, lambda p: read_galaxy(p, o["shops_linked"])),
        "heroic": (where.heroic, read_heroic), "amazon": (where.amazon, read_amazon)}
    out: dict[str, tuple[str, list[Found]]] = {}
    for launcher, (paths, read) in readers.items():
        if not o["shops_" + launcher]:
            continue
        state, games = MISSING, []
        for path in paths:
            if stopped():
                return None
            try:
                found = read(path)
            except Unreadable as exc:
                state = BROKEN
                games += exc.found
                continue
            if found is not None:
                state = OK if state == MISSING else state
                games += found
        out[launcher] = (state, games[:GAMES_MAX])
    return out


# -- what is remembered --------------------------------------------------------------------------------
def _joined(new: Iterable[Found], old: Iterable[Found]) -> list[Found]:
    """What could be read now, and behind it what was known and could not be read again."""
    out = {(g.shop, norm_title(g.name)): g for g in new}
    for g in old:
        out.setdefault((g.shop, norm_title(g.name)), g)
    return list(out.values())


@dataclass
class Book:
    """What the launchers of this computer said last, whoever is signed in to Steam, and what each Steam account was told."""
    at: float = 0.0
    states: dict[str, str] = field(default_factory=dict)            # launcher -> ok, missing, broken
    games: dict[str, list[Found]] = field(default_factory=dict)     # launcher -> its games
    told: dict[str, set[str]] = field(default_factory=dict)         # account -> what is no news any more

    def learn(self, found: Mapping[str, tuple[str, list[Found]]], now: float) -> set[str]:
        """A launcher that cannot be read just now keeps its games, one that is gone does not. Returns the names (``Row.key``) that only
        came with a launcher that was not read before: its whole library is no news."""
        before, old = self.games, self.states
        self.games = {k: _joined(games, before.get(k, ())) if state == BROKEN else games for k, (state, games) in found.items()}
        self.states = {k: state for k, (state, _games) in found.items()}
        self.at = now
        fresh = {k for k in self.games if old.get(k) != OK and not before.get(k)}
        known = {norm_title(g.name) for k, games in self.games.items() if k not in fresh for g in games}
        return {norm_title(g.name) for k in fresh for g in self.games[k]} - known

    def news(self, account: str, rows: Iterable[Row], tell: str, known: Collection[str] = (DOUBLE, WISH), quiet: Collection[str] = ()) -> list[Row]:
        """Rows with a match nobody has been told about. ``known``: what could be compared at all; the first time only takes notes.
        A row counts as told whatever ``tell`` is, so switching the messages on does not bring up everything that is old. ``quiet``: keys only to be noted."""
        told = self.told.setdefault(account, set())
        first = {kind for kind in known if kind not in told}
        told.update(known)
        out = []
        for r in rows:
            for kind, there in ((DOUBLE, r.appid), (WISH, r.wish)):
                key = f"{kind}:{there}:{r.key}"
                if there and kind in known and key not in told:
                    if len(told) >= TOLD_MAX:
                        return out              # better silent than the same message for ever
                    told.add(key)
                    if kind not in first and tell in (kind, BOTH) and r.key not in quiet:
                        out.append(r)
        return out


# -- comparing -----------------------------------------------------------------------------------------
_EDITION = re.compile(r"[\s:,–—-]*[(\[]?\b(?:(?:the|digital|standard|deluxe|ultimate|gold|premium|complete|definitive|special|legendary|anniversary|game of the year|goty|"
                      r"collector'?s|super|full|\d+(?:st|nd|rd|th))\s+)+edition\b[)\]]?\s*$|[\s:,–—-]*[(\[]?\b(?:goty|game of the year|director'?s cut)\b[)\]]?\s*$", re.I)


def bare(name: str) -> str:
    """The name without the edition behind it. A remaster is another game and keeps its name."""
    short = _EDITION.sub("", re.sub(r"[™®©]", "", name).replace("’", "'"))
    return short if short.strip() else name


class Names:
    """Finds a Steam game by the name another shop gives it."""

    def __init__(self, games: Iterable[tuple[int, str]], loose: bool) -> None:
        self.full: dict[str, int] = {}
        self.short: dict[str, int] = {}
        self.loose = loose
        for appid, name in games:
            if key := norm_title(name):
                self.full.setdefault(key, appid)
                if loose:
                    self.short.setdefault(norm_title(bare(name)), appid)

    def find(self, name: str) -> tuple[int, bool]:
        """AppID and whether the names are the same letter for letter; 0 = nothing."""
        if appid := self.full.get(norm_title(name)):
            return appid, True
        return (self.short.get(norm_title(bare(name)), 0) if self.loose else 0), False


@dataclass(frozen=True)
class Row:
    """One game of the other shops."""
    name: str
    shops: tuple[str, ...]      # all the shops that have it
    here: bool = False
    minutes: int = 0
    appid: int = 0              # the same game in the Steam library
    wish: int = 0               # … or on the Steam wishlist
    sure: bool = True           # the names are the same; otherwise only without the edition

    @property
    def key(self) -> str:
        return norm_title(self.name)


def rows_of(book: Book, o: Mapping[str, Any], own: Iterable[tuple[int, str]], wished: Iterable[tuple[int, str]]) -> tuple[Row, ...]:
    """Every game once, however many launchers and shops know it."""
    library, wishes = Names(own, o["shops_loose"]), Names(wished if o["shops_wishes"] else (), o["shops_loose"])
    apart = {norm_title(n) for n in o["shops_apart"]}
    out: dict[str, Row] = {}
    for launcher in LAUNCHERS:
        for g in book.games.get(launcher, ()) if o["shops_" + launcher] else ():
            if launcher == "galaxy" and not o["shops_linked"] and g.shop != GOG:
                continue
            key = norm_title(g.name)
            if (old := out.get(key)) is not None:
                out[key] = replace(old, shops=old.shops if g.shop in old.shops else (*old.shops, g.shop), here=old.here or g.here, minutes=max(old.minutes, g.minutes))
                continue
            appid, sure = library.find(g.name) if key not in apart else (0, True)
            wish = 0
            if not appid and key not in apart:          # what is in the library is no wish any more
                wish, sure = wishes.find(g.name)
            out[key] = Row(g.name, (g.shop,), g.here, g.minutes, appid, wish, sure or not (appid or wish))
    order: Callable[[Row], Any] = {NAME: lambda r: r.name.casefold(), HOURS: lambda r: (-r.minutes, r.name.casefold()),
                                   SHOP: lambda r: (SHOPS[r.shops[0]].casefold(), r.name.casefold())}[o["shops_order"]]
    return tuple(sorted(out.values(), key=order))


def fits(row: Row, show: str) -> bool:
    return {ALL: True, STEAM: bool(row.appid), WISHED: bool(row.wish), ONLY: not row.appid, TWICE: len(row.shops) > 1, HERE: row.here}[show]


def without(rows: Iterable[Row], hidden: Collection[int]) -> tuple[Row, ...]:
    """A game that is hidden on Steam is not shown under its other name either."""
    return tuple(r for r in rows if r.appid not in hidden and r.wish not in hidden) if hidden else tuple(rows)


# -- the file ------------------------------------------------------------------------------------------
def book_from(raw: Any) -> Book:
    if not isinstance(raw, Mapping):
        return Book()
    states, games, told = (raw.get(k) if isinstance(raw.get(k), Mapping) else {} for k in ("states", "games", "told"))
    out = Book(float(_whole(raw.get("at"))), {k: v for k, v in states.items() if k in LAUNCHERS and v in STATES})
    for launcher, rows in games.items():
        if launcher in LAUNCHERS and isinstance(rows, list):
            out.games[launcher] = [Found(r[0], name, r[2] is True or r[2] == 1, _whole(r[3]), launcher) for r in rows[:GAMES_MAX]
                                   if isinstance(r, list) and len(r) >= 4 and isinstance(r[0], str) and r[0] in SHOPS and (name := _name(r[1]))]
    out.told = {str(a): {x for x in keys if isinstance(x, str)} for a, keys in told.items() if isinstance(keys, list)}
    return out


def book_to(book: Book) -> dict[str, Any]:
    return {"version": VERSION, "at": int(book.at), "states": dict(book.states),
            "games": {k: [[g.shop, g.name, int(g.here), g.minutes] for g in rows] for k, rows in book.games.items()},
            "told": {a: sorted(keys) for a, keys in book.told.items()}}


def load(path: Path) -> Book:
    return book_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, book: Book) -> None:
    safe_store.atomic_write_json(path, book_to(book))


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: the later look counts, and what either side has told is no news."""
    a, b = book_from(theirs), book_from(ours)
    out, other = (b, a) if b.at > a.at or b.at == a.at and newer else (a, b)
    for account, keys in other.told.items():
        out.told.setdefault(account, set()).update(keys)
    return book_to(out)
