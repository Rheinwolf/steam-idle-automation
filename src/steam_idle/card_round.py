"""The background round of "Buy missing cards" (v3.9.8): bit by bit the prices of every set of the list.

A click only ever asked for the sets of the suggestion, so a long list stayed without prices for ever. The round walks through all
of them: first what was never read, then whatever is older than ``buy_all_days``. It is slow on purpose, because Steam counts the
questions of the whole line, and it is the one nobody is waiting for: a click of the person, the inventory and the market go first.

What is read stays in the book of the desk, so the next start goes on where this one ended. The engine calls :meth:`Round.tick`
about once a second; the work is on a thread of its own. Nothing here decides what may be bought: that needs prices younger than
``buy_hours``. Checked with ``tests/test_card_round.py``.
"""
from __future__ import annotations

import threading
from typing import Any, Callable, Iterable, Optional

from . import community_login, market as mk
from .debug_log import dlog_warn

OFF, NEVER, RUN, WAIT, HELD, REST, DONE = "off", "never", "run", "wait", "held", "rest", "done"
BUSY, OFFLINE, LIMIT, LOGIN, FAILED = "busy", "offline", "limit", "login", "failed"      # why it waits

HOUR, DAY = 3600.0, 86400.0
LOOK_SECONDS = 60.0             # so often it looks whether there is something to do again
SAVE_SECONDS = 300.0            # the book is one big document; after every set would wear out the disk
BADGES_SECONDS = DAY            # the badges themselves change when cards drop
AGAIN_SECONDS = DAY             # a set that failed gets its next chance
LOGIN_WAIT, OFFLINE_WAIT, FAILED_WAIT = HOUR / 2, 300.0, HOUR
LIMIT_MOST = 2 * HOUR
GIVE_UP = 3                     # failed sets in a row: then it is not the set
ANSWER_SECONDS = 1.0            # Steam's own time for an answer, for the estimate


class Stopped(Exception):
    pass


class Round:
    """Belongs to one desk. ``tick`` comes from the engine, everything else from any thread."""

    def __init__(self, desk: Any) -> None:
        self.desk = desk
        self.state, self.why = "", ""       # until the engine ticks for the first time
        self.until, self.cause = 0.0, ""    # not before this moment, and the trouble that says so
        self.rested = False                 # the person pressed stop
        self.failed: dict[str, float] = {}  # set -> when
        self._look_at = self._saved = self._badges_at = 0.0
        self._limits = 0
        self._dirty = False
        self._halt = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self.running = False                # there is something to read, and it does

    # -- what the others call
    def tick(self, block: str = "") -> None:
        """``block``: why it has to stand still right now (held, offline, busy), "" = it may read."""
        now, opts = self.desk._clock(), self.desk.options
        if self.until > now + LIMIT_MOST:       # somebody turned back the clock
            self.until = now
        if self._look_at > now + LOOK_SECONDS:
            self._look_at = now
        state, why = ((OFF, "") if not opts["buy_all"] else (NEVER, "") if not self.desk.book.badges_time else (REST, "") if self.rested
                      else (HELD, "") if block == HELD else (WAIT, block) if block else (WAIT, BUSY) if self.desk.job else ("", ""))
        if state:
            self.halt()
            self._say(state, why)
        elif now < self.until:
            self._say(WAIT, self.cause)
        elif now >= self._look_at:
            self._start()

    def halt(self) -> None:
        self._halt.set()

    def rest(self) -> None:
        """Until the person wants prices again, or the program starts anew."""
        self.rested = True
        self.halt()
        self._say(OFF if not self.desk.options["buy_all"] else REST)

    def resume(self) -> None:
        self.rested, self._look_at = False, 0.0
        self.failed.clear()
        if self.cause != LIMIT:                 # Steam wants its rest, whoever presses
            self.until = 0.0
        if self.state == REST:
            self._say(WAIT)

    def look_again(self) -> None:
        """An option or the login changed."""
        self._look_at = 0.0
        if self.cause == LOGIN:
            self.until = 0.0

    def limited(self) -> None:
        """Steam had enough of somebody: of this round, or of the person's own click."""
        minutes = mk.options_from(self.desk._settings())["market_backoff_minutes"]
        self._limits += 1
        self._wait(LIMIT, min(LIMIT_MOST, minutes * 60 * 2 ** min(self._limits - 1, 8)))

    @property
    def resting(self) -> bool:
        return self.cause == LIMIT and self.desk._clock() < self.until

    def join(self, seconds: float = 30.0) -> None:
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(seconds)

    def close(self) -> None:
        self.rested = True
        self.halt()
        self.join(2.0)
        self._keep(True)

    def _say(self, state: str, why: str = "") -> None:
        if (state, why) != (self.state, self.why):
            self.state, self.why = state, why
            self.desk.changed()

    # -- what there is to do
    def todo(self) -> list[Any]:
        """What was never read in the order of the list, then what is too old, the oldest first."""
        now, days = self.desk._clock(), self.desk.options["buy_all_days"]
        rows = [r for r in self.desk.wanted() if not 0 <= now - self.failed.get(r.key, -AGAIN_SECONDS) < AGAIN_SECONDS]
        new = [r for r in rows if not r.ready]
        old = [(self.desk.age_from(r), r) for r in rows if r.ready]
        return new + [r for when, r in sorted(old, key=lambda x: x[0]) if not 0 <= now - when < days * DAY]

    def info(self, rows: Iterable[Any]) -> dict[str, Any]:
        """How far it is with the sets a list shows."""
        rows = list(rows)
        new = [r for r in rows if not r.ready and r.key not in self.failed]
        level = self.desk.options["buy_level"]          # it reads more than a list that only wants the next badge
        asks = sum(sum(bool(n.count) and not n.card.gone and n.offers is None for n in r.needs) if r.read else 1 + r.badge.total
                   for r in (self.desk.row(r.key, level) or r for r in new))
        each = self.desk.options["buy_all_pause"] + ANSWER_SECONDS
        return {"state": self.state, "why": self.why, "done": sum(r.ready for r in rows), "total": len(rows),
                "failed": sum(not r.ready and r.key in self.failed for r in rows), "left": -int(-asks * each // 60),
                "until": int(self.until) if self.state == WAIT and self.until > self.desk._clock() else 0}

    # -- the thread
    def _start(self) -> None:
        with self.desk._lock:
            if self.desk.job or self._thread is not None and self._thread.is_alive():
                return
            self._halt.clear()
            self._thread = threading.Thread(target=self._body, name="card-round", daemon=True)
            self._thread.start()

    def _body(self) -> None:
        try:
            self._work()
        except Stopped:
            pass
        except Exception as exc:  # noqa: BLE001 - an odd answer must not end it for good
            dlog_warn("card_buy", f"round: {exc.__class__.__name__}")
            self._wait(FAILED, FAILED_WAIT)
        finally:
            self.running = False
            self._keep(True)
            self.desk.changed()

    def _work(self) -> None:
        desk, errors = self.desk, 0
        while True:
            desk.book.look_again()
            if self._halt.is_set():
                raise Stopped
            now = desk._clock()
            old = bool(desk.book.badges) and now - desk.book.badges_time >= BADGES_SECONDS and not 0 <= now - self._badges_at < BADGES_SECONDS / 4
            todo = [] if old else self.todo()
            if not old and not todo:
                self._look_at = now + LOOK_SECONDS
                self._say(DONE)
                return
            self.running, self.cause = True, ""
            self._say(RUN)
            key = "" if old else todo[0].key
            try:
                if old:
                    self._badges_at = now
                    desk._load(self._ask, self._pause)
                else:
                    desk._read_set(key, 0, self._young, self._ask, self._keep)
            except mk.MarketError as exc:
                dlog_warn("card_buy", f"round: {exc.code}")
                if exc.code == "limit":
                    self.limited()
                    return
                if exc.code == "login":
                    community_login.drop()
                    self._wait(LOGIN, LOGIN_WAIT)
                    return
                if exc.code == "offline":
                    self._wait(OFFLINE, OFFLINE_WAIT)
                    return
                errors = self._note_failed(key, errors)
            except Stopped:
                raise
            except Exception as exc:  # noqa: BLE001 - one broken page must not keep the others from being read
                dlog_warn("card_buy", f"round: {exc.__class__.__name__}")
                errors = self._note_failed(key, errors)
            else:
                errors = self._limits = 0
                self.failed.pop(key, None)
            if errors >= GIVE_UP:
                for done in list(self.failed)[-GIVE_UP:]:       # it was not their fault
                    self.failed.pop(done)
                self._wait(FAILED, FAILED_WAIT)
                return
            desk.changed()

    def _note_failed(self, key: str, errors: int) -> int:
        if key:
            self.failed.pop(key, None)          # the newest comes last
            self.failed[key] = self.desk._clock()
        return errors + 1

    def _wait(self, why: str, seconds: float) -> None:
        self.until, self.cause = self.desk._clock() + seconds, why
        self.running = False
        self._say(WAIT, why)

    def _young(self, when: float) -> bool:
        return 0 <= self.desk._clock() - when < self.desk.options["buy_all_days"] * DAY

    def _pause(self, seconds: float = 0.0) -> None:
        if self._halt.wait(max(seconds, self.desk.options["buy_all_pause"])) or self._halt.is_set():
            raise Stopped

    def _ask(self, question: Callable[[], Any]) -> Any:
        self._pause()
        return question()

    def _keep(self, now: bool = False) -> None:
        """A set was read. It gets to the disk a little later, together with others."""
        self._dirty = self._dirty or not now
        clock = self.desk._clock()
        if self._dirty and (now or not 0 <= clock - self._saved < SAVE_SECONDS):
            self._dirty, self._saved = False, clock
            self.desk.book.look_again()         # emptied meanwhile: then it stays empty
            self.desk._save()
