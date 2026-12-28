"""Sends the good-morning report (v1.9.6) – no window in here.

Every Python program (window, server mode) owns one :class:`MorningDesk` and
calls :meth:`tick` once a second on its own thread. What the report says is decided in
:mod:`morning_report`; the way to the phone is the one of :mod:`phone_push`.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Optional

from . import config as cfg, freepackages, morning_report as mr, problems
from .card_farming import steamid_from_login_secure
from .debug_log import dlog_warn
from .game_cheats import format_number

LOOK_SECONDS = 20.0         # how often to ask whether it is time
FOLLOW_SECONDS = 600.0      # how often to learn new games
WAIT_SECONDS = 900.0        # a library that is still loading may delay the report this long


def account_of(s: cfg.Settings) -> str:
    return s.steam_id.strip() or str(steamid_from_login_secure(s.free_steam_login_secure) or "") or "local"


def claimed_now(path: Path) -> frozenset[str]:
    """Every free package ever claimed, as short marks."""
    history = freepackages.load_claimed(path)
    return frozenset([*(f"a{a}" for a in history.appids), *(f"s{s}" for s in history.subids)])


def games_now(playtime_rows: Iterable[Any], achievement_rows: Iterable[Any], hidden: Collection[int] = ()) -> dict[int, mr.GameNow]:
    """The rows of both lists (``progress.Row``): the hours and counts the window shows, runs included."""
    known = {r.appid: r.unlocked for r in achievement_rows if r.total_achievements is not None}
    return {r.appid: mr.GameNow(r.name, r.played_hours * 60, known.get(r.appid), r.appid in hidden) for r in playtime_rows}


class MorningDesk:
    """``measure`` = the numbers of this moment (without the claimed packages), ``busy`` = the library is
    loading, ``phone(title, text, push)`` = tell the phone; ``push`` is for foreign servers:
    without game names, unless "morning_push_names" allows them."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 measure: Callable[[], mr.Now], log: Callable[[str], None],
                 busy: Callable[[], bool] = lambda: False, blocked: Callable[[], bool] = lambda: False,
                 changed: Callable[[], None] = lambda: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _s: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _s: None,
                 diary: Optional[mr.Diary] = None,
                 claimed: Callable[[], frozenset[str]] = lambda: claimed_now(cfg.CLAIMED_FREE_FILE)) -> None:
        self._settings, self._tr, self.measure, self.log = settings, tr, measure, log
        self.busy, self.blocked, self.changed, self.desktop, self.phone = busy, blocked, changed, desktop, phone
        self.out = out          # Discord and the others (v2.6.0); its third text never names a game
        self.diary = diary or mr.Diary(lambda: cfg.DATA_DIR / mr.STATE_FILE)
        self.claimed = claimed
        self._next = self._follow_at = 0.0
        self._waiting_since: Optional[float] = None

    # -- questions -----------------------------------------------------------------------------
    def account(self) -> str:
        return account_of(self._settings())

    def _num(self, value: float) -> str:
        whole = float(value).is_integer()
        text = format_number(int(value) if whole else float(value), self._tr().language)  # type: ignore[attr-defined]
        return text if whole else text[:-1]         # one digit: the second one is always 0

    def lines(self, report: mr.Report, *, names: bool = True) -> list[str]:
        return mr.lines(self._tr(), report, mr.options_from(self._settings()), self._num, names=names)

    def title(self, report: mr.Report) -> str:
        return self._tr()("mr_msg_title", since=self._when(report.since))

    @staticmethod
    def _when(stamp: float) -> str:
        return dt.datetime.fromtimestamp(stamp).strftime("%Y-%m-%d %H:%M")

    def overview(self) -> list[str]:
        """For the settings: when the next one comes and what the last one said."""
        t, account = self._tr(), self.account()
        page = self.diary.page(account)
        opts = mr.options_from(self._settings())
        at = mr.next_time(opts, self.diary.clock(), str(page.get("sent") or ""))
        out = [t("mr_next", when=at.strftime("%Y-%m-%d %H:%M")) if at is not None else t("mr_next_never")]
        last = mr.report_from(page.get("report"))
        if last is not None:
            out += [t("mr_last", when=self._when(last.until)), *self.lines(last)]
        return out

    # -- jobs, on the program's thread --------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        opts = mr.options_from(self._settings())
        if not opts["morning_enabled"]:
            problems.take()
            self._waiting_since = None
            return
        try:
            self._work(now, opts)
        except Exception as exc:  # noqa: BLE001 - a report must never disturb the running games
            dlog_warn("morning", f"{exc.__class__.__name__}: {exc}")
            self._next = now + FOLLOW_SECONDS

    def _work(self, now: float, opts: dict[str, Any]) -> None:
        account, clock = self.account(), self.diary.clock()
        due = mr.is_due(opts, clock) and mr.is_due(opts, clock, self.diary.sent(account))
        if not due:
            self._waiting_since = None
            found = problems.take()
            if found or now >= self._follow_at:
                self._follow(now, account, found)
            return
        if self._waiting_since is None:
            self._waiting_since = now
        state = self.measure()
        if (state.games is None or self.busy()) and now - self._waiting_since < WAIT_SECONDS:
            return
        self._waiting_since = None
        started = "since" in self.diary.page(account)
        self._follow(now, account, problems.take(), state)
        if not started:      # nothing to compare with: the first report comes tomorrow
            self.diary.skip_today(account)
            self.changed()
            return
        self._send(account, state, opts, quiet=opts["morning_skip_empty"])

    def _follow(self, now: float, account: str, found: list[tuple[str, str]], state: Optional[mr.Now] = None) -> None:
        self._follow_at = now + FOLLOW_SECONDS
        state = state or self.measure()
        if "claimed" not in self.diary.page(account):
            state = mr.Now(state.games, state.running, state.unlocking, state.waiting, self.claimed())
        self.diary.follow(account, state, found)

    def _send(self, account: str, state: mr.Now, opts: dict[str, Any], *, quiet: bool) -> None:
        state = mr.Now(state.games, state.running, state.unlocking, state.waiting, self.claimed())
        report = self.diary.compare(account, state)
        if report is None:
            return
        self.diary.close(account, state, report)      # first: a crash later must not send it twice
        self.changed()
        if quiet and report.empty:
            return
        title, text = self.title(report), "\n".join(self.lines(report))
        self.log(f"{title}\n{text}")
        if opts["morning_desktop"]:
            self.desktop(title, text)
        if opts["morning_phone"]:
            self.phone(title, text, "\n".join(self.lines(report, names=opts["morning_push_names"])))
        self.out(title, text, "\n".join(self.lines(report, names=False)))

    def preview(self) -> str:
        """The report as it would look right now; the next real one is not touched by it."""
        t, account = self._tr(), self.account()
        self._follow(self._follow_at - FOLLOW_SECONDS, account, problems.take())
        state = self.measure()
        report = self.diary.compare(account, mr.Now(state.games, state.running, state.unlocking, state.waiting,
                                                    self.claimed()))
        return "\n".join([self.title(report), *self.lines(report)]) if report is not None else t("mr_next_never")

    def options_changed(self) -> None:
        self._next = 0.0
        self.changed()
