"""Reads the lists of the other launchers on a thread of its own and compares them with Steam (v3.5.6) – no window in here.

The rules are in :mod:`other_shops`. Nothing here goes online: the launchers' files are on this computer, the library is there anyway, and
of the wishlist it takes what the wishlist page read last.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, kept, other_shops as osh
from .debug_log import dlog_warn
from .give_way import breathe
from .library import KIND_FAMILY, NO_GAMES

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 120.0       # the start of the program has more important things to do
RETRY = 3600.0              # after an error, or when it was stopped
YOUNG = 60.0                # opening the page reads again after so long
LINES = 5                   # of a message


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show of a look. Never changed, so any thread may read it."""
    at: float = 0.0             # the last look, 0 = never
    running: bool = False
    failed: bool = False        # something unforeseen went wrong
    states: tuple[tuple[str, str, int], ...] = ()       # launcher, ok/missing/broken, how many games
    turn: int = 0               # another one as soon as something has changed


class ShopsDesk:
    """The book belongs to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr_: Callable[[], Any], *, games: Callable[[], Optional[Iterable[Any]]],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 places: Callable[[], osh.Places] = osh.places, look: Callable[..., Any] = osh.look,
                 wishes: Callable[[str], kept.Wishes] = kept.load_wishlist, clock: Callable[[], float] = time.time) -> None:
        """``games``: the library, ``None`` = not there yet."""
        self._settings, self._tr, self._games = settings, tr_, games
        self.log, self.post, self.changed = log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._places, self._look, self._wishes, self._clock = owner, places, look, wishes, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._book = osh.Book()
        self._account = ""
        self._wished: Optional[tuple[tuple[int, str], ...]] = None      # None = the wishlist has never been read
        self._turn = 0
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._again = 0.0           # no look by itself before that
        self._failed = False
        self._read = False          # the library and the wishlist belong to this account; its SteamID may be unknown
        self._quiet = False         # something else counts as the same game now: what matches by that is no news
        self._made: tuple[Any, tuple[osh.Row, ...]] = (None, ())        # the rows and what they were made of
        self.view = View()
        self._seen = self._now()

    def _now(self) -> tuple[Any, ...]:
        s = self._settings()
        return str(s.steam_id or "").strip(), osh.options_from(s)

    @property
    def options(self) -> dict[str, Any]:
        return osh.options_from(self._settings())

    @property
    def running(self) -> bool:
        return self._thread is not None

    # -- the file, any thread ------------------------------------------------------------------------
    def _open(self) -> osh.Book:
        with self._lock:
            path = cfg.DATA_DIR / osh.FILE          # the folder can move while the program runs
            if path != self._path:
                self._book, self._path = osh.load(path), path
                self._turn += 1
            return self._book

    def _save(self) -> None:
        with self._lock:
            if self._path != cfg.DATA_DIR / osh.FILE:
                return                              # the folder has just moved: what is there is read first
            try:
                osh.save(self._path, self._book)
            except OSError as exc:
                dlog_warn("shops", f"{osh.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
            self._show()                            # the settings say what was read before the program was started
        if now < self._next or self.running or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        o, at = self.options, self._clock()
        if o["shops_on"] and self._games() is not None and at >= self._again and not 0 <= at - self._open().at < o["shops_hours"] * 3600:
            self._begin(False)

    def options_changed(self) -> None:
        """Also called when something else in the settings was changed."""
        before, self._seen = self._seen, self._now()
        if before[0] != self._seen[0]:
            self.other_account()
            return
        if before != self._seen:
            self._again = 0.0
            old, new = before[1], self._seen[1]
            self._quiet = self._quiet or any(new[k] != old[k] for k in ("shops_linked", "shops_loose", "shops_family", "shops_wishes", "shops_apart"))
            if any(new[k] and not old[k] for k in ("shops_linked", *("shops_" + x for x in osh.LAUNCHERS))) and self._open().at and not self.blocked():
                self._begin(False)          # its games are missing in the list
            self._turn += 1
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now. The launchers of this computer stay the same."""
        self._stop.set()                    # the answer on its way would be compared with the wrong library
        self._thread = None
        with self._lock:
            self._account, self._wished, self._read = "", None, False
            self._turn += 1
        self._again, self._failed, self._seen = 0.0, False, self._now()
        self._show()

    def stop(self) -> None:
        """The look ends after the file it is reading, and the next one is not due half a minute later."""
        if self.running:
            self._again = self._clock() + RETRY
        self._stop.set()

    def _old(self) -> bool:
        return not self._read or not 0 <= self._clock() - self._open().at < YOUNG

    @property
    def waking(self) -> bool:
        """``wake`` has something to do or is still at it. Any thread: a phone asks before the program's thread gets to it."""
        return self.running or self._old() and not self.blocked()

    def wake(self) -> None:
        """A page has been opened: read the lists again, unless that was just now."""
        if not self.running and self._old() and not self.blocked():
            self._begin(False)

    def start(self, manual: bool = True) -> bool:
        """Read everything now, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        self._begin(manual)
        return True

    # -- one look ------------------------------------------------------------------------------------
    def _begin(self, manual: bool) -> None:
        s, o = dataclasses.replace(self._settings()), self.options
        self._stop.set()                            # one that is still reading would only be in the way
        stop = self._stop = threading.Event()

        def work() -> Callable[[], None]:
            breathe()
            account = self._owner(s)                # reads a file of Steam
            found = self._look(o, self._places(), stop.is_set)
            wishes = self._wishes(account) if account else kept.Wishes()
            if found is None or stop.is_set():
                return lambda: None
            return lambda: self._finished(account, found, wishes, manual)

        def body() -> None:
            try:
                done = work()
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry a path, so only the kind
                dlog_warn("shops", exc.__class__.__name__)
                done = lambda: None if stop.is_set() else self._broke(manual)  # noqa: E731

            def finish() -> None:
                if self._thread is not thread:
                    return                          # something newer has taken over
                self._thread = None
                done()
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="shops", daemon=True)
        thread.start()
        self._show()

    def _broke(self, manual: bool) -> None:
        t = self._tr()
        if manual or not self._failed:
            self.log(f"{t('shops_title')}: {t('shops_failed')}")
        self._failed, self._again = True, self._clock() + RETRY

    def _finished(self, account: str, found: Mapping[str, tuple[str, list[osh.Found]]], wishes: kept.Wishes, manual: bool) -> None:
        with self._lock:
            book = self._open()
            quiet = book.learn(found, self._clock())
            for who, keys in osh.load(self._path).told.items():     # another PC with the same folder may have told it already
                book.told.setdefault(who, set()).update(keys)
            self._account, self._failed, self._read = account, False, True
            self._wished = tuple((w.appid, w.name) for w in wishes.items if w.name) if wishes.fetched else None
            self._turn += 1
        o, rows = self.options, self._rows()
        fresh: list[osh.Row] = []
        if account and self._games() is not None:   # without a library everything would look new later on
            known = [osh.DOUBLE, *([osh.WISH] if o["shops_wishes"] and self._wished is not None else [])]
            with self._lock:
                tell = o["shops_tell"] if o["shops_on"] and not self._quiet else osh.NONE
                fresh, self._quiet = book.news(account, rows, tell, known, quiet), False
        self._save()
        if manual:
            t = self._tr()
            self.log(f"{t('shops_title')}: {sum_text(t, self.rows(hidden_games.TOOLS))}")
        self._tell(fresh)

    def _tell(self, fresh: list[osh.Row]) -> None:
        t, s, o = self._tr(), self._settings(), self.options
        title = t("shops_title")
        here, away = (osh.without(fresh, hidden_games.gone(s, place)) for place in (hidden_games.TOOLS, hidden_games.PHONE))
        if here:
            self.log(f"🛍️ {title}: {t('shops_plain', n=len(here))}")
            if o["shops_desktop"]:
                self.desktop(title, self.message(here))
        if away:
            text, plain = self.message(away), t("shops_plain", n=len(away))
            if o["shops_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    def message(self, rows: Iterable[osh.Row]) -> str:
        t, every = self._tr(), list(rows)
        lines = [t("shops_new_double" if r.appid else "shops_new_wish", game=r.name, shop=shop_text(r.shops)) for r in every[:LINES]]
        return "\n".join([*lines, *([t("trophy_more", n=len(every) - LINES)] if len(every) > LINES else [])])

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book, o = self._open(), self.options
            states = tuple((k, book.states[k], len(book.games.get(k, ()))) for k in osh.LAUNCHERS if k in book.states and o["shops_" + k])
            view = View(book.at, self.running, self._failed, states, self._turn)
        if view != self.view:
            self.view = view
            self.changed()

    def _rows(self) -> tuple[osh.Row, ...]:
        """Everything, compared with Steam. Any thread; comparing thousands of names again for every question would be a waste."""
        o, games = self.options, self._games()
        with self._lock:
            book = self._open()
            made = (self._turn, o, games, len(games) if games is not None else -1)      # type: ignore[arg-type]
            old = self._made[0]
            if old is None or old[0] != made[0] or old[1] != o or old[2] is not games or old[3] != made[3]:
                own = [(g.appid, g.name) for g in games or () if g.appid > 0 and g.kind not in NO_GAMES and (o["shops_family"] or g.kind != KIND_FAMILY)]
                self._made = made, osh.rows_of(book, o, own, self._wished or ())
            return self._made[1]

    def rows(self, place: str) -> tuple[osh.Row, ...]:
        """Without the hidden games of this place. Any thread."""
        gone, games = hidden_games.gone(self._settings(), place), self._games()
        if not gone:
            return self._rows()
        if games is None:                           # nobody knows yet what the hidden games are called
            return ()
        apart = {osh.norm_title(n) for n in self.options["shops_apart"]}
        names = {osh.norm_title(g.name) for g in games if g.appid in gone} - apart         # also one that does not count as in the library
        return tuple(r for r in osh.without(self._rows(), gone) if r.key not in names)

    def steam_name(self, row: osh.Row) -> str:
        """What the same game is called on Steam."""
        if row.appid:
            return next((g.name for g in self._games() or () if g.appid == row.appid), row.name)
        with self._lock:
            return next((name for appid, name in self._wished or () if appid == row.wish), row.name)

    @property
    def wishes_known(self) -> bool:
        return self._wished is not None

    def action(self, action: str) -> dict[str, Any]:
        """What a phone may ask for: ``shops_look`` and ``shops_stop``."""
        t = self._tr()
        if action == "shops_look":
            if self.running or self.start():
                return {"ok": True, "message": t("shops_reading")}
            return {"ok": False, "error": t("acc_busy")}
        if action == "shops_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}


def shop_text(shops: Iterable[str]) -> str:
    return ", ".join(osh.SHOPS[s] for s in shops)


def match_text(t: Any, r: osh.Row) -> str:
    """Whether Steam has it, too."""
    if not r.appid and not r.wish:
        return ""
    text = t("shops_match_steam" if r.appid else "gone_wish")
    return text if r.sure else t("shops_maybe", text=text)


def sum_text(t: Any, rows: Iterable[osh.Row]) -> str:
    """How many there are, how many of them twice, how many still on the wishlist."""
    every = list(rows)
    return t("shops_sum", n=len(every), double=sum(bool(r.appid) for r in every), wish=sum(bool(r.wish) for r in every)) if every else ""


def status_text(t: Any, desk: ShopsDesk) -> str:
    """How old the list is and what each launcher said."""
    v = desk.view
    if v.running:
        return t("shops_reading")
    lines = [t("shops_failed")] if v.failed else []
    if v.at:
        lines.append(t("trophy_at", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at))))
        lines += [f"{osh.LAUNCHER_NAMES[k]}: {t('shops_state_' + state, n=n)}." for k, state, n in v.states]
        if desk.options["shops_wishes"] and not desk.wishes_known and any(n for _k, _s, n in v.states):
            lines.append(t("shops_no_wishes"))
    elif not v.failed:
        lines.append(t("shops_never"))
    return " ".join(lines)
