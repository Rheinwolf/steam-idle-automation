"""Trading card farming (checklist #15).

Steam drops trading cards while a game runs, until the game's "card drops
remaining" counter reaches zero. That counter is only shown on the owner's own
badges page on steamcommunity.com, so this module

* reads the badges page (all pages) with the login cookie the app already has,
* lists the games that still have drops left, and
* runs a small farming loop: idle up to N of those games, look at the badges
  page again every few minutes, stop the games whose drops are used up and
  start the next ones, until nothing is left or the person stops it.

v3.0.4: all open cards in one sweep. Steam hands out next to nothing while several
games run, and some accounts get no card at all before a game has a few hours. So
the sweep lets all games below that mark run side by side first, then plays one
game after the other. In between it looks at the page of the running game alone,
notices each card that has arrived and closes the game with its last one.

The farming loop is written against small injectable callables (fetch, look,
start, sleep, clock) so it can be tested without Steam.
"""

from __future__ import annotations

import heapq
import html
import http.cookiejar
import re
import threading
import time
import urllib.request
from dataclasses import dataclass, replace
from typing import Callable, Iterable, Optional, Protocol

from . import community_login
from .freepackages import USER_AGENT, SteamWebSession

COMMUNITY_DOMAIN = "steamcommunity.com"
BADGES_URL = "https://steamcommunity.com/profiles/{steamid}/badges/"
MAX_PAGES = 40
DEFAULT_CHECK_MINUTES = 20
MIN_CHECK_MINUTES = 5
MAX_CHECK_MINUTES = 120
GAME_URL = "https://steamcommunity.com/profiles/{steamid}/gamecards/{appid}/?l=english"
QUICK_GAMES = 4             # the page of a single game is only read while so few of them run
PACE_MINUTES = 30.0         # about one card in half an hour, until there are times of our own

# v3.7.5: Steam puts other attributes in front of the class now, so only the class counts, wherever it stands
_ROW_SPLIT_RE = re.compile(r'<div\s(?:[^<>]*\s)?class="(?:[^"<>]*\s)?badge_row[\s"]')
_APPID_RE = re.compile(r'/gamecards/(\d+)/?(\?[^"\']*)?["\']')
_DROPS_RE = re.compile(r'(\d[\d,.]*)\s+card drops?\s+remaining', re.I)
_NO_DROPS_RE = re.compile(r'No card drops remaining', re.I)
_TITLE_RE = re.compile(r'<div\s(?:[^<>]*\s)?class="(?:[^"<>]*\s)?badge_title[\s"][^<>]*>\s*(.*?)(?:&nbsp;|<span|</div>)', re.S)
_HOURS_RE = re.compile(r'([\d,.]+)\s+hrs? on record', re.I)
_PAGE_RE = re.compile(r'class="pagelink"[^>]*>\s*(\d+)\s*<')
_LOGIN_RE = re.compile(r'g_steamID\s*=\s*false|/login/home|id="loginForm"', re.I)


@dataclass(frozen=True)
class CardGame:
    appid: int
    name: str
    drops: int
    hours: float = 0.0


def steamid_from_login_secure(value: str) -> Optional[int]:
    """The SteamID64 sits in front of ``||`` (or ``%7C%7C``) in steamLoginSecure."""
    raw = (value or "").strip().replace("%7C%7C", "||").replace("%7c%7c", "||")
    head = raw.split("||", 1)[0]
    if head.isdigit() and len(head) == 17 and head.startswith("7656"):
        return int(head)
    return None


def _number(text: str) -> float:
    return float(text.replace(",", "")) if text else 0.0


CHANGED = "changed"         # the text of the error, the programs say it in their own words


class PageChanged(Exception):
    """Steam's badges page is there, but nothing on it can be read. That is not the same as "no badges" (v3.7.5)."""


def check_badges_page(page: str) -> None:
    """Raises :class:`PageChanged` when the page links to badges and not one of their rows is found."""
    if "/gamecards/" in (page or "") and not _ROW_SPLIT_RE.search(page):
        raise PageChanged(CHANGED)


def _title(chunk: str) -> str:
    found = _TITLE_RE.search(chunk)
    return html.unescape(re.sub(r"<[^>]+>", "", found.group(1))).strip() if found else ""


def badge_names(page: str) -> dict[int, str]:
    """AppID and name of every badge of a game or an event, also of those that are finished."""
    out: dict[int, str] = {}
    for chunk in _ROW_SPLIT_RE.split(page or "")[1:]:
        app, name = _APPID_RE.search(chunk), _title(chunk)
        if app and name:
            out.setdefault(int(app[1]), name)
    return out


def parse_badges_page(page: str) -> list[CardGame]:
    """Games on one badges page that show a card-drop counter (0 included)."""
    games: list[CardGame] = []
    seen: set[int] = set()
    for chunk in _ROW_SPLIT_RE.split(page or "")[1:]:
        app_m = _APPID_RE.search(chunk)
        if not app_m or (app_m.group(2) and "border=1" in app_m.group(2)):
            continue  # not a game badge, or the foil row of a game
        appid = int(app_m.group(1))
        if appid in seen:
            continue
        drops_m = _DROPS_RE.search(chunk)
        if drops_m:
            drops = int(_number(drops_m.group(1)))
        elif _NO_DROPS_RE.search(chunk):
            drops = 0
        else:
            continue
        name = _title(chunk)
        hours_m = _HOURS_RE.search(chunk)
        games.append(CardGame(appid, name or f"App {appid}", drops, _number(hours_m.group(1)) if hours_m else 0.0))
        seen.add(appid)
    return games


@dataclass(frozen=True)
class SetCard:
    name: str
    owned: int


_CARD_SPLIT_RE = re.compile(r'<div\s(?:[^<>]*\s)?class="(?:[^"<>]*\s)?badge_card_set_card\b')
_CARD_TEXT_RE = re.compile(
    r'class="badge_card_set_text(?!_)[^"]*"[^>]*>\s*(?:<div class="badge_card_set_text_qty"[^>]*>\s*\((\d+)\)\s*</div>)?'
    r'\s*(.*?)\s*</div>', re.S)


def parse_card_set(page: str) -> list[SetCard]:
    """The cards of one badge with how many of each are owned."""
    out: list[SetCard] = []
    for chunk in _CARD_SPLIT_RE.split(page or "")[1:]:
        text = _CARD_TEXT_RE.search(chunk)      # the first text is the name, the second "1 of 8, Series 1"
        name = html.unescape(re.sub(r"<[^>]+>", "", text[2])).strip() if text else ""
        if text and name and not any(c.name == name for c in out):
            out.append(SetCard(name, int(text[1]) if text[1] else 0 if "unowned" in chunk[:80] else 1))
    return out


def page_count(page: str) -> int:
    numbers = [int(n) for n in _PAGE_RE.findall(page or "")]
    return max([1, *numbers])


def looks_logged_out(page: str, final_url: str = "") -> bool:
    return "/login" in (final_url or "") or bool(_LOGIN_RE.search(page or ""))


# v1.6.1: which game is farmed first
ORDERS = ("fewest_drops", "most_drops", "least_played", "most_played", "name", "appid", "random")
WARMUP_MAX_HOURS = 10.0


def normalize_order(value: object) -> str:
    return value if isinstance(value, str) and value in ORDERS else ORDERS[0]


def _mix(appid: int, seed: int) -> int:
    """The same shuffle in both programs, and the same one in every round of a run."""
    return ((appid ^ seed) * 2654435761) % 4294967296


def with_drops(games: Iterable[CardGame], excluded: Iterable[int] = (), order: str = ORDERS[0],
               seed: int = 0) -> list[CardGame]:
    """Games with drops left in the chosen order (fewest drops first finishes badges early)."""
    skip = set(excluded)
    left = [g for g in games if g.drops > 0 and g.appid not in skip]
    first: dict[str, Callable[[CardGame], float]] = {
        "fewest_drops": lambda g: g.drops, "most_drops": lambda g: -g.drops, "least_played": lambda g: g.hours,
        "most_played": lambda g: -g.hours, "appid": lambda g: g.appid, "random": lambda g: _mix(g.appid, seed)}
    rank = first.get(order, lambda _g: 0)
    left.sort(key=lambda g: (rank(g), g.name.lower(), g.appid))
    return left


def pick_round(todo: list[CardGame], parallel: int, warmup_hours: float = 0.0,
               warmup_parallel: int = 1, running: Iterable[int] = ()) -> list[CardGame]:
    """The games that should run now; those in ``running`` keep their place.

    Many games only drop cards after some hours. While any game is below ``warmup_hours``, those run
    first and side by side; afterwards farming goes on with the usual number of games.
    """
    cold, on = [g for g in todo if g.hours < warmup_hours], set(running)
    now = sorted(cold or todo, key=lambda g: g.appid not in on)
    return now[:max(1, warmup_parallel if cold else parallel)]


# v3.0.4: how the games are worked through
SWEEP, ALL, OWN = MODES = ("sweep", "all", "own")
MAX_GAMES = 32
SWEEP_HOURS = 3.0
QUICK_MAX, SKIP_MAX_HOURS = 30, 48.0
TELL = ("card", "game", "end", "off")       # what the phone hears about


def normalize_mode(value: object) -> str:
    return value if isinstance(value, str) and value in MODES else SWEEP


def plan(mode: str, sweep_hours: float, parallel: int, warmup_hours: float, warmup_parallel: int) -> tuple[int, float, int]:
    """``(parallel, warmup_hours, warmup_parallel)`` of a mode; only ``own`` uses the last three options."""
    if mode == OWN:
        return parallel, warmup_hours, warmup_parallel
    return (MAX_GAMES, 0.0, 1) if mode == ALL else (1, sweep_hours, MAX_GAMES)


def sweep_minutes(todo: Iterable[CardGame], warmup_hours: float, warmup_parallel: int, pace: float,
                  waited: float = 0.0) -> float:
    """About how long until the last card when one game runs at a time. ``waited``: since the last card."""
    games = list(todo)
    places = [0.0] * max(1, warmup_parallel)
    for hours in (warmup_hours - g.hours for g in games):
        if hours > 0:
            heapq.heapreplace(places, places[0] + hours * 60)
    cards = sum(g.drops for g in games)
    return max(places) + max(0.0, cards * pace - min(waited, pace)) if cards else 0.0


@dataclass(frozen=True)
class Look:
    """What the page of one game says."""
    drops: int
    hours: float = 0.0
    cards: tuple[SetCard, ...] = ()


def parse_game_page(page: str) -> Optional[Look]:
    drops = _DROPS_RE.search(page or "")
    if drops is None and not _NO_DROPS_RE.search(page or ""):
        return None                                                  # another page, or Steam has hiccups
    hours = _HOURS_RE.search(page)
    return Look(int(_number(drops[1])) if drops else 0, _number(hours[1]) if hours else 0.0,
                tuple(parse_card_set(page)))


def new_cards(before: Iterable[SetCard], after: Iterable[SetCard]) -> tuple[str, ...]:
    """The names of the cards that came in between."""
    had = {c.name: c.owned for c in before}
    return tuple(c.name for c in after if c.name in had for _ in range(c.owned - had[c.name]))


@dataclass(frozen=True)
class Progress:
    """Where a game stands, in minutes. ``None``: nobody can tell."""
    warm: Optional[float] = None        # left of the hours it needs first
    since: float = 0.0                  # it has run since its last card, or since it began
    next: Optional[float] = None        # until the next card, 0 = any moment


def normalize_check_minutes(value: object) -> int:
    try:
        minutes = int(float(value))  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return DEFAULT_CHECK_MINUTES
    return max(MIN_CHECK_MINUTES, min(MAX_CHECK_MINUTES, minutes))


class CommunitySession(SteamWebSession):
    """The login cookies for steamcommunity.com, which has a ``steamLoginSecure`` of its own (v1.8.9)."""

    def __init__(self, sessionid: str = "", steam_login_secure: str = "") -> None:
        super().__init__(sessionid, steam_login_secure)
        self._store_secure = self.steam_login_secure

    def open(self, req: urllib.request.Request, timeout: float = 20.0):
        secure = community_login.secure_for(self._store_secure)
        if secure != self.steam_login_secure:
            self.sessionid = self.current_sessionid()
            self.steam_login_secure, self._opener, self._jar = secure, None, None
        return super().open(req, timeout=timeout)

    def _make_cookie(self, name: str, value: str) -> http.cookiejar.Cookie:
        return http.cookiejar.Cookie(
            version=0, name=name, value=value, port=None, port_specified=False,
            domain=COMMUNITY_DOMAIN, domain_specified=True, domain_initial_dot=False,
            path="/", path_specified=True, secure=True, expires=None, discard=True,
            comment=None, comment_url=None, rest={}, rfc2109=False,
        )


def fetch_card_games(session: SteamWebSession, steamid: int,
                     opener: Optional[Callable[..., object]] = None) -> Optional[list[CardGame]]:
    """Every game with a card counter on the badges page; ``None`` when Steam sees no login."""
    fetch = session.open if opener is None else opener
    games: list[CardGame] = []
    seen: set[int] = set()
    pages = 1
    page_no = 1
    while page_no <= min(pages, MAX_PAGES):
        url = BADGES_URL.format(steamid=steamid) + f"?l=english&p={page_no}"
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with fetch(req, timeout=30) as resp:  # type: ignore[operator]
            page = resp.read().decode("utf-8", errors="replace")
            final_url = str(getattr(resp, "geturl", lambda: "")())
        if looks_logged_out(page, final_url):
            return None
        if page_no == 1:
            pages = page_count(page)
        check_badges_page(page)
        for g in parse_badges_page(page):
            if g.appid not in seen:
                seen.add(g.appid)
                games.append(g)
        page_no += 1
    return games


def fetch_game(session: SteamWebSession, steamid: int, appid: int,
               opener: Optional[Callable[..., object]] = None) -> Optional[Look]:
    """The page of one game: far smaller than all badges, and it names the cards."""
    req = urllib.request.Request(GAME_URL.format(steamid=steamid, appid=int(appid)), headers={"User-Agent": USER_AGENT})
    with (session.open if opener is None else opener)(req, timeout=30) as resp:  # type: ignore[operator]
        page = resp.read().decode("utf-8", errors="replace")
        if looks_logged_out(page, str(getattr(resp, "geturl", lambda: "")())):
            return None
    return parse_game_page(page)


class FarmJob(Protocol):
    def running(self) -> bool: ...
    def request_stop(self) -> None: ...


# Events reported by the farmer (first argument of ``on_event``).
EV_ROUND = "round"          # (todo list)
EV_STARTED = "started"      # (CardGame)
EV_FINISHED = "finished"    # (CardGame) drops used up
EV_CARD = "card"            # (CardGame with what is left, names, how many, minutes or 0) a card has arrived
EV_SKIPPED = "skipped"      # (CardGame, hours) no card for so long: the others go first
EV_AUTH = "auth"            # ()
EV_ERROR = "error"          # (message)
EV_DONE = "done"            # () nothing left
EV_STOPPED = "stopped"      # ()
EV_ENDED = "ended"          # () always last: the loop has finished


@dataclass
class _Play:
    """The clock of one game: seconds it has run, also over breaks."""
    hours: float                        # on record when it began
    total: float = 0.0
    waited: float = 0.0                 # since the last card
    began: Optional[float] = None       # None = not running


class CardFarmer:
    """Background loop: idle games with drops, re-check every ``check_minutes``."""

    def __init__(self, fetch: Callable[[], Optional[list[CardGame]]],
                 start: Callable[[CardGame], Optional[FarmJob]],
                 release: Callable[[CardGame], None],
                 on_event: Callable[..., None],
                 max_parallel: int = 1, check_minutes: int = DEFAULT_CHECK_MINUTES,
                 excluded: Iterable[int] = (), order: str = ORDERS[0], warmup_hours: float = 0.0,
                 warmup_parallel: int = 1, seed: int = 0,
                 sleep: Callable[[float], None] = time.sleep,
                 clock: Callable[[], float] = time.monotonic,
                 look: Optional[Callable[[CardGame], Optional[Look]]] = None, quick_minutes: float = 0.0,
                 skip_hours: float = 0.0, pace: float = PACE_MINUTES,
                 room: Callable[[], int] = lambda: MAX_GAMES,
                 on_alone: Callable[[], None] = lambda: None) -> None:
        self.fetch = fetch
        self.start_job = start
        self.release = release
        self.on_event = on_event
        self.max_parallel = max(1, int(max_parallel))
        self.check_seconds = normalize_check_minutes(check_minutes) * 60
        self.excluded = set(excluded)
        self.order, self.seed = normalize_order(order), seed
        self.warmup_hours, self.warmup_parallel = max(0.0, warmup_hours), max(1, int(warmup_parallel))
        self.sleep = sleep
        self.clock = clock
        self.look, self.quick_seconds, self.skip_hours, self.pace = look, quick_minutes * 60, skip_hours, pace
        self.room, self.on_alone = room, on_alone
        self.alone = False                      # the cards need the places other runs have
        self.cards = 0                          # that arrived in this run
        self.jobs: dict[int, tuple[CardGame, FarmJob]] = {}
        self.todo: list[CardGame] = []
        self.rounds = 0
        self.auth_failed = False
        self._plays: dict[int, _Play] = {}
        self._sets: dict[int, tuple[SetCard, ...]] = {}
        self._tired: list[int] = []             # games that kept us waiting: at the end of the queue
        self._stop = threading.Event()
        self._paused = threading.Event()
        self._again = threading.Event()
        self._thread: Optional[threading.Thread] = None

    # -- control ------------------------------------------------------------
    def start(self) -> None:
        self._thread = threading.Thread(target=self.run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()

    def set_paused(self, paused: bool) -> None:
        """#16: while you play yourself every farmed game stops; farming goes on afterwards."""
        if paused:
            self._paused.set()
        else:
            self._paused.clear()

    @property
    def paused(self) -> bool:
        return self._paused.is_set()

    @property
    def stopping(self) -> bool:
        return self._stop.is_set()

    def new_round(self) -> None:
        """An option has changed: do not wait for the next look."""
        self._again.set()

    def running_appids(self) -> set[int]:
        return set(self.jobs)

    # -- the clocks -----------------------------------------------------------
    def _ran(self, play: _Play) -> float:
        began = play.began                      # the window asks from another thread
        return self.clock() - began if began is not None else 0.0

    def _hours(self, game: CardGame) -> float:
        """Steam adds up the playtime late; what ran here counts at once."""
        play = self._plays.get(game.appid)
        return max(game.hours, play.hours + (play.total + self._ran(play)) / 3600) if play is not None else game.hours

    def _waited(self, appid: int) -> float:
        """Seconds without a card. The hours a game needs first do not count, nothing can come there."""
        play = self._plays.get(appid)
        if play is None:
            return 0.0
        ran = self._ran(play)
        warm = play.hours * 3600 + play.total + ran - self.warmup_hours * 3600
        return min(play.waited + ran, max(0.0, warm)) if self.warmup_hours > 0 else play.waited + ran

    def progress(self) -> dict[int, Progress]:
        """Every game that runs or has run already."""
        out, running = {}, self.running_appids()
        for game in list(self.todo):
            if game.appid not in self._plays:
                continue
            since, hours = self._waited(game.appid) / 60, self._hours(game)
            if hours < self.warmup_hours:
                out[game.appid] = Progress(warm=(self.warmup_hours - hours) * 60, since=since)
            else:                               # side by side Steam keeps no pace at all
                out[game.appid] = Progress(since=since, next=max(0.0, self.pace - since)
                                           if running == {game.appid} else None)
        return out

    def minutes_left(self) -> Optional[float]:
        """Until the last card, when the games run one after the other."""
        games = [replace(g, hours=self._hours(g)) for g in list(self.todo)]
        if self.max_parallel != 1 or not games:
            return None
        waited = [self._waited(a) / 60 for a in self.running_appids()] if len(self.jobs) == 1 else [0.0]
        return sweep_minutes(games, self.warmup_hours, self.warmup_parallel, self.pace, max(waited, default=0.0))

    # -- loop ----------------------------------------------------------------
    def _stop_job(self, appid: int) -> None:
        game, job = self.jobs.pop(appid)
        play = self._plays.get(appid)
        if play is not None:
            ran, play.began = self._ran(play), None
            play.total, play.waited = play.total + ran, play.waited + ran
        try:
            job.request_stop()
        finally:
            self.release(game)

    def _stop_all(self) -> None:
        for appid in list(self.jobs):
            self._stop_job(appid)

    def _look(self, game: CardGame) -> Optional[Look]:
        """The game's own page; trouble there only means that the next look has to do."""
        try:
            return self.look(game) if self.look is not None else None
        except Exception:  # noqa: BLE001 - the badges page reports what is really wrong
            return None

    def _arrived(self, before: CardGame, now: CardGame, seen: Optional[Look] = None) -> None:
        """Fewer cards left than before: say which one has come."""
        appid, count = now.appid, before.drops - now.drops
        if count <= 0 or appid not in self._plays:
            return
        old = self._sets.get(appid)
        seen = seen if seen is not None or old is None else self._look(now)
        names = new_cards(old, seen.cards) if seen is not None and old is not None else ()
        if seen is not None:
            self._sets[appid] = seen.cards
        warm = self.warmup_hours > 0 and before.hours < self.warmup_hours
        minutes = self._waited(appid) / 60 if set(self.jobs) == {appid} and not warm else 0.0
        play = self._plays[appid]
        play.total, play.waited = play.total + self._ran(play), 0.0
        if play.began is not None:
            play.began = self.clock()
        self.cards += count
        if appid in self._tired:
            self._tired.remove(appid)
        self.on_event(EV_CARD, now, names[:count], count, minutes / count)

    def _finish(self, game: CardGame) -> None:
        self._stop_job(game.appid)
        self.on_event(EV_FINISHED, game)

    def quick_look(self) -> bool:
        """The pages of the running games alone. True: it is time for a new round."""
        if self.look is None or not 0 < len(self.jobs) <= QUICK_GAMES:
            return False
        again = False
        for appid in list(self.jobs):
            before = next((g for g in self.todo if g.appid == appid), None)
            if before is None or self._stop.is_set() or self._paused.is_set():
                continue
            seen = self._look(before)
            if seen is None:
                continue
            now = replace(before, drops=seen.drops, hours=max(before.hours, seen.hours))
            self.todo = [now if g.appid == appid else g for g in self.todo if g.appid != appid or now.drops > 0]
            self._arrived(replace(before, hours=self._hours(before)), now, seen)
            self._sets[appid] = seen.cards
            if now.drops <= 0:                  # the last card is there: close the game right away
                self._finish(now)
                again = True
        return again

    def _tire(self) -> None:
        """A game without a card for hours lets the others go first."""
        if self.skip_hours > 0 and len(self.todo) > len(self.jobs):
            for game in list(self.todo):
                hours = self._waited(game.appid) / 3600
                if game.appid in self.jobs and self._hours(game) >= self.warmup_hours and hours >= self.skip_hours:
                    self._tired = [a for a in self._tired if a != game.appid] + [game.appid]
                    self._stop_job(game.appid)
                    self._plays[game.appid].waited = 0.0
                    self.on_event(EV_SKIPPED, game, hours)

    def _set_alone(self, alone: bool) -> None:
        if alone != self.alone:
            self.alone = alone
            self.on_alone()

    def run_round(self) -> bool:
        """One look at the badges page. Returns False when farming should end."""
        try:
            cards = self.fetch()
        except Exception as exc:  # network trouble: try again next round
            self.on_event(EV_ERROR, str(exc))
            return bool(self.jobs) or self.rounds > 0
        self.rounds += 1
        if cards is None:
            self.auth_failed = True
            self.on_event(EV_AUTH)
            return False
        by_id = {c.appid: c for c in cards}
        for game in list(self.todo):
            if game.appid in by_id:
                self._arrived(replace(game, hours=self._hours(game)), by_id[game.appid])
        # games whose drops are used up (or that left the page) stop now
        for appid in list(self.jobs):
            current = by_id.get(appid)
            game, job = self.jobs[appid]
            if current is None or current.drops <= 0:
                self._finish(game)
            elif not job.running():
                self._stop_job(appid)  # crashed or closed: may be started again below
        self.todo = with_drops([replace(c, hours=self._hours(c)) for c in cards], self.excluded, self.order, self.seed)
        self._tire()
        self.todo.sort(key=lambda g: self._tired.index(g.appid) if g.appid in self._tired else -1)
        self.on_event(EV_ROUND, list(self.todo))
        if not self.todo:
            return False
        wanted = pick_round(self.todo, self.max_parallel, self.warmup_hours, self.warmup_parallel, self.jobs)
        warming = wanted[0].hours < self.warmup_hours
        if self.warmup_hours > 0:       # the warm-up is over for a game, or it has just begun
            for appid in set(self.jobs) - {g.appid for g in wanted}:
                self._stop_job(appid)
        missing = len(wanted) - len(self.jobs)
        self._set_alone(not warming or self.alone or missing > self.room())
        for game in wanted + [g for g in self.todo if g not in wanted and not warming]:
            if len(self.jobs) >= len(wanted) or self._stop.is_set() or self._paused.is_set():
                break
            if game.appid in self.jobs:
                continue
            job = self.start_job(game)
            if job is not None:
                self._plays.setdefault(game.appid, _Play(game.hours)).began = self.clock()
                self.jobs[game.appid] = (game, job)
                self.on_event(EV_STARTED, game)
        return True

    def _warmed_up(self) -> bool:
        return self.warmup_hours > 0 and any(g.appid in self.jobs and g.hours < self.warmup_hours <= self._hours(g)
                                             for g in self.todo)

    def _wait(self) -> None:
        now = self.clock()
        self._again.clear()
        until, look_at = now + self.check_seconds, now      # the first look: which cards are there already
        while not self._stop.is_set() and self.clock() < until and not self._paused.is_set():
            if self.quick_seconds > 0 and self.clock() >= look_at:
                look_at = self.clock() + self.quick_seconds
                if self.quick_look():
                    break
            if self._warmed_up() or self._again.is_set():
                break
            self.sleep(1.0)
        self._hold()

    def _hold(self) -> None:
        if self._paused.is_set():
            self._stop_all()
            while self._paused.is_set() and not self._stop.is_set():
                self.sleep(1.0)

    def run(self) -> None:
        try:
            while not self._stop.is_set():
                self._hold()
                if self._stop.is_set():
                    break
                if not self.run_round():
                    if not self._stop.is_set() and not self.auth_failed and self.rounds > 0 and not self.todo:
                        self._stop_all()
                        self.on_event(EV_DONE)
                    break
                self._wait()
        finally:
            self._stop_all()
            if self._stop.is_set():
                self.on_event(EV_STOPPED)
            self.on_event(EV_ENDED)
