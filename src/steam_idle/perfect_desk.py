"""Looks after the games at 100 % (:mod:`perfect_games`) on a thread of its own and brings the news (v3.2.0) – no window in here."""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, hidden_games, kept, perfect_games as pg
from .debug_log import dlog_warn
from .give_way import breathe
from .library import fetch_achievement_progress

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 100.0       # the start of the program has more important things to do
RETRY = 1800.0              # after an error, and to hear a doubtful answer a second time
LINES, LINES_PC = 8, 4      # games named in one message, and in the small one on the PC
NET, HIDDEN = "net", "hidden"
ERRORS = {NET: "perfect_net", HIDDEN: "perfect_hidden"}      # code: its text
PHONE_ROWS = 200

Found = Mapping[int, tuple[int, int]]


def line(t: Callable[..., str], r: pg.Lost) -> str:
    """One piece of news as a sentence."""
    if r.back:
        return t("perfect_line_back", name=r.name)
    if r.kind == pg.NEW:
        return t("perfect_line_new", name=r.name, n=r.total - r.before, have=r.unlocked, total=r.total)
    return t("perfect_line_gone", name=r.name, have=r.unlocked, total=r.total)


def message(t: Callable[..., str], news: list[pg.Lost], lines: int = LINES) -> str:
    """One text for all news; losses first, long lists are cut."""
    rows = sorted(news, key=lambda r: (r.back > 0, r.name.casefold()))
    mark = "• " if len(rows) > 1 else ""
    out = [mark + line(t, r) for r in rows[:lines]]
    if len(rows) > lines:
        out.append("• " + t("gw_more", n=len(rows) - lines))
    return "\n".join(out)


def ask_steam(s: cfg.Settings, appids: list[int]) -> Found:
    """With a Web API key Steam's server is asked, else the files of the Steam client on this PC."""
    return fetch_achievement_progress(s.api_key, s.steam_id, appids, steam_path=s.steam_path, server_only=bool(s.api_key.strip()))


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows show; made on the program's thread, so they never wait for the disk."""
    rows: tuple[pg.Lost, ...] = ()
    perfect: int = 0            # games at 100 % right now
    good: float = 0.0           # when Steam answered last
    error: str = ""             # net, hidden
    running: bool = False

    @property
    def open(self) -> int:
        return sum(not r.back for r in self.rows)


class PerfectDesk:
    """Everything but the look itself belongs to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 games: Callable[[], Optional[list]], ticked: Callable[[], Iterable[int]], again: Callable[[dict[int, tuple[int, int]]], None],
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, ask: Callable[[cfg.Settings, list[int]], Found] = ask_steam,
                 owner: Callable[[Any], str] = kept.owner, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._games, self._ticked, self._again = settings, tr, games, ticked, again
        self.log, self.post, self.changed, self.desktop, self.phone, self.out = log, post, changed, desktop, phone, out
        self.blocked, self._ask, self._owner, self._clock = blocked, ask, owner, clock
        self._path: Any = None
        self._books: dict[str, pg.Book] = {}
        self._account = ""
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._last_try = 0.0
        self._error = ""
        self._cut = False           # the last look by itself was stopped before its end
        self._known = False         # whose library it is was found out
        self.view = View()

    @property
    def running(self) -> bool:
        return self._thread is not None

    # -- the file ------------------------------------------------------------------------------------
    def _load(self) -> dict[str, pg.Book]:
        path = cfg.DATA_DIR / pg.FILE       # the folder can move while the program runs
        if path != self._path:
            self._books, self._path = pg.load(path), path
        return self._books

    def _book(self) -> Optional[pg.Book]:
        return self._load().get(self._account) if self._account else None

    def _save(self) -> None:
        try:
            pg.save(self._path, self._books)
        except OSError as exc:
            dlog_warn("perfect", f"{pg.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self.running or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        if not self._known:                 # reads a file of the Steam client, so not on this thread
            self._run(self._find_owner)
            return
        o, book, at = pg.options_from(self._settings()), self._book(), self._clock()
        if not o["perfect_on"] or not self._games():
            self._show()
            return
        rest = RETRY if self._error or self._cut or book is not None and book.doubt else o["perfect_hours"] * 3600.0
        last = max(self._last_try, book.good if book is not None else 0.0)
        if not 0 <= at - last < rest:       # also when the clock was set back
            self._begin(False)
        else:
            self._let_go(o)
        self._show()

    def options_changed(self) -> None:
        steam_id = str(self._settings().steam_id or "").strip()
        if steam_id.isdigit() and steam_id != self._account:
            self._account, self._last_try, self._error = steam_id, 0.0, ""
        self._known, self._next = False, 0.0
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now."""
        self._stop.set()                    # an answer on its way belongs to the other one
        self._account, self._last_try, self._error = "", 0.0, ""
        self.options_changed()

    def start(self) -> bool:
        """Ask Steam now, also while the automatic look is off."""
        if self.running or self.blocked() or not self._games():
            return False
        self._begin(True)
        return True

    def stop(self) -> None:
        self._stop.set()

    def _run(self, work: Callable[[], Callable[[], None]], stopped: Callable[[], None] = lambda: None) -> None:
        stop = self._stop = threading.Event()

        def body() -> None:
            done = work()

            def finish() -> None:
                self._thread = None
                stopped() if stop.is_set() else done()
                self._show()

            self.post(finish)

        self._thread = threading.Thread(target=body, name="perfect-games", daemon=True)
        self._thread.start()

    def _find_owner(self) -> Callable[[], None]:
        account = self._whose(self._settings())

        def done() -> None:
            self._account, self._known, self._next = account, True, 0.0

        return done

    def _whose(self, s: cfg.Settings) -> str:
        try:
            return self._owner(s)
        except Exception as exc:  # noqa: BLE001 - tried again later
            dlog_warn("perfect", f"owner: {exc.__class__.__name__}")
            return ""

    def _begin(self, manual: bool) -> None:
        s, o = dataclasses.replace(self._settings()), pg.options_from(self._settings())
        games = {g.appid: g for g in self._games() or [] if g.has_stats and (o["perfect_family"] or g.kind != "family")}
        path = cfg.DATA_DIR
        at, before = self._clock(), (self._last_try, self._cut)
        self._last_try, self._cut = at, False

        def work() -> Callable[[], None]:
            found: Found = {}
            account = self._whose(s)
            try:
                breathe()
                found = self._ask(s, list(games)) if games and account else {}
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("perfect", f"{exc.__class__.__name__}: {exc}")
            return lambda: self._done(account, found, games, manual, path)

        def stopped() -> None:
            if self._last_try == at:        # nothing was read, so it does not count as a look
                self._last_try, self._cut = before if manual else (at, True)

        self._run(work, stopped)
        self._show()

    def _done(self, account: str, found: Found, games: dict[int, Any], manual: bool, path: Any) -> None:
        if path != cfg.DATA_DIR or not account or self._settings().steam_id.strip() not in ("", account):
            return                          # the data folder or the account is another one meanwhile
        t, before = self._tr(), self._error
        self._account, self._known = account, True
        self._error = "" if any(have for have, _total in found.values()) else HIDDEN if found else NET if games else ""
        if self._error:
            if manual or self._error != before:
                self.log(f"{t('perfect_title')}: {t(ERRORS[self._error])}")
            return
        o, at = pg.options_from(self._settings()), self._clock()
        book = self._load().setdefault(account, pg.Book())
        ticked = {a for a in self._ticked() if a in games and not games[a].achievements_protected}
        news = book.look(found, {a: g.name for a, g in games.items()}, ticked, at)
        book.forget(o["perfect_keep_days"], at)
        self._let_go(o, save=False)
        self._save()
        self._tell(o, pg.worth_telling(o, news))
        if manual:
            self._show()
            self.log(self.summary())

    # -- back to the achievements mode ---------------------------------------------------------------
    def _let_go(self, o: dict[str, Any], save: bool = True) -> None:
        """Games whose waiting time is over may be unlocked again."""
        book = self._book()
        if book is None or not o["perfect_on"]:
            return
        due = book.due(o, self._clock())
        if due:
            self._free(book, due, o)
            if save:
                self._save()

    def _free(self, book: pg.Book, appids: Iterable[int], o: dict[str, Any]) -> list[pg.Lost]:
        rows = [r for r in (book.lost.get(a) for a in appids) if r is not None and not r.back]
        for r in rows:
            r.free = self._clock()
        pg.set_held(book, o)
        if rows:
            self._again({r.appid: (r.unlocked, r.total) for r in rows})
        return rows

    def taken(self, appids: Iterable[int]) -> None:
        """The person has started these games by hand, so there is nothing to wait for."""
        book = self._book()
        rows = [r for r in (book.lost.get(a) for a in appids) if r is not None and not r.back and not r.free] if book is not None else []
        for r in rows:
            r.free = self._clock()
        if rows:
            self._save()
            self._show()

    def unlock_again(self, appids: Optional[Iterable[int]] = None) -> int:
        """By hand: the achievements mode takes these games (or every open one) the next time. Returns how many."""
        book = self._book()
        if book is None:
            return 0
        rows = self._free(book, list(book.lost) if appids is None else appids, pg.options_from(self._settings()))
        if rows:
            self._save()
            self._show()
        return len(rows)

    def mute(self, appids: Iterable[int], muted: bool) -> bool:
        """Nothing is reported about these games any more; the list still shows them."""
        book = self._book()
        rows = [r for r in (book.lost.get(a) for a in appids) if r is not None] if book is not None else []
        for r in rows:
            r.muted = muted
        if rows:
            self._save()
            self._show()
        return bool(rows)

    def own_doing(self, appid: int, have: int, total: int) -> None:
        """The exact numbers of one game were just read; the person may have locked something by hand."""
        book = self._book()
        if book is not None and book.own_doing(appid, have, total):
            self._save()
            self._show()

    # -- news ----------------------------------------------------------------------------------------
    def _show(self) -> None:
        book, o = self._book(), pg.options_from(self._settings())
        pg.set_held(book, o)
        rows = tuple(dataclasses.replace(r) for r in book.rows()) if book is not None else ()
        perfect = len(book.perfect) - sum(not r.back and r.appid in book.perfect for r in book.lost.values()) if book is not None else 0
        view = View(rows, perfect, book.good if book is not None else 0.0, self._error, self.running)
        if view != self.view:
            self.view = view
            self.changed()

    def open_for(self, place: str) -> int:
        """Games that lost their 100 %, as many as the list of this place shows."""
        return sum(not r.back for r in hidden_games.shown(self.view.rows, self._settings(), place))

    def summary(self) -> str:
        t = self._tr()
        return f"{t('perfect_title')}: {t('perfect_sum', n=self.view.perfect, lost=self.view.open)}"

    def _tell(self, o: dict[str, Any], news: list[pg.Lost]) -> None:
        if not news:
            return
        t, s = self._tr(), self._settings()
        title = t("perfect_title")
        self.log(f"💯 {title}: " + " ".join(message(t, news).splitlines()))
        here, away = (hidden_games.shown(news, s, place) for place in (hidden_games.TOOLS, hidden_games.PHONE))   # no message names a hidden game
        if here and o["perfect_desktop"]:
            self.desktop(title, message(t, here, LINES_PC))
        if away:
            text, plain = message(t, away), t("perfect_plain", n=len(away))
            if o["perfect_phone"]:
                self.phone(title, text, plain)
            self.out(title, text, plain)

    # -- the phone -----------------------------------------------------------------------------------
    def for_phone(self) -> Optional[dict]:
        """For the phone app; ``None`` = nobody has looked yet and nobody will."""
        o, v = pg.options_from(self._settings()), self.view
        if not o["perfect_on"] and not v.good:
            return None
        rows = self._for_phone()
        return {"on": o["perfect_on"], "perfect": v.perfect, "open": self.open_for(hidden_games.PHONE), "good": int(v.good), "busy": v.running, "error": v.error,
                "again": o["perfect_again"], "wait_days": o["perfect_wait_days"],
                "games": [{**dataclasses.asdict(r), "at": int(r.at), "back": int(r.back), "free": int(r.free)} for r in rows[:PHONE_ROWS]]}

    def _for_phone(self) -> list[pg.Lost]:
        """Without the hidden games (v3.2.2)."""
        return hidden_games.shown(self.view.rows, self._settings(), hidden_games.PHONE)

    def action(self, action: str, body: dict) -> dict:
        """What a phone may ask for: ``perfect_look``, ``perfect_again``, ``perfect_mute``."""
        t = self._tr()
        if action == "perfect_look":
            if not self.running and not self.start():
                return {"ok": False, "error": t("library_missing")}
            return {"ok": True, "message": t("perfect_looking")}
        appid = body.get("appid")
        if appid is not None and (not isinstance(appid, int) or isinstance(appid, bool)) or appid is None and action != "perfect_again":
            return {"ok": False, "error": "appid"}
        if action == "perfect_mute":
            done = self.mute([appid], body.get("value") is not False)       # type: ignore[list-item]
            return {"ok": True, "message": ""} if done else {"ok": False, "error": "unknown game"}
        if action == "perfect_again":
            if body.get("confirm") is not True:
                return {"ok": False, "error": "confirm required"}
            count = self.unlock_again([r.appid for r in self._for_phone()] if appid is None else [appid])   # never one the person cannot see
            return {"ok": True, "message": t("perfect_queued", n=count)} if count else {"ok": False, "error": "unknown game"}
        return {"ok": False, "error": "unknown action"}
