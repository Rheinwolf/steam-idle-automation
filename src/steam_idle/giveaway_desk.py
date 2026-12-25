"""Asks the stores in :mod:`giveaways` on a thread of its own and brings the news (v5.0.2) – no window in here."""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Optional

from . import config as cfg, giveaways as gw
from .debug_log import dlog_warn
from .give_way import breathe
from .wishlist import default_country

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 45.0        # the start of the program has more important things to do
LINES = 8                   # games named in one message …
LINES_PC = 4                # … and in the small one on the PC


def when(stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))


def until_text(t: Callable[..., str], r: gw.Row) -> str:
    if r.state == gw.SOON:
        return t("gw_from", date=when(r.gift.start) if r.gift.store != gw.PRIME else when(r.gift.start)[:10])
    return when(r.gift.end) if r.gift.end else t("gw_no_end")


def message(t: Callable[..., str], news: list[tuple[str, gw.Gift]], links: bool, lines: int = LINES) -> str:
    """One text for all news, store by store; long lists are cut."""
    out: list[str] = []
    left = lines
    for store in gw.STORES:
        mine = [(kind, g) for kind, g in news if g.store == store]
        if not mine:
            continue
        shown = mine[:max(1, left)]
        left -= len(shown)
        out.append(t("gw_store_" + store) + ":")
        for kind, g in shown:
            key = {gw.NEXT: "gw_line_next", gw.ENDING: "gw_line_ending"}.get(kind, "gw_line_new" if g.end else "gw_line_open")
            date = when(g.start if kind == gw.NEXT else g.end)
            out.append("• " + t(key, name=g.name, date=date[:10] if g.store == gw.PRIME else date))
        if len(mine) > len(shown):
            out.append("• " + t("gw_more", n=len(mine) - len(shown)))
        if links:
            out.append(mine[0][1].url if len(mine) == 1 else gw.PAGES[store])
    return "\n".join(out)


@dataclass(frozen=True)
class View:
    """What the window shows; made on the program's thread, so the window never waits for the disk."""
    rows: tuple[gw.Row, ...] = ()
    errors: tuple[tuple[str, str], ...] = ()        # (store, code)
    checked: float = 0.0
    running: bool = False

    @property
    def open(self) -> int:
        """Free now and not ticked off."""
        return sum(r.state == gw.NOW and not r.done for r in self.rows)


class GiveawayDesk:
    """``tick``, ``start``, ``mark`` and ``options_changed`` belong to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, get: gw.Fetch = gw.fetch,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post, self.changed = settings, tr, log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._get, self._clock = get, clock
        self._memory: Optional[gw.Memory] = None
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self.view = View()

    @property
    def running(self) -> bool:
        return self._thread is not None

    def memory(self) -> gw.Memory:
        path = cfg.DATA_DIR / gw.STATE_FILE         # the folder can move while the program runs
        if self._memory is None or self._memory.path != path:
            self._memory = gw.Memory(path)
        return self._memory

    def _show(self) -> None:
        m, o = self.memory(), gw.options_from(self._settings())
        found = tuple(r for r in gw.rows(m, o, self._clock()) if r.state == gw.NOW or o["gw_upcoming"])
        view = View(found, tuple((s, m.error[s]) for s in o["gw_stores"] if m.error[s]),
                    max((m.checked[s] for s in o["gw_stores"]), default=0.0), self.running)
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
        o = gw.options_from(self._settings())
        stores = gw.due(self.memory(), o, self._clock())
        if stores:
            self._begin(stores, False)
        elif o["gw_on"]:            # a game of Prime begins or something ends soon: no store has to be asked
            self._tell(o)
        self._show()

    def options_changed(self) -> None:
        self._next = 0.0
        self._show()

    def mark(self, keys: Iterable[str], done: bool) -> None:
        """The person has these games, so nothing reminds of them any more."""
        m = self.memory()
        for key in keys:
            if done:
                m.done[key] = self._clock()
            else:
                m.done.pop(key, None)
        m.save()
        self._show()

    def start(self) -> bool:
        """Ask all chosen stores now, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        self._begin(gw.options_from(self._settings())["gw_stores"], True)
        return True

    def stop(self, wait: float = 0.0) -> None:
        self._stop.set()
        thread = self._thread
        if wait and thread is not None:
            thread.join(wait)

    def _begin(self, stores: list[str], manual: bool) -> None:
        s = self._settings()
        o, now, m = gw.options_from(s), self._clock(), self.memory()
        country = o["gw_country"] or s.wishlist_country or default_country()
        have = {store: tuple(m.gifts[store]) for store in stores}
        self._stop.clear()

        def work() -> None:
            found: dict[str, Any] = {}
            for store in stores:
                if self._stop.is_set():
                    break
                breathe()
                try:
                    found[store] = gw.look(store, o, country, now, have[store], self._get)
                except gw.SourceError as exc:
                    found[store] = exc.code
                except Exception as exc:  # noqa: BLE001 - one odd page must not take the others along
                    dlog_warn("giveaways", f"{store}: {exc.__class__.__name__}")
                    found[store] = gw.CHANGED
            self.post(lambda: self._done(m, found, manual))

        self._thread = threading.Thread(target=work, name="giveaways", daemon=True)
        self._thread.start()
        self._show()

    def _done(self, m: gw.Memory, found: dict[str, Any], manual: bool) -> None:
        self._thread = None
        t, o, now = self._tr(), gw.options_from(self._settings()), self._clock()
        for store, answer in found.items():
            before = m.error[store]
            m.answer(store, answer, now)
            if m.error[store] and (manual or m.error[store] != before):
                self.log(t("gw_err_" + m.error[store], store=t("gw_store_" + store)))
        m.save()
        if m is self.memory():          # else the data folder moved meanwhile
            self._tell(o)
            self._show()
            if manual and found:
                self.log(self.summary())

    def summary(self) -> str:
        t = self._tr()
        soon = sum(r.state == gw.SOON for r in self.view.rows)
        return f"{t('gw_title')}: {t('gw_sum', n=self.view.open, soon=soon)}"

    def _tell(self, o: dict[str, Any]) -> None:
        m, t = self.memory(), self._tr()
        news = gw.notices(m, o, self._clock())
        if not news:
            return
        m.save()
        title, text, linked = t("gw_title"), message(t, news, False, LINES_PC), message(t, news, True)
        self.log(f"🎁 {title}: " + " ".join(text.splitlines()))
        if o["gw_desktop"]:
            self.desktop(title, text)
        if o["gw_phone"]:
            self.phone(title, linked)
        self.out(title, linked, t("gw_plain", n=len(news)))
