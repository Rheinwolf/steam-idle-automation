"""Cheap game packs (v4.5.4): every bundle and package of the Steam store with its price per game.

Steam's own search finds bundles by name only. Its store service answers for 200 bundle numbers at
once, without a login, so this module walks through all of them (about 600 questions, ten minutes),
adds the packages the store lists and keeps the result in ``steam_cache.db``. After that searching
is offline and instant:

* :func:`refresh` – ask Steam; can be stopped and goes on where it stopped.
* :class:`Pack` – one bundle or package: price, number of games, what is inside.
* :class:`Query` / :func:`search` – filters, sorting and the price for the games still missing.

Nothing here talks to Tk; the Flutter app has the same rules in ``lib/core/bundles.dart``.
"""

from __future__ import annotations

import gzip
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store
from .catalog import STORE_COUNTRY, STORE_ITEMS_URL, USER_AGENT

CACHE_FILE = "store_bundles.json"
QUERY_URL = "https://api.steampowered.com/IStoreQueryService/Query/v1/"
BUNDLE, SUB = "bundle", "sub"
BATCH = 200                 # numbers per question, more is refused
PAGE = 100                  # packages per page of the store list
EMPTY_STOP = 25             # this many empty questions in a row: past the newest bundle
LAST_ID = 1_000_000         # never further, whatever Steam answers
SAVE_EVERY = 60
MAX_FAILURES = 6
ADULT = frozenset({3, 4})   # content descriptors: adult only sexual content, frequent nudity

OWNED = ("any", "new", "none")      # don't care / something new inside / nothing of it owned yet
KINDS = ("any", BUNDLE, SUB)
SORTS = ("per_new", "per_game", "price", "games", "new", "discount", "reviews", "votes", "ends", "name")
COLUMNS = ("name", "games", "new", "price", "per_new", "discount", "reviews", "votes", "per_game", "kind", "ends")
HIGH_FIRST = frozenset({"games", "new", "discount", "reviews", "votes"})
DOUBLE = ("store", "content", "mark", "steamdb")

# config.json key -> (default, lowest, highest)
LIMITS = {"bundles_cache_hours": (24, 1, 720), "bundles_full_days": (14, 1, 365), "bundles_pause_ms": (500, 250, 10000),
          "bundles_limit": (5000, 0, 1_000_000)}


class BundleError(Exception):
    """Steam did not answer; the text never holds an address."""


@dataclass(frozen=True)
class Pack:
    kind: str               # BUNDLE | SUB
    id: int
    name: str
    price: int              # cents
    orig: int
    discount: int           # percent, everything together
    games: int              # Steam's own count, without DLC and soundtracks
    appids: tuple[int, ...] = ()
    whole: bool = False     # only as a whole; otherwise a bundle gets cheaper by the games already owned
    ends: int = 0           # when the discount ends, 0 = no date
    rv_pct: int = -1
    rv_count: int = 0
    adult: bool = False

    @property
    def key(self) -> str:
        return f"{self.kind}:{self.id}"

    @property
    def url(self) -> str:
        return f"https://store.steampowered.com/{self.kind}/{self.id}/"

    @property
    def per_game(self) -> float:
        return self.price / max(1, self.games)


@dataclass(frozen=True)
class Hit:
    pack: Pack
    owned: int              # games inside that are in the library

    @property
    def new(self) -> int:
        return max(0, self.pack.games - self.owned)

    @property
    def per_new(self) -> Optional[float]:
        """Cents for each game that is new. A bundle leaves out what is owned, a package never does."""
        if not self.new:
            return None
        p = self.pack
        return p.price / self.new if p.kind == SUB or p.whole else p.per_game


# -- reading Steam's answers -----------------------------------------------------------
def _int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        return default


def parse_item(item: Any) -> Optional[Pack]:
    """One store item as a pack; ``None`` for everything that cannot be bought or holds no game."""
    if not isinstance(item, dict) or _int(item.get("success")) != 1 or item.get("visible") is False:
        return None
    option = item.get("best_purchase_option")
    kind = {1: SUB, 2: BUNDLE}.get(_int(item.get("item_type"), -1))
    if kind is None or not isinstance(option, dict) or option.get("requires_shipping"):
        return None
    price, games = _int(option.get("final_price_in_cents"), -1), _int(option.get("included_game_count"))
    name, number = str(item.get("name") or "").strip(), _int(item.get("id"))
    if price <= 0 or games < 1 or not name or number <= 0:
        return None
    before = max(price, _int(option.get("price_before_bundle_discount")), _int(option.get("original_price_in_cents")))
    ends = [_int(d.get("discount_end_date")) for d in option.get("active_discounts") or [] if isinstance(d, dict)]
    rating = ((item.get("reviews") or {}).get("summary_filtered") or {}) if isinstance(item.get("reviews"), dict) else {}
    count = _int(rating.get("review_count"))
    return Pack(kind, number, name[:200], price, before, min(99, round(100 * (before - price) / before)), games,
                tuple(sorted({_int(a) for a in item.get("included_appids") or [] if _int(a) > 0})),
                bool(option.get("must_purchase_as_set")), min((e for e in ends if e > 0), default=0),
                _int(rating.get("percent_positive"), -1) if count else -1, count,
                bool(ADULT & {_int(d) for d in item.get("content_descriptorids") or []}))


def _ask(url: str, query: dict, opener: Callable[..., Any]) -> dict:
    url += "?" + urllib.parse.urlencode({"input_json": json.dumps(query, separators=(",", ":"))})
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
    try:
        with opener(req, timeout=60) as resp:
            raw = resp.read()
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        response = json.loads(raw.decode("utf-8", errors="replace"))["response"]
    except urllib.error.HTTPError as exc:
        code = exc.code
        exc.close()
        raise BundleError(f"HTTP {code}") from None
    except (OSError, EOFError, ValueError, KeyError, TypeError) as exc:
        raise BundleError(exc.__class__.__name__) from None
    if not isinstance(response, dict):
        raise BundleError("unexpected answer")
    return response


def fetch_items(ids: list[dict], opener: Callable[..., Any] = urllib.request.urlopen, language: str = "english",
                data: Optional[dict] = None) -> list[dict]:
    """Store items as Steam sends them, e.g. ``[{"bundleid": 232}, {"appid": 400}]``."""
    answer = _ask(STORE_ITEMS_URL, {"ids": ids, "context": {"language": language, "country_code": STORE_COUNTRY},
                                    "data_request": {"include_reviews": True} if data is None else data}, opener)
    return [i for i in answer.get("store_items") or [] if isinstance(i, dict)]


def fetch_packages(start: int, opener: Callable[..., Any] = urllib.request.urlopen,
                   language: str = "english") -> tuple[list[dict], int]:
    """One page of the packages the store lists, and how many there are."""
    answer = _ask(QUERY_URL, {
        "query": {"start": start, "count": PAGE, "filters": {"released_only": True,
                                                             "type_filters": {"include_packages": True}}},
        "context": {"language": language, "country_code": STORE_COUNTRY},
        "data_request": {"include_reviews": True}}, opener)
    meta = answer.get("metadata") if isinstance(answer.get("metadata"), dict) else {}
    return [i for i in answer.get("store_items") or [] if isinstance(i, dict)], _int(meta.get("total_matching_records"))


# -- the cache -------------------------------------------------------------------------
_wiped = [0]                    # how often the cache was emptied or marked old


@dataclass
class Shelf:
    """All packs known so far, and how far the last walk through the store came."""
    packs: dict[str, Pack] = field(default_factory=dict)
    fetched: float = 0.0        # when the last complete walk ended
    full: float = 0.0           # when the last one through every number ended
    pending: int = 0            # an interrupted walk goes on at this step
    walk: str = ""              # "full" | "quick" while one is unfinished
    born: int = field(default_factory=lambda: _wiped[0], compare=False)
    kept: bool = False          # v4.6.2: comes from the package catalog, which looks after its age itself

    @property
    def current(self) -> bool:
        """False once the cache was emptied or marked old: read it again, do not write this one back."""
        return self.born == _wiped[0]

    def due(self, hours: float, now: Optional[float] = None) -> bool:
        return not self.kept and (bool(self.walk) or (time.time() if now is None else now) - self.fetched >= hours * 3600)


def forget() -> None:
    """The cache was emptied or marked old in the settings."""
    _wiped[0] += 1


def generation() -> int:
    return _wiped[0]


def _to_row(p: Pack) -> list:
    return [p.name, p.price, p.orig, p.discount, p.games, list(p.appids), int(p.whole), p.ends, p.rv_pct, p.rv_count,
            int(p.adult)]


def _from_row(key: str, row: Any) -> Optional[Pack]:
    try:
        kind, number = key.split(":")
        name, price, orig, discount, games, appids, whole, ends, pct, count, adult = row
        if kind not in (BUNDLE, SUB):
            return None
        return Pack(kind, int(number), str(name), int(price), int(orig), int(discount), int(games),
                    tuple(int(a) for a in appids), bool(whole), int(ends), int(pct), int(count), bool(adult))
    except (TypeError, ValueError, AttributeError):
        return None


def load(path: Path) -> Shelf:
    try:
        raw = cache_store.load(path, {}, gentle=True)
    except (OSError, ValueError):
        raw = {}
    if not isinstance(raw, dict):
        return Shelf()
    rows = raw.get("packs")
    packs = {k: p for k, p in ((k, _from_row(k, v)) for k, v in (rows if isinstance(rows, dict) else {}).items()) if p}

    def number(key: str) -> float:
        value = raw.get(key)
        return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0
    walk = raw.get("walk") if raw.get("walk") in ("full", "quick") else ""
    return Shelf(packs, number("t"), number("full"), max(0, int(number("pending"))) if walk else 0, walk)


def save(path: Path, shelf: Shelf) -> None:
    cache_store.save(path, {"version": 1, "t": round(shelf.fetched, 1), "full": round(shelf.full, 1),
                            "pending": shelf.pending, "walk": shelf.walk,
                            "packs": {k: _to_row(p) for k, p in shelf.packs.items()}})


# -- walking through the store -----------------------------------------------------------
def steps_of(shelf: Shelf, walk: str) -> tuple[list[list[int]], int]:
    """The known numbers to ask for, 200 at a time, and the first number after them."""
    known = sorted(p.id for p in shelf.packs.values() if p.kind == BUNDLE)
    after = (known[-1] if known else 0) + 1
    if walk == "full":
        after = max(1, (after + BATCH - 1) // BATCH * BATCH + 1)
        return [list(range(a, a + BATCH)) for a in range(1, after, BATCH)], after
    return [known[i:i + BATCH] for i in range(0, len(known), BATCH)], after


def refresh(path: Path, shelf: Shelf, settings: Any, *, language: str = "english", force: bool = False,
            opener: Callable[..., Any] = urllib.request.urlopen, pause: Callable[[float], None] = time.sleep,
            should_stop: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time,
            on_progress: Callable[[int, int, int], None] = lambda done, total, found: None) -> str:
    """Bring ``shelf`` up to date and store it. Returns what went wrong ("" = nothing).

    Every few weeks the walk goes through all numbers, in between only through the bundles that
    exist and the newest ones. Packs found so far count at once, so searching works meanwhile.
    """
    opts = options_from(settings)
    wait = opts["bundles_pause_ms"] / 1000
    if not shelf.walk:
        whole = force or not shelf.packs or clock() - shelf.full >= opts["bundles_full_days"] * 86400
        shelf.walk, shelf.pending = "full" if whole else "quick", 0
    steps, after = steps_of(shelf, shelf.walk)
    step, empty, failures, error = min(shelf.pending, len(steps)), 0, 0, ""
    guess = max(len(steps) + EMPTY_STOP, 620 if shelf.walk == "full" else 0)

    def stopped() -> bool:
        return should_stop() or not shelf.current

    def store() -> None:
        try:
            if shelf.current:
                save(path, shelf)
        except OSError:
            pass                    # the packs still count for this session

    def take(items: Iterable[dict], asked: Iterable[str]) -> int:
        packs = {p.key: p for p in map(parse_item, items) if p}
        fresh = dict(shelf.packs)
        for key in asked:
            if key not in packs:
                fresh.pop(key, None)        # gone from the store
        fresh.update(packs)
        shelf.packs = fresh                 # a new dict: a search may be reading the old one
        return len(packs)

    def attempt(work: Callable[[], Any]) -> Any:
        nonlocal failures, error
        while not stopped():
            try:
                answer = work()
            except BundleError as exc:
                failures, error = failures + 1, str(exc)
                if failures >= MAX_FAILURES:
                    return None
                pause(min(300.0, 60.0 * failures) if "429" in error else 5.0 * failures)
                continue
            failures, error = 0, ""
            return answer
        return None

    # packages first: only a few pages, and there is something to see right away
    start, listed = 0, set()
    while step == 0:
        page = attempt(lambda: fetch_packages(start, opener, language))
        if page is None:
            break
        take(page[0], ())
        listed |= {f"{SUB}:{_int(i.get('id'))}" for i in page[0]}
        start += PAGE
        if start >= page[1] or not page[0]:
            shelf.packs = {k: p for k, p in shelf.packs.items() if p.kind == BUNDLE or k in listed}
            break
        pause(wait)
    finished = False
    while not error and not stopped():
        if step < len(steps):
            ids = steps[step]
        else:
            first = after + (step - len(steps)) * BATCH
            if empty >= EMPTY_STOP or first > LAST_ID:
                finished = True
                break
            ids = list(range(first, first + BATCH))
        items = attempt(lambda: fetch_items([{"bundleid": i} for i in ids], opener, language))
        if items is None:
            break
        found = take(items, [f"{BUNDLE}:{i}" for i in ids])
        empty = empty + 1 if step >= len(steps) and not found else 0
        step += 1
        shelf.pending = min(step, len(steps))     # the newest numbers are asked again after a stop
        on_progress(step, max(guess, step + EMPTY_STOP - empty), len(shelf.packs))
        if step % SAVE_EVERY == 0:
            store()
        pause(wait)
    if finished:
        shelf.fetched = clock()
        if shelf.walk == "full":
            shelf.full = shelf.fetched
        shelf.walk, shelf.pending = "", 0
    store()
    return error


# -- searching ---------------------------------------------------------------------------
@dataclass
class Query:
    text: str = ""
    kind: str = "any"
    owned: str = "new"
    adult: bool = False                         # also show adult only packs
    min_games: Optional[int] = 2
    max_price: Optional[float] = None           # euros
    max_per_game: Optional[float] = None        # euros for each game that is new
    min_discount: Optional[int] = None
    min_reviews: Optional[int] = None
    min_votes: Optional[int] = None
    sort: str = "per_new"
    desc: bool = False

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, raw: Any) -> "Query":
        q = cls()
        if not isinstance(raw, Mapping):
            return q
        for f in fields(cls):
            if f.name not in raw:
                continue
            value = raw[f.name]
            if f.name in ("min_games", "min_discount", "min_reviews", "min_votes", "max_price", "max_per_game"):
                if value is None:
                    setattr(q, f.name, None)
                elif isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e9:
                    setattr(q, f.name, float(value) if f.name.startswith("max") else int(value))
            elif isinstance(value, type(getattr(q, f.name))):
                setattr(q, f.name, value)
        q.kind = q.kind if q.kind in KINDS else "any"
        q.owned = q.owned if q.owned in OWNED else "new"
        q.sort = q.sort if q.sort in SORTS else "per_new"
        q.text = q.text[:300]
        return q


PRESETS: dict[str, dict] = {
    "per_game": {},
    "most": {"min_games": 5, "max_price": 10.0, "sort": "new", "desc": True},
    "under1": {"max_price": 1.0, "sort": "new", "desc": True},
    "under5": {"max_price": 5.0, "min_games": 3, "sort": "new", "desc": True},
    "good": {"min_reviews": 80, "min_votes": 100, "max_per_game": 2.0},
    "deals": {"min_discount": 90, "sort": "discount", "desc": True},
    "ending": {"min_discount": 50, "sort": "ends"},
}


def preset_query(name: str) -> Query:
    return Query.from_dict(PRESETS.get(name, {}))


def _matches_text(words: list[str], pack: Pack, name: str) -> bool:
    for word in words:
        no = word.startswith("-") and len(word) > 1
        w = word[1:] if no else word
        hit = int(w[4:]) in pack.appids if w.startswith("app:") and w[4:].isdecimal() else w in name
        if hit == no:
            return False
    return True


def _sort_value(key: str, h: Hit) -> Any:
    p = h.pack
    return {"per_new": h.per_new, "per_game": p.per_game, "price": p.price, "games": p.games, "new": h.new,
            "discount": p.discount, "reviews": p.rv_pct if p.rv_pct >= 0 else None, "votes": p.rv_count or None,
            "ends": p.ends or None, "name": p.name.casefold()}[key]


def sort_hits(hits: list[Hit], key: str, desc: bool) -> list[Hit]:
    """Sorted; what has no value stands last either way, equal ones by price per new game and name."""
    base = sorted(hits, key=lambda h: (h.per_new is None, h.per_new or 0, h.pack.name.casefold(), h.pack.key))
    with_value = [h for h in base if _sort_value(key, h) is not None]
    without = [h for h in base if _sort_value(key, h) is None]
    return sorted(with_value, key=lambda h: _sort_value(key, h), reverse=desc) + without


def search(packs: Mapping[str, Pack], query: Query, owned: Iterable[int] = (),
           now: Optional[float] = None) -> list[Hit]:
    """Packs that fit. ``owned`` = AppIDs of the library."""
    mine = frozenset(owned)
    now = time.time() if now is None else now
    words = query.text.casefold().split()
    out = []
    for p in list(packs.values()):
        if (query.kind != "any" and p.kind != query.kind or p.adult and not query.adult
                or p.games < (query.min_games or 0)
                or query.max_price is not None and p.price > round(query.max_price * 100)
                or p.discount < (query.min_discount or 0)
                or query.min_reviews and p.rv_pct < query.min_reviews
                or p.rv_count < (query.min_votes or 0)
                or query.sort == "ends" and 0 < p.ends < now
                or words and not _matches_text(words, p, p.name.casefold())):
            continue
        hit = Hit(p, min(p.games, sum(1 for a in p.appids if a in mine)))
        if query.owned == "new" and not hit.new or query.owned == "none" and hit.owned:
            continue
        if query.max_per_game is not None and (hit.per_new is None or hit.per_new > query.max_per_game * 100 + 1e-9):
            continue
        out.append(hit)
    return sort_hits(out, query.sort, query.desc)


def contents(pack: Pack, opener: Callable[..., Any] = urllib.request.urlopen,
             language: str = "english") -> list[tuple[int, str, bool]]:
    """What is inside: ``(AppID, name, is a game)``, games first. Asks Steam for the names."""
    out = []
    for i in range(0, len(pack.appids), BATCH):
        for item in fetch_items([{"appid": a} for a in pack.appids[i:i + BATCH]], opener, language, {}):
            appid = _int(item.get("appid") or item.get("id"))
            if appid:
                out.append((appid, str(item.get("name") or f"App {appid}"), _int(item.get("type"), -1) == 0))
    return sorted(out, key=lambda e: (not e[2], e[1].casefold()))


# -- options -------------------------------------------------------------------------------
def options_from(settings: Any) -> dict[str, Any]:
    """The checked options; whatever makes no sense becomes the recommended value."""
    out: dict[str, Any] = {}
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(int(float(getattr(settings, key, default))), high))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    out["bundles_auto"] = bool(getattr(settings, "bundles_auto", True))
    double = getattr(settings, "bundles_double", DOUBLE[0])
    out["bundles_double"] = double if double in DOUBLE else DOUBLE[0]
    out["bundles_query"] = Query.from_dict(getattr(settings, "bundles_query", None)).to_dict()
    return out
