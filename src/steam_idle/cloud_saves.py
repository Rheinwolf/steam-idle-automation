"""The files in the person's Steam Cloud: which games have some, which files they are, and copies of them (v3.5.3) – no window in here.

Many games keep their savegames in Steam's cloud. Steam shows them to their owner on a page that hardly anybody knows,
``store.steampowered.com/account/remotestorage``. With the web login the program has for the free packages it can read that page
and fetch the files, also those of a game that is not installed on this PC.

Only reading: nothing in the cloud is ever changed, deleted or uploaded. In the folder with the copies nothing gets lost either: a
file that has changed in the cloud goes beside its older versions, of which as many are kept as the person wants.
"""
from __future__ import annotations

import calendar
import errno
import filecmp
import http.client
import os
import re
import shutil
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, Optional

from . import media_library as ml, safe_store

FILE = "cloud_saves.json"
VERSION = 1
LIST_URL = "https://store.steampowered.com/account/remotestorage?l=english"
GAME_URL = "https://store.steampowered.com/account/remotestorageapp/?appid={}&index={}&l=english"
SHOW_URL = "https://store.steampowered.com/account/remotestorageapp/?appid={}"
FOLDER = "Steam-Cloud"          # below the documents of the person
OLD = "_old"                    # older versions, in the folder of the game
PART = ".sia-part"
PAGE_BYTES = 8 * 1024 * 1024
PAGE_FILES = 50                 # Steam puts so many files on one page
PAGES_MAX = 400
FILES_MAX = 20_000              # Steam itself allows a game no more by far
MB, DAY = 1024 * 1024, 86400.0
GIVE_UP = 3                     # so many files of a game in a row that do not come: the rest of it waits
NO_ROOM = {errno.ENOSPC, getattr(errno, "EDQUOT", errno.ENOSPC)}

ALL, ONLY, EXCEPT, ABSENT = SCOPES = ("all", "only", "except", "absent")
TROUBLE, EVERY, NONE = TELL = ("trouble", "all", "none")
SIZE, NAME, FILES, COPIED = ORDERS = ("size", "name", "files", "copied")

SWITCHES = {"cl_on": True, "cl_copy": False, "cl_hidden": False, "cl_desktop": True, "cl_phone": True}
# key: (default, least, most)
LIMITS = {"cl_days": (3, 1, 90), "cl_recheck": (14, 1, 365), "cl_keep": (3, 0, 50), "cl_file_mb": (500, 1, 10_000), "cl_free_mb": (1000, 0, 1_000_000)}
NUMBERS = {"cl_pause": (1.0, 0.5, 30.0)}
CHOICES = {"cl_scope": (SCOPES, ALL), "cl_order": (ORDERS, SIZE), "cl_tell": (TELL, TROUBLE)}

LOGIN, PAGE, NET, LIMIT = "login", "page", "net", "limit"


def options_from(source: Any) -> dict[str, Any]:
    """All ``cl_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in {**LIMITS, **NUMBERS}.items():
        try:
            number = float(get(key, default))
            out[key] = default if number != number else max(low, min(high, round(number, 1) if key in NUMBERS else int(number)))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    games = get("cl_games", [])
    out["cl_games"] = sorted({a for a in games if isinstance(a, int) and not isinstance(a, bool) and a > 0}) if isinstance(games, (list, tuple, set)) else []
    folder = get("cl_dir", "")
    out["cl_dir"] = folder.strip() if isinstance(folder, str) else ""
    return out


def documents() -> Path:
    """The folder for documents; Windows may have moved it to another drive or into OneDrive."""
    try:
        import winreg  # type: ignore[import-not-found, unused-ignore]
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as key:  # type: ignore[attr-defined, unused-ignore]
            found = os.path.expandvars(str(winreg.QueryValueEx(key, "Personal")[0]))  # type: ignore[attr-defined, unused-ignore]
        if os.path.isabs(found):
            return Path(found)
    except (ImportError, OSError):
        pass
    return Path.home() / "Documents"


def target(o: Mapping[str, Any]) -> Path:
    """Where the copies go. A name without a drive is a folder below the documents."""
    if not o["cl_dir"]:
        return documents() / FOLDER
    folder = Path(o["cl_dir"])
    try:
        folder = folder.expanduser()
    except RuntimeError:        # "~somebody" nobody knows
        pass
    return folder if folder.is_absolute() else documents() / folder.relative_to(folder.anchor)


# -- reading Steam's pages ---------------------------------------------------------------------------------------
class CloudError(Exception):
    """``code``: login, page, net or limit."""

    def __init__(self, code: str, text: str = "") -> None:
        super().__init__(text or code)
        self.code = code


@dataclass(frozen=True)
class CloudGame:
    """One line of the first page."""
    appid: int
    name: str
    count: int = 0
    size: int = 0               # as Steam rounds it


@dataclass(frozen=True)
class CloudFile:
    """One file of a game. ``url`` is only good for a while and is never written down."""
    root: str                   # Steam's name of the place on the PC, often empty
    name: str                   # with the folders below it
    size: int = 0               # as Steam rounds it
    at: float = 0.0             # when it was written to the cloud, 0 = Steam's date could not be read
    url: str = field(default="", repr=False, compare=False)

    @property
    def key(self) -> str:
        return f"{self.root}/{self.name}" if self.root else self.name

    @property
    def mark(self) -> str:
        """Another one means: the file in the cloud has changed."""
        return f"{self.size}|{int(self.at)}"


_LINES = re.compile(r"\s*[\r\n\t]\s*")


class _Table(HTMLParser):
    """The lines of all tables: the texts of their cells and the links in them. Survives tags that are not closed."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[tuple[list[str], list[str]]] = []
        self.next = ""                  # the link to the next page
        self._cells: Optional[list[str]] = None
        self._links: list[str] = []
        self._open = False              # inside of a cell
        self._link: Optional[str] = None
        self._said = ""

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag == "tr":
            self._end()
            self._cells, self._links = [], []
        elif tag == "td" and self._cells is not None:
            self._cells.append("")
            self._open = True
        elif tag == "a":
            self._link, self._said = str(dict(attrs).get("href") or ""), ""
            if self._open and self._link:
                self._links.append(self._link)

    def handle_endtag(self, tag: str) -> None:
        if tag == "td":
            self._open = False
        elif tag in ("tr", "table"):
            self._end()
        elif tag == "a":
            if self._link and self._said.strip().lower().startswith("next"):
                self.next = self._link
            self._link = None

    def handle_data(self, data: str) -> None:
        if self._open and self._cells:
            self._cells[-1] += data
        if self._link is not None:
            self._said += data

    def _end(self) -> None:
        if self._cells:
            self.rows.append(([_LINES.sub(" ", c).strip() for c in self._cells], self._links))     # two blanks in the name of a file are two
        self._cells, self._open = None, False


def _table(page: str) -> _Table:
    out = _Table()
    out.feed(page)
    out.close()
    out._end()
    return out


_SIZE = re.compile(r"([\d.,]+)\s*(B|bytes?|KB|MB|GB|TB)", re.I)
_UNITS = {"B": 1, "K": 1024, "M": MB, "G": 1024 * MB, "T": 1024 * 1024 * MB}


def size_of(text: str) -> int:
    """``1.5 MB`` -> bytes, as well as Steam's rounding allows."""
    found = _SIZE.search(text)
    try:
        return int(float(found[1].replace(",", "")) * _UNITS[found[2][0].upper()]) if found else 0
    except (ValueError, OverflowError):
        return 0


_MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
_DATE = re.compile(r"(?:(\d{1,2})\s+([A-Za-z]{3})[a-z]*|([A-Za-z]{3})[a-z]*\s+(\d{1,2}))(?:,?\s+(\d{4}))?\s*@\s*(\d{1,2}):(\d\d)\s*(am|pm)?", re.I)


def _pacific(year: int, month: int, day: int, hour: int, minute: int) -> float:
    """Steam writes the time of its own clock, in Seattle. Counted here, because Windows brings no list of time zones."""
    stamp = calendar.timegm((year, month, day, hour, minute, 0))
    march, november = (calendar.monthrange(year, m)[0] for m in (3, 11))        # the weekday of the first, Monday = 0
    begins = calendar.timegm((year, 3, 8 + (6 - march) % 7, 2, 0, 0))           # the second Sunday
    ends = calendar.timegm((year, 11, 1 + (6 - november) % 7, 2, 0, 0))         # the first Sunday
    return float(stamp + (7 if begins <= stamp < ends else 8) * 3600)


def date_of(text: str, now: float) -> float:
    """``12 Jul, 2024 @ 3:45pm`` or ``Jul 12 @ 3:45pm`` -> seconds. Without a year it was within the last twelve months."""
    found = _DATE.search(text)
    if not found:
        return 0.0
    month = _MONTHS.get((found[2] or found[3]).lower(), 0)
    day, hour, minute, half = int(found[1] or found[4]), int(found[6]), int(found[7]), (found[8] or "").lower()
    if half:
        hour = hour % 12 + (12 if half == "pm" else 0)
    year = int(found[5]) if found[5] else time.gmtime(now).tm_year
    if not month or hour > 23 or minute > 59 or not 1970 < year < 9999 or not 1 <= day <= 31:
        return 0.0
    if day > calendar.monthrange(year, month)[1]:
        if found[5] or day != 29:
            return 0.0
        year -= 1               # the 29th of February without a year, read in the year after
        if day > calendar.monthrange(year, month)[1]:
            return 0.0
    at = _pacific(year, month, day, hour, minute)
    if not found[5] and at > now + DAY:
        at = _pacific(year - 1, month, min(day, calendar.monthrange(year - 1, month)[1]), hour, minute)
    return at


def _appid(link: str) -> int:
    parts = urllib.parse.urlsplit(link)
    value = urllib.parse.parse_qs(parts.query).get("appid", [""])[0] if "remotestorageapp" in parts.path else ""
    return int(value) if value.isdecimal() and len(value) < 11 else 0


def parse_games(page: str) -> list[CloudGame]:
    """The first page: name, number of files, size, link."""
    out: dict[int, CloudGame] = {}
    for cells, links in _table(page).rows:
        appid = next(filter(None, map(_appid, links)), 0)
        if appid and len(cells) >= 3:
            count = re.sub(r"\D", "", cells[1])
            out.setdefault(appid, CloudGame(appid, cells[0][:200] or f"App {appid}", int(count[:9] or 0), size_of(cells[2])))
    return list(out.values())


def parse_files(page: str, now: float) -> tuple[list[CloudFile], int]:
    """The page of one game: (its files, where the next page begins, 0 = this was the last)."""
    table, out = _table(page), []
    for cells, links in table.rows:
        url = next((x for x in links if x.lower().startswith("https://") and "remotestorageapp" not in x), "")
        if len(cells) >= 4 and url and cells[1]:
            url = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")      # a name with "ä" or a blank in it is no address yet
            out.append(CloudFile(cells[0][:300], cells[1][:1000], size_of(cells[2]), date_of(cells[3], now), url))
    following = urllib.parse.parse_qs(urllib.parse.urlsplit(table.next).query).get("index", [""])[0] if table.next else ""
    return out, int(following) if following.isdecimal() and len(following) < 9 else 0


_ASKS_LOGIN = re.compile(r"""<a[^>]*global_action_link[^>]*/login/""")      # the header of a visitor nobody knows


def _page(session: Any, url: str) -> str:
    from .freepackages import USER_AGENT
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Language": "en"})
    try:
        with session.open(request, timeout=40) as resp:
            raw, length = resp.read(PAGE_BYTES), str((getattr(resp, "headers", None) or {}).get("Content-Length") or "")
            if length.isdecimal() and len(raw) < min(int(length), PAGE_BYTES):
                raise CloudError(NET, "half a page")        # read() says nothing about that, and the missing games would look as if they were gone
            page = raw.decode("utf-8", errors="replace")
            final = str(getattr(resp, "geturl", lambda: "")())
    except urllib.error.HTTPError as exc:
        raise CloudError(LIMIT if exc.code == 429 else LOGIN if exc.code in (401, 403) else NET, f"HTTP {exc.code}") from None
    except (OSError, http.client.HTTPException) as exc:
        raise CloudError(NET, exc.__class__.__name__) from None
    if "/login" in urllib.parse.urlsplit(final).path or "remotestorageapp" not in page and _ASKS_LOGIN.search(page):
        raise CloudError(LOGIN)
    return page


def fetch_games(session: Any) -> list[CloudGame]:
    """Every game with files in the cloud. One question to Steam."""
    page = _page(session, LIST_URL)
    games = parse_games(page)
    if not games and ("remotestorageapp" in page or "main_content" not in page):
        raise CloudError(PAGE)          # links to games that cannot be read, or another page altogether
    return games


def fetch_files(session: Any, appid: int, now: float, rest: Callable[[], bool] = lambda: False) -> Optional[list[CloudFile]]:
    """Every file of one game. ``rest`` lies between two pages, ``True`` = stopped, and then there is no answer (``None``)."""
    out: dict[str, CloudFile] = {}
    index = 0
    for number in range(PAGES_MAX):
        if number and rest():
            return None
        page = _page(session, GAME_URL.format(appid, index))
        files, following = parse_files(page, now)
        if not files and "main_content" not in page:
            raise CloudError(PAGE)
        for f in files:
            out.setdefault(f.key, f)
        if following <= index or not files or len(out) >= FILES_MAX:
            return list(out.values())
        index = following
    return list(out.values())


# -- the copies --------------------------------------------------------------------------------------------------
def _long(path: str) -> str:
    """Games nest their savegames deeply; Windows needs the prefix for more than 260 characters."""
    path = os.path.abspath(path)
    if os.name == "nt" and len(path) > 200 and not path.startswith("\\\\"):     # makedirs() already gives up at 248, and the part gets a longer name
        return "\\\\?\\" + path
    return path


def _place(folder: str, rel: str) -> str:
    return _long(safe_store.inside(Path(folder), rel))


def _part(text: str) -> str:
    """One folder or file name that every system can write. Never "..", never a name Windows keeps for itself."""
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f\x7f]+', "_", text).strip().rstrip(" .")
    if re.fullmatch(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\..*)?", text):
        text = "_" + text
    if len(text.encode("utf-8", "replace")) > 180:          # a file system counts bytes
        stem, dot, end = text.rpartition(".")
        end = dot + end if 0 < len(end) <= 12 else ""
        text = (stem if end else text).encode("utf-8", "replace")[:160].decode("utf-8", "ignore").rstrip(" .") + end
    return text or "_"


def places(files: Iterable[CloudFile]) -> dict[str, str]:
    """Key of the file -> its path in the folder of the game. No two are the same, not even on Windows, which takes "Save" for "save"."""
    out: dict[str, str] = {}
    used: set[str] = set()

    def same(path: str) -> str:
        return unicodedata.normalize("NFC", path).casefold()        # a Mac takes the two ways to write "é" for one

    for f in sorted(files, key=lambda f: f.key):
        parts = [_part(p) for p in re.split(r"[\\/]+", f.key) if p.strip() not in ("", ".")]
        if not parts:
            parts = ["_"]
        if parts[0].casefold() == OLD:
            parts[0] += "_"
        path, i = "/".join(parts), 2
        stem, dot = os.path.splitext(path)
        while same(path) in used:
            path, i = f"{stem} ({i}){dot}", i + 1
        used.add(same(path))
        out[f.key] = path
    return out


@dataclass
class Copy:
    """What is known about the copies of one game."""
    at: float = 0.0             # the last time every file of it was there
    count: int = 0              # … what the first page said about the game then
    size: int = 0
    limit: int = 0              # a file was left out because it is larger than so many MB
    files: dict[str, tuple[str, str]] = field(default_factory=dict)     # key: (mark, path)


@dataclass
class Book:
    """One account: what is in the cloud, and what was copied into ``root``."""
    at: float = 0.0             # when Steam answered last
    games: dict[int, CloudGame] = field(default_factory=dict)
    root: str = ""
    folders: dict[int, str] = field(default_factory=dict)       # the name the folder of a game got
    copies: dict[int, Copy] = field(default_factory=dict)
    through: float = 0.0        # when everything the options want was copied last, without anything left over

    def clone(self) -> "Book":
        """For another thread. Quick, because everything but the copies is only ever replaced."""
        return Book(self.at, dict(self.games), self.root, dict(self.folders), {k: replace(c, files=dict(c.files)) for k, c in self.copies.items()}, self.through)

    def use(self, root: Path) -> None:
        """Another folder starts empty."""
        if self.root != str(root):
            self.root, self.folders, self.copies, self.through = str(root), {}, {}, 0.0

    def folder(self, appid: int, name: str, account: str = "", taken: Collection[str] = ()) -> str:
        """Stays the same even if Steam renames the game; two games with one name get two folders, and so do two accounts with one game:
        ``taken`` are the folders of the others, or one would push the savegames of the other out of the older versions."""
        others = {f.casefold() for f in taken}
        if appid in self.folders and self.folders[appid].casefold() in others:
            del self.folders[appid]
            self.copies.pop(appid, None)
        if appid not in self.folders:
            used = others | {f.casefold() for f in self.folders.values()}
            title = ml.safe_name(name, f"App {appid}")
            marks = [f" ({account})", f" ({appid}, {account})"] if title.casefold() in others else [f" ({appid})"]
            marks += [f" ({appid}, {i})" for i in range(2, len(used) + 3)]
            # no longer than safe_name() allows, or the name would not be read again
            self.folders[appid] = next(n for n in (title, *(title[:80 - len(m)].rstrip(" .") + m for m in marks)) if n.casefold() not in used)
        return self.folders[appid]

    def due(self, game: CloudGame, o: Mapping[str, Any], now: float) -> bool:
        """Is there something to fetch? Steam's first page tells most changes; for the rest every game is looked at again after a while."""
        copy = self.copies.get(game.appid)
        return (copy is None or not copy.at or (copy.count, copy.size) != (game.count, game.size) or not 0 <= now - copy.at < o["cl_recheck"] * DAY
                or 0 < copy.limit < o["cl_file_mb"] or self.missing(game.appid))

    def missing(self, appid: int) -> bool:
        """Has a copy been thrown away? Asks the drive."""
        copy, name = self.copies.get(appid), self.folders.get(appid)
        return copy is not None and name is not None and any(not os.path.lexists(_long(os.path.join(self.root, name, *rel.split("/")))) for _mark, rel in copy.files.values())


def book_from(raw: Any) -> Book:
    raw = raw if isinstance(raw, Mapping) else {}
    book = Book(_number(raw.get("at")), root=raw["root"] if isinstance(raw.get("root"), str) else "", through=_number(raw.get("through")))
    for key, row in _rows(raw.get("games")):
        if isinstance(row, Mapping):
            book.games[key] = CloudGame(key, str(row.get("name") or f"App {key}")[:200], int(_number(row.get("count"))), int(_number(row.get("size"))))
    for key, row in _rows(raw.get("folders")):
        if isinstance(row, str) and row and row == ml.safe_name(row):       # a changed file leads nowhere else
            book.folders[key] = row
    for key, row in _rows(raw.get("copies")):
        if isinstance(row, Mapping):
            files = row.get("files")
            book.copies[key] = Copy(_number(row.get("at")), int(_number(row.get("count"))), int(_number(row.get("size"))), int(_number(row.get("limit"))), {
                str(k): (v[0], v[1]) for k, v in files.items() if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(x, str) for x in v)
            } if isinstance(files, Mapping) else {})
    return book


def _rows(raw: Any) -> list[tuple[int, Any]]:
    return [(int(k), v) for k, v in raw.items() if str(k).isdecimal() and 0 < int(k) < 1 << 32] if isinstance(raw, Mapping) else []


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e15 else 0.0


def book_to(b: Book) -> dict[str, Any]:
    return {"at": b.at, "through": b.through, "root": b.root, "folders": {str(k): v for k, v in b.folders.items()},
            "games": {str(g.appid): {"name": g.name, "count": g.count, "size": g.size} for g in b.games.values()},
            "copies": {str(k): {"at": c.at, "count": c.count, "size": c.size, **({"limit": c.limit} if c.limit else {}), "files": {f: list(v) for f, v in c.files.items()}} for k, c in b.copies.items()}}


def books_from(raw: Any) -> dict[str, Book]:
    rows = raw.get("accounts") if isinstance(raw, Mapping) else None
    return {str(k): book_from(v) for k, v in rows.items() if str(k).isdecimal()} if isinstance(rows, Mapping) else {}


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": VERSION, "accounts": {k: book_to(b) for k, b in books.items() if b.at or b.copies}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books))


def merge(ours: Any, theirs: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one (:mod:`folder_merge`): per account the list that was read last, and the copies of both."""
    a, b = books_from(ours), books_from(theirs)
    for account, other in b.items():
        mine = a.get(account)
        if mine is None:
            a[account] = other
            continue
        mine.through = 0.0              # whether something is missing now shows the next look
        if other.at > mine.at:
            mine.at, mine.games = other.at, other.games
        if other.root == mine.root:
            for key, copy in other.copies.items():
                if key not in mine.copies or copy.at > mine.copies[key].at:
                    mine.copies[key] = copy
                    if key in other.folders:
                        mine.folders[key] = other.folders[key]
        elif other.root and (newer or not mine.root):
            mine.root, mine.folders, mine.copies = other.root, other.folders, other.copies
    return books_to(a)


# -- which games -----------------------------------------------------------------------------------------------------
def wanted(o: Mapping[str, Any], appid: int, installed: Collection[int]) -> bool:
    """Is this game copied without being asked for?"""
    if o["cl_scope"] == ABSENT:
        return appid not in installed
    return o["cl_scope"] == ALL or (appid in o["cl_games"]) == (o["cl_scope"] == ONLY)


# -- fetching --------------------------------------------------------------------------------------------------------
@dataclass
class Result:
    done: dict[int, int] = field(default_factory=dict)      # game: files that were fetched
    size: int = 0
    old: int = 0                # files that were the same as in the folder
    big: int = 0                # left out, larger than the person wants
    problems: list[str] = field(default_factory=list)
    bad: set[int] = field(default_factory=set)              # the games they are about
    full: bool = False          # the drive has no room left

    @property
    def count(self) -> int:
        return sum(self.done.values())


class _Https(urllib.request.HTTPRedirectHandler):
    """A file may come from somewhere else, but never over an open line."""

    def redirect_request(self, req: Any, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> Any:
        if not newurl.lower().startswith("https://"):
            raise urllib.error.URLError("not https")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def open_file(url: str) -> Any:
    """The address of a file holds its own permission, so it gets no login and no cookie."""
    from .freepackages import USER_AGENT
    if not url.lower().startswith("https://"):
        raise urllib.error.URLError("not https")
    return urllib.request.build_opener(_Https()).open(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=60)


class TooBig(Exception):
    pass


def _receive(url: str, part: str, most: int, room: int, stopped: Callable[[], bool], opener: Callable[[str], Any]) -> Optional[int]:
    """The file into ``part``: its size, or ``None`` = stopped."""
    with opener(url) as resp, open(part, "xb") as out:
        length = resp.headers.get("Content-Length") if getattr(resp, "headers", None) is not None else None
        promised = int(length) if str(length or "").isdecimal() else -1
        if promised > most:
            raise TooBig
        got = 0
        while True:
            if stopped():
                return None
            data = resp.read(256 * 1024)
            if not data:
                break
            got += len(data)
            if got > most:
                raise TooBig
            if got > room:
                raise OSError(errno.ENOSPC, "no room")
            out.write(data)
        if promised >= 0 and got != promised and not resp.headers.get("Content-Encoding"):
            raise OSError(errno.EIO, "the file came only in part")      # read() says nothing about that
        out.flush()
        os.fsync(out.fileno())
        return got


def _drop(path: str) -> None:
    try:
        os.unlink(path)
    except OSError:
        pass


def old_versions(folder: str, rel: str) -> list[str]:
    """The older versions of one file, the oldest first."""
    place = _place(folder, f"{OLD}/{rel}")
    try:
        found = [n for n in os.listdir(place) if re.match(r"\d{4}-\d\d-\d\d \d\d-\d\d-\d\d", n) and os.path.isfile(os.path.join(place, n))]
    except OSError:
        return []
    return [os.path.join(place, n) for n in sorted(found)]


def _put_away(folder: str, rel: str, file: str, now: float) -> None:
    """What stands there now goes to the older versions, under the time of its own last change."""
    place = _place(folder, f"{OLD}/{rel}")
    os.makedirs(place, exist_ok=True)
    try:
        at = os.path.getmtime(file)
    except OSError:
        at = now
    stem, end, i = time.strftime("%Y-%m-%d %H-%M-%S", time.localtime(at)), os.path.splitext(rel)[1], 2
    name = stem + end
    while os.path.lexists(os.path.join(place, name)):
        name, i = f"{stem} ({i}){end}", i + 1
    os.rename(file, os.path.join(place, name))


def store(folder: str, rel: str, part: str, at: float, keep: int, ours: bool, now: float) -> bool:
    """Gives the finished file its place. ``False``: the very same one was there already.

    ``ours``: the program put the file there itself. Anything else is not its own and never goes without an older version."""
    file = _place(folder, rel)
    if os.path.isfile(file):
        filecmp.clear_cache()
        if filecmp.cmp(part, file, shallow=False):
            _drop(part)
            return False
        if keep or not ours:
            _put_away(folder, rel, file, now)
    if at:
        try:
            os.utime(part, (at, at))
        except OSError:
            pass                        # some drives in the network keep their own time
    os.replace(part, file)
    if ours:
        for old in old_versions(folder, rel)[:-keep or None]:
            _drop(old)
    return True


def copy_game(book: Book, game: CloudGame, files: Iterable[CloudFile], o: Mapping[str, Any], out: Result, *, now: float,
              rest: Callable[[], bool] = lambda: False, stopped: Callable[[], bool] = lambda: False, opener: Callable[[str], Any] = open_file,
              free: Callable[[Path], int] = lambda p: shutil.disk_usage(p).free, step: Callable[[], None] = lambda: None,
              account: str = "", taken: Collection[str] = ()) -> bool:
    """Fetches what is new or has changed. ``True``: every file of the game is there now. ``rest`` lies between two downloads.

    A file that has gone from the cloud stays in the folder: that is what a copy is for."""
    files = list(files)
    root = Path(book.root)
    root.mkdir(parents=True, exist_ok=True)
    folder = safe_store.inside(root, book.folder(game.appid, game.name, account, taken))
    copy = book.copies.setdefault(game.appid, Copy())
    paths, row, whole, first, big = places(files), 0, True, True, out.big
    if len(files) < game.count and len(files) % PAGE_FILES == 0:
        whole = False                   # no file at all, or full pages and no next one: the page is built in another way, so this is no whole copy
        out.problems.append(f"{game.name}: {len(files)}/{game.count}")
        out.bad.add(game.appid)
    for f in files:
        if stopped():
            return False
        rel, known = paths[f.key], copy.files.get(f.key)
        if known is not None and known == (f.mark, rel) and f.at and os.path.isfile(_place(folder, rel)):     # without a date only the file itself tells
            out.old += 1
            step()
            continue
        if f.size > o["cl_file_mb"] * MB:
            out.big += 1
            step()
            continue
        if not first and rest():
            return False
        first, part = False, ""
        try:
            file = _place(folder, rel)
            os.makedirs(os.path.dirname(file), exist_ok=True)
            part = f"{file}{PART}"
            _drop(part)                 # a crash left it behind
            room = free(root) - o["cl_free_mb"] * MB if o["cl_free_mb"] else 1 << 62
            if room < f.size:
                out.full = True
                return False
            size = _receive(f.url, part, o["cl_file_mb"] * MB, room, stopped, opener)
            if size is None:
                return False
            ours = known is not None and known[1] == rel
            if store(folder, rel, part, f.at, o["cl_keep"], ours, now):
                out.done[game.appid] = out.done.get(game.appid, 0) + 1
                out.size += size
            else:
                out.old += 1
            copy.files[f.key] = (f.mark, rel)
            row = 0
        except TooBig:
            out.big += 1
        except (OSError, ValueError, http.client.HTTPException) as exc:
            if isinstance(exc, OSError) and exc.errno in NO_ROOM:
                out.full = True
                return False
            whole = False
            if isinstance(exc, urllib.error.HTTPError) and exc.code == 429:
                raise CloudError(LIMIT) from None
            # the text of the error may carry the address of the file, and that is as good as a key
            what = f"HTTP {exc.code}" if isinstance(exc, urllib.error.HTTPError) else os.strerror(exc.errno) if isinstance(exc, OSError) and exc.errno else exc.__class__.__name__
            out.problems.append(f"{game.name}: {f.name}: {what}")
            out.bad.add(game.appid)
            row += 1
            if row >= GIVE_UP:
                return False
        finally:
            if part:
                _drop(part)
            step()
    if whole:
        copy.at, copy.count, copy.size, copy.limit = now, game.count, game.size, o["cl_file_mb"] if out.big > big else 0
    return whole


# -- what the windows and the phone show ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One game."""
    appid: int
    name: str
    count: int = 0
    size: int = 0
    copied: float = 0.0         # when all of it was copied, 0 = never
    fresh: bool = False         # … and nothing has changed since, as far as Steam's list tells
    gone: bool = False          # no longer in the cloud, but there is a copy
    installed: bool = False


def rows_of(book: Book, o: Mapping[str, Any], installed: Collection[int]) -> list[Row]:
    out = []
    for g in book.games.values():
        copy = book.copies.get(g.appid)
        at = copy.at if copy is not None else 0.0
        out.append(Row(g.appid, g.name, g.count, g.size, at, bool(at) and copy is not None and (copy.count, copy.size) == (g.count, g.size), False, g.appid in installed))
    for appid, copy in book.copies.items():
        if appid not in book.games and copy.files:
            out.append(Row(appid, book.folders.get(appid, f"App {appid}"), copy.count, copy.size, copy.at, True, True, appid in installed))
    return ordered(out, o["cl_order"])


def ordered(rows: Iterable[Row], order: str) -> list[Row]:
    key: dict[str, Callable[[Row], Any]] = {SIZE: lambda r: -r.size, NAME: lambda r: 0, FILES: lambda r: -r.count, COPIED: lambda r: -r.copied}
    return sorted(rows, key=lambda r: (r.gone, key[order](r), r.name.casefold(), r.appid))


