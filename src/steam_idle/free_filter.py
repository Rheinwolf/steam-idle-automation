"""Fine filter for Free Packages (v3.9.4): rating, tags and languages, plus the pause while you play.

The Store search only knows content kinds and two features. Everything here looks at the app's
store details instead: positive reviews in percent, number of reviews, tag IDs and supported
languages. They come from the Steam catalog cache when it has them and are asked from Steam's public
``GetItems`` (200 apps per request, no key) otherwise.

A filtered package is never saved as skipped: relax the filter and it is back at once.
SubIDs pasted by hand carry no AppID and are never filtered – you picked them yourself.
"""

from __future__ import annotations

import re
import threading
import time
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable, Iterable, Optional

from . import catalog as _catalog
from .store_search import TagNames
from .debug_log import dlog_debug

BATCH = 200                      # apps per GetItems request
BATCH_DELAY = 0.4                # seconds between two requests of the background run
MAX_REVIEWS = 1_000_000
MAX_RESUME_MINUTES = 240
MODE_ANY = "any"
MODE_ALL = "all"

# Steam's ELanguage number -> the name in the language itself (needs no translation)
LANGUAGES: dict[int, str] = {
    0: "English", 1: "Deutsch", 2: "Français", 3: "Italiano", 4: "한국어", 5: "Español (España)",
    6: "简体中文", 7: "繁體中文", 8: "Русский", 9: "ไทย", 10: "日本語", 11: "Português (Portugal)",
    12: "Polski", 13: "Dansk", 14: "Nederlands", 15: "Suomi", 16: "Norsk", 17: "Svenska",
    18: "Magyar", 19: "Čeština", 20: "Română", 21: "Türkçe", 22: "Português (Brasil)",
    23: "Български", 24: "Ελληνικά", 25: "العربية", 26: "Українська", 27: "Español (Latinoamérica)",
    28: "Tiếng Việt", 30: "Bahasa Indonesia",
}

REASON_RATING = "rating"
REASON_REVIEWS = "reviews"
REASON_UNRATED = "unrated"
REASON_TAGS = "tags"
REASON_TAG_EXCLUDED = "tag_excluded"
REASON_LANGUAGE = "language"
REASON_UNKNOWN = "unknown"


# -- options -------------------------------------------------------------------------------------

def normalize_ids(raw: Any, allowed: Optional[Iterable[int]] = None) -> list[int]:
    """Whole numbers of a list, each once, sorted (``allowed`` = only these)."""
    out: set[int] = set()
    for v in raw if isinstance(raw, (list, tuple, set)) else []:
        try:
            out.add(int(v))
        except (TypeError, ValueError):
            pass
    if allowed is not None:
        out &= set(allowed)
    return sorted(v for v in out if v >= 0)


def _int(raw: Any, default: int, low: int, high: int) -> int:
    try:
        return max(low, min(int(float(str(raw).replace(",", ".").strip())), high))
    except (TypeError, ValueError, OverflowError):
        return default


def options_from(settings: Any) -> dict[str, Any]:
    """Every ``free_*`` key of this module, cleaned up (config.json may hold anything)."""
    def get(name: str, default: Any) -> Any:
        return getattr(settings, name, default)

    def mode(name: str) -> str:
        return MODE_ALL if str(get(name, MODE_ANY)).strip().lower() == MODE_ALL else MODE_ANY

    return {
        "free_include_playtests": bool(get("free_include_playtests", False)),
        "free_playtest_request": bool(get("free_playtest_request", False)),
        "free_min_rating": _int(get("free_min_rating", 0), 0, 0, 100),
        "free_min_reviews": _int(get("free_min_reviews", 0), 0, 0, MAX_REVIEWS),
        "free_keep_unrated": bool(get("free_keep_unrated", False)),
        "free_rating_from_base": bool(get("free_rating_from_base", True)),
        "free_tags_include": normalize_ids(get("free_tags_include", [])),
        "free_tags_mode": mode("free_tags_mode"),
        "free_tags_exclude": normalize_ids(get("free_tags_exclude", [])),
        "free_languages": normalize_ids(get("free_languages", []), LANGUAGES),
        "free_languages_mode": mode("free_languages_mode"),
        "free_language_audio": bool(get("free_language_audio", False)),
        "free_keep_unknown": bool(get("free_keep_unknown", True)),
        "free_refine_open": bool(get("free_refine_open", False)),
        "free_pause_when_playing": bool(get("free_pause_when_playing", True)),
        "free_pause_resume_minutes": _int(get("free_pause_resume_minutes", 0), 0, 0, MAX_RESUME_MINUTES),
    }


@dataclass(frozen=True)
class RefineOptions:
    min_rating: int = 0                 # positive reviews in percent, 0 = off
    min_reviews: int = 0                # number of reviews, 0 = off
    keep_unrated: bool = False          # apps nobody reviewed yet pass the rating filter
    rating_from_base: bool = True       # DLC, demo, soundtrack without reviews: the base game counts
    tags_include: tuple = ()
    tags_all: bool = False              # every wanted tag instead of at least one
    tags_exclude: tuple = ()
    languages: tuple = ()
    languages_all: bool = False
    language_audio: bool = False        # full audio, not just interface or subtitles
    keep_unknown: bool = True           # apps Steam gives no store details for

    @classmethod
    def from_settings(cls, settings: Any) -> "RefineOptions":
        o = options_from(settings)
        return cls(
            min_rating=o["free_min_rating"], min_reviews=o["free_min_reviews"],
            keep_unrated=o["free_keep_unrated"], rating_from_base=o["free_rating_from_base"],
            tags_include=tuple(o["free_tags_include"]), tags_all=o["free_tags_mode"] == MODE_ALL,
            tags_exclude=tuple(o["free_tags_exclude"]), languages=tuple(o["free_languages"]),
            languages_all=o["free_languages_mode"] == MODE_ALL, language_audio=o["free_language_audio"],
            keep_unknown=o["free_keep_unknown"],
        )

    @property
    def wants_rating(self) -> bool:
        return self.min_rating > 0 or self.min_reviews > 0

    @property
    def active(self) -> bool:
        return bool(self.wants_rating or self.tags_include or self.tags_exclude or self.languages)


# -- what is known about an app ------------------------------------------------------------------

@dataclass(frozen=True)
class Facts:
    found: bool = True
    rating: int = -1                    # -1 = no reviews
    reviews: int = 0
    tags: frozenset = frozenset()
    languages: frozenset = frozenset()
    audio: frozenset = frozenset()
    parent: int = 0


def facts_from_entry(entry: Any, need_languages: bool = True) -> Optional[Facts]:
    """Facts of one :class:`catalog.CatalogApp`; ``None`` when the catalog does not know enough yet."""
    if entry is None or entry.kind is None or not entry.details_at:
        return None
    if entry.kind == _catalog.KIND_NO_STORE:
        return Facts(found=False)
    if entry.dv < (3 if need_languages else 2):
        return None
    return Facts(rating=entry.rv_pct, reviews=entry.rv_count, tags=frozenset(entry.tags),
                 languages=frozenset(entry.langs), audio=frozenset(entry.audio), parent=entry.parent)


def refine_reason(facts: Facts, opts: RefineOptions, base: Optional[Facts] = None) -> Optional[tuple[str, str]]:
    """Why the fine filter leaves an app out: ``(code, text)`` – ``None`` = it passes."""
    if not opts.active:
        return None
    if not facts.found:
        return None if opts.keep_unknown else (REASON_UNKNOWN, "Steam gives no rating, tags or languages for it")
    if opts.wants_rating:
        rating, reviews, whose = facts.rating, facts.reviews, ""
        if rating < 0 and opts.rating_from_base and base is not None and base.found and base.rating >= 0:
            rating, reviews, whose = base.rating, base.reviews, " (base game)"
        if rating < 0:
            if not opts.keep_unrated:
                return REASON_UNRATED, "no reviews yet"
        elif reviews < opts.min_reviews:
            return REASON_REVIEWS, f"only {reviews:,} reviews{whose} – you want at least {opts.min_reviews:,}"
        elif rating < opts.min_rating:
            return REASON_RATING, f"{rating} % positive{whose} – you want at least {opts.min_rating} %"
    if opts.tags_exclude and facts.tags & set(opts.tags_exclude):
        return REASON_TAG_EXCLUDED, "has a tag you do not want"
    if opts.tags_include:
        hit = facts.tags & set(opts.tags_include)
        if not hit or (opts.tags_all and len(hit) < len(set(opts.tags_include))):
            return REASON_TAGS, "without the tags you want"
    if opts.languages:
        have = facts.audio if opts.language_audio else facts.languages
        hit = have & set(opts.languages)
        if not hit or (opts.languages_all and len(hit) < len(set(opts.languages))):
            what = "full audio" if opts.language_audio else "support"
            return REASON_LANGUAGE, f"no {what} in the languages you want"
    return None


class RefineFilter:
    """Fast answers for a list of 40,000 packages: verdicts are remembered until the options change."""

    def __init__(self, catalog_fn: Callable[[], Any] = lambda: None,
                 opener: Callable[..., Any] = urllib.request.urlopen) -> None:
        self.options = RefineOptions()
        self._catalog_fn = catalog_fn
        self._opener = opener
        self._facts: dict[int, Facts] = {}          # asked from Steam in this session
        self._verdicts: dict[int, Optional[tuple[str, str]]] = {}

    def set_options(self, options: RefineOptions) -> bool:
        """True when something changed (the list has to be drawn again)."""
        if options == self.options:
            return False
        self.options = options
        self._verdicts = {}
        return True

    def facts(self, appid: int) -> Optional[Facts]:
        got = self._facts.get(appid)
        if got is not None:
            return got
        cat = self._catalog_fn()
        if cat is None:
            return None
        return facts_from_entry(cat.apps.get(appid), bool(self.options.languages))

    def _parts(self, appid: int) -> tuple[Optional[Facts], Optional[Facts], int]:
        """``(facts, base facts, app that still has to be asked)``."""
        own = self.facts(appid)
        if own is None:
            return None, None, appid
        o = self.options
        if own.found and own.rating < 0 and own.parent and o.wants_rating and o.rating_from_base:
            base = self.facts(own.parent)
            return own, base, 0 if base is not None else own.parent
        return own, None, 0

    def known(self, appid: int) -> bool:
        return not self.options.active or appid in self._verdicts or self._parts(appid)[2] == 0

    def reason(self, appid: Optional[int]) -> Optional[tuple[str, str]]:
        """The verdict for one app; ``None`` also while its details are still unknown."""
        if appid is None or not self.options.active:
            return None
        try:
            return self._verdicts[appid]
        except KeyError:
            pass
        verdicts = self._verdicts
        own, base, ask = self._parts(appid)
        if own is None or ask:
            return None
        got = verdicts[appid] = refine_reason(own, self.options, base)
        return got

    def missing(self, appids: Iterable[int]) -> list[int]:
        """The apps Steam still has to be asked about (each once, given order)."""
        if not self.options.active:
            return []
        out: dict[int, None] = {}
        for a in appids:
            if a in self._verdicts:
                continue
            ask = self._parts(a)[2]
            if ask:
                out[ask] = None
        return list(out)

    def load(self, appids: Iterable[int], *, stop: Optional[threading.Event] = None, delay: float = BATCH_DELAY,
             on_batch: Optional[Callable[[int, int], None]] = None) -> bool:
        """Ask Steam for everything :meth:`missing` names. False = Steam was not reachable."""
        wanted = list(appids)
        done = 0
        for _round in range(2):              # second round: base games named by the first
            todo = self.missing(wanted)
            for i in range(0, len(todo), BATCH):
                if stop is not None and stop.is_set():
                    return True
                chunk = todo[i:i + BATCH]
                try:
                    items = _catalog.fetch_store_items(chunk, self._opener)
                except (_catalog.CatalogError, OSError, ValueError) as exc:
                    dlog_debug("free", f"fine filter: store details of {len(chunk)} apps failed: {exc}")
                    return False
                tmp = _catalog.SteamCatalog(None)
                now = time.time()
                for a in chunk:
                    tmp.set_details(a, items.get(a) or {"success": 0}, now)
                    self._facts[a] = facts_from_entry(tmp.apps[a]) or Facts(found=False)
                done += len(chunk)
                if on_batch is not None:
                    on_batch(done, max(done, len(todo)))
                if delay > 0 and i + BATCH < len(todo):
                    if stop is not None:
                        stop.wait(delay)
                    else:
                        time.sleep(delay)
        return True


# -- playtests -----------------------------------------------------------------------------------

PLAYTEST_URL = "https://store.steampowered.com/ajaxrequestplaytestaccess/{appid}"
_CONFIRM_RE = re.compile(r"ConfirmRequestPlaytestAccess\(\s*(true|false)\s*\)", re.I)
PLAYTEST_OPEN = "open"              # joining adds it to the library at once
PLAYTEST_REQUEST = "request"        # only a request, the developer lets players in
PLAYTEST_DONE = "done"              # the box is there without a button: joined or requested before
PLAYTEST_NONE = "none"


def playtest_state(page_html: str) -> str:
    """What the playtest box of a store page offers.

    ``ConfirmRequestPlaytestAccess( true )`` = "Join the Playtest" (added at once), ``( false )`` =
    "Request Access". The number works in every Steam language, unlike the button text.
    """
    found = {m.group(1).lower() for m in _CONFIRM_RE.finditer(page_html or "")}
    if "true" in found:
        return PLAYTEST_OPEN
    if found:
        return PLAYTEST_REQUEST
    return PLAYTEST_DONE if "ajaxrequestplaytestaccess/" in (page_html or "") else PLAYTEST_NONE


# well-known tags offered by the "Pick" menus (shown only when Steam's tag list has them)
POPULAR_TAGS = (19, 21, 122, 9, 599, 597, 492, 1664, 1625, 1774, 1662, 1667, 1695, 3859, 1685, 4182,
                4085, 3964, 4166, 1742, 21978, 6650, 12095, 24904, 9130)


def pick_tag(tags: TagNames, word: str) -> Optional[int]:
    """One tag for what was typed: the exact name (or #id), else the shortest name containing it."""
    hits = tags.find_tags(word)
    if not hits:
        return None
    w = word.strip().lower()
    return min(hits, key=lambda i: (not tags.tag_name(i).lower().startswith(w), len(tags.tag_name(i)), i))


# -- pause while you play ------------------------------------------------------------------------

class PlayGate:
    """Holds the claimer back while a game of your own runs (set by the window, read by the claimer)."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._lock = threading.Lock()
        self._games: frozenset = frozenset()
        self._closed = False
        self._reopen_at = 0.0

    def playing(self, games: Iterable[int]) -> bool:
        """A game of your own runs. True when this closed the gate just now."""
        with self._lock:
            fresh = not self._closed or self._reopen_at > 0.0
            self._games, self._closed, self._reopen_at = frozenset(games), True, 0.0
            return fresh

    def quiet(self, resume_minutes: float = 0) -> None:
        """The game was closed: open the gate, after ``resume_minutes`` if you like a buffer."""
        with self._lock:
            if self._closed and self._reopen_at <= 0.0:
                self._reopen_at = self._clock() + max(0.0, resume_minutes) * 60.0 or 1e-9

    def open(self) -> None:
        with self._lock:
            self._games, self._closed, self._reopen_at = frozenset(), False, 0.0

    @property
    def games(self) -> frozenset:
        return self._games

    @property
    def seconds_left(self) -> float:
        """Buffer time still to wait after the game was closed (0 = still playing or open)."""
        with self._lock:
            return max(0.0, self._reopen_at - self._clock()) if self._closed and self._reopen_at > 0.0 else 0.0

    @property
    def blocked(self) -> bool:
        with self._lock:
            if self._closed and self._reopen_at > 0.0 and self._clock() >= self._reopen_at:
                self._games, self._closed, self._reopen_at = frozenset(), False, 0.0
            return self._closed

    def wait(self, stop: threading.Event, on_tick: Optional[Callable[[frozenset, float], None]] = None,
             step: float = 1.0) -> bool:
        """Block while the gate is closed. True when there was something to wait for."""
        waited = False
        while self.blocked and not stop.is_set():
            waited = True
            if on_tick is not None:
                on_tick(self.games, self.seconds_left)
            stop.wait(step)
        return waited
