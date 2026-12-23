"""Trading card farming (checklist #15).

Steam drops trading cards while a game runs, until the game's "card drops
remaining" counter reaches zero. That counter is only shown on the owner's own
badges page on steamcommunity.com, so this module

* reads the badges page (all pages) with the login cookie the app already has,
* lists the games that still have drops left, and
* runs a small farming loop: idle up to N of those games, look at the badges
  page again every few minutes, stop the games whose drops are used up and
  start the next ones, until nothing is left or the person stops it.

The farming loop is written against small injectable callables (fetch, start,
sleep, clock) so it can be tested without Steam.
"""

from __future__ import annotations

import html
import http.cookiejar
import re
import threading
import time
import urllib.request
from dataclasses import dataclass
from typing import Callable, Iterable, Optional, Protocol

from . import community_login
from .freepackages import USER_AGENT, SteamWebSession

COMMUNITY_DOMAIN = "steamcommunity.com"
BADGES_URL = "https://steamcommunity.com/profiles/{steamid}/badges/"
MAX_PAGES = 40
DEFAULT_CHECK_MINUTES = 20
MIN_CHECK_MINUTES = 5
MAX_CHECK_MINUTES = 120

_ROW_SPLIT_RE = re.compile(r'<div class="badge_row[ "]')
_APPID_RE = re.compile(r'/gamecards/(\d+)/?(\?[^"\']*)?["\']')
_DROPS_RE = re.compile(r'(\d[\d,.]*)\s+card drops?\s+remaining', re.I)
_NO_DROPS_RE = re.compile(r'No card drops remaining', re.I)
_TITLE_RE = re.compile(r'<div class="badge_title">\s*(.*?)(?:&nbsp;|<span|</div>)', re.S)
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
        title_m = _TITLE_RE.search(chunk)
        name = html.unescape(re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else ""
        hours_m = _HOURS_RE.search(chunk)
        games.append(CardGame(appid, name or f"App {appid}", drops, _number(hours_m.group(1)) if hours_m else 0.0))
        seen.add(appid)
    return games


def page_count(page: str) -> int:
    numbers = [int(n) for n in _PAGE_RE.findall(page or "")]
    return max([1, *numbers])


def looks_logged_out(page: str, final_url: str = "") -> bool:
    return "/login" in (final_url or "") or bool(_LOGIN_RE.search(page or ""))


# v4.0.4: which game is farmed first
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
               warmup_parallel: int = 1) -> list[CardGame]:
    """The games that should run now.

    Many games only drop cards after some hours. While any game is below ``warmup_hours``, those run
    first and side by side; afterwards farming goes on with the usual number of games.
    """
    cold = [g for g in todo if g.hours < warmup_hours]
    return cold[:max(1, warmup_parallel)] if cold else todo[:max(1, parallel)]


def normalize_check_minutes(value: object) -> int:
    try:
        minutes = int(float(value))  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return DEFAULT_CHECK_MINUTES
    return max(MIN_CHECK_MINUTES, min(MAX_CHECK_MINUTES, minutes))


class CommunitySession(SteamWebSession):
    """The login cookies for steamcommunity.com, which has a ``steamLoginSecure`` of its own (v4.3.2)."""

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
        for g in parse_badges_page(page):
            if g.appid not in seen:
                seen.add(g.appid)
                games.append(g)
        page_no += 1
    return games


class FarmJob(Protocol):
    def running(self) -> bool: ...
    def request_stop(self) -> None: ...


# Events reported by the farmer (first argument of ``on_event``).
EV_ROUND = "round"          # (todo list)
EV_STARTED = "started"      # (CardGame)
EV_FINISHED = "finished"    # (CardGame) drops used up
EV_AUTH = "auth"            # ()
EV_ERROR = "error"          # (message)
EV_DONE = "done"            # () nothing left
EV_STOPPED = "stopped"      # ()
EV_ENDED = "ended"          # () always last: the loop has finished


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
                 clock: Callable[[], float] = time.monotonic) -> None:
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
        self.jobs: dict[int, tuple[CardGame, FarmJob]] = {}
        self.todo: list[CardGame] = []
        self.rounds = 0
        self.auth_failed = False
        self._stop = threading.Event()
        self._paused = threading.Event()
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

    def running_appids(self) -> set[int]:
        return set(self.jobs)

    # -- loop ----------------------------------------------------------------
    def _stop_job(self, appid: int) -> None:
        game, job = self.jobs.pop(appid)
        try:
            job.request_stop()
        finally:
            self.release(game)

    def _stop_all(self) -> None:
        for appid in list(self.jobs):
            self._stop_job(appid)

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
        # games whose drops are used up (or that left the page) stop now
        for appid in list(self.jobs):
            current = by_id.get(appid)
            game, job = self.jobs[appid]
            if current is None or current.drops <= 0:
                self._stop_job(appid)
                self.on_event(EV_FINISHED, game)
            elif not job.running():
                self._stop_job(appid)  # crashed or closed: may be started again below
        self.todo = with_drops(cards, self.excluded, self.order, self.seed)
        self.on_event(EV_ROUND, list(self.todo))
        if not self.todo:
            return False
        wanted = pick_round(self.todo, self.max_parallel, self.warmup_hours, self.warmup_parallel)
        if self.warmup_hours > 0:       # the warm-up is over for a game, or it has just begun
            for appid in set(self.jobs) - {g.appid for g in wanted}:
                self._stop_job(appid)
        for game in wanted + [g for g in self.todo if g not in wanted]:
            if len(self.jobs) >= len(wanted):
                break
            if game.appid in self.jobs:
                continue
            job = self.start_job(game)
            if job is not None:
                self.jobs[game.appid] = (game, job)
                self.on_event(EV_STARTED, game)
        return True

    def _wait(self) -> None:
        until = self.clock() + self.check_seconds
        while not self._stop.is_set() and self.clock() < until and not self._paused.is_set():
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
