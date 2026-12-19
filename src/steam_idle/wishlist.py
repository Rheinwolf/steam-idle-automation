"""Wishlist and deal alarm (checklist item E).

Reads the account's Steam wishlist (``IWishlistService/GetWishlist`` – works without a
login when the wishlist is public, the Web API key helps when it is not), asks the store
for names and current prices (``IStoreBrowseService/GetItems``, 50 apps per request) and
reports wishlist games whose discount reaches a chosen percentage or whose price drops
below a chosen limit. Each deal is reported once per price: the last reported price per
app is kept in ``wishlist_alerts.json``; when a sale ends the entry is dropped, so the next
sale is reported again.
"""

from __future__ import annotations

import json
import locale
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from .debug_log import dlog_debug
from . import safe_store

WISHLIST_URL = "https://api.steampowered.com/IWishlistService/GetWishlist/v1/"
ITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
STORE_APP_URL = "https://store.steampowered.com/app/{appid}/"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"
BATCH = 50
HOURS_MAX = 168
ALERTS_FILE = "wishlist_alerts.json"


@dataclass
class WishItem:
    appid: int
    name: str = ""
    final_cents: Optional[int] = None      # None = no price (not sold / unreleased)
    original_cents: Optional[int] = None
    discount_pct: int = 0
    final_text: str = ""
    original_text: str = ""
    is_free: bool = False
    discount_end: int = 0                  # unix time, 0 = unknown
    priority: int = 0
    date_added: int = 0

    @property
    def display_name(self) -> str:
        return self.name or f"App {self.appid}"

    @property
    def on_sale(self) -> bool:
        return self.discount_pct > 0

    @property
    def price_text(self) -> str:
        if self.is_free:
            return "Free"
        return self.final_text or "–"

    @property
    def url(self) -> str:
        return STORE_APP_URL.format(appid=self.appid)


def default_country() -> str:
    """Two-letter store country from the system locale (``de_DE`` -> ``DE``), else ``US``."""
    try:
        loc = locale.getlocale()[0] or ""
    except (ValueError, TypeError):
        loc = ""
    return country_from_locale(loc)


def country_from_locale(loc: str) -> str:
    for sep in ("_", "-"):
        if sep in loc:
            cc = loc.split(sep)[1][:2].upper()
            if len(cc) == 2 and cc.isalpha():
                return cc
    return "US"


def normalize_country(value: object) -> str:
    text = str(value or "").strip().upper()
    return text if len(text) == 2 and text.isalpha() else ""


def normalize_hours(value: object) -> int:
    try:
        return max(0, min(int(float(str(value).strip() or 0)), HOURS_MAX))
    except ValueError:
        return 0


def normalize_discount(value: object) -> int:
    try:
        return max(0, min(int(float(str(value).strip() or 0)), 100))
    except ValueError:
        return 0


def normalize_price(value: object) -> float:
    try:
        return max(0.0, round(float(str(value).replace(",", ".").strip() or 0), 2))
    except ValueError:
        return 0.0


def _int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def parse_wishlist(data: Any) -> list[WishItem]:
    """``{"response": {"items": [{"appid", "priority", "date_added"}]}}`` -> items (Steam's order)."""
    resp = data.get("response") if isinstance(data, dict) else None
    rows = resp.get("items") if isinstance(resp, dict) else None
    out: list[WishItem] = []
    seen: set[int] = set()
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        appid = _int(row.get("appid"))
        if appid <= 0 or appid in seen:
            continue
        seen.add(appid)
        out.append(WishItem(appid, priority=_int(row.get("priority")), date_added=_int(row.get("date_added"))))
    return out


def _get_json(url: str, opener: Callable[..., Any], timeout: int = 25) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with opener(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_wishlist(steam_id: str, api_key: str = "",
                   opener: Callable[..., Any] = urllib.request.urlopen) -> Optional[list[WishItem]]:
    """The wishlist, or ``None`` on errors. An empty list can also mean "private wishlist"."""
    params = {"steamid": str(steam_id).strip()}
    if len(api_key.strip()) == 32:
        params["key"] = api_key.strip()
    try:
        data = _get_json(f"{WISHLIST_URL}?{urllib.parse.urlencode(params)}", opener)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        dlog_debug("wishlist", f"wishlist request failed: {exc}")
        return None
    items = parse_wishlist(data)
    dlog_debug("wishlist", f"wishlist: {len(items)} apps")
    return items


def items_request_url(appids: Iterable[int], country: str, language: str = "english") -> str:
    payload = {
        "ids": [{"appid": int(a)} for a in appids],
        "context": {"language": language, "country_code": country or "US"},
        "data_request": {"include_basic_info": False},
    }
    return f"{ITEMS_URL}?input_json={urllib.parse.quote(json.dumps(payload, separators=(',', ':')))}"


def parse_items(data: Any) -> dict[int, WishItem]:
    resp = data.get("response") if isinstance(data, dict) else None
    rows = resp.get("store_items") if isinstance(resp, dict) else None
    out: dict[int, WishItem] = {}
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        appid = _int(row.get("appid") or row.get("id"))
        if appid <= 0:
            continue
        item = WishItem(appid, name=str(row.get("name") or ""), is_free=bool(row.get("is_free")))
        opt = row.get("best_purchase_option")
        if isinstance(opt, dict):
            final = opt.get("final_price_in_cents")
            if final is not None:
                item.final_cents = _int(final)
                item.original_cents = _int(opt.get("original_price_in_cents"), item.final_cents)
            item.final_text = str(opt.get("formatted_final_price") or "")
            item.original_text = str(opt.get("formatted_original_price") or item.final_text)
            item.discount_pct = max(0, min(_int(opt.get("discount_pct")), 100))
            ends = [_int(d.get("discount_end_date")) for d in opt.get("active_discounts") or [] if isinstance(d, dict)]
            item.discount_end = max(ends) if ends else 0
        out[appid] = item
    return out


def fetch_prices(appids: list[int], country: str, language: str = "english",
                 opener: Callable[..., Any] = urllib.request.urlopen,
                 sleep: Callable[[float], None] = time.sleep) -> dict[int, WishItem]:
    out: dict[int, WishItem] = {}
    for i in range(0, len(appids), BATCH):
        chunk = appids[i:i + BATCH]
        try:
            out.update(parse_items(_get_json(items_request_url(chunk, country, language), opener)))
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            dlog_debug("wishlist", f"price request failed ({len(chunk)} apps): {exc}")
        if i + BATCH < len(appids):
            sleep(0.5)
    return out


def merge(wish: list[WishItem], prices: dict[int, WishItem]) -> list[WishItem]:
    """Wishlist rows filled with names and prices (rows without store data stay as they are)."""
    out = []
    for w in wish:
        p = prices.get(w.appid)
        if p is not None:
            p.priority, p.date_added = w.priority, w.date_added
            out.append(p)
        else:
            out.append(w)
    return out


def is_deal(item: WishItem, min_discount: int, max_price: float) -> bool:
    """A deal = discount >= ``min_discount`` % (if > 0) or price <= ``max_price`` (if > 0).

    Only discounted games count, so a cheap game at its normal price is not reported every time.
    """
    if not item.on_sale or item.final_cents is None:
        return False
    if min_discount > 0 and item.discount_pct >= min_discount:
        return True
    return max_price > 0 and item.final_cents <= round(max_price * 100)


def sort_items(items: list[WishItem]) -> list[WishItem]:
    """Biggest discount first, then cheapest, then name."""
    return sorted(items, key=lambda i: (-i.discount_pct, i.final_cents if i.final_cents is not None else 10**12,
                                        i.display_name.lower()))


def load_alerts(path: Path) -> dict[int, int]:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    out: dict[int, int] = {}
    if isinstance(data, dict):
        for k, v in (data.get("reported") or {}).items():
            if _int(k) > 0:
                out[_int(k)] = _int(v)
    return out


def load_last_check(path: Path) -> float:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return float(data.get("last_check") or 0) if isinstance(data, dict) else 0.0
    except (OSError, ValueError, TypeError):
        return 0.0


def save_alerts(path: Path, reported: dict[int, int], last_check: float) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {"last_check": last_check, "reported": {str(k): v for k, v in sorted(reported.items())}}
    safe_store.atomic_write_json(path, data, indent=1)


def new_deals(items: list[WishItem], reported: dict[int, int], min_discount: int,
              max_price: float) -> tuple[list[WishItem], dict[int, int]]:
    """Deals not yet reported at this price, plus the updated "reported" map.

    Apps that are no longer a deal are dropped from the map, so their next sale is reported again.
    """
    deals = [i for i in items if is_deal(i, min_discount, max_price)]
    fresh = [i for i in deals if reported.get(i.appid) != i.final_cents]
    updated = {i.appid: int(i.final_cents or 0) for i in deals}
    return sort_items(fresh), updated


def is_due(last_check: float, hours: int, now: Optional[float] = None) -> bool:
    if hours <= 0:
        return False
    return (time.time() if now is None else now) - last_check >= hours * 3600
