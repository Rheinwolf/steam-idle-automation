"""Steam Free Packages search, SteamDB SubID import, achievement ranking, and claiming.

Discovers free Steam items through Valve's public Store search endpoint with
detailed category/feature filters (All packages, All without Demos, Without Demos
+ Achievements, Games + Achievements, or any custom combination), ranks them
optionally by highest achievement count descending, or imports SubID lists pasted
from SteamDB (https://steamdb.info/freepackages/).

Claiming uses a proper ``http.cookiejar.CookieJar`` session against Valve's
``AddFreeLicense`` web endpoint with the user's ``sessionid`` +
``steamLoginSecure`` cookies and respects Valve's 50 packages/hour limit with
accurate cooldown detection and automatic background waiting.
"""

from __future__ import annotations

import concurrent.futures
import html as html_mod
import http.client
import http.cookiejar
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import free_filter, play_history, purchase_result
from .debug_log import dlog_debug, dlog_info, dlog_warn
from . import cache_store, safe_store

STORE_SEARCH_URL = "https://store.steampowered.com/search/results/"
STORE_APP_URL = "https://store.steampowered.com/app/{appid}/"
STORE_LICENSES_URL = "https://store.steampowered.com/account/licenses/"
STORE_APPDETAILS_URL = "https://store.steampowered.com/api/appdetails"
ADD_FREE_LICENSE_URL = "https://store.steampowered.com/freelicense/addfreelicense/{subid}"
CHECKOUT_FREE_LICENSE_URL = "https://store.steampowered.com/checkout/addfreelicense"
TOP_ACHIEVEMENTS_URL = "https://api.steampowered.com/IPlayerService/GetTopAchievementsForGames/v1/"
GLOBAL_ACH_PCT_URL = "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

# Steam Store category1 codes (content types)
CAT_GAMES = 998
CAT_DEMOS = 10
CAT_DLC = 21
CAT_SOFTWARE = 994
CAT_SOUNDTRACKS = 990
CAT_MODS = 997
CAT_PLAYTESTS = 989   # v1.5.1 – the listed app is the base game, not the playtest itself

# Steam Store category2 codes (features)
FEAT_ACHIEVEMENTS = 22
FEAT_TRADING_CARDS = 29

# Special client-side sort key for descending achievement count
SORT_MOST_ACHIEVEMENTS = "achievements_desc"

# Claim result status codes
CLAIM_CHECKING = "checking"
CLAIM_CLAIMING = "claiming"
CLAIM_OK = "claimed"
CLAIM_OWNED = "already_owned"
CLAIM_RATE_LIMITED = "rate_limited"
CLAIM_AUTH_ERROR = "auth_error"
CLAIM_SKIPPED = "skipped"
CLAIM_ERROR = "error"
# No internet connection (DNS/timeout/connection refused – Steam itself was never reached).
# Never an item problem: the claimer waits for the network and retries the same package.
CLAIM_OFFLINE = "offline"

# Hosts probed to tell "my internet is down" apart from "this one request failed".
# Only Steam's own servers: if none of them answers, claiming is impossible anyway.
CONNECTIVITY_URLS = (
    "https://store.steampowered.com/favicon.ico",
    "https://api.steampowered.com/",
    "https://steamcommunity.com/favicon.ico",
)
OFFLINE_POLL_FIRST = 10.0
OFFLINE_POLL_MAX = 60.0

# Steam's server-side limit for free licenses is a *rolling* window: measured in 12/2026 it
# allows about 30 activations per 90 minutes (older tools still assume 50 per hour). Both
# values are user settings ("free_window_limit" / "free_window_minutes"); these are the
# defaults for new installations.
STEAM_FREE_WINDOW_MINUTES = 90
# Highest value the batch / window spin boxes accept (users may still experiment upwards).
STEAM_FREE_HOURLY_LIMIT = 50
DEFAULT_BATCH_SIZE = 25
DEFAULT_REQUEST_DELAY = 1.5
CONSECUTIVE_ERRORS_FOR_COOLDOWN = 3     # only where no random package can be drawn (a run without the list)
RANDOM_CHECKS = 2       # after one refusal: that many random packages decide between "this one" and "the limit"
RANDOM_QUICK_CHECKS = 3         # "until one works": that many at once, then the pause goes on trying with gaps
RANDOM_CHECKS_REMEMBERED = 2000
DEFAULT_MAX_ITEM_REJECTIONS = 3

# Persistent skip categories (shown in the clickable "Skipped" overview dialog)
SKIP_CAT_MANUAL = "manual"           # manually skipped by the user via right-click context menu
SKIP_CAT_REJECTED = "rejected"       # single package rejected N times while other claims succeeded (e.g. region lock)
SKIP_CAT_BASE_GAME = "base_game"     # requires ownership of a base game (Steam code 24)
SKIP_CAT_NO_FREE_SUB = "no_free_sub" # store page had no claimable free SubID
SKIP_CAT_OWNED = "owned"             # already owned according to Steam during claim/lookup
SKIP_CAT_OTHER = "skipped"           # any other skip reason
SKIP_CAT_PAID = "paid"               # the store search listed it, but it costs money (free weekend / trial)

# Categories "Retry all skipped" re-enables: owned ones are pointless, manual ones are the user's choice.
RETRY_ALL_CATEGORIES = (SKIP_CAT_REJECTED, SKIP_CAT_BASE_GAME, SKIP_CAT_NO_FREE_SUB, SKIP_CAT_PAID, SKIP_CAT_OTHER)
# A "costs money" skip is looked at again after this long (a later -100 % giveaway may make it free).
PAID_SKIP_RECHECK_SECONDS = 7 * 24 * 3600

_BASE_APPID_IN_REASON = re.compile(r"\(AppID (\d+)\)")

_ROW_RE = re.compile(
    r'<a\b([^>]*\bclass="[^"]*\bsearch_result_row\b[^"]*"[^>]*)>(.*?)</a>',
    re.S | re.I,
)
_APPID_ATTR_RE = re.compile(r'\bdata-ds-appid="([\d,]+)"')
_PKGID_ATTR_RE = re.compile(r'\bdata-ds-packageid="([\d,]+)"')
_TITLE_SPAN_RE = re.compile(r'<span\s+class="title"[^>]*>(.*?)</span>', re.S | re.I)

_JS_ARRAY_RE = re.compile(r'(?:freePackages|packages|subids|subs)\s*=\s*\[([^\]]+)\]', re.I | re.S)
_SUB_EXPLICIT_RE = re.compile(r'(?:AddFreeLicense\(\s*|addfreelicense/|/sub/|(?:\b|,)s/)(\d{2,9})', re.I)
_PLAIN_INT_RE = re.compile(r'\b(\d{2,9})\b')


@dataclass
class FreeSearchFilter:
    """Detailed filter for Steam Store free-item discovery."""

    include_games: bool = True
    include_demos: bool = False
    include_dlc: bool = True
    include_software: bool = True
    include_soundtracks: bool = False
    include_mods: bool = False
    # v1.5.1: a kind of its own; never part of "all types", because joining is no licence claim
    include_playtests: bool = False
    only_achievements: bool = True
    only_trading_cards: bool = False
    term: str = ""
    sort_by: str = SORT_MOST_ACHIEVEMENTS  # "" | "achievements_desc" | "Released_DESC" | "Reviews_DESC"
    skip_owned: bool = True

    def all_types_selected(self) -> bool:
        return (self.include_games and self.include_demos and self.include_dlc
                and self.include_software and self.include_soundtracks and self.include_mods)

    def selected_category1(self) -> list[int]:
        cats: list[int] = []
        if self.include_games:
            cats.append(CAT_GAMES)
        if self.include_demos:
            cats.append(CAT_DEMOS)
        if self.include_dlc:
            cats.append(CAT_DLC)
        if self.include_software:
            cats.append(CAT_SOFTWARE)
        if self.include_soundtracks:
            cats.append(CAT_SOUNDTRACKS)
        if self.include_mods:
            cats.append(CAT_MODS)
        if self.include_playtests:
            cats.append(CAT_PLAYTESTS)
        return cats

    def selected_category2(self) -> list[int]:
        feats: list[int] = []
        if self.only_achievements:
            feats.append(FEAT_ACHIEVEMENTS)
        if self.only_trading_cards:
            feats.append(FEAT_TRADING_CARDS)
        return feats

    def to_query_params(self, start: int = 0, count: int = 50) -> dict[str, str]:
        params: dict[str, str] = {
            "query": "",
            "start": str(max(0, start)),
            "count": str(max(1, min(count, 100))),
            "maxprice": "free",
            "infinite": "1",
        }
        if self.term.strip():
            params["term"] = self.term.strip()
        if self.include_playtests:
            # Playtests hang on their base game, and most of those cost money: 4,180 instead of 479.
            params.pop("maxprice")
        # Client-side sort key (achievements_desc) is applied after fetching exact achievement counts
        if self.sort_by.strip() and self.sort_by.strip() != SORT_MOST_ACHIEVEMENTS:
            params["sort_by"] = self.sort_by.strip()
        if self.include_playtests or not self.all_types_selected():
            cats = self.selected_category1()
            if cats:
                params["category1"] = ",".join(str(c) for c in cats)
        feats = self.selected_category2()
        if feats:
            params["category2"] = ",".join(str(f) for f in feats)
        return params


def preset_filter(name: str) -> FreeSearchFilter:
    """Return one of the four quick presets for free package discovery."""
    if name == "all":
        return FreeSearchFilter(
            include_games=True, include_demos=True, include_dlc=True,
            include_software=True, include_soundtracks=True, include_mods=True,
            only_achievements=False, sort_by="",
        )
    if name == "no_demos":
        return FreeSearchFilter(
            include_games=True, include_demos=False, include_dlc=True,
            include_software=True, include_soundtracks=True, include_mods=True,
            only_achievements=False, sort_by="",
        )
    if name == "no_demos_ach":
        return FreeSearchFilter(
            include_games=True, include_demos=False, include_dlc=True,
            include_software=True, include_soundtracks=False, include_mods=True,
            only_achievements=True, sort_by=SORT_MOST_ACHIEVEMENTS,
        )
    # "games_ach"
    return FreeSearchFilter(
        include_games=True, include_demos=False, include_dlc=False,
        include_software=False, include_soundtracks=False, include_mods=False,
        only_achievements=True, sort_by=SORT_MOST_ACHIEVEMENTS,
    )


@dataclass
class FreeItem:
    appid: Optional[int] = None
    subid: Optional[int] = None
    name: str = ""
    source: str = "store"  # "store" | "import"
    achievements: Optional[int] = None
    # v1.5.1: the playtest of this base game (then ``appid`` and ``subid`` are empty)
    playtest_of: Optional[int] = None
    dlc_of: Optional[int] = None     # v2.4.6: found as a free DLC of this game (free_dlc.py)

    @property
    def filter_appid(self) -> Optional[int]:
        """The app whose rating, tags, languages, wishlist … count (a playtest: its base game)."""
        return self.appid if self.appid is not None else self.playtest_of

    @property
    def display_name(self) -> str:
        if self.name:
            return self.name
        if self.playtest_of is not None:
            return f"Playtest {self.playtest_of}"
        if self.subid is not None:
            return f"SubID {self.subid}"
        return f"AppID {self.appid}"

    @property
    def key(self) -> str:
        if self.appid is not None:
            return f"app:{self.appid}"
        if self.playtest_of is not None:
            return f"pt:{self.playtest_of}"
        return f"sub:{self.subid}"


class SteamWebSession:
    """CookieJar-backed Steam Store HTTP session.

    Using a real ``http.cookiejar.CookieJar`` is essential: ``store.steampowered.com``
    sets auxiliary cookies (such as ``steamCountry`` or ``browserid``) via a 302
    self-redirect on the first request. A static ``Cookie`` header overrides
    ``HTTPCookieProcessor`` and causes an infinite 302 loop.
    """

    def __init__(self, sessionid: str = "", steam_login_secure: str = "") -> None:
        self.sessionid = sessionid.strip()
        self.steam_login_secure = steam_login_secure.strip()
        self._jar: Optional[http.cookiejar.CookieJar] = None
        self._opener: Optional[urllib.request.OpenerDirector] = None

    @property
    def is_configured(self) -> bool:
        return bool(self.sessionid and self.steam_login_secure)

    def _make_cookie(self, name: str, value: str) -> http.cookiejar.Cookie:
        return http.cookiejar.Cookie(
            version=0, name=name, value=value, port=None, port_specified=False,
            domain="store.steampowered.com", domain_specified=True, domain_initial_dot=False,
            path="/", path_specified=True, secure=True, expires=None, discard=True,
            comment=None, comment_url=None, rest={}, rfc2109=False,
        )

    def build_opener(self) -> urllib.request.OpenerDirector:
        if self._opener is not None:
            return self._opener
        jar = http.cookiejar.CookieJar()
        for name, value in (
            ("birthtime", "568022401"),
            ("wants_mature_content", "1"),
            ("lastagecheckage", "1-0-1988"),
        ):
            jar.set_cookie(self._make_cookie(name, value))
        if self.sessionid:
            jar.set_cookie(self._make_cookie("sessionid", self.sessionid))
        if self.steam_login_secure:
            jar.set_cookie(self._make_cookie("steamLoginSecure", self.steam_login_secure))
        self._jar = jar
        self._opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
        return self._opener

    def current_sessionid(self) -> str:
        """Return the latest ``sessionid`` cookie from the jar (in case Steam rotated it)."""
        if self._jar is not None:
            for cookie in self._jar:
                if cookie.name == "sessionid" and cookie.value:
                    return cookie.value
        return self.sessionid

    def open(self, req: urllib.request.Request, timeout: float = 20.0):
        return self.build_opener().open(req, timeout=timeout)


class FreePackagesError(RuntimeError):
    """Raised when querying the Steam Store fails."""

    def __init__(self, message: str, *, status_code: Optional[int] = None,
                 retry_after: Optional[float] = None, retryable: bool = False) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.retry_after = retry_after
        self.retryable = retryable


def internet_available(timeout: float = 6.0,
                       opener: Optional[Callable[..., object]] = None) -> bool:
    """True when at least one well-known host answers at all (any HTTP status counts).

    Only a failure to reach *every* host (DNS error, timeout, connection refused) means
    the internet is down; an HTTP error page still proves the line works.
    """
    fetch = urllib.request.urlopen if opener is None else opener
    for url in CONNECTIVITY_URLS:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
        try:
            with fetch(req, timeout=timeout) as resp:  # type: ignore[operator]
                resp.read(64)
            return True
        except urllib.error.HTTPError:
            return True
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException, ValueError):
            continue
    dlog_debug("free", "internet_available: no host reachable -> offline")
    return False


def wait_for_internet(
    stop: threading.Event,
    *,
    connectivity_fn: Callable[[], bool] = internet_available,
    on_tick: Optional[Callable[[float], None]] = None,
    first_interval: float = OFFLINE_POLL_FIRST,
    max_interval: float = OFFLINE_POLL_MAX,
    monotonic: Callable[[], float] = time.monotonic,
    sleep: Callable[[float], None] = time.sleep,
) -> float:
    """Block until ``connectivity_fn()`` is True again (or ``stop`` is set).

    Checks after ``first_interval`` seconds, then backs off up to ``max_interval``.
    ``on_tick(offline_seconds)`` is called about once per second for a live display.
    Returns how long the outage lasted in seconds (-1 when stopped).
    """
    t0 = monotonic()
    interval = max(0.0, first_interval)
    while not stop.is_set():
        deadline = monotonic() + interval
        while not stop.is_set():
            now = monotonic()
            if on_tick is not None:
                on_tick(now - t0)
            if now >= deadline:
                break
            sleep(min(1.0, max(0.0, deadline - now)))
        if stop.is_set():
            break
        if connectivity_fn():
            return monotonic() - t0
        interval = min(max_interval, max(1.0, interval * 1.5))
    return -1.0


# -- search & parsing --------------------------------------------------------

def as_playtests(items: Iterable[FreeItem]) -> list[FreeItem]:
    """Rows of the playtest search name the base game: turn them into its playtest."""
    return [FreeItem(name=playtest_name(it.name), source=it.source, playtest_of=it.appid)
            for it in items if it.appid is not None]


def playtest_name(name: str) -> str:
    name = (name or "").strip()
    return name if not name or name.lower().endswith("playtest") else f"{name} Playtest"


def parse_search_results_html(results_html: str) -> list[FreeItem]:
    """Extract free items (AppID, optional SubID, Name) from Steam search HTML."""
    items: list[FreeItem] = []
    seen_apps: set[int] = set()
    seen_subs: set[int] = set()
    for attrs, body in _ROW_RE.findall(results_html or ""):
        app_m = _APPID_ATTR_RE.search(attrs)
        pkg_m = _PKGID_ATTR_RE.search(attrs)
        appid: Optional[int] = None
        subid: Optional[int] = None
        if app_m:
            first_app = app_m.group(1).split(",")[0].strip()
            if first_app.isdigit():
                appid = int(first_app)
        if pkg_m:
            first_pkg = pkg_m.group(1).split(",")[0].strip()
            if first_pkg.isdigit():
                subid = int(first_pkg)
        if appid is None and subid is None:
            continue
        if appid is not None and appid in seen_apps:
            continue
        if appid is None and subid is not None and subid in seen_subs:
            continue
        title_m = _TITLE_SPAN_RE.search(body)
        name = html_mod.unescape(re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else ""
        if appid is not None:
            seen_apps.add(appid)
        if subid is not None:
            seen_subs.add(subid)
        items.append(FreeItem(appid=appid, subid=subid, name=name, source="store"))
    return items


def search_free_store_page(flt: FreeSearchFilter, start: int = 0, count: int = 100,
                           opener: Optional[Callable[..., object]] = None) -> tuple[int, list[FreeItem]]:
    """Query one page of Valve's public Steam Store free search.

    Returns ``(total_count, items)``.
    """
    params = flt.to_query_params(start=start, count=count)
    url = STORE_SEARCH_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    fetch = urllib.request.urlopen if opener is None else opener
    t0 = time.monotonic()
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        retry_after: Optional[float] = None
        if exc.headers:
            ra_raw = exc.headers.get("Retry-After")
            if ra_raw:
                try:
                    retry_after = max(1.0, float(ra_raw.strip()))
                except ValueError:
                    pass
        retryable = exc.code in (408, 429, 500, 502, 503, 504)
        reason = exc.reason
        code = exc.code
        dlog_debug("free", f"search_free_store_page HTTP {code} ({reason}) start={start} count={count} retry_after={retry_after} ms={(time.monotonic() - t0) * 1000:.0f}")
        try:
            exc.close()
        except Exception:
            pass
        raise FreePackagesError(
            f"Could not query Steam Store search: HTTP Error {code}: {reason}",
            status_code=code,
            retry_after=retry_after,
            retryable=retryable,
        ) from exc
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as exc:
        dlog_debug("free", f"search_free_store_page network error start={start}: {exc}")
        raise FreePackagesError(
            f"Could not query Steam Store search: {exc}",
            retryable=True,
        ) from exc
    try:
        payload = json.loads(raw)
    except ValueError as exc:
        dlog_warn("free", f"search_free_store_page invalid JSON start={start} bytes={len(raw)}")
        raise FreePackagesError("Steam Store search returned invalid JSON.", retryable=True) from exc
    total = int(payload.get("total_count") or 0)
    items = parse_search_results_html(str(payload.get("results_html") or ""))
    if flt.selected_category1() == [CAT_PLAYTESTS]:
        items = as_playtests(items)
    dlog_debug("free", f"search_free_store_page OK start={start} count={count} got={len(items)} total={total} sort={params.get('sort_by', '')} ms={(time.monotonic() - t0) * 1000:.0f}")
    return total, items


# -- persistent Free Packages disk cache & live catalog streamer -------------

def filter_cache_key(flt: FreeSearchFilter) -> str:
    """Stable cache key for a Store search query (independent of client-side sort / skip_owned)."""
    cats = ",".join(str(c) for c in sorted(flt.selected_category1()))
    feats = ",".join(str(f) for f in sorted(flt.selected_category2()))
    term = flt.term.strip().lower()
    server_sort = "" if flt.sort_by == SORT_MOST_ACHIEVEMENTS else flt.sort_by
    return f"c1={cats}|c2={feats}|q={term}|s={server_sort}"


@dataclass
class CachedSearch:
    total: int = 0
    next_offset: int = 0
    complete: bool = False
    updated_at: float = 0.0
    items: list[FreeItem] = field(default_factory=list)
    deterministic: bool = False


@dataclass
class FreePackageCache:
    """Disk-backed cache stored under ``Documents\\Steam Idle Automation\\free_cache.json``."""
    achievements: dict[int, int] = field(default_factory=dict)
    searches: dict[str, CachedSearch] = field(default_factory=dict)


def load_free_cache(path: Path) -> FreePackageCache:
    cache = FreePackageCache()
    try:
        raw = cache_store.load(path, {})
    except (OSError, ValueError):
        return cache
    if not isinstance(raw, dict):
        return cache
    raw_ach = raw.get("achievements")
    if isinstance(raw_ach, dict):
        for k, v in raw_ach.items():
            try:
                aid, cnt = int(k), int(v)
                if aid > 0 and cnt >= 0:
                    cache.achievements[aid] = cnt
            except (TypeError, ValueError):
                pass
    raw_searches = raw.get("searches")
    if isinstance(raw_searches, dict):
        for key, entry in raw_searches.items():
            if not isinstance(entry, dict):
                continue
            items: list[FreeItem] = []
            for row in entry.get("items") or []:
                if not isinstance(row, list) or len(row) < 3:
                    continue
                aid = int(row[0]) if row[0] is not None else None
                sid = int(row[1]) if row[1] is not None else None
                name = str(row[2] or "")
                ach = cache.achievements.get(aid) if aid is not None else None
                pt = int(row[3]) if len(row) > 3 and row[3] is not None else None
                if aid is None and sid is None and pt is None:
                    continue
                items.append(FreeItem(appid=aid, subid=sid, name=name, source="store", achievements=ach,
                                      playtest_of=pt))
            cache.searches[str(key)] = CachedSearch(
                total=int(entry.get("total") or 0),
                next_offset=int(entry.get("next_offset") or 0),
                complete=bool(entry.get("complete", False)),
                updated_at=float(entry.get("updated_at") or 0.0),
                items=items,
                deterministic=bool(entry.get("deterministic", False)),
            )
    return cache


def save_free_cache(cache: FreePackageCache, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    searches_payload = {}
    for key, cs in cache.searches.items():
        searches_payload[key] = {
            "total": cs.total,
            "next_offset": cs.next_offset,
            "complete": cs.complete,
            "updated_at": round(cs.updated_at, 1),
            "deterministic": cs.deterministic,
            "items": [[it.appid, it.subid, it.name] if it.playtest_of is None
                      else [None, None, it.name, it.playtest_of] for it in cs.items],
        }
    payload = {
        "version": 1,
        "achievements": {str(k): v for k, v in cache.achievements.items()},
        "searches": searches_payload,
    }
    # v1.3.1: steam_cache.db – one search / count per row, only changed rows are written
    cache_store.save(path, payload)


def apply_cached_achievements(items: Iterable[FreeItem], cache: FreePackageCache) -> None:
    for it in items:
        if it.appid is not None and it.appid in cache.achievements:
            it.achievements = cache.achievements[it.appid]


def sort_free_items(items: list[FreeItem], sort_by: str) -> list[FreeItem]:
    if sort_by == SORT_MOST_ACHIEVEMENTS:
        return sorted(
            items,
            key=lambda it: (
                it.achievements is None,
                -(it.achievements or 0),
                it.display_name.lower(),
            ),
        )
    return list(items)


# -- list view: display order & status tabs --

# Display order of the Free Packages list. Stored as ``free_sort_by`` – the same
# key and values the Flutter app uses. Only the shown order changes; the Store
# scan order lives in ``free_store_sort_by``.
VIEW_SORT_ACH_DESC = "achievements_desc"
VIEW_SORT_ACH_ASC = "achievements_asc"
VIEW_SORT_NAME_ASC = "name_asc"
VIEW_SORT_NAME_DESC = "name_desc"
VIEW_SORT_APPID_DESC = "appid_desc"
VIEW_SORT_APPID_ASC = "appid_asc"
VIEW_SORT_STATUS = "status"
VIEW_SORT_RANDOM = "random"
VIEW_SORTS = (
    VIEW_SORT_ACH_DESC, VIEW_SORT_ACH_ASC, VIEW_SORT_NAME_ASC, VIEW_SORT_NAME_DESC,
    VIEW_SORT_APPID_DESC, VIEW_SORT_APPID_ASC, VIEW_SORT_STATUS, VIEW_SORT_RANDOM,
)
# Store scan order (``free_store_sort_by``): "" = relevance, newest, best reviews.
STORE_SORTS = ("", "Released_DESC", "Reviews_DESC")

# Status tabs above the list.
STATUS_TAB_ALL = "all"
STATUS_TAB_OPEN = "waiting"
STATUS_TAB_CLAIMED = "claimed"
STATUS_TAB_SKIPPED = "skipped"
STATUS_TABS = (STATUS_TAB_ALL, STATUS_TAB_OPEN, STATUS_TAB_CLAIMED, STATUS_TAB_SKIPPED)


def normalize_view_sort(value: str) -> str:
    return value if value in VIEW_SORTS else VIEW_SORT_ACH_DESC


def normalize_store_sort(value: str) -> str:
    return value if value in STORE_SORTS else ""


def scan_sort_for(view_sort: str, store_sort: str) -> str:
    """Internal ``FreeSearchFilter.sort_by`` for a list order + Store scan order.

    Newest / best reviews ask Steam for that order. Otherwise the Store's relevance
    order is used, and when the list is sorted by achievements the counts are fetched
    and the catalog is sorted by them (the app's long-standing default behaviour).
    """
    store = normalize_store_sort(store_sort)
    if store:
        return store
    if normalize_view_sort(view_sort) in (VIEW_SORT_ACH_DESC, VIEW_SORT_ACH_ASC):
        return SORT_MOST_ACHIEVEMENTS
    return ""


def sort_view_items(items: list[FreeItem], view_sort: str, seed: int = 0) -> list[FreeItem]:
    """The claim order = the order the list shows (1.0.1).

    The catalog keeps the Store scan order (e.g. newest first), the list may be sorted by
    achievements: without this the claimer took titles from somewhere down the list while
    the visible top never moved.
    """
    return [e[0] for e in sort_view_entries([(it,) for it in items], view_sort, seed)]


def status_tab_of(status_code: str) -> str:
    """Which status tab a row belongs to (claimed also covers 'already owned')."""
    if status_code in (CLAIM_OK, CLAIM_OWNED):
        return STATUS_TAB_CLAIMED
    if status_code == CLAIM_SKIPPED:
        return STATUS_TAB_SKIPPED
    return STATUS_TAB_OPEN


def count_status_tabs(entries: Iterable[tuple]) -> dict[str, int]:
    counts = {tab: 0 for tab in STATUS_TABS}
    for entry in entries:
        counts[STATUS_TAB_ALL] += 1
        counts[status_tab_of(entry[1])] += 1
    return counts


def sort_view_entries(entries: list[tuple], view_sort: str, seed: int = 0) -> list[tuple]:
    """Order list rows for display. ``status`` keeps the given (status-grouped) order."""
    mode = normalize_view_sort(view_sort)
    rows = list(entries)
    if mode == VIEW_SORT_STATUS:
        return rows
    if mode == VIEW_SORT_RANDOM:
        import random
        random.Random(seed).shuffle(rows)
        return rows

    def name(e: tuple) -> str:
        return e[0].display_name.lower()

    def ach(e: tuple) -> int:
        a = e[0].achievements
        return -1 if a is None else int(a)

    def appid(e: tuple) -> int:
        return int(e[0].appid or 0)

    if mode == VIEW_SORT_ACH_DESC:
        rows.sort(key=lambda e: (ach(e) < 0, -ach(e), name(e)))
    elif mode == VIEW_SORT_ACH_ASC:
        rows.sort(key=lambda e: (ach(e) < 0, ach(e), name(e)))
    elif mode == VIEW_SORT_NAME_ASC:
        rows.sort(key=name)
    elif mode == VIEW_SORT_NAME_DESC:
        rows.sort(key=name, reverse=True)
    elif mode == VIEW_SORT_APPID_DESC:
        rows.sort(key=lambda e: (appid(e) == 0, -appid(e)))
    elif mode == VIEW_SORT_APPID_ASC:
        rows.sort(key=lambda e: (appid(e) == 0, appid(e)))
    return rows


def stream_all_store_packages(
    flt: FreeSearchFilter,
    cache: FreePackageCache,
    *,
    cache_path: Optional[Path] = None,
    force_refresh: bool = False,
    api_key: str = "",
    steam_id: str = "",
    fetch_achievements: bool = True,
    page_size: int = 100,
    save_every_pages: int = 5,
    page_delay: float = 0.4,
    rate_limit_backoff_base: float = 15.0,
    transient_backoff_base: float = 3.0,
    max_transient_errors: int = 12,
    stop_event: Optional[threading.Event] = None,
    on_page: Optional[Callable[[int, int, list[FreeItem], list[FreeItem], bool], None]] = None,
    on_wait: Optional[Callable[[str, float, int, int, int], None]] = None,
    search_fn: Callable[[FreeSearchFilter, int, int], tuple[int, list[FreeItem]]] = search_free_store_page,
    ach_fn: Optional[Callable[[Iterable[int]], dict[int, int]]] = None,
    connectivity_fn: Optional[Callable[[], bool]] = None,
) -> CachedSearch:
    """Stream ALL matching Steam Store free packages page-by-page into ``cache``.

    * Resumes cleanly from ``cache.searches[key].next_offset`` unless ``force_refresh=True``.
    * Fetches achievement counts only for AppIDs not already in ``cache.achievements``.
    * Automatically waits out Steam Store ``HTTP 429`` rate limits (never giving up early
      until ``stop_event`` is set), retries transient network/5xx/empty-page hiccups, and
      adapts pacing automatically so 10,000–66,000+ item scans run to 100 % completion.
    * Calls ``on_page(loaded_count, total_count, new_items, sorted_all, complete)``
      after every page and ``on_wait(kind, remaining_sec, attempt, loaded, total)``
      while waiting out rate limits or transient retries.
    * Persists ``free_cache.json`` incrementally so no scan progress is ever lost.
    """
    stop = stop_event or threading.Event()
    ckey = filter_cache_key(flt)
    entry = cache.searches.get(ckey)
    # Steam Store's default Relevance sort shuffles across pages (~15–35 % duplicates -> missing items).
    # Use deterministic Released_DESC pagination for Relevance / Most-Achievements scans so ~100 % of items load!
    if flt.sort_by in ("", SORT_MOST_ACHIEVEMENTS):
        query_flt = FreeSearchFilter(
            include_games=flt.include_games,
            include_demos=flt.include_demos,
            include_dlc=flt.include_dlc,
            include_software=flt.include_software,
            include_soundtracks=flt.include_soundtracks,
            include_mods=flt.include_mods,
            include_playtests=flt.include_playtests,
            only_achievements=flt.only_achievements,
            only_trading_cards=flt.only_trading_cards,
            term=flt.term,
            sort_by="Released_DESC",
            skip_owned=flt.skip_owned,
        )
    else:
        query_flt = flt

    if entry is None or force_refresh:
        entry = CachedSearch(updated_at=time.time(), deterministic=True)
        cache.searches[ckey] = entry
    elif not entry.deterministic:
        # Upgrade legacy Relevance-scanned caches cleanly: keep all already-loaded items & achievement counts,
        # but re-walk deterministically from offset 0 so all previously skipped Relevance duplicates are filled in!
        if entry.total > 0 and len(entry.items) < int(entry.total * 0.95):
            entry.complete = False
            entry.next_offset = 0
        entry.deterministic = True

    apply_cached_achievements(entry.items, cache)
    seen_keys = {it.key for it in entry.items}

    def persist_cache() -> None:
        if cache_path is not None:
            try:
                save_free_cache(cache, cache_path)
            except OSError:
                pass

    def wait_with_countdown(kind: str, seconds: float, attempt: int) -> None:
        persist_cache()
        loaded_now = len(entry.items)
        total_now = max(entry.total, loaded_now)
        if seconds <= 0.0:
            if on_wait is not None:
                on_wait(kind, 0.0, attempt, loaded_now, total_now)
            return
        deadline = time.monotonic() + seconds
        last_report = -1.0
        while not stop.is_set():
            left = deadline - time.monotonic()
            if left <= 0.0:
                break
            if on_wait is not None and (last_report < 0.0 or last_report - left >= 0.9):
                last_report = left
                on_wait(kind, left, attempt, loaded_now, total_now)
            time.sleep(min(0.2, max(0.0, left)))

    def resolve_ach(items_batch: list[FreeItem]) -> None:
        if not fetch_achievements:
            return
        missing = [it.appid for it in items_batch if it.appid is not None and it.appid not in cache.achievements]
        if not missing:
            apply_cached_achievements(items_batch, cache)
            return
        if ach_fn is not None:
            found = ach_fn(missing)
        else:
            found = fetch_free_achievement_counts(missing, api_key=api_key, steam_id=steam_id, stop_event=stop)
        for aid, cnt in found.items():
            cache.achievements[aid] = cnt
        apply_cached_achievements(items_batch, cache)

    # First backfill any previously cached items missing achievement counts (e.g. if API key was added later)
    if entry.items and fetch_achievements and not stop.is_set():
        missing_cached = [it for it in entry.items if it.appid is not None and it.appid not in cache.achievements]
        if missing_cached:
            for i in range(0, len(missing_cached), 100):
                if stop.is_set():
                    break
                chunk = missing_cached[i:i + 100]
                resolve_ach(chunk)
                if on_page is not None:
                    sorted_now = sort_free_items(entry.items, flt.sort_by)
                    on_page(len(entry.items), max(entry.total, len(entry.items)), chunk, sorted_now, False)

    if entry.complete and not force_refresh:
        entry.items = sort_free_items(entry.items, flt.sort_by)
        if on_page is not None:
            on_page(len(entry.items), max(entry.total, len(entry.items)), [], list(entry.items), True)
        return entry

    offset = entry.next_offset
    pages_fetched = 0
    clean_streak = 0
    rl_attempts = 0
    transient_errors = 0
    empty_retries = 0
    consecutive_empty_pages = 0
    current_delay = max(0.0, float(page_delay))

    while not stop.is_set():
        try:
            total, page_items = search_fn(query_flt, offset, page_size)
        except FreePackagesError as exc:
            msg = str(exc)
            is_429 = exc.status_code == 429 or "429" in msg
            if is_429 and not stop.is_set():
                rl_attempts += 1
                transient_errors = 0
                clean_streak = 0
                if page_delay > 0:
                    current_delay = min(2.0, max(current_delay * 1.5, 1.0))
                if exc.retry_after and exc.retry_after > 0:
                    wait_sec = exc.retry_after
                else:
                    wait_sec = min(60.0, rate_limit_backoff_base * (2 ** min(rl_attempts - 1, 2)))
                dlog_warn("free", f"Store scan HTTP 429 at offset={offset} (loaded={len(entry.items)}/{entry.total}); backoff={wait_sec:.1f}s attempt={rl_attempts} next_delay={current_delay:.2f}s")
                wait_with_countdown("rate_limit", wait_sec, rl_attempts)
                continue
            is_retryable = exc.retryable or any(code in msg for code in ("500", "502", "503", "504", "timed out", "Timeout"))
            if (is_retryable and exc.status_code is None and connectivity_fn is not None
                    and not stop.is_set() and not connectivity_fn()):
                # The internet is gone: wait for it without using up the retry budget.
                persist_cache()
                loaded_now = len(entry.items)
                total_now = max(entry.total, loaded_now)
                dlog_warn("free", f"Store scan: no internet at offset={offset}; waiting for the connection")
                secs = wait_for_internet(
                    stop,
                    connectivity_fn=connectivity_fn,
                    on_tick=(lambda s_: on_wait("offline", s_, 0, loaded_now, total_now)) if on_wait else None,
                )
                if secs >= 0:
                    dlog_info("free", f"Store scan: internet back after {secs:.0f}s, resuming at offset={offset}")
                    transient_errors = 0
                continue
            if is_retryable and transient_errors < max_transient_errors and not stop.is_set():
                transient_errors += 1
                clean_streak = 0
                wait_sec = min(60.0, transient_backoff_base * (2 ** min(transient_errors - 1, 4)))
                dlog_warn("free", f"Store scan transient error #{transient_errors} at offset={offset}: {msg}; retry in {wait_sec:.1f}s")
                wait_with_countdown("retry", wait_sec, transient_errors)
                continue
            dlog_warn("free", f"Store scan aborted at offset={offset}: {msg}")
            persist_cache()
            raise

        rl_attempts = 0
        transient_errors = 0
        if total > 0:
            entry.total = max(entry.total, total)

        if not page_items:
            # Mid-catalog empty response (transient hiccup or non-app bundle page): retry before advancing!
            if entry.total > 0 and offset + page_size < entry.total:
                if empty_retries < 3 and not stop.is_set():
                    empty_retries += 1
                    wait_sec = min(15.0, transient_backoff_base * empty_retries)
                    wait_with_countdown("retry", wait_sec, empty_retries)
                    continue
                empty_retries = 0
                consecutive_empty_pages += 1
                if consecutive_empty_pages < 3:
                    offset += page_size
                    entry.next_offset = offset
                    entry.updated_at = time.time()
                    continue
            entry.complete = True
            entry.next_offset = offset
            entry.updated_at = time.time()
            break

        empty_retries = 0
        consecutive_empty_pages = 0
        clean_streak += 1
        if current_delay > page_delay and clean_streak >= 10:
            current_delay = max(page_delay, current_delay * 0.9)
            clean_streak = 0

        new_items: list[FreeItem] = []
        for it in page_items:
            if it.key not in seen_keys:
                seen_keys.add(it.key)
                new_items.append(it)

        if new_items:
            resolve_ach(new_items)
            entry.items.extend(new_items)

        offset += len(page_items)
        entry.next_offset = offset
        entry.updated_at = time.time()
        pages_fetched += 1

        if entry.total > 0 and offset >= entry.total:
            entry.complete = True

        sorted_now = sort_free_items(entry.items, flt.sort_by)
        if on_page is not None:
            on_page(len(entry.items), max(entry.total, len(entry.items)), new_items, sorted_now, entry.complete)

        if pages_fetched % max(1, save_every_pages) == 0:
            persist_cache()

        if entry.complete:
            break

        if current_delay > 0:
            deadline = time.monotonic() + current_delay
            while not stop.is_set() and time.monotonic() < deadline:
                time.sleep(min(0.1, max(0.0, deadline - time.monotonic())))

    entry.items = sort_free_items(entry.items, flt.sort_by)
    persist_cache()
    return entry


# -- v1.3.4: the Free Packages cache holds every kind, the filter only picks what is shown ----

# (filter flag, Store category1) – one Store scan per kind, so every cached item knows its kind
# and switching a kind (e.g. demos) on shows its items at once instead of starting a new scan.
FREE_KIND_FLAGS: tuple[tuple[str, int], ...] = (
    ("include_games", CAT_GAMES), ("include_dlc", CAT_DLC), ("include_software", CAT_SOFTWARE),
    ("include_mods", CAT_MODS), ("include_soundtracks", CAT_SOUNDTRACKS), ("include_demos", CAT_DEMOS),
    ("include_playtests", CAT_PLAYTESTS),
)


def single_kind_filter(flt: FreeSearchFilter, flag: str) -> FreeSearchFilter:
    """``flt`` with exactly one content kind switched on."""
    kinds = {name: name == flag for name, _cat in FREE_KIND_FLAGS}
    return replace(flt, **kinds)


def kind_scan_order(flt: FreeSearchFilter) -> list[str]:
    """Every kind; the ones the filter shows first so the visible list fills first."""
    flags = [name for name, _cat in FREE_KIND_FLAGS]
    return sorted(flags, key=lambda name: not getattr(flt, name))


def selected_kind_flags(flt: FreeSearchFilter) -> list[str]:
    on = [name for name, _cat in FREE_KIND_FLAGS if getattr(flt, name)]
    return on or [name for name, _cat in FREE_KIND_FLAGS if name != "include_playtests"]


def cached_kinds_view(flt: FreeSearchFilter, cache: FreePackageCache) -> CachedSearch:
    """What the cache holds for the kinds ``flt`` shows (one merged, sorted search)."""
    view = CachedSearch(deterministic=True)
    seen: set[str] = set()
    complete = True
    found = False
    for flag in selected_kind_flags(flt):
        entry = cache.searches.get(filter_cache_key(single_kind_filter(flt, flag)))
        if entry is None:
            complete = False
            continue
        found = True
        complete = complete and entry.complete
        view.total += max(entry.total, len(entry.items))
        view.updated_at = max(view.updated_at, entry.updated_at)
        for it in entry.items:
            if it.key not in seen:
                seen.add(it.key)
                view.items.append(it)
    view.complete = found and complete
    apply_cached_achievements(view.items, cache)
    view.items = sort_free_items(view.items, flt.sort_by)
    view.next_offset = len(view.items)
    return view


def drop_mixed_kind_searches(cache: FreePackageCache) -> int:
    """Searches cached before v1.3.4 mixed several kinds (no kind per item): forget them."""
    old = [k for k in cache.searches if k.startswith("c1=") and "," in k.split("|", 1)[0]]
    for k in old:
        del cache.searches[k]
    return len(old)


def rewalk_free_searches(cache: FreePackageCache) -> int:
    """v1.3.4 "Refresh": keep every cached item, walk the Store again from the start, add the new."""
    for entry in cache.searches.values():
        entry.complete = False
        entry.next_offset = 0
    return len(cache.searches)


def stream_all_kinds(
    flt: FreeSearchFilter,
    cache: FreePackageCache,
    *,
    on_page: Optional[Callable[[int, int, list[FreeItem], list[FreeItem], bool], None]] = None,
    stop_event: Optional[threading.Event] = None,
    stream_fn: Callable[..., CachedSearch] = None,  # type: ignore[assignment]
    **kwargs,
) -> CachedSearch:
    """Scan every content kind into ``cache`` (one Store search each) and report the shown ones.

    ``on_page`` always gets the merged view of the kinds ``flt`` shows; kinds that are not
    shown are scanned afterwards so a later filter change needs no new scan.
    """
    stream = stream_fn or stream_all_store_packages
    stop = stop_event or threading.Event()
    dropped = drop_mixed_kind_searches(cache)
    if dropped:
        dlog_info("free", f"v1.3.4: {dropped} mixed-kind search cache(s) replaced by one scan per kind")
    shown = set(selected_kind_flags(flt))
    outer_wait = kwargs.pop("on_wait", None)

    def report(new_items: list[FreeItem]) -> None:
        if on_page is None:
            return
        view = cached_kinds_view(flt, cache)
        on_page(len(view.items), max(view.total, len(view.items)), new_items, view.items, view.complete)

    def wait_for(flag: str) -> Optional[Callable[..., None]]:
        """v1.4.5: waits (HTTP 429, offline) report the numbers of the SHOWN list. Before, a
        wait while the hidden demo scan ran said "35,425 / 35,425" with demos switched off."""
        if outer_wait is None:
            return None
        if flag in shown:
            return outer_wait

        def hidden(kind: str, remaining: float, attempt: int, _loaded: int, _total: int) -> None:
            view = cached_kinds_view(flt, cache)
            outer_wait(kind, remaining, attempt, len(view.items), max(view.total, len(view.items)))
        return hidden

    for flag in kind_scan_order(flt):
        if stop.is_set():
            break
        sub = single_kind_filter(flt, flag)

        def page(_loaded: int, _total: int, new_items: list[FreeItem], _all: list[FreeItem],
                 _complete: bool, _shown: bool = flag in shown) -> None:
            if _shown:
                report(new_items)

        waiter = wait_for(flag)
        extra = {"on_wait": waiter} if waiter is not None else {}
        stream(sub, cache, on_page=page, stop_event=stop, **extra, **kwargs)
        if flag in shown:
            report([])
    view = cached_kinds_view(flt, cache)
    report([])
    return view

def fetch_free_achievement_counts(
    appids: Iterable[int],
    api_key: str = "",
    steam_id: str = "",
    stop_event: Optional[threading.Event] = None,
    opener: Optional[Callable[..., object]] = None,
) -> dict[int, int]:
    """Fetch exact total achievement counts for unowned/free AppIDs.

    * With a Steam Web API key + SteamID64, queries ``IPlayerService/GetTopAchievementsForGames/v1``
      in batches of 100 (~1.5 s for 500 games).
    * Without an API key, falls back to the public ``GetGlobalAchievementPercentagesForApp/v2``
      endpoint in parallel.
    """
    unique = list(dict.fromkeys(int(a) for a in appids if int(a) > 0))
    if not unique:
        return {}
    fetch = urllib.request.urlopen if opener is None else opener
    stop = stop_event or threading.Event()
    counts: dict[int, int] = {}

    if len(api_key.strip()) == 32 and steam_id.strip().isdigit():
        batches = [unique[i:i + 100] for i in range(0, len(unique), 100)]

        def fetch_batch(batch: list[int]) -> dict[int, int]:
            if stop.is_set():
                return {}
            params = [("key", api_key.strip()), ("steamid", steam_id.strip()), ("max_achievements", "1")]
            for i, aid in enumerate(batch):
                params.append((f"appids[{i}]", str(aid)))
            url = TOP_ACHIEVEMENTS_URL + "?" + urllib.parse.urlencode(params)
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with fetch(req, timeout=20) as resp:  # type: ignore[operator]
                    data = json.loads(resp.read().decode("utf-8", errors="replace"))
            except (urllib.error.URLError, ValueError, TimeoutError, OSError):
                return {}
            out: dict[int, int] = {}
            for entry in (data.get("response") or {}).get("games") or []:
                aid = entry.get("appid")
                total = entry.get("total_achievements")
                if aid is not None and total is not None:
                    out[int(aid)] = int(total)
            return out

        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for part in pool.map(fetch_batch, batches):
                counts.update(part)
        return counts

    # Keyless fallback: public global percentages endpoint (returns all achievement names -> exact count)
    def fetch_one(aid: int) -> tuple[int, Optional[int]]:
        if stop.is_set():
            return aid, None
        url = f"{GLOBAL_ACH_PCT_URL}?gameid={aid}"
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with fetch(req, timeout=12) as resp:  # type: ignore[operator]
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            achs = (data.get("achievementpercentages") or {}).get("achievements")
            if isinstance(achs, list):
                return aid, len(achs)
        except (urllib.error.URLError, ValueError, TimeoutError, OSError):
            pass
        return aid, None

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for aid, cnt in pool.map(fetch_one, unique):
            if cnt is not None:
                counts[aid] = cnt
    return counts


def parse_subid_import(text: str) -> list[int]:
    """Parse SubIDs from a SteamDB Free Packages script, URL list, CSV, or plain numbers.

    When a JavaScript array such as ``freePackages = [123, 456, ...]`` is present,
    extracts strictly from inside those arrays so loop constants in pasted scripts
    (e.g. ``50`` or ``3600``) are never mistaken for package IDs.
    """
    if not text or not text.strip():
        return []
    found: list[int] = []
    seen: set[int] = set()

    def add(raw: str) -> None:
        if raw.isdigit():
            val = int(raw)
            if val > 0 and val not in seen:
                seen.add(val)
                found.append(val)

    arrays = _JS_ARRAY_RE.findall(text)
    if arrays:
        for body in arrays:
            for num in _PLAIN_INT_RE.findall(body):
                add(num)
        return found

    explicit = _SUB_EXPLICIT_RE.findall(text)
    if explicit:
        for num in explicit:
            add(num)
        return found

    for num in _PLAIN_INT_RE.findall(text):
        add(num)
    return found


# -- session verification, SubID resolution & claiming -----------------------

def verify_session(session: SteamWebSession,
                   opener: Optional[Callable[..., object]] = None) -> tuple[bool, str]:
    """Check whether ``sessionid`` + ``steamLoginSecure`` are logged into ``store.steampowered.com``.

    Also refreshes ``session.sessionid`` from ``g_sessionID`` if Steam rotated it.
    Returns ``(ok, account_name_or_reason)``.
    """
    if not session.is_configured:
        return False, "sessionid / steamLoginSecure missing"
    req = urllib.request.Request(
        STORE_LICENSES_URL,
        headers={"User-Agent": USER_AGENT, "Referer": "https://store.steampowered.com/"},
    )
    fetch = session.open if opener is None else opener
    t0 = time.monotonic()
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            final_url = str(getattr(resp, "geturl", lambda: "")())
            if "/login" in final_url.lower():
                dlog_debug("free", f"verify_session redirected to login ({final_url}) ms={(time.monotonic() - t0) * 1000:.0f}")
                return False, "redirected to login"
            page = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        dlog_debug("free", f"verify_session HTTP {exc.code} ms={(time.monotonic() - t0) * 1000:.0f}")
        return False, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        dlog_debug("free", f"verify_session network error: {exc}")
        return False, str(exc)

    if "account_pulldown" not in page:
        dlog_debug("free", f"verify_session failed: account_pulldown not found (bytes={len(page)}, final_url={final_url})")
        return False, "not signed in (cookies expired or invalid)"
    sess_m = re.search(r'g_sessionID\s*=\s*"([0-9a-fA-F]+)"', page)
    if sess_m:
        session.sessionid = sess_m.group(1)
    user_m = re.search(r'id="account_pulldown"[^>]*>([^<]+)<', page)
    name = html_mod.unescape(user_m.group(1)).strip() if user_m else "Steam"
    dlog_debug("free", f"verify_session OK account={name!r} ms={(time.monotonic() - t0) * 1000:.0f}")
    return True, name


def extract_free_subid_from_store_html(page_html: str) -> tuple[Optional[int], str]:
    """Parse a logged-in Steam app page for ownership or its free-license SubID."""
    if not page_html:
        return None, CLAIM_ERROR
    low = page_html.lower()
    if "already_in_library" in low or "game_area_already_owned" in low or "is already in your steam library" in low:
        return None, CLAIM_OWNED
    for pattern in (
        r'AddFreeLicense\(\s*(\d+)',
        r'freelicense/addfreelicense/(\d+)',
        r'action="[^"]*addfreelicense[^"]*"[^>]*>.*?name="subid"\s+value="(\d+)"',
    ):
        m = re.search(pattern, page_html, re.I | re.S)
        if m and m.group(1).isdigit():
            return int(m.group(1)), "ok"
    return None, "no_free_sub"


NO_FREE_SUB_TEXT = "no free SubID on store page"

# Why the last store-page lookup of an app found nothing to add (appid -> (category, text)).
# resolve_free_subid() keeps its two-value answer; callers ask no_free_sub_detail() for the
# reason, so the list can say "costs money (17,49€)" or "no buy option (Early Access)"
# instead of the same bare "no free SubID" for every title.
_NO_SUB_DETAILS: dict[int, tuple[str, str]] = {}
_NO_SUB_DETAILS_MAX = 2000

_PRICE_PATTERNS = (
    re.compile(r'class="discount_final_price[^"]*"[^>]*>\s*([^<]+?)\s*<', re.I),
    re.compile(r'class="game_purchase_price price[^"]*"[^>]*>\s*([^<]+?)\s*<', re.I),
)
_BUY_BOX_RE = re.compile(r'class="game_area_purchase_game(?:\s[^"]*)?"', re.I)
_DISCOUNT_RE = re.compile(r'class="discount_pct"[^>]*>\s*(-\d+\s*%)\s*<', re.I)
_DELISTED_MARKERS = (
    "is no longer available on the steam store",
    "no longer available for purchase",
    "is not available for purchase",
    "not available in your country",
    "nicht mehr im steam-shop erhältlich",
    "nicht mehr zum kauf verfügbar",
)


def paid_text(price: str, discount: str = "") -> str:
    """The skip text for something that costs money; ``_classify_skip_category`` maps it to "paid"."""
    price = (price or "").strip()
    shown = f"{price}, {discount.strip()}" if discount and discount.strip() else price
    return f"costs money ({shown}) – not free right now, nothing to add"


def describe_store_page_without_free_sub(page_html: str) -> tuple[str, str]:
    """Explain a store page that offers no free licence: ``(skip category, text)``.

    The order matters: a price in the main buy box wins (a free weekend still costs money to
    keep), then "coming soon", then pages without any buy box (delisted, Early Access that
    stopped selling, region locked). Every non-paid text keeps the words "no free SubID" so a
    saved entry without a category is still sorted into the same group.
    """
    if not page_html:
        return SKIP_CAT_NO_FREE_SUB, NO_FREE_SUB_TEXT
    low = page_html.lower()
    early = "early_access_header" in low or "early access game" in low
    ea = " (Early Access)" if early else ""
    # Only a real buy box counts: the page's inline CSS always mentions
    # ".game_area_purchase_game_dropdown_right_panel", even when there is no box at all.
    box_m = _BUY_BOX_RE.search(page_html)
    start = box_m.start() if box_m else -1
    if start >= 0:
        # The first buy box belongs to the app itself; DLC rows further down have their own prices.
        box = page_html[start:start + 6000]
        box_low = box.lower()
        for rx in _PRICE_PATTERNS:
            m = rx.search(box)
            if m:
                price = html_mod.unescape(m.group(1)).strip()
                if price and any(ch.isdigit() for ch in price):
                    d = _DISCOUNT_RE.search(box)
                    return SKIP_CAT_PAID, paid_text(price, d.group(1) if d else "")
        if "game_pt_note" in box_low or "request access" in box_low or "zugang anfordern" in box_low:
            return (SKIP_CAT_NO_FREE_SUB,
                    "closed playtest – only via \"Request access\" on the store page, the developer lets players in (no free SubID)")
        if "free to play" in box_low or "free-to-play" in box_low or "play game" in box_low or "spiel spielen" in box_low:
            return (SKIP_CAT_NO_FREE_SUB,
                    "free to play only through the Steam client (\"Play Game\") – no free SubID to add on the web")
    if "game_area_comingsoon" in low or "coming_soon_wrapper" in low:
        return SKIP_CAT_NO_FREE_SUB, f"not released yet (coming soon){ea} – no free SubID to add yet"
    if any(marker in low for marker in _DELISTED_MARKERS):
        return SKIP_CAT_NO_FREE_SUB, f"removed from sale – the store page has no buy option{ea} (no free SubID)"
    if start < 0:
        if early:
            return (SKIP_CAT_NO_FREE_SUB,
                    "Early Access without a buy option – no longer sold to new players (no free SubID)")
        return (SKIP_CAT_NO_FREE_SUB,
                "no buy option on the store page – delisted or not sold in your region (no free SubID)")
    return SKIP_CAT_NO_FREE_SUB, NO_FREE_SUB_TEXT


def store_page_reason(appid: int, opener: Callable[..., object]) -> Optional[str]:
    """Why a store page offers nothing to add, read from the page itself; ``None`` if unknown.

    Used when ``/api/appdetails`` has no data for an app (delisted games, region locks): the
    page often still exists – Idle Medieval Tavern is an Early Access page without a buy box.
    A redirect away from ``/app/<id>`` means the page is really gone (``None``).
    """
    req = urllib.request.Request(
        STORE_APP_URL.format(appid=appid),
        headers={"User-Agent": USER_AGENT, "Referer": "https://store.steampowered.com/",
                 "Cookie": "birthtime=0; lastagecheckage=1-0-1990; wants_mature_content=1"},
    )
    try:
        with opener(req, timeout=20) as resp:  # type: ignore[operator]
            final_url = str(getattr(resp, "geturl", lambda: "")() or "")
            page = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        dlog_debug("free", f"store_page_reason appid={appid}: {exc}")
        return None
    if final_url and f"/app/{appid}" not in final_url:
        return None
    _cat, text = describe_store_page_without_free_sub(page)
    return None if text == NO_FREE_SUB_TEXT else text


def _remember_no_sub(appid: int, category: str, text: str) -> None:
    if len(_NO_SUB_DETAILS) >= _NO_SUB_DETAILS_MAX:
        _NO_SUB_DETAILS.clear()
    _NO_SUB_DETAILS[int(appid)] = (category, text)


def no_free_sub_detail(appid: Optional[int]) -> tuple[str, str]:
    """``(skip category, text)`` for an app whose lookup just ended with "no free SubID"."""
    if appid is None:
        return SKIP_CAT_NO_FREE_SUB, NO_FREE_SUB_TEXT
    return _NO_SUB_DETAILS.pop(int(appid), (SKIP_CAT_NO_FREE_SUB, NO_FREE_SUB_TEXT))


def resolve_free_subid(appid: int, session: SteamWebSession,
                       opener: Optional[Callable[..., object]] = None) -> tuple[Optional[int], str]:
    """Find the claimable free ``subid`` for ``appid``.

    Returns ``(subid, status)`` where ``status`` is ``"ok"``, ``"already_owned"``,
    ``"auth_error"``, ``"rate_limited"``, ``"no_free_sub"``, ``"offline"`` (Steam not reachable) or ``"error"``.
    """
    fetch = session.open if opener is None else opener
    t0 = time.monotonic()
    req = urllib.request.Request(
        STORE_APP_URL.format(appid=appid),
        headers={"User-Agent": USER_AGENT, "Referer": "https://store.steampowered.com/"},
    )
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            final_url = str(getattr(resp, "geturl", lambda: "")())
            if "/login" in final_url.lower():
                dlog_debug("free", f"resolve_free_subid appid={appid} -> auth_error (redirected to login)")
                return None, CLAIM_AUTH_ERROR
            page = resp.read().decode("utf-8", errors="replace")
        if "account_pulldown" not in page and "login_btn_signin" in page.lower():
            dlog_debug("free", f"resolve_free_subid appid={appid} -> auth_error (not signed in)")
            return None, CLAIM_AUTH_ERROR
        subid, status = extract_free_subid_from_store_html(page)
        if subid is None and status != CLAIM_OWNED:
            _remember_no_sub(appid, *describe_store_page_without_free_sub(page))
        if subid is not None or status == CLAIM_OWNED:
            dlog_debug("free", f"resolve_free_subid appid={appid} -> subid={subid} status={status} (html, ms={(time.monotonic() - t0) * 1000:.0f})")
            return subid, status
    except urllib.error.HTTPError as exc:
        dlog_debug("free", f"resolve_free_subid appid={appid} HTTP {exc.code}")
        if exc.code == 429:
            return None, CLAIM_RATE_LIMITED
        if exc.code in (401, 403):
            return None, CLAIM_AUTH_ERROR
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        dlog_debug("free", f"resolve_free_subid appid={appid} network error: {exc}")
        return None, CLAIM_OFFLINE

    # Fallback: public appdetails JSON (for free DLCs / zero-price packages; skip PC Café licenses)
    url = f"{STORE_APPDETAILS_URL}?appids={appid}&cc=us&l=en"
    req2 = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    fetch_pub = urllib.request.urlopen if opener is None else opener
    try:
        with fetch_pub(req2, timeout=20) as resp2:  # type: ignore[operator]
            data = json.loads(resp2.read().decode("utf-8", errors="replace"))
        app_data = (data.get(str(appid)) or {}).get("data") or {}
        for pg in app_data.get("package_groups") or []:
            for sub in pg.get("subs") or []:
                opt_text = str(sub.get("option_text") or "").lower()
                if "café" in opt_text or "cafe" in opt_text:
                    continue
                if sub.get("is_free_license") or sub.get("price_in_cents_with_discount") == 0:
                    pid = sub.get("packageid")
                    if pid:
                        dlog_debug("free", f"resolve_free_subid appid={appid} -> subid={pid} status=ok (appdetails, ms={(time.monotonic() - t0) * 1000:.0f})")
                        return int(pid), "ok"
        # No free package: when the HTML said nothing clearer, the JSON price or release
        # state still names the reason (the store page may have been unreachable above).
        prev = _NO_SUB_DETAILS.get(int(appid))
        if prev is None or prev[1] == NO_FREE_SUB_TEXT:
            po = app_data.get("price_overview") or {}
            if po.get("final") and int(po.get("final") or 0) > 0 and int(po.get("discount_percent") or 0) < 100:
                pct = int(po.get("discount_percent") or 0)
                _remember_no_sub(appid, SKIP_CAT_PAID,
                                 paid_text(str(po.get("final_formatted") or f"{int(po['final']) / 100:.2f}"),
                                           f"-{pct} %" if pct else ""))
            elif (app_data.get("release_date") or {}).get("coming_soon"):
                _remember_no_sub(appid, SKIP_CAT_NO_FREE_SUB, "not released yet (coming soon) – no free SubID to add yet")
    except urllib.error.HTTPError as exc:
        dlog_debug("free", f"resolve_free_subid appdetails appid={appid} HTTP {exc.code}")
        if exc.code == 429:
            return None, CLAIM_RATE_LIMITED
    except ValueError as exc:
        dlog_debug("free", f"resolve_free_subid appdetails appid={appid} error: {exc}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        # Losing the line here must not bury the package as "no free SubID".
        dlog_debug("free", f"resolve_free_subid appdetails appid={appid} network error: {exc}")
        return None, CLAIM_OFFLINE
    dlog_debug("free", f"resolve_free_subid appid={appid} -> no_free_sub (ms={(time.monotonic() - t0) * 1000:.0f})")
    return None, "no_free_sub"


# EPurchaseResultDetail values Steam returns from the free-license endpoints. Reading these
# numbers works in every Steam language, unlike matching the human-readable error text.
# The full table (all 84 codes with group + EN/DE message) lives in purchase_result.py.
FORBIDDEN_DETAIL = "HTTP 403 – Steam refuses this package for your account (region lock or retired package)"

_GROUP_STATUS = {
    purchase_result.GROUP_OWNED: CLAIM_OWNED,
    purchase_result.GROUP_RATE_LIMIT: CLAIM_RATE_LIMITED,
    purchase_result.GROUP_BASE_GAME: CLAIM_SKIPPED,
    purchase_result.GROUP_UNAVAILABLE: CLAIM_SKIPPED,
}


def _classify_result_detail(detail: Optional[int]) -> Optional[tuple[str, str]]:
    """Map a numeric purchase result detail to a claim status, or None if there is none."""
    if detail is None or detail == 0:
        return None
    res = purchase_result.lookup(detail)
    status = _GROUP_STATUS.get(res.group, CLAIM_ERROR) if res else CLAIM_ERROR
    return status, purchase_result.describe(detail)


def _extract_result_detail(obj: dict) -> Optional[int]:
    for key in ("purchaseresultdetail", "purchase_result_detail"):
        val = obj.get(key)
        if val is not None:
            try:
                return int(val)
            except (TypeError, ValueError):
                pass
    return None


# How Steam says that the base game is missing. "Basisprodukt" is its wording for Rytmik Player (31.12.2026).
_NEEDS_BASE_GAME = ("base game", "base product", "basisspiel", "basisprodukt", "requires ownership",
                    "benötigt das hauptspiel", "hauptspiel besitzen")


def _json_reason(text: str) -> str:
    """Steam's own sentence in a JSON answer: ``{"error": "…"}`` or just ``"…"``."""
    try:
        data = json.loads(text)
    except ValueError:
        return ""
    reason = data.get("error") if isinstance(data, dict) else data
    return reason.strip() if isinstance(reason, str) else ""


def _interpret_claim_response(body: str, http_code: int = 200, final_url: str = "") -> tuple[str, str]:
    """Classify Valve's response to ``addfreelicense``.

    Order: HTTP 429 and login redirects first, then Steam's numeric result detail (language
    independent), then HTTP status codes, and only as a last resort the (EN + DE) error text.
    HTTP 403 is reported as ``CLAIM_AUTH_ERROR`` with the detail ``"HTTP 403 …"``;
    :func:`claim_free_license` then checks the session: if it is still valid, Steam is refusing
    this one package (region lock / retired), not the login.
    """
    if http_code == 429:
        return CLAIM_RATE_LIMITED, "HTTP 429 (Steam rate limit)"
    if http_code == 401 or "/login" in final_url.lower():
        return CLAIM_AUTH_ERROR, f"HTTP {http_code} (login required)"

    trimmed = body.strip()
    if trimmed[:1] in ("{", "["):
        try:
            early = json.loads(trimmed)
        except ValueError:
            early = None
        first = early[0] if isinstance(early, list) and early and isinstance(early[0], dict) else early
        if isinstance(first, dict):
            mapped = _classify_result_detail(_extract_result_detail(first))
            if mapped is not None:
                return mapped
            if first.get("success") == 84:
                return CLAIM_RATE_LIMITED, "rate limited (success=84)"

    if http_code == 403:
        return CLAIM_AUTH_ERROR, "HTTP 403 (login required?)"
    if http_code >= 500 and not purchase_result.extract_page_error(trimmed) and not _json_reason(trimmed):
        return CLAIM_ERROR, f"HTTP {http_code} (Steam rejected – possible cooldown)"
    # A 5xx page that carries Steam's own sentence falls through: the user sees what the
    # website shows ("requires the base game …") instead of a bare status code.

    if trimmed:
        try:
            parsed = json.loads(trimmed)
        except ValueError:
            parsed = None
        if isinstance(parsed, str):
            parsed = {"error": parsed.strip()}
        if isinstance(parsed, list):
            # Steam's /freelicense/addfreelicense/<subid> returns `[]` on clean success!
            if not parsed:
                return CLAIM_OK, "added"
            first = parsed[0] if isinstance(parsed[0], dict) else {}
            detail = _extract_result_detail(first)
            if detail in (0, None):
                return CLAIM_OK, "added"
            return _classify_result_detail(detail) or (CLAIM_ERROR, f"result detail {detail}")
        if isinstance(parsed, dict):
            success = parsed.get("success")
            detail = _extract_result_detail(parsed)
            if success == 84:
                return CLAIM_RATE_LIMITED, purchase_result.describe(53)
            if detail not in (0, None):
                mapped = _classify_result_detail(detail)
                if mapped is not None:
                    return mapped
            if success in (1, True) and detail in (0, None):
                return CLAIM_OK, "added"
            if parsed.get("error"):
                err = str(parsed["error"])
                low_err = err.lower()
                shown = f"Steam: {err}"
                if any(k in low_err for k in ("too many", "rate", "limit", "try again later",
                                              "zu viele", "später erneut", "versuche es später",
                                              "problem adding", "problem beim hinzufügen")):
                    return CLAIM_RATE_LIMITED, f"{shown} (code 53)"
                if any(k in low_err for k in ("already", "bereits")):
                    return CLAIM_OWNED, f"{shown} (code 9)"
                if any(k in low_err for k in ("log in", "sign in", "session", "anmeld")):
                    return CLAIM_AUTH_ERROR, shown
                if any(k in low_err for k in _NEEDS_BASE_GAME):
                    return CLAIM_SKIPPED, f"{shown} (code 24)"
                return CLAIM_ERROR, shown
            if success is not None and success not in (1, True):
                return CLAIM_ERROR, f"Steam error (success={success}, detail={detail})"

    low = trimmed.lower()
    # Steam's own sentence from an HTML error page, in the account / ?l= language.
    page_err = purchase_result.extract_page_error(trimmed)

    def _shown(code: int, fallback: str = "") -> str:
        if page_err:
            return f"Steam: {page_err} (code {code})"
        return purchase_result.describe(code) if not fallback else fallback

    if any(k in low for k in ("too many", "rate limit", "try again later", "zu viele",
                              "später erneut", "versuchen sie es später", "versuche es später")):
        return CLAIM_RATE_LIMITED, _shown(53)
    if any(k in low for k in ("already own", "already in your steam library",
                              "bereits in ihrer steam-bibliothek", "besitzen dieses produkt bereits")):
        return CLAIM_OWNED, _shown(9)
    if any(k in low for k in ("please sign in", "must be logged in", "login_btn_signin", "bitte melden sie sich an")):
        return CLAIM_AUTH_ERROR, "session expired"
    if any(k in low for k in _NEEDS_BASE_GAME):
        return CLAIM_SKIPPED, _shown(24)
    if any(k in low for k in ("has been added to your account", "add_free_license_success",
                              "wurde ihrem account hinzugefügt", "ihrem steam-account hinzugefügt")):
        return CLAIM_OK, "added"
    if any(k in low for k in ("there was a problem adding this product", "es gab ein problem beim hinzufügen")):
        return CLAIM_ERROR, (f"Steam: {page_err}" if page_err
                             else "Steam rejected request (possible activation limit)")
    if page_err:
        return CLAIM_ERROR, f"Steam: {page_err}"
    if http_code == 200 and not trimmed:
        return CLAIM_OK, "added"
    return CLAIM_ERROR, f"unexpected HTTP {http_code}"


# Until v3.8.2 this stood for every refusal Steam did not explain; now only old notes still carry it.
LOGIN_REDIRECT_LIMIT_DETAIL = ("Steam sends the claim to its login page although the login is valid – "
                               "Steam refuses more activations for now (activation limit)")
LOGIN_REDIRECT_DETAIL = "Steam sends this package to its login page although the login is valid"


def claim_free_license(subid: int, session: SteamWebSession,
                       opener: Optional[Callable[..., object]] = None) -> tuple[str, str]:
    """Claim one free package ``subid`` using the CookieJar-backed Steam web session."""
    t0 = time.monotonic()
    status, detail = _claim_free_license_once(subid, session, opener=opener)
    if status == CLAIM_AUTH_ERROR and opener is None and session.is_configured:
        # Verify whether Steam merely rotated sessionid or had a transient redirect before declaring expiry
        dlog_debug("free", f"claim_free_license subid={subid} got auth_error ({detail}); re-verifying session before giving up")
        ok_sess, _info = verify_session(session)
        if ok_sess:
            if detail.startswith("HTTP 403"):
                # The login is fine, so the 403 is about this one package (region lock / retired).
                # Treating it as "logged out" caused an endless re-login loop in v0.5.6.
                status, detail = CLAIM_SKIPPED, FORBIDDEN_DETAIL
            else:
                status, detail = _claim_free_license_once(subid, session, opener=None)
                if status == CLAIM_AUTH_ERROR and detail.startswith("HTTP 403"):
                    status, detail = CLAIM_SKIPPED, FORBIDDEN_DETAIL
                elif status == CLAIM_AUTH_ERROR:
                    # Logged in (verified twice), so neither the login nor proof of the activation limit:
                    # an ordinary refusal. Other packages decide whether it is the limit (run_deep_sanity_probe).
                    status, detail = CLAIM_ERROR, LOGIN_REDIRECT_DETAIL
    dlog_debug("free", f"claim_free_license subid={subid} -> status={status} detail={detail!r} ms={(time.monotonic() - t0) * 1000:.0f}")
    return status, detail


def _log_unexplained(subid: int, http_code: int, body: str) -> None:
    """Keep the start of an answer we could not read, so the log shows what Steam really said."""
    text = " ".join(re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", body, flags=re.S | re.I).split())
    text = re.sub(r"[A-Za-z0-9%_.\-|]{24,}", "…", text)        # never a session id or token
    dlog_debug("free", f"claim subid={subid} unexplained answer HTTP {http_code}: {text[:200]!r}")


def _claim_free_license_once(subid: int, session: SteamWebSession,
                             opener: Optional[Callable[..., object]] = None) -> tuple[str, str]:
    """Single attempt to claim one free package ``subid``."""
    if not session.is_configured:
        return CLAIM_AUTH_ERROR, "sessionid / steamLoginSecure missing"

    fetch = session.open if opener is None else opener
    sid = session.current_sessionid()
    headers = {
        "User-Agent": USER_AGENT,
        "Referer": "https://store.steampowered.com/account/licenses/",
        "Origin": "https://store.steampowered.com",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    }

    # Primary endpoint used by Steam's main.js AddFreeLicense()
    body_bytes = urllib.parse.urlencode({"ajax": "true", "sessionid": sid}).encode("utf-8")
    req = urllib.request.Request(ADD_FREE_LICENSE_URL.format(subid=subid) + f"?l={purchase_result.steam_language_param()}", data=body_bytes, headers=headers, method="POST")
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            text = resp.read().decode("utf-8", errors="replace")
            status, detail = _interpret_claim_response(
                text, getattr(resp, "status", 200), str(getattr(resp, "geturl", lambda: "")())
            )
            if status in (CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_AUTH_ERROR, CLAIM_SKIPPED):
                return status, detail
            primary_err = detail
            _log_unexplained(subid, getattr(resp, "status", 200), text)
    except urllib.error.HTTPError as exc:
        err_body = ""
        try:
            err_body = exc.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        st, det = _interpret_claim_response(err_body, exc.code)
        if st in (CLAIM_RATE_LIMITED, CLAIM_AUTH_ERROR, CLAIM_OWNED, CLAIM_SKIPPED):
            return st, det
        # A bare HTTP 500 from the AJAX endpoint says nothing. The website's own form
        # (/checkout/addfreelicense) renders Steam's sentence, so ask that once for the reason.
        primary_err = det
        _log_unexplained(subid, exc.code, err_body)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return CLAIM_OFFLINE, f"network error: {exc}"

    if primary_err.startswith("Steam:"):
        return CLAIM_ERROR, primary_err         # Steam gave its reason: nothing to ask a second time

    # Fallback endpoint (/checkout/addfreelicense). Steam forwards it to checkout.steampowered.com, where
    # our store login does not count, so it can end on a login page. That says nothing about the login or
    # the activation limit: keep the first answer (until v3.8.2 it was thrown away here).
    fb_bytes = urllib.parse.urlencode({
        "action": "add_to_cart",
        "sessionid": sid,
        "subid": str(subid),
    }).encode("utf-8")
    req2 = urllib.request.Request(CHECKOUT_FREE_LICENSE_URL + f"?l={purchase_result.steam_language_param()}", data=fb_bytes, headers=headers, method="POST")
    try:
        with fetch(req2, timeout=20) as resp2:  # type: ignore[operator]
            text2 = resp2.read().decode("utf-8", errors="replace")
            st2, det2 = _interpret_claim_response(
                text2, getattr(resp2, "status", 200), str(getattr(resp2, "geturl", lambda: "")())
            )
            if st2 == CLAIM_AUTH_ERROR or (st2 == CLAIM_ERROR and not det2.startswith("Steam:")):
                return CLAIM_ERROR, primary_err
            return st2, det2
    except urllib.error.HTTPError as exc:
        err_body2 = ""
        try:
            err_body2 = exc.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        st2, det2 = _interpret_claim_response(err_body2, exc.code)
        if st2 == CLAIM_AUTH_ERROR or (st2 == CLAIM_ERROR and not det2.startswith("Steam:")):
            return CLAIM_ERROR, primary_err  # neither endpoint gave a reason – keep the first answer
        return st2, det2
    except (urllib.error.URLError, TimeoutError, OSError):
        return CLAIM_ERROR, primary_err         # Steam did answer the first time


# -- playtests (v1.5.1) -------------------------------------------------------

PLAYTEST_GRANTED = "granted"
PLAYTEST_REQUESTED = "requested"
PLAYTEST_GRANTED_TEXT = "playtest joined – it is in your library"
PLAYTEST_REQUESTED_TEXT = "access requested – the developer lets players in"
PLAYTEST_DONE_TEXT = "already joined or requested on the store page"
PLAYTEST_CLOSED_TEXT = "no open playtest right now – looked at again in a week"
PLAYTEST_REQUEST_ONLY_TEXT = ("closed playtest – only a request is possible; switch on "
                              "\"also request access\" in the fine filter to send it")


def join_playtest(appid: int, session: SteamWebSession, *, request_access: bool = False,
                  opener: Optional[Callable[..., object]] = None) -> tuple[str, str, str]:
    """Join the playtest of base game ``appid`` the way the button on its store page does.

    Returns ``(status, detail, state)``; ``state`` is ``"granted"``, ``"requested"`` or ``""``.
    """
    if not session.is_configured:
        return CLAIM_AUTH_ERROR, "sessionid / steamLoginSecure missing", ""
    fetch = session.open if opener is None else opener
    page_url = STORE_APP_URL.format(appid=appid)
    try:
        req = urllib.request.Request(page_url, headers={"User-Agent": USER_AGENT,
                                                        "Referer": "https://store.steampowered.com/"})
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            final_url = str(getattr(resp, "geturl", lambda: "")())
            page = resp.read().decode("utf-8", errors="replace")
        if "/login" in final_url.lower() or ("account_pulldown" not in page and "login_btn_signin" in page.lower()):
            return CLAIM_AUTH_ERROR, "session expired / invalid", ""
        offer = free_filter.playtest_state(page)
        if offer == free_filter.PLAYTEST_DONE:
            return CLAIM_OWNED, PLAYTEST_DONE_TEXT, PLAYTEST_REQUESTED
        if offer == free_filter.PLAYTEST_NONE:
            return CLAIM_SKIPPED, PLAYTEST_CLOSED_TEXT, ""
        if offer == free_filter.PLAYTEST_REQUEST and not request_access:
            return CLAIM_SKIPPED, PLAYTEST_REQUEST_ONLY_TEXT, ""
        body = urllib.parse.urlencode({"sessionid": session.current_sessionid()}).encode("utf-8")
        req = urllib.request.Request(
            free_filter.PLAYTEST_URL.format(appid=appid), data=body, method="POST",
            headers={"User-Agent": USER_AGENT, "Referer": page_url, "Origin": "https://store.steampowered.com",
                     "X-Requested-With": "XMLHttpRequest",
                     "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"})
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            if "/login" in str(getattr(resp, "geturl", lambda: "")()).lower():
                return CLAIM_AUTH_ERROR, "session expired / invalid", ""
            answer = json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        code = exc.code
        exc.close()
        if code == 429:
            return CLAIM_RATE_LIMITED, "HTTP 429 – Steam asks for a break", ""
        if code == 401:
            return CLAIM_AUTH_ERROR, "session expired / invalid", ""
        return CLAIM_ERROR, f"HTTP {code} for the playtest", ""
    except ValueError:
        return CLAIM_ERROR, "Steam's answer for the playtest was unreadable", ""
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as exc:
        return CLAIM_OFFLINE, f"network error: {exc}", ""
    if not isinstance(answer, dict) or answer.get("success", 1) not in (1, True):
        return CLAIM_ERROR, "Steam did not accept the playtest request", ""
    if answer.get("granted"):
        return CLAIM_OK, PLAYTEST_GRANTED_TEXT, PLAYTEST_GRANTED
    return CLAIM_OK, PLAYTEST_REQUESTED_TEXT, PLAYTEST_REQUESTED


# -- claimed history persistence ---------------------------------------------

@dataclass
class SkippedEntry:
    key: str
    name: str
    appid: Optional[int] = None
    subid: Optional[int] = None
    reason: str = ""
    category: str = SKIP_CAT_OTHER
    attempts: int = 1
    timestamp: float = 0.0

    @property
    def display_name(self) -> str:
        if self.name:
            return self.name
        if self.appid is not None:
            return f"App {self.appid}"
        if self.subid is not None:
            return f"Sub {self.subid}"
        return self.key


def _classify_skip_category(detail: str) -> str:
    code = purchase_result.code_from_detail(detail)
    res = purchase_result.lookup(code)
    if res is not None:
        if res.group == purchase_result.GROUP_BASE_GAME:
            return SKIP_CAT_BASE_GAME
        if res.group == purchase_result.GROUP_OWNED:
            return SKIP_CAT_OWNED
        if res.group == purchase_result.GROUP_UNAVAILABLE:
            return SKIP_CAT_REJECTED
    low = (detail or "").lower()
    if "costs money" in low or "kostet geld" in low:
        return SKIP_CAT_PAID
    if "code 24" in low or any(k in low for k in _NEEDS_BASE_GAME):
        return SKIP_CAT_BASE_GAME
    if "no free subid" in low or "no_free_sub" in low:
        return SKIP_CAT_NO_FREE_SUB
    if "http 403" in low or "not available for this account" in low:
        return SKIP_CAT_REJECTED
    if "already" in low or "code 9" in low or "owned" in low or "bereits" in low:
        return SKIP_CAT_OWNED
    return SKIP_CAT_OTHER


@dataclass
class ClaimedHistory:
    subids: set[int] = field(default_factory=set)
    appids: set[int] = field(default_factory=set)
    skipped: dict[str, SkippedEntry] = field(default_factory=dict)
    fail_counts: dict[str, int] = field(default_factory=dict)
    # Unix times of recent successful activations (kept through
    # claimed_free.json) – the basis for Steam's rolling activation window.
    activations: list[float] = field(default_factory=list)
    # v1.5.1: playtests joined ("granted") or asked for ("requested"), by base game AppID
    playtests: dict[int, tuple[str, float]] = field(default_factory=dict)
    # v3.8.3: random packages already drawn to check for the limit, oldest first. Kept over pauses and
    # restarts, so that every check draws others and never goes round in the same few packages.
    drawn: list[str] = field(default_factory=list)

    def draw(self, provider: Callable[[set[str]], Optional[FreeItem]], exclude: set[str]) -> Optional[FreeItem]:
        """A random package that was not drawn before; once all had their turn, it starts over."""
        item = provider(exclude | set(self.drawn))
        if item is None and self.drawn:
            self.drawn.clear()
            item = provider(exclude)
        if item is not None:
            self.drawn = [k for k in self.drawn if k != item.key][-(RANDOM_CHECKS_REMEMBERED - 1):] + [item.key]
        return item

    def record_playtest(self, item: FreeItem, state: str, now: Optional[float] = None) -> None:
        """Playtests are no licence activation: they never count towards Steam's limit."""
        if item.playtest_of is None:
            return
        self.playtests[item.playtest_of] = (state, time.time() if now is None else float(now))
        self.fail_counts.pop(item.key, None)
        self.skipped.pop(item.key, None)

    def record_success(self, item: FreeItem, now: Optional[float] = None) -> None:
        if item.subid is not None:
            self.subids.add(item.subid)
        if item.appid is not None:
            self.appids.add(item.appid)
        self.fail_counts.pop(item.key, None)
        self.skipped.pop(item.key, None)
        self.activations.append(time.time() if now is None else float(now))
        play_history.note_free(item.subid if item.subid is not None else item.key)
        self.prune_activations(now=now)

    # -- rolling activation window ------------------------------------------
    def prune_activations(self, window_minutes: float = 24 * 60, now: Optional[float] = None) -> None:
        """Forget activations older than ``window_minutes`` (default: keep one day)."""
        cutoff = (time.time() if now is None else now) - max(window_minutes, 24 * 60) * 60.0
        self.activations = sorted(t for t in self.activations if t >= cutoff)

    def window_count(self, window_minutes: float, now: Optional[float] = None) -> int:
        """Activations inside the last ``window_minutes``."""
        cutoff = (time.time() if now is None else now) - window_minutes * 60.0
        return sum(1 for t in self.activations if t > cutoff)

    def window_resume_at(self, limit: int, window_minutes: float, now: Optional[float] = None) -> float:
        """Unix time when the window has room again (``now`` when there is room already)."""
        now = time.time() if now is None else now
        cutoff = now - window_minutes * 60.0
        inside = sorted(t for t in self.activations if t > cutoff)
        if len(inside) < max(1, limit):
            return now
        # The oldest activations must age out until only limit-1 remain.
        return inside[len(inside) - max(1, limit)] + window_minutes * 60.0

    def fill_window(self, limit: int, window_minutes: float, now: Optional[float] = None) -> None:
        """Steam said "rate limited" although we counted fewer: assume the window is full now."""
        now = time.time() if now is None else now
        missing = max(0, limit - self.window_count(window_minutes, now))
        self.activations.extend([now] * missing)
        self.activations.sort()

    def record_skipped(
        self,
        item: FreeItem,
        reason: str,
        *,
        category: Optional[str] = None,
        attempts: int = 1,
    ) -> SkippedEntry:
        if item.subid is not None:
            self.subids.add(item.subid)
        if item.appid is not None:
            self.appids.add(item.appid)
        self.fail_counts.pop(item.key, None)
        cat = category or _classify_skip_category(reason)
        entry = SkippedEntry(
            key=item.key,
            name=item.display_name,
            appid=item.appid,
            subid=item.subid,
            reason=reason,
            category=cat,
            attempts=max(1, int(attempts)),
            timestamp=time.time(),
        )
        self.skipped[item.key] = entry
        return entry

    def unskip(self, key: str) -> Optional[SkippedEntry]:
        """Remove a skipped item so the claimer can retry it on the next run."""
        entry = self.skipped.pop(key, None)
        self.fail_counts.pop(key, None)
        if entry is not None:
            if entry.subid is not None:
                self.subids.discard(entry.subid)
            if entry.appid is not None:
                self.appids.discard(entry.appid)
        return entry

    def unskip_category(self, category: str) -> int:
        keys = [k for k, e in self.skipped.items() if e.category == category]
        for k in keys:
            self.unskip(k)
        return len(keys)

    def revivable_keys(self, owned_apps: set[int], now: Optional[float] = None,
                       request_access: bool = False) -> list[str]:
        """Skips that no longer hold and should go back to "Open".

        * "needs the base game X (AppID N)" once the account owns N (bought it, or added the
          free base game in the Steam client).
        * "costs money" after a week – a later -100 % giveaway can make the game free.
        * "this playtest is closed" after a week – it may take players again.
        * "only a request is possible" at once when requests are allowed now (``request_access``).
        """
        stamp = time.time() if now is None else now
        keys: list[str] = []
        for key, entry in self.skipped.items():
            if entry.category == SKIP_CAT_BASE_GAME:
                m = _BASE_APPID_IN_REASON.search(entry.reason or "")
                if m and int(m.group(1)) in owned_apps:
                    keys.append(key)
            elif entry.category == SKIP_CAT_PAID and stamp - entry.timestamp > PAID_SKIP_RECHECK_SECONDS:
                keys.append(key)
            elif (key.startswith("pt:") and entry.category == SKIP_CAT_NO_FREE_SUB
                  and (stamp - entry.timestamp > PAID_SKIP_RECHECK_SECONDS
                       or (request_access and entry.reason.lower().startswith(
                           ("closed playtest", "geschlossener playtest"))))):   # the Flutter program (until v2.2.8) saved it in German
                keys.append(key)   # playtests open and close all the time
        return keys

    def revive_skips(self, owned_apps: set[int], now: Optional[float] = None,
                     request_access: bool = False) -> list[str]:
        """Unskip what :meth:`revivable_keys` finds; returns the keys."""
        keys = self.revivable_keys(owned_apps, now, request_access)
        for k in keys:
            self.unskip(k)
        return keys


def load_claimed(path: Path) -> ClaimedHistory:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ClaimedHistory()
    if not isinstance(raw, dict):
        return ClaimedHistory()
    subs = {int(x) for x in raw.get("subids", []) if str(x).isdigit()}
    apps = {int(x) for x in raw.get("appids", []) if str(x).isdigit()}
    skipped: dict[str, SkippedEntry] = {}
    raw_skipped = raw.get("skipped")
    if isinstance(raw_skipped, dict):
        for k, v in raw_skipped.items():
            if not isinstance(v, dict):
                continue
            key_s = str(k)
            aid = v.get("appid")
            sid = v.get("subid")
            skipped[key_s] = SkippedEntry(
                key=key_s,
                name=str(v.get("name") or ""),
                appid=int(aid) if str(aid or "").isdigit() else None,
                subid=int(sid) if str(sid or "").isdigit() else None,
                reason=str(v.get("reason") or ""),
                category=str(v.get("category") or SKIP_CAT_OTHER),
                attempts=max(1, int(v.get("attempts") or 1)),
                timestamp=float(v.get("timestamp") or 0.0),
            )
    fail_counts: dict[str, int] = {}
    raw_fails = raw.get("fail_counts")
    if isinstance(raw_fails, dict):
        for k, v in raw_fails.items():
            try:
                cnt = int(v)
                if cnt > 0:
                    fail_counts[str(k)] = cnt
            except (TypeError, ValueError):
                pass
    activations: list[float] = []
    raw_acts = raw.get("activations")
    if isinstance(raw_acts, list):
        for v in raw_acts:
            try:
                activations.append(float(v))
            except (TypeError, ValueError):
                pass
    playtests: dict[int, tuple[str, float]] = {}
    raw_pt = raw.get("playtests")
    if isinstance(raw_pt, dict):
        for k, v in raw_pt.items():
            try:
                playtests[int(k)] = (PLAYTEST_GRANTED if v.get("state") == PLAYTEST_GRANTED else PLAYTEST_REQUESTED,
                                     float(v.get("time") or 0.0))
            except (TypeError, ValueError, AttributeError):
                pass
    drawn = raw.get("drawn")
    history = ClaimedHistory(subids=subs, appids=apps, skipped=skipped, fail_counts=fail_counts,
                             activations=sorted(activations), playtests=playtests,
                             drawn=[k for k in drawn if isinstance(k, str)] if isinstance(drawn, list) else [])
    history.prune_activations()
    return history


def save_claimed(history: ClaimedHistory, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    skipped_out = {
        k: {
            "name": e.name,
            "appid": e.appid,
            "subid": e.subid,
            "reason": e.reason,
            "category": e.category,
            "attempts": e.attempts,
            "timestamp": e.timestamp,
        }
        for k, e in history.skipped.items()
    }
    fails_out = {k: int(v) for k, v in history.fail_counts.items() if int(v) > 0}
    payload = {
        "subids": sorted(history.subids),
        "appids": sorted(history.appids),
        "skipped": skipped_out,
        "fail_counts": fails_out,
        "activations": [round(t, 3) for t in sorted(history.activations)],
        "playtests": {str(k): {"state": st, "time": round(ts, 3)} for k, (st, ts) in sorted(history.playtests.items())},
        "drawn": history.drawn,
    }
    safe_store.atomic_write_json(path, payload)


# -- batch claim engine (rate-limit aware, transparent per-item status) ------

_RETRY = object()  # attempt_one(): "try the same package again"


@dataclass
class BatchClaimStats:
    claimed: int = 0
    already_owned: int = 0
    skipped: int = 0
    errors: int = 0
    rate_limited: bool = False
    rate_limit_reason: str = ""
    auth_error: bool = False
    exhausted: bool = False
    next_store_offset: int = 0
    total_store_matches: int = 0
    claimed_items: list[FreeItem] = field(default_factory=list)
    rejected_items: list[FreeItem] = field(default_factory=list)
    # Set when our own rolling-window count says Steam's limit is reached (no request sent).
    window_full: bool = False
    resume_at: float = 0.0  # Unix time of the next free slot (0 = unknown)
    # Internet outages ridden out during this batch (none of them counts as an item error).
    offline_waits: int = 0
    offline_seconds: float = 0.0


def base_not_added_reason(reason: str, why: str) -> str:
    """Skip reason for a DLC whose free base game could not be added first."""
    if "subid" in why.lower():
        return (f"{reason}; the base game is free, but Steam only adds it in the Steam client "
                f"(right-click → Add base game in Steam) – the DLC comes back by itself once you have it")
    return f"{reason}; the free base game could not be added first ({why})"


def claim_free_batch(
    flt: FreeSearchFilter,
    session: SteamWebSession,
    owned_appids: set[int],
    owned_subids: set[int],
    history: ClaimedHistory,
    *,
    imported_subids: Optional[list[int]] = None,
    preloaded_items: Optional[list[FreeItem]] = None,
    item_provider: Optional[Callable[[set[str]], Optional[FreeItem]]] = None,
    deep_probe_provider: Optional[Callable[[set[str]], Optional[FreeItem]]] = None,
    random_checks: int = RANDOM_CHECKS,
    use_store_search: bool = True,
    batch_size: int = DEFAULT_BATCH_SIZE,
    request_delay: float = DEFAULT_REQUEST_DELAY,
    max_item_rejections: int = DEFAULT_MAX_ITEM_REJECTIONS,
    start_offset: int = 0,
    stop_event: Optional[threading.Event] = None,
    log: Callable[[str], None] = lambda _m: None,
    on_progress: Optional[Callable[[BatchClaimStats, str], None]] = None,
    on_item_event: Optional[Callable[[FreeItem, str, str], None]] = None,
    save_history: Optional[Callable[[ClaimedHistory], None]] = None,
    search_fn: Callable[[FreeSearchFilter, int, int], tuple[int, list[FreeItem]]] = search_free_store_page,
    resolve_fn: Callable[[int, SteamWebSession], tuple[Optional[int], str]] = resolve_free_subid,
    claim_fn: Callable[[int, SteamWebSession], tuple[str, str]] = claim_free_license,
    window_limit: int = 0,
    window_minutes: float = STEAM_FREE_WINDOW_MINUTES,
    clock: Callable[[], float] = time.time,
    precheck: Optional[Callable[[FreeItem], Optional[tuple[str, str, bool]]]] = None,
    postcheck: Optional[Callable[[FreeItem], Optional[tuple[str, str, bool]]]] = None,
    connectivity_fn: Callable[[], bool] = internet_available,
    on_offline: Optional[Callable[[bool, float], None]] = None,
    offline_first_interval: float = OFFLINE_POLL_FIRST,
    offline_max_interval: float = OFFLINE_POLL_MAX,
    playtest_fn: Optional[Callable[[int, SteamWebSession], tuple[str, str, str]]] = None,
    pause_gate: Optional[Callable[[], None]] = None,
) -> BatchClaimStats:
    """Claim free packages with full per-item status, cooldown detection & auto-skip.

    * ``batch_size <= 0`` runs continuously without an artificial batch cap until
      Valve's activation-limit cooldown triggers or the catalog is exhausted.
    * ``item_provider(attempted_keys)`` lets the claimer dynamically pull the highest-ranked
      unowned candidate from a live-streaming catalog on every step.
    * ``max_item_rejections`` (>0, default 3): automatically skips a single unclaimable /
      region-locked package after N **confirmed non-cooldown** rejections (only counted when
      a subsequent claim in the same pass succeeds, so real activation-limit cooldowns never falsely skip
      valid games!).
    * ``window_limit`` (>0) keeps at most that many activations inside a rolling
      ``window_minutes`` window (timestamps persisted in ``history.activations``), so the
      claimer pauses *before* Steam starts rejecting instead of guessing afterwards.
    * ``precheck(item)`` returns ``(category, reason, persist)`` for packages Steam would refuse
      anyway (base game missing, no store page, user filter); they are skipped without a claim.
    * ``postcheck(item)`` (same answer shape) runs when Steam refuses a claim with a generic
      error such as HTTP 500. Steam gives no reason then; if the store says the base game is
      missing (DLC, soundtrack, community mod) the package is skipped for good instead of
      being retried as a "possible cooldown" and never counts towards the cooldown guess.
    * A request that never reaches Steam (``CLAIM_OFFLINE``) is checked with ``connectivity_fn``:
      if the internet is down the claimer waits (``on_offline(True, seconds)`` once per second,
      ``on_offline(False, seconds)`` when it is back) and retries the *same* package. Outages
      never count as errors, never trigger the cooldown guess and never skip a package.
    * ``pause_gate()`` is called before every package and may block (v1.5.1: you are playing).
    * Playtests go through ``playtest_fn``: no licence, so no activation limit and no SubID.
    """
    stats = BatchClaimStats(next_store_offset=max(0, start_offset))
    stop = stop_event or threading.Event()
    limit: Optional[int] = None if int(batch_size) <= 0 else min(int(batch_size), STEAM_FREE_HOURLY_LIMIT)
    max_rej = max(0, int(max_item_rejections))
    checks = int(random_checks) if int(random_checks) > 0 else RANDOM_QUICK_CHECKS
    consecutive_errors = 0
    error_streak_items: list[tuple[FreeItem, str]] = []
    retry_queue: list[FreeItem] = []
    rejected_keys: set[str] = set()
    # Own activation counter vs. Steam: [True] once Steam accepted a package although the
    # counter said "full" (then Steam alone decides), [True] once Steam itself said "limit".
    counter_overruled = [False]
    counter_probe_spent = [False]
    checks_refused = [0]        # random packages refused in the last check

    def limit_reached() -> bool:
        return limit is not None and stats.claimed >= limit

    base_tried: set[int] = set()

    def claim_base_first(item: FreeItem, base: FreeItem) -> object:
        """A DLC needs a base game that is free itself: add the base game first.

        Returns ``"owned"`` (base game is there now – go on with the DLC), ``False`` (stop:
        cooldown, limit, session) or a reason text why the base game could not be added.
        """
        if base.appid is None:
            return "no AppID"
        if base.appid in owned_appids:
            return "owned"
        prev = history.skipped.get(base.key)
        if prev is not None and prev.category == SKIP_CAT_OWNED:
            owned_appids.add(base.appid)
            return "owned"
        if prev is not None:
            return prev.reason  # tried before (e.g. no free SubID) – do not ask Steam again
        if base.appid in base_tried:
            return "could not be added"
        base_tried.add(base.appid)
        emit(item, CLAIM_CHECKING, f"adding the free base game {base.display_name} first …")
        log(f"Free Packages: 🧩 {item.display_name} needs {base.display_name} – the base game is free, adding it first …")
        res = handle_one(base)
        prev = history.skipped.get(base.key)
        if base.appid in owned_appids or (prev is not None and prev.category == SKIP_CAT_OWNED) or (
                base.subid is not None and base.subid in owned_subids):
            owned_appids.add(base.appid)
            return "owned"
        if res is False:
            return False
        return prev.reason if prev is not None else "could not be added"

    def skipped_by_precheck(item: FreeItem) -> object:
        """True = skipped, False = go on and claim, ``"stop"`` = the run has to stop."""
        if precheck is None:
            return False
        try:
            verdict = precheck(item)
        except Exception as exc:  # a pre-check must never break claiming
            dlog_debug("free", f"precheck failed for {item.display_name}: {exc}")
            return False
        if verdict is None:
            return False
        category, reason, keep = verdict[0], verdict[1], verdict[2]
        if len(verdict) > 3 and isinstance(verdict[3], FreeItem):
            got = claim_base_first(item, verdict[3])
            if got == "owned":
                log(f"Free Packages: 🧩 base game ready – now adding {item.display_name}")
                return False
            if got is False:
                record_rejected(item)
                emit(item, "waiting", "")
                return "stop"
            reason = base_not_added_reason(reason, str(got))
        stats.skipped += 1
        if keep:
            history.record_skipped(item, reason, category=category)
            persist()
        emit(item, CLAIM_SKIPPED, reason)
        log(f"Free Packages: ⏭ {item.display_name} – {reason}")
        return True

    def explained_by_postcheck(item: FreeItem, detail: str) -> object:
        """After a reason-less refusal (HTTP 500 …): is a missing base game the real cause?

        True = explained and skipped, False = a normal error, ``_RETRY`` = the free base game
        was added just now, try the DLC again, ``"stop"`` = the run has to stop.
        """
        if postcheck is None:
            return False
        try:
            verdict = postcheck(item)
        except Exception as exc:  # never break claiming
            dlog_debug("free", f"postcheck failed for {item.display_name}: {exc}")
            return False
        if verdict is None:
            return False
        category, reason, keep = verdict[0], verdict[1], verdict[2]
        if len(verdict) > 3 and isinstance(verdict[3], FreeItem):
            got = claim_base_first(item, verdict[3])
            if got == "owned":
                unrecord_rejected(item)
                log(f"Free Packages: 🧩 base game ready – trying {item.display_name} again")
                return _RETRY
            if got is False:
                record_rejected(item)
                emit(item, "waiting", "")
                return "stop"
            reason = base_not_added_reason(reason, str(got))
        unrecord_rejected(item)
        stats.skipped += 1
        if keep:
            history.record_skipped(item, reason, category=category)
            persist()
        emit(item, CLAIM_SKIPPED, reason)
        log(f"Free Packages: ⏭ {item.display_name} – {reason} (Steam: {detail})")
        return True

    def record_rejected(item: FreeItem) -> None:
        if item.key not in rejected_keys:
            rejected_keys.add(item.key)
            stats.rejected_items.append(item)

    def unrecord_rejected(item: FreeItem) -> None:
        if item.key in rejected_keys:
            rejected_keys.discard(item.key)
            stats.rejected_items[:] = [it for it in stats.rejected_items if it.key != item.key]

    def confirm_streak_non_cooldown(checked: bool = False) -> None:
        """Called when a subsequent ``CLAIM_OK`` proves Steam is NOT in cooldown.

        ``checked``: a random package went through right after the refusal. Then it is this package, not
        the limit, and it is dropped at once.
        """
        if not error_streak_items or max_rej <= 0:
            return
        changed = False
        for prev_item, prev_detail in error_streak_items:
            cnt = history.fail_counts.get(prev_item.key, 0) + 1
            history.fail_counts[prev_item.key] = cnt
            changed = True
            if checked or cnt >= max_rej:
                reason = (f"rejected by Steam ({prev_detail}) – another package went through right after" if checked
                          else f"{cnt}× rejected by Steam ({prev_detail}) – likely region-locked or unavailable")
                history.record_skipped(prev_item, reason, category=SKIP_CAT_REJECTED, attempts=cnt)
                stats.skipped += 1
                unrecord_rejected(prev_item)
                retry_queue[:] = [q for q in retry_queue if q.key != prev_item.key]
                emit(prev_item, CLAIM_SKIPPED, reason)
                log(f"Free Packages: ⏭ skipped {prev_item.display_name} ({reason})")
            else:
                if all(q.key != prev_item.key for q in retry_queue):
                    retry_queue.append(prev_item)
                log(f"Free Packages: ⚠ {prev_item.display_name} individually rejected ({cnt}/{max_rej} – will retry)")
        if changed:
            persist()

    def run_deep_sanity_probe() -> str:
        """Steam refused a package: is it this one or the activation limit?

        Up to ``random_checks`` random packages from the whole list decide. One goes through: it was the
        package (``"not_cooldown"``). All refused: ``"cooldown"``. ``"untested"``: no other package is left.
        """
        if stop.is_set():
            return "cooldown"
        exclude = set(rejected_keys) | {it.key for it, _ in error_streak_items}
        error_verdicts = checks_refused[0] = 0
        for _ in range(checks + 8):  # more pulls than checks: owned ones and DLCs say nothing
            if stop.is_set():
                return "cooldown"
            cand = history.draw(deep_probe_provider, exclude)
            if cand is None:
                return "cooldown" if error_verdicts else "untested"
            exclude.add(cand.key)
            if cand.playtest_of is not None and cand.appid is None:
                continue   # a playtest says nothing about the activation limit
            persist()
            if skipped_by_precheck(cand):
                continue
            dlog_debug(
                "free",
                f"Random sanity probe #{error_verdicts + 1} testing candidate: {cand.display_name!r} "
                f"(appid={cand.appid}, subid={cand.subid})",
            )
            log(
                f"Free Packages: 🎲 is it this package or Steam's limit? Asking with a random one: "
                f"'{cand.display_name}' (#{error_verdicts + 1}/{checks}) …"
            )

            subid = cand.subid
            if subid is None and cand.appid is not None:
                resolved, rstatus = resolve_fn(cand.appid, session)
                if rstatus == CLAIM_AUTH_ERROR:
                    stats.auth_error = True
                    emit(cand, CLAIM_AUTH_ERROR, "session expired / invalid")
                    return "auth_error"
                if rstatus == CLAIM_RATE_LIMITED:
                    return "cooldown"
                if rstatus == CLAIM_OWNED:
                    stats.already_owned += 1
                    history.record_skipped(cand, "already in Steam library", category=SKIP_CAT_OWNED)
                    persist()
                    emit(cand, CLAIM_OWNED, "already in Steam library")
                    continue
                if rstatus == CLAIM_ERROR:
                    error_verdicts += 1
                    if error_verdicts >= checks:
                        return "cooldown"
                    continue
                if resolved is None:
                    stats.skipped += 1
                    why_cat, why = no_free_sub_detail(cand.appid)
                    history.record_skipped(cand, why, category=why_cat)
                    persist()
                    emit(cand, CLAIM_SKIPPED, why)
                    continue
                subid = resolved
                cand.subid = subid
                if flt.skip_owned and (subid in owned_subids or subid in history.subids):
                    stats.already_owned += 1
                    history.record_skipped(cand, f"SubID {subid} already owned", category=SKIP_CAT_OWNED)
                    persist()
                    emit(cand, CLAIM_OWNED, f"SubID {subid} already owned")
                    continue
            if subid is None:
                continue

            emit(cand, CLAIM_CLAIMING, f"Random probe: AddFreeLicense({subid}) …")
            p_status, p_detail = claim_fn(subid, session)
            if p_status == CLAIM_OK:
                confirm_streak_non_cooldown(checked=True)
                error_streak_items.clear()
                unrecord_rejected(cand)
                stats.claimed += 1
                stats.claimed_items.append(cand)
                history.record_success(cand)
                owned_subids.add(subid)
                if cand.appid is not None:
                    owned_appids.add(cand.appid)
                persist()
                emit(cand, CLAIM_OK, f"SubID {subid} added (not in cooldown)")
                counter = f"[{stats.claimed}/{limit}]" if limit is not None else f"[+{stats.claimed}]"
                log(f"Free Packages: ✔ + {cand.display_name} (SubID {subid}) {counter} (not in cooldown – continuing!)")
                notify(f"✔ + {cand.display_name}")
                return "not_cooldown"
            if p_status == CLAIM_AUTH_ERROR:
                stats.auth_error = True
                emit(cand, CLAIM_AUTH_ERROR, p_detail)
                return "auth_error"
            if p_status == CLAIM_RATE_LIMITED:
                emit(cand, "waiting", "")
                dlog_debug("free", f"Random sanity probe got explicit rate limit ({p_detail}) -> confirmed activation-limit cooldown")
                return "cooldown"
            if p_status == CLAIM_OWNED:
                stats.already_owned += 1
                history.record_skipped(cand, p_detail, category=SKIP_CAT_OWNED)
                owned_subids.add(subid)
                persist()
                emit(cand, CLAIM_OWNED, p_detail)
                continue
            if p_status == CLAIM_SKIPPED:
                stats.skipped += 1
                history.record_skipped(cand, p_detail)
                persist()
                emit(cand, CLAIM_SKIPPED, p_detail)
                continue
            if explained_by_postcheck(cand, p_detail) is not False:
                continue  # base game missing – not a cooldown sign
            # Generic CLAIM_ERROR (e.g. HTTP 500): restore cand immediately back to normal waiting rank
            # so it never stays stuck green/pinned at the top, and draw another one.
            emit(cand, "waiting", "")
            error_verdicts += 1
            checks_refused[0] = error_verdicts
            dlog_debug("free", f"Random sanity probe #{error_verdicts}/{checks} rejected ({p_status}: {p_detail})")
            if error_verdicts >= checks:
                dlog_debug("free", f"{checks} random packages rejected -> confirmed real activation-limit cooldown")
                return "cooldown"
            sleep_coop(request_delay)
        return "cooldown" if error_verdicts else "untested"

    def restore_rejected_to_front(queue_list: list[FreeItem]) -> None:
        if not stats.rejected_items:
            return
        prepend = list(stats.rejected_items)
        prepend_keys = {it.key for it in prepend}
        rest = [it for it in queue_list if it.key not in prepend_keys]
        queue_list[:] = prepend + rest

    def sleep_coop(seconds: float) -> None:
        if seconds <= 0:
            return
        deadline = time.monotonic() + seconds
        while not stop.is_set() and time.monotonic() < deadline:
            time.sleep(min(0.2, max(0.0, deadline - time.monotonic())))

    def persist() -> None:
        if save_history is not None:
            try:
                save_history(history)
            except OSError:
                pass

    def notify(current: str) -> None:
        if on_progress is not None:
            on_progress(stats, current)

    def emit(item: FreeItem, status: str, detail: str) -> None:
        dlog_debug("free", f"claim item={item.display_name!r} appid={item.appid} subid={item.subid} -> {status} ({detail})")
        if on_item_event is not None:
            on_item_event(item, status, detail)

    def wait_offline(item: FreeItem) -> bool:
        """Ride out an internet outage. True = back online (retry the item), False = stopped."""
        stats.offline_waits += 1
        emit(item, CLAIM_OFFLINE, "no internet – waiting for the connection …")
        if on_offline is None:
            log(f"Free Packages: 📡 No internet connection – waiting, {item.display_name} will be retried automatically.")
        notify("No internet connection – waiting …")
        secs = wait_for_internet(
            stop,
            connectivity_fn=connectivity_fn,
            on_tick=(lambda s_: on_offline(True, s_)) if on_offline is not None else None,
            first_interval=offline_first_interval,
            max_interval=offline_max_interval,
        )
        if secs < 0:
            return False
        stats.offline_seconds += secs
        if on_offline is not None:
            on_offline(False, secs)
        else:
            log(f"Free Packages: 📶 Internet is back after {secs / 60:.1f} min – continuing with {item.display_name}.")
        emit(item, "waiting", "")
        return True

    def handle_one(item: FreeItem) -> bool:
        blips = 0
        while True:
            if pause_gate is not None:
                pause_gate()
            if item.playtest_of is not None and item.appid is None:
                res = attempt_playtest(item, allow_offline=blips < 2)
            else:
                res = attempt_one(item, allow_offline=blips < 2)
            if res is not _RETRY:
                return bool(res)
            blips += 1

    def offline_verdict(item: FreeItem) -> object:
        """``_RETRY`` (wait/blip handled, try again), False (stopped) or None (internet fine -> real error)."""
        if not connectivity_fn():
            return _RETRY if wait_offline(item) else False
        return None

    def attempt_playtest(item: FreeItem, allow_offline: bool) -> object:
        if stop.is_set():
            return False
        base = int(item.playtest_of or 0)
        if flt.skip_owned and base in history.playtests:
            stats.already_owned += 1
            emit(item, CLAIM_OWNED, PLAYTEST_GRANTED_TEXT if history.playtests[base][0] == PLAYTEST_GRANTED
                 else PLAYTEST_REQUESTED_TEXT)
            return True
        if skipped_by_precheck(item):
            return True
        emit(item, CLAIM_CLAIMING, "joining the playtest …")
        notify(f"Playtest: {item.display_name} …")
        status, detail, state = (playtest_fn or join_playtest)(base, session)
        if status == CLAIM_OFFLINE:
            verdict = offline_verdict(item)
            if verdict is not None:
                return verdict
            if allow_offline:
                sleep_coop(min(3.0, max(1.0, request_delay)))
                return _RETRY
            status = CLAIM_ERROR
        if status == CLAIM_AUTH_ERROR:
            stats.auth_error = True
            emit(item, CLAIM_AUTH_ERROR, detail)
            log(f"Free Packages: ✖ Steam session invalid/expired ({detail}).")
            return False
        if status == CLAIM_RATE_LIMITED:
            stats.rate_limited = True
            stats.rate_limit_reason = detail
            record_rejected(item)
            emit(item, CLAIM_RATE_LIMITED, detail)
            log(f"Free Packages: ⏸ Steam Cooldown detected ({detail}) – switching to cooldown timer.")
            return False
        if status == CLAIM_OK:
            stats.claimed += 1
            stats.claimed_items.append(item)
            history.record_playtest(item, state)
            persist()
            emit(item, CLAIM_OK, detail)
            log(f"Free Packages: 🧪 + {item.display_name} – {detail}")
            notify(f"✔ + {item.display_name}")
            sleep_coop(request_delay)
            return True
        if status == CLAIM_OWNED:
            stats.already_owned += 1
            history.record_playtest(item, state or PLAYTEST_REQUESTED)
            persist()
            emit(item, CLAIM_OWNED, detail)
            return True
        if status == CLAIM_SKIPPED:
            stats.skipped += 1
            history.record_skipped(item, detail, category=SKIP_CAT_NO_FREE_SUB)
            persist()
            emit(item, CLAIM_SKIPPED, detail)
            log(f"Free Packages: skipped {item.display_name}: {detail}")
            sleep_coop(min(1.0, request_delay))
            return True
        # An error with a playtest says nothing about the activation limit: count it for this one only.
        stats.errors += 1
        count = history.fail_counts.get(item.key, 0) + 1
        history.fail_counts[item.key] = count
        if max_rej and count >= max_rej:
            stats.skipped += 1
            history.record_skipped(item, f"{count}× rejected by Steam ({detail})", category=SKIP_CAT_REJECTED,
                                   attempts=count)
            emit(item, CLAIM_SKIPPED, detail)
        else:
            emit(item, CLAIM_ERROR, detail)
        persist()
        log(f"Free Packages: ✖ {item.display_name}: {detail}")
        sleep_coop(request_delay)
        return True

    def attempt_one(item: FreeItem, allow_offline: bool) -> object:
        nonlocal consecutive_errors
        if stop.is_set():
            return False
        if flt.skip_owned:
            if item.subid is not None and (item.subid in owned_subids or item.subid in history.subids):
                stats.already_owned += 1
                emit(item, CLAIM_OWNED, "already in library / history")
                return True
            if item.appid is not None and (item.appid in owned_appids or item.appid in history.appids):
                stats.already_owned += 1
                emit(item, CLAIM_OWNED, "already in library / history")
                return True
        pre = skipped_by_precheck(item)
        if pre == "stop":
            return False
        if pre:
            sleep_coop(min(request_delay, 1.0))
            return True

        subid = item.subid
        if subid is None and item.appid is not None:
            emit(item, CLAIM_CHECKING, "resolving free SubID …")
            notify(f"Checking {item.display_name} …")
            resolved, rstatus = resolve_fn(item.appid, session)
            if rstatus == CLAIM_OFFLINE:
                verdict = offline_verdict(item)
                if verdict is not None:
                    return verdict
                if allow_offline:
                    # Internet is fine – a one-off hiccup. Try the same package again shortly.
                    sleep_coop(min(3.0, max(1.0, request_delay)))
                    return _RETRY
                rstatus = CLAIM_ERROR
            if rstatus == CLAIM_AUTH_ERROR:
                stats.auth_error = True
                emit(item, CLAIM_AUTH_ERROR, "session expired / invalid")
                log("Free Packages: Steam web session expired or invalid – please refresh sessionid / steamLoginSecure.")
                return False
            if rstatus == CLAIM_RATE_LIMITED:
                stats.rate_limited = True
                stats.rate_limit_reason = "HTTP 429 while reading store page"
                record_rejected(item)
                emit(item, CLAIM_RATE_LIMITED, stats.rate_limit_reason)
                log(f"Free Packages: Cooldown detected ({stats.rate_limit_reason}).")
                return False
            if rstatus == CLAIM_OWNED:
                stats.already_owned += 1
                history.record_skipped(item, "already in Steam library", category=SKIP_CAT_OWNED)
                persist()
                emit(item, CLAIM_OWNED, "already in Steam library")
                return True
            if rstatus == CLAIM_ERROR:
                stats.errors += 1
                record_rejected(item)
                emit(item, CLAIM_ERROR, "store page network error")
                log(f"Free Packages: store lookup failed for {item.display_name} (App {item.appid}) – will retry later.")
                sleep_coop(request_delay)
                return True
            if resolved is None:
                stats.skipped += 1
                why_cat, why = no_free_sub_detail(item.appid)
                history.record_skipped(item, why, category=why_cat)
                persist()
                emit(item, CLAIM_SKIPPED, why)
                log(f"Free Packages: skipped {item.display_name} (App {item.appid}) – {why}.")
                return True
            subid = resolved
            item.subid = subid
            if flt.skip_owned and (subid in owned_subids or subid in history.subids):
                stats.already_owned += 1
                history.record_skipped(item, f"SubID {subid} already owned", category=SKIP_CAT_OWNED)
                persist()
                emit(item, CLAIM_OWNED, f"SubID {subid} already owned")
                return True

        if subid is None:
            stats.skipped += 1
            history.record_skipped(item, "no SubID", category=SKIP_CAT_NO_FREE_SUB)
            persist()
            emit(item, CLAIM_SKIPPED, "no SubID")
            return True

        window_probe = False
        if window_limit > 0 and not counter_overruled[0]:
            now_ts = clock()
            used = history.window_count(window_minutes, now_ts)
            if used >= window_limit and not counter_probe_spent[0]:
                # Our own counter only guesses Steam's limit (manual adds, the other app and
                # Steam's own rules can make it run ahead). Steam has the final word: try this
                # one package. Accepted -> the counter was wrong; refused -> real cooldown.
                window_probe = True
                log(f"Free Packages: own counter says {used}/{window_limit} in {window_minutes:g} min – "
                    f"asking Steam with {item.display_name} before waiting.")
            elif used >= window_limit:
                stats.rate_limited = True
                stats.window_full = True
                stats.resume_at = history.window_resume_at(window_limit, window_minutes, now_ts)
                stats.rate_limit_reason = (
                    f"Steam limit reached: {used}/{window_limit} in {window_minutes:g} min"
                )
                record_rejected(item)
                emit(item, CLAIM_RATE_LIMITED, stats.rate_limit_reason)
                log(f"Free Packages: ⏸ {stats.rate_limit_reason} – waiting for the next free slot.")
                return False

        emit(item, CLAIM_CLAIMING, f"AddFreeLicense({subid}) …")
        notify(f"Adding {item.display_name} (SubID {subid}) …")
        status, detail = claim_fn(subid, session)

        if status == CLAIM_OFFLINE:
            verdict = offline_verdict(item)
            if verdict is not None:
                return verdict
            if allow_offline:
                sleep_coop(min(3.0, max(1.0, request_delay)))
                return _RETRY
            status = CLAIM_ERROR

        if status == CLAIM_OK:
            if window_probe:
                counter_overruled[0] = True
                log("Free Packages: Steam accepted it although our counter said the limit was reached – "
                    "trusting Steam until it reports the limit itself.")
            consecutive_errors = 0
            confirm_streak_non_cooldown()
            error_streak_items.clear()
            unrecord_rejected(item)
            stats.claimed += 1
            stats.claimed_items.append(item)
            history.record_success(item)
            owned_subids.add(subid)
            if item.appid is not None:
                owned_appids.add(item.appid)
            persist()
            emit(item, CLAIM_OK, f"SubID {subid} added")
            counter = f"[{stats.claimed}/{limit}]" if limit is not None else f"[+{stats.claimed}]"
            log(f"Free Packages: ✔ + {item.display_name} (SubID {subid}) {counter}")
            notify(f"✔ + {item.display_name}")
            sleep_coop(request_delay)
            return True

        if status == CLAIM_OWNED:
            consecutive_errors = 0
            error_streak_items.clear()
            unrecord_rejected(item)
            stats.already_owned += 1
            history.record_skipped(item, detail, category=SKIP_CAT_OWNED)
            owned_subids.add(subid)
            persist()
            emit(item, CLAIM_OWNED, detail)
            return True

        if status == CLAIM_RATE_LIMITED:
            counter_probe_spent[0] = True
            counter_overruled[0] = False
            stats.rate_limited = True
            stats.rate_limit_reason = detail
            if window_limit > 0:
                now_ts = clock()
                history.fill_window(window_limit, window_minutes, now_ts)
                stats.resume_at = history.window_resume_at(window_limit, window_minutes, now_ts)
                persist()
            record_rejected(item)
            for prev_it, _prev_det in error_streak_items:
                emit(prev_it, CLAIM_RATE_LIMITED, detail)
            emit(item, CLAIM_RATE_LIMITED, detail)
            log(f"Free Packages: ⏸ Steam Cooldown detected ({detail}) – switching to cooldown timer.")
            return False

        if status == CLAIM_AUTH_ERROR:
            stats.auth_error = True
            emit(item, CLAIM_AUTH_ERROR, detail)
            log(f"Free Packages: ✖ Steam session invalid/expired ({detail}).")
            return False

        if status == CLAIM_SKIPPED:
            consecutive_errors = 0
            error_streak_items.clear()
            unrecord_rejected(item)
            stats.skipped += 1
            history.record_skipped(item, detail)
            persist()
            emit(item, CLAIM_SKIPPED, detail)
            log(f"Free Packages: skipped {item.display_name} (SubID {subid}): {detail}")
            sleep_coop(min(0.5, request_delay))
            return True

        # CLAIM_ERROR (HTTP 500, generic Steam failure, network error): do NOT bury immediately!
        # First ask the store whether a missing base game explains it (Steam says no reason).
        post = explained_by_postcheck(item, detail)
        if post is _RETRY:
            return _RETRY
        if post == "stop":
            return False
        if post:
            sleep_coop(min(0.5, request_delay))
            return True
        stats.errors += 1
        consecutive_errors += 1
        record_rejected(item)
        error_streak_items.append((item, detail))
        emit(item, CLAIM_ERROR, detail)
        log(f"Free Packages: ✖ {item.display_name} (SubID {subid}): {detail}")
        if deep_probe_provider is not None or consecutive_errors >= CONSECUTIVE_ERRORS_FOR_COOLDOWN:
            verdict = run_deep_sanity_probe() if deep_probe_provider is not None else "cooldown"
            if verdict == "untested" and consecutive_errors < CONSECUTIVE_ERRORS_FOR_COOLDOWN:
                sleep_coop(request_delay)       # nothing else to ask with: go on as before
                return True
            if verdict == "not_cooldown":
                if window_probe:
                    counter_overruled[0] = True
                consecutive_errors = 0
                sleep_coop(request_delay)
                return True
            if verdict == "auth_error":
                log("Free Packages: ✖ Steam session invalid/expired during cooldown sanity check.")
                return False
            stats.rate_limited = True
            refusals = consecutive_errors + checks_refused[0]
            stats.rate_limit_reason = f"{refusals} consecutive Steam rejections ({detail}) – likely Steam's activation limit"
            for prev_it, _prev_det in error_streak_items:
                emit(prev_it, CLAIM_RATE_LIMITED, stats.rate_limit_reason)
            log(f"Free Packages: ⏸ {stats.rate_limit_reason}.")
            return False
        sleep_coop(request_delay)
        return True

    # 1. Process imported SubIDs first (e.g. pasted from SteamDB Free Packages)
    if imported_subids is not None:
        remaining_imports = False
        for sid in imported_subids:
            if stop.is_set():
                return stats
            if limit_reached():
                remaining_imports = True
                break
            if not handle_one(FreeItem(subid=sid, source="import")):
                return stats
        if not use_store_search and preloaded_items is None and item_provider is None:
            if not remaining_imports:
                stats.exhausted = True
            return stats
        if limit_reached():
            return stats

    # 2a. Dynamic live-catalog provider (always pulls current highest-ranked item while streaming!)
    if item_provider is not None:
        attempted: set[str] = set()
        while not stop.is_set():
            if limit_reached():
                return stats
            # Interleave at most 1 confirmed-single-fail retry between fresh working items
            # so a permanently broken / region-locked package is verified & auto-skipped quickly
            # without ever stacking retries into a false cooldown!
            if retry_queue and consecutive_errors == 0:
                retry_item = retry_queue.pop(0)
                if not handle_one(retry_item):
                    return stats
                continue
            item = item_provider(attempted)
            if item is None:
                stats.exhausted = True
                return stats
            attempted.add(item.key)
            if not handle_one(item):
                return stats
        return stats

    # 2b. Process preloaded ranked queue (e.g. sorted descending by achievement count)
    if preloaded_items is not None:
        remaining_preloaded = False
        while (preloaded_items or (retry_queue and consecutive_errors == 0)) and not stop.is_set():
            if limit_reached():
                remaining_preloaded = bool(preloaded_items)
                break
            if retry_queue and consecutive_errors == 0:
                retry_item = retry_queue.pop(0)
                if not handle_one(retry_item):
                    restore_rejected_to_front(preloaded_items)
                    return stats
                continue
            if not preloaded_items:
                break
            item = preloaded_items[0]
            ok = handle_one(item)
            if not ok:
                # Restore ALL cooldown/error-rejected items to the very front so none are left out!
                restore_rejected_to_front(preloaded_items)
                return stats
            preloaded_items.pop(0)
        # Also keep any earlier transient-error items at the front for the next cycle
        restore_rejected_to_front(preloaded_items)
        if not use_store_search:
            if not remaining_preloaded and not preloaded_items:
                stats.exhausted = True
            return stats
        if limit_reached():
            return stats

    # 3. Stream remaining pages from Valve's public Steam Store free search
    if not use_store_search or (not flt.selected_category1() and not flt.all_types_selected()):
        stats.exhausted = True
        return stats

    offset = stats.next_store_offset
    page_size = 100
    while not stop.is_set() and not limit_reached():
        try:
            total, page_items = search_fn(flt, offset, page_size)
        except FreePackagesError as exc:
            stats.errors += 1
            log(f"Free Packages: {exc}")
            return stats
        stats.total_store_matches = total
        if not page_items:
            stats.exhausted = True
            stats.next_store_offset = offset
            break
        for idx, item in enumerate(page_items):
            if stop.is_set() or limit_reached():
                stats.next_store_offset = offset + idx
                return stats
            if not handle_one(item):
                stats.next_store_offset = offset + idx
                return stats
        offset += len(page_items)
        stats.next_store_offset = offset
        if total > 0 and offset >= total:
            stats.exhausted = True
            break

    return stats


def probe_cooldown_ready(
    candidates: Iterable[FreeItem],
    session: SteamWebSession,
    owned_appids: set[int],
    owned_subids: set[int],
    history: ClaimedHistory,
    *,
    skip_owned: bool = True,
    max_skips: int = 5,
    log: Callable[[str], None] = lambda _m: None,
    on_item_event: Optional[Callable[[FreeItem, str, str], None]] = None,
    save_history: Optional[Callable[[ClaimedHistory], None]] = None,
    resolve_fn: Callable[[int, SteamWebSession], tuple[Optional[int], str]] = resolve_free_subid,
    claim_fn: Callable[[int, SteamWebSession], tuple[str, str]] = claim_free_license,
) -> tuple[str, Optional[FreeItem], str]:
    """Send at most one real ``AddFreeLicense`` probe during cooldown to detect early unlock.

    Because Steam enforces a rolling 60-minute window (50 free licenses/hour),
    slots added earlier in a browser or SteamDB may expire long before a full
    61-minute timer elapses.

    Returns ``(outcome, item, detail)`` where ``outcome`` is:
      * ``"ready_claimed"``  – cooldown ended early and ``item`` was claimed!
      * ``"still_cooldown"`` – Steam still rejected the probe (stay in cooldown).
      * ``"auth_error"``     – session expired/invalid.
      * ``"ready_retry"``    – only already-owned/ineligible items were encountered; restart scan.
      * ``"exhausted"``      – no pending candidates left to probe.
      * ``"offline"``        – Steam was not reachable at all (no internet); nothing recorded.
    """
    def persist() -> None:
        if save_history is not None:
            try:
                save_history(history)
            except OSError:
                pass

    def emit(item: FreeItem, status: str, detail: str) -> None:
        dlog_debug("free", f"cooldown_probe item={item.display_name!r} appid={item.appid} subid={item.subid} -> {status} ({detail})")
        if on_item_event is not None:
            on_item_event(item, status, detail)

    skips = 0
    for item in candidates:
        if skip_owned:
            if item.subid is not None and (item.subid in owned_subids or item.subid in history.subids):
                continue
            if item.appid is not None and (item.appid in owned_appids or item.appid in history.appids):
                continue

        subid = item.subid
        if subid is None and item.appid is not None:
            emit(item, CLAIM_CHECKING, "cooldown probe: resolving SubID …")
            resolved, rstatus = resolve_fn(item.appid, session)
            if rstatus == CLAIM_OFFLINE:
                emit(item, "waiting", "")
                return "offline", item, "no internet connection"
            if rstatus == CLAIM_AUTH_ERROR:
                emit(item, CLAIM_AUTH_ERROR, "session expired / invalid")
                return "auth_error", item, "session expired / invalid"
            if rstatus == CLAIM_RATE_LIMITED:
                emit(item, CLAIM_RATE_LIMITED, "probe: HTTP 429")
                return "still_cooldown", item, "HTTP 429"
            if rstatus == CLAIM_OWNED:
                history.record_skipped(item, "already in Steam library", category=SKIP_CAT_OWNED)
                persist()
                emit(item, CLAIM_OWNED, "already in Steam library")
                skips += 1
                if skips >= max_skips:
                    return "ready_retry", item, "skipped already-owned items"
                continue
            if rstatus == CLAIM_ERROR:
                emit(item, CLAIM_RATE_LIMITED, "probe: store lookup error")
                return "still_cooldown", item, "store lookup error"
            if resolved is None:
                why_cat, why = no_free_sub_detail(item.appid)
                history.record_skipped(item, why, category=why_cat)
                persist()
                emit(item, CLAIM_SKIPPED, why)
                skips += 1
                if skips >= max_skips:
                    return "ready_retry", item, "skipped ineligible items"
                continue
            subid = resolved
            item.subid = subid
            if skip_owned and (subid in owned_subids or subid in history.subids):
                history.record_skipped(item, f"SubID {subid} already owned", category=SKIP_CAT_OWNED)
                persist()
                emit(item, CLAIM_OWNED, f"SubID {subid} already owned")
                skips += 1
                if skips >= max_skips:
                    return "ready_retry", item, "skipped already-owned items"
                continue

        if subid is None:
            continue

        emit(item, CLAIM_CLAIMING, f"Cooldown probe: AddFreeLicense({subid}) …")
        status, detail = claim_fn(subid, session)

        if status == CLAIM_OFFLINE:
            emit(item, "waiting", "")
            return "offline", item, "no internet connection"

        if status == CLAIM_OK:
            history.record_success(item)
            owned_subids.add(subid)
            if item.appid is not None:
                owned_appids.add(item.appid)
            persist()
            emit(item, CLAIM_OK, f"SubID {subid} added (cooldown ended early)")
            log(f"Free Packages: 🎉 Cooldown ended early! + {item.display_name} (SubID {subid}) – restarting from front.")
            return "ready_claimed", item, f"SubID {subid} added"

        if status == CLAIM_AUTH_ERROR:
            emit(item, CLAIM_AUTH_ERROR, detail)
            return "auth_error", item, detail

        if status == CLAIM_OWNED:
            history.record_skipped(item, detail, category=SKIP_CAT_OWNED)
            owned_subids.add(subid)
            persist()
            emit(item, CLAIM_OWNED, detail)
            skips += 1
            if skips >= max_skips:
                return "ready_retry", item, detail
            continue

        if status == CLAIM_SKIPPED:
            history.record_skipped(item, detail)
            persist()
            emit(item, CLAIM_SKIPPED, detail)
            skips += 1
            if skips >= max_skips:
                return "ready_retry", item, detail
            continue

        # CLAIM_RATE_LIMITED or CLAIM_ERROR -> still in cooldown; never bury in history!
        emit(item, CLAIM_RATE_LIMITED, f"probe: {detail}")
        return "still_cooldown", item, detail

    return "exhausted", None, "no pending items"


# ---------------------------------------------------------------------------
# v1.2.0: achievement potential – what the library would hold with every free package redeemed
# ---------------------------------------------------------------------------
@dataclass
class AchievementPotential:
    owned_games: int = 0           # library games with achievements
    owned_unlocked: int = 0
    owned_total: int = 0
    free_apps: int = 0             # free packages not in the library yet (one per app)
    free_with_ach: int = 0         # … of them with achievements
    free_achievements: int = 0     # their achievements together
    free_unknown: int = 0          # … whose count is not known yet
    top: list = field(default_factory=list)   # [(achievements, appid, name)], most first

    @property
    def total(self) -> int:
        return self.owned_total + self.free_achievements

    @property
    def open(self) -> int:
        return max(0, self.total - self.owned_unlocked)

    @property
    def fraction(self) -> float:
        return self.owned_unlocked / self.total if self.total else 0.0


def achievement_potential(owned: dict, free: Iterable, *, top_n: int = 25) -> AchievementPotential:
    """Achievements you would have with every free package redeemed and every achievement unlocked.

    ``owned``: ``{appid: (unlocked, total or None)}`` of the library. ``free``: ``(appid, name,
    achievements or None)`` from the Free Packages list(s) and the catalog – apps already in the
    library and repeats are left out, so nothing is counted twice.
    """
    pot = AchievementPotential()
    for unlocked, total in owned.values():
        if total:
            pot.owned_games += 1
            pot.owned_total += total
            pot.owned_unlocked += min(max(0, unlocked or 0), total)
    seen: dict = {}
    for appid, name, ach in free:
        if not appid or appid in owned:
            continue
        prev = seen.get(appid)
        if prev is not None and (prev[1] is not None or ach is None):
            continue
        seen[appid] = (name or (prev[0] if prev else ""), ach)
    for appid, (name, ach) in seen.items():
        pot.free_apps += 1
        if ach is None:
            pot.free_unknown += 1
        elif ach > 0:
            pot.free_with_ach += 1
            pot.free_achievements += ach
            pot.top.append((ach, appid, name or f"App {appid}"))
    pot.top.sort(key=lambda r: (-r[0], r[1]))
    del pot.top[top_n:]
    return pot
