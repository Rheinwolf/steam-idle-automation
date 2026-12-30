"""Clean up free licenses (#14 of the comparison checklist).

Steam's own page https://store.steampowered.com/account/licenses/ shows a "Remove" link next to
every free license (``javascript:RemoveFreeLicense( <packageid>, '<name>' )``). The link posts
``sessionid`` + ``packageid`` to ``/account/removelicense``. This module reads that page and removes
the licenses the person picks – one at a time, with a pause, never on its own.

Removed packages stay in ``claimed_free.json`` so that neither the Free Packages run nor
the watcher claims them again.
"""

from __future__ import annotations

import html as html_mod
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from .freepackages import USER_AGENT, SteamWebSession
from . import cache_store, safe_store

LICENSES_URL = "https://store.steampowered.com/account/licenses/"
REMOVE_URL = "https://store.steampowered.com/account/removelicense"
REMOVE_DELAY_SECONDS = 2.0

_ROW_RE = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.I)
_REMOVE_RE = re.compile(r"RemoveFreeLicense\(\s*(\d+)\s*,\s*(['\"])(.*?)\2\s*\)", re.S)
_TD_RE = re.compile(r"<td\b([^>]*)>(.*?)</td>", re.S | re.I)
_TAG_RE = re.compile(r"<[^>]+>")
_SESSION_RE = re.compile(r"g_sessionID\s*=\s*\"([0-9a-fA-F]+)\"")

ITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
KIND_CACHE_FILE = "license_kinds_cache.json"
KIND_TTL_SECONDS = 30 * 86400
KIND_BATCH = 50
ACHIEVEMENTS_CATEGORY = 22  # Steam store feature category "Steam Achievements"

# What a free package contains (Steam store item types: 0 game, 1 demo, 4 DLC, 6 software …)
KIND_GAME = "game"
KIND_DEMO = "demo"
KIND_DLC = "dlc"
KIND_SOFTWARE = "software"
KIND_OTHER = "other"
KIND_UNKNOWN = ""
KINDS = (KIND_GAME, KIND_DEMO, KIND_DLC, KIND_SOFTWARE, KIND_OTHER)
_STORE_TYPES = {0: KIND_GAME, 1: KIND_DEMO, 4: KIND_DLC, 6: KIND_SOFTWARE, 13: KIND_SOFTWARE}
FILTER_ALL = "all"

REMOVE_OK = "removed"
REMOVE_FAILED = "failed"
REMOVE_AUTH = "auth_error"


@dataclass
class FreeLicense:
    packageid: int
    name: str
    acquired: str = ""      # date text as Steam shows it
    claimed_by_app: bool = False  # this app claimed it
    kind: str = KIND_UNKNOWN      # game / demo / dlc / software / other ("" = not known yet)
    achievements: Optional[bool] = None  # a game in the package has Steam achievements
    appids: list[int] = field(default_factory=list)

    def protected(self, protect_achievements: bool) -> bool:
        """Kept out of removal: has achievements and the protection is on."""
        return bool(protect_achievements and self.achievements)


def _text(fragment: str) -> str:
    return " ".join(html_mod.unescape(_TAG_RE.sub(" ", fragment)).split())


def parse_licenses_page(page: str) -> list[FreeLicense]:
    """All licenses on the page that Steam lets you remove (free ones)."""
    out: list[FreeLicense] = []
    seen: set[int] = set()
    for row in _ROW_RE.findall(page or ""):
        m = _REMOVE_RE.search(row)
        if not m:
            continue
        pid = int(m.group(1))
        if pid in seen:
            continue
        seen.add(pid)
        cells = _TD_RE.findall(row)
        date = _text(cells[0][1]) if cells else ""
        name = ""
        for _attrs, body in cells[1:]:
            if "RemoveFreeLicense" in body:
                name = _text(re.sub(r"<div\b[^>]*free_license_remove_link.*?</div>", " ", body, flags=re.S | re.I))
                break
        if not name:
            name = html_mod.unescape(m.group(3).replace("\\'", "'")).strip()
        out.append(FreeLicense(packageid=pid, name=name or f"Package {pid}", acquired=date))
    return out


def has_rows(page: str) -> bool:
    """The page lists licences at all, also ones that cannot be removed (v3.3.7)."""
    return any(_TD_RE.search(row) for row in _ROW_RE.findall(page or ""))


def mark_claimed(licenses: Iterable[FreeLicense], claimed_subids: Iterable[int]) -> list[FreeLicense]:
    ids = set(claimed_subids)
    out = list(licenses)
    for lic in out:
        lic.claimed_by_app = lic.packageid in ids
    return out


def filter_licenses(licenses: Iterable[FreeLicense], text: str = "", only_claimed: bool = False,
                    kind: str = FILTER_ALL) -> list[FreeLicense]:
    needle = text.strip().lower()
    return [lic for lic in licenses
            if (not only_claimed or lic.claimed_by_app)
            and (kind in ("", FILTER_ALL) or lic.kind == kind)
            and (not needle or needle in lic.name.lower() or needle == str(lic.packageid))]


def removable(licenses: Iterable[FreeLicense], protect_achievements: bool) -> list[FreeLicense]:
    return [lic for lic in licenses if not lic.protected(protect_achievements)]


def classify_item(item: dict) -> tuple[str, Optional[bool], list[int]]:
    """GetItems answer for one package -> (kind, has achievements, app ids)."""
    apps = ((item.get("included_items") or {}).get("included_apps")) or []
    kinds: list[str] = []
    ach = False
    ids: list[int] = []
    for app in apps:
        if not isinstance(app, dict):
            continue
        if app.get("appid"):
            ids.append(int(app["appid"]))
        kinds.append(_STORE_TYPES.get(app.get("type"), KIND_OTHER) if app.get("type") is not None else KIND_OTHER)
        feats = (app.get("categories") or {}).get("feature_categoryids") or []
        if ACHIEVEMENTS_CATEGORY in feats:
            ach = True
    if not kinds:
        types = item.get("included_types") or []
        if not types:
            return KIND_UNKNOWN, None, [int(a) for a in item.get("included_appids") or []]
        kinds = [_STORE_TYPES.get(t, KIND_OTHER) for t in types]
        ids = [int(a) for a in item.get("included_appids") or []]
        ach_val: Optional[bool] = None
    else:
        ach_val = ach
    for k in (KIND_GAME, KIND_SOFTWARE, KIND_DLC, KIND_DEMO):  # a package with a full game counts as a game
        if k in kinds:
            return k, ach_val, ids
    return KIND_OTHER, ach_val, ids


def fetch_package_kinds(packageids: list[int], opener: Callable[..., Any] = urllib.request.urlopen,
                        sleep: Callable[[float], None] = time.sleep) -> dict[int, tuple[str, Optional[bool], list[int]]]:
    out: dict[int, tuple[str, Optional[bool], list[int]]] = {}
    for i in range(0, len(packageids), KIND_BATCH):
        chunk = packageids[i:i + KIND_BATCH]
        body = {"ids": [{"packageid": p} for p in chunk], "context": {"language": "english", "country_code": "US"},
                "data_request": {"include_included_items": True, "include_basic_info": True}}
        url = ITEMS_URL + "?" + urllib.parse.urlencode({"input_json": json.dumps(body)})
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with opener(req, timeout=30) as resp:
                items = (json.loads(resp.read().decode("utf-8", errors="replace")).get("response") or {}).get(
                    "store_items", [])
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            items = []
        for it in items:
            if isinstance(it, dict) and it.get("id") and it.get("success") == 1:
                out[int(it["id"])] = classify_item(it)
        if i + KIND_BATCH < len(packageids):
            sleep(0.4)
    return out


def apply_kinds(licenses: list[FreeLicense], data_dir: Optional[Path], *,
                opener: Callable[..., Any] = urllib.request.urlopen,
                sleep: Callable[[float], None] = time.sleep, now: Optional[float] = None) -> list[FreeLicense]:
    """Fill ``kind``/``achievements`` for every license, asking Steam only for unknown ones (30-day cache)."""
    stamp = time.time() if now is None else now
    path = data_dir / KIND_CACHE_FILE if data_dir else None
    cache: dict[str, Any] = {}
    if path is not None:
        try:
            raw = cache_store.load(path, {})
            cache = raw if isinstance(raw, dict) else {}
        except (OSError, ValueError):
            cache = {}
    fresh = {int(k): v for k, v in cache.items()
             if str(k).isdigit() and isinstance(v, dict) and stamp - float(v.get("t", 0)) < KIND_TTL_SECONDS}
    missing = [lic.packageid for lic in licenses if lic.packageid not in fresh]
    if missing:
        for pid, (kind, ach, ids) in fetch_package_kinds(missing, opener, sleep).items():
            fresh[pid] = {"k": kind, "a": ach, "ids": ids, "t": stamp}
        if path is not None:
            try:
                path.parent.mkdir(parents=True, exist_ok=True)
                cache_store.save(path, {str(k): v for k, v in fresh.items()})
            except OSError:
                pass  # cache only; refetched next time (the failure is logged by safe_store)
    for lic in licenses:
        v = fresh.get(lic.packageid)
        if v:
            lic.kind = str(v.get("k") or "")
            lic.achievements = v.get("a") if isinstance(v.get("a"), bool) else None
            lic.appids = [int(a) for a in v.get("ids") or []]
    return licenses


def fetch_free_licenses(session: SteamWebSession,
                        opener: Optional[Callable[..., object]] = None) -> Optional[list[FreeLicense]]:
    """Read the licenses page; ``None`` when Steam does not see a login."""
    fetch = session.open if opener is None else opener
    req = urllib.request.Request(LICENSES_URL + "?l=english", headers={"User-Agent": USER_AGENT})
    with fetch(req, timeout=30) as resp:  # type: ignore[operator]
        page = resp.read().decode("utf-8", errors="replace")
        final_url = str(getattr(resp, "geturl", lambda: "")())
    if "/login" in final_url or not _SESSION_RE.search(page):
        return None
    return parse_licenses_page(page)


def interpret_remove_response(status: int, body: str) -> tuple[str, str]:
    if status in (401, 403):
        return REMOVE_AUTH, f"HTTP {status}"
    if status != 200:
        return REMOVE_FAILED, f"HTTP {status}"
    try:
        data = json.loads(body or "")
    except ValueError:
        return (REMOVE_AUTH, "not logged in") if "login" in (body or "").lower() else (REMOVE_FAILED, "unexpected answer")
    if isinstance(data, dict) and data.get("success") in (True, 1):
        return REMOVE_OK, ""
    code = data.get("success") if isinstance(data, dict) else None
    return REMOVE_FAILED, f"Steam answered success={code}"


def remove_free_license(packageid: int, session: SteamWebSession,
                        opener: Optional[Callable[..., object]] = None) -> tuple[str, str]:
    """Remove one free license. Returns ``(REMOVE_OK|REMOVE_FAILED|REMOVE_AUTH, detail)``."""
    if not session.is_configured:
        return REMOVE_AUTH, "sessionid / steamLoginSecure missing"
    fetch = session.open if opener is None else opener
    body = urllib.parse.urlencode({"sessionid": session.current_sessionid(), "packageid": str(packageid)}).encode()
    req = urllib.request.Request(REMOVE_URL, data=body, method="POST", headers={
        "User-Agent": USER_AGENT,
        "Referer": LICENSES_URL,
        "Origin": "https://store.steampowered.com",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    })
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            text = resp.read().decode("utf-8", errors="replace")
            return interpret_remove_response(int(getattr(resp, "status", 200)), text)
    except urllib.error.HTTPError as exc:
        return interpret_remove_response(exc.code, "")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return REMOVE_FAILED, str(exc)
