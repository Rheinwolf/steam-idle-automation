"""v1.3.1: the cache overview in the settings – one list for every cache in ``steam_cache.db``.

Every cache gets the same buttons (refresh, delete, export as JSON) and its own refresh rule:

* ``auto``  – the cache's own timer, as before (catalog once a day, profile answers 7–60 days …),
* ``never`` – only when you press "Refresh",
* every N ``minutes`` / ``hours`` / ``days`` – once the cache is complete, refreshed again
  after that time. Each cache has a floor (:data:`FLOOR_MINUTES`) so Steam is never hammered:
  the catalog and the scans that read Steam page by page wait at least an hour.

What "refresh" means depends on the cache (:data:`ACTION`): the catalog runs an update, the
profile check starts again softly, the Free Packages search runs again, the Ludusavi
savegame manifest (v1.3.9) is downloaded again when GitHub has a newer one, and the caches that
fill themselves on demand (App details, prices, tags, license kinds) are emptied – their next
use asks Steam again.

"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Optional

# the documents in steam_cache.db, in the order the settings list them
CACHES: tuple[str, ...] = ("steam_catalog", "profile_features_cache", "free_cache", "appdetails_cache",
                           "prices_cache", "beat_times", "protondb_cache", "store_tags_cache", "license_kinds_cache", "ludusavi_manifest",
                           "steam_packages", "store_bundles", "steam_tags", "workshop_details", "ach_extras_cache", "changelog_cache",
                           "library_cache", "family", "wishlist_cache", "inventory_cache", "market_prices",
                           "trade_stock", "card_swaps", "friend_hours", "game_news", "friend_achievements", "card_buy", "mod_releases", "ping_history", "net_history", "price_history", "inventory_log", "market_catalog")
PACKAGES = "steam_packages"      # v2.1.9: every package; asks with a question of its own before it is deleted
MARKET = "market_catalog"        # v2.3.8: everything on the Steam market, asks for itself as well
PICTURES = "store_pictures"      # v2.1.4: a database of its own, shown and managed in the same table
HISTORY = "market_history"       # v2.4.4: the price history of the whole market, a database of its own as well
OWN_FILES: tuple[str, ...] = (HISTORY, PICTURES)
TABLE: tuple[str, ...] = CACHES + OWN_FILES

ACTION_CATALOG = "catalog"       # run a catalog update
ACTION_PROFILE = "profile"       # restart the profile check softly
ACTION_FREE = "free"             # search the store for free packages again
ACTION_EMPTY = "empty"           # empty it, the next use fills it again
ACTION_LUDUSAVI = "ludusavi"     # v1.3.9: look for a new Ludusavi manifest (ETag, mostly "unchanged")
ACTION_LIBRARY = "library"       # v2.1.4: read the library from Steam again
ACTION_WISHLIST = "wishlist"     # v2.1.4: look at the wishlist and its prices again
ACTION_PICTURES = "pictures"     # v2.1.4: look for the pictures Steam did not have
ACTION_PACKAGES = "packages"     # v2.1.9: a short walk through every package of Steam
ACTION_MARKET = "market"         # v2.3.8: a new walk through the Steam market
ACTION_HISTORY = "history"       # v2.4.4: go on loading the price histories of the market
ACTION_NONE = "none"             # v2.3.3: written here only, nobody to ask again
ACTION = {"steam_catalog": ACTION_CATALOG, "profile_features_cache": ACTION_PROFILE, "free_cache": ACTION_FREE,
          "appdetails_cache": ACTION_EMPTY, "prices_cache": ACTION_EMPTY, "beat_times": ACTION_EMPTY, "protondb_cache": ACTION_EMPTY, "store_tags_cache": ACTION_EMPTY,
          "license_kinds_cache": ACTION_EMPTY, "ludusavi_manifest": ACTION_LUDUSAVI,
          "steam_packages": ACTION_PACKAGES, "store_bundles": ACTION_EMPTY, "steam_tags": ACTION_EMPTY, "workshop_details": ACTION_EMPTY, "ach_extras_cache": ACTION_EMPTY,
          "changelog_cache": ACTION_EMPTY, "library_cache": ACTION_LIBRARY, "family": ACTION_EMPTY, "wishlist_cache": ACTION_WISHLIST,
          "inventory_cache": ACTION_EMPTY, "market_prices": ACTION_EMPTY, "trade_stock": ACTION_EMPTY, "card_swaps": ACTION_EMPTY, "friend_hours": ACTION_EMPTY, "game_news": ACTION_EMPTY, "friend_achievements": ACTION_EMPTY, "card_buy": ACTION_EMPTY,
          "mod_releases": ACTION_EMPTY, "ping_history": ACTION_NONE, "net_history": ACTION_NONE, "price_history": ACTION_EMPTY,
          "inventory_log": ACTION_NONE,
          MARKET: ACTION_MARKET, HISTORY: ACTION_HISTORY, PICTURES: ACTION_PICTURES}

UNIT_AUTO = "auto"
UNIT_NEVER = "never"
UNITS: tuple[str, ...] = (UNIT_AUTO, UNIT_NEVER, "minutes", "hours", "days")
UNIT_SECONDS = {"minutes": 60, "hours": 3600, "days": 86400}
EVERY_MAX = 999
# the shortest interval per cache: Steam answers politely only when it is asked politely
FLOOR_MINUTES = {"steam_catalog": 60, "profile_features_cache": 7 * 24 * 60, "free_cache": 60,
                 "ludusavi_manifest": 60, "wishlist_cache": 60, "steam_packages": 6 * 60, MARKET: 24 * 60}
# v1.4.6: the profile check reads one store page per game (~70,000 with the catalog = about two
# days). With "every 6 hours" every answer was old again before the run was through, so the check
# started over at the own library again and again and never reached the rest of Steam. Its answers
# now count as fresh for at least a week, whatever the rule says.
# v1.4.6: caches that only fill when something needs them (no background scan of their own)
ON_DEMAND: frozenset = frozenset({"appdetails_cache", "beat_times", "protondb_cache", "store_tags_cache", "license_kinds_cache", "workshop_details",
                                  "ach_extras_cache", "store_bundles", "family", "inventory_cache", "market_prices",
                                  "trade_stock", "card_swaps", "friend_hours", "game_news", "friend_achievements", "card_buy", "mod_releases", "changelog_cache", "ping_history", "net_history", "price_history", "inventory_log"})
DEFAULT_FLOOR_MINUTES = 15
TICK_SECONDS = 60                # how often the apps look whether a cache is due

STORAGE_FILE = "file"
STORAGE_MEMORY = "memory"
STORAGES = (STORAGE_FILE, STORAGE_MEMORY)

META_REFRESHED = "refreshed:"    # cache_store meta key: when a cache was last refreshed by a rule


@dataclass(frozen=True)
class Rule:
    unit: str = UNIT_AUTO
    every: int = 1

    def to_json(self) -> dict:
        return {"unit": self.unit, "every": self.every}


def normalize_storage(value: object) -> str:
    text = str(value or "").strip().lower()
    return text if text in STORAGES else STORAGE_FILE


def normalize_rule(raw: object) -> Rule:
    if isinstance(raw, Rule):
        raw = raw.to_json()
    if not isinstance(raw, Mapping):
        return Rule()
    unit = str(raw.get("unit") or UNIT_AUTO).strip().lower()
    if unit not in UNITS:
        unit = UNIT_AUTO
    try:
        every = int(float(raw.get("every", 1)))
    except (TypeError, ValueError):
        every = 1
    return Rule(unit, max(1, min(EVERY_MAX, every)))


def normalize_rules(raw: object) -> dict[str, dict]:
    """Only known caches, only valid rules; ``auto`` (the default) is left out to keep config.json short."""
    out: dict[str, dict] = {}
    if isinstance(raw, Mapping):
        for doc in CACHES:
            rule = normalize_rule(raw.get(doc))
            if rule.unit != UNIT_AUTO:
                out[doc] = rule.to_json()
    return out


def rule_for(rules: Mapping[str, Any], doc: str) -> Rule:
    return normalize_rule((rules or {}).get(doc))


def floor_seconds(doc: str) -> int:
    return FLOOR_MINUTES.get(doc, DEFAULT_FLOOR_MINUTES) * 60


def interval_seconds(doc: str, rule: Rule) -> Optional[int]:
    """Seconds between two refreshes by the rule; ``None`` for ``auto`` and ``never``."""
    per = UNIT_SECONDS.get(rule.unit)
    if per is None:
        return None
    return max(floor_seconds(doc), rule.every * per)


def max_age_for(rule: Rule, doc: str = "") -> Optional[float]:
    """An answer's age limit by the rule: ``None`` = the cache's own timer, ``inf`` = never too old.

    With ``doc`` the cache's floor applies too (v1.4.6: the profile check keeps answers a week).
    """
    if rule.unit == UNIT_NEVER:
        return math.inf
    per = UNIT_SECONDS.get(rule.unit)
    if per is None:
        return None
    age = float(rule.every * per)
    return max(age, float(floor_seconds(doc))) if doc else age


def catalog_refresh_after(doc_rule: Rule, default: float = 24 * 3600.0) -> Optional[float]:
    """Seconds between two catalog updates: auto = once a day, never = only by hand (``None``)."""
    if doc_rule.unit == UNIT_NEVER:
        return None
    span = interval_seconds("steam_catalog", doc_rule)
    return default if span is None else float(span)


def is_due(doc: str, rule: Rule, last_refreshed: float, *, complete: bool = True, busy: bool = False,
           now: Optional[float] = None) -> bool:
    """True when the rule asks for a refresh now.

    Only a complete cache counts ("once the cache is finished"): a catalog still loading or a
    profile check still running is never started again from the outside. ``last_refreshed``
    0 = never refreshed by a rule – then the time is counted from the first look (the caller
    stores ``now`` as the start), so switching a rule on does not refresh everything at once.
    """
    span = interval_seconds(doc, rule)
    if span is None or busy or not complete or last_refreshed <= 0:
        return False
    stamp = time.time() if now is None else now
    return stamp - last_refreshed >= span


def describe_bytes(size: int) -> str:
    size = max(0, int(size))
    if size < 1024:
        return f"{size} B"
    units = ("KB", "MB", "GB", "TB")
    value = float(size)
    for unit in units:
        value /= 1024.0
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}" if value < 100 else f"{int(round(value))} {unit}"
    return f"{size} B"


def age_text(updated_at: float, now: Optional[float] = None) -> str:
    """"3 min", "5 h", "2 d" – short ages for the overview ("" = never written)."""
    if not updated_at:
        return ""
    stamp = time.time() if now is None else now
    secs = max(0.0, stamp - updated_at)
    if secs < 90:
        return f"{int(secs)} s"
    if secs < 90 * 60:
        return f"{int(round(secs / 60))} min"
    if secs < 36 * 3600:
        return f"{int(round(secs / 3600))} h"
    return f"{int(math.floor(secs / 86400))} d"


def due_caches(rules: Mapping[str, Any], refreshed: Mapping[str, float], *, complete: Mapping[str, bool],
               busy: Mapping[str, bool], now: Optional[float] = None) -> list[str]:
    """Which caches the timer refreshes now, in the overview's order."""
    out = []
    for doc in CACHES:
        rule = rule_for(rules, doc)
        if is_due(doc, rule, float(refreshed.get(doc, 0.0) or 0.0), complete=complete.get(doc, True),
                  busy=busy.get(doc, False), now=now):
            out.append(doc)
    return out


# -- v1.3.1: prices for the whole catalog (optional, off by default) ------------------------

CATALOG_PRICE_CHUNK = 200                 # IsThereAnyDeal takes 200 ids per request
CATALOG_PRICE_PAUSE_SECONDS = 2.0         # between two chunks: ~100 apps a second at most


def catalog_price_apps(apps: Mapping[int, Any], have: Iterable[int] = ()) -> list[int]:
    """Apps of the catalog that cost money (games, DLC, software …), those without a price first."""
    known = set(int(a) for a in have)
    paid = [int(a) for a, e in apps.items()
            if getattr(e, "kind", None) is not None and getattr(e, "kind", -1) >= 0
            and not getattr(e, "free", False) and getattr(e, "price", -1) > 0]
    paid.sort()
    return [a for a in paid if a not in known] + [a for a in paid if a in known]
