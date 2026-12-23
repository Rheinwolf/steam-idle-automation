"""Store search (v3.9.2): ask the cached Steam catalog anything, offline.

The whole Steam catalog (:mod:`catalog`) already knows every app with its kind, price,
discount, achievements, trading cards – and since v3.9.2 also reviews, release date,
platforms, Steam Deck status, tags, categories, developer and publisher. This module turns
that into a search engine, like a small SteamDB on the own PC:

* :class:`Query` – the filters of the search form (saved in ``config.json``).
* :func:`parse_text` – a search line that understands ``key op value`` words in English and
  German, e.g. ``ach>=5000 owned:no -tag:horror`` or ``trophäen>=5000 besitz:nein``.
* :func:`search` – runs both over the catalog, sorts, returns :class:`Hit` rows.
* :data:`PRESETS` – ready-made searches (most achievements, giveaways, cheapest games that
  raise the game count …).
* :class:`TagNames` – tag and category names (Steam's own words, cached once a week).

Nothing here talks to Tk; the Flutter app has the same rules in ``lib/core/store_search.dart``.
"""

from __future__ import annotations

import csv
import json
import re
import time
import urllib.request
from dataclasses import dataclass, field, fields
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import cache_store
from .game_facts import BEAT, KINDS as FACT_KINDS, PROTON, GameFacts
from .protondb import RANK, Rating
from .catalog import (DETAILS_VERSION, KIND_NO_STORE, KINDS, PLATFORM_LINUX, PLATFORM_MAC, PLATFORM_VR,
                      PLATFORM_WINDOWS, CatalogApp, SteamCatalog)

TAGS_FILE = "steam_tags.json"
TAG_LIST_URL = "https://api.steampowered.com/IStoreService/GetTagList/v1/?language={lang}"
CATEGORY_URL = "https://store.steampowered.com/actions/ajaxgetstorecategories"
TAGS_TTL_SECONDS = 7 * 24 * 3600
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SteamIdleAutomation"

TRI = ("any", "only", "hide")          # three-way switches: don't care / only these / hide these
DECK = ("any", "playable", "verified")
PROTON_MIN = ("any", "native", "platinum", "gold", "silver", "bronze")     # this rating or better
SORTS = ("relevance", "appid", "name", "kind", "ach", "price", "orig", "discount", "ppa", "reviews",
         "votes", "released", "deck", "beat", "proton", "dev", "pub")
COLUMNS = ("appid", "name", "kind", "ach", "price", "orig", "discount", "ppa", "reviews", "votes",
           "released", "platforms", "deck", "beat", "proton", "cards", "tags", "dev", "pub", "owned")
DEFAULT_COLUMNS = ("appid", "name", "kind", "ach", "price", "discount", "ppa", "reviews", "released", "deck", "beat",
                   "proton", "tags", "owned")
OLD_DEFAULT_COLUMNS = ("appid", "name", "kind", "ach", "price", "discount", "ppa", "reviews", "released", "tags",
                       "owned")                    # until v4.3.2; who never chose columns gets the new ones once
KIND_KEYS = tuple(KINDS.values()) + ("no_store", "unknown")

# words of the search line -> field (English, German and a few short forms)
_ALIASES = {
    "ach": "ach", "achievements": "ach", "achievement": "ach", "erfolge": "ach", "erfolg": "ach",
    "trophäen": "ach", "trophaeen": "ach", "trophies": "ach", "trophy": "ach", "a": "ach",
    "price": "price", "preis": "price", "p": "price", "€": "price",
    "orig": "orig", "original": "orig", "listenpreis": "orig", "normalpreis": "orig",
    "discount": "discount", "rabatt": "discount", "sale": "discount", "d": "discount",
    "reviews": "reviews", "review": "reviews", "rating": "reviews", "bewertung": "reviews",
    "bewertungen": "reviews", "positiv": "reviews", "r": "reviews",
    "votes": "votes", "stimmen": "votes", "anzahl": "votes", "reviewcount": "votes",
    "year": "year", "jahr": "year", "released": "date", "release": "date", "erschienen": "date", "datum": "date",
    "ppa": "ppa", "proerfolg": "ppa", "pro_erfolg": "ppa", "cent_pro_erfolg": "ppa",
    "appid": "appid", "id": "appid",
    "type": "type", "typ": "type", "art": "type", "kind": "type",
    "tag": "tag", "tags": "tag", "genre": "tag",
    "cat": "cat", "category": "cat", "kategorie": "cat", "feature": "cat",
    "dev": "dev", "developer": "dev", "entwickler": "dev",
    "pub": "pub", "publisher": "pub", "verlag": "pub", "herausgeber": "pub",
    "os": "os", "platform": "os", "plattform": "os", "system": "os",
    "deck": "deck", "steamdeck": "deck",
    "beat": "beat", "playthrough": "beat", "length": "beat", "durchspielzeit": "beat", "durchspielen": "beat",
    "spiellänge": "beat", "spiellaenge": "beat", "hltb": "beat",
    "proton": "proton", "protondb": "proton",
    "cards": "cards", "karten": "cards", "sammelkarten": "cards",
    "owned": "owned", "besitz": "owned", "bibliothek": "owned", "library": "owned", "mine": "owned",
    "free": "free", "gratis": "free", "kostenlos": "free",
    "f2p": "f2p", "freetoplay": "f2p",
    "soon": "soon", "demnächst": "soon", "demnaechst": "soon", "comingsoon": "soon", "unreleased": "soon",
    "vr": "vr",
    "name": "name", "titel": "name", "title": "name",
}
_KIND_WORDS = {
    "game": "game", "games": "game", "spiel": "game", "spiele": "game",
    "demo": "demo", "demos": "demo", "mod": "mod", "mods": "mod",
    "dlc": "dlc", "dlcs": "dlc", "zusatzinhalt": "dlc",
    "software": "software", "app": "software", "programm": "software", "tool": "tool", "tools": "tool",
    "video": "video", "videos": "video", "movie": "movie", "film": "movie",
    "series": "series", "serie": "series", "episode": "episode",
    "hardware": "hardware", "music": "music", "soundtrack": "music", "soundtracks": "music", "musik": "music",
    "beta": "beta", "guide": "guide", "advertising": "advertising",
}
_PROTON_WORDS = {"native": "native", "nativ": "native", "platinum": "platinum", "platin": "platinum", "gold": "gold",
                 "silver": "silver", "silber": "silver", "bronze": "bronze", "borked": "borked", "kaputt": "borked",
                 "pending": "pending", "none": "none", "keine": "none", "unknown": "unknown", "unbekannt": "unknown"}
_YES = {"yes", "ja", "y", "j", "1", "true", "on", "an", "only", "nur"}
_NO = {"no", "nein", "n", "0", "false", "off", "aus", "hide", "nicht"}
_TOKEN = re.compile(r'(-?)([^\s:<>=!"]+)?\s*(>=|<=|!=|>|<|=|:)\s*("[^"]*"|\S*)|"([^"]*)"|(\S+)')

# store categories that everyone knows by a short word (cat:coop …)
CATEGORY_WORDS = {
    "single": 2, "singleplayer": 2, "einzelspieler": 2, "multi": 1, "multiplayer": 1, "mehrspieler": 1,
    "mmo": 20, "pvp": 49, "onlinepvp": 36, "coop": 9, "koop": 9, "onlinecoop": 38, "onlinekoop": 38,
    "lancoop": 48, "splitscreen": 24, "couch": 39, "crossplatform": 27, "achievements": 22, "erfolge": 22,
    "cards": 29, "karten": 29, "workshop": 30, "cloud": 23, "controller": 28, "fullcontroller": 28,
    "partialcontroller": 18, "vronly": 54, "vrsupport": 31, "inapp": 35, "mikrotransaktionen": 35,
    "leaderboards": 25, "stats": 15, "remoteplay": 44, "familysharing": 62, "familienbibliothek": 62,
    "vac": 8, "leveleditor": 17, "hdr": 61, "timeline": 63, "captions": 13, "commentary": 14,
}
FALLBACK_CATEGORY_NAMES = {
    1: "Multi-player", 2: "Single-player", 8: "Valve Anti-Cheat enabled", 9: "Co-op", 13: "Captions available",
    14: "Commentary available", 15: "Stats", 17: "Includes level editor", 18: "Partial Controller Support",
    20: "MMO", 22: "Steam Achievements", 23: "Steam Cloud", 24: "Shared/Split Screen", 25: "Steam Leaderboards",
    27: "Cross-Platform Multiplayer", 28: "Full controller support", 29: "Steam Trading Cards",
    30: "Steam Workshop", 31: "VR Support", 35: "In-App Purchases", 36: "Online PvP", 37: "Shared/Split Screen PvP",
    38: "Online Co-op", 39: "Shared/Split Screen Co-op", 41: "Remote Play on Phone", 42: "Remote Play on Tablet",
    43: "Remote Play on TV", 44: "Remote Play Together", 47: "LAN PvP", 48: "LAN Co-op", 49: "PvP",
    53: "VR Supported", 54: "VR Only", 61: "HDR available", 62: "Family Sharing", 63: "Steam Timeline",
}


class TagNames:
    """Tag and category names from Steam, cached in ``steam_tags.json`` (one language at a time)."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path
        self.language = ""
        self.fetched_at = 0.0
        self.tags: dict[int, str] = {}
        self.cats: dict[int, str] = dict(FALLBACK_CATEGORY_NAMES)
        if path is not None:
            raw = cache_store.load(path, {}) or {}
            try:
                self.language = str(raw.get("language") or "")
                self.fetched_at = float(raw.get("fetched_at") or 0.0)
                self.tags = {int(k): str(v) for k, v in (raw.get("tags") or {}).items()}
                self.cats.update({int(k): str(v) for k, v in (raw.get("cats") or {}).items()})
            except (TypeError, ValueError, AttributeError):
                self.tags = {}

    def is_due(self, language: str, now: Optional[float] = None) -> bool:
        stamp = time.time() if now is None else now
        return not self.tags or self.language != language or stamp - self.fetched_at > TAGS_TTL_SECONDS

    def refresh(self, language: str, opener: Callable[..., Any] = urllib.request.urlopen,
                now: Optional[float] = None) -> None:
        """Ask Steam for all tag names (in ``language``) and the category names. Raises OSError/ValueError."""
        req = urllib.request.Request(TAG_LIST_URL.format(lang=language), headers={"User-Agent": USER_AGENT})
        with opener(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        tags = {int(t["tagid"]): str(t["name"]) for t in (data.get("response") or {}).get("tags") or []
                if isinstance(t, dict) and "tagid" in t and t.get("name")}
        if not tags:
            raise ValueError("empty tag list")
        cats: dict[int, str] = {}
        try:
            req = urllib.request.Request(CATEGORY_URL, headers={"User-Agent": USER_AGENT})
            with opener(req, timeout=30) as resp:
                for c in json.loads(resp.read().decode("utf-8")) or []:
                    if isinstance(c, dict) and c.get("name") and str(c.get("categoryid", "")).isdigit():
                        cats[int(c["categoryid"])] = str(c["name"])
        except (OSError, ValueError):
            pass   # the fallback names are fine
        self.tags, self.language = tags, language
        self.cats.update(cats)
        self.fetched_at = time.time() if now is None else now
        self.save()

    def save(self) -> None:
        if self.path is None:
            return
        cache_store.save(self.path, {"language": self.language, "fetched_at": round(self.fetched_at),
                                     "tags": {str(k): v for k, v in sorted(self.tags.items())},
                                     "cats": {str(k): v for k, v in sorted(self.cats.items())}})

    def tag_name(self, tagid: int) -> str:
        return self.tags.get(tagid, f"#{tagid}")

    def cat_name(self, catid: int) -> str:
        return self.cats.get(catid, f"#{catid}")

    def find_tags(self, word: str) -> set[int]:
        """Tag IDs matching a word: the exact name first, otherwise every name containing it (or #id)."""
        return _find(word, self.tags)

    def find_cats(self, word: str) -> set[int]:
        key = re.sub(r"[\s\-_/]", "", word.lower())
        if key in CATEGORY_WORDS:
            return {CATEGORY_WORDS[key]}
        return _find(word, self.cats)


def _find(word: str, names: dict[int, str]) -> set[int]:
    w = word.strip().lower()
    if not w:
        return set()
    if w.lstrip("#").isdigit():
        return {int(w.lstrip("#"))}
    exact = {i for i, n in names.items() if n.lower() == w}
    if exact:
        return exact
    return {i for i, n in names.items() if w in n.lower()}


@dataclass
class Query:
    """The search form. Every field is optional; ``None`` / empty / "any" = no filter."""

    text: str = ""                         # search line (name words + key:value words)
    kinds: list = field(default_factory=list)   # KIND_KEYS; empty = every kind
    ach_min: Optional[int] = None
    ach_max: Optional[int] = None
    price_min: Optional[float] = None      # euros
    price_max: Optional[float] = None
    discount_min: Optional[int] = None     # percent
    ppa_max: Optional[float] = None        # euros per achievement
    reviews_min: Optional[int] = None      # positive reviews in percent
    votes_min: Optional[int] = None        # number of reviews
    year_from: Optional[int] = None
    year_to: Optional[int] = None
    free: str = "any"                      # costs nothing right now (free to play or -100 %)
    f2p: str = "any"                       # free to play (does NOT raise the Steam game count)
    soon: str = "any"                      # "Coming soon"
    owned: str = "any"                     # in the own library
    cards: str = "any"
    vr: str = "any"
    platforms: list = field(default_factory=list)   # "windows" / "mac" / "linux" – all required
    deck: str = "any"
    beat_min: Optional[float] = None       # playthrough time in hours
    beat_max: Optional[float] = None
    proton: str = "any"                    # ProtonDB: this rating or better
    tags_all: list = field(default_factory=list)    # tag IDs that must all be there
    tags_none: list = field(default_factory=list)   # tag IDs that must not be there
    cats_all: list = field(default_factory=list)    # category IDs that must all be there
    dev: str = ""
    pub: str = ""
    needs_details: bool = False            # hide apps whose store details are still missing
    sort: str = "relevance"
    desc: bool = True
    limit: int = 0                         # 0 = every hit

    def to_dict(self) -> dict:
        return {f.name: getattr(self, f.name) for f in fields(self)}

    @classmethod
    def from_dict(cls, raw: Any) -> "Query":
        q = cls()
        if not isinstance(raw, dict):
            return q
        for f in fields(cls):
            if f.name not in raw:
                continue
            val = raw[f.name]
            cur = getattr(q, f.name)
            try:
                if isinstance(cur, bool):
                    setattr(q, f.name, bool(val))
                elif isinstance(cur, list):
                    setattr(q, f.name, list(val) if isinstance(val, list) else [])
                elif f.name in ("price_min", "price_max", "ppa_max", "beat_min", "beat_max"):
                    setattr(q, f.name, None if val in (None, "") else float(val))
                elif f.name in ("text", "dev", "pub"):
                    setattr(q, f.name, str(val or ""))
                elif f.name in ("free", "f2p", "soon", "owned", "cards", "vr"):
                    setattr(q, f.name, val if val in TRI else "any")
                elif f.name == "deck":
                    setattr(q, f.name, val if val in DECK else "any")
                elif f.name == "proton":
                    setattr(q, f.name, val if val in PROTON_MIN else "any")
                elif f.name == "sort":
                    setattr(q, f.name, val if val in SORTS else "relevance")
                elif f.name == "limit":
                    setattr(q, f.name, max(0, int(val or 0)))
                else:
                    setattr(q, f.name, None if val in (None, "") else int(val))
            except (TypeError, ValueError):
                pass
        q.kinds = [k for k in q.kinds if k in KIND_KEYS]
        q.platforms = [p for p in q.platforms if p in ("windows", "mac", "linux")]
        q.tags_all = [int(t) for t in q.tags_all if str(t).lstrip("-").isdigit()]
        q.tags_none = [int(t) for t in q.tags_none if str(t).lstrip("-").isdigit()]
        q.cats_all = [int(c) for c in q.cats_all if str(c).lstrip("-").isdigit()]
        return q


# Ready-made searches: key -> (search line, sort, descending). The texts live in i18n_store_search.
PRESETS: dict[str, tuple[str, str, bool]] = {
    "most_ach": ("ach>=5000", "ach", True),
    "cheap_games": ("type:game f2p:no soon:no owned:no price>0 price<=1", "price", False),
    "cheap_ach": ("ach>=10 price>0 owned:no soon:no", "ppa", False),
    "free_ach": ("free:yes ach>=1 soon:no owned:no", "ach", True),
    "giveaways": ("discount>=100 price=0 owned:no", "name", False),
    "big_sales": ("type:game discount>=80 reviews>=80 votes>=500", "discount", True),
    "top_rated_cheap": ("type:game reviews>=95 votes>=1000 price<=5 owned:no", "reviews", True),
    "cards_cheap": ("cards:yes price<=2 owned:no soon:no", "price", False),
    "deck_verified": ("type:game deck:verified reviews>=85 owned:no", "votes", True),
    "deck_short": ("type:game deck:verified beat<=10 reviews>=80", "reviews", True),
    "proton_platinum": ("type:game proton:platinum reviews>=85 owned:no", "votes", True),
    "coming_soon": ("soon:yes type:game", "votes", True),
    "owned_most_ach": ("owned:yes ach>=1", "ach", True),
}


@dataclass
class Hit:
    appid: int
    app: CatalogApp
    owned: bool
    beat: Optional[float] = None           # playthrough time in hours, None = unknown
    proton: Optional[Rating] = None        # None = never asked for

    @property
    def ppa(self) -> Optional[float]:
        """Cents per achievement (None = no price or no achievements)."""
        if self.app.price < 0 or not self.app.achievements:
            return None
        return self.app.price / self.app.achievements


@dataclass
class Result:
    hits: list
    total: int                             # matches before the limit
    searched: int                          # apps in the catalog
    seconds: float
    warnings: list                         # words of the search line that were not understood
    missing_details: int                   # apps whose search fields are not there yet
    open_facts: dict = field(default_factory=dict)   # fact kind -> AppIDs that match otherwise, but were never asked for


# A condition may carry the attribute ``fact`` (BEAT or PROTON): it then needs more than the catalog
Pred = Callable[[int, CatalogApp, bool], bool]
NO_FACTS = GameFacts()


def _needs(kind: str, pred: Pred) -> Pred:
    pred.fact = kind  # type: ignore[attr-defined]
    return pred


def _num(text: str) -> Optional[float]:
    t = text.strip().replace("€", "").replace("%", "").replace("ct", "").strip()
    if t.count(",") == 1 and "." not in t:
        t = t.replace(",", ".")
    t = t.replace("_", "").replace("'", "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", t):     # 5.000 = five thousand (German thousands dot)
        t = t.replace(".", "")
    try:
        return float(t)
    except ValueError:
        return None


def _compare(op: str, value: float, lo: float, hi: Optional[float] = None) -> bool:
    if hi is not None:                       # a..b range
        return lo <= value <= hi
    if op in ("=", ":"):
        return value == lo
    if op == "!=":
        return value != lo
    if op == ">=":
        return value >= lo
    if op == "<=":
        return value <= lo
    if op == ">":
        return value > lo
    return value < lo


def _year(ts: int) -> int:
    return datetime.fromtimestamp(ts, tz=timezone.utc).year if ts > 0 else 0


def _date_value(text: str) -> Optional[float]:
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y-%m", "%Y"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc).timestamp()
        except ValueError:
            continue
    return None


def _numeric(field_name: str, app: CatalogApp, appid: int, facts: GameFacts = NO_FACTS) -> Optional[float]:
    if field_name == "beat":
        return facts.beat.get(appid)
    if field_name == "ach":
        return None if app.achievements is None else float(app.achievements)
    if field_name == "price":
        return None if app.price < 0 else app.price / 100
    if field_name == "orig":
        return None if app.orig < 0 and app.price < 0 else (app.orig if app.orig >= 0 else app.price) / 100
    if field_name == "discount":
        return float(app.discount)
    if field_name == "reviews":
        return None if app.rv_pct < 0 else float(app.rv_pct)
    if field_name == "votes":
        return float(app.rv_count)
    if field_name == "year":
        return float(_year(app.released)) if app.released else None
    if field_name == "date":
        return float(app.released) if app.released else None
    if field_name == "ppa":
        return None if app.price < 0 or not app.achievements else app.price / 100 / app.achievements
    if field_name == "appid":
        return float(appid)
    return None


def _bool_pred(key: str, yes: bool) -> Optional[Pred]:
    checks: dict[str, Callable[[CatalogApp, bool], bool]] = {
        "cards": lambda a, o: a.cards,
        "owned": lambda a, o: o,
        "free": lambda a, o: a.free_now,
        "f2p": lambda a, o: a.free,
        "soon": lambda a, o: a.coming_soon is True,
        "vr": lambda a, o: bool(a.platforms & PLATFORM_VR),
    }
    fn = checks.get(key)
    if fn is None:
        return None
    return lambda _i, a, o: fn(a, o) == yes


def parse_text(text: str, tags: Optional[TagNames] = None,
               facts: GameFacts = NO_FACTS) -> tuple[list[Pred], list[str], list[str]]:
    """The search line -> (conditions, name words, words not understood).

    Words: ``key op value`` with op one of ``>= <= > < = != :`` (``a..b`` for a range), a
    leading ``-`` negates (``-tag:horror``). Everything else searches the name; a lone number
    also finds that AppID. Quotes keep spaces together (``tag:"open world"``).
    """
    tags = tags or TagNames(None)
    preds: list[Pred] = []
    words: list[str] = []
    bad: list[str] = []
    for m in _TOKEN.finditer(text or ""):
        neg, key, op, val, quoted, plain = m.groups()
        if quoted is not None:
            words.append(quoted.lower())
            continue
        if plain is not None:
            if plain.startswith("-") and len(plain) > 1:
                low = plain[1:].lower()
                preds.append(lambda _i, a, _o, w=low: w not in a.name.lower())
            else:
                words.append(plain.lower())
            continue
        raw_key = (key or "").lower()
        fld = _ALIASES.get(raw_key)
        value = (val or "").strip()
        if value.startswith('"') and value.endswith('"') and len(value) >= 2:
            value = value[1:-1]
        if fld is None or (not value and op != ":"):
            bad.append(m.group(0))
            continue
        pred = _word_pred(fld, op, value, tags, facts)
        if pred is None:
            bad.append(m.group(0))
            continue
        if neg:
            turned: Pred = lambda i, a, o, p=pred: not p(i, a, o)
            pred = _needs(pred.fact, turned) if hasattr(pred, "fact") else turned
        preds.append(pred)
    return preds, words, bad


def _word_pred(fld: str, op: str, value: str, tags: TagNames, facts: GameFacts = NO_FACTS) -> Optional[Pred]:
    low = value.lower()
    if fld in ("ach", "price", "orig", "discount", "reviews", "votes", "year", "ppa", "appid", "date", "beat"):
        if fld in ("price", "orig") and low in ("free", "gratis", "0"):
            low, value = "0", "0"
        lo_text, _, hi_text = value.partition("..")
        conv = _date_value if fld == "date" else _num
        lo = conv(lo_text) if lo_text else (0.0 if hi_text else None)
        hi = conv(hi_text) if hi_text else None
        if lo is None or (hi_text and hi is None):
            return None
        if hi_text and fld == "date" and hi is not None and re.fullmatch(r"\d{4}", hi_text):
            hi = _date_value(f"{hi_text}-12-31") or hi
        cmp_op = "=" if op == ":" and not hi_text else op
        if fld == "date" and cmp_op == "=" and re.fullmatch(r"\d{4}", lo_text):
            fld, lo = "year", float(lo_text)

        def pred(i: int, a: CatalogApp, _o: bool, f=fld, o=cmp_op, x=lo, y=hi) -> bool:
            v = _numeric(f, a, i, facts)
            return v is not None and _compare(o, v, x, y)
        return _needs(BEAT, pred) if fld == "beat" else pred
    if fld == "proton":
        tier = _PROTON_WORDS.get(low)
        if tier is None:
            return None
        if tier == "unknown":
            return lambda i, _a, _o: i not in facts.proton
        if RANK.get(tier, 0) > RANK["borked"]:
            return _proton_at_least(tier, facts)
        return _needs(PROTON, lambda i, _a, _o: i in facts.proton and facts.proton[i].tier == tier)
    if fld == "name":
        return lambda _i, a, _o, w=low: w in a.name.lower()
    if fld == "type":
        kinds = {_KIND_WORDS.get(k.strip(), k.strip()) for k in low.split(",") if k.strip()}
        if not kinds or not kinds <= set(KIND_KEYS):
            return None
        return lambda _i, a, _o, ks=kinds: a.kind_name in ks
    if fld == "tag":
        ids = set().union(*(tags.find_tags(part) for part in value.split(","))) if value else set()
        if not ids:
            return None
        return lambda _i, a, _o, s=ids: bool(s.intersection(a.tags))
    if fld == "cat":
        ids = set().union(*(tags.find_cats(part) for part in value.split(","))) if value else set()
        if not ids:
            return None
        return lambda _i, a, _o, s=ids: bool(s.intersection(a.cats))
    if fld in ("dev", "pub"):
        attr = fld
        return lambda _i, a, _o, w=low, k=attr: w in getattr(a, k).lower()
    if fld == "os":
        bit = {"windows": PLATFORM_WINDOWS, "win": PLATFORM_WINDOWS, "mac": PLATFORM_MAC, "macos": PLATFORM_MAC,
               "osx": PLATFORM_MAC, "linux": PLATFORM_LINUX, "steamos": PLATFORM_LINUX}.get(low)
        if bit is None:
            return None
        return lambda _i, a, _o, b=bit: bool(a.platforms & b)
    if fld == "deck":
        level = {"verified": 3, "verifiziert": 3, "playable": 2, "spielbar": 2, "unsupported": 1,
                 "nicht": 1, "unknown": 0, "unbekannt": 0}.get(low)
        if level is None:
            return None
        if level >= 2:
            return lambda _i, a, _o, lv=level: a.deck >= lv
        return lambda _i, a, _o, lv=level: a.deck == lv
    if low in _YES or (op == ":" and not low):
        return _bool_pred(fld, True)
    if low in _NO:
        return _bool_pred(fld, False)
    return None


def _proton_at_least(tier: str, facts: GameFacts) -> Pred:
    low, ratings = RANK[tier], facts.proton
    return _needs(PROTON, lambda i, _a, _o: i in ratings and (ratings[i].rank or 0) >= low)


def _form_preds(q: Query, facts: GameFacts = NO_FACTS) -> list[Pred]:
    """The filters of the search form as conditions (the search line comes on top)."""
    preds: list[Pred] = []
    if q.kinds:
        kinds = set(q.kinds)
        preds.append(lambda _i, a, _o: a.kind_name in kinds)

    def rng(fld: str, lo: Optional[float], hi: Optional[float]) -> None:
        if lo is not None:
            preds.append(lambda i, a, _o, f=fld, x=lo: (v := _numeric(f, a, i)) is not None and v >= x)
        if hi is not None:
            preds.append(lambda i, a, _o, f=fld, x=hi: (v := _numeric(f, a, i)) is not None and v <= x)

    rng("ach", q.ach_min, q.ach_max)
    rng("price", q.price_min, q.price_max)
    rng("discount", q.discount_min, None)
    rng("ppa", None, q.ppa_max)
    rng("reviews", q.reviews_min, None)
    rng("votes", q.votes_min, None)
    rng("year", q.year_from, q.year_to)
    if q.beat_min is not None or q.beat_max is not None:
        low, high = q.beat_min or 0.0, q.beat_max
        preds.append(_needs(BEAT, lambda i, _a, _o: (v := facts.beat.get(i)) is not None and v >= low
                            and (high is None or v <= high)))
    if q.proton != "any":
        preds.append(_proton_at_least(q.proton, facts))
    for key in ("free", "f2p", "soon", "owned", "cards", "vr"):
        mode = getattr(q, key)
        if mode in ("only", "hide"):
            p = _bool_pred(key, mode == "only")
            if p is not None:
                preds.append(p)
    bits = 0
    for name in q.platforms:
        bits |= {"windows": PLATFORM_WINDOWS, "mac": PLATFORM_MAC, "linux": PLATFORM_LINUX}[name]
    if bits:
        preds.append(lambda _i, a, _o, b=bits: a.platforms & b == b)
    if q.deck in ("playable", "verified"):
        level = 3 if q.deck == "verified" else 2
        preds.append(lambda _i, a, _o, lv=level: a.deck >= lv)
    if q.tags_all:
        need = set(q.tags_all)
        preds.append(lambda _i, a, _o, s=need: s.issubset(a.tags))
    if q.tags_none:
        avoid = set(q.tags_none)
        preds.append(lambda _i, a, _o, s=avoid: not s.intersection(a.tags))
    if q.cats_all:
        need_c = set(q.cats_all)
        preds.append(lambda _i, a, _o, s=need_c: s.issubset(a.cats))
    for attr in ("dev", "pub"):
        word = getattr(q, attr).strip().lower()
        if word:
            preds.append(lambda _i, a, _o, w=word, k=attr: w in getattr(a, k).lower())
    if q.needs_details:
        preds.append(lambda _i, a, _o: bool(a.details_at) and a.kind is not None and a.kind != KIND_NO_STORE)
    return preds


def _sort_value(key: str, hit: Hit) -> Any:
    a = hit.app
    if key == "appid":
        return hit.appid
    if key == "name":
        return a.name.lower() or None
    if key == "kind":
        return a.kind_name
    if key == "ach":
        return a.achievements
    if key == "price":
        return None if a.price < 0 else a.price
    if key == "orig":
        return None if a.orig < 0 and a.price < 0 else (a.orig if a.orig >= 0 else a.price)
    if key == "discount":
        return a.discount
    if key == "ppa":
        return hit.ppa
    if key == "reviews":
        return None if a.rv_pct < 0 else (a.rv_pct, a.rv_count)
    if key == "votes":
        return a.rv_count or None
    if key == "released":
        return a.released or None
    if key == "deck":
        return a.deck or None
    if key == "beat":
        return hit.beat
    if key == "proton":
        return None if hit.proton is None or hit.proton.rank is None else (hit.proton.rank, hit.proton.reports)
    if key in ("dev", "pub"):
        return getattr(a, key).lower() or None
    if key == "owned":
        return hit.owned
    return None


def sort_hits(hits: list, key: str, desc: bool) -> list:
    """Sort by a column; unknown values (no price, no reviews …) always come last."""
    if key == "relevance" or key not in SORTS + ("owned",):
        return hits
    known = [(v, h) for h in hits if (v := _sort_value(key, h)) is not None]
    unknown = [h for h in hits if _sort_value(key, h) is None]
    known.sort(key=lambda vh: (vh[0], vh[1].appid), reverse=desc)
    return [h for _, h in known] + unknown


def search(catalog: SteamCatalog, query: Query, owned: Optional[set] = None,
           tags: Optional[TagNames] = None, should_stop: Callable[[], bool] = lambda: False,
           facts: Optional[GameFacts] = None) -> Result:
    """Run a query over the whole catalog. ``facts``: playthrough times and ProtonDB ratings on this computer."""
    start = time.perf_counter()
    mine = owned or set()
    facts = facts or NO_FACTS
    preds = _form_preds(query, facts)
    line_preds, words, bad = parse_text(query.text, tags, facts)
    preds.extend(line_preds)
    fact_preds = [p for p in preds if hasattr(p, "fact")]
    preds = [p for p in preds if not hasattr(p, "fact")]
    asked = [k for k in FACT_KINDS if any(p.fact == k for p in fact_preds)]  # type: ignore[attr-defined]
    unasked: dict[str, list[tuple[int, int]]] = {k: [] for k in asked}
    number_words = [w for w in words if w.isdigit()]
    name_words = [w for w in words if not w.isdigit()]
    hits: list[Hit] = []
    missing = 0
    for n, (appid, app) in enumerate(catalog.each(tuple(name_words) if not number_words else ())):
        if n % 20000 == 0 and should_stop():
            break
        if number_words:
            name = app.name.lower()
            if not all(w in name or str(appid) == w for w in number_words):
                continue
        if name_words:
            name = app.name.lower()
            if not all(w in name for w in name_words):
                continue
        is_owned = appid in mine
        if not all(p(appid, app, is_owned) for p in preds):
            continue
        for kind in asked:
            if not facts.knows(kind, appid):
                unasked[kind].append((-(app.rv_count or 0), appid))
        if all(p(appid, app, is_owned) for p in fact_preds):
            hits.append(Hit(appid, app, is_owned, facts.beat.get(appid), facts.proton.get(appid)))
            if app.kind is not None and app.kind >= 0 and app.dv < DETAILS_VERSION:
                missing += 1
    hits.sort(key=lambda h: h.appid)      # from the file they come in another order
    if query.sort == "relevance":
        if words:
            joined = " ".join(words)
            hits.sort(key=lambda h: (h.app.name.lower() != joined, not h.app.name.lower().startswith(joined),
                                     -(h.app.rv_count or 0), h.appid))
        else:
            hits.sort(key=lambda h: (-(h.app.rv_count or 0), h.appid))
    else:
        hits = sort_hits(hits, query.sort, query.desc)
    total = len(hits)
    if query.limit > 0:
        hits = hits[:query.limit]
    return Result(hits, total, len(catalog.apps), time.perf_counter() - start, bad, missing,
                  {k: [a for _votes, a in sorted(rows)] for k, rows in unasked.items() if rows})


def open_count(result: Result) -> int:
    """Apps that fit as far as anybody here knows."""
    return len({a for ids in result.open_facts.values() for a in ids})


def beat_text(hours: Optional[float], comma: bool = True) -> str:
    """12.5 h, "" = unknown."""
    if not hours:
        return ""
    text = f"{hours:.0f} h" if hours >= 100 else f"{hours:.1f} h"
    return text.replace(".", ",") if comma else text


def to_load(result: Result, facts: GameFacts, limit: int, beat: bool) -> tuple[list[int], list[int]]:
    """(playthrough times, ProtonDB ratings) worth asking for, at most ``limit`` games each.

    When the search filters by such a fact: the games that match everything else, the most popular
    first. Otherwise the hits in the order of the list. ``beat``: is there a key for IGDB?
    """
    def pick(kind: str) -> list[int]:
        pool = result.open_facts[kind] if kind in result.open_facts else [h.appid for h in result.hits]
        return [a for a in pool if not facts.current(kind, a)][:limit]
    return pick(BEAT) if beat else [], pick(PROTON)


def preset_query(key: str, base: Optional[Query] = None, cheap_max: Optional[float] = None) -> Query:
    """A ready-made search; the limit of ``base`` is kept, ``cheap_max`` sets the price of "cheap_games"."""
    line, sort, desc = PRESETS[key]
    if key == "cheap_games" and cheap_max is not None:
        line = line.replace("price<=1", f"price<={cheap_max:g}")
    q = Query(text=line, sort=sort, desc=desc)
    if base is not None:
        q.limit = base.limit
    return q


def fmt_price(cents: Optional[float], comma: bool = True) -> str:
    if cents is None or cents < 0:
        return ""
    text = f"{cents / 100:,.2f}"
    if comma:
        text = text.replace(",", "\u2009").replace(".", ",")
    return text + " €"


def fmt_ppa(cents: float, comma: bool = True) -> str:
    """Euros per achievement: below one cent with four decimals (0.99 € / 5000 = 0.0002 €)."""
    if cents <= 0 or cents >= 1:
        return fmt_price(cents, comma)
    text = f"{cents / 100:.4f}"
    return (text.replace(".", ",") if comma else text) + " €"


def fmt_date(ts: int) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d") if ts > 0 else ""


def platforms_text(bits: int) -> str:
    out = []
    if bits & PLATFORM_WINDOWS:
        out.append("Win")
    if bits & PLATFORM_MAC:
        out.append("Mac")
    if bits & PLATFORM_LINUX:
        out.append("Linux")
    if bits & PLATFORM_VR:
        out.append("VR")
    return " ".join(out)


def export_csv(path: Path, hits: Iterable[Hit], tags: Optional[TagNames] = None, tag_count: int = 5) -> int:
    """Write every hit with all columns to a CSV file (UTF-8 with BOM, opens in Excel). Returns the rows."""
    tags = tags or TagNames(None)
    rows = 0
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["appid", "name", "type", "achievements", "price_eur", "original_eur", "discount_pct",
                    "eur_per_achievement", "reviews_pct", "reviews", "released", "platforms", "steam_deck",
                    "playthrough_hours", "protondb", "protondb_reports", "trading_cards", "tags", "developer", "publisher", "owned", "store_url"])
        for h in hits:
            a = h.app
            ppa = h.ppa
            w.writerow([h.appid, a.name, a.kind_name, "" if a.achievements is None else a.achievements,
                        "" if a.price < 0 else f"{a.price / 100:.2f}",
                        "" if a.orig < 0 else f"{a.orig / 100:.2f}", a.discount or "",
                        "" if ppa is None else f"{ppa / 100:.4f}", "" if a.rv_pct < 0 else a.rv_pct,
                        a.rv_count or "", fmt_date(a.released), platforms_text(a.platforms),
                        {3: "verified", 2: "playable", 1: "unsupported"}.get(a.deck, ""),
                        "" if h.beat is None else f"{h.beat:.1f}", h.proton.tier if h.proton else "",
                        h.proton.reports if h.proton else "",
                        "yes" if a.cards else "", ", ".join(tags.tag_name(t) for t in a.tags[:tag_count]),
                        a.dev, a.pub, "yes" if h.owned else "", f"https://store.steampowered.com/app/{h.appid}/"])
            rows += 1
    return rows


DOUBLE_ACTIONS = ("store", "steamdb", "achievements", "copy")


def options_from(settings: Any) -> dict:
    """The Store-search keys of ``config.json``, cleaned (unknown values -> the recommended ones)."""
    out: dict[str, Any] = {}
    raw_q = getattr(settings, "store_search_query", {})
    out["store_search_query"] = Query.from_dict(raw_q).to_dict() if raw_q else {}
    presets = []
    for p in getattr(settings, "store_search_presets", []) or []:
        if isinstance(p, dict) and str(p.get("name") or "").strip():
            presets.append({"name": str(p["name"]).strip()[:80], "query": Query.from_dict(p.get("query")).to_dict()})
    out["store_search_presets"] = presets[:100]
    cols = [c for c in getattr(settings, "store_search_columns", []) or [] if c in COLUMNS]
    if "name" not in cols:
        cols.insert(0, "name")
    if not getattr(settings, "store_search_columns_rev", 0) and tuple(cols) == OLD_DEFAULT_COLUMNS:
        cols = list(DEFAULT_COLUMNS)
    out["store_search_columns_rev"] = 1
    out["store_search_columns"] = list(dict.fromkeys(cols))

    def clamp(key: str, default: int, lo: int, hi: int) -> None:
        try:
            out[key] = max(lo, min(int(getattr(settings, key, default)), hi))
        except (TypeError, ValueError):
            out[key] = default

    clamp("store_search_limit", 5000, 0, 1_000_000)
    clamp("store_search_delay_ms", 400, 0, 5000)
    clamp("store_search_tag_count", 3, 0, 20)
    clamp("store_search_facts_limit", 200, 10, 5000)
    out["store_search_live"] = bool(getattr(settings, "store_search_live", True))
    out["store_search_mark_owned"] = bool(getattr(settings, "store_search_mark_owned", True))
    double = getattr(settings, "store_search_double", "store")
    out["store_search_double"] = double if double in DOUBLE_ACTIONS else "store"
    try:
        out["store_search_cheap_max"] = max(0.01, min(float(getattr(settings, "store_search_cheap_max", 1.0)), 1000.0))
    except (TypeError, ValueError):
        out["store_search_cheap_max"] = 1.0
    lang = str(getattr(settings, "store_search_tag_language", "") or "").strip().lower()
    out["store_search_tag_language"] = lang if re.fullmatch(r"[a-z]{0,20}", lang) else ""
    return out
