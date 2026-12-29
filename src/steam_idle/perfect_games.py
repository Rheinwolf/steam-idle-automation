"""Games that were at 100 % and are not any more (v3.2.0) – no window in here.

A developer adds achievements to a game that was finished long ago, and nobody says so: the game quietly drops
out of the number of perfect games. This module remembers which games were perfect and with how many
achievements, and compares that with what Steam says now. Kept in ``perfect_games.json``, per Steam account.

Two things can happen. ``new``: there are more achievements than before. ``gone``: achievements were taken away
from the person (the developer has reset or replaced them). The second one could also be a hiccup of Steam, so it
only counts when Steam says it twice, and never when Steam claims that nothing at all is unlocked: that is what
a private profile looks like. ``old`` are games this program had ticked off before it began to watch and that have
open achievements today; nobody knows since when, so they are listed but never reported.
"""
from __future__ import annotations

import threading
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Collection, Iterable, Mapping, Optional

from . import safe_store

FILE = "perfect_games.json"
VERSION = 1
NEW, GONE, BACK = NOTICES = ("new", "gone", "back")
OLD = "old"
KINDS = (NEW, GONE, OLD)
RUN, WAIT, HAND = AGAIN = ("run", "wait", "hand")     # when the achievements mode takes such a game again
DAY = 86400.0
ROWS_MAX = 2000

SWITCHES = {"perfect_on": True, "perfect_family": False, "perfect_desktop": True, "perfect_phone": True}
# key: (default, lowest, highest)
LIMITS = {"perfect_hours": (12, 1, 168), "perfect_min": (1, 1, 100), "perfect_wait_days": (7, 1, 90),
          "perfect_keep_days": (365, 0, 3650)}
CHOICES = {"perfect_again": (AGAIN, RUN)}
TELL = (NEW, GONE)


def options_from(source: Any) -> dict[str, Any]:
    """All ``perfect_*`` settings, checked. ``source`` = Settings or a dict."""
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
    value = get("perfect_tell", TELL)
    out["perfect_tell"] = [n for n in NOTICES if n in value] if isinstance(value, (list, tuple)) else list(TELL)
    return out


def _whole(value: Any) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e15 else 0


@dataclass
class Lost:
    """One game that was at 100 %. ``before``: its achievements back then, ``at``: when it was noticed."""
    appid: int
    name: str = ""
    kind: str = NEW
    before: int = 0
    total: int = 0
    unlocked: int = 0
    at: float = 0.0
    back: float = 0.0           # at 100 % again since
    free: float = 0.0           # the achievements mode may take it since
    muted: bool = False

    @property
    def missing(self) -> int:
        return max(0, self.total - self.unlocked)

    @classmethod
    def read(cls, raw: Any) -> Optional["Lost"]:
        if not isinstance(raw, dict) or not _whole(raw.get("appid")) or raw.get("kind") not in KINDS:
            return None
        return cls(name=" ".join(str(raw.get("name") or "").split())[:200], kind=raw["kind"], muted=raw.get("muted") is True,
                   **{key: _whole(raw.get(key)) for key in ("appid", "before", "total", "unlocked")},
                   **{key: float(_whole(raw.get(key))) for key in ("at", "back", "free")})


@dataclass
class Book:
    """What is known about one account."""
    good: float = 0.0           # when Steam answered last, 0 = never
    perfect: Any = None         # appid: achievements it had when it was seen at 100 %
    lost: Any = None            # appid: Lost
    doubt: Any = None           # games Steam called reset once; it has to say so twice

    def __post_init__(self) -> None:
        self.perfect, self.lost, self.doubt = dict(self.perfect or {}), dict(self.lost or {}), set(self.doubt or ())

    def look(self, found: Mapping[int, tuple[int, int]], names: Mapping[int, str], ticked: Collection[int],
             now: float) -> list[Lost]:
        """Compare with Steam's numbers. Returns what is news; an entry with ``back`` is good news.

        ``ticked``: games this program had finished before; only asked at the first look."""
        first, news, doubt = not self.good, [], set()
        for appid, (have, total) in found.items():
            if total <= 0:
                continue
            row, was = self.lost.get(appid), self.perfect.get(appid)
            if have >= total:
                self.perfect[appid] = total
                if row is not None and not row.back:
                    row.back, row.total, row.unlocked, row.free = now, total, total, 0.0
                    news.append(row)
                continue
            if row is not None and not row.back:        # still open: keep the numbers, more of them is news
                more = total > row.total and row.kind != OLD
                row.total, row.unlocked = total, have
                if more:
                    row.free, row.at = 0.0, now
                    news.append(row)
                continue
            if was is None:
                if first and have > 0 and appid in ticked:
                    self.lost[appid] = Lost(appid, names.get(appid, ""), OLD, have, total, have, now)
                continue
            if have == 0 or (have < was and appid not in self.doubt):
                doubt.update([appid] if have else ())
                continue
            row = Lost(appid, names.get(appid, ""), NEW if total > was else GONE, was, total, have, now,
                       muted=row.muted if row is not None else False)
            self.lost[appid] = row
            news.append(row)
        self.doubt, self.good = doubt, now
        for appid, row in self.lost.items():
            row.name = names.get(appid) or row.name
        return news

    def own_doing(self, appid: int, have: int, total: int) -> bool:
        """The person has locked achievements by hand: that is no loss to report."""
        if have < total and total <= self.perfect.get(appid, 0):
            del self.perfect[appid]
            return True
        return False

    def forget(self, days: int, now: float) -> None:
        """Games that are at 100 % again leave the list after a while (0 = never)."""
        if days:
            self.lost = {a: r for a, r in self.lost.items() if not r.back or now - r.back < days * DAY}
        if len(self.lost) > ROWS_MAX:
            keep = sorted(self.lost.values(), key=lambda r: (r.back > 0, -max(r.at, r.back)))[:ROWS_MAX]
            self.lost = {r.appid: r for r in keep}

    def due(self, opts: Mapping[str, Any], now: float) -> list[int]:
        """Games the achievements mode may take again now."""
        how = opts["perfect_again"]
        if how == HAND:
            return []
        wait = opts["perfect_wait_days"] * DAY if how == WAIT else 0.0
        return [r.appid for r in self.lost.values()
                if not r.back and not r.free and r.kind != OLD and now - r.at >= wait]

    def rows(self) -> list[Lost]:
        """Open ones first, the newest on top."""
        return sorted(self.lost.values(), key=lambda r: (r.back > 0, r.kind == OLD, -max(r.at, r.back), r.name.casefold()))

    def to_dict(self) -> dict:
        return {"good": int(self.good), "perfect": {str(a): t for a, t in sorted(self.perfect.items())},
                "lost": [asdict(r) for r in self.rows()], "doubt": sorted(self.doubt)}

    @classmethod
    def read(cls, raw: Any) -> "Book":
        raw = raw if isinstance(raw, dict) else {}
        perfect, lost, doubt = raw.get("perfect"), raw.get("lost"), raw.get("doubt")
        rows = [Lost.read(r) for r in lost] if isinstance(lost, list) else []
        return cls(float(_whole(raw.get("good"))),
                   {int(a): _whole(t) for a, t in perfect.items() if str(a).isdecimal() and _whole(t)} if isinstance(perfect, dict) else {},
                   {r.appid: r for r in rows if r is not None},
                   {_whole(a) for a in doubt} - {0} if isinstance(doubt, list) else set())


def worth_telling(opts: Mapping[str, Any], news: Iterable[Lost]) -> list[Lost]:
    out = []
    for r in news:
        kind = BACK if r.back else r.kind
        if r.muted or kind not in opts["perfect_tell"] or kind == NEW and r.total - r.before < opts["perfect_min"]:
            continue
        out.append(r)
    return out


# -- the file ----------------------------------------------------------------------------------------
def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, dict) else None
    return {str(k): Book.read(v) for k, v in accounts.items()} if isinstance(accounts, dict) else {}


def books_to(books: Mapping[str, Book]) -> dict:
    return {"version": VERSION, "accounts": {k: b.to_dict() for k, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books))


def merge(theirs: Any, ours: Any, newer: bool) -> dict:
    """Two data folders become one. ``newer``: ``theirs`` is the newer file.

    A game counts as perfect when one side has seen it so; the list comes from the side that looked last."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if first.good < second.good or first.good == second.good and not newer:
            first, second = second, first
        lost = {**second.lost, **first.lost}
        for appid, row in lost.items():
            other = second.lost.get(appid)
            row.muted = row.muted or other is not None and other.muted
        out[account] = Book(first.good, {**second.perfect, **first.perfect}, lost, first.doubt)
    return books_to(out)


# -- games the achievements mode leaves alone for now --------------------------------------------------
_lock = threading.Lock()
_held: dict[int, int] = {}      # appid: the number of achievements it was perfect with


def set_held(book: Optional[Book], opts: Mapping[str, Any]) -> None:
    """Every perfect game is on hold as soon as it has more achievements than back then, also when the library
    knows it before the next look does. A game that may run again is not."""
    global _held
    held: dict[int, int] = {}
    if book is not None and opts["perfect_on"] and opts["perfect_again"] != RUN:
        held = dict(book.perfect)
        for appid, row in book.lost.items():
            if row.free and not row.back:
                held.pop(appid, None)
    with _lock:
        _held = held


def held(game: Any) -> bool:
    """Was at 100 %, has new achievements, and the person wants to wait."""
    with _lock:
        was = _held.get(game.appid)
    total = game.achievements_total
    return was is not None and total is not None and game.achievements_unlocked < total
