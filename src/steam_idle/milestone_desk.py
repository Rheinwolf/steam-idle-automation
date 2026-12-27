"""Watches the total for :mod:`milestones` and says when there is something to celebrate (v3.0.7) – no window in here."""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Optional

from . import config as cfg, milestones as ms, rank_engine, rank_hunter as rh
from .debug_log import dlog_warn
from .rank_words import Words

FIRST_SECONDS = 20.0
WAIT_SECONDS = 30.0         # so often a party that waits asks whether it may begin
JOKES = 3


def days_text(t: Callable[..., str], hours: float) -> str:
    """"833.3 days", never rounded up."""
    w, tenths = Words(t), int(hours / 24 * 10 + 1e-6)
    tail = f"{',' if w.german else '.'}{tenths % 10}" if tenths % 10 else ""
    return t("rk_day") if tenths == 10 else t("rk_days", n=w.number(tenths // 10) + tail)


def joke(t: Callable[..., str], row: ms.Reached) -> str:
    """Always the same one for the same goal."""
    return t(f"pty_joke_{int(row.hours / 5000) % JOKES}")


def goal_text(t: Callable[..., str], row: ms.Reached) -> str:
    return Words(t).goal(rh.Goal(row.hours, row.name))


def message(t: Callable[..., str], row: ms.Reached, opts: dict) -> tuple[str, str]:
    """(title, text) for a note."""
    text = t("pty_text", goal=Words(t).hours(row.hours), days=days_text(t, row.hours))
    return t("pty_title", goal=goal_text(t, row)), text + (" " + joke(t, row) if opts["party_humor"] else "")


class MilestoneDesk:
    """``tick`` belongs to the program's thread; the files of the views are read on another one."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 keeper: rh.Keeper, games: Callable[[], list], running: Callable[[], Any], ready: Callable[[], bool],
                 playing: Callable[[], bool], log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 party: Callable[[ms.Reached], None], changed: Callable[[], None],
                 phone: Callable[[str, str], None] = lambda _t, _x: None, out: Callable[[str, str], None] = lambda _t, _x: None,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._keeper = settings, tr, keeper
        self._games, self._running, self._ready, self._playing = games, running, ready, playing
        self.log, self.post, self.party, self.changed, self.phone, self.out = log, post, party, changed, phone, out
        self._clock = clock
        self._path: Any = None
        self._books: dict[str, ms.Book] = {}
        self._saved = 0.0
        self._next: Optional[float] = None
        self._busy = False
        self._again = False                         # an option changed while a look was on its way
        self.rows: tuple[ms.Reached, ...] = ()      # copies for the window and the phone, the biggest first

    def _load(self) -> dict[str, ms.Book]:
        path = cfg.DATA_DIR / ms.FILE       # the folder can move while the program runs
        if path != self._path:
            self._books, self._path = ms.load(path), path
        return self._books

    def _save(self) -> bool:
        try:
            ms.save(self._path, self._books)
        except OSError as exc:
            dlog_warn("party", f"{ms.FILE}: {exc.__class__.__name__}")
            return False
        self._saved = self._clock()
        return True

    def options_changed(self) -> None:
        self._again, self._next = self._busy, 0.0

    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self._busy or not self._ready():
            return
        self._next, self._busy = now + ms.LOOK_MAX, True
        s, games, running = dataclasses.replace(self._settings()), self._games(), self._running()

        def work() -> None:
            found = None
            try:
                found = self._measure(s, games, running)
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("party", f"{exc.__class__.__name__}: {exc}")
            self.post(lambda: self._done(found, now))

        threading.Thread(target=work, name="milestones", daemon=True).start()

    def _measure(self, s: cfg.Settings, games: list, running: Any) -> Optional[tuple]:
        account = rank_engine.account_id(s)
        opts, rank = ms.options_from(s), rh.options_from(s)
        view, only = opts["party_view"], None
        if view == "paid":
            prices = rank_engine.paid_games(games, s)
            only = prices.ids if prices.priced else frozenset()
        elif view == "known":
            steam = rank_engine.known_games(games, s)
            only = steam.ids if steam.checked else frozenset()
        total = rank_engine.total_hours(games, rank, only)
        if not account or total <= 0:
            return None
        played = sum(1 for g in rank_engine.counted(games, rank, only) if g.playtime_minutes > 0)
        return (account, opts, ms.goals(total, opts, rank), ms.basis(opts, rank, bool(s.api_key.strip())), total, played,
                rank_engine.running_games(games, running, rank, only), self._keeper.samples(account, view))

    def _done(self, found: Optional[tuple], now: float) -> None:
        self._busy = False
        if self._again:             # measured with the options from before
            self._again, self._next = False, 0.0
            return
        if found is None:
            self._show(())
            return
        account, opts, goals, made_of, total, played, running, samples = found
        books, at = self._load(), self._clock()
        book = books.setdefault(account, ms.Book())
        new = book.look(total, played, goals, opts, made_of, samples, at)
        if new or at - self._saved >= ms.SAVE_SECONDS:
            self._save()
        if book.waiting and (not opts["party_on"] or ms.allowed(opts, opts["party_wait_play"] and self._playing(), at)):
            self._celebrate(book, opts)
        self._next = now + (WAIT_SECONDS if book.waiting else ms.next_look(total, running, goals))
        self._show(book.rows)

    def _show(self, rows: Any) -> None:
        rows = tuple(dataclasses.replace(r) for r in rows)
        if rows != self.rows:
            self.rows = rows
            self.changed()

    def _celebrate(self, book: ms.Book, opts: dict) -> None:
        row = book.take()
        if not self._save():        # not on the disk = it would come again after a restart
            if row is not None:
                row.told = False
            return
        if row is None or not opts["party_on"]:
            return
        title, text = message(self._tr(), row, opts)
        self.log(f"🎉 {title} {text}")
        if opts["party_show"] != "off":
            self.party(dataclasses.replace(row))
        if opts["party_phone"]:
            self.phone("🎉 " + title, text)
        self.out(title, text)

    def for_phone(self) -> Optional[dict]:
        """For the phone app: what was celebrated and how its picture looks. A party that still waits is no news yet."""
        rows, o = [r for r in self.rows if r.told], ms.options_from(self._settings())
        if not rows or not o["party_on"]:
            return None
        return {"reached": [{key: value for key, value in r.to_dict().items() if key != "told"} for r in rows],
                "animate": o["party_animate"], "humor": o["party_humor"],
                "picture": {key: o["party_pic_" + key] for key in ("form", "look", "name", "date", "days", "games")}}

    def close(self) -> None:
        if self._path is not None and self._books:
            self._save()
