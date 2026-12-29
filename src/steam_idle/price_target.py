"""Price-per-hour target: idle each game until its price per hour drops to a goal.

Instead of one fixed target playtime for every game, the target of a game is
computed from its price: a 0.49 EUR game reaches "0.00 EUR per hour" (rounded)
after just over 98 hours, a 1.79 EUR game after 358 hours. Free games have no
price per hour and are left out of this mode, and so are games without a known
price.

The price comes from one of five sources (setting ``price_source``):

* ``regular`` – the normal Steam price without discount (default),
* ``current`` – today's Steam price, a running sale included,
* ``lowest``  – the lowest Steam price ever seen, from IsThereAnyDeal
  (needs the user's own free ITAD API key; without one ``regular`` is used),
* ``paid``    – what was really paid, out of Steam's purchase history (v3.3.0, see
  ``paid_prices``; needs the web login). Games without a known purchase use the price
  chosen in ``paid_else``,
* ``own``     – only prices the user entered (right click or CSV import).

A price the user entered for a game always wins over the other sources.

Store prices come from ``IStoreBrowseService/GetItems`` (no key needed) and are cached for a day in
``prices_cache.json``; own prices live in ``own_prices.json``.
"""

from __future__ import annotations

import csv
import io
import json
import math
import os
import re
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, safe_store

TARGET_HOURS = "hours"
TARGET_PRICE = "price"
# combo: games with a price idle until the price per hour goal, everything without
# a price (free games, apps, tools, games Steam no longer sells) until the fixed
# target playtime ``skip_above_hours``
TARGET_COMBO = "combo"
# beat: as long as people need to finish the game (v1.6.4, see ``beat_times``); it only shares the
# registry of targets below
TARGET_BEAT = "beat"
TARGET_MODES = (TARGET_HOURS, TARGET_PRICE, TARGET_COMBO, TARGET_BEAT)

SOURCE_REGULAR = "regular"
SOURCE_CURRENT = "current"
SOURCE_LOWEST = "lowest"
SOURCE_PAID = "paid"
SOURCE_OWN = "own"
SOURCES = (SOURCE_REGULAR, SOURCE_CURRENT, SOURCE_LOWEST, SOURCE_PAID, SOURCE_OWN)

CACHE_FILE_NAME = "prices_cache.json"
OWN_FILE_NAME = "own_prices.json"
CACHE_MAX_AGE = 24 * 3600
STEAM_BATCH = 100
ITAD_BATCH = 200
ITAD_STEAM_SHOP = 61
ROUNDING = 0.005  # a price per hour below goal + 0.005 shows as the goal when rounded to cents

USER_AGENT = "SteamIdleAutomation"

# appid -> target hours (None = no price, not idled in price mode); set by the app
_targets: dict[int, Optional[float]] = {}
_active = False
# v3.3.0: (appid -> what was paid, the source for all other games or "none"); set by ``paid_prices``
_paid: tuple[Mapping[int, float], str] = ({}, SOURCE_REGULAR)


def set_paid(prices: Mapping[int, float], otherwise: str = SOURCE_REGULAR) -> None:
    global _paid
    _paid = (dict(prices), otherwise if otherwise != SOURCE_PAID else SOURCE_REGULAR)


def normalize_mode(value: object) -> str:
    return value if value in TARGET_MODES else TARGET_HOURS


def uses_prices(mode: object) -> bool:
    """True for the modes that need store prices (price and combo)."""
    return normalize_mode(mode) in (TARGET_PRICE, TARGET_COMBO)


def normalize_source(value: object) -> str:
    return value if value in SOURCES else SOURCE_REGULAR


def per_game(mode: object) -> bool:
    """True when every game has its own target that must be loaded before a run can start."""
    return normalize_mode(mode) != TARGET_HOURS


@dataclass
class StorePrice:
    """Prices of one app in cents (``None`` when Steam does not sell it)."""

    final: Optional[int] = None
    regular: Optional[int] = None
    free: bool = False
    lowest: Optional[int] = None
    currency: str = "EUR"
    fetched: float = 0.0
    lowest_at: float = 0.0          # v3.2.3: when the lowest price was asked, 0 = unknown
    seen: Optional[int] = None      # v3.2.3: the lowest price this program has met itself …
    seen_at: float = 0.0            # … when that was …
    seen_since: float = 0.0         # … and since when it has been watching


# -- target math ----------------------------------------------------------------

def target_hours(price: float, goal_per_hour: float = 0.0, cap_hours: float = 0.0) -> Optional[float]:
    """Hours needed until ``price / hours`` rounds to ``goal_per_hour`` (or less).

    ``goal_per_hour`` 0.00 means "below half a cent per hour". ``cap_hours`` > 0
    limits the result (a 59.99 EUR game would otherwise need 12,000 hours).
    """
    if price is None or price <= 0:
        return None
    goal = max(0.0, float(goal_per_hour)) + ROUNDING
    hours = price / goal
    # 0.49 / 0.005 = 98.0 exactly would still round up to 0.01; one more minute makes it safe
    hours = math.floor(hours * 60 + 1e-9) / 60 + 1 / 60
    if cap_hours and cap_hours > 0:
        hours = min(hours, float(cap_hours))
    return round(hours, 4)


def price_per_hour(price: float, hours: float) -> Optional[float]:
    if price is None or price <= 0 or hours <= 0:
        return None
    return price / hours


def choose_price(appid: int, store: Optional[StorePrice], own: Mapping[int, float], source: str) -> Optional[float]:
    """Price in euros (or the store's currency) for one game, ``None`` = no price / free."""
    if appid in own and own[appid] > 0:
        return float(own[appid])
    source = normalize_source(source)
    if source == SOURCE_PAID:
        known, instead = _paid
        if appid in known:
            return known[appid] or None
        if instead not in SOURCES:
            return None
        source = instead
    if source == SOURCE_OWN or store is None or store.free:
        return None
    cents: Optional[int]
    if source == SOURCE_CURRENT:
        cents = store.final
    elif source == SOURCE_LOWEST:
        cents = store.lowest if store.lowest is not None else (store.regular or store.final)
    else:
        cents = store.regular or store.final
    if not cents or cents <= 0:
        return None
    return cents / 100.0


def compute_targets(appids: Iterable[int], store: Mapping[int, StorePrice], own: Mapping[int, float],
                    source: str, goal_per_hour: float, cap_hours: float) -> dict[int, Optional[float]]:
    out: dict[int, Optional[float]] = {}
    for appid in appids:
        price = choose_price(appid, store.get(appid), own, source)
        out[appid] = target_hours(price, goal_per_hour, cap_hours) if price else None
    return out


# -- registry used by the scheduler and the overview ------------------------------

def set_targets(targets: Mapping[int, Optional[float]], active: bool = True) -> None:
    global _active
    _targets.clear()
    _targets.update(targets)
    _active = bool(active)


def clear() -> None:
    set_targets({}, active=False)


def is_active() -> bool:
    return _active


def target_for(appid: int) -> Optional[float]:
    return _targets.get(appid)


def known(appid: int) -> bool:
    return appid in _targets


# -- files ------------------------------------------------------------------------

def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    safe_store.atomic_write_json(path, data, indent=1)


def load_cache(path: Path, appids: Optional[Iterable[int]] = None) -> dict[int, StorePrice]:
    """Every remembered price, or only those of ``appids`` (much faster with a price for all of Steam)."""
    try:
        if appids is None:
            raw = cache_store.load(path, {})
        else:
            raw = {"apps": cache_store.load_entries(path, "apps", appids)}
    except (OSError, ValueError):
        return {}
    apps = raw.get("apps", {}) if isinstance(raw, dict) else {}
    out: dict[int, StorePrice] = {}
    if not isinstance(apps, dict):
        return out
    for key, v in apps.items():
        price = price_from(v)
        if price is not None and str(key).isdigit():
            out[int(key)] = price
    return out


def price_from(v: Any) -> Optional[StorePrice]:
    """What :func:`entry_of` wrote, or ``None``."""
    if not isinstance(v, dict):
        return None
    try:
        return StorePrice(
            final=_int_or_none(v.get("final")), regular=_int_or_none(v.get("regular")),
            free=bool(v.get("free", False)), lowest=_int_or_none(v.get("lowest")),
            currency=str(v.get("currency") or "EUR"), fetched=float(v.get("t", 0) or 0),
            lowest_at=float(v.get("lt", 0) or 0), seen=_int_or_none(v.get("seen")),
            seen_at=float(v.get("st", 0) or 0), seen_since=float(v.get("since", 0) or 0))
    except (TypeError, ValueError):
        return None


def entry_of(p: StorePrice) -> dict[str, Any]:
    out: dict[str, Any] = {"final": p.final, "regular": p.regular, "free": p.free,
                           "lowest": p.lowest, "currency": p.currency, "t": round(p.fetched, 1)}
    if p.lowest_at:
        out["lt"] = round(p.lowest_at)
    if p.seen is not None:
        out.update(seen=p.seen, st=round(p.seen_at), since=round(p.seen_since))
    return out


def save_one(path: Path, appid: int, price: StorePrice) -> None:
    """v3.2.3: one price, without touching the other 160,000."""
    if not cache_store.save_entries(path, "apps", {str(appid): entry_of(price)}):
        save_cache(path, {**load_cache(path), appid: price})       # the document is still small


def save_cache(path: Path, cache: Mapping[int, StorePrice]) -> None:
    apps = {str(appid): entry_of(p) for appid, p in sorted(cache.items())}
    cache_store.save(path, {"version": 1, "apps": apps})   # v1.3.1: steam_cache.db (creates the folder)


def load_own(path: Path) -> dict[int, float]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    apps = raw.get("apps", {}) if isinstance(raw, dict) else {}
    out: dict[int, float] = {}
    if isinstance(apps, dict):
        for key, value in apps.items():
            try:
                price = float(value)
                if price > 0:
                    out[int(key)] = price
            except (TypeError, ValueError):
                continue
    return out


def save_own(path: Path, own: Mapping[int, float]) -> None:
    _write_json(path, {"version": 1, "apps": {str(k): round(float(v), 2) for k, v in sorted(own.items()) if v > 0}})


def parse_price(text: str) -> Optional[float]:
    """``"1,79 €"`` / ``"1.79"`` / ``"€0.49"`` -> 1.79; empty or invalid -> ``None``."""
    cleaned = "".join(ch for ch in str(text) if ch.isdigit() or ch in ",.-")
    if not cleaned:
        return None
    if "," in cleaned and "." in cleaned:
        # the last separator is the decimal one: "1.234,56" or "1,234.56"
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    else:
        cleaned = cleaned.replace(",", ".")
    try:
        value = float(cleaned)
    except ValueError:
        return None
    return value if value > 0 else None


def parse_csv(text: str, names: Optional[Mapping[str, int]] = None,
              parse: Callable[[str], Optional[float]] = parse_price) -> tuple[dict[int, float], list[str]]:
    """Read ``appid;price`` or ``name;price`` lines (``,`` ``;`` or tab separated).

    Returns the prices found and the lines that could not be used. A header line
    is skipped. ``names`` maps lower-case game names to AppIDs for name lines.
    """
    names = {k.lower(): v for k, v in (names or {}).items()}
    sample = text[:2000]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=";\t,")
        delim = dialect.delimiter
    except csv.Error:
        delim = ";"
    found: dict[int, float] = {}
    bad: list[str] = []
    for i, row in enumerate(csv.reader(io.StringIO(text), delimiter=delim)):
        cells = [c.strip() for c in row if c.strip()]
        if not cells:
            continue
        if len(cells) < 2:
            bad.append(delim.join(row))
            continue
        key, price_text = cells[0], cells[-1]
        price = parse(price_text)
        appid: Optional[int] = int(key) if key.isdigit() else names.get(key.lower())
        if appid is None and len(cells) > 2 and cells[1].isdigit():
            appid = int(cells[1])
        if appid is None or price is None:
            if i > 0:
                bad.append(delim.join(row))
            continue
        found[appid] = price
    return found, bad


# -- network ----------------------------------------------------------------------

def _int_or_none(value: object) -> Optional[int]:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _get_json(url: str, opener: Callable[..., Any], data: Optional[bytes] = None, timeout: float = 30.0) -> Any:
    headers = {"User-Agent": USER_AGENT}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with opener(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


# How Steam writes prices, the longer signs first: "CDN$ 25.99" is not a US dollar.
_SIGNS = (("CDN$", "CAD"), ("Mex$", "MXN"), ("COL$", "COP"), ("CLP$", "CLP"), ("NT$", "TWD"), ("HK$", "HKD"), ("NZ$", "NZD"),
          ("A$", "AUD"), ("S$", "SGD"), ("R$", "BRL"), ("$U", "UYU"), ("$", "USD"), ("€", "EUR"), ("£", "GBP"), ("CHF", "CHF"),
          ("zł", "PLN"), ("руб", "RUB"), ("₽", "RUB"), ("₴", "UAH"), ("₩", "KRW"), ("₹", "INR"), ("₸", "KZT"), ("₪", "ILS"),
          ("₫", "VND"), ("฿", "THB"), ("₱", "PHP"), ("₡", "CRC"), ("S/.", "PEN"), ("RM", "MYR"), ("Rp", "IDR"), ("kr", "NOK"),
          ("SR", "SAR"), ("AED", "AED"), ("KD", "KWD"), ("QR", "QAR"))


def currency_of(formatted: str, country: str = "") -> str:
    """The currency of a price as Steam writes it: ``"71,99zł"`` -> ``"PLN"``."""
    if "¥" in formatted:
        return "CNY" if country.upper() == "CN" else "JPY"
    if re.match(r"R\s?\d", formatted):
        return "ZAR"
    return next((code for sign, code in _SIGNS if sign in formatted), "EUR")


def note_seen(price: StorePrice, old: Optional[StorePrice]) -> None:
    """Carries on what is known beyond today's price, and remembers the lowest one met so far."""
    if old is not None and old.currency == price.currency:
        price.lowest, price.lowest_at = old.lowest, old.lowest_at
        price.seen, price.seen_at, price.seen_since = old.seen, old.seen_at, old.seen_since
    elif old is not None and price.final is None:       # not for sale at the moment: nothing to compare the currency with
        price.currency = old.currency
        price.lowest, price.lowest_at = old.lowest, old.lowest_at
        price.seen, price.seen_at, price.seen_since = old.seen, old.seen_at, old.seen_since
    if price.final and not price.free:
        price.seen_since = price.seen_since or price.fetched
        if price.seen is None or price.final < price.seen:
            price.seen, price.seen_at = price.final, price.fetched


def parse_store_item(item: Mapping[str, Any], now: float, country: str = "") -> Optional[tuple[int, StorePrice]]:
    appid = item.get("appid") or item.get("id")
    try:
        appid = int(appid)
    except (TypeError, ValueError):
        return None
    if item.get("success", 1) not in (1, None):
        return appid, StorePrice(fetched=now)
    if item.get("is_free"):
        return appid, StorePrice(free=True, fetched=now)
    best = item.get("best_purchase_option") or {}
    final = _int_or_none(best.get("final_price_in_cents"))
    regular = _int_or_none(best.get("original_price_in_cents")) or final
    currency = currency_of(str(best.get("formatted_final_price") or ""), country)
    return appid, StorePrice(final=final, regular=regular, free=False, currency=currency, fetched=now)


def fetch_store_prices(appids: list[int], country: str = "DE",
                       opener: Callable[..., Any] = urllib.request.urlopen,
                       log: Optional[Callable[[str], None]] = None) -> dict[int, StorePrice]:
    """Normal and current Steam prices for ``appids`` (batches of 100, no key)."""
    out: dict[int, StorePrice] = {}
    now = time.time()
    for start in range(0, len(appids), STEAM_BATCH):
        chunk = appids[start:start + STEAM_BATCH]
        req = {"ids": [{"appid": a} for a in chunk],
               "context": {"language": "english", "country_code": (country or "DE").upper()},
               "data_request": {"include_all_purchase_options": True}}
        url = ("https://api.steampowered.com/IStoreBrowseService/GetItems/v1/?input_json="
               + urllib.parse.quote(json.dumps(req)))
        try:
            data = _get_json(url, opener)
        except Exception as exc:  # network errors must not stop the library load
            if log:
                log(f"[price] store prices failed: {exc}")
            continue
        for item in (data.get("response", {}) or {}).get("store_items", []) or []:
            parsed = parse_store_item(item, now, country)
            if parsed:
                out[parsed[0]] = parsed[1]
    return out


@dataclass
class Low:
    """The lowest price Steam ever asked, in cents."""

    cents: int
    at: float = 0.0             # 0 = the day is not known
    currency: str = ""


def _moment(text: object) -> float:
    try:
        return datetime.fromisoformat(str(text).replace("Z", "+00:00")).timestamp()
    except (ValueError, OSError, OverflowError):
        return 0.0


def _low_of(entry: Mapping[str, Any]) -> Optional[Low]:
    price = entry.get("price") or {}
    cents = _int_or_none(price.get("amountInt"))
    if cents is None:
        return None
    currency = str(price.get("currency") or "")
    if isinstance(price.get("amount"), (int, float)):
        cents = round(price["amount"] * 100)        # Steam counts in hundredths even where there are none (yen)
    return Low(cents, _moment(entry.get("timestamp")), currency)


def fetch_lowest_prices(appids: list[int], key: str, country: str = "DE",
                        opener: Callable[..., Any] = urllib.request.urlopen,
                        log: Optional[Callable[[str], None]] = None) -> dict[int, Low]:
    """Lowest Steam price ever from IsThereAnyDeal; needs the user's API key."""
    key = (key or "").strip()
    if not key or not appids:
        return {}
    base = "https://api.isthereanydeal.com"
    q = urllib.parse.urlencode({"key": key})
    ids: dict[str, int] = {}
    for start in range(0, len(appids), ITAD_BATCH):
        chunk = [f"app/{a}" for a in appids[start:start + ITAD_BATCH]]
        try:
            data = _get_json(f"{base}/lookup/id/shop/{ITAD_STEAM_SHOP}/v1?{q}", opener,
                             data=json.dumps(chunk).encode("utf-8"))
        except Exception as exc:
            if log:
                log(f"[price] IsThereAnyDeal lookup failed: {exc}")
            return {}
        for shop_id, gid in (data or {}).items():
            if gid and str(shop_id).startswith("app/"):
                try:
                    ids[str(gid)] = int(str(shop_id)[4:])
                except ValueError:
                    pass
    out: dict[int, Low] = {}
    gids = list(ids)
    q2 = urllib.parse.urlencode({"key": key, "country": (country or "DE").upper(), "shops": ITAD_STEAM_SHOP})
    for start in range(0, len(gids), ITAD_BATCH):
        chunk = gids[start:start + ITAD_BATCH]
        try:
            data = _get_json(f"{base}/games/storelow/v2?{q2}", opener, data=json.dumps(chunk).encode("utf-8"))
        except Exception as exc:
            if log:
                log(f"[price] IsThereAnyDeal store low failed: {exc}")
            break
        for entry in data or []:
            appid = ids.get(str(entry.get("id")))
            if appid is None:
                continue
            for low in entry.get("lows") or []:
                if (low.get("shop") or {}).get("id") == ITAD_STEAM_SHOP:
                    found = _low_of(low)
                    if found is not None:
                        out[appid] = found
    return out


def note_low(price: StorePrice, low: Low) -> bool:
    """False = another currency than the store's: the two cannot be compared."""
    if low.currency and price.final is not None and low.currency != price.currency:
        return False
    price.lowest, price.lowest_at = low.cents, low.at
    return True


def refresh_prices(appids: Iterable[int], data_dir: Path, *, source: str, country: str = "DE",
                   itad_key: str = "", opener: Callable[..., Any] = urllib.request.urlopen,
                   log: Optional[Callable[[str], None]] = None, now: Optional[float] = None,
                   max_age: float = CACHE_MAX_AGE) -> dict[int, StorePrice]:
    """Load the cache, fetch what is missing or older than ``max_age``, save, return all."""
    now = time.time() if now is None else now
    path = Path(data_dir) / CACHE_FILE_NAME
    cache = load_cache(path)
    wanted = sorted(set(int(a) for a in appids))
    stale = [a for a in wanted if a not in cache or now - cache[a].fetched > max_age]
    changed = False
    if stale and normalize_source(source) != SOURCE_OWN:
        fresh = fetch_store_prices(stale, country, opener=opener, log=log)
        for appid, price in fresh.items():
            note_seen(price, cache.get(appid))
            cache[appid] = price
        changed = bool(fresh)
    if normalize_source(source) == SOURCE_LOWEST and itad_key.strip():
        need_low = [a for a in wanted if a in cache and not cache[a].free and (cache[a].lowest is None or a in stale)]
        lows = fetch_lowest_prices(need_low, itad_key, country, opener=opener, log=log)
        for appid, low in lows.items():
            note_low(cache[appid], low)
        changed = changed or bool(lows)
    if changed:
        try:
            save_cache(path, cache)
        except OSError as exc:
            if log:
                log(f"[price] cache not saved: {exc}")
    return cache
