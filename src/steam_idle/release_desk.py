"""Keeps :mod:`release_calendar` up to date on a thread of its own and brings the news (v5.1.9) – no window in here."""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Optional

from . import config as cfg, kept, release_calendar as rc
from .debug_log import dlog_warn
from .give_way import breathe
from .i18n import steam_language
from .wishlist import default_country

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 75.0        # the start of the program has more important things to do
LINES = 8                   # games named in one message …
LINES_PC = 4                # … and in the small one on the PC


def line(t: Callable[..., str], n: rc.News) -> str:
    """One piece of news as a sentence."""
    name, date = n.entry.name, rc.date_text(n.entry) or t("cal_open")
    if n.kind == rc.SOON:
        return t({0: "cal_line_today", 1: "cal_line_tomorrow"}.get(n.days, "cal_line_soon"), name=name, date=date, n=n.days)
    if n.kind == rc.OUT:
        return t("cal_line_early" if n.entry.early else "cal_line_out", name=name)
    if n.kind == rc.DATED:
        return t("cal_line_dated", name=name, date=date)
    return t("cal_line_moved", name=name, date=date, before=n.before)


def message(t: Callable[..., str], news: list[rc.News], links: bool, lines: int = LINES) -> str:
    """One text for all news; what is out comes first, long lists are cut."""
    order = (rc.OUT, rc.SOON, rc.DATED, rc.MOVED)
    found = sorted(news, key=lambda n: (order.index(n.kind), n.days, n.entry.name.casefold()))
    out = []
    for n in found[:lines]:
        out.append(("• " if len(found) > 1 else "") + line(t, n))
        if links and (n.kind == rc.OUT or len(found) == 1):
            out.append(n.entry.url)
    if len(found) > lines:
        out.append("• " + t("gw_more", n=len(found) - lines))
    return "\n".join(out)


@dataclass(frozen=True)
class View:
    """What the window shows; made on the program's thread, so the window never waits for the disk."""
    rows: tuple[rc.Row, ...] = ()
    error: str = ""             # net, empty, noid
    good: float = 0.0           # when Steam answered last
    wished: int = 0
    running: bool = False

    @property
    def coming(self) -> int:
        return sum(not r.out for r in self.rows)

    @property
    def dated(self) -> int:
        """Not out yet, and the day is known."""
        return sum(r.days is not None and not r.out for r in self.rows)


class ReleaseDesk:
    """``tick``, ``start``, ``mute`` and ``options_changed`` belong to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, look: Callable[..., rc.Answer] = rc.look,
                 owner: Callable[[Any], str] = kept.owner, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post, self.changed = settings, tr, log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._look, self._owner, self._clock = look, owner, clock
        self._memory: Optional[rc.Memory] = None
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._asked = ""            # account in the settings when Steam was asked last
        self.view = View()

    @property
    def running(self) -> bool:
        return self._thread is not None

    def memory(self) -> rc.Memory:
        path = cfg.DATA_DIR / rc.STATE_FILE         # the folder can move while the program runs
        if self._memory is None or self._memory.path != path:
            self._memory = rc.Memory(path)
        return self._memory

    def _account(self) -> str:
        steam_id = str(self._settings().steam_id or "").strip()
        return steam_id if steam_id.isdigit() else ""

    def _mine(self, m: rc.Memory) -> bool:
        """Not the list of an account that was used before."""
        return m.fits(self._account())

    def _show(self) -> None:
        m, o = self.memory(), rc.options_from(self._settings())
        mine = self._mine(m)
        view = View(tuple(rc.rows(m, o, self._clock())) if mine else (), m.error, m.good if mine else 0.0,
                    m.wished if mine else 0, self.running)
        if view != self.view:
            self.view = view
            self.changed()

    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
            self._show()
        if now < self._next:
            return
        self._next = now + LOOK_SECONDS
        if self.running or self.blocked():
            return
        m, o = self.memory(), rc.options_from(self._settings())
        other = not self._mine(m) and self._asked != self._account()        # at once, but only once: it may be private
        if o["cal_on"] and other or rc.due(m, o, self._clock()):
            self._begin(False)
        elif o["cal_on"]:
            self._tell(o, [])
        self._show()            # also moves "in 3 days" on after midnight

    def options_changed(self) -> None:
        self._next = 0.0
        self._show()

    def mute(self, appids: Iterable[int], muted: bool) -> None:
        """Nothing is reported about these games any more; the calendar still shows them."""
        m = self.memory()
        for appid in appids:
            if muted:
                m.muted[appid] = self._clock()
            else:
                m.muted.pop(appid, None)
        m.save()
        self._show()

    def start(self) -> bool:
        """Ask Steam now, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        self._begin(True)
        return True

    def stop(self, wait: float = 0.0) -> None:
        self._stop.set()
        thread = self._thread
        if wait and thread is not None:
            thread.join(wait)

    def _begin(self, manual: bool) -> None:
        s, m = self._settings(), self.memory()
        self._asked = self._account()
        country, language = s.wishlist_country or default_country(), steam_language(self._tr().language)
        stop = self._stop = threading.Event()       # one of its own: an old thread that is still ending stays stopped

        def work() -> None:
            found: Any
            try:
                breathe()
                found = self._look(self._owner(s), s.api_key, country, language, rest=stop.wait, stopped=stop.is_set)
            except rc.SourceError as exc:
                found = exc.code
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("calendar", f"{exc.__class__.__name__}: {exc}")
                found = rc.NET
            self.post(lambda: self._done(m, found, manual, stop.is_set()))

        self._thread = threading.Thread(target=work, name="release-calendar", daemon=True)
        self._thread.start()
        self._show()

    def _done(self, m: rc.Memory, found: Any, manual: bool, stopped: bool) -> None:
        self._thread = None
        if stopped or m is not self.memory():       # broken off, or the data folder moved meanwhile
            self._show()
            return
        t, o, before = self._tr(), rc.options_from(self._settings()), m.error
        news = m.answer(found, self._clock())
        m.save()
        if m.error and (manual or m.error != before):
            self.log(f"{t('cal_title')}: {t(rc.ERRORS[m.error])}")
        self._tell(o, rc.worth_telling(m, o, news))
        self._show()
        if manual and not m.error:
            self.log(self.summary())

    def summary(self) -> str:
        t = self._tr()
        return f"{t('cal_title')}: {t('cal_sum', n=self.view.coming, dated=self.view.dated)}"

    def _tell(self, o: dict[str, Any], news: list[rc.News]) -> None:
        m, t = self.memory(), self._tr()
        if not self._mine(m):
            return
        close = rc.reminders(m, o, self._clock())
        if close:
            m.save()
        said = {n.entry.appid for n in news}
        news = news + [n for n in close if n.entry.appid not in said]       # one line per game, not two
        if not news:
            return
        title, text, linked = t("cal_title"), message(t, news, False, LINES_PC), message(t, news, True)
        plain = t("cal_plain", n=len(news))         # for ways on which no names may travel
        self.log(f"📅 {title}: " + " ".join(text.splitlines()))
        if o["cal_desktop"]:
            self.desktop(title, text)
        if o["cal_phone"]:
            self.phone(title, linked, plain)
        self.out(title, linked, plain)
