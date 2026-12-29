"""Looks for new trading cards by itself and has them collected (v3.3.1) – no window in here.

Until now somebody had to press "start" whenever a new game brought cards along. This module remembers per Steam account
how many cards every game had left when the badges page was read last, and says which games are worth a run. It never asks
Steam itself: :mod:`engine_extras` reads the page, hands it to :meth:`CardWatch.take` and starts the run.

``fresh``: games that got cards since the look before. ``rested``: games whose run was stopped by hand; they stay alone until
they have more cards than at that moment, or the person starts the cards themselves. ``told``: what was reported already.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, refund_guard, safe_store
from .card_farming import CardGame
from .debug_log import dlog_warn

FILE = "card_watch.json"
VERSION = 1
START, TELL = DO = ("start", "tell")
ALL, NEW = WHICH = ("all", "new")
NOW, WAIT = BUSY = ("now", "wait")          # while playtime or achievements are running
PLAY, SCHEDULE, REFUND, FEW, STOPPED = WHY = ("play", "schedule", "refund", "few", "stopped")     # why nothing starts although cards are open
SWITCHES = {"cw_on": False, "cw_only": False, "cw_refund": True, "cw_desktop": True, "cw_phone": True}
# key: (default, lowest, highest)
LIMITS = {"cw_hours": (12, 1, 168), "cw_min": (1, 1, 100)}
CHOICES = {"cw_do": (DO, START), "cw_which": (WHICH, ALL), "cw_busy": (BUSY, NOW)}

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 150.0       # the start of the program has more important things to do
RETRY = 3 * 3600.0          # after an error: a missing login does not come back by itself
AGAIN = 1800.0              # a run that broke off is not started again at once
LINES, LINES_PC = 8, 4      # games named in one message, and in the small one on the PC


def options_from(source: Any) -> dict[str, Any]:
    """All ``cw_*`` settings, checked. ``source`` = Settings or a dict."""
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
    return out


def _counts(raw: Any) -> dict[int, int]:
    """``{"440": 3}`` of the file, without anything that is no number of cards."""
    return {int(a): n for a, n in raw.items() if str(a).isdecimal() and isinstance(n, int) and not isinstance(n, bool) and 0 < n < 10_000} \
        if isinstance(raw, dict) else {}


@dataclass
class Book:
    """What is known about one account. Only games with open cards are in it."""
    good: float = 0.0                                       # when Steam answered last, 0 = never
    open: dict[int, int] = field(default_factory=dict)      # appid: cards it still gives
    fresh: set[int] = field(default_factory=set)
    rested: dict[int, int] = field(default_factory=dict)
    told: dict[int, int] = field(default_factory=dict)

    def take(self, games: Iterable[CardGame], now: float) -> None:
        """The badges page of now. At the very first look nothing is new."""
        found = {g.appid: g.drops for g in games if g.drops > 0}
        if self.good:
            self.fresh |= {a for a, n in found.items() if n > self.open.get(a, 0)}
        self.open, self.good = found, now
        self.fresh &= found.keys()
        self.rested, self.told = ({a: min(n, found[a]) for a, n in old.items() if a in found} for old in (self.rested, self.told))

    def due(self, which: str) -> dict[int, int]:
        """The games a run would be started for."""
        return {a: n for a, n in self.open.items() if n > self.rested.get(a, 0) and (which == ALL or a in self.fresh)}

    def rest(self) -> None:
        """Somebody pressed stop: leave all of this alone until more comes."""
        self.rested, self.fresh = dict(self.open), set()

    def to_dict(self) -> dict:
        def row(counts: Mapping[int, int]) -> dict[str, int]:
            return {str(a): n for a, n in sorted(counts.items())}
        return {"good": int(self.good), "open": row(self.open), "fresh": sorted(self.fresh), "rested": row(self.rested), "told": row(self.told)}

    @classmethod
    def read(cls, raw: Any) -> "Book":
        raw = raw if isinstance(raw, dict) else {}
        good, fresh = raw.get("good"), raw.get("fresh")
        return cls(float(good) if isinstance(good, (int, float)) and not isinstance(good, bool) and 0 <= good < 1e15 else 0.0, _counts(raw.get("open")),
                   {a for a in fresh if isinstance(a, int) and not isinstance(a, bool) and a > 0} if isinstance(fresh, list) else set(),
                   _counts(raw.get("rested")), _counts(raw.get("told")))


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, dict) else None
    return {str(k): Book.read(v) for k, v in accounts.items() if str(k).isdecimal()} if isinstance(accounts, dict) else {}


def books_to(books: Mapping[str, Book]) -> dict:
    return {"version": VERSION, "accounts": {k: b.to_dict() for k, b in sorted(books.items())}}


def merge(theirs: Any, ours: Any, newer: bool) -> dict:
    """Two data folders become one: for every account the side that looked last. ``newer``: ``theirs`` is the newer file."""
    a, b = books_from(theirs), books_from(ours)
    out = {**b, **a}
    for account in a.keys() & b.keys():
        first, second = a[account], b[account]
        out[account] = first if first.good > second.good or first.good == second.good and newer else second
    return books_to(out)


@dataclass(frozen=True)
class View:
    """What the window and the phone show."""
    on: bool = False
    at: float = 0.0             # last good look, 0 = never
    next: float = 0.0           # next one, 0 = none
    games: int = 0              # that a run would be started for
    drops: int = 0
    why: str = ""               # one of WHY


class CardWatch:
    """The books and the decisions. ``take`` and ``wants`` may be asked from the thread of a run, the rest from the engine's."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], account: Callable[[], str], *,
                 log: Callable[[str], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._account, self._clock = settings, tr, account, clock
        self.log, self.desktop, self.phone, self.out = log, desktop, phone, out
        self._lock = threading.RLock()
        self._path: Optional[Path] = None
        self._books: dict[str, Book] = {}
        self._names: dict[int, str] = {}
        self._tried = 0.0           # last look, also one that failed
        self._failed = False
        self._pause_until = 0.0     # a run broke off: not again before then

    @property
    def options(self) -> dict[str, Any]:
        return options_from(self._settings())

    # -- the file ------------------------------------------------------------------------------------
    def _book(self) -> Book:
        with self._lock:
            path = cfg.DATA_DIR / FILE      # the folder can move while the program runs
            if path != self._path:
                self._books, self._path = books_from(safe_store.read_json(path, {}, expect=dict)), path
            account = self._account()
            return self._books.setdefault(account, Book()) if account else Book()

    def _save(self) -> None:
        try:
            safe_store.atomic_write_json(self._path, books_to(self._books))
        except OSError as exc:
            dlog_warn("cards", f"{FILE}: {exc.__class__.__name__}")

    # -- what Steam says -----------------------------------------------------------------------------
    def take(self, games: Iterable[CardGame], account: str = "") -> None:
        """The whole badges page, from whoever has read it. Without the switch nothing is written down.
        ``account``: whose page it is; somebody else may have signed in while it was read."""
        if not self.options["cw_on"] or account and account != self._account():
            return
        games = list(games)
        with self._lock:
            book, now = self._book(), self._clock()
            self._names.update((g.appid, g.name) for g in games)
            self._tried, self._failed = now, False
            before = book.to_dict()
            book.take(games, now)
            if {**before, "good": 0} != {**book.to_dict(), "good": 0} or now - before["good"] > 600:       # a run reads the page every few minutes
                self._save()

    def failed(self) -> None:
        self._tried, self._failed = self._clock(), True

    # -- decisions -----------------------------------------------------------------------------------
    def next_look(self) -> float:
        """When the next look is due, 0 = the watch is off."""
        o = self.options
        if not o["cw_on"]:
            return 0.0
        return self._tried + RETRY if self._failed else self._book().good + o["cw_hours"] * 3600.0

    def look_due(self) -> bool:
        now, at = self._clock(), self.next_look()
        last = self._tried if self._failed else self._book().good
        return at > 0 and not last <= now < at          # also when the clock was set back

    def due(self) -> dict[int, int]:
        """Games to start a run for, without the ones that are left alone or can still be refunded."""
        return self._sort_out()[0]

    def _sort_out(self) -> tuple[dict[int, int], str]:
        s, o = self._settings(), self.options
        alone = set(hidden_games.left_alone(s))
        with self._lock:
            book = self._book()
            due = {a: n for a, n in book.due(o["cw_which"]).items() if a not in alone}
            stopped = any(a not in alone for a in book.rested)
        if not due:
            return {}, STOPPED if stopped else ""
        free = {a: n for a, n in due.items() if not self._held(a, o)}
        if not free:
            return {}, REFUND
        return ({}, FEW) if sum(free.values()) < o["cw_min"] else (free, "")

    @staticmethod
    def _held(appid: int, o: Mapping[str, Any]) -> bool:
        """Two hours of playtime use the right to a refund up, and cards need more than that."""
        return o["cw_refund"] and refund_guard.is_held(appid)

    def ready(self, busy: bool, closed: bool) -> bool:
        """Start a run now? ``busy``: playtime or achievements are running, ``closed``: outside the schedule."""
        o = self.options
        if not o["cw_on"] or o["cw_do"] != START or closed or busy and o["cw_busy"] == WAIT:
            return False
        return self._clock() >= self._pause_until and bool(self.due())

    def wants(self, games: Iterable[CardGame]) -> list[CardGame]:
        """What a run that the watch has started may play."""
        o = self.options
        only = o["cw_which"] == NEW and o["cw_only"]
        with self._lock:
            due = self._book().due(NEW) if only else {}
        return [g for g in games if not self._held(g.appid, o) and (not only or g.appid in due)]

    # -- a run ---------------------------------------------------------------------------------------
    def by_hand(self) -> None:
        """Somebody starts the cards: nothing rests any more."""
        with self._lock:
            book = self._book()
            if book.rested:
                book.rested = {}
                self._save()
        self._pause_until = 0.0

    def rest(self, page: Iterable[CardGame] = (), account: str = "") -> None:
        """Somebody stopped the cards. ``page``: what the run has read, for a watch that was switched on after that."""
        if not self.options["cw_on"]:
            return
        page = list(page)
        with self._lock:
            if page and not self._book().good:
                self.take(page, account)
            self._book().rest()
            self._save()

    def ended(self, broke_off: bool) -> None:
        self._pause_until = self._clock() + AGAIN if broke_off else 0.0

    def options_changed(self) -> None:
        self._tried, self._failed, self._pause_until = 0.0, False, 0.0

    # -- news ----------------------------------------------------------------------------------------
    def news(self) -> list[tuple[int, str, int]]:
        """Games with cards nobody has heard of yet: (appid, name, open cards). They count as reported from now on."""
        o, alone = self.options, set(hidden_games.left_alone(self._settings()))
        with self._lock:
            book = self._book()
            out = {a: n for a, n in book.due(o["cw_which"]).items() if a not in alone and n > book.told.get(a, 0)}
            if out:
                book.told.update(out)
                self._save()
            return sorted(((a, self._names.get(a, f"App {a}"), n) for a, n in out.items()), key=lambda r: (-r[2], r[1].casefold()))

    def _lines(self, rows: list[tuple[int, str, int]], most: int) -> list[str]:
        """The sum, then the games one by one."""
        t = self._tr()
        more = [t("gw_more", n=len(rows) - most)] if len(rows) > most else []
        return [t("cards_sum", games=len(rows), drops=sum(n for _a, _name, n in rows)), *(f"{name} ({n})" for _a, name, n in rows[:most]), *more]

    def tell(self, rows: list[tuple[int, str, int]]) -> None:
        if not rows:
            return
        t, s, o = self._tr(), self._settings(), self.options
        title = t("cw_title")
        here, away = ([r for r in rows if r[0] not in hidden_games.gone(s, place)] for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            head, *games = self._lines(here, LINES)
            self.log(f"🃏 {title}: {head}. {', '.join(games)}")
            if o["cw_desktop"]:
                self.desktop(title, "\n• ".join(self._lines(here, LINES_PC)))
        if away:
            text, plain = "\n• ".join(self._lines(away, LINES)), self._lines(away, 0)[0]       # no names for a foreign server
            if o["cw_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- what the window and the phone show ----------------------------------------------------------
    def view(self, busy: bool, closed: bool) -> View:
        s, o = self._settings(), self.options
        if not o["cw_on"]:
            return View()
        alone = set(hidden_games.left_alone(s))
        with self._lock:
            book = self._book()
            due = {a: n for a, n in book.due(o["cw_which"]).items() if a not in alone}
        free, why = self._sort_out()
        if o["cw_do"] == TELL:
            why = ""
        elif free:
            why = SCHEDULE if closed else PLAY if busy and o["cw_busy"] == WAIT else ""
        return View(True, book.good, self.next_look() if book.good or self._failed else 0.0, len(due), sum(due.values()), why)

    def state_text(self, view: View) -> str:
        """The lines under the switch. Empty while the watch is off."""
        if not view.on:
            return ""
        t, o = self._tr(), self.options
        when = " · ".join(([t("gw_checked", date=_clock(view.at, self._clock()))] if view.at else [])
                          + ([t("cw_next", date=_clock(view.next, self._clock()))] if view.next else []))
        rows = [when or t("cw_soon")]
        if view.games:
            rows.append(t("cards_sum", games=view.games, drops=view.drops))
        elif view.at and view.why != STOPPED:
            rows.append(t("cards_none") if o["cw_which"] == ALL else t("cw_none_new"))
        if view.why:
            rows.append(t("cw_why_" + view.why, n=o["cw_min"]))
        return "\n".join(rows)


def _clock(at: float, now: float) -> str:
    """``18:30`` today, with the day otherwise."""
    then = time.localtime(at)
    return time.strftime("%H:%M" if then[:3] == time.localtime(now)[:3] else "%Y-%m-%d %H:%M", then)
