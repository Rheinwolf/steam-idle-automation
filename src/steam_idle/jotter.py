"""The own notes about the games (v3.5.5): where did I stop, what is it worth to me – rules only, no window in here.

What a game *is* (finished, dropped, left lying …) is not kept here: the pile of shame has that already, see :mod:`shame_pile`.
One file in the data folder, ``jotter.json``::

    {"accounts": {"<SteamID64>": {"<appid>": {"at": 1798000000, "name": "…", "text": "…", "rating": 80, "pin": true}}}}

A note that was cleared stays as its time alone, so the other PC or an older copy does not bring it back.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping

from . import safe_store
from .play_history import UNKNOWN

NONE, START, STOP, BOTH = TELLS = ("none", "start", "stop", "both")
STARS, TEN, HUNDRED = SCALES = ("stars", "ten", "hundred")
CHANGED, NAME, RATING, HOURS = ORDERS = ("changed", "name", "rating", "hours")
CHOICES = {"jot_tell": (TELLS, NONE), "jot_scale": (SCALES, STARS), "jot_order": (ORDERS, CHANGED)}
SWITCHES = {"jot_pinned": False, "jot_known": False, "jot_desktop": True, "jot_phone": False}
# key: (default, least, most)
LIMITS = {"jot_after": (10, 0, 600), "jot_again": (60, 0, 1440), "jot_show": (300, 20, 1000)}
STEPS = {STARS: 10, TEN: 10, HUNDRED: 1}        # of the 100 points a rating is stored in
FILE_NAME = "jotter.json"
TEXT_MAX, NAME_MAX, TOP = 2000, 200, 100
NOTED, PINNED, RATED, OPEN, ALL = SHOWN = ("noted", "pinned", "rated", "open", "all")


def options_from(source: Any) -> dict[str, Any]:
    """All ``jot_*`` settings, checked. ``source`` = Settings or a dict."""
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
    games = get("jot_never", [])
    out["jot_never"] = sorted({a for a in games if _whole(a) and a}) if isinstance(games, (list, tuple, set)) else []
    return out


# -- one note --------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Note:
    at: int = 0                 # when it was changed last, 0 = there never was one
    name: str = ""              # of the game, it may leave the library
    text: str = ""
    rating: int = 0             # 1 to 100, 0 = none
    pin: bool = False

    @property
    def empty(self) -> bool:
        return not (self.text or self.rating or self.pin)


def _whole(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def whole(text: str) -> str:
    """One kind of line end, and nothing a file or a message chokes on."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = "".join(c for c in text if c in "\n\t" or c >= " " and c != "\x7f" and not "\ud800" <= c <= "\udfff")
    return text.strip()


def tidy(text: str) -> str:
    """The text as it is kept, not longer than allowed."""
    return whole(text)[:TEXT_MAX].rstrip()


def note_from(raw: Any) -> Note:
    raw = _dict(raw)
    text, name, rating = raw.get("text"), raw.get("name"), raw.get("rating")
    return Note(raw["at"] if _whole(raw.get("at")) else 0, name[:NAME_MAX] if isinstance(name, str) else "", tidy(text) if isinstance(text, str) else "",
                min(TOP, rating) if _whole(rating) else 0, raw.get("pin") is True)


def _raw(note: Note) -> dict[str, Any]:
    out: dict[str, Any] = {"at": note.at}
    if not note.empty:
        out |= {"name": note.name, "text": note.text, "rating": note.rating, "pin": note.pin}
    return out


# -- the file --------------------------------------------------------------------------------------------------
def clean(doc: Any) -> dict:
    """The file without anything that does not belong in it."""
    accounts = {}
    for sid, mine in _dict(_dict(doc).get("accounts")).items():
        notes = {k: note_from(v) for k, v in _dict(mine).items() if k.isascii() and k.isdigit()}
        accounts[str(sid)] = {k: _raw(n) for k, n in notes.items() if n.at or not n.empty}
    return {"accounts": accounts}


def _join(have: dict, new: Mapping[str, Any]) -> None:
    for key, note in new.items():
        if key not in have or note["at"] >= have[key]["at"]:
            have[key] = note


def combine(theirs: Any, ours: Any, newer: bool = True) -> dict:
    """Both sides together: of two notes about one game the later one counts. ``newer``: ours wins when both are of the same second."""
    a, b = (clean(theirs), clean(ours)) if newer else (clean(ours), clean(theirs))
    for sid, new in b["accounts"].items():
        _join(a["accounts"].setdefault(sid, {}), new)
    return a


def adopt(doc: dict, sid: str) -> dict:
    """What was written before the SteamID was known belongs to this person."""
    if sid != UNKNOWN and (old := doc["accounts"].pop(UNKNOWN, None)) is not None:
        _join(doc["accounts"].setdefault(sid, {}), old)
    return doc


def load(path: Path) -> dict:
    return clean(safe_store.read_json(path, default={}, expect=dict))


def save(path: Path, ours: dict, sid: str) -> dict:
    """Writes the notes together with those on the disk, and returns them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with safe_store.FileLock(path):
        disk = load(path)
        if safe_store.last_status(path) == safe_store.STATUS_LOCKED:      # what was read is the backup: it would replace what another PC has written since
            raise OSError("in use")
        doc = adopt(combine(disk, ours), sid)
        safe_store.atomic_write_json(path, doc)
    return doc


# -- the rating ------------------------------------------------------------------------------------------------
def step_of(rating: int, scale: str) -> int:
    """The step of the scale a stored rating belongs to, 0 = none. A rating never becomes "none" by rounding."""
    step = STEPS[scale]
    return max(1, (rating + step // 2) // step) if rating else 0


def steps(scale: str) -> range:
    return range(TOP // STEPS[scale] + 1)


def rating_text(rating: int, scale: str) -> str:
    """``★★★★½``, ``8/10`` or ``83/100``; empty for none."""
    n = step_of(rating, scale)
    if not n:
        return ""
    if scale == STARS:
        return "★" * (n // 2) + ("½" if n % 2 else "")
    return f"{n}/{TOP // STEPS[scale]}"


# -- the list --------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    appid: int
    name: str
    note: Note = Note()
    minutes: int = 0
    here: bool = True           # in the library
    state: str = ""             # what the pile of shame says, "" = it does not know (yet)
    by_hand: bool = False

    @property
    def line(self) -> str:
        """The first line with something in it."""
        return next((x.strip() for x in self.note.text.splitlines() if x.strip()), "")


def fits(row: Row, show: str) -> bool:
    n = row.note
    return {NOTED: bool(n.text), PINNED: n.pin, RATED: bool(n.rating), OPEN: not n.rating and row.state in ("done", "full"), ALL: True}[show]


def found(row: Row, words: Iterable[str]) -> bool:
    """Every word stands in the name or in the note."""
    text = f"{row.name}\n{row.note.text}".casefold()
    return all(w in text for w in words)


def ordered(rows: Iterable[Row], order: str) -> list[Row]:
    """Pinned games first, then as asked for."""
    keys = {CHANGED: lambda r: (-r.note.at if not r.note.empty else 0), NAME: lambda r: 0, RATING: lambda r: -r.note.rating, HOURS: lambda r: -r.minutes}
    return sorted(rows, key=lambda r: (not r.note.pin, keys[order](r), r.name.casefold(), r.appid))


def average(rows: Iterable[Row]) -> int:
    """The middle of all ratings, 0 = nothing is rated."""
    rated = [r.note.rating for r in rows if r.note.rating]
    return max(1, round(sum(rated) / len(rated))) if rated else 0


def shorten(text: str, most: int) -> str:
    """For a message: not longer than ``most``, cut between two words if there is a gap close by."""
    if len(text) <= most:
        return text
    head = text[:most - 1]
    gap = max(head.rfind(" "), head.rfind("\n"))
    return (head[:gap] if gap > most // 2 else head).rstrip() + "…"
