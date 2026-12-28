"""Copies new Steam screenshots into a folder of the person's choice, one folder per game (v3.3.8) – the rules, no window in here.

Steam hides its screenshots in a folder with numbers for names. This module gives every new one a readable name and puts a
copy where the person wants it, for example into a folder that a cloud service keeps in step. It only ever reads what
belongs to Steam, and it never deletes or replaces a file at the target.

:class:`Book` remembers what was copied. A copy that somebody throws away or renames is therefore not made again, and one that
is already there (from another PC, or because the book was lost) is recognised by its content instead of being copied twice.
"""
from __future__ import annotations

import errno
import filecmp
import os
import shutil
import stat
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import media_library as ml, safe_store

ALL, ONLY, EXCEPT = SCOPES = ("all", "only", "except")
TROUBLE, EVERY, NONE = TELL = ("trouble", "all", "none")
GAME, GAME_YEAR, YEAR_GAME, MONTH, FLAT = LAYOUTS = ("game", "game_year", "year_game", "month", "flat")
CHOICES = {"ssg_scope": (SCOPES, ALL), "ssg_tell": (TELL, TROUBLE), "ssg_layout": (LAYOUTS, GAME)}
SWITCHES = {"ssg_on": False, "ssg_play": True, "ssg_start": True, "ssg_past": True, "ssg_readable": True, "ssg_hidden": False,
            "ssg_accounts": False, "ssg_desktop": True, "ssg_phone": True}
# key: (default, least, most)
LIMITS = {"ssg_wait": (10, 5, 600), "ssg_every": (60, 0, 1440), "ssg_free_mb": (1000, 0, 1_000_000)}
FILE_NAME = "shot_guard.json"
FOLDER = "Steam-Screenshots"
PART = ".sia-part"
MB = 1024 * 1024
FRESH = 3.0             # a file changed this recently may still be written by Steam
GIVE_UP = 3             # so many failures in a row: the rest of this game waits; so many games: the drive is gone, not the pictures
STALE = 86400.0         # an unfinished copy this old was left behind by a crash
NO_ROOM = {errno.ENOSPC, getattr(errno, "EDQUOT", errno.ENOSPC)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``ssg_*`` settings, checked. ``source`` = Settings or a dict."""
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
    games = get("ssg_games", [])
    out["ssg_games"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    folder = get("ssg_dir", "")
    out["ssg_dir"] = folder.strip() if isinstance(folder, str) else ""
    return out


def pictures_folder() -> Path:
    """The folder for pictures of this person; Windows may have moved it to another drive or into OneDrive."""
    if sys.platform == "win32":
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as key:
                found = os.path.expandvars(str(winreg.QueryValueEx(key, "My Pictures")[0]))
            if os.path.isabs(found):
                return Path(found)
        except (ImportError, OSError):
            pass
    return Path.home() / "Pictures"


def target(o: dict[str, Any]) -> Path:
    """Where the copies go. A name without a drive is a folder below the pictures, not one below wherever the program was started."""
    if not o["ssg_dir"]:
        return pictures_folder() / FOLDER
    folder = Path(o["ssg_dir"])
    try:
        folder = folder.expanduser()
    except RuntimeError:        # "~somebody" nobody knows
        pass
    return folder if folder.is_absolute() else pictures_folder() / folder.relative_to(folder.anchor)


def within(folder: Path, other: Path) -> bool:
    """Is ``folder`` the same as ``other`` or below it? Asks the drive as well: on a Mac "steam" and "Steam" are one folder."""
    try:
        real = Path(os.path.realpath(folder))
        if real.is_relative_to(os.path.realpath(other)):
            return True
    except (OSError, ValueError):
        return False
    for place in (real, *real.parents):
        try:
            if os.path.samefile(place, other):
                return True
        except (OSError, ValueError):
            pass                # not there yet
    return False


def key_of(shot: ml.Shot) -> str:
    return f"{shot.account}/{shot.game}/{shot.path.name}"


# -- what was copied ------------------------------------------------------------------------------------------
@dataclass
class Book:
    """``files``: picture in Steam -> its copy below ``root``. ``folders``: game -> the name its folder got."""
    root: str = ""
    since: float = 0.0          # when the function was first switched on
    files: dict[str, str] = field(default_factory=dict)
    folders: dict[str, str] = field(default_factory=dict)

    def use(self, root: Path) -> None:
        """Another folder starts empty; what already lies in it is recognised."""
        if self.root != str(root):
            self.root, self.files, self.folders = str(root), {}, {}

    def forget_missing(self, here: Iterable[str]) -> int:
        """Copies that are no longer there may be made again, if Steam still has the picture (``here``). How many?"""
        gone = [k for k in here if k in self.files and not os.path.lexists(os.path.join(self.root, *self.files[k].split("/")))]
        for key in gone:
            del self.files[key]
        return len(gone)

    def folder(self, game: str, name: str) -> str:
        """Stays the same even if Steam renames the game; two games with one name get two folders."""
        known = self.folders.get(game)
        if known is not None and (known not in (game, ml.safe_name(f"App {game}")) or name in (game, f"App {game}")):
            return known
        title = ml.safe_name(name, game)
        if title.casefold() in {f.casefold() for g, f in self.folders.items() if g != game}:
            title = f"{title} ({game})"
        self.folders[game] = title
        return title


def book_from(data: Any) -> Book:
    data = data if isinstance(data, dict) else {}

    def texts(name: str) -> dict[str, str]:
        rows = data.get(name)
        return {k: v for k, v in rows.items() if isinstance(v, str) and v} if isinstance(rows, dict) else {}

    since, root = data.get("since"), data.get("root")
    return Book(root if isinstance(root, str) else "", float(since) if isinstance(since, (int, float)) and not isinstance(since, bool) else 0.0,
                texts("files"), texts("folders"))


def book_to(book: Book) -> dict[str, Any]:
    return {"version": 1, "root": book.root, "since": book.since, "folders": book.folders, "files": book.files}


def load(path: Path) -> Book:
    return book_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, book: Book) -> None:
    safe_store.atomic_write_json(path, book_to(book))


def merge(ours: Any, theirs: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one (:mod:`folder_merge`)."""
    a, b = book_from(ours), book_from(theirs)
    if a.root != b.root:
        return book_to(b if (newer and b.root) or not a.root else a)
    first, last = (a, b) if newer else (b, a)
    return book_to(Book(a.root, min(filter(None, (a.since, b.since)), default=0.0), {**first.files, **last.files}, {**first.folders, **last.folders}))


# -- which ones and where to --------------------------------------------------------------------------------------
def wanted(o: dict[str, Any], game: str) -> bool:
    """Are the pictures of this game copied?"""
    return o["ssg_scope"] == ALL or (int(game) in o["ssg_games"]) == (o["ssg_scope"] == ONLY)


def todo(shots: Iterable[ml.Shot], book: Book, o: dict[str, Any], hidden: Iterable[int], now: float) -> tuple[list[ml.Shot], int]:
    """What is to be copied, the oldest first, and how many are too fresh and have to wait a moment."""
    left_out = set() if o["ssg_hidden"] else set(map(str, hidden))
    out, fresh = [], 0
    for shot in shots:
        if key_of(shot) in book.files or shot.game in left_out or not wanted(o, shot.game) or (not o["ssg_past"] and shot.taken < book.since):
            continue
        try:
            age = now - shot.path.stat().st_mtime
        except OSError:
            continue
        if 0 <= age < FRESH:
            fresh += 1
        else:
            out.append(shot)
    return sorted(out, key=lambda s: (s.taken, s.path.name)), fresh


def place(shot: ml.Shot, folder: str, o: dict[str, Any]) -> str:
    """The path of the copy below the target, with "/" between folders."""
    t = time.localtime(shot.taken)
    stem = f"{folder} {time.strftime('%Y-%m-%d %H-%M-%S', t)}" if o["ssg_readable"] else shot.path.stem
    year = time.strftime("%Y", t)
    parts = {GAME: (folder,), GAME_YEAR: (folder, year), YEAR_GAME: (year, folder), MONTH: (time.strftime("%Y-%m", t),), FLAT: ()}[o["ssg_layout"]]
    return "/".join((*parts, stem + shot.path.suffix.lower()))


# -- copying -------------------------------------------------------------------------------------------------------
@dataclass
class Result:
    done: dict[str, int] = field(default_factory=dict)      # game: pictures copied
    size: int = 0
    same: int = 0               # were already there
    problems: list[str] = field(default_factory=list)
    bad: set[str] = field(default_factory=set)              # the games they are about
    full: bool = False          # the drive has no room left

    @property
    def count(self) -> int:
        return sum(self.done.values())


def _same(a: Path, b: str) -> bool:
    return os.path.isfile(b) and os.path.getsize(b) == a.stat().st_size and filecmp.cmp(a, b, shallow=False)


def _write(source: Path, file: str) -> str:
    """The whole picture beside its later name. Only ever into a file that did not exist before: neither one of somebody else's nor
    one at the end of a link is written to."""
    for n in range(1, 1000):
        part = f"{file}{PART}" if n == 1 else f"{file}.{n}{PART}"
        try:
            out = open(part, "xb")
        except FileExistsError:
            try:
                left = os.lstat(part)
                if stat.S_ISREG(left.st_mode) and time.time() - max(left.st_mtime, left.st_ctime) > STALE:
                    os.unlink(part)         # a crash left it behind
            except OSError:
                pass
            continue
        try:
            with out, open(source, "rb") as src:
                shutil.copyfileobj(src, out, MB)
                out.flush()
                os.fsync(out.fileno())      # really on the drive before the book says so
            filecmp.clear_cache()
            if not _same(source, part):
                raise OSError(f"{part}: the copy differs from the picture")
            try:
                seen = source.stat()
                os.utime(part, ns=(seen.st_atime_ns, seen.st_mtime_ns))
            except OSError:
                pass                        # some drives in the network keep their own time
        except BaseException:
            _drop(part)
            raise
        return part
    raise FileExistsError(errno.EEXIST, "too many unfinished copies", file)


def _drop(part: str) -> None:
    try:
        os.unlink(part)
    except OSError:
        pass


def _name(part: str, file: str) -> None:
    """Gives the finished copy its name. FileExistsError if somebody else, a cloud service for example, was faster: their file stays."""
    if sys.platform != "win32":             # there renaming would replace it without a word
        try:
            os.link(part, file)
        except FileExistsError:
            raise
        except OSError:                     # a drive without hard links
            if os.path.lexists(file):
                raise FileExistsError(errno.EEXIST, "already there", file) from None
        else:
            _drop(part)
            return
    os.rename(part, file)


def copy_one(shot: ml.Shot, root: Path, rel: str) -> tuple[str, bool]:
    """(where the copy is, was it made now?). Written beside its name, compared, then renamed: a half file is never seen."""
    head, tail = os.path.splitext(rel)
    i, part = 1, ""
    try:
        while True:
            name = rel if i == 1 else f"{head} ({i}){tail}"
            file = safe_store.inside(root, name)
            if os.path.lexists(file):
                if _same(shot.path, file):
                    return name, False
                i += 1
                continue
            if not part:
                os.makedirs(os.path.dirname(file), exist_ok=True)
                part = _write(shot.path, file)
            try:
                _name(part, file)
            except FileExistsError:
                if os.path.lexists(file):
                    continue                # looked at like any other file that is there
                raise
            part = ""
            return name, True
    finally:
        if part:
            _drop(part)


def _readable(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            while f.read(MB):
                pass
        return True
    except OSError:
        return False


def copy_all(shots: Iterable[ml.Shot], book: Book, name: Callable[[str], str], o: dict[str, Any], *, stopped: Callable[[], bool] = lambda: False,
             free: Callable[[Path], int] = lambda p: shutil.disk_usage(p).free) -> Result:
    """Copies one after the other and writes each into the book. Raises OSError if the target cannot be reached at all.

    A picture that cannot be read, or a game whose folder cannot be written to, does not hold up the others."""
    out, root = Result(), Path(book.root)
    row: dict[str, int] = {}        # game: failures in a row
    shots = list(shots)
    if not shots:
        return out
    root.mkdir(parents=True, exist_ok=True)
    room = free(root) - o["ssg_free_mb"] * MB
    for shot in shots:
        if stopped():
            break
        if row.get(shot.game, 0) >= GIVE_UP:
            continue
        try:
            if o["ssg_free_mb"] and room < shot.size:
                out.full = True
                break
            rel, new = copy_one(shot, root, place(shot, book.folder(shot.game, name(shot.game)), o))
        except OSError as exc:
            if exc.errno in NO_ROOM:
                out.full = True
                break
            if not shot.path.exists():
                continue                    # deleted in Steam meanwhile
            out.problems.append(f"{shot.path.name}: {exc}")
            out.bad.add(shot.game)
            if not root.is_dir():
                break                       # pulled out
            if _readable(shot.path):
                row[shot.game] = row.get(shot.game, 0) + 1
                if sum(n >= GIVE_UP for n in row.values()) >= GIVE_UP:
                    break
            continue
        row.pop(shot.game, None)
        book.files[key_of(shot)] = rel
        if new:
            out.done[shot.game] = out.done.get(shot.game, 0) + 1
            out.size += shot.size
            room -= shot.size
        else:
            out.same += 1
    return out


# -- what the windows and the phone show ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One game: its pictures in Steam and how many of them have a copy."""
    game: str                   # AppID, or the long number of a game that is not from Steam
    name: str
    shots: int = 0
    size: int = 0
    last: float = 0.0
    saved: int = 0              # … of these pictures
    kept: int = 0               # copies whose picture is no longer in Steam

    @property
    def appid(self) -> int:
        return int(self.game)


def rows_of(shots: Iterable[ml.Shot], book: Book, name: Callable[[str], str], accounts: Optional[Iterable[int]] = None) -> tuple[Row, ...]:
    """The game with the newest picture first. ``accounts``: only copies of these count, None = of every account."""
    own = None if accounts is None else {str(a) for a in accounts}
    games: dict[str, list[ml.Shot]] = {}
    here = set()
    for shot in shots:
        games.setdefault(shot.game, []).append(shot)
        here.add(key_of(shot))
    kept: dict[str, list[float]] = {}
    for key in book.files.keys() - here:
        account, _, rest = key.partition("/")
        game, _, file = rest.partition("/")
        if game.isdigit() and (own is None or account in own):
            kept.setdefault(game, []).append(ml._name_time(file))
    rows = []
    for game in games.keys() | kept.keys():
        own_shots = games.get(game, [])
        rows.append(Row(game, name(game), len(own_shots), sum(s.size for s in own_shots), max([s.taken for s in own_shots] + kept.get(game, [])),
                        sum(key_of(s) in book.files for s in own_shots), len(kept.get(game, []))))
    return tuple(sorted(rows, key=lambda r: (-r.last, r.name.casefold())))
