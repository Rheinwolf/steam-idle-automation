"""Mods from the Steam Workshop (v3.5.9): which ones have an update, which ones have vanished, and copies of them – rules only, no window and
no thread in here.

Steam says without a key when an item of the Workshop was changed last and whether it is still there, for a hundred items per question.
When an item has gone, Steam removes its files from this PC as well, without a word, the next time it tidies up. A copy made before that is the only
one left. The program only copies what Steam has already put on this PC; it downloads nothing, changes nothing in Steam's folders and uploads nothing.

An item that Steam does not find has been deleted or is only visible to friends; from outside that is the same answer. A single such answer
can be a hiccup, so it is news only after a second look some hours later says the same.
"""
from __future__ import annotations

import errno
import hashlib
import os
import re
import shutil
import socket
import stat
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional, Sequence

from . import media_library as ml, safe_store
from .cloud_saves import _long, documents

FILE = "mod_watch.json"
VERSION = 1
FOLDER = "Steam-Workshop"
OLD = "_old"                        # folder of the older versions, one per game
PART = ".sia-part"                  # an unfinished copy; no name of ours ends like that
MB = 1024 * 1024
DAY = 86400.0
GIVE_UP = 3                         # so many mods in a row that cannot be written: it is the drive
DOUBT = 3                           # that many mods all vanish at once: Steam has a bad day, not the Workshop …
BELIEVE = DAY                       # … unless it still says so a day later: they may all have been of one person
KEEP = 180 * DAY                    # so long a vanished mod without files and without a copy stays in the list
ITEMS_MAX = 20_000
CHANGELOG = "https://steamcommunity.com/sharedfiles/filedetails/changelog/{}"
NO_ROOM = {errno.ENOSPC, getattr(errno, "EDQUOT", errno.ENOSPC)}
GONE, WAITS, FRESH, UNKNOWN, OK, LEFT = STATES = ("gone", "waits", "fresh", "unknown", "ok", "left")
NO_COPY, OLD_COPY, GOOD_COPY = COPIES = ("none", "old", "good")
ALL, ONLY, EXCEPT = SCOPES = ("all", "only", "except")
UPDATE, NONE, BOTH = "update", "none", "both"
TELL = (NONE, GONE, UPDATE, BOTH)
BY_STATE, CHANGED, NAME, GAME, SIZE = ORDERS = ("state", "changed", "name", "game", "size")

SWITCHES = {"mods_on": True, "mods_copy": False, "mods_gone_only": False, "mods_hidden": False, "mods_desktop": True, "mods_phone": True}
CHOICES = {"mods_scope": (SCOPES, ALL), "mods_tell": (TELL, NONE), "mods_order": (ORDERS, BY_STATE)}
# key: (default, least, most)
LIMITS = {"mods_hours": (12, 1, 336), "mods_fresh": (14, 1, 365), "mods_sure": (6, 0, 72), "mods_keep": (1, 0, 20), "mods_item_mb": (5000, 1, 200_000), "mods_free_mb": (5000, 0, 1_000_000)}
LISTS = ("mods_skip", "mods_games")


def options_from(source: Any) -> dict[str, Any]:
    """All ``mods_*`` settings, checked. ``source`` = Settings or a map."""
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
            out[key] = max(low, min(high, int(float(get(key, standard)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = standard
    for key in LISTS:
        value = get(key, [])
        out[key] = sorted({a for a in value if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(value, (list, tuple, set, frozenset)) else []
    folder = get("mods_dir", "")
    out["mods_dir"] = folder.strip() if isinstance(folder, str) else ""
    return out


def target(o: Mapping[str, Any]) -> Path:
    """Where the copies go. A name without a drive is a folder below the documents, not one below wherever the program was started."""
    if not o["mods_dir"]:
        return documents() / FOLDER
    folder = Path(o["mods_dir"])
    try:
        folder = folder.expanduser()
    except RuntimeError:                # "~somebody" nobody knows
        pass
    return folder if folder.is_absolute() else documents() / folder.relative_to(folder.anchor)


def place_id(steam: Optional[Path], host: str = "") -> str:
    """Which PC a book belongs to: two of them can share one data folder and have different mods. Says nothing about either."""
    # without what comes behind the first dot: a Mac is called "mac.local" here and "mac.home" there
    return hashlib.blake2s(f"{host or socket.gethostname().split('.')[0]}\n{steam or ''}".casefold().encode("utf-8", "replace"), digest_size=6).hexdigest()


# -- what is on this PC ---------------------------------------------------------------------------------
@dataclass(frozen=True)
class Here:
    """One item of the Workshop as this PC has it."""
    item: str
    appid: int
    folder: Optional[Path] = None       # None = Steam lists it, but its files are not there
    size: int = 0
    have: int = 0                       # the version, as the Workshop's own time of it; 0 = Steam does not say
    mark: str = ""                      # another mark = other files


def _newest(folder: Path) -> int:
    at = 0
    for rel in _files(str(folder)):
        at = max(at, rel[2] // 1_000_000_000)
    return at


def here(items: Iterable[ml.WorkshopItem], newest: Callable[[Path], int] = _newest) -> dict[str, Here]:
    """What :func:`media_library.scan_workshop` found, one per item. The one with files wins if an item lies in two libraries."""
    out: dict[str, Here] = {}
    for i in items:
        there = i.state != ml.W_MISSING
        known = out.get(i.item)
        if known is not None and (known.folder is not None and known.have >= i.updated or not there):
            continue
        try:
            mark = str(i.updated) if i.updated else f"m{newest(i.folder)}-{i.size}" if there else ""
        except OSError:                     # Steam takes it away right now, or nobody may read it: one mod does not hold up the others
            mark = ""
        out[i.item] = Here(i.item, i.appid, i.folder if there else None, i.size, i.updated, mark)
    return out


# -- what is remembered --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Copy:
    at: float
    mark: str                   # which version it is
    path: str                   # below the root, with "/"
    size: int = 0


@dataclass(frozen=True)
class Fact:
    """What is known about one mod."""
    appid: int
    title: str = ""
    latest: int = 0             # when it was changed in the Workshop
    have: int = 0               # the version on this PC
    mark: str = ""
    size: int = 0
    files: bool = True          # its files are on this PC
    listed: bool = True         # Steam lists it or its files are here; False = no longer subscribed, or taken away by Steam
    asked: float = 0.0          # when Steam said something about it last
    gone_at: float = 0.0        # since when Steam does not find it …
    sure: bool = False          # … and a later look has said the same
    subs: int = 0
    copy: Optional[Copy] = None


@dataclass(frozen=True)
class News:
    item: str
    appid: int
    kind: str                   # update or gone
    title: str


@dataclass
class Book:
    """One PC."""
    at: float = 0.0             # when Steam answered last
    seen: float = 0.0           # when the folders were read last
    through: float = 0.0        # when everything the options want was copied last, with nothing left over
    root: str = ""              # where the copies are
    doubt: float = 0.0          # since when Steam says that every mod has gone
    mods: dict[str, Fact] = field(default_factory=dict)

    def clone(self) -> "Book":
        """For another thread; a fact is only ever replaced."""
        return replace(self, mods=dict(self.mods))

    def use(self, root: Path) -> None:
        """Another folder starts empty; what already lies in it is recognised."""
        if self.root != str(root):
            self.root, self.through = str(root), 0.0
            self.mods = {k: replace(f, copy=None) for k, f in self.mods.items()}

    def look(self, found: Mapping[str, Here], now: float, whole: bool = True, games: Collection[int] = ()) -> None:
        """What lies on this PC. ``whole``: every drive with games was there; what is on one that is unplugged has not been given up.
        ``games``: these are on a drive that is there, and the mods of a game lie on the same one."""
        for item, h in found.items():
            old = self.mods.get(item)
            base = old if old is not None else Fact(h.appid)
            unsaid = bool(h.folder is not None and not h.have and base.have)        # Steam's list could not be read just now
            self.mods[item] = replace(base, appid=h.appid, have=base.have if unsaid else h.have, mark=base.mark if unsaid else h.mark, size=h.size if h.folder is not None else base.size, files=h.folder is not None, listed=True)
        for item, f in list(self.mods.items()):
            if (whole or f.appid in games) and item not in found and f.listed:
                self.mods[item] = replace(f, files=False, listed=False)
        self.seen = now

    def ask(self) -> list[str]:
        """The items Steam is asked about. One that has just left this PC, too: was it given up here or taken down there?"""
        return list(self.mods)[:ITEMS_MAX]

    def learn(self, details: Mapping[str, Mapping[str, Any]], o: Mapping[str, Any], now: float) -> Optional[list[News]]:
        """What Steam said (:func:`media_library.parse_details`), and what of it is news. ``None``: not to be believed, nothing was changed."""
        alive = [k for k in details if k in self.mods and self.mods[k].asked and not self.mods[k].gone_at]
        if len(alive) >= DOUBT and all(details[k].get("gone") for k in alive):
            self.doubt = self.doubt if 0 < self.doubt <= now else now
            if now - self.doubt < BELIEVE:
                return None
        since_when, self.doubt = self.doubt or now, 0.0
        news = []
        for item, d in details.items():
            f = self.mods.get(item)
            if f is None:
                continue
            title, first = str(d.get("title") or "") or f.title, not f.asked
            if d.get("gone"):
                since = f.gone_at or since_when
                sure = f.sure or first or not o["mods_sure"] or now - since >= o["mods_sure"] * 3600     # what was gone before the first look is no news
                if sure and not f.sure and not first:
                    news.append(News(item, f.appid, GONE, title))
                self.mods[item] = replace(f, title=title, asked=now, gone_at=since, sure=sure)
                continue
            latest = max(0, int(d.get("latest") or 0))
            if not first and f.latest and latest > f.latest and f.listed:
                news.append(News(item, f.appid, UPDATE, title))
            self.mods[item] = replace(f, title=title, asked=now, latest=latest or f.latest, subs=max(0, int(d.get("subs") or 0)), gone_at=0.0, sure=False)
        self.at = now
        return news

    def tidy(self, now: float) -> None:
        """A mod that was given up here needs no line, unless there is a copy of it. One Steam took away stays in sight for a while."""
        for item, f in list(self.mods.items()):
            if not f.listed and f.copy is None and f.asked >= self.seen and (not f.gone_at or now - f.gone_at > KEEP):
                del self.mods[item]

    def again(self, o: Mapping[str, Any], now: float) -> bool:
        """Is there a mod whose vanishing wants its second look by now?"""
        return any(f.gone_at and not f.sure and now - f.gone_at >= o["mods_sure"] * 3600 for f in self.mods.values())


def state_of(f: Fact, o: Mapping[str, Any], now: float) -> str:
    if f.gone_at:
        return GONE
    if not f.listed:
        return LEFT
    if not f.files or 0 < f.have < f.latest:
        return WAITS
    if not f.asked:
        return UNKNOWN
    return FRESH if 0 <= now - f.latest < o["mods_fresh"] * DAY else OK


def copy_state(f: Fact) -> str:
    if f.copy is None:
        return NO_COPY
    return GOOD_COPY if not f.files or f.copy.mark == f.mark else OLD_COPY


# -- the file ------------------------------------------------------------------------------------------
def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e15 else 0.0


def _path_ok(path: Any) -> bool:
    """A changed file leads nowhere else: a game, then a mod, both named the way the program names them."""
    parts = path.split("/") if isinstance(path, str) else ()
    return len(parts) == 2 and all(p and p not in (".", "..") and not re.search(r'[<>:"/\\|?*\x00-\x1f]', p) for p in parts)


def _fact(raw: Any) -> Optional[Fact]:
    appid = int(_number(raw.get("app"))) if isinstance(raw, Mapping) else 0
    if not 0 < appid < 1 << 32:
        return None
    text = {k: raw[k] if isinstance(raw.get(k), str) else "" for k in ("title", "mark")}
    c = raw.get("copy")
    copy = Copy(_number(c.get("at")), str(c.get("mark") or ""), c["path"], int(_number(c.get("size")))) if isinstance(c, Mapping) and _path_ok(c.get("path")) else None
    return Fact(appid, text["title"][:300], int(_number(raw.get("latest"))), int(_number(raw.get("have"))), text["mark"][:80], int(_number(raw.get("size"))), raw.get("files") is not False,
                raw.get("listed") is not False, _number(raw.get("asked")), _number(raw.get("gone")), raw.get("sure") is True, int(_number(raw.get("subs"))), copy)


def book_from(raw: Any) -> Book:
    raw = raw if isinstance(raw, Mapping) else {}
    mods = raw.get("mods")
    facts = {str(k): _fact(v) for k, v in mods.items() if str(k).isdecimal()} if isinstance(mods, Mapping) else {}
    return Book(_number(raw.get("at")), _number(raw.get("seen")), _number(raw.get("through")), raw["root"] if isinstance(raw.get("root"), str) else "", _number(raw.get("doubt")), {k: f for k, f in facts.items() if f is not None})


def book_to(b: Book) -> dict[str, Any]:
    def row(f: Fact) -> dict[str, Any]:
        out: dict[str, Any] = {"app": f.appid, "title": f.title, "latest": f.latest, "have": f.have, "mark": f.mark, "size": f.size, "asked": int(f.asked), "subs": f.subs}
        out.update({k: False for k in ("files", "listed") if not getattr(f, k)})
        if f.gone_at:
            out.update(gone=int(f.gone_at), sure=f.sure)
        if f.copy is not None:
            out["copy"] = {"at": int(f.copy.at), "mark": f.copy.mark, "path": f.copy.path, "size": f.copy.size}
        return out
    return {"at": int(b.at), "seen": int(b.seen), "through": int(b.through), "root": b.root, **({"doubt": int(b.doubt)} if b.doubt else {}), "mods": {k: row(f) for k, f in b.mods.items()}}


def books_from(raw: Any) -> dict[str, Book]:
    rows = raw.get("pcs") if isinstance(raw, Mapping) else None
    return {str(k): book_from(v) for k, v in rows.items() if re.fullmatch(r"[0-9a-f]{12}", str(k))} if isinstance(rows, Mapping) else {}


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "pcs": {k: book_to(b) for k, b in books.items() if b.mods}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, pc: str, book: Book) -> bool:
    """Only the book of this PC: another one with the same data folder may have written its own since. ``False`` = later once more."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        books = load(path)
        if safe_store.last_status(path) == safe_store.STATUS_LOCKED:    # what was read is the backup, and it must not replace what is there
            return False
        books[pc] = book
        safe_store.atomic_write_json(path, books_to(books))
    return True


def merge(ours: Any, theirs: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one (:mod:`folder_merge`): per PC what was seen last, and no copy is forgotten."""
    a, b = books_from(ours), books_from(theirs)
    for pc, other in b.items():
        mine = a.get(pc)
        if mine is None:
            a[pc] = other
            continue
        late, early = (other, mine) if other.seen > mine.seen or other.seen == mine.seen and newer else (mine, other)
        late.through = 0.0              # the next look shows whether something is missing
        if late.root == early.root or not late.root:
            late.root = early.root
            for item, f in early.mods.items():
                there = late.mods.get(item)
                if f.copy is not None and (there is None or there.copy is None or f.copy.at > there.copy.at):
                    late.mods[item] = replace(there, copy=f.copy) if there is not None else replace(f, files=False, listed=False)
        a[pc] = late
    return books_to(a)


# -- copying -----------------------------------------------------------------------------------------------
@dataclass
class Result:
    done: list[str] = field(default_factory=list)       # items that were copied
    size: int = 0
    same: int = 0               # were already there
    big: int = 0                # larger than the person wants
    busy: int = 0               # Steam was writing them at that moment: next time
    problems: list[str] = field(default_factory=list)
    bad: set[int] = field(default_factory=set)          # the games they are about
    full: bool = False          # the drive has no room left

    @property
    def count(self) -> int:
        return len(self.done)


def _link(entry: os.DirEntry) -> bool:
    return entry.is_symlink() or bool(getattr(entry, "is_junction", lambda: False)())


def _files(folder: str, below: str = "") -> list[tuple[str, int, int]]:
    """(path below the folder, size, time) of every file. Follows no link: a mod is a stranger's work, and a link could lead anywhere."""
    out = []
    with os.scandir(_long(folder)) as entries:
        rows = sorted(entries, key=lambda e: e.name)
    for e in rows:
        rel = f"{below}{e.name}"
        if _link(e):
            continue
        if e.is_dir(follow_symlinks=False):
            out += _files(os.path.join(folder, e.name), rel + "/")
        elif e.is_file(follow_symlinks=False):
            seen = os.stat(_long(os.path.join(folder, e.name)), follow_symlinks=False)     # on Windows the entry itself may tell an old size
            out.append((rel, seen.st_size, seen.st_mtime_ns))
    return out


def _alike(a: Sequence[tuple[str, int, int]], b: Sequence[tuple[str, int, int]]) -> bool:
    """The same names and sizes, and times that differ by no more than what an old file system rounds."""
    return len(a) == len(b) and all(x[0] == y[0] and x[1] == y[1] and abs(x[2] - y[2]) <= 2_000_000_000 for x, y in zip(sorted(a), sorted(b)))


def folder_of(game: str, appid: int, title: str, item: str) -> str:
    """``Garry's Mod/Wire tools [160250458]``: the number keeps two mods of one name apart, and finds the copy again without the book."""
    short = ml.safe_name(title, "Mod").encode("utf-8", "replace")[:120].decode("utf-8", "ignore").rstrip(" .")      # a drive counts bytes, and the date comes behind it
    return f"{ml.safe_name(game, f'App {appid}')}/{short} [{item}]"


def _inside(root: Path, rel: str) -> str:
    return safe_store.inside(root, rel)


def _writable(func: Any, path: Any, _exc: Any) -> None:
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


def _drop(folder: str) -> None:
    """Only ever a folder this program has made itself: an unfinished copy or an older version."""
    if os.path.lexists(_long(folder)):
        shutil.rmtree(_long(folder), onerror=_writable)


def older(root: Path, rel: str, item: str) -> list[str]:
    """The older versions of one mod, the oldest first."""
    place = _inside(root, f"{rel.split('/')[0]}/{OLD}")
    try:
        names = os.listdir(_long(place))
    except OSError:
        return []
    found = [(m[1], n) for n in names if (m := re.search(rf"\[{re.escape(item)}\] (\d{{4}}-\d\d-\d\d \d\d-\d\d-\d\d(?: \(\d+\))?)$", n))]
    return [os.path.join(place, n) for _at, n in sorted(found)]


def _put_away(root: Path, rel: str, now: float) -> None:
    game, name = rel.split("/")
    place = _inside(root, f"{game}/{OLD}")
    os.makedirs(_long(place), exist_ok=True)
    stem, i = f"{name} {time.strftime('%Y-%m-%d %H-%M-%S', time.localtime(now))}", 2
    to = stem
    while os.path.lexists(_long(os.path.join(place, to))):
        to, i = f"{stem} ({i})", i + 1
    os.rename(_long(_inside(root, rel)), _long(os.path.join(place, to)))


def _write(source: str, to: str, stopped: Callable[[], bool]) -> Optional[int]:
    size = 0
    with open(_long(source), "rb") as src, open(_long(to), "xb") as out:
        while block := src.read(4 * MB):
            if stopped():
                return None
            out.write(block)
            size += len(block)
    return size


def missing(book: Book, f: Fact) -> bool:
    """Has somebody thrown the copy away? Asks the drive."""
    return f.copy is not None and not os.path.isdir(_long(_inside(Path(book.root), f.copy.path)))


def wanted(book: Book, item: str, o: Mapping[str, Any], hidden: Collection[int]) -> bool:
    """Is this mod copied without being asked for, and is there something to copy?"""
    f = book.mods[item]
    if not f.files or f.appid in hidden or f.appid in o["mods_skip"] or o["mods_gone_only"] and not f.gone_at:
        return False
    if o["mods_scope"] != ALL and (f.appid in o["mods_games"]) != (o["mods_scope"] == ONLY):
        return False
    return copy_state(f) != GOOD_COPY or missing(book, f)


def copy_mod(book: Book, h: Here, game: str, o: Mapping[str, Any], out: Result, *, now: float, stopped: Callable[[], bool] = lambda: False,
             free: Callable[[Path], int] = lambda p: shutil.disk_usage(p).free) -> bool:
    """One mod. ``False``: it is not worth going on (stopped, no room). Raises OSError for this mod.

    Written beside its place and renamed when it is whole, so there is never half a mod, and what was there before goes to the older versions."""
    f, root = book.mods[h.item], Path(book.root)
    if h.folder is None:
        return True
    source = str(h.folder)
    before = _files(source)
    size = sum(x[1] for x in before)
    if not before:                          # Steam has made the folder but not filled it yet
        out.busy += 1
        return True
    if size > o["mods_item_mb"] * MB:
        out.big += 1
        return True
    rel = f.copy.path if f.copy is not None else folder_of(game, f.appid, f.title, h.item)
    final = _inside(root, rel)
    if os.path.isdir(_long(final)) and _alike(_files(final), before):
        book.mods[h.item] = replace(f, copy=Copy(now if f.copy is None else f.copy.at, h.mark, rel, size))
        out.same += 1
        return True
    if o["mods_free_mb"] and free(root) - o["mods_free_mb"] * MB < size:
        out.full = True
        return False
    part = final + PART
    try:
        _drop(part)                         # a crash left it behind
        os.makedirs(_long(part), exist_ok=True)
        for name, _size, at in before:
            to = os.path.join(part, *name.split("/"))
            os.makedirs(os.path.dirname(_long(to)), exist_ok=True)
            if _write(os.path.join(source, *name.split("/")), to, stopped) is None:
                return False
            try:
                os.utime(_long(to), ns=(at, at))
            except OSError:
                pass                        # some drives in the network keep their own time
        if [x[:2] for x in _files(part)] != [x[:2] for x in before] or _files(source) != before:
            out.busy += 1                   # Steam has just brought another version
            return True
        if os.path.lexists(_long(final)):
            _put_away(root, rel, now)
        os.rename(_long(part), _long(final))
    except FileNotFoundError:
        if os.path.isdir(source) and _exists(source, before):
            raise
        out.busy += 1                       # Steam took it away meanwhile
        return True
    finally:
        try:
            _drop(part)
        except OSError:
            pass                            # goes next time
    book.mods[h.item] = replace(f, copy=Copy(now, h.mark, rel, size))
    out.done.append(h.item)
    out.size += size
    for old in older(root, rel, h.item)[:-o["mods_keep"] or None]:
        try:
            _drop(old)
        except OSError:
            pass
    return True


def _exists(source: str, rows: Iterable[tuple[str, int, int]]) -> bool:
    return all(os.path.isfile(_long(os.path.join(source, *r[0].split("/")))) for r in rows)


def copy_all(book: Book, todo: Iterable[Here], name: Callable[[int], str], o: Mapping[str, Any], *, now: float, stopped: Callable[[], bool] = lambda: False,
             step: Callable[[str], None] = lambda _item: None, kept: Callable[[], None] = lambda: None, out: Optional[Result] = None, **more: Any) -> tuple[Result, bool]:
    """The vanished ones first, because Steam may take them away any moment, then the small ones. ``True`` = went through to the end.

    Raises OSError if the folder for the copies cannot be reached at all; one mod that cannot be copied does not hold up the others."""
    out = Result() if out is None else out
    root, row = Path(book.root), 0
    root.mkdir(parents=True, exist_ok=True)
    for h in sorted(todo, key=lambda h: (not book.mods[h.item].gone_at, h.size, int(h.item))):
        if stopped():
            return out, False
        step(h.item)
        try:
            if not copy_mod(book, h, name(h.appid), o, out, now=now, stopped=stopped, **more):
                if out.full and book.mods[h.item].gone_at and not stopped():
                    continue                # the vanished ones come first and may be large: a smaller one may still fit
                return out, False
            row = 0
        except OSError as exc:
            if exc.errno in NO_ROOM:
                out.full = True
                return out, False
            # the reason without the path: the log can go to somebody who helps
            out.problems.append(f"{book.mods[h.item].title or h.item}: {os.strerror(exc.errno) if exc.errno else exc.__class__.__name__}")
            out.bad.add(h.appid)
            row += 1
            if row >= GIVE_UP:
                if not _takes(root):
                    return out, False
                row = 0                     # the drive is fine, only these mods cannot be read
            elif not root.is_dir():
                return out, False
        finally:
            kept()
    return out, not out.full


def _takes(root: Path) -> bool:
    """Can anything be written there at all?"""
    probe = os.path.join(root, f"{time.time_ns():x}{PART}")
    try:
        with open(_long(probe), "xb") as out:
            out.write(b"x")
        os.remove(_long(probe))
    except OSError:
        return False
    return True


# -- what the windows and the phone show ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    item: str
    appid: int
    name: str
    game: str
    state: str
    changed: int = 0            # when it was changed in the Workshop
    have: int = 0
    size: int = 0
    subs: int = 0
    gone_at: float = 0.0
    sure: bool = False
    files: bool = True
    copied: float = 0.0
    copy: str = NO_COPY
    since: bool = False         # changed since the game was played last

    @property
    def url(self) -> str:
        return f"https://steamcommunity.com/sharedfiles/filedetails/?id={self.item}"


def rows_of(book: Book, o: Mapping[str, Any], name: Callable[[int], str], played: Mapping[int, int], now: float, hidden: Collection[int] = ()) -> list[Row]:
    out = []
    for item, f in book.mods.items():
        if f.appid in hidden or f.appid in o["mods_skip"] or not f.listed and not f.gone_at and f.copy is None:
            continue
        last = played.get(f.appid, 0)
        out.append(Row(item, f.appid, f.title or item, name(f.appid), state_of(f, o, now), f.latest, f.have, f.size, f.subs, f.gone_at, f.sure, f.files, f.copy.at if f.copy is not None else 0.0,
                       copy_state(f), bool(last and f.latest > last and f.listed and not f.gone_at)))
    return ordered(out, o["mods_order"])


def ordered(rows: Iterable[Row], order: str) -> list[Row]:
    key: dict[str, Callable[[Row], Any]] = {BY_STATE: lambda r: (STATES.index(r.state), -max(r.gone_at, r.changed)), CHANGED: lambda r: -max(r.gone_at, r.changed), NAME: lambda r: 0,
                                            GAME: lambda r: (r.game.casefold(), r.appid), SIZE: lambda r: -r.size}
    return sorted(rows, key=lambda r: (key[order](r), r.name.casefold(), int(r.item)))
