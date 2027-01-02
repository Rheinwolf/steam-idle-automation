"""The whole Steam catalog, cached ahead of time (v1.1.9).

Until v1.1.8 the caches only knew the games of the own library: which game the Steam
profile counts ("Steam is learning about this game", see :mod:`profile_features`) and how
many achievements a free package has (``free_cache.json``). Every new game – a new purchase,
a free package that was just claimed – had to be looked up first.

With "Cache the whole Steam catalog" switched on, the app learns these answers for EVERY
app on Steam once, in the background:

1. ``IStoreService/GetAppList`` (API key, 50,000 apps per request): every game, DLC and
   software title with its name and ``last_modified`` time.
2. ``IPlayerService/GetTopAchievementsForGames`` (API key + SteamID64, 100 apps per
   request): how many achievements each app has (0 = none).
3. The profile check of :mod:`profile_features` then reads the store page of every app
   with achievements – games of the own library first, then the rest of Steam.

Everything lands in ``steam_catalog.json`` next to the other files (``Documents\\Steam Idle
Automation``), sorted 0 to infinity. A new game is then already known when it arrives.

v1.2.0: the catalog indexes EVERYTHING – games, demos, DLC, software, videos, soundtracks,
hardware – and knows the store details of every app from ``IStoreBrowseService/GetItems``
(no key, 200 apps per request): its kind, free or not, price and discount with the package,
the base game of a DLC / demo, the demos of a game, achievements and trading cards. Demos the
app list leaves out are added through their game. Achievements, Free Packages and the catalog
statistics read from it.

Two ways to refresh it:

* **Update** – only apps that are new or changed since the last run are asked again
  (``if_modified_since``); stale profile answers are refreshed by their usual timer.
* **Rebuild** – the catalog file AND the profile cache are deleted and written from scratch.
"""

from __future__ import annotations

import gc
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from . import cache_store, catalog_part
from .debug_log import dlog_debug

FILE_NAME = "steam_catalog.json"
CATALOG_VERSION = 2
APP_LIST_URL = "https://api.steampowered.com/IStoreService/GetAppList/v1/"
TOP_ACHIEVEMENTS_URL = "https://api.steampowered.com/IPlayerService/GetTopAchievementsForGames/v1/"
STORE_ITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"
PAGE_SIZE = 50000
COUNT_BATCH = 100
COUNT_DELAY_SECONDS = 0.3       # ~3 requests a second: far below the Web API's daily limit
DETAILS_BATCH = 200             # GetItems answers 200 apps in well under a second
DETAILS_DELAY_SECONDS = 1.0     # v1.2.8: 0.5 s drew an HTTP 429 every two minutes
DETAILS_MAX_FAILURES = 8        # failed requests in a row before the details phase gives up
DETAILS_TTL_SECONDS = 24 * 3600  # store details (price, discount …) are asked again once a day
DETAILS_FRESH_FOR_FREE = 48 * 3600   # Free Packages trusts catalog prices this long
STORE_COUNTRY = "DE"
# v1.4.9: store details carry everything the Store search filters on (reviews, release date,
# platforms, tags, categories, developer/publisher). Apps answered before have version 0/1 and
# are asked once more – about 25 minutes for the whole catalog.
# v1.5.1: version 3 adds the supported languages (Free Packages fine filter).
DETAILS_VERSION = 3
TAGS_KEPT = 20                  # the store page shows 20 tags per app, ordered by votes
PLATFORM_WINDOWS, PLATFORM_MAC, PLATFORM_LINUX, PLATFORM_VR = 1, 2, 4, 8
CATEGORY_ACHIEVEMENTS = 22
CATEGORY_CARDS = 29

# EStoreAppType as GetItems answers it ("type"); -1 = Steam has no store entry for the app
KIND_NO_STORE = -1
KIND_OTHER = 99         # v4.0.6: the Store has it but names no type; never a game
KINDS = {0: "game", 1: "demo", 2: "mod", 3: "movie", 4: "dlc", 5: "guide", 6: "software",
         7: "video", 8: "series", 9: "episode", 10: "hardware", 11: "music", 12: "beta",
         13: "tool", 14: "advertising"}
# the type words /api/appdetails uses (Free Packages' base-game check knows these)
APPDETAILS_TYPES = {0: "game", 1: "demo", 2: "mod", 3: "video", 4: "dlc", 6: "application",
                    7: "video", 8: "series", 9: "episode", 10: "hardware", 11: "music",
                    12: "beta", 13: "tool", 14: "advertising"}
REFRESH_AFTER_SECONDS = 24 * 3600
OVERLAP_SECONDS = 3600          # ask a little further back than the last run, nothing slips through

PHASE_IDLE = "idle"
PHASE_LIST = "list"
PHASE_DETAILS = "details"
PHASE_COUNTS = "counts"
PHASE_DONE = "done"
ERR_NO_KEY = "no_key"
ERR_NETWORK = "network"


class CatalogError(Exception):
    """Steam could not be asked (network error, invalid key …)."""


@dataclass(slots=True)   # 300,000 of them stay in memory (v2.0.2)
class CatalogApp(catalog_part.Facts):
    name: str = ""
    modified: int = 0
    achievements: Optional[int] = None   # None = not asked yet, 0 = no achievements
    # store details (v1.2.0) – details_at 0 = not asked yet
    kind: Optional[int] = None           # EStoreAppType, KIND_NO_STORE = no store entry
    free: bool = False                   # free to play / always free
    price: int = -1                      # cheapest purchase option in cents (-1 = none shown)
    discount: int = 0                    # its discount in percent (100 = giveaway)
    package: int = 0                     # its package (SubID)
    parent: int = 0                      # base game of a DLC / demo / soundtrack
    store_ach: Optional[bool] = None     # the store page lists "Steam Achievements"
    cards: bool = False                  # the store page lists "Steam Trading Cards"
    details_at: float = 0.0
    # v1.4.5: "Coming soon" (None = details from before v1.4.5, not asked yet). Steam calls
    # thousands of never-released games "free" – there is nothing to add to an account yet.
    coming_soon: Optional[bool] = None
    # v1.4.9: what the Store search filters on (dv = DETAILS_VERSION of the answer)
    orig: int = -1                       # price before the discount in cents (-1 = none shown)
    released: int = 0                    # Steam release date (Unix time, 0 = unknown)
    rv_pct: int = -1                     # positive reviews in percent (-1 = no reviews)
    rv_count: int = 0                    # number of reviews
    platforms: int = 0                   # PLATFORM_* bits
    deck: int = 0                        # Steam Deck: 0 unknown, 1 unsupported, 2 playable, 3 verified
    tags: tuple = ()                     # tag IDs, most voted first
    cats: tuple = ()                     # store category IDs (players, features, controller)
    dev: str = ""                        # developers, comma separated
    pub: str = ""                        # publishers, comma separated
    langs: tuple = ()                    # v1.5.1: ELanguage numbers the app supports at all
    audio: tuple = ()                    # … and those with full audio
    dv: int = 0

    @property
    def kind_name(self) -> str:
        return kind_name(self.kind)


def kind_name(kind: Optional[int]) -> str:
    if kind is None:
        return "unknown"
    return "no_store" if kind == KIND_NO_STORE else KINDS.get(kind, "other")


def _app_to_json(e: CatalogApp) -> dict:
    """Only what is known: an app without store details stays three keys long (the file is big)."""
    out: dict[str, Any] = {"ach": e.achievements, "modified": e.modified, "name": e.name}
    if e.details_at:
        out["details_at"] = round(e.details_at)
        out["kind"] = e.kind
        if e.kind is not None and e.kind >= 0:
            out["store_ach"] = e.store_ach
            if e.free:
                out["free"] = True
            if e.cards:
                out["cards"] = True
            if e.price >= 0:
                out["price"] = e.price
            if e.discount:
                out["discount"] = e.discount
            if e.package:
                out["package"] = e.package
            if e.parent:
                out["parent"] = e.parent
            if e.coming_soon is not None:
                out["soon"] = e.coming_soon
            if e.dv:
                out["dv"] = e.dv
            if e.orig >= 0 and e.orig != e.price:
                out["orig"] = e.orig
            if e.released:
                out["rel"] = e.released
            if e.rv_pct >= 0:
                out["rvp"] = e.rv_pct
                out["rvn"] = e.rv_count
            if e.platforms:
                out["plat"] = e.platforms
            if e.deck:
                out["deck"] = e.deck
            if e.tags:
                out["tags"] = list(e.tags)
            if e.cats:
                out["cats"] = list(e.cats)
            if e.dev:
                out["dev"] = e.dev
            if e.pub:
                out["pub"] = e.pub
            if e.langs:
                out["langs"] = list(e.langs)
            if e.audio:
                out["audio"] = list(e.audio)
    return out


def _ints(raw: Any) -> tuple:
    out = []
    for v in raw if isinstance(raw, list) else []:
        try:
            out.append(int(v))
        except (TypeError, ValueError):
            pass
    return tuple(out)


# the values of an entry that many apps have in common (a price, a set of languages, a publisher)
_SHARED_FIELDS = ("modified", "price", "orig", "package", "parent", "released", "rv_count", "details_at",
                  "tags", "cats", "langs", "audio", "dev", "pub")


def _share(entry: CatalogApp, pool: dict) -> CatalogApp:
    """v2.0.2: equal values lie in memory once, not once per app (saves about 200 MB for all of Steam)."""
    for name in _SHARED_FIELDS:
        value = getattr(entry, name)
        if type(value) is tuple:
            value = tuple([pool.setdefault(v, v) for v in value])
        # 1 == 1.0: a time must not come back as a whole number from another field
        setattr(entry, name, pool.setdefault((value,) if type(value) is float else value, value))
    return entry


def _app_from_json(val: dict) -> CatalogApp:
    ach = val.get("ach")
    kind = val.get("kind")
    store_ach = val.get("store_ach")
    soon = val.get("soon")
    return CatalogApp(
        str(val.get("name") or ""), int(val.get("modified") or 0), None if ach is None else max(0, int(ach)),
        kind=None if kind is None else int(kind), free=val.get("free") is True,
        price=int(val.get("price", -1) if val.get("price") is not None else -1),
        discount=int(val.get("discount") or 0), package=int(val.get("package") or 0),
        parent=int(val.get("parent") or 0), store_ach=store_ach if isinstance(store_ach, bool) else None,
        cards=val.get("cards") is True, details_at=float(val.get("details_at") or 0.0),
        coming_soon=soon if isinstance(soon, bool) else None,
        orig=int(val["orig"]) if isinstance(val.get("orig"), int) else -1,
        released=int(val.get("rel") or 0) if isinstance(val.get("rel"), int) else 0,
        rv_pct=int(val["rvp"]) if isinstance(val.get("rvp"), int) else -1,
        rv_count=int(val.get("rvn") or 0) if isinstance(val.get("rvn"), int) else 0,
        platforms=int(val.get("plat") or 0) if isinstance(val.get("plat"), int) else 0,
        deck=int(val.get("deck") or 0) if isinstance(val.get("deck"), int) else 0,
        tags=_ints(val.get("tags")), cats=_ints(val.get("cats")),
        dev=str(val.get("dev") or ""), pub=str(val.get("pub") or ""),
        langs=_ints(val.get("langs")), audio=_ints(val.get("audio")),
        dv=int(val.get("dv") or 0) if isinstance(val.get("dv"), int) else 0)


def load_gently(path: Path) -> "SteamCatalog":
    """Read the catalog on a background thread while the window stays usable."""
    collecting = gc.isenabled()
    gc.disable()   # a million new objects: every full pass would stop all threads
    try:
        cat = SteamCatalog(path, gentle=True)
        gc.freeze()   # they stay for the whole run: later passes need not look at them again
        return cat
    finally:
        if collecting:
            gc.enable()


class SteamCatalog:
    """``steam_catalog.json``: ``{"apps": {"<appid>": {"ach": …, "modified": …, "name": …}}, …}``."""

    def __init__(self, path: Optional[Path], gentle: bool = False) -> None:
        """``gentle``: for a background thread, pauses often so that the window stays usable."""
        self.path = path
        self.apps: dict[int, CatalogApp] = {}
        self.synced_at = 0.0          # start time of the last complete app-list run
        self.complete = False         # the app list was read to the end at least once
        self.resume_appid = 0         # where an interrupted app-list run goes on
        self._dirty = False
        self._touched: set[int] = set()   # v2.0.2: entries changed since the last save
        self._read_as: Optional[tuple] = None     # how much of it lies in memory; None: nothing was read
        if path is None:
            return
        self._read_as = catalog_part.current()
        part = None if catalog_part.keeps_everything() else catalog_part.DiskApps(path, _app_from_json)
        pool: dict = {}   # equal values lie in memory once

        def make(val: Any) -> Any:
            if not isinstance(val, dict):
                return None
            entry = _app_from_json(val)
            if part is None:
                return _share(entry, pool)
            core = catalog_part.Core(entry)
            for name in ("price", "package", "rv_count", "achievements"):
                value = getattr(core, name)
                setattr(core, name, pool.setdefault(value, value))
            core.details_at = pool.setdefault((core.details_at,), core.details_at)
            return core

        try:
            raw, apps = cache_store.load_map(path, "apps", make, key_of=int, gentle=gentle)
            self.synced_at = float(raw.get("synced_at") or 0.0)
            self.complete = bool(raw.get("complete", False))
            self.resume_appid = int(raw.get("resume_appid") or 0)
            apps = {appid: apps[appid] for appid in sorted(apps)}
        except (ValueError, TypeError, AttributeError):
            apps, self.synced_at, self.complete, self.resume_appid = {}, 0.0, False, 0
        if part is None:
            self.apps = apps
        else:
            part.core = apps
            self.apps = part

    @property
    def core(self) -> dict:
        """Every app with the values that are always in memory (:class:`catalog_part.Core`): for
        counting and sorting out. The names of paid apps can be missing here."""
        return self.apps.core if isinstance(self.apps, catalog_part.DiskApps) else self.apps

    def fits_memory(self) -> bool:
        """Lies in memory the way the settings want it now."""
        return self._read_as is None or self._read_as == catalog_part.current()

    def each(self, words: tuple = ()) -> Any:
        """``(appid, entry)`` of every app; the update thread may add apps meanwhile."""
        return self.apps.each(words) if isinstance(self.apps, catalog_part.DiskApps) else list(self.apps.items())

    # -- reading ---------------------------------------------------------------------------
    def achievement_totals(self) -> dict[int, int]:
        """Every app on Steam that has achievements -> how many."""
        return {a: e.achievements for a, e in list(self.core.items()) if e.achievements}

    def known_counts(self) -> dict[int, int]:
        """Every app whose achievement count is known (also 0) – for the Free Packages cache."""
        return {a: e.achievements for a, e in list(self.core.items()) if e.achievements is not None}

    def needs_counts(self) -> list[int]:
        """Apps whose achievement count is still unknown – except those the store says have none."""
        return sorted(a for a, e in list(self.core.items()) if e.achievements is None and e.store_ach is not False)

    def needs_details(self, now: Optional[float] = None) -> list[int]:
        """Apps whose store details are missing (first) or older than a day (after them, oldest first)."""
        stamp = time.time() if now is None else now
        # v1.4.5: free apps whose release state is unknown (details from before v1.4.5) count
        # as never asked – Free Packages leaves them out until it is known.
        never = sorted(a for a, e in list(self.core.items())
                       if not e.details_at or (e.free_now and e.coming_soon is None))
        # v1.4.9 / v1.5.1: store apps answered by an older version lack some fields
        upgrade = sorted(a for a, e in list(self.core.items())
                         if e.details_at and e.kind is not None and e.kind >= 0 and e.dv < DETAILS_VERSION
                         and not (e.free_now and e.coming_soon is None)
                         and stamp - e.details_at <= DETAILS_TTL_SECONDS)
        old = sorted((e.details_at, a) for a, e in list(self.core.items())
                     if e.details_at and stamp - e.details_at > DETAILS_TTL_SECONDS
                     and not (e.free_now and e.coming_soon is None))
        return never + upgrade + [a for _, a in old]

    def profile_candidates(self) -> dict[int, int]:
        """Apps the Steam-profile check should visit -> their achievement count.

        v1.2.8: also apps the store says have achievements whose count is not known yet
        (value 1 = "some"); before, the check stayed on the own library until every count
        was in. Store apps without achievements are left out.
        """
        out: dict[int, int] = {}
        for a, e in list(self.core.items()):   # the update thread may add demos meanwhile
            if e.store_ach is False:
                continue
            if e.achievements:
                out[a] = e.achievements
            elif e.achievements is None and e.store_ach:
                out[a] = 1
        return out

    def app_info(self, appid: int, now: Optional[float] = None, max_age: float = DETAILS_FRESH_FOR_FREE):
        """The store details of one app as Free Packages' ``AppInfo`` (None = unknown or too old)."""
        from .store_userdata import AppInfo   # late import: store_userdata does not import this module
        entry = self.apps.get(appid)
        stamp = time.time() if now is None else now
        if entry is None or entry.kind is None or not entry.details_at or stamp - entry.details_at > max_age:
            return None
        if entry.kind == KIND_NO_STORE:
            return None   # GetItems knows nothing: let the store page explain why
        price_text = f"{entry.price / 100:.2f}" if entry.price >= 0 else ""
        return AppInfo(ok=True, type=APPDETAILS_TYPES.get(entry.kind, "other"), parent=entry.parent,
                       parent_name=self.apps[entry.parent].name if entry.parent in self.apps else "",
                       checked_at=entry.details_at, is_free=True if entry.free else False,
                       discount=entry.discount, price_final=entry.price, price_text=price_text)

    def is_due(self, now: Optional[float] = None, refresh_after: Optional[float] = REFRESH_AFTER_SECONDS) -> bool:
        """True when the catalog was never finished, something is still missing or the last update is a day old.

        v1.3.1: ``refresh_after`` comes from the cache rule in the settings (``None`` = "never": a
        finished catalog is only updated by hand, an unfinished one is still completed).
        """
        stamp = time.time() if now is None else now
        if not self.complete or bool(self.needs_counts()) or bool(self.needs_details(stamp)):
            return True
        return refresh_after is not None and stamp - self.synced_at > refresh_after

    # -- writing ---------------------------------------------------------------------------
    def merge_app(self, appid: int, name: str, modified: int) -> bool:
        """Add or update one app from the app list. Returns True if it is new or changed."""
        entry = self.apps.get(appid)
        if entry is not None and entry.modified == modified and entry.name == name:
            return False
        if entry is None:
            entry = self.apps[appid] = CatalogApp(name, modified, None)
        elif entry.modified != modified:
            entry.name, entry.modified = name, modified        # changed: count and look again
            entry.achievements, entry.details_at = None, 0.0
        else:
            entry.name = name
        self._touch(appid, entry)
        return True

    def _touch(self, appid: int, entry: Optional[CatalogApp] = None) -> None:
        """The entry was changed: the next save writes it."""
        if isinstance(self.apps, catalog_part.DiskApps):
            self.apps.pin(appid, self.apps[appid] if entry is None else entry)
        self._touched.add(appid)
        self._dirty = True

    def set_count(self, appid: int, count: int) -> None:
        entry = self.apps.setdefault(appid, CatalogApp())
        entry.achievements = max(0, int(count))
        self._touch(appid, entry)

    def set_details(self, appid: int, item: dict, now: float) -> list[int]:
        """Store one GetItems answer. Returns the demo AppIDs it names (to add them to the catalog)."""
        entry = self.apps.setdefault(appid, CatalogApp())
        before = {name: getattr(entry, name) for name in _SHARED_FIELDS}
        demos = self._take_details(entry, item, now)
        for name, old in before.items():   # unchanged: keep the shared value, not a copy of it (v2.0.2)
            if getattr(entry, name) == old:
                setattr(entry, name, old)
        self._touch(appid, entry)
        return demos

    def _take_details(self, entry: CatalogApp, item: dict, now: float) -> list[int]:
        entry.details_at = now
        if int(item.get("success") or 0) != 1:
            entry.kind = KIND_NO_STORE
            entry.coming_soon = None
            entry.dv = DETAILS_VERSION
            return []
        try:
            entry.kind = int(item["type"]) if item.get("type") is not None else KIND_OTHER
        except (TypeError, ValueError):
            entry.kind = 0
        if item.get("name") and not entry.name:
            entry.name = str(item.get("name"))
        entry.free = item.get("is_free") is True
        release = item.get("release") if isinstance(item.get("release"), dict) else {}
        entry.coming_soon = release.get("is_coming_soon") is True
        best = item.get("best_purchase_option") if isinstance(item.get("best_purchase_option"), dict) else {}
        try:
            entry.price = int(best["final_price_in_cents"]) if "final_price_in_cents" in best else -1
        except (TypeError, ValueError):
            entry.price = -1
        try:
            entry.discount = int(best.get("discount_pct") or 0)
        except (TypeError, ValueError):
            entry.discount = 0
        try:
            entry.orig = int(best["original_price_in_cents"]) if "original_price_in_cents" in best else entry.price
        except (TypeError, ValueError):
            entry.orig = entry.price
        self._set_search_fields(entry, item, release)
        try:
            entry.package = int(best.get("packageid") or 0)
        except (TypeError, ValueError):
            entry.package = 0
        cats = item.get("categories") if isinstance(item.get("categories"), dict) else {}
        feature = {int(c) for c in cats.get("feature_categoryids") or [] if str(c).isdigit()}
        entry.store_ach = CATEGORY_ACHIEVEMENTS in feature
        entry.cards = CATEGORY_CARDS in feature
        if not entry.store_ach and entry.achievements is None:
            entry.achievements = 0     # the store says: none – no need to count
        related = item.get("related_items") if isinstance(item.get("related_items"), dict) else {}
        try:
            entry.parent = int(related.get("parent_appid") or 0)
        except (TypeError, ValueError):
            entry.parent = 0
        demos: list[int] = []
        for key in ("demo_appid", "standalone_demo_appid"):
            for raw in related.get(key) or []:
                try:
                    demos.append(int(raw))
                except (TypeError, ValueError):
                    pass
        return sorted(set(demos))

    @staticmethod
    def _set_search_fields(entry: CatalogApp, item: dict, release: dict) -> None:
        """v1.4.9: reviews, release date, platforms, tags, categories, developer and publisher."""
        entry.dv = DETAILS_VERSION
        try:
            entry.released = int(release.get("steam_release_date") or release.get("original_release_date") or 0)
        except (TypeError, ValueError):
            entry.released = 0
        reviews = item.get("reviews") if isinstance(item.get("reviews"), dict) else {}
        summary = reviews.get("summary_filtered") if isinstance(reviews.get("summary_filtered"), dict) else {}
        try:
            count = int(summary.get("review_count") or 0)
            entry.rv_count = count
            entry.rv_pct = int(summary.get("percent_positive") or 0) if count > 0 else -1
        except (TypeError, ValueError):
            entry.rv_count, entry.rv_pct = 0, -1
        plat = item.get("platforms") if isinstance(item.get("platforms"), dict) else {}
        bits = 0
        if plat.get("windows") is True:
            bits |= PLATFORM_WINDOWS
        if plat.get("mac") is True:
            bits |= PLATFORM_MAC
        if plat.get("steamos_linux") is True:
            bits |= PLATFORM_LINUX
        vr = plat.get("vr_support")
        if isinstance(vr, dict) and vr:
            bits |= PLATFORM_VR
        entry.platforms = bits
        try:
            entry.deck = int(plat.get("steam_deck_compat_category") or 0)
        except (TypeError, ValueError):
            entry.deck = 0
        tags = item.get("tags") if isinstance(item.get("tags"), list) else []
        ordered = sorted((t for t in tags if isinstance(t, dict)), key=lambda t: -int(t.get("weight") or 0))
        ids = _ints([t.get("tagid") for t in ordered]) or _ints(item.get("tagids"))
        entry.tags = ids[:TAGS_KEPT]
        cats = item.get("categories") if isinstance(item.get("categories"), dict) else {}
        all_cats: set[int] = set()
        for key in ("supported_player_categoryids", "feature_categoryids", "controller_categoryids"):
            all_cats.update(_ints(cats.get(key)))
        entry.cats = tuple(sorted(all_cats))
        basic = item.get("basic_info") if isinstance(item.get("basic_info"), dict) else {}

        def names(key: str) -> str:
            seen: list[str] = []
            for who in basic.get(key) or []:
                name = str(who.get("name") or "").strip() if isinstance(who, dict) else ""
                if name and name not in seen:
                    seen.append(name)
            return ", ".join(seen)

        entry.dev, entry.pub = names("developers"), names("publishers")
        # v1.5.1: interface, full audio or subtitles in a language count as "supported"
        langs: set[int] = set()
        audio: set[int] = set()
        for row in item.get("supported_languages") or []:
            if not isinstance(row, dict) or not isinstance(row.get("elanguage"), int) or row["elanguage"] < 0:
                continue
            if row.get("supported") or row.get("full_audio") or row.get("subtitles"):
                langs.add(row["elanguage"])
            if row.get("full_audio"):
                audio.add(row["elanguage"])
        entry.langs, entry.audio = tuple(sorted(langs)), tuple(sorted(audio))

    def add_found(self, appid: int) -> bool:
        """An app found through another one (a game's demo). True when it is new to the catalog."""
        if appid <= 0 or appid in self.apps:
            return False
        self.apps[appid] = CatalogApp()
        self._touch(appid)
        return True

    def take_live(self, items: dict[int, dict], now: float) -> tuple[list[int], bool]:
        """v1.8.4: store answers about apps Steam has just changed (:mod:`free_live`).

        Returns the entries to write with :meth:`save_apps`, and whether the list of free apps is another one now.
        """
        def free() -> set[int]:
            core = self.core
            return {a for a in items if a in core and core[a].free_now and core[a].coming_soon is False}

        dirty, before, taken = self._dirty, free(), []
        for appid, item in items.items():
            there = int(item.get("success") or 0) == 1
            if not there and appid not in self.apps:
                continue                    # tools, servers, depots: nothing the Store knows
            demos = self.set_details(appid, item, now)
            if there and item.get("name"):
                entry = self.apps[appid]
                entry.name = str(item["name"])
                self._touch(appid, entry)
            taken += [appid, *(d for d in demos if self.add_found(d))]
        self._dirty = dirty
        return taken, free() != before

    def save_apps(self, appids: list[int]) -> None:
        """Write only these entries (milliseconds); the whole catalog takes seconds."""
        if self.path is None or not appids:
            return
        rows = {a: _app_to_json(self.apps[a]) for a in appids if a in self.apps}
        try:
            if cache_store.save_entries(self.path, "apps", rows):
                return
        except OSError as exc:
            dlog_debug("catalog", f"live entries not saved: {exc}")
        self._dirty = True                  # the next save writes them

    def detach(self) -> None:
        """Never write this object to disk again ("rebuild" while an update still runs)."""
        self.path = None
        self._dirty = False
        self._touched.clear()

    def save(self, force: bool = False) -> None:
        """Write what changed since the last save; ``force`` compares and writes the whole catalog.

        v2.0.2: before, every save wrote all 300,000 entries as text into RAM first.
        """
        if (not self._dirty and not force) or self.path is None:
            return
        head = {
            "version": CATALOG_VERSION,
            "synced_at": round(self.synced_at, 1),
            "complete": self.complete,
            "resume_appid": self.resume_appid,
        }
        touched, self._touched = self._touched, set()
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            rows = {a: _app_to_json(self.apps[a]) for a in touched if a in self.apps}
            if force or not cache_store.save_entries(self.path, "apps", rows, head):
                cache_store.save(self.path, {**head, "apps": {str(a): _app_to_json(e) for a, e in self.apps.items()}})
            self._dirty = bool(self._touched)
            if isinstance(self.apps, catalog_part.DiskApps):
                self.apps.saved(touched - self._touched)
        except OSError as exc:
            self._touched |= touched   # the next save tries again
            dlog_debug("catalog", f"save failed: {exc}")


@dataclass
class CatalogProgress:
    phase: str = PHASE_IDLE
    done: int = 0           # list: apps read so far · counts: apps counted so far
    total: int = 0          # counts: apps to count (list: unknown -> 0)
    apps: int = 0           # apps in the catalog
    with_achievements: int = 0
    new_or_changed: int = 0
    error: str = ""

    @property
    def running(self) -> bool:
        return self.phase in (PHASE_LIST, PHASE_DETAILS, PHASE_COUNTS)


def _get_json(url: str, opener: Callable[..., Any], timeout: float = 60) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        raise CatalogError(f"HTTP {exc.code}") from exc
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        raise CatalogError(str(exc)) from exc


def fetch_app_list_page(api_key: str, last_appid: int, if_modified_since: int,
                        opener: Callable[..., Any] = urllib.request.urlopen) -> tuple[list[dict], bool, int]:
    """One page of ``GetAppList``: ``(apps, have_more, last_appid)``."""
    params = {"key": api_key, "include_games": "true", "include_dlc": "true", "include_software": "true",
              "include_videos": "true", "include_hardware": "true",
              "max_results": str(PAGE_SIZE), "last_appid": str(max(0, last_appid))}
    if if_modified_since > 0:
        params["if_modified_since"] = str(if_modified_since)
    data = _get_json(APP_LIST_URL + "?" + urllib.parse.urlencode(params), opener)
    resp = data.get("response") or {}
    apps = [a for a in resp.get("apps") or [] if isinstance(a, dict)]
    last = int(resp.get("last_appid") or (apps[-1].get("appid") if apps else last_appid) or 0)
    return apps, bool(resp.get("have_more_results")), last


def fetch_counts(api_key: str, steam_id: str, appids: list[int],
                 opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, int]:
    """Achievement counts for up to 100 apps. Apps Steam leaves out have none (0)."""
    params: list[tuple[str, str]] = [("key", api_key), ("steamid", steam_id), ("max_achievements", "1")]
    params += [(f"appids[{i}]", str(a)) for i, a in enumerate(appids)]
    data = _get_json(TOP_ACHIEVEMENTS_URL + "?" + urllib.parse.urlencode(params), opener, timeout=30)
    out = {a: 0 for a in appids}
    for game in (data.get("response") or {}).get("games") or []:
        try:
            aid = int(game.get("appid"))
        except (TypeError, ValueError):
            continue
        if aid in out:
            out[aid] = max(0, int(game.get("total_achievements") or 0))
    return out


def fetch_store_items(appids: list[int], opener: Callable[..., Any] = urllib.request.urlopen,
                      country: str = STORE_COUNTRY) -> dict[int, dict]:
    """Store details of up to 200 apps (no key). Apps Steam leaves out come back as ``{"success": 0}``."""
    req = {"ids": [{"appid": a} for a in appids],
           "context": {"language": "english", "country_code": country},
           "data_request": {"include_basic_info": True, "include_release": True, "include_reviews": True,
                            "include_platforms": True, "include_tag_count": TAGS_KEPT,
                            "include_supported_languages": True}}
    url = STORE_ITEMS_URL + "?" + urllib.parse.urlencode({"input_json": json.dumps(req, separators=(",", ":"))})
    data = _get_json(url, opener, timeout=60)
    items = (data.get("response") or {}).get("store_items") or []
    out: dict[int, dict] = {a: {"success": 0} for a in appids}
    for pos, item in enumerate(items):
        if not isinstance(item, dict):
            continue
        aid = item.get("appid") or item.get("id")
        try:
            aid = int(aid) if aid else appids[pos]   # unknown apps come back without an id, in order
        except (TypeError, ValueError, IndexError):
            continue
        if aid in out:
            out[aid] = item
    return out


def update(catalog: SteamCatalog, api_key: str, steam_id: str, *,
           opener: Callable[..., Any] = urllib.request.urlopen,
           on_progress: Optional[Callable[[CatalogProgress], None]] = None,
           should_stop: Callable[[], bool] = lambda: False,
           sleep: Callable[[float], None] = time.sleep,
           count_delay: float = COUNT_DELAY_SECONDS,
           details_delay: float = DETAILS_DELAY_SECONDS,
           now: Optional[float] = None) -> CatalogProgress:
    """Bring the catalog up to date: new/changed apps from the app list, then their counts.

    Saves as it goes, so an interrupted run goes on where it stopped next time.
    """
    key, sid = (api_key or "").strip(), (steam_id or "").strip()
    prog = CatalogProgress(apps=len(catalog.apps), with_achievements=len(catalog.achievement_totals()))
    if len(key) != 32 or not sid.isdigit():
        prog.error = ERR_NO_KEY
        prog.phase = PHASE_DONE
        if on_progress:
            on_progress(prog)
        return prog

    def report() -> None:
        prog.apps = len(catalog.apps)
        if on_progress:
            on_progress(prog)

    started = time.time() if now is None else now
    # 1. app list: everything (first run / interrupted run) or only what changed since last time
    prog.phase = PHASE_LIST
    report()
    since = int(catalog.synced_at - OVERLAP_SECONDS) if catalog.complete and catalog.synced_at > 0 else 0
    last = catalog.resume_appid if not catalog.complete else 0
    try:
        while not should_stop():
            apps, more, last = fetch_app_list_page(key, last, since, opener)
            for row in apps:
                try:
                    appid = int(row.get("appid"))
                except (TypeError, ValueError):
                    continue
                if catalog.merge_app(appid, str(row.get("name") or ""), int(row.get("last_modified") or 0)):
                    prog.new_or_changed += 1
                prog.done += 1
            if not more or not apps:
                catalog.complete = True
                catalog.synced_at = started
                catalog.resume_appid = 0
                catalog._dirty = True   # the time of this run, even when nothing changed
                catalog.save()
                break
            if not catalog.complete:
                catalog.resume_appid = last
                catalog._dirty = True
            catalog.save()
            report()
    except CatalogError as exc:
        dlog_debug("catalog", f"app list: {exc}")
        catalog.save()
        prog.error = ERR_NETWORK
        prog.phase = PHASE_DONE
        report()
        return prog
    if should_stop():
        catalog.save()
        prog.phase = PHASE_DONE
        report()
        return prog

    clock = (lambda: now) if now is not None else time.time

    def run_counts() -> None:
        """Achievement counts of every app not counted yet (store apps without achievements are skipped)."""
        todo = catalog.needs_counts()
        if not todo:
            return
        prog.phase, prog.done, prog.total = PHASE_COUNTS, 0, len(todo)
        report()
        failures = 0
        i = 0
        while i < len(todo) and not should_stop():
            chunk = todo[i:i + COUNT_BATCH]
            try:
                counts = fetch_counts(key, sid, chunk, opener)
            except CatalogError as exc:
                dlog_debug("catalog", f"counts: {exc}")
                failures += 1
                if failures >= 5:
                    prog.error = ERR_NETWORK
                    break
                sleep(60.0 if "429" in str(exc) else 10.0 * failures)
                continue
            failures = 0
            for appid, count in counts.items():
                catalog.set_count(appid, count)
            i += len(chunk)
            prog.done = i
            if (i // COUNT_BATCH) % 20 == 0:
                catalog.save()
            prog.with_achievements = len(catalog.achievement_totals())
            report()
            sleep(count_delay)
        catalog.save()
        prog.with_achievements = len(catalog.achievement_totals())

    # 2. v1.2.8: achievement counts FIRST – the Steam-profile check waits for them. Before
    #    v1.2.8 they came after the store details of all ~300,000 apps, which a few HTTP 429
    #    (or the daily refresh of those details) kept from ever finishing.
    run_counts()
    if should_stop():
        prog.phase = PHASE_DONE
        report()
        return prog
    count_error, prog.error = prog.error, ""

    # 3. store details: kind, price, base game, demos, achievements / cards (no key needed).
    #    Apps never asked come before apps whose details are only old.
    todo = catalog.needs_details(clock())
    prog.phase, prog.done, prog.total = PHASE_DETAILS, 0, len(todo)
    report()
    failures = 0
    pos = 0
    while pos < len(todo) and not should_stop():
        chunk = todo[pos:pos + DETAILS_BATCH]
        try:
            answers = fetch_store_items(chunk, opener)
        except CatalogError as exc:
            dlog_debug("catalog", f"details: {exc}")
            failures += 1
            if failures >= DETAILS_MAX_FAILURES:
                prog.error = ERR_NETWORK
                break
            # v1.2.8: a 429 slows down (1, 2, 3 … minutes) instead of ending the run after five
            sleep(min(300.0, 60.0 * failures) if "429" in str(exc) else 10.0 * failures)
            continue
        failures = 0
        stamp = clock()
        for appid, item in answers.items():
            for demo in catalog.set_details(appid, item, stamp):
                if catalog.add_found(demo):
                    todo.append(demo)          # demos the app list leaves out
                    prog.total += 1
                    prog.new_or_changed += 1
        pos += len(chunk)
        prog.done = pos
        if (pos // DETAILS_BATCH) % 25 == 0:
            catalog.save()
        report()
        sleep(details_delay)
    catalog.save()
    details_error = prog.error
    if should_stop():
        prog.phase = PHASE_DONE
        report()
        return prog

    # 4. counts of the apps the details found (demos, store apps that changed)
    prog.error = ""
    run_counts()
    prog.error = prog.error or details_error or count_error
    prog.phase = PHASE_DONE
    report()
    return prog


def merge_into_free_cache(counts: dict[int, int], achievements: dict[int, int]) -> int:
    """Copy known counts into the Free Packages cache (only where it has none). Returns how many."""
    added = 0
    for appid, count in counts.items():
        if appid not in achievements:
            achievements[appid] = count
            added += 1
    return added


def list_seconds_left(prog: CatalogProgress) -> float:
    """Rough rest of the running phase (the app list itself takes about a minute)."""
    if prog.phase == PHASE_DETAILS:
        return max(0, prog.total - prog.done) / DETAILS_BATCH * (DETAILS_DELAY_SECONDS + 0.8)
    if prog.phase == PHASE_COUNTS:
        batches = max(0, prog.total - prog.done) / COUNT_BATCH
        return batches * (COUNT_DELAY_SECONDS + 0.7)
    return 60.0 if prog.phase == PHASE_LIST else 0.0


# -- other tabs reading from the catalog (v1.2.0) ------------------------------------------

FREE_KINDS = {"games": 0, "demos": 1, "mods": 2, "dlc": 4, "software": 6, "soundtracks": 11}


def free_candidates(catalog: SteamCatalog, kinds: set[int], *, only_achievements: bool = False,
                    only_cards: bool = False, term: str = "", now: Optional[float] = None,
                    max_age: float = DETAILS_FRESH_FOR_FREE) -> list[tuple[int, int, str]]:
    """Apps the catalog knows to cost nothing right now: ``[(appid, package, name), …]`` sorted 0 to ∞.

    Free Packages adds them to its list next to the store search (free DLC that the search
    hides, -100 % giveaways …). Only fresh store details count – prices change.
    v1.4.5: unreleased apps ("Coming soon") and apps whose release state is not known yet are
    left out – Steam calls them free, but there is no licence to add (4,600+ in Tobias' catalog).
    """
    stamp = time.time() if now is None else now
    needle = (term or "").strip().lower()
    out: list[tuple[int, int, str]] = []
    core = catalog.core
    for appid in sorted(core):
        e = core[appid]
        if e.kind not in kinds or not e.free_now or not e.details_at or stamp - e.details_at > max_age:
            continue
        if e.coming_soon is not False:
            continue
        if only_achievements and not e.store_ach:
            continue
        if only_cards and not e.cards:
            continue
        if needle and needle not in e.name.lower():
            continue
        out.append((appid, e.package if e.price == 0 else 0, e.name))
    return out


@dataclass
class CatalogStats:
    apps: int = 0
    with_details: int = 0
    by_kind: dict = None            # kind name -> number of apps
    free_now: int = 0
    free_to_play: int = 0
    giveaways: int = 0              # -100 % right now
    discounted: int = 0
    with_achievements: int = 0
    achievements_total: int = 0
    with_cards: int = 0
    owned: int = 0
    owned_with_achievements: int = 0
    synced_at: float = 0.0


def stats(catalog: SteamCatalog, owned: Optional[set[int]] = None) -> CatalogStats:
    """Numbers for the catalog statistics window."""
    mine = owned or set()
    st = CatalogStats(apps=len(catalog.apps), by_kind={}, synced_at=catalog.synced_at)
    for appid, e in list(catalog.core.items()):
        name = kind_name(e.kind)
        st.by_kind[name] = st.by_kind.get(name, 0) + 1
        if e.details_at:
            st.with_details += 1
        if e.free_now and e.coming_soon is not True:   # v1.4.5: unreleased apps are not "free now"
            st.free_now += 1
        if e.free and e.kind is not None and e.kind >= 0:
            st.free_to_play += 1
        if e.discount >= 100 and e.price == 0:
            st.giveaways += 1
        elif e.discount > 0:
            st.discounted += 1
        if e.achievements:
            st.with_achievements += 1
            st.achievements_total += e.achievements
        if e.cards:
            st.with_cards += 1
        if appid in mine:
            st.owned += 1
            if e.achievements:
                st.owned_with_achievements += 1
    st.by_kind = dict(sorted(st.by_kind.items(), key=lambda kv: (-kv[1], kv[0])))
    return st
