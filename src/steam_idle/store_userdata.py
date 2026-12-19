"""What the logged-in Steam account owns, wishes for and ignores, plus a cheap pre-check per package.

Two Store endpoints are used, both with the same Store cookies as the free-license claims:

* ``/dynamicstore/userdata/`` – one request returns every owned app and package
  (``rgOwnedApps``, ``rgOwnedPackages``), the wishlist (``rgWishlist``) and the ignore
  list (``rgIgnoredApps``, ``rgIgnoredPackages``). This is far more complete than the
  local Steam folder, which only knows what the client has cached.
* ``/api/appdetails`` – type of an app (game, dlc, music …), its base game
  (``fullgame``) and whether the store page exists in this region at all. Asked only
  for the few packages that are about to be claimed, and cached for a week.

With both, packages that Steam would reject anyway (base game missing, not sold in
this region, already owned) are skipped *before* a claim, so they neither cost one of
the ~30 activations per 90 minutes nor a round-trip to the claim endpoint.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from .debug_log import dlog_debug

USERDATA_URL = "https://store.steampowered.com/dynamicstore/userdata/"
APPDETAILS_URL = "https://store.steampowered.com/api/appdetails?appids={appid}&l=english"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"
APPDETAILS_TTL_SECONDS = 7 * 24 * 3600
USERDATA_TTL_SECONDS = 15 * 60

# Types whose packages Steam only hands out to owners of the base game.
NEEDS_BASE_GAME_TYPES = frozenset({"dlc", "music"})

FILTER_IGNORED = "ignored"
FILTER_NOT_WISHLIST = "not_wishlist"
FILTER_PERMANENT_FREE = "permanent_free"
FILTER_DEMO = "demo"
PRE_BASE_GAME = "base_game"
PRE_UNAVAILABLE = "unavailable"


@dataclass
class UserData:
    owned_apps: set[int] = field(default_factory=set)
    owned_subs: set[int] = field(default_factory=set)
    wishlist: set[int] = field(default_factory=set)
    ignored_apps: set[int] = field(default_factory=set)
    ignored_subs: set[int] = field(default_factory=set)
    fetched_at: float = 0.0

    @property
    def is_empty(self) -> bool:
        return not (self.owned_apps or self.owned_subs or self.wishlist or self.ignored_apps)


def _int_set(raw: Any) -> set[int]:
    out: set[int] = set()
    if isinstance(raw, dict):
        raw = list(raw.keys())
    if isinstance(raw, (list, tuple, set)):
        for value in raw:
            try:
                number = int(value)
            except (TypeError, ValueError):
                continue
            if number > 0:
                out.add(number)
    return out


def parse_userdata(data: Any, now: Optional[float] = None) -> Optional[UserData]:
    """Turn the ``/dynamicstore/userdata/`` JSON into sets. ``None`` when it is not that answer."""
    if not isinstance(data, dict) or "rgOwnedApps" not in data:
        return None
    return UserData(
        owned_apps=_int_set(data.get("rgOwnedApps")),
        owned_subs=_int_set(data.get("rgOwnedPackages")),
        wishlist=_int_set(data.get("rgWishlist")),
        ignored_apps=_int_set(data.get("rgIgnoredApps")),
        ignored_subs=_int_set(data.get("rgIgnoredPackages")),
        fetched_at=time.time() if now is None else now,
    )


def fetch_userdata(opener: Callable[..., Any]) -> Optional[UserData]:
    """Ask Steam what this account owns. ``opener`` is ``SteamWebSession.open`` (cookies included).

    Returns ``None`` when not logged in (Steam then answers with empty lists) or on network errors.
    """
    req = urllib.request.Request(
        f"{USERDATA_URL}?t={int(time.time())}",
        headers={"User-Agent": USER_AGENT, "Referer": "https://store.steampowered.com/",
                 "Accept": "application/json"},
    )
    t0 = time.monotonic()
    try:
        with opener(req, timeout=25) as resp:
            body = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        dlog_debug("free", f"userdata request failed: {exc}")
        return None
    try:
        parsed = parse_userdata(json.loads(body))
    except ValueError:
        parsed = None
    ms = (time.monotonic() - t0) * 1000
    if parsed is None or parsed.is_empty:
        dlog_debug("free", f"userdata: no data (not logged in?) bytes={len(body)} ms={ms:.0f}")
        return None
    dlog_debug(
        "free",
        f"userdata: {len(parsed.owned_apps)} apps, {len(parsed.owned_subs)} packages owned, "
        f"{len(parsed.wishlist)} wishlisted, {len(parsed.ignored_apps)} ignored ms={ms:.0f}",
    )
    return parsed


def list_filter_reason(appid: Optional[int], subid: Optional[int], userdata: Optional[UserData], *,
                       skip_ignored: bool, only_wishlist: bool) -> Optional[tuple[str, str]]:
    """Filters chosen by the user (not saved as a skip, so changing the setting brings items back)."""
    if userdata is None:
        return None
    if skip_ignored and ((appid is not None and appid in userdata.ignored_apps)
                         or (subid is not None and subid in userdata.ignored_subs)):
        return FILTER_IGNORED, "on your Steam ignore list"
    if only_wishlist and (appid is None or appid not in userdata.wishlist):
        return FILTER_NOT_WISHLIST, "not on your Steam wishlist"
    return None


# -- app details pre-check -----------------------------------------------------

@dataclass
class AppInfo:
    ok: bool                 # store page exists for this account / region
    type: str = ""           # "game", "dlc", "music", "demo", …
    parent: int = 0          # base game for dlc / music
    parent_name: str = ""
    checked_at: float = 0.0
    is_free: Optional[bool] = None   # True = always free (free to play); False = has a price (a -100 % giveaway)
    discount: int = 0                # current discount in percent (100 = limited-time giveaway)


def parse_appdetails(appid: int, data: Any, now: Optional[float] = None) -> Optional[AppInfo]:
    stamp = time.time() if now is None else now
    if not isinstance(data, dict):
        return None
    entry = data.get(str(appid))
    if not isinstance(entry, dict):
        return None
    if not entry.get("success"):
        return AppInfo(ok=False, checked_at=stamp)
    body = entry.get("data") if isinstance(entry.get("data"), dict) else {}
    full = body.get("fullgame") if isinstance(body.get("fullgame"), dict) else {}
    try:
        parent = int(full.get("appid") or 0)
    except (TypeError, ValueError):
        parent = 0
    price = body.get("price_overview") if isinstance(body.get("price_overview"), dict) else {}
    try:
        discount = int(price.get("discount_percent") or 0)
    except (TypeError, ValueError):
        discount = 0
    is_free = body.get("is_free")
    return AppInfo(ok=True, type=str(body.get("type") or "").lower(), parent=parent,
                   parent_name=str(full.get("name") or ""), checked_at=stamp,
                   is_free=is_free if isinstance(is_free, bool) else None, discount=discount)


class AppDetailsCache:
    """Small JSON cache (``appdetails_cache.json``) so each app is asked at most once a week."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path
        self._items: dict[int, AppInfo] = {}
        self._dirty = False
        if path is not None:
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
                for key, val in (raw.get("apps") or {}).items():
                    self._items[int(key)] = AppInfo(
                        ok=bool(val.get("ok")), type=str(val.get("type") or ""),
                        parent=int(val.get("parent") or 0), parent_name=str(val.get("parent_name") or ""),
                        checked_at=float(val.get("checked_at") or 0.0),
                        is_free=val.get("is_free") if isinstance(val.get("is_free"), bool) else None,
                        discount=int(val.get("discount") or 0),
                    )
            except (OSError, ValueError, AttributeError, TypeError):
                self._items = {}

    def get(self, appid: int, now: Optional[float] = None) -> Optional[AppInfo]:
        info = self._items.get(appid)
        stamp = time.time() if now is None else now
        if info is None or stamp - info.checked_at > APPDETAILS_TTL_SECONDS:
            return None
        return info

    def put(self, appid: int, info: AppInfo) -> None:
        self._items[appid] = info
        self._dirty = True

    def save(self) -> None:
        if not self._dirty or self.path is None:
            return
        data = {"apps": {str(k): {"ok": v.ok, "type": v.type, "parent": v.parent,
                                  "parent_name": v.parent_name, "checked_at": v.checked_at,
                                  "is_free": v.is_free, "discount": v.discount}
                         for k, v in self._items.items()}}
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(data), encoding="utf-8")
            tmp.replace(self.path)
            self._dirty = False
        except OSError:
            pass


def fetch_appdetails(appid: int, opener: Callable[..., Any]) -> Optional[AppInfo]:
    req = urllib.request.Request(APPDETAILS_URL.format(appid=appid),
                                 headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener(req, timeout=20) as resp:
            body = resp.read().decode("utf-8", errors="replace")
        return parse_appdetails(appid, json.loads(body))
    except urllib.error.HTTPError as exc:
        dlog_debug("free", f"appdetails {appid}: HTTP {exc.code}")
        return None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        dlog_debug("free", f"appdetails {appid}: {exc}")
        return None


def precheck_reason(appid: Optional[int], owned_apps: set[int], cache: AppDetailsCache,
                    fetch: Callable[[int], Optional[AppInfo]]) -> Optional[tuple[str, str]]:
    """``(category, reason)`` when Steam would refuse this package anyway, else ``None``.

    Unknown answers (network error, no AppID) never block a claim.
    """
    if appid is None:
        return None
    info = cache.get(appid)
    if info is None:
        info = fetch(appid)
        if info is None:
            return None
        cache.put(appid, info)
    if not info.ok:
        return PRE_UNAVAILABLE, "no store page for your account (region lock or removed) – checked before claiming"
    if info.type in NEEDS_BASE_GAME_TYPES and info.parent and info.parent not in owned_apps:
        name = info.parent_name or f"App {info.parent}"
        return PRE_BASE_GAME, f"needs the base game {name} (AppID {info.parent}) – checked before claiming"
    return None


def cost_filter_reason(info: Optional[AppInfo], *, only_promos: bool,
                       include_demos: bool) -> Optional[tuple[str, str]]:
    """Filters that need the store details (#7): "only limited-time giveaways" and "no demos".

    Like the list filters they are never saved as a skip. Unknown details never filter.
    """
    if info is None or not info.ok:
        return None
    if not include_demos and info.type == "demo":
        return FILTER_DEMO, "demo – demos are switched off"
    if only_promos and info.is_free is True:
        return FILTER_PERMANENT_FREE, "always free (free to play), not a limited-time giveaway"
    return None
