"""Savegames of games that are not from Steam (v4.9.3).

Three ways lead to such a game:

* **Shortcuts**: games added to Steam by hand ("Add a non-Steam game"), from ``userdata/<account>/config/shortcuts.vdf``.
* **Game folders** the person names: every folder in them that the Ludusavi database knows by its name.
* **Own games**: a name with save folders or files the person picked, for everything no database knows.

A game gets the number :func:`ludusavi.own_id` of its name, so shortcut, folder and own entry of the same
game become one row, and a backup finds its game on another PC. The database supplies the save places; they
are searched like those of a Steam game, with the install folder that the shortcut or the person names.
"""
from __future__ import annotations

import os
import re
import struct
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import ludusavi, reg_saves

MATCH_NAME, MATCH_FOLDER = "name", "folder"
MATCHES = (MATCH_FOLDER, MATCH_NAME)        # by name, else by folder (recommended) | only by name
MAX_OWN = 500


# -- options -------------------------------------------------------------------------------------------

@dataclass
class OwnGame:
    name: str
    paths: list[str] = field(default_factory=list)      # save folders and files
    folder: str = ""                                    # where the game is installed (<base> of the database)
    title: str = ""                                     # its name in the database, "" = the same
    database: bool = True                               # also look into the database

    def as_dict(self) -> dict:
        return {"name": self.name, "paths": list(self.paths), "folder": self.folder, "title": self.title,
                "database": self.database}


def normalize_own(value: Any) -> list[dict]:
    """The own games of the settings, always valid, one per name."""
    out: dict[int, dict] = {}
    for raw in value if isinstance(value, (list, tuple)) else ():
        if not isinstance(raw, dict) or not str(raw.get("name") or "").strip():
            continue
        name = str(raw["name"]).strip()[:200]
        game = OwnGame(name, ludusavi.normalize_roots(raw.get("paths")), str(raw.get("folder") or "").strip(),
                       str(raw.get("title") or "").strip(), bool(raw.get("database", True)))
        out.setdefault(ludusavi.own_id(name), game.as_dict())
    return list(out.values())[:MAX_OWN]


def normalize_match(value: Any) -> str:
    return value if value in MATCHES else MATCH_FOLDER


@dataclass
class Options:
    enabled: bool = True
    shortcuts: bool = True          # games added to Steam by hand
    hidden: bool = True             # also those hidden in Steam
    unknown: bool = True            # list shortcuts without a known save place too
    match: str = MATCH_FOLDER
    steam_places: bool = False      # also places the database lists for the Steam version only
    folders: tuple[str, ...] = ()
    own: tuple[OwnGame, ...] = ()


def options_from(settings: Any) -> Options:
    g = lambda name, default: getattr(settings, f"savegame_{name}", default)  # noqa: E731
    return Options(bool(g("nonsteam", True)), bool(g("nonsteam_shortcuts", True)), bool(g("nonsteam_hidden", True)),
                   bool(g("nonsteam_unknown", True)), normalize_match(g("nonsteam_match", MATCH_FOLDER)),
                   bool(g("nonsteam_steam_places", False)),
                   tuple(ludusavi.normalize_roots(g("nonsteam_folders", ()))),
                   tuple(OwnGame(**d) for d in normalize_own(g("own_games", ()))))


# -- Steam's list of shortcuts ------------------------------------------------------------------------------

@dataclass
class Shortcut:
    name: str
    exe: str = ""
    start_dir: str = ""
    hidden: bool = False


def _binary_vdf(raw: bytes) -> dict:
    """Steam's binary key/value format. Keys in small letters, because Steam changed their case over time."""
    pos = 0

    def text() -> str:
        nonlocal pos
        end = raw.index(b"\0", pos)
        value = raw[pos:end].decode("utf-8", "replace")
        pos = end + 1
        return value

    def block(depth: int) -> dict:
        nonlocal pos
        out: dict = {}
        if depth > 16:
            raise ValueError("nested too deep")
        while pos < len(raw):
            kind = raw[pos]
            pos += 1
            if kind == 8:
                return out
            key = text().lower()
            if kind == 0:
                out[key] = block(depth + 1)
            elif kind == 1:
                out[key] = text()
            elif kind in (2, 3, 4, 6, 7, 10):
                size = 8 if kind in (7, 10) else 4
                out[key] = struct.unpack_from("<q" if size == 8 else "<i", raw, pos)[0]
                pos += size
            else:
                raise ValueError(f"unknown type {kind}")
        if depth:
            raise ValueError("cut off")
        return out

    try:
        return block(0)
    except (struct.error, IndexError) as exc:
        raise ValueError(str(exc)) from exc


def parse_shortcuts(raw: bytes) -> list[Shortcut]:
    """Raises ``ValueError`` when the file is not a list of shortcuts."""
    entries = _binary_vdf(raw).get("shortcuts")
    if not isinstance(entries, dict):
        raise ValueError("no shortcuts")
    out = []
    for e in entries.values():
        name = str(e.get("appname") or "").strip() if isinstance(e, dict) else ""
        if name:
            out.append(Shortcut(name, str(e.get("exe") or ""), str(e.get("startdir") or ""), bool(e.get("ishidden"))))
    return out


def _program(command: str) -> str:
    """``"C:\\Games\\X\\x.exe" -window`` -> the path of the program."""
    command = command.strip()
    m = re.match(r'"([^"]+)"', command)
    return m[1] if m else command


# -- which games ------------------------------------------------------------------------------------------------

@dataclass
class Game:
    appid: int
    name: str
    folders: list[str] = field(default_factory=list)        # possible install folders, the best first
    paths: list[str] = field(default_factory=list)          # picked by the person
    title: str = ""
    database: bool = True
    shown: bool = True                                      # list it even if no save place is known


# folder names that say nothing about the game in them
_COMMON = {ludusavi.norm_title(n) for n in (
    "Program Files", "Program Files (x86)", "Programs", "Games", "Spiele", "GOG Games", "Epic Games", "XboxGames", "Steam",
    "SteamLibrary", "steamapps", "common", "Users", "Windows", "System32", "Desktop", "Downloads", "Documents", "Binaries",
    "Win64", "Win32", "Release", "Launcher", "Game", "opt", "home")}


def _parts_up(folder: str) -> Iterable[Path]:
    """The folder and the ones above it, never a whole drive."""
    path = Path(folder)
    for p in (path, *path.parents):
        if p != p.parent:
            yield p


def collect(opts: Options, steam: Optional[Path], accounts: Iterable[int] = (),
            problem: Callable[[str], None] = lambda _text: None) -> dict[int, Game]:
    """Every game that is not from Steam: own games, shortcuts, then the folders."""
    games: dict[int, Game] = {}
    if not opts.enabled:
        return games
    for own in opts.own:
        appid = ludusavi.own_id(own.name)
        games[appid] = Game(appid, own.name, [own.folder] if own.folder else [], list(own.paths), own.title,
                            own.database)
    for account in accounts if opts.shortcuts and steam is not None else ():
        path = steam / "userdata" / str(account) / "config" / "shortcuts.vdf"
        try:
            found = parse_shortcuts(path.read_bytes()) if path.is_file() else []
        except (OSError, ValueError) as exc:
            problem(f"{path}: {exc}")
            continue
        programs = Counter(_program(s.exe).casefold() for s in found)
        for s in found:
            if s.hidden and not opts.hidden:
                continue
            appid = ludusavi.own_id(s.name)
            game = games.setdefault(appid, Game(appid, s.name, shown=opts.unknown))
            program = _program(s.exe)
            if programs[program.casefold()] > 1:
                continue            # an emulator or launcher behind several games: its folder is not the game's
            for folder in (os.path.dirname(program), s.start_dir.strip().strip('"')):
                if folder and os.path.isabs(folder) and folder not in game.folders:
                    game.folders.append(folder)
    for root in opts.folders:
        try:
            inside = sorted(p for p in Path(root).iterdir() if p.is_dir())
        except OSError as exc:
            problem(f"{root}: {exc}")
            continue
        for folder in inside:
            appid = ludusavi.own_id(folder.name)
            game = games.setdefault(appid, Game(appid, folder.name, shown=False))
            if str(folder) not in game.folders:
                game.folders.append(str(folder))
    return games


def entry_of(game: Game, manifest: Any, opts: Options) -> Optional[dict]:
    """What the database knows about the game."""
    if not game.database:
        return None
    names = [p.name for f in game.folders for p in list(_parts_up(f))[:4]
             if ludusavi.norm_title(p.name) not in _COMMON] if opts.match == MATCH_FOLDER else []
    return manifest.by_title(game.title or game.name, folders=names)


def bases_of(game: Game, entry: Optional[dict], ctx: ludusavi.Context) -> list[str]:
    """The install folder: the one with the name the database expects, else where the program lies."""
    wanted = {ludusavi.norm_title(n) for n in [game.name, (entry or {}).get("name") or "", *((entry or {}).get("dirs") or [])]}
    out: list[str] = []
    for folder in game.folders:
        best = next((p for p in _parts_up(folder) if ludusavi.norm_title(p.name) in wanted), Path(folder))
        if best.is_dir() and not ludusavi.too_broad(str(best), ctx) and str(best) not in out:
            out.append(str(best))
    return out


def context() -> ludusavi.Context:
    ctx = ludusavi.system_context()
    for name in ("ProgramFiles", "ProgramFiles(x86)"):      # only so that nobody backs up all of it
        if os.environ.get(name):
            ctx.values[f"<{name}>"] = os.environ[name]
    for name in ("Desktop", "Downloads"):
        ctx.values[f"<{name}>"] = os.path.join(ctx.home, name)
    ctx.store_user_ids = []         # ids of other shops are unknown: any folder at that place counts
    return ctx


def _shop(opts: Options) -> Optional[bool]:
    return None if opts.steam_places else False


def rules_of(game: Game, manifest: Any, lud: ludusavi.Options, opts: Options) -> list[reg_saves.Rule]:
    """The registry keys the database gives to this game."""
    return ludusavi.registry_rules(game.appid, entry_of(game, manifest, opts), context(), lud, _shop(opts))


def find(games: Iterable[Game], manifest: Any, lud: ludusavi.Options, opts: Options, *,
         skip: Iterable[str] = (), problem: Callable[[str], None] = lambda _text: None) -> list[ludusavi.Found]:
    """The saves of these games. The places a person picked count without the database, too."""
    ctx, skip, out = context(), list(skip), []
    reg = reg_saves.registry() if lud.registry else None
    for game in games:
        entry = entry_of(game, manifest, opts) if lud.enabled else None
        bases = bases_of(game, entry, ctx)
        found = ludusavi.Found(game.appid, game.name)
        for text in game.paths:
            path = os.path.normpath(os.path.expanduser(text))
            if not os.path.isabs(path) or ludusavi.too_broad(path, ctx):
                problem(f"{game.name}: {text}")
                continue
            files, size = ludusavi.count_files(Path(path))
            if files:
                found.locations.append(ludusavi.Location(path, ludusavi.to_portable(path, ctx, bases),
                                                         "dir" if os.path.isdir(path) else "file", files, size))
        if entry is not None:
            more = ludusavi.locate(game.appid, entry, ctx, lud, bases=bases, steam=_shop(opts), registry=reg,
                                   skip=[*skip, *(loc.path for loc in found.locations)])
            found.locations = ludusavi.outermost([*found.locations, *more.locations])
            found.registry = more.registry
        if found.locations or found.registry:
            out.append(found)
    return out
