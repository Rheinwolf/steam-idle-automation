"""Keeps :mod:`game_news` up to date on a thread of its own and brings what is new (v3.2.4), no window in here.

One round asks for a few games with a pause between them, then the next look decides anew whose turn it is. When Steam
says "too many" the next round waits an hour, and twice as long after every further refusal.

The book and the marks have a lock of their own, so the window and the threads of the remote server read them directly.
"""
from __future__ import annotations

import threading
import time
from collections import OrderedDict, deque
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, game_news as gn, hidden_games, market as mk
from .debug_log import dlog_warn
from .give_way import breathe
from .i18n import steam_language

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 120.0       # the start of the program has more important things to do
ROUND = 20                  # games per round
LOOK_NOW = 60               # games "Look now" asks for
ONE_GAME = 20               # posts when somebody opens the news of one game
YOUNG = 600.0               # opened again within ten minutes: Steam is not asked again
HOUR, DAY = 3600.0, 86400.0
ARTICLES = 30               # whole articles that are kept in memory
LINES = 8                   # posts named in one message …
LINES_PC = 4                # … and in the small one on the PC
PAGE_MAX = 100
ODD_MAX = 3                 # so many answers in a row that make no sense: Steam has changed something
SETTLED = 14 * DAY          # "all read" names newer posts one by one: a game that is asked later may still bring some


def message(t: Callable[..., str], posts: list[gn.Post], names: Mapping[int, str], lines: int, links: bool) -> str:
    out = []
    for p in posts[:lines]:
        out.append(("• " if len(posts) > 1 else "") + f"{names.get(p.appid, f'App {p.appid}')}: {p.name}")
        if links and len(posts) == 1:
            out.append(gn.post_url(p))
    if len(posts) > lines:
        out.append("• " + t("gw_more", n=len(posts) - lines))
    return "\n".join(out)


class NewsDesk:
    """``tick`` and ``options_changed`` belong to the program's thread, everything else may be called from anywhere."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 games: Callable[[], Iterable[Any]], log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, get: gn.Fetch = gn.fetch,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._games, self.log, self.post, self.changed = settings, tr, games, log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._get, self._clock = get, clock
        self._lock = threading.RLock()
        self._one = threading.Lock()                # one question of a person at a time
        self._book: Optional[gn.Book] = None
        self._marks: Optional[gn.Marks] = None
        self._rules = mk.Cleaned(gn.options_from, gn.DEFAULTS)
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._asked: deque[float] = deque()         # when Steam was asked, for the limit per hour
        self._rest_until = 0.0
        self._refused = 0
        self._articles: OrderedDict[tuple[str, str], gn.Article] = OrderedDict()
        self._deep: dict[int, float] = {}           # games whose own page was opened, and when they were asked for it
        self._waiting: dict[str, gn.Post] = {}      # new posts for the next message
        self._told_at = 0.0
        self.error = ""
        self.done = self.total = 0

    # -- what is known -------------------------------------------------------------------------------
    @property
    def running(self) -> bool:
        return self._thread is not None

    @property
    def options(self) -> dict[str, Any]:
        return self._rules(self._settings())

    def _here(self) -> tuple[gn.Book, gn.Marks]:
        """The folders can move while the program runs. With the lock held."""
        if self._book is None or self._book.folder != cfg.CACHE_DIR:
            self._book = gn.Book(cfg.CACHE_DIR)
        path = cfg.DATA_DIR / gn.STATE_FILE
        if self._marks is None or self._marks.path != path:
            self._marks = gn.Marks(path)
            if self._marks.new:         # the first list is not one mountain of unread posts
                self._marks.all_until = int(self._clock() - SETTLED)
        self._book.look_again()
        return self._book, self._marks

    def games(self) -> list[gn.Owned]:
        return gn.owned(list(self._games() or ()))

    def rows(self, place: str = "", **what: Any) -> list[gn.Row]:
        """``place``: leaves out what is hidden there (hidden_games), unless one game is asked for by its number."""
        games = self.games()
        if place and not what.get("appid"):
            games = hidden_games.shown(games, self._settings(), place)
        with self._lock:
            book, marks = self._here()
            return gn.rows(games, book.shelves, marks, self.options, self._clock(), **what)

    def unread(self, place: str = "") -> int:
        return len(self.rows(place, unread=True))

    def state(self) -> dict[str, Any]:
        """How far the reading is: games that were read, all that are looked at, when the last answer came."""
        games = self.games()
        with self._lock:
            book, marks = self._here()
            mine = [g.appid for g in gn.wanted(games, self.options, marks)]
            times = [s.at for a in mine if (s := book.shelves.get(a)) is not None]
            return {"games": len(mine), "read": len(times), "last": max(times, default=0.0), "running": self.running,
                    "done": self.done, "total": self.total, "error": self.error,
                    "stars": len(marks.stars), "hidden": len(marks.hidden), "rest": max(0.0, self._rest_until - self._clock())}

    def is_star(self, appid: int) -> bool:
        with self._lock:
            return appid in self._here()[1].stars

    def is_hidden(self, appid: int) -> bool:
        with self._lock:
            return appid in self._here()[1].hidden

    # -- what a person does ----------------------------------------------------------------------------
    def _mark(self, change: Callable[[gn.Marks], Any]) -> None:
        with self._lock:
            marks = self._here()[1]
            change(marks)
            marks.save()
        self.changed()

    def set_star(self, appid: int, on: bool) -> None:
        self._mark(lambda m: (m.stars.add(appid), m.hidden.discard(appid)) if on else m.stars.discard(appid))

    def set_hidden(self, appid: int, on: bool) -> None:
        self._mark(lambda m: (m.hidden.add(appid), m.stars.discard(appid)) if on else m.hidden.discard(appid))

    def show_all(self) -> None:
        self._mark(lambda m: m.hidden.clear())

    def set_read(self, posts: Iterable[gn.Post], on: bool = True) -> None:
        posts = list(posts)

        def change(m: gn.Marks) -> None:
            for p in posts:
                if on:
                    m.read[p.gid] = p.date
                else:
                    m.read.pop(p.gid, None)
            if not on and posts and min(p.date for p in posts) <= m.all_until:
                # everything up to a day counts as read: the others of that time are named one by one from now on
                back = {p.gid for p in posts}
                old = m.all_until
                m.all_until = 0
                m.read.update({p.gid: p.date for s in self._here()[0].shelves.values() for p in s.posts
                               if p.date <= old and p.gid not in back})
        self._mark(change)

    def read_all(self) -> None:
        """Everything that is in the list now. A fresh post of a game that is asked only later still counts as new."""
        def change(m: gn.Marks) -> None:
            m.all_until = max(m.all_until, int(self._clock() - SETTLED))
            m.read.update({p.gid: p.date for s in self._here()[0].shelves.values() for p in s.posts if p.date > m.all_until})
        self._mark(change)

    # -- reading ---------------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next:
            return
        self._next = now + LOOK_SECONDS
        opts = self.options
        if not self.running:
            self._tell(opts)
        if self.running or self.blocked() or not opts["gn_on"] or self._clock() < self._rest_until:
            return
        room = min(ROUND, opts["gn_most_hour"] - self._used())
        games = self.games()
        if room <= 0 or not games:
            return
        with self._lock:
            book, marks = self._here()
            line = gn.due(games, book.shelves, opts, marks, self._clock(), room)
        if line:
            self._begin(line, False)

    def options_changed(self) -> None:
        self._next = 0.0
        self.changed()

    def _used(self) -> int:
        """Questions in the last hour."""
        now = self._clock()
        while self._asked and not 0 <= now - self._asked[0] < HOUR:
            self._asked.popleft()
        return len(self._asked)

    def start(self) -> bool:
        """"Look now": the games that matter most, also while the automatic look is off."""
        if self.running or self.blocked():
            return False
        opts, games = self.options, self.games()
        with self._lock:
            line = gn.first_ones(games, opts, self._here()[1], LOOK_NOW)
        if not line:
            return False
        self._begin(line, True)
        return True

    def stop(self, wait: float = 0.0) -> None:
        self._stop.set()
        thread = self._thread
        if wait and thread is not None:
            thread.join(wait)

    def _begin(self, line: list[gn.Owned], manual: bool) -> None:
        stop = self._stop = threading.Event()       # one of its own: an old thread that is still ending stays stopped
        opts = dict(self.options)
        self.done, self.total = 0, len(line)

        def work() -> None:
            found: list[gn.Post] = []
            read: list[int] = []
            code, odd = "", 0
            try:
                for g in line:
                    if stop.is_set() or read and stop.wait(opts["gn_pause"]):
                        break
                    breathe()
                    try:
                        found += self._ask(g, opts)
                        odd = 0
                    except gn.SourceError as exc:
                        odd += 1
                        if exc.code != gn.CHANGED or odd >= ODD_MAX:
                            raise
                        with self._lock:        # one strange answer must not hold up all the others
                            self._here()[0].put_off(g.appid, g.name, self._clock())
                    read.append(g.appid)
                    self.done = len(read)
                    if manual:
                        self.changed()
            except gn.SourceError as exc:
                code = exc.code
            except Exception as exc:  # noqa: BLE001 - tried again later
                dlog_warn("news", f"{exc.__class__.__name__}: {exc}")
                code = gn.CHANGED
            with self._lock:
                if self._book is not None:
                    self._book.save(read)
            self.post(lambda: self._done(found, code, manual, stop.is_set()))

        self._thread = threading.Thread(target=work, name="game-news", daemon=True)
        self._thread.start()
        self.changed()

    def _ask(self, g: gn.Owned, opts: Mapping[str, Any], count: int = 0) -> list[gn.Post]:
        self._asked.append(self._clock())
        posts = gn.read_game(g.appid, opts, count, self._get)
        with self._lock:
            return self._here()[0].take(g.appid, g.name, posts, self._clock(), opts, count > 0)

    def _answer(self, code: str) -> None:
        """What the last question came to, and how long to leave Steam alone."""
        self.error = code
        if code in (gn.BUSY, gn.CHANGED):
            self._refused += 1
            self._rest_until = self._clock() + min(DAY, HOUR * 2 ** (self._refused - 1))
        elif code == gn.NET:
            self._rest_until = self._clock() + 300
        else:
            self._refused, self._rest_until = 0, 0.0

    def _done(self, found: list[gn.Post], code: str, manual: bool, stopped: bool) -> None:
        self._thread = None
        before = self.error
        if code or not stopped:
            self._answer(code)
        t, opts = self._tr(), self.options
        if code and (manual or code != before):
            self.log(f"{t('gn_title')}: {t(gn.ERRORS[code])}")
        games = self.games()
        with self._lock:
            self._waiting.update({p.gid: p for p in gn.worth_telling(found, games, opts, self._here()[1])})
        self._tell(opts)
        self.changed()

    # -- telling ---------------------------------------------------------------------------------------
    def _tell(self, opts: Mapping[str, Any]) -> None:
        if not self._waiting or 0 <= self._clock() - self._told_at < opts["gn_bundle"] * 60:
            return
        games = self.games()
        with self._lock:            # read, hidden or switched off in the meantime
            posts = sorted(gn.worth_telling(self._waiting.values(), games, opts, self._here()[1]), key=lambda p: -p.date)
        self._waiting = {}
        if not posts:
            return
        self._told_at = self._clock()
        names = {g.appid: g.name for g in games}
        t = self._tr()
        title, text = t("gn_title"), message(t, posts, names, LINES_PC, False)
        full, plain = message(t, posts, names, LINES, True), t("gn_plain", n=len(posts))     # plain: no names may travel
        self.log(f"📰 {title}: " + " ".join(text.splitlines()))
        if opts["gn_desktop"]:
            self.desktop(title, text)
        if opts["gn_phone"]:
            self.phone(title, full, plain)
        self.out(title, full, plain)

    # -- one game, one article (a thread that may wait) --------------------------------------------------
    def read_one(self, appid: int, name: str = "") -> str:
        """The news of one game, now. Returns the code of an error or nothing."""
        if self.blocked():
            return gn.NET
        with self._one:
            with self._lock:
                shelf = self._here()[0].shelves.get(appid)
            if shelf is not None and 0 <= self._clock() - self._deep.get(appid, 0.0) < YOUNG:
                return ""
            if self._clock() < self._rest_until and self.error != gn.NET:
                return self.error
            try:
                self._ask(gn.Owned(appid, name or (shelf.name if shelf else "")), self.options, ONE_GAME)
            except gn.SourceError as exc:
                self._answer(exc.code)
                return exc.code
            with self._lock:
                self._deep[appid] = self._clock()
                self._here()[0].save([appid])
        self.changed()
        return ""

    def article(self, appid: int, gid: str) -> Optional[gn.Article]:
        """The whole text; ``None`` = nobody knows this post. Raises :class:`game_news.SourceError`."""
        language = steam_language(self._tr().language)
        opts = self.options
        key = (gid, language if opts["gn_translate"] else "")
        with self._one:
            with self._lock:
                post, kept = self._here()[0].find(appid, gid), self._articles.get(key)
                if kept is not None:
                    self._articles.move_to_end(key)
                    return kept
            if post is None:
                return None
            if self._clock() < self._rest_until and self.error == gn.BUSY:
                raise gn.SourceError(gn.BUSY)
            self._asked.append(self._clock())
            try:
                found, titles = gn.read_article(post, opts, language, self._get)
            except gn.SourceError as exc:
                self._answer(exc.code)
                raise
            with self._lock:
                self._articles[key] = found
                while len(self._articles) > ARTICLES:
                    self._articles.popitem(last=False)
                book = self._here()[0]
                if titles and book.titles(appid, titles):
                    book.save([appid])
        return found

    # -- the phone, threads of the remote server -----------------------------------------------------------
    @staticmethod
    def _row(r: gn.Row) -> dict[str, Any]:
        p = r.post
        return {"appid": p.appid, "game": r.game, "id": p.gid, "title": p.name, "date": p.date, "kind": p.kind,
                "source": p.source, "text": p.text, "url": gn.post_url(p), "read": r.read, "star": r.star}

    def answer(self, view: str = gn.ALL, words: str = "", offset: int = 0, limit: int = 40, appid: int = 0,
               unread: bool = False, stars: bool = False) -> dict[str, Any]:
        """The list for a phone. With ``appid`` Steam is asked for this game first when its posts are not young."""
        if appid:
            game = next((g for g in self.games() if g.appid == appid), None)
            if game is None:
                return {"ok": False, "error": "unknown game"}
            self.read_one(appid, game.name)
        view = view if view in gn.VIEWS else gn.ALL
        found = self.rows(hidden_games.PHONE, view=view, unread=unread, stars=stars, appid=appid, words=words)
        offset, limit = max(0, offset), max(1, min(PAGE_MAX, limit))
        state = self.state()
        return {"ok": True, "total": len(found), "offset": offset, "unread": self.unread(hidden_games.PHONE), "press": self.options["gn_press"],
                "items": [self._row(r) for r in found[offset:offset + limit]],
                **{k: state[k] for k in ("games", "read", "running", "done", "error")}, "all": state["total"],
                "last": int(state["last"]), "star": bool(appid) and self.is_star(appid), "on": self.options["gn_on"],
                "open_reads": self.options["gn_open_reads"]}

    def answer_article(self, appid: int, gid: str) -> tuple[int, dict[str, Any]]:
        try:
            found = self.article(appid, gid)
        except gn.SourceError as exc:
            return 502, {"ok": False, "error": self._tr()(gn.ERRORS[exc.code]), "code": exc.code}
        if found is None:
            return 404, {"ok": False, "error": "unknown post"}
        with self._lock:
            book, marks = self._here()
            shelf = book.shelves.get(appid)
            row = gn.Row(found.post, shelf.name if shelf else f"App {appid}", marks.is_read(found.post), appid in marks.stars)
        return 200, {"ok": True, **self._row(row), "blocks": [[b.kind, b.text] for b in found.blocks],
                     "cut": found.cut, "translated": found.translated, "open_reads": self.options["gn_open_reads"]}

    def change(self, body: Mapping[str, Any]) -> dict[str, Any]:
        """``read`` (one post, or all of them), ``unread``, ``star`` or ``look``. Who may do what is the server's matter."""
        do, appid = body.get("do"), body.get("appid")
        appid = appid if isinstance(appid, int) and not isinstance(appid, bool) else 0
        if do == "look":
            self.post(lambda: self.start() and None)
        elif do == "read" and body.get("all") is True:
            self.read_all()
        elif do in ("read", "unread"):
            with self._lock:
                post = self._here()[0].find(appid, str(body.get("id") or ""))
            if post is None:
                return {"ok": False, "error": "unknown post"}
            self.set_read([post], do == "read")
        elif do == "star" and any(g.appid == appid for g in self.games()):
            self.set_star(appid, body.get("on") is not False)
        else:
            return {"ok": False, "error": "unknown command"}
        return {"ok": True}
