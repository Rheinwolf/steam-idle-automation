"""Steam event helper (v4.0.5): the discovery queue, free sale stickers and the dates of Steam's events.

No window in here; the window uses :class:`Helper`, whose state file sees to it that nothing is done
twice on one day.

What it does is what a person does with the mouse: look through the queue, take the free item.
It never buys, never spends points, never votes in the Steam Awards and never puts a game on the
"ignored" list. A game in the queue does count as looked at afterwards.

Analogy: an advent calendar. The helper knows when the calendar hangs on the wall, opens the door
of the day if you allow it, and otherwise only says "there is still a door closed".
"""

from __future__ import annotations

import datetime as dt
import html
import http.client
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import other_device, safe_store
from .debug_log import dlog_info, dlog_warn

STATE_FILE = "event_helper.json"
API = "https://api.steampowered.com/"
CALENDAR_URL = "https://partner.steamgames.com/doc/marketing/upcoming_events"
QUEUE_PAGE = "https://store.steampowered.com/explore?dq=widget"
ITEMS_PAGE = "https://steamcommunity.com/my/itemcollection"
AWARDS_PAGE = "https://store.steampowered.com/steamawards/{year}"
SALE_DEF_TYPE = "2"             # rewards for the discovery queue

MODES = ("off", "remind", "auto")
QUEUE_TYPES = {"new": 0, "soon": 1, "releases": 3}
SALE, OPEN, ENDING, AWARDS, NEXTFEST, FEST = "sale", "open", "ending", "awards", "nextfest", "fest"
NOTICES = (SALE, OPEN, ENDING, AWARDS, NEXTFEST, FEST)
DEFAULT_NOTICES = (SALE, OPEN, ENDING, AWARDS, NEXTFEST)
LIMITS = {                      # default, lowest, highest
    "event_check_hours": (6, 1, 48),
    "event_start_hour": (0, 0, 23),
    "event_queues_max": (3, 1, 10),
    "event_item_seconds": (5, 1, 60),
    "event_days_before": (1, 0, 14),
    "event_last_days": (2, 0, 14),
}
SWITCHES = {"event_queue": True, "event_queue_always": False, "event_sticker": True,
            "event_desktop": True, "event_phone": True}

TIMEOUT = 20.0
DAY = 86400
CALENDAR_DAYS = 3               # how long a read calendar counts as fresh
CREDIT_SECONDS = 5.0            # Steam may need a moment to add the item to the account
BUSY_SECONDS = 900              # an unfinished run of the other app blocks at most this long
MAX_BYTES = 5_000_000
MAX_QUEUE = 100
MAX_TOLD = 300

LOGIN, CHANGED, NETWORK, BUSY = "login", "changed", "network", "busy"
OK_RESULTS = (1, 29)            # 29 = Steam has it already
LOGIN_RESULTS = (5, 15, 21, 26, 27, 65)
BUSY_RESULTS = (10, 16, 20, 25, 84)


class EventError(Exception):
    """``kind`` says what went wrong: signed out, Steam changed something, no network, Steam busy."""

    def __init__(self, kind: str, detail: str = "") -> None:
        super().__init__(f"{kind}: {detail}" if detail else kind)
        self.kind = kind


@dataclass(frozen=True)
class Event:
    kind: str                   # sale | fest | nextfest | awards
    name: str
    start: int
    end: int
    cancelled: bool = False

    def running(self, now: float) -> bool:
        return not self.cancelled and self.start <= now < self.end


@dataclass(frozen=True)
class Reward:
    """What the queue gives during the current sale."""
    id: int
    start: int
    end: int
    total: int
    names: tuple[str, ...] = ()

    def running(self, now: float) -> bool:
        return self.start <= now < self.end


@dataclass(frozen=True)
class Notice:
    key: str                    # told once per key
    kind: str
    name: str = ""
    until: int = 0
    earned: int = 0             # -1 = not known
    total: int = 0
    soon: bool = False          # has not started yet


@dataclass(frozen=True)
class Report:
    """What one run did."""
    queues: int = 0
    apps: int = 0
    gained: int = 0
    sticker: bool = False
    stopped: bool = False
    capped: bool = False        # Steam counted no further queue today
    error: str = ""


@dataclass(frozen=True)
class Overview:
    """Everything the windows show."""
    checked: float = 0.0
    reward: Optional[Reward] = None
    earned: Optional[int] = None        # None = not known (no login)
    events: tuple[Event, ...] = ()      # running and coming, soonest first
    queues_today: int = 0
    capped: bool = False                # Steam counted no further queue today
    sticker_next: int = 0
    error: str = ""

    @property
    def open(self) -> int:
        return 0 if self.reward is None else max(0, self.reward.total - (self.earned or 0))


@dataclass(frozen=True)
class Outcome:
    overview: Overview
    notices: tuple[Notice, ...] = ()
    report: Optional[Report] = None


# -- options -----------------------------------------------------------------
def options_from(source: Any) -> dict[str, Any]:
    """All ``event_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    mode = str(get("event_mode", "remind"))
    out["event_mode"] = mode if mode in MODES else "remind"
    kind = str(get("event_queue_type", "new"))
    out["event_queue_type"] = kind if kind in QUEUE_TYPES else "new"
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            value = int(float(get(key, default)))
        except (TypeError, ValueError, OverflowError):
            value = default
        out[key] = max(low, min(high, value))
    wanted = get("event_notify", list(DEFAULT_NOTICES))
    out["event_notify"] = ([n for n in NOTICES if n in wanted] if isinstance(wanted, (list, tuple))
                           else list(DEFAULT_NOTICES))
    return out


# -- dates ---------------------------------------------------------------------
def _nth_sunday(year: int, month: int, nth: int) -> dt.date:
    first = dt.date(year, month, 1)
    return first + dt.timedelta(days=(6 - first.weekday()) % 7 + 7 * (nth - 1))


def pacific_hours(day: dt.date) -> int:
    """Hours Steam's home time is behind UTC on that day (summer time included)."""
    return 7 if _nth_sunday(day.year, 3, 2) <= day < _nth_sunday(day.year, 11, 1) else 8


def steam_time(day: dt.date) -> int:
    """10 in the morning in Seattle: the moment Steam's events and days change."""
    return int(dt.datetime(day.year, day.month, day.day, 10 + pacific_hours(day), tzinfo=dt.timezone.utc).timestamp())


def steam_day(now: float) -> str:
    day = dt.datetime.fromtimestamp(now, dt.timezone.utc).date()
    return (day if now >= steam_time(day) else day - dt.timedelta(days=1)).isoformat()


_MONTHS = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
_HEADLINE = re.compile(r"(?s)<h2[^>]*>(.*?)</h2>")
_ROW = re.compile(r"(?s)<tr[^>]*>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>")
_DAY = re.compile(r"(?:([A-Za-z]{3,9})\.?\s+)?(\d{1,2})(?:\s*,\s*(\d{4}))?")


def _plain(text: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())


def _span(text: str, year: int = 0) -> Optional[tuple[int, int]]:
    """"December 17, 2026 - January 4, 2027", "June 14 - 21, 2027" or "Jan 25 | Feb 1" (with ``year``)."""
    parts = _DAY.findall(text)
    if len(parts) != 2:
        return None
    (m1, d1, y1), (m2, d2, y2) = parts
    month1 = _MONTHS.get(m1[:3].lower(), 0)
    month2 = _MONTHS.get(m2[:3].lower(), 0) if m2 else month1
    end_year = int(y2 or y1 or year)
    if not month1 or not month2 or not end_year:
        return None
    if y1:
        start_year = int(y1)
    elif y2:
        start_year = end_year - (month1 > month2)
    else:
        start_year, end_year = end_year, end_year + (month1 > month2)
    try:
        start, end = steam_time(dt.date(start_year, month1, int(d1))), steam_time(dt.date(end_year, month2, int(d2)))
    except ValueError:
        return None
    return (start, end) if start < end else None


def parse_calendar(page: str) -> list[Event]:
    """The public list for developers: seasonal sales, themed fests and Next Fest."""
    found: dict[tuple[str, int], Event] = {}

    def add(kind: str, name: str, span: Optional[tuple[int, int]], cancelled: bool = False) -> None:
        if span is not None and name:
            found.setdefault((name, span[0]), Event(kind, name[:80], *span, cancelled))

    fest_year = 0
    pos = 0
    for m in list(_HEADLINE.finditer(page)) + [None]:
        block = page[pos:m.start() if m is not None else len(page)]
        if fest_year:
            for dates, theme in _ROW.findall(block):
                add(FEST, _plain(theme), _span(_plain(dates), fest_year))
        if m is None:
            break
        pos = m.end()
        title = _plain(m.group(1))
        year = re.fullmatch(r"(\d{4}) Fests", title)
        fest_year = int(year.group(1)) if year else 0
        parts = [p.strip() for p in title.split("|")]
        if len(parts) >= 2:
            kind = NEXTFEST if "next fest" in parts[0].lower() else SALE if parts[0].lower().find(" sale") > 0 else ""
            if kind:
                add(kind, parts[0], _span(parts[1]), any("cancel" in p.lower() for p in parts[1:]))
    return sorted(found.values(), key=lambda e: (e.start, e.name))


def _known(kind: str, name: str, start: str, end: str, cancelled: bool = False) -> Event:
    return Event(kind, name, steam_time(dt.date.fromisoformat(start)), steam_time(dt.date.fromisoformat(end)), cancelled)


# Read on 2026-12-22; only used while Steam's own page cannot be read.
BUILT_IN = (
    _known(SALE, "Winter Sale 2026", "2026-12-17", "2027-01-04"),
    _known(NEXTFEST, "Next Fest", "2027-02-22", "2027-03-01", True),
    _known(SALE, "Spring Sale 2027", "2027-03-18", "2027-03-25"),
    _known(NEXTFEST, "Next Fest", "2027-06-14", "2027-06-21"),
    _known(SALE, "Summer Sale 2027", "2027-06-24", "2027-07-08"),
)


def with_awards(events: Iterable[Event]) -> list[Event]:
    """The Steam Awards are voted on during the winter sale, until 2 January at the latest."""
    out = list(events)
    for e in list(out):
        if e.kind == SALE and e.name.lower().startswith("winter sale") and not e.cancelled:
            year = dt.datetime.fromtimestamp(e.start, dt.timezone.utc).year
            end = min(e.end, steam_time(dt.date(year + 1, 1, 2)))
            if e.start < end:
                out.append(Event(AWARDS, f"Steam Awards {year}", e.start, end))
    return sorted(out, key=lambda e: (e.start, e.kind, e.name))


def awards_page(e: Event) -> str:
    return AWARDS_PAGE.format(year=dt.datetime.fromtimestamp(e.start, dt.timezone.utc).year)


# -- talking to Steam --------------------------------------------------------------
def _int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def parse_reward(response: dict[str, Any]) -> Optional[Reward]:
    d = response.get("definition") if isinstance(response, dict) else None
    if d is None:
        return None
    if not isinstance(d, dict) or not _int(d.get("rtime_end_time")) or not _int(d.get("num_items_per_def")):
        raise EventError(CHANGED, "reward definition")
    names = []
    for item in response.get("reward_items") or d.get("reward_items") or []:
        info = item.get("community_definition") if isinstance(item, dict) else None
        name = str((info or {}).get("item_title") or (info or {}).get("item_name") or "").strip()
        if name:
            names.append(name[:60])
    return Reward(_int(d.get("sale_reward_def_id")), _int(d.get("rtime_start_time")), _int(d.get("rtime_end_time")),
                  min(100, _int(d.get("num_items_per_def"))), tuple(names[:20]))


class Client:
    """Steam's own web calls. Without a login only :meth:`reward` and :meth:`calendar` work."""

    def __init__(self, sessionid: str = "", login_secure: str = "", language: str = "english",
                 opener: Callable[..., Any] = urllib.request.urlopen,
                 community: Optional[Callable[[str, str], Callable[..., Any]]] = None) -> None:
        self.sessionid, self.login_secure, self.language = sessionid, login_secure, language
        self.opener, self.community = opener, community
        self.country = ""
        self._token = ""
        self._fresh = False
        self.last_answer = ""
        self.known = 0          # apps Steam answered with 29: they had been looked at before

    @property
    def signed_in(self) -> bool:
        return bool(self.login_secure.strip())

    def _open(self, url: str, data: Optional[bytes] = None) -> tuple[str, int]:
        req = urllib.request.Request(url, data=data, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with self.opener(req, timeout=TIMEOUT) as resp:
                headers = getattr(resp, "headers", None) or {}
                return resp.read(MAX_BYTES).decode("utf-8", errors="replace"), _int(headers.get("x-eresult"))
        except urllib.error.HTTPError as exc:    # never pass the address on: it holds the login
            code = exc.code
            exc.close()
            if code in (401, 403):
                raise EventError(LOGIN, str(code)) from None
            raise EventError(BUSY if code == 429 or code >= 500 else CHANGED, str(code)) from None
        except (OSError, http.client.HTTPException) as exc:
            raise EventError(NETWORK, exc.__class__.__name__) from None

    def _call(self, method: str, params: dict[str, Any], post: bool = False, login: bool = True,
              allow: tuple[int, ...] = ()) -> tuple[dict[str, Any], int]:
        if not login:
            return self._ask(method, params, post, "", allow)
        if not self.signed_in:
            raise EventError(LOGIN, "no login")
        self._token = self._token or other_device.token_from_login(self.login_secure)
        if self._token:
            try:
                return self._ask(method, params, post, self._token, allow)
            except EventError as exc:
                if exc.kind != LOGIN or self._fresh:
                    raise
        self._token, self._fresh = self._community_token(), True
        return self._ask(method, params, post, self._token, allow)

    def _community_token(self) -> str:
        """The store login does not always open the web API; the community site hands out a key that does."""
        try:
            return other_device.Prober(self.opener, self.community)._community_token(
                self.sessionid, self.login_secure)
        except other_device.Denied:
            raise EventError(LOGIN, "signed out") from None
        except (OSError, http.client.HTTPException) as exc:
            raise EventError(NETWORK, exc.__class__.__name__) from None

    def _ask(self, method: str, params: dict[str, Any], post: bool, token: str,
             allow: tuple[int, ...]) -> tuple[dict[str, Any], int]:
        name = method.split("/")[1]
        query = urllib.parse.urlencode(params)
        secret = urllib.parse.urlencode({"access_token": token}) if token else ""
        url = API + method + "/v1/?" + "&".join(p for p in (secret, "" if post else query) if p)
        text, result = self._open(url, query.encode() if post else None)
        if result and result not in OK_RESULTS and result not in allow:
            raise EventError(LOGIN if result in LOGIN_RESULTS else BUSY if result in BUSY_RESULTS else CHANGED,
                             f"{name} {result}")
        try:
            data = json.loads(text)
            response = data["response"]
            if not isinstance(response, dict):
                raise TypeError
        except (ValueError, KeyError, TypeError):
            raise EventError(CHANGED, name) from None
        return response, result

    # without a login
    def reward(self) -> Optional[Reward]:
        response, _result = self._call("ISaleItemRewardsService/GetCurrentDefinition", {
            "sale_def_type": SALE_DEF_TYPE, "language": self.language, "include_community_item_def": "true"},
            login=False, allow=(42,))    # 42 = nothing on at the moment
        return parse_reward(response)

    def calendar(self) -> list[Event]:
        events = parse_calendar(self._open(CALENDAR_URL)[0])
        if not events:
            raise EventError(CHANGED, "calendar")
        return events

    # with the login
    def earned(self) -> int:
        response, _result = self._call("ISaleItemRewardsService/GetClaimedSaleRewards",
                                       {"sale_def_type": SALE_DEF_TYPE, "language": self.language}, allow=(42,))
        self.last_answer = shape(response)
        return max(_int(response.get("num_items_earned")), _int(response.get("num_items_granted")))

    def sticker(self) -> tuple[bool, int]:
        """Can the free item of the day be taken, and when is the next one? Many sales have none."""
        response, _result = self._call("ISaleItemRewardsService/CanClaimItem", {"language": self.language},
                                       allow=(2, 8, 9, 42))
        return bool(response.get("can_claim")), _int(response.get("next_claim_time"))

    def take_sticker(self) -> int:
        response, _result = self._call("ISaleItemRewardsService/ClaimItem", {"language": self.language}, post=True)
        return _int(response.get("next_claim_time"))

    def queue(self, kind: str) -> list[int]:
        """The apps of the current queue; a finished one is replaced by a new one."""
        base = {"queue_type": QUEUE_TYPES[kind], "rebuild_queue_if_stale": "true"}
        if self.country:
            base["country_code"] = self.country
        for rebuild in ("false", "true"):
            response, _result = self._call("IStoreService/GetDiscoveryQueue", {**base, "rebuild_queue": rebuild})
            apps = response.get("appids") or []
            if not isinstance(apps, list):
                raise EventError(CHANGED, "GetDiscoveryQueue")
            ids = [a for a in map(_int, apps) if a > 0][:MAX_QUEUE]
            if ids:
                return ids
        return []

    def seen(self, kind: str, appid: int) -> None:
        _response, result = self._call("IStoreService/SkipDiscoveryQueueItem",
                                       {"queue_type": QUEUE_TYPES[kind], "appid": appid}, post=True)
        self.known += result == 29


def shape(response: dict[str, Any]) -> str:
    """Names, counts and lengths of an answer, for the log; no contents that belong to somebody."""
    def said(value: Any) -> str:
        if isinstance(value, (list, dict)):
            return f"[{len(value)}]"
        return str(value) if isinstance(value, (bool, int)) and abs(value) < 1000 else type(value).__name__

    return ", ".join(f"{key}={said(value)}" for key, value in sorted(response.items())) or "empty"


# -- shared memory ----------------------------------------------------------------------
class Store:
    """``event_helper.json``, read again before every use."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> dict[str, Any]:
        data = safe_store.read_json(self.path, {}, expect=dict)
        return data if isinstance(data, dict) else {}

    def change(self, **values: Any) -> dict[str, Any]:
        data = {**self.load(), **values}
        try:
            safe_store.atomic_write_json(self.path, data)
        except OSError as exc:
            dlog_warn("events", f"state not saved: {exc.__class__.__name__}")
        return data


def _event_from(row: Any) -> Optional[Event]:
    try:
        e = Event(str(row["kind"]), str(row["name"])[:80], int(row["start"]), int(row["end"]), bool(row.get("cancelled")))
    except (KeyError, TypeError, ValueError, AttributeError):
        return None
    return e if e.kind in (SALE, FEST, NEXTFEST) and e.start < e.end else None


def _reward_from(row: Any) -> Optional[Reward]:
    try:
        return Reward(int(row["id"]), int(row["start"]), int(row["end"]), int(row["total"]),
                      tuple(str(n) for n in row.get("names") or []))
    except (KeyError, TypeError, ValueError, AttributeError):
        return None


def _num(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


def account_state(data: dict[str, Any], account: str) -> dict[str, Any]:
    accounts = data.get("accounts")
    mine = accounts.get(account or "-") if isinstance(accounts, dict) else None
    return dict(mine) if isinstance(mine, dict) else {}


def overview(data: dict[str, Any], account: str, now: float) -> Overview:
    """What the saved state says at ``now``; asks nobody."""
    reward = _reward_from(data.get("reward"))
    if reward is not None and not reward.running(now):
        reward = None
    rows = data.get("calendar")
    events = [e for e in map(_event_from, rows if isinstance(rows, list) else []) if e is not None] or list(BUILT_IN)
    mine = account_state(data, account)
    known = reward is not None and mine.get("def") == reward.id
    today = mine.get("day") == steam_day(now)
    return Overview(_num(data.get("checked")), reward, int(_num(mine.get("earned"))) if known else None,
                    tuple(e for e in with_awards(events) if e.end > now),
                    int(_num(mine.get("queues"))) if today else 0, today and bool(mine.get("capped")),
                    int(_num(mine.get("sticker_next"))), str(data.get("error") or ""))


def notices(view: Overview, opts: dict[str, Any], account: str, now: float,
            told: Iterable[str] = ()) -> list[Notice]:
    """What is worth telling now and was not told yet."""
    wanted, seen, out = set(opts["event_notify"]), set(told), []
    before, last = opts["event_days_before"] * DAY, opts["event_last_days"] * DAY

    def add(notice: Notice) -> None:
        if notice.key not in seen:
            out.append(notice)

    for e in view.events:
        if e.cancelled or e.kind not in wanted:
            continue
        if e.running(now):
            add(Notice(f"{e.kind}:{e.name}:{e.start}", e.kind, e.name, e.end))
        elif e.start - before <= now < e.start:
            add(Notice(f"soon:{e.kind}:{e.name}:{e.start}", e.kind, e.name, e.start, soon=True))
    r = view.reward
    sale = next((e for e in view.events if e.kind == SALE and e.running(now)), None)
    name = sale.name if sale is not None else ""
    if r is not None and view.open and opts["event_queue"]:
        if r.end - last <= now and ENDING in wanted:
            add(Notice(f"ending:{r.id}:{account}", ENDING, name, r.end, -1 if view.earned is None else view.earned, r.total))
        elif OPEN in wanted and dt.datetime.fromtimestamp(now).hour >= opts["event_start_hour"]:
            add(Notice(f"open:{r.id}:{account}:{steam_day(now)}", OPEN, name, r.end, -1 if view.earned is None else view.earned, r.total))
    if AWARDS in wanted and ENDING in wanted:
        for e in view.events:
            if e.kind == AWARDS and e.running(now) and e.end - last <= now:
                add(Notice(f"ending:{e.name}", ENDING, e.name, e.end))
    return out


# -- one round --------------------------------------------------------------------------
class Helper:
    """Checks and, if allowed, does the daily round. Every method may block: call it on a worker thread."""

    def __init__(self, folder: Callable[[], Path], *, opener: Callable[..., Any] = urllib.request.urlopen,
                 community: Optional[Callable[[str, str], Callable[..., Any]]] = None,
                 clock: Callable[[], float] = time.time) -> None:
        self._folder, self.opener, self.community, self.clock = folder, opener, community, clock
        self.stop = threading.Event()

    @property
    def store(self) -> Store:
        return Store(Path(self._folder()) / STATE_FILE)

    def view(self, account: str) -> Overview:
        return overview(self.store.load(), account, self.clock())

    def due(self, opts: dict[str, Any], account: str) -> bool:
        if opts["event_mode"] == "off":
            return False
        now, data = self.clock(), self.store.load()
        if now - _num(data.get("busy")) < BUSY_SECONDS and _num(data.get("busy")) <= now:
            return False
        checked = _num(account_state(data, account).get("checked"))
        if checked > now or now - checked >= opts["event_check_hours"] * 3600:
            return True
        # The day has turned (or its hour has come) since the last look.
        hour = dt.datetime.fromtimestamp(now).replace(hour=opts["event_start_hour"], minute=0, second=0, microsecond=0)
        return steam_day(checked) != steam_day(now) or checked < hour.timestamp() <= now

    def round(self, opts: dict[str, Any], *, account: str = "", sessionid: str = "", login_secure: str = "",
              language: str = "english", country: str = "", run: Optional[bool] = None,
              progress: Callable[[Report], None] = lambda _r: None) -> Outcome:
        """Look; with ``run`` also go through the queue. ``None`` = as the mode and the hour say."""
        now = self.clock()
        store = self.store
        client = Client(sessionid, login_secure, language, self.opener, self.community)
        client.country = country
        data = store.change(busy=int(now))
        error, report = "", None
        try:
            data = store.change(**self._look(client, data, now))
        except EventError as exc:
            error = exc.kind
            dlog_warn("events", str(exc))
        # An old answer still says until when the sale runs, so a failed look does not stop the round.
        mine = account_state(data, account)
        try:
            if client.signed_in and overview(data, account, now).reward is not None:
                mine = self._note(store, account, earned=client.earned(), reward=overview(data, account, now).reward)
            hour_ok = dt.datetime.fromtimestamp(now).hour >= opts["event_start_hour"]
            if run or run is None and opts["event_mode"] == "auto" and hour_ok:
                report = self._run(client, opts, store, account, progress)
                error = error if not report.error else report.error
        except EventError as exc:
            error = exc.kind
            dlog_warn("events", str(exc))
            if run or run is None and opts["event_mode"] == "auto":
                report = Report(error=exc.kind)
        now = self.clock()
        mine = {**account_state(store.load(), account), "checked": int(now)}
        data = self._save(store, account, mine, checked=int(now), error=error, busy=0)
        view = overview(data, account, now)
        told = data.get("told")
        told = [k for k in told if isinstance(k, str)] if isinstance(told, list) else []
        news = notices(view, opts, account, now, told)
        if report is not None and not report.error:     # it did what is possible today, no need to nag
            news = [n for n in news if n.kind != OPEN]
        if news:
            store.change(told=(told + [n.key for n in news])[-MAX_TOLD:])
        return Outcome(view, tuple(news), report)

    @staticmethod
    def _look(client: Client, data: dict[str, Any], now: float) -> dict[str, Any]:
        reward = client.reward()
        values: dict[str, Any] = {"reward": None if reward is None else {
            "id": reward.id, "start": reward.start, "end": reward.end, "total": reward.total,
            "names": list(reward.names)}}
        read = _num(data.get("calendar_read"))
        if not data.get("calendar") or read > now or now - read >= CALENDAR_DAYS * DAY:
            try:
                values["calendar"] = [{"kind": e.kind, "name": e.name, "start": e.start, "end": e.end,
                                       "cancelled": e.cancelled} for e in client.calendar()]
                values["calendar_read"] = int(now)
            except EventError as exc:       # the dates are a bonus: older or built-in ones stay
                dlog_warn("events", str(exc))
        return values

    @staticmethod
    def _save(store: Store, account: str, mine: dict[str, Any], **more: Any) -> dict[str, Any]:
        accounts = store.load().get("accounts")
        return store.change(accounts={**(accounts if isinstance(accounts, dict) else {}), account or "-": mine}, **more)

    def _note(self, store: Store, account: str, *, earned: Optional[int] = None, reward: Optional[Reward] = None,
              **values: Any) -> dict[str, Any]:
        mine = {**account_state(store.load(), account), **values}
        if earned is not None and reward is not None:
            mine.update({"def": reward.id, "earned": earned})
        self._save(store, account, mine, busy=int(self.clock()))
        return mine

    def _run(self, client: Client, opts: dict[str, Any], store: Store, account: str,
             progress: Callable[[Report], None]) -> Report:
        rep = Report()
        try:
            if opts["event_sticker"]:
                can, following = client.sticker()
                if can:
                    following = client.take_sticker() or following
                    rep = replace(rep, sticker=True)
                    progress(rep)
                self._note(store, account, sticker_next=following)
            if opts["event_queue"]:
                rep = self._queues(client, opts, store, account, rep, progress)
        except EventError as exc:
            dlog_warn("events", str(exc))
            rep = replace(rep, error=exc.kind)
        return rep

    def _queues(self, client: Client, opts: dict[str, Any], store: Store, account: str, rep: Report,
                progress: Callable[[Report], None]) -> Report:
        kind = opts["event_queue_type"]
        while not self.stop.is_set():
            now = self.clock()
            view = overview(store.load(), account, now)
            wanted = view.reward is not None and view.open > 0
            if not wanted and not opts["event_queue_always"] or view.queues_today >= opts["event_queues_max"]:
                return rep
            if view.capped and not opts["event_queue_always"]:
                return replace(rep, capped=True)
            apps = client.queue(kind)
            if not apps:
                raise EventError(CHANGED, "empty queue")
            for appid in apps:
                if self.stop.wait(opts["event_item_seconds"]):
                    return replace(rep, stopped=True)
                client.seen(kind, appid)
                rep = replace(rep, apps=rep.apps + 1)
                progress(rep)
            rep = replace(rep, queues=rep.queues + 1)
            self._note(store, account, day=steam_day(now), queues=view.queues_today + 1, capped=view.capped)
            if view.reward is not None:
                before, earned = view.earned or 0, client.earned()
                if wanted and earned <= before and not self.stop.wait(CREDIT_SECONDS):
                    earned = client.earned()
                    if earned <= before:
                        dlog_info("events", f"queue finished, but no item was added; Steam's answer: {client.last_answer}; "
                                            f"{client.known} of {len(apps)} apps were not new to Steam")
                self._note(store, account, earned=earned, reward=view.reward)
                rep = replace(rep, gained=rep.gained + max(0, earned - before))
                if wanted and earned <= before:     # Steam counts no more today: do not go on for nothing
                    self._note(store, account, capped=True)
                    rep = replace(rep, capped=True)
            progress(rep)
        return replace(rep, stopped=True)


# -- words ---------------------------------------------------------------------------------
def day_text(stamp: int) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp)) if stamp else "–"


def notice_text(t: Callable[..., str], n: Notice) -> str:
    date, earned = day_text(n.until), "?" if n.earned < 0 else n.earned
    if n.kind == OPEN:
        return t("ev_msg_open", earned=earned, total=n.total, date=date)
    if n.kind == ENDING:
        return (t("ev_msg_ending", earned=earned, total=n.total, date=date) if n.total
                else t("ev_msg_awards", name=n.name, date=date))
    if n.kind == AWARDS and not n.soon:
        return t("ev_msg_awards", name=n.name, date=date)
    if n.kind == NEXTFEST and not n.soon:
        return t("ev_msg_nextfest", date=date)
    return t("ev_msg_soon" if n.soon else "ev_msg_on", name=n.name, date=date)


def report_text(t: Callable[..., str], rep: Report, view: Overview) -> str:
    """One line about a run, "" when there was nothing to do."""
    parts = []
    if rep.sticker:
        parts.append(t("ev_run_sticker"))
    if rep.apps:
        parts.append(t("ev_run_queue", queues=rep.queues, apps=rep.apps))
    if view.reward is not None and view.earned is not None and (rep.apps or rep.sticker):
        parts.append(t("ev_run_items", earned=view.earned, total=view.reward.total))
    if rep.capped:
        parts.append(t("ev_run_capped"))
    if rep.stopped:
        parts.append(t("ev_run_stopped"))
    if rep.error:
        parts.append(t("ev_err_" + rep.error))
    return " ".join(parts)


def overview_lines(t: Callable[..., str], view: Overview, now: float, *, signed_in: bool) -> list[str]:
    """Done today / still open, then the dates."""
    lines = []
    if view.reward is not None:
        r = view.reward
        lines.append(t("ev_now_items", earned="?" if view.earned is None else view.earned, total=r.total,
                       date=day_text(r.end)))
        if r.names:
            lines.append(t("ev_now_names", names=", ".join(r.names)))
        if view.earned is None:
            lines.append(t("ev_need_login") if not signed_in else t("ev_unknown"))
        else:
            lines.append(t("ev_now_done") if not view.open else t("ev_now_open", count=view.open))
    elif view.checked:
        lines.append(t("ev_now_none"))
    if view.queues_today:
        lines.append(t("ev_today_queues", count=view.queues_today))
    if view.sticker_next > now:
        lines.append(t("ev_sticker_next", date=day_text(view.sticker_next)))
    lines.append(t("ev_checked", date=day_text(int(view.checked))) if view.checked else t("ev_never"))
    if view.error:
        lines.append(t("ev_err_" + view.error) if view.error in (LOGIN, CHANGED, NETWORK, BUSY) else view.error)
    return lines


def event_lines(t: Callable[..., str], view: Overview, now: float, count: int = 8) -> list[str]:
    out = []
    for e in view.events[:count]:
        key = "ev_row_off" if e.cancelled else "ev_row_on" if e.running(now) else "ev_row_soon"
        out.append(t(key, name=e.name, start=day_text(e.start), end=day_text(e.end)))
    return out
