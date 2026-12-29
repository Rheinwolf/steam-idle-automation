"""Programs that start and end together with the games (v3.5.8): recording, voice chat, a mod manager – rules only, no window in here.

One file in the data folder, ``companions.json``::

    {"programs": {"<id>": {"at": 1798000000, "name": "OBS", "file": "C:\\…\\obs64.exe", "args": "", "folder": "", "process": "", "on": true,
                           "games": null, "never": [], "when": "start", "wait": 0, "end": "close", "small": false, "once": true}},
     "runs": {"<this PC>": [{"id": "<id>", "pids": [[4711, "133…"]], "game": 730, "at": 1798000000}]},
     "past": [{"at": 1798000000, "name": "OBS", "game": 730, "what": "started"}], "cleared": 0}

A program that was deleted stays as its time alone, so the other PC or an older copy does not bring it back. ``runs``: what this program
has started and has not closed yet; it survives a restart, so an open recording is still closed after an update. ``cleared``: when the
person emptied the past, so another PC that still has it in memory does not bring it back.
"""
from __future__ import annotations

import hashlib
import ntpath
import os
import posixpath
import re
import socket
import sys
import time
import uuid
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import safe_store

START, STOP = WHENS = ("start", "stop")                 # with the game | once the game is over
LEAVE, CLOSE, FORCE = ENDS = ("leave", "close", "force")
NONE, TROUBLE, ALL = TELLS = ("none", "trouble", "all")
STARTED, THERE, CLOSED, FORCED, STAYS, MISSING, DENIED, ADMIN, ARGS, BROKEN = WHATS = (
    "started", "there", "closed", "forced", "stays", "missing", "denied", "admin", "args", "broken")
BAD = frozenset((STAYS, MISSING, DENIED, ADMIN, ARGS, BROKEN))       # the person should hear of these
RUNNING, WAITING, READY, OFF, FAILED = ("running", "waiting", "ready", "off", "failed")

SWITCHES = {"comp_on": True, "comp_desktop": True, "comp_phone": False}
# key: (default, least, most)
LIMITS = {"comp_linger": (15, 0, 600), "comp_grace": (10, 1, 120), "comp_keep": (100, 0, 1000)}
CHOICES = {"comp_tell": (TELLS, TROUBLE)}
FILE_NAME = "companions.json"
DAY = 86400
PROGRAMS_MAX, NAME_MAX, PATH_MAX, ARGS_MAX, WAIT_MAX, PAST_MAX, PIDS_MAX = 50, 60, 1000, 2000, 600, 1000, 60
_LINK = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]+:")         # two letters at least: "C:" is a drive


def options_from(source: Any) -> dict[str, Any]:
    """All ``comp_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, on in SWITCHES.items():
        value = get(key, on)
        out[key] = value if isinstance(value, bool) else on
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, usual) in CHOICES.items():
        value = get(key, usual)
        out[key] = value if isinstance(value, str) and value in allowed else usual
    out["comp_never"] = list(ids_from(get("comp_never", [])))
    return out


def _whole(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def ids_from(value: Any) -> tuple[int, ...]:
    return tuple(sorted({a for a in value if _whole(a) and a})) if isinstance(value, (list, tuple, set)) else ()


def line(value: Any, most: int) -> str:
    """One line without anything a file or a command chokes on."""
    if not isinstance(value, str):
        return ""
    return "".join(c for c in value if c >= " " and c != "\x7f" and not "\ud800" <= c <= "\udfff").strip()[:most].strip()


# -- one program -----------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Program:
    at: int = 0                 # when it was changed last
    name: str = ""
    file: str = ""              # a program, a script, a shortcut, any other file, or a link such as "discord://"
    args: str = ""
    folder: str = ""            # it starts in there, "" = where the file is
    process: str = ""           # what the running program is called, when that is not the file
    on: bool = True
    games: Optional[tuple[int, ...]] = None     # None = every game
    never: tuple[int, ...] = ()                 # … but not these
    when: str = START
    wait: int = 0               # seconds before it starts
    end: str = CLOSE            # what happens to it after the game; only for START
    small: bool = False         # minimized, Windows only
    once: bool = True           # not when it is running already

    @property
    def link(self) -> bool:
        return is_link(self.file)

    def fits(self, appid: int) -> bool:
        return appid not in self.never and (self.games is None or appid in self.games)


def is_link(file: str) -> bool:
    return bool(_LINK.match(file))


def base(path: str) -> str:
    """The last part of a path; the file may have been written on the other system."""
    return ntpath.basename(path) if "\\" in path or ntpath.splitdrive(path)[0] else posixpath.basename(path)


def name_of(file: str) -> str:
    """What a program is called as long as nobody has named it."""
    if is_link(file):
        return line(file.split(":", 1)[0], NAME_MAX)
    head, tail = ntpath.splitext(base(file))
    return line(head or tail, NAME_MAX)


def process_of(p: Program) -> str:
    """The name to look for among the running programs, "" = it cannot be told."""
    if p.process:
        return p.process
    if p.link or p.file.lower().endswith((".lnk", ".bat", ".cmd", ".sh", ".desktop", ".url", ".app")):
        return ""
    return base(p.file)


def program_from(raw: Any) -> Program:
    raw = _dict(raw)

    def one_of(key: str, allowed: Iterable[str], usual: str) -> str:
        return raw[key] if isinstance(raw.get(key), str) and raw[key] in allowed else usual

    def switch(key: str, usual: bool) -> bool:
        return raw[key] if isinstance(raw.get(key), bool) else usual

    file = line(raw.get("file"), PATH_MAX).strip('"').strip()
    process = base(line(raw.get("process"), NAME_MAX * 2))
    games = raw.get("games")
    return Program(raw["at"] if _whole(raw.get("at")) else 0, line(raw.get("name"), NAME_MAX) or name_of(file), file, line(raw.get("args"), ARGS_MAX),
                   line(raw.get("folder"), PATH_MAX).strip('"').strip(), process, switch("on", True), ids_from(games) if isinstance(games, (list, tuple)) else None,
                   ids_from(raw.get("never")), one_of("when", WHENS, START), min(WAIT_MAX, raw["wait"]) if _whole(raw.get("wait")) else 0,
                   one_of("end", ENDS, CLOSE), switch("small", False), switch("once", True))


def raw_of(p: Program) -> dict[str, Any]:
    out = asdict(p)
    out["games"], out["never"] = None if p.games is None else list(p.games), list(p.never)
    return out


# -- what was started, and what happened -----------------------------------------------------------------------
@dataclass(frozen=True)
class Run:
    id: str
    pids: tuple[tuple[int, str], ...] = ()      # number and when it was created: numbers are given out again
    game: int = 0               # 0 = started by hand, then only the person ends it
    at: int = 0


@dataclass(frozen=True)
class Past:
    at: int
    name: str
    game: int
    what: str


def run_from(raw: Any) -> Optional[Run]:
    raw = _dict(raw)
    if not isinstance(raw.get("id"), str) or not isinstance(raw.get("pids"), (list, tuple)):
        return None
    pids = tuple((p[0], p[1]) for p in raw["pids"][:PIDS_MAX] if isinstance(p, (list, tuple)) and len(p) == 2 and _whole(p[0]) and p[0] > 1 and isinstance(p[1], str) and p[1])
    return Run(raw["id"], pids, raw["game"] if _whole(raw.get("game")) else 0, raw["at"] if _whole(raw.get("at")) else 0)


def past_from(raw: Any) -> Optional[Past]:
    raw = _dict(raw)
    if not _whole(raw.get("at")) or not isinstance(raw.get("what"), str) or raw["what"] not in WHATS:
        return None
    return Past(raw["at"], line(raw.get("name"), NAME_MAX), raw["game"] if _whole(raw.get("game")) else 0, raw["what"])


def this_pc() -> str:
    """Two PCs may share the folder, and neither may touch what only runs on the other. Not a name anybody can read."""
    return hashlib.sha256(f"{socket.gethostname().split('.')[0]}|{sys.platform}".encode("utf-8", "replace")).hexdigest()[:16]


def new_id() -> str:
    return uuid.uuid4().hex[:12]


# -- the file --------------------------------------------------------------------------------------------------
def clean(doc: Any) -> dict:
    """The file without anything that does not belong in it."""
    doc, programs = _dict(doc), {}
    for key, raw in _dict(doc.get("programs")).items():
        if re.fullmatch(r"[0-9a-f]{6,32}", str(key)):
            p = program_from(raw)
            programs[str(key)] = raw_of(p) if p.file else {"at": p.at}
    runs = {str(pc): [asdict(r) for r in map(run_from, mine) if r is not None] for pc, mine in _dict(doc.get("runs")).items() if isinstance(mine, list)}
    past = doc.get("past") if isinstance(doc.get("past"), list) else []
    cleared = doc["cleared"] if _whole(doc.get("cleared")) and doc["cleared"] < time.time() + DAY else 0      # a clock that ran ahead must not keep the past empty for years
    out = {"programs": programs, "runs": {pc: mine for pc, mine in runs.items() if mine},
           "past": [asdict(x) for x in map(past_from, past) if x is not None and x.at > cleared][-PAST_MAX:]}
    return out | {"cleared": cleared} if cleared else out


def combine(theirs: Any, ours: Any, newer: bool = True) -> dict:
    """Both sides together: of two copies of one program the later one counts. ``newer``: ours wins when both are of the same second."""
    a, b = (clean(theirs), clean(ours)) if newer else (clean(ours), clean(theirs))
    for key, new in b["programs"].items():
        if key not in a["programs"] or new["at"] >= a["programs"][key]["at"]:
            a["programs"][key] = new
    a["runs"] |= b["runs"]
    seen, past = set(), []
    for x in (*a["past"], *b["past"]):
        if (mark := tuple(x.values())) not in seen:
            seen.add(mark)
            past.append(x)
    if cleared := max(a.get("cleared", 0), b.get("cleared", 0)):
        a["cleared"] = cleared
    a["past"] = sorted((x for x in past if x["at"] > cleared), key=lambda x: x["at"])[-PAST_MAX:]
    return a


def load(path: Path) -> dict:
    return clean(safe_store.read_json(path, default={}, expect=dict))


def save(path: Path, ours: dict, pc: str, keep: int) -> dict:
    """Writes the programs together with those on the disk, and returns them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        disk = load(path)
        if safe_store.last_status(path) == safe_store.STATUS_LOCKED:      # what was read is the backup: it would replace what another PC has written since
            raise OSError("in use")
        doc = combine(disk, ours)
        if pc not in ours["runs"]:
            doc["runs"].pop(pc, None)
        doc["past"] = doc["past"][-keep:] if keep else []
        safe_store.atomic_write_json(path, doc)
    return doc


# -- which program for which game ------------------------------------------------------------------------------
def wanted_by(p: Program, playing: Iterable[int]) -> int:
    """The game this program belongs to right now, 0 = none."""
    return next((a for a in sorted(playing) if p.fits(a)), 0)


def ordered(programs: Mapping[str, Program]) -> list[tuple[str, Program]]:
    return sorted(programs.items(), key=lambda x: (x[1].name.casefold(), x[0]))


def with_game(p: Program, appid: int, on: bool) -> Program:
    """The program with or without this game."""
    if on:
        games = None if p.games is None else tuple(sorted({*p.games, appid}))
        return replace(p, games=games, never=tuple(a for a in p.never if a != appid))
    if p.games is None:
        return replace(p, never=tuple(sorted({*p.never, appid})))
    return replace(p, games=tuple(a for a in p.games if a != appid))


def same_name(a: str, b: str) -> bool:
    """Linux keeps "Discord" and "discord" apart, Windows does not; for finding a program neither matters, and nobody types ".exe"."""
    a, b = (x.casefold().removesuffix(".exe") for x in (a, b))
    return bool(a) and a == b


def bad_file(p: Program) -> str:
    """Why this program can never start, "" = it looks all right. Without a look at the disk."""
    if not p.file:
        return MISSING
    if not p.link and not (os.path.isabs(p.file) or ntpath.isabs(p.file)):
        return MISSING
    return ""
