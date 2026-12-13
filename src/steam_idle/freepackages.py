"""Steam Free Packages search, SteamDB SubID import, and rate-limited claiming.

Discovers free Steam items through Valve's public Store search endpoint with
detailed category/feature filters (All packages, All without Demos, Without Demos
+ Achievements, Games + Achievements, or any custom combination), or imports
SubID lists pasted from SteamDB (https://steamdb.info/freepackages/).

Claiming uses Steam's own ``AddFreeLicense`` web endpoint with the user's
``sessionid`` + ``steamLoginSecure`` cookies and respects Valve's 50 packages/hour
limit with automatic cooldowns in a background thread (never paused like a
background browser tab).
"""

from __future__ import annotations

import html as html_mod
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

STORE_SEARCH_URL = "https://store.steampowered.com/search/results/"
STORE_APP_URL = "https://store.steampowered.com/app/{appid}/"
STORE_APPDETAILS_URL = "https://store.steampowered.com/api/appdetails"
ADD_FREE_LICENSE_URL = "https://store.steampowered.com/freelicense/addfreelicense/{subid}"
CHECKOUT_FREE_LICENSE_URL = "https://store.steampowered.com/checkout/addfreelicense"

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
AGE_COOKIES = "birthtime=568022401; wants_mature_content=1; lastagecheckage=1-0-1988; Steam_Language=english"

# Steam Store category1 codes (content types)
CAT_GAMES = 998
CAT_DEMOS = 10
CAT_DLC = 21
CAT_SOFTWARE = 994
CAT_SOUNDTRACKS = 990
CAT_MODS = 997

# Steam Store category2 codes (features)
FEAT_ACHIEVEMENTS = 22
FEAT_TRADING_CARDS = 29

# Claim result status codes
CLAIM_OK = "claimed"
CLAIM_OWNED = "already_owned"
CLAIM_RATE_LIMITED = "rate_limited"
CLAIM_AUTH_ERROR = "auth_error"
CLAIM_SKIPPED = "skipped"
CLAIM_ERROR = "error"

# Valve enforces a hard server-side limit of 50 free packages per hour.
STEAM_FREE_HOURLY_LIMIT = 50
DEFAULT_BATCH_SIZE = 45
DEFAULT_COOLDOWN_MINUTES = 61
DEFAULT_REQUEST_DELAY = 1.5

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
    only_achievements: bool = False
    only_trading_cards: bool = False
    term: str = ""
    sort_by: str = ""  # "" = relevance, "Released_DESC" = newest, "Reviews_DESC" = top rated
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
        if self.sort_by.strip():
            params["sort_by"] = self.sort_by.strip()
        # When all 6 content types are ticked, omit category1 so Steam returns literally ALL free packages
        if not self.all_types_selected():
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
            only_achievements=False,
        )
    if name == "no_demos":
        return FreeSearchFilter(
            include_games=True, include_demos=False, include_dlc=True,
            include_software=True, include_soundtracks=True, include_mods=True,
            only_achievements=False,
        )
    if name == "no_demos_ach":
        return FreeSearchFilter(
            include_games=True, include_demos=False, include_dlc=True,
            include_software=True, include_soundtracks=False, include_mods=True,
            only_achievements=True,
        )
    # "games_ach"
    return FreeSearchFilter(
        include_games=True, include_demos=False, include_dlc=False,
        include_software=False, include_soundtracks=False, include_mods=False,
        only_achievements=True,
    )


@dataclass
class FreeItem:
    appid: Optional[int] = None
    subid: Optional[int] = None
    name: str = ""
    source: str = "store"  # "store" | "import"

    @property
    def display_name(self) -> str:
        if self.name:
            return self.name
        if self.subid is not None:
            return f"SubID {self.subid}"
        return f"AppID {self.appid}"


@dataclass
class SteamWebSession:
    sessionid: str = ""
    steam_login_secure: str = ""

    @property
    def is_configured(self) -> bool:
        return bool(self.sessionid.strip() and self.steam_login_secure.strip())

    def cookie_header(self) -> str:
        parts = [AGE_COOKIES]
        if self.sessionid.strip():
            parts.append(f"sessionid={self.sessionid.strip()}")
        if self.steam_login_secure.strip():
            parts.append(f"steamLoginSecure={self.steam_login_secure.strip()}")
        return "; ".join(parts)


class FreePackagesError(RuntimeError):
    """Raised when querying the Steam Store fails."""


# -- search & parsing --------------------------------------------------------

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


def search_free_store_page(flt: FreeSearchFilter, start: int = 0, count: int = 50,
                           opener: Optional[Callable[..., object]] = None) -> tuple[int, list[FreeItem]]:
    """Query one page of Valve's public Steam Store free search.

    Returns ``(total_count, items)``.
    """
    params = flt.to_query_params(start=start, count=count)
    url = STORE_SEARCH_URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    fetch = urllib.request.urlopen if opener is None else opener
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            raw = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise FreePackagesError(f"Could not query Steam Store search: {exc}") from exc
    try:
        payload = json.loads(raw)
    except ValueError as exc:
        raise FreePackagesError("Steam Store search returned invalid JSON.") from exc
    total = int(payload.get("total_count") or 0)
    items = parse_search_results_html(str(payload.get("results_html") or ""))
    return total, items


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


# -- SubID resolution & claiming ---------------------------------------------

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


def resolve_free_subid(appid: int, session: SteamWebSession,
                       opener: Optional[Callable[..., object]] = None) -> tuple[Optional[int], str]:
    """Find the claimable free ``subid`` for ``appid``.

    Returns ``(subid, status)`` where ``status`` is ``"ok"``, ``"already_owned"``,
    ``"auth_error"``, ``"no_free_sub"``, or ``"error"``.
    """
    fetch = urllib.request.urlopen if opener is None else opener
    # 1. Authenticated app page (renders AddFreeLicense(subid) even for F2P games without store packages)
    req = urllib.request.Request(
        STORE_APP_URL.format(appid=appid),
        headers={
            "User-Agent": USER_AGENT,
            "Cookie": session.cookie_header(),
            "Referer": "https://store.steampowered.com/",
        },
    )
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            final_url = getattr(resp, "geturl", lambda: "")()
            if "/login" in str(final_url).lower():
                return None, CLAIM_AUTH_ERROR
            page = resp.read().decode("utf-8", errors="replace")
        subid, status = extract_free_subid_from_store_html(page)
        if subid is not None or status == CLAIM_OWNED:
            return subid, status
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            return None, CLAIM_RATE_LIMITED
        if exc.code in (401, 403):
            return None, CLAIM_AUTH_ERROR
    except (urllib.error.URLError, TimeoutError, OSError):
        return None, CLAIM_ERROR

    # 2. Fallback: public appdetails JSON (for free DLCs / promotional zero-price packages)
    url = f"{STORE_APPDETAILS_URL}?appids={appid}&cc=us&l=en"
    req2 = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with fetch(req2, timeout=20) as resp2:  # type: ignore[operator]
            data = json.loads(resp2.read().decode("utf-8", errors="replace"))
        app_data = (data.get(str(appid)) or {}).get("data") or {}
        for pg in app_data.get("package_groups") or []:
            for sub in pg.get("subs") or []:
                if sub.get("is_free_license") or sub.get("price_in_cents_with_discount") == 0:
                    pid = sub.get("packageid")
                    if pid:
                        return int(pid), "ok"
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            return None, CLAIM_RATE_LIMITED
    except (urllib.error.URLError, ValueError, TimeoutError, OSError):
        pass
    return None, "no_free_sub"


def _interpret_claim_response(body: str, http_code: int = 200, final_url: str = "") -> tuple[str, str]:
    """Classify Valve's response to ``addfreelicense``."""
    if http_code == 429:
        return CLAIM_RATE_LIMITED, "HTTP 429 (rate limit)"
    if http_code in (401, 403) or "/login" in final_url.lower():
        return CLAIM_AUTH_ERROR, f"HTTP {http_code} (login required)"
    trimmed = body.strip()
    if trimmed:
        try:
            parsed = json.loads(trimmed)
        except ValueError:
            parsed = None
        if isinstance(parsed, list):
            # Steam's /freelicense/addfreelicense/<subid> returns `[]` (empty array) on clean success!
            if not parsed:
                return CLAIM_OK, "added"
            first = parsed[0] if isinstance(parsed[0], dict) else {}
            detail = first.get("purchaseresultdetail")
            if detail in (0, None):
                return CLAIM_OK, "added"
            if detail == 9:
                return CLAIM_OWNED, "already owned"
            if detail == 53:
                return CLAIM_RATE_LIMITED, "rate limited (code 53)"
            return CLAIM_SKIPPED, f"result detail {detail}"
        if isinstance(parsed, dict):
            success = parsed.get("success")
            detail = parsed.get("purchaseresultdetail")
            if detail == 53:
                return CLAIM_RATE_LIMITED, "rate limited (code 53)"
            if detail == 9:
                return CLAIM_OWNED, "already owned"
            if success in (1, True) and detail in (0, None):
                return CLAIM_OK, "added"
            if parsed.get("error"):
                err = str(parsed["error"])
                low_err = err.lower()
                if "too many" in low_err or "rate" in low_err or "limit" in low_err:
                    return CLAIM_RATE_LIMITED, err
                if "already" in low_err:
                    return CLAIM_OWNED, err
                if "log in" in low_err or "sign in" in low_err or "session" in low_err:
                    return CLAIM_AUTH_ERROR, err
                return CLAIM_SKIPPED, err

    low = trimmed.lower()
    if "too many" in low or "rate limit" in low or "try again later" in low:
        return CLAIM_RATE_LIMITED, "rate limited"
    if "already own" in low or "already in your steam library" in low:
        return CLAIM_OWNED, "already owned"
    if "please sign in" in low or "must be logged in" in low or "login_btn_signin" in low:
        return CLAIM_AUTH_ERROR, "session expired"
    if "has been added to your account" in low or "add_free_license_success" in low:
        return CLAIM_OK, "added"
    if http_code == 200 and not trimmed:
        return CLAIM_OK, "added"
    return CLAIM_SKIPPED, f"HTTP {http_code}"


def claim_free_license(subid: int, session: SteamWebSession,
                       opener: Optional[Callable[..., object]] = None) -> tuple[str, str]:
    """Claim one free package ``subid`` using the user's Steam web session cookies.

    Calls Valve's ``/freelicense/addfreelicense/<subid>`` endpoint (matching
    ``store.steampowered.com``'s own ``AddFreeLicense`` JS) with a fallback to
    ``/checkout/addfreelicense``.
    """
    if not session.is_configured:
        return CLAIM_AUTH_ERROR, "sessionid / steamLoginSecure missing"

    fetch = urllib.request.urlopen if opener is None else opener
    headers = {
        "User-Agent": USER_AGENT,
        "Cookie": session.cookie_header(),
        "Referer": "https://store.steampowered.com/account/licenses/",
        "Origin": "https://store.steampowered.com",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    }

    # Primary endpoint used by Steam's main.js AddFreeLicense()
    body_bytes = urllib.parse.urlencode({"ajax": "true", "sessionid": session.sessionid.strip()}).encode("utf-8")
    req = urllib.request.Request(ADD_FREE_LICENSE_URL.format(subid=subid), data=body_bytes, headers=headers, method="POST")
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            text = resp.read().decode("utf-8", errors="replace")
            status, detail = _interpret_claim_response(text, getattr(resp, "status", 200),
                                                       str(getattr(resp, "geturl", lambda: "")()))
            if status != CLAIM_SKIPPED:
                return status, detail
    except urllib.error.HTTPError as exc:
        err_body = ""
        try:
            err_body = exc.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        if exc.code == 429:
            return CLAIM_RATE_LIMITED, "HTTP 429"
        if exc.code in (401, 403):
            return CLAIM_AUTH_ERROR, f"HTTP {exc.code}"
        if exc.code not in (404, 405):
            return _interpret_claim_response(err_body, exc.code)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return CLAIM_ERROR, str(exc)

    # Fallback endpoint (/checkout/addfreelicense)
    fb_bytes = urllib.parse.urlencode({
        "action": "add_to_cart",
        "sessionid": session.sessionid.strip(),
        "subid": str(subid),
    }).encode("utf-8")
    req2 = urllib.request.Request(CHECKOUT_FREE_LICENSE_URL, data=fb_bytes, headers=headers, method="POST")
    try:
        with fetch(req2, timeout=20) as resp2:  # type: ignore[operator]
            text2 = resp2.read().decode("utf-8", errors="replace")
            return _interpret_claim_response(text2, getattr(resp2, "status", 200),
                                             str(getattr(resp2, "geturl", lambda: "")()))
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            return CLAIM_RATE_LIMITED, "HTTP 429"
        if exc.code in (401, 403):
            return CLAIM_AUTH_ERROR, f"HTTP {exc.code}"
        return CLAIM_SKIPPED, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return CLAIM_ERROR, str(exc)


# -- claimed history persistence ---------------------------------------------

@dataclass
class ClaimedHistory:
    subids: set[int] = field(default_factory=set)
    appids: set[int] = field(default_factory=set)


def load_claimed(path: Path) -> ClaimedHistory:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ClaimedHistory()
    if not isinstance(raw, dict):
        return ClaimedHistory()
    subs = {int(x) for x in raw.get("subids", []) if str(x).isdigit()}
    apps = {int(x) for x in raw.get("appids", []) if str(x).isdigit()}
    return ClaimedHistory(subids=subs, appids=apps)


def save_claimed(history: ClaimedHistory, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    payload = {"subids": sorted(history.subids), "appids": sorted(history.appids)}
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


# -- batch claim engine (rate-limit aware, never pauses in background) -------

@dataclass
class BatchClaimStats:
    claimed: int = 0
    already_owned: int = 0
    skipped: int = 0
    errors: int = 0
    rate_limited: bool = False
    auth_error: bool = False
    exhausted: bool = False
    next_store_offset: int = 0
    total_store_matches: int = 0
    claimed_items: list[FreeItem] = field(default_factory=list)


def claim_free_batch(
    flt: FreeSearchFilter,
    session: SteamWebSession,
    owned_appids: set[int],
    owned_subids: set[int],
    history: ClaimedHistory,
    *,
    imported_subids: Optional[list[int]] = None,
    use_store_search: bool = True,
    batch_size: int = DEFAULT_BATCH_SIZE,
    request_delay: float = DEFAULT_REQUEST_DELAY,
    start_offset: int = 0,
    stop_event: Optional[threading.Event] = None,
    log: Callable[[str], None] = lambda _m: None,
    on_progress: Optional[Callable[[BatchClaimStats, str], None]] = None,
    save_history: Optional[Callable[[ClaimedHistory], None]] = None,
    search_fn: Callable[[FreeSearchFilter, int, int], tuple[int, list[FreeItem]]] = search_free_store_page,
    resolve_fn: Callable[[int, SteamWebSession], tuple[Optional[int], str]] = resolve_free_subid,
    claim_fn: Callable[[int, SteamWebSession], tuple[str, str]] = claim_free_license,
) -> BatchClaimStats:
    """Claim up to ``batch_size`` new free packages from imported SubIDs and/or Steam Store search.

    Respects ``stop_event``, Steam's 50/hour rate limit, and skips all already-owned
    or previously processed AppIDs/SubIDs.
    """
    stats = BatchClaimStats(next_store_offset=max(0, start_offset))
    stop = stop_event or threading.Event()
    limit = max(1, min(int(batch_size), STEAM_FREE_HOURLY_LIMIT))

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

    def handle_one(item: FreeItem) -> bool:
        """Process one candidate. Returns False when the batch must abort (rate limit / auth / stop)."""
        if stop.is_set():
            return False
        if flt.skip_owned:
            if item.subid is not None and (item.subid in owned_subids or item.subid in history.subids):
                stats.already_owned += 1
                return True
            if item.appid is not None and (item.appid in owned_appids or item.appid in history.appids):
                stats.already_owned += 1
                return True

        subid = item.subid
        if subid is None and item.appid is not None:
            notify(f"{item.display_name} …")
            resolved, rstatus = resolve_fn(item.appid, session)
            if rstatus == CLAIM_AUTH_ERROR:
                stats.auth_error = True
                log("Free Packages: Steam web session expired or invalid – please update sessionid / steamLoginSecure.")
                return False
            if rstatus == CLAIM_RATE_LIMITED:
                stats.rate_limited = True
                log("Free Packages: Steam rate limit reached while resolving SubID – switching to cooldown.")
                return False
            if rstatus == CLAIM_OWNED:
                stats.already_owned += 1
                history.appids.add(item.appid)
                persist()
                return True
            if resolved is None:
                stats.skipped += 1
                history.appids.add(item.appid)
                persist()
                return True
            subid = resolved
            item.subid = subid
            if flt.skip_owned and (subid in owned_subids or subid in history.subids):
                stats.already_owned += 1
                history.appids.add(item.appid)
                persist()
                return True

        if subid is None:
            stats.skipped += 1
            return True

        notify(f"{item.display_name} (SubID {subid})")
        status, detail = claim_fn(subid, session)
        if status == CLAIM_OK:
            stats.claimed += 1
            stats.claimed_items.append(item)
            history.subids.add(subid)
            owned_subids.add(subid)
            if item.appid is not None:
                history.appids.add(item.appid)
                owned_appids.add(item.appid)
            persist()
            log(f"Free Packages: + {item.display_name} (SubID {subid}) [{stats.claimed}/{limit}]")
            notify(f"+ {item.display_name}")
            sleep_coop(request_delay)
            return True
        if status == CLAIM_OWNED:
            stats.already_owned += 1
            history.subids.add(subid)
            owned_subids.add(subid)
            if item.appid is not None:
                history.appids.add(item.appid)
            persist()
            return True
        if status == CLAIM_RATE_LIMITED:
            stats.rate_limited = True
            log(f"Free Packages: Steam rate limit reached ({detail}) – pausing for cooldown.")
            return False
        if status == CLAIM_AUTH_ERROR:
            stats.auth_error = True
            log(f"Free Packages: Steam session invalid/expired ({detail}).")
            return False
        if status == CLAIM_ERROR:
            stats.errors += 1
            log(f"Free Packages: error for {item.display_name} (SubID {subid}): {detail}")
            sleep_coop(request_delay)
            return True
        # CLAIM_SKIPPED (unavailable, region locked, requires base game, etc.)
        stats.skipped += 1
        history.subids.add(subid)
        if item.appid is not None:
            history.appids.add(item.appid)
        persist()
        sleep_coop(min(0.5, request_delay))
        return True

    # 1. Process imported SubIDs first (e.g. pasted from SteamDB Free Packages)
    if imported_subids is not None:
        remaining_imports = False
        for idx, sid in enumerate(imported_subids):
            if stop.is_set():
                return stats
            if stats.claimed >= limit:
                remaining_imports = True
                break
            ok = handle_one(FreeItem(subid=sid, source="import"))
            if not ok:
                return stats
        if not use_store_search:
            if not remaining_imports:
                stats.exhausted = True
            return stats
        if stats.claimed >= limit:
            return stats

    # 2. Stream pages from Valve's public Steam Store free search
    if not use_store_search or (not flt.selected_category1() and not flt.all_types_selected()):
        stats.exhausted = True
        return stats

    offset = stats.next_store_offset
    page_size = 50
    while not stop.is_set() and stats.claimed < limit:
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
            if stop.is_set():
                stats.next_store_offset = offset + idx
                return stats
            if stats.claimed >= limit:
                stats.next_store_offset = offset + idx
                return stats
            ok = handle_one(item)
            if not ok:
                stats.next_store_offset = offset + idx
                return stats
        offset += len(page_items)
        stats.next_store_offset = offset
        if total > 0 and offset >= total:
            stats.exhausted = True
            break

    return stats
