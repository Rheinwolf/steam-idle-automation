"""Steam's launch options of every game (v3.5.0): read, change and remember them. Only the rules, no thread and no window.

They stand in ``userdata/<account>/config/localconfig.vdf`` on this PC and nowhere else: a new PC or a fresh Steam starts without
them. Steam keeps that file in memory and writes it when it quits, so a change only lasts when Steam is closed at that moment.
The file holds a lot more than this. Therefore only the one line is touched, never the rest, and the result is read again before
it takes the place of the old file.
"""
from __future__ import annotations

import os
import re
import secrets
import shutil
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import safe_store

FILE_NAME = "launch_options.json"
BACKUPS = "launch_backups"              # folder with copies of Steam's file, from before each change
PATH = ("userlocalconfigstore", "software", "valve", "steam", "apps")
KEY = "launchoptions"
COMMAND = "%command%"

ORDERS = NAME, HOURS, CHANGED = ("name", "hours", "changed")
HERE, OUTSIDE = "here", "outside"       # who made a change: this program, or Steam and everybody else
SET, ADD, REMOVE = HOWS = ("set", "add", "remove")
# what looks wrong; texts: "lo_hint_<code>"
QUOTE, TWICE, LONELY, LINUX = HINTS = ("quote", "twice", "command", "linux")
NOFILE, CHANGED_FILE, WRITE, RUNNING = "nofile", "changed", "write", "running"     # texts: "lo_err_<code>"

SWITCHES = {"lo_on": True, "lo_auto": True, "lo_notice": True, "lo_hints": True, "lo_tools": False, "lo_desktop": True}
# key: (default, least, most)
LIMITS = {"lo_minutes": (60, 5, 1440), "lo_wait": (10, 0, 120), "lo_keep": (365, 0, 3650), "lo_backups": (10, 1, 50)}
TEMPLATES = ("-novid -nojoy", "-windowed -noborder", "gamemoderun %command%")
TEXT_MAX, TEMPLATE_MAX, HISTORY_MAX = 4000, 40, 3000
LOST_MANY = 3                           # so many games lose their options at once: nobody does that by hand


def tidy(text: Any) -> str:
    """One line without anything invisible, as Steam's own field allows it."""
    if not isinstance(text, str):
        return ""
    text = re.sub(r"[\ud800-\udfff]", "\ufffd", text)             # half a character cannot be written anywhere
    return re.sub(r"[\x00-\x1f\x7f\u2028\u2029]+", " ", text).strip()[:TEXT_MAX].rstrip()


def options_from(source: Any) -> dict[str, Any]:
    """All ``lo_*`` settings, checked. ``source`` = Settings or a map."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (standard, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(get(key, standard))))
        except (TypeError, ValueError, OverflowError):
            out[key] = standard
    order = get("lo_order", NAME)
    out["lo_order"] = order if order in ORDERS else NAME
    lines = get("lo_templates", list(TEMPLATES))
    out["lo_templates"] = list(dict.fromkeys(filter(None, map(tidy, lines))))[:TEMPLATE_MAX] if isinstance(lines, (list, tuple)) else list(TEMPLATES)
    return out


# -- Steam's file --------------------------------------------------------------------------------------
class LaunchError(Exception):
    """``code``: nofile, changed, write, running"""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(f"{code} {detail}".strip())
        self.code = code


@dataclass
class _App:
    inside: int                         # right behind its "{"
    line: tuple[int, int] = (0, 0)      # the whole pair, name and value
    value: tuple[int, int] = (0, 0)     # the value with its quotes
    text: Optional[str] = None


_TOKEN = re.compile(r'"((?:\\.|[^"\\])*)"|([{}])|(//[^\n]*)|(\[[^\]\n]*\])|([^\s{}"]+)', re.S)
_UNESCAPE = {"n": "\n", "t": "\t", "r": "\r"}


def _plain(raw: str) -> str:
    return re.sub(r"\\(.)", lambda m: _UNESCAPE.get(m[1], m[1]), raw, flags=re.S) if "\\" in raw else raw


def _quoted(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _scan(text: str) -> tuple[int, dict[int, _App]]:
    """Where the block of the games ends, and the place of every game in it."""
    path: list[str] = []
    apps: dict[int, _App] = {}
    key: Optional[tuple[str, int]] = None
    here: Optional[_App] = None
    end = last = 0
    if text.startswith("\ufeff"):
        last = 1
    for m in _TOKEN.finditer(text, last):
        if text[last:m.start()].strip():
            raise LaunchError(CHANGED_FILE, f"at {last}")
        last = m.end()
        if m[3] is not None or m[4] is not None:
            continue                                    # a remark, or a condition behind a value
        if m[2] == "{":
            if key is None:
                raise LaunchError(CHANGED_FILE, "block without a name")
            path.append(key[0].casefold())
            key = None
            if len(path) == len(PATH) + 1 and tuple(path[:-1]) == PATH and path[-1].isdecimal():
                here = apps.setdefault(int(path[-1]), _App(m.end()))
        elif m[2] == "}":
            if key is not None or not path:
                raise LaunchError(CHANGED_FILE, "block closed too early")
            if tuple(path) == PATH:
                end = end or m.start()
            path.pop()
            if len(path) == len(PATH):
                here = None
        elif key is None:
            key = (_plain(m[1]) if m[1] is not None else m[5], m.start())
        else:
            if here is not None and here.text is None and len(path) == len(PATH) + 1 and key[0].casefold() == KEY:
                here.text = _plain(m[1]) if m[1] is not None else m[5]
                here.line, here.value = (key[1], m.end()), (m.start(), m.end())
            key = None
    if text[last:].strip("\0 \t\r\n") or path or key is not None or not end:
        raise LaunchError(CHANGED_FILE, "the file ends too early" if path else "no games in it")
    return end, apps


def read(text: str) -> dict[int, str]:
    """AppID: its launch options. Games without any are left out."""
    return {appid: found for appid, app in _scan(text)[1].items() if (found := tidy(app.text))}


def edit(text: str, wanted: Mapping[int, str]) -> str:
    """The same file with other launch options for these games. ``""`` takes the line away."""
    end, apps = _scan(text)
    nl = "\r\n" if "\r\n" in text else "\n"
    cuts: list[tuple[int, int, str]] = []
    fresh = ""
    for appid, options in wanted.items():
        app, options = apps.get(appid), tidy(options)
        if app is None:
            if options:
                tab = "\t" * len(PATH)
                fresh += f'{tab}"{appid}"{nl}{tab}{{{nl}{tab}\t"LaunchOptions"\t\t{_quoted(options)}{nl}{tab}}}{nl}'
        elif app.text is None:
            if options:
                cuts.append((app.inside, app.inside, f'{nl}{chr(9) * (len(PATH) + 1)}"LaunchOptions"\t\t{_quoted(options)}'))
        elif options:
            cuts.append((*app.value, _quoted(options)))
        else:
            start, stop = app.line
            row = text.rfind("\n", 0, start) + 1
            tail = re.compile(r"[ \t]*\r?\n").match(text, stop)
            cuts.append((row, tail.end(), "") if tail and not text[row:start].strip() else (start, stop, ""))
    if fresh:
        row = text.rfind("\n", 0, end) + 1
        cuts.append((row, row, fresh) if not text[row:end].strip() else (end, end, nl + fresh))
    for start, stop, new in sorted(cuts, reverse=True):
        text = text[:start] + new + text[stop:]
    return text


def config_path(steam: Path, account: int) -> Path:
    return Path(steam) / "userdata" / str(account) / "config" / "localconfig.vdf"


def _load(path: Path) -> tuple[bytes, str]:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise LaunchError(NOFILE, exc.__class__.__name__) from exc
    return raw, raw.decode("utf-8", "surrogateescape")


def read_file(path: Path) -> dict[int, str]:
    return read(_load(path)[1])


def write_file(path: Path, wanted: Mapping[int, str], backups: Path, keep: int, now: Optional[float] = None) -> dict[int, str]:
    """Change Steam's file. Steam has to be closed. Returns what stood there before, for the games in ``wanted``."""
    path = Path(os.path.realpath(path))
    raw, text = _load(path)
    before = read(text)
    after = {k: v for k, v in {**before, **{a: tidy(o) for a, o in wanted.items()}}.items() if v}
    if before == after:
        return {a: before.get(a, "") for a in wanted}
    new = edit(text, wanted)
    if read(new) != after:
        raise LaunchError(CHANGED_FILE, "the result is not what was wanted")
    tmp = path.with_name(f"{path.name}.{secrets.token_hex(4)}.tmp")
    try:
        _back_up(raw, backups, path.parent.parent.name, keep, time.time() if now is None else now)
        with open(tmp, "wb") as fh:
            fh.write(new.encode("utf-8", "surrogateescape"))
            fh.flush()
            os.fsync(fh.fileno())
        shutil.copymode(path, tmp)
        if tmp.read_bytes() != new.encode("utf-8", "surrogateescape") or path.read_bytes() != raw:
            raise LaunchError(WRITE, "somebody else has written")
        os.replace(tmp, path)
    except OSError as exc:
        raise LaunchError(WRITE, exc.__class__.__name__) from exc
    finally:
        tmp.unlink(missing_ok=True)
    return {a: before.get(a, "") for a in wanted}


def _back_up(raw: bytes, folder: Path, account: str, keep: int, now: float) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    stem = f"localconfig-{account}-{time.strftime('%Y%m%d-%H%M%S', time.localtime(now))}"
    target, n = folder / f"{stem}.vdf", 1
    while target.exists():
        n += 1
        target = folder / f"{stem}-{n}.vdf"
    target.touch(mode=0o600)                # there may be a password in it
    with open(target, "wb") as fh:
        fh.write(raw)
        fh.flush()
        os.fsync(fh.fileno())
    copies = sorted(folder.glob(f"localconfig-{account}-*.vdf"), key=lambda p: (p.stat().st_mtime_ns, p.name))
    for old in copies[:-keep]:
        if old != target:
            old.unlink(missing_ok=True)


# -- the words in it -----------------------------------------------------------------------------------
_WORD = re.compile(r'(?:"[^"]*"|[^\s"]|"[^"]*$)+')
_LINUX = re.compile(r"(?i)(?:^|[\s/])(?:gamemoderun|mangohud|gamescope|prime-run|obs-gamecapture|PROTON_\w+=|DXVK_\w+=|WINE\w*=|MANGOHUD=|LD_PRELOAD=|__GL\w*=|RADV_\w+=|SDL_VIDEODRIVER=)")
_ASSIGN = re.compile(r"^[A-Za-z_]\w*=")
# a value goes on until the space behind it, also through quotes; an open quotation mark reaches to the end
_VALUE = r"""(?: "(?:\\.|[^"\\])*(?:"|$) | '[^']*(?:'|$) | [^\s"'] )+"""
_SECRET = re.compile(rf"""(?ix) ( (?<![\w.+-]) [\w.+-]* (?: passw | passphrase | pwd | token | secret | credential | api_?key | auth_?(?:key|code|ticket) | cd_?key | (?:access|license|private|product|serial)_?key
                          | setsteamaccount ) [\w.-]* | (?<!\S)["']?[+-]{{1,2}}(?:pass|pw|key|auth|serial) )
                         (?: ( ["']? \s*[=:]\s* ) {_VALUE} | ( ["']? \s+ ) (?![+-]\w|%command%) {_VALUE} )""")
_LOGIN = re.compile(rf'(?ix) ( (?<!\S)[+-]{{1,2}}login\s+ ) {_VALUE} (\s+) (?![+-]\w|%command%) {_VALUE}')
_ADDRESS = re.compile(r"(?i)(\b[a-z][\w+.-]*://[^\s/:@]*:)[^\s/@]+(?=@)")          # https://name:password@example.org


def words(text: str) -> list[str]:
    return _WORD.findall(text)


def hints(text: str, platform: str) -> tuple[str, ...]:
    """What looks like a slip. Only hints: the game alone knows what it understands."""
    if not text:
        return ()
    out, parts = [], words(text)
    if text.replace('\\"', "").count('"') % 2:
        out.append(QUOTE)
    for side in text.split(COMMAND):                    # what belongs to a helper in front of the game may stand behind it as well
        dashes = [w.casefold() for w in words(side) if w.startswith("-") and w.strip("-")]
        if len(dashes) != len(set(dashes)):
            out.append(TWICE)
            break
    if COMMAND not in text and (re.search(r"(?i)%?\bcommand%|%command\b", text) or parts and _ASSIGN.match(parts[0]) or _LINUX.search(text)):
        out.append(LONELY)
    if platform == "win32" and _LINUX.search(text):
        out.append(LINUX)
    return tuple(out)


def mask(text: str) -> str:
    """Without passwords and keys: what a phone and the log may see."""
    return _ADDRESS.sub(r"\1••••", _SECRET.sub(lambda m: m[1] + (m[2] or m[3]) + "••••", _LOGIN.sub(r"\1••••\2••••", text)))


def _find(parts: list[str], wanted: list[str]) -> int:
    low, find = [p.casefold() for p in parts], [w.casefold() for w in wanted]
    return next((i for i in range(len(low) - len(find) + 1) if low[i:i + len(find)] == find), -1) if find else -1


def _groups(parts: list[str]) -> list[list[str]]:
    """Every option with what belongs to it: ``-w 1280 -novid`` are two."""
    out: list[list[str]] = []
    for word in parts:
        if out and not re.match(r"[-+](?!\d)", word):
            out[-1].append(word)
        else:
            out.append([word])
    return out


def _more(old: list[str], new: list[str]) -> list[str]:
    """What of the new options is not there yet."""
    return [word for group in _groups(new) if _find(old, group) < 0 for word in group]


def _front(old: list[str], new: list[str]) -> list[str]:
    """In front of the game stand first the variables, then the helpers: ``gamemoderun PROTON_LOG=1 %command%`` starts nothing."""
    def split(parts: list[str]) -> tuple[list[str], list[str]]:
        n = next((i for i, word in enumerate(parts) if not _ASSIGN.match(word)), len(parts))
        return parts[:n], parts[n:]
    (has, first), (wants, front) = split(old), split(new)
    return [*has, *(w for w in wants if w not in has), *(front if _find(first, front) < 0 else ()), *first]


def change(old: str, how: str, text: str) -> str:
    """``set``: this and nothing else. ``add``: this as well, unless it is there. ``remove``: without this."""
    text = tidy(text)
    if how == SET or not text:
        return text if how == SET else old
    if how == REMOVE:
        parts = words(old)
        front, _command, behind = text.rpartition(COMMAND)
        for gone in [words(front), *([words(behind)] if _find(parts, words(behind)) >= 0 else _groups(words(behind)))]:
            while (at := _find(parts, gone)) >= 0:
                del parts[at:at + len(gone)]
        if parts == words(old):
            return old
        return " ".join(parts[1:] if parts[:1] == [COMMAND] else parts)
    if COMMAND not in text:
        return tidy(" ".join(filter(None, (old, " ".join(_more(words(old), words(text)))))))
    front, behind = text.split(COMMAND, 1)                  # it wants to stand around the game
    first, rest = old.split(COMMAND, 1) if COMMAND in old else ("", old)
    return tidy(" ".join(filter(None, (*_front(words(first), words(front)), COMMAND, rest.strip(), *_more(words(rest), words(behind))))))


# -- the notes -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Change:
    at: float
    appid: int
    old: str
    new: str
    who: str = HERE

    @property
    def lost(self) -> bool:
        return self.who == OUTSIDE and bool(self.old) and not self.new


@dataclass
class Book:
    """What is known about one Steam account. ``at`` 0 = its file was never read."""
    at: float = 0.0
    last: dict[int, str] = field(default_factory=dict)
    planned: dict[int, str] = field(default_factory=dict)       # waits until Steam is closed
    history: list[Change] = field(default_factory=list)         # the oldest first


@dataclass(frozen=True)
class Row:
    appid: int
    name: str
    text: str                   # as it stands in Steam's file
    planned: Optional[str]      # as it will be, None = no change waits
    minutes: int
    hints: tuple[str, ...]
    changed: float              # 0 = unknown
    foreign: bool = False       # not in the library

    @property
    def shown(self) -> str:
        return self.text if self.planned is None else self.planned


def notice(book: Book, now_there: Mapping[int, str], now: float, keep: bool = True) -> list[Change]:
    """Steam's file was read. Returns what somebody else has changed since the last time."""
    found = [] if not book.at else [Change(now, a, book.last.get(a, ""), now_there.get(a, ""), OUTSIDE)
                                    for a in sorted({*book.last, *now_there}) if book.last.get(a, "") != now_there.get(a, "")]
    book.at, book.last = now, dict(now_there)
    book.planned = {a: o for a, o in book.planned.items() if o != now_there.get(a, "")}
    if keep:
        book.history += found
    return found


def lost_together(found: Iterable[Change], left: Mapping[int, str]) -> list[Change]:
    """Options that vanished like after a new PC, not like somebody who has cleaned up one game."""
    lost = [c for c in found if c.lost]
    return lost if len(lost) >= LOST_MANY or lost and not left else []


def written(book: Book, before: Mapping[int, str], wanted: Mapping[int, str], now: float) -> None:
    """These changes stand in Steam's file now."""
    for appid, new in wanted.items():
        old = before.get(appid, "")
        if old != new:
            book.history.append(Change(now, appid, old, new))
        book.last.pop(appid, None)
        if new:
            book.last[appid] = new
        if book.planned.get(appid) == new:          # otherwise somebody has changed their mind meanwhile
            del book.planned[appid]
    book.at = now


def prune(book: Book, days: int, now: float) -> None:
    book.history = [c for c in book.history if not days or c.at >= now - days * 86_400][-HISTORY_MAX:]


def missing(book: Book) -> dict[int, str]:
    """Games that lost their options outside of this program and have none since: what they had last."""
    out: dict[int, str] = {}
    for c in book.history:
        if c.lost:
            out[c.appid] = c.old
        else:
            out.pop(c.appid, None)
    return {a: o for a, o in out.items() if not book.last.get(a) and a not in book.planned}


# -- the file with the notes ---------------------------------------------------------------------------
def _texts(value: Any, empty: bool = False) -> dict[int, str]:
    return {int(a): tidy(o) for a, o in value.items() if str(a).isdecimal() and isinstance(o, str) and (empty or tidy(o))} if isinstance(value, dict) else {}


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e11 else 0.0


def book_from(value: Any) -> Book:
    if not isinstance(value, dict):
        return Book()
    history = []
    for entry in value.get("history") if isinstance(value.get("history"), list) else []:
        if isinstance(entry, list) and len(entry) == 5 and _number(entry[0]) and isinstance(entry[1], int) and all(isinstance(x, str) for x in entry[2:]) and entry[4] in (HERE, OUTSIDE):
            history.append(Change(_number(entry[0]), entry[1], tidy(entry[2]), tidy(entry[3]), entry[4]))
    return Book(_number(value.get("at")), _texts(value.get("last")), _texts(value.get("planned"), True), sorted(history, key=lambda c: c.at))


def books_from(value: Any) -> dict[str, Book]:
    accounts = value.get("accounts") if isinstance(value, dict) else None
    return {str(k): book_from(v) for k, v in accounts.items() if str(k).isdecimal()} if isinstance(accounts, dict) else {}


def books_to(books: Mapping[str, Book]) -> dict[str, Any]:
    return {"version": 1, "accounts": {k: {"at": b.at, "last": {str(a): o for a, o in b.last.items()}, "planned": {str(a): o for a, o in b.planned.items()},
                                           "history": [[c.at, c.appid, c.old, c.new, c.who] for c in b.history]} for k, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, account: str, book: Book) -> None:
    """Only this account: another window may know more about the others."""
    with safe_store.FileLock(path):
        safe_store.atomic_write_json(path, books_to({**load(path), account: book}))


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: the options of the side that looked last, the changes of both."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if second.at > first.at or second.at == first.at and newer:
            first, second = second, first
        out[account] = replace(first, planned={**{k: v for k, v in second.planned.items() if v != first.last.get(k, "")}, **first.planned},
                               history=sorted({*first.history, *second.history}, key=lambda c: (c.at, c.appid))[-HISTORY_MAX:])
    return books_to(out)
