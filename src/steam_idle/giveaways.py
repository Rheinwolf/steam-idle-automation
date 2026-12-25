"""Free games at Epic, GOG and Prime Gaming (v5.0.2) – no window in here.

Only a signpost: it reads three public pages without any sign-in and says what is free, how long, and where the
store page is. Nothing in here claims a game.

* Epic: the list behind the store's own "Free Games" row, with start and end.
* GOG: the sections of the start page; a giveaway is a section of its own with the end.
* Prime: Amazon's monthly announcement. It names the day a game begins and never an end, so none is made up.

Every store stands for itself: when one does not answer, the others go on and its last list stays.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import safe_store
from .debug_log import dlog_warn
from .wishlist import normalize_country

STATE_FILE = "giveaways.json"
EPIC, GOG, PRIME = "epic", "gog", "prime"
STORES = (EPIC, GOG, PRIME)
NEW, ENDING, NEXT = "new", "ending", "next"
NOTICES = (NEW, ENDING, NEXT)
NOW, SOON = "now", "soon"
NET, BUSY, CHANGED = "net", "busy", "changed"           # texts: "gw_err_<code>"

EPIC_LIST = ("https://store-site-backend-static-ipv4.ak.epicgames.com/freeGamesPromotions"
             "?locale=en-US&country={country}&allowCountries={country}")
EPIC_PAGE, EPIC_GAME = "https://store.epicgames.com/free-games", "https://store.epicgames.com/{kind}/{slug}"
GOG_QUERY = "?locale=en-US&currencyCode=EUR&countryCode={country}"
GOG_START = "https://sections.gog.com/v1/pages/2f" + GOG_QUERY
GOG_SECTION = "https://sections.gog.com/v1/pages/2f/sections/{section}" + GOG_QUERY
GOG_PAGE = "https://www.gog.com/#giveaway"              # the button to claim is only on the start page
PRIME_NEWS = "https://www.amazongamestudios.com/en-us/news/articles/luna-{month}-{year}"
PRIME_PAGE = "https://luna.amazon.com/claims/home?filter=Game"
PAGES = {EPIC: EPIC_PAGE, GOG: GOG_PAGE, PRIME: PRIME_PAGE}
HOSTS = {"store-site-backend-static-ipv4.ak.epicgames.com", "sections.gog.com", "www.amazongamestudios.com"}
MAX_BYTES = 6 * 1024 * 1024
RETRY = 3600.0              # after an error
ON_TIME = 180.0             # so long after an announced start the store is asked again
KEEP = 200 * 86400.0        # how long marks of games that are gone are remembered
PRIME_HOUR = 18             # UTC; Amazon only names the day
MONTHS = ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december")

SWITCHES = {"gw_on": True, "gw_extras": False, "gw_upcoming": True, "gw_on_time": True, "gw_hide_done": False,
            "gw_desktop": True, "gw_phone": True}
# key: (default, lowest, highest)
LIMITS = {"gw_hours": (6, 1, 168), "gw_end_hours": (6, 1, 72), "gw_prime_days": (34, 7, 120)}
LISTS = {"gw_stores": (STORES, STORES), "gw_tell": (NOTICES, (NEW,))}      # allowed, default


def options_from(source: Any) -> dict[str, Any]:
    """All ``gw_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, usual) in LISTS.items():
        value = get(key, usual)
        out[key] = [x for x in (allowed if isinstance(value, (list, tuple)) else usual)
                    if not isinstance(value, (list, tuple)) or x in value]
    out["gw_country"] = normalize_country(get("gw_country", ""))
    return out


@dataclass(frozen=True)
class Gift:
    key: str
    store: str
    name: str
    start: float
    end: float = 0.0        # 0 = the store does not say
    url: str = ""
    extra: bool = False     # an add-on, not a game of its own
    via: str = ""           # Prime: where the game is redeemed
    live: bool = False      # the store itself says that it has begun (Prime never does)


class SourceError(Exception):
    """``code``: net, busy or changed."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


class Missing(Exception):
    """This page does not exist (yet)."""


# -- reading the stores --------------------------------------------------------------------------------
def _allowed(url: str) -> bool:
    parts = urllib.parse.urlsplit(url)
    return parts.scheme == "https" and parts.hostname in HOSTS


class _SameHosts(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        if not _allowed(newurl):
            raise urllib.error.HTTPError(newurl, 502, "redirected elsewhere", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str, timeout: float = 25.0) -> str:
    """The page as text. Neither cookies nor anything about the person go along."""
    if not _allowed(url):
        raise SourceError(CHANGED)
    request = urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation", "Accept-Language": "en-US"})
    try:
        with urllib.request.build_opener(_SameHosts).open(request, timeout=timeout) as answer:
            raw = answer.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        if exc.code in (404, 410):
            raise Missing from None
        raise SourceError(BUSY) from None
    except (OSError, ValueError, urllib.error.URLError):
        raise SourceError(NET) from None
    if len(raw) > MAX_BYTES:
        raise SourceError(CHANGED)
    return raw.decode("utf-8", "replace")


Fetch = Callable[[str], str]


def _time(value: Any) -> float:
    try:
        when = dt.datetime.fromisoformat(re.sub(r"\.\d+", "", str(value)).replace("Z", "+00:00"))
        return (when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)).timestamp()
    except (ValueError, OverflowError):
        return 0.0


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list:
    return value if isinstance(value, list) else []


def _json(text: str) -> dict:
    try:
        data = json.loads(text)
    except ValueError:
        raise SourceError(CHANGED) from None
    if not isinstance(data, dict):
        raise SourceError(CHANGED)
    return data


def _name(value: Any) -> str:
    return " ".join(str(value or "").split())[:120]


def _day(when: float) -> str:
    return dt.datetime.fromtimestamp(when, dt.timezone.utc).strftime("%Y-%m-%d")


def _slug(name: str) -> str:
    return re.sub(r"\W+", "-", name.casefold()).strip("-")[:80]


EPIC_EXTRAS = {"ADD_ON", "DLC", "CONSUMABLE", "UNLOCKABLE", "VIRTUAL_CURRENCY", "SEASON", "PASS"}


def _epic_url(row: dict) -> str:
    slugs = [_dict(m).get("pageSlug") for m in (*_list(row.get("offerMappings")),
                                               *_list(_dict(row.get("catalogNs")).get("mappings")))]
    for slug in (*slugs, row.get("productSlug")):       # "urlSlug" is often only a number, so it does not count
        slug = str(slug or "").removesuffix("/home").strip("/")
        if re.fullmatch(r"[A-Za-z0-9][\w-]*", slug):
            return EPIC_GAME.format(kind="bundles" if row.get("offerType") == "BUNDLE" else "p", slug=slug)
    return EPIC_PAGE


def parse_epic(text: str) -> list[Gift]:
    rows = _dict(_dict(_dict(_json(text).get("data")).get("Catalog")).get("searchStore")).get("elements")
    if not isinstance(rows, list):
        raise SourceError(CHANGED)
    out: dict[str, Gift] = {}
    for row in map(_dict, rows):
        promos = _dict(row.get("promotions"))
        blocks = [(b, live) for part, live in (("upcomingPromotionalOffers", False), ("promotionalOffers", True))
                  for b in _list(promos.get(part))]
        for block, live in blocks:
            for offer in map(_dict, _list(_dict(block).get("promotionalOffers"))):
                if _dict(offer.get("discountSetting")).get("discountPercentage") != 0:     # what is left to pay
                    continue
                start, end, name = _time(offer.get("startDate")), _time(offer.get("endDate")), _name(row.get("title"))
                if start and end > start and name and row.get("id"):
                    key = f"{EPIC}:{str(row['id'])[:64]}:{_day(start)}"
                    out[key] = Gift(key, EPIC, name, start, end, _epic_url(row), row.get("offerType") in EPIC_EXTRAS,
                                    live=live)
    return list(out.values())


def gog_section(text: str) -> str:
    """The number of the giveaway on GOG's start page, "" when there is none."""
    rows = _json(text).get("sections")
    if not isinstance(rows, list):
        raise SourceError(CHANGED)
    for row in map(_dict, rows):
        if row.get("sectionType") == "GIVEAWAY_SECTION":
            section = str(row.get("sectionId") or "")
            if not re.fullmatch(r"[\w-]{1,80}", section):
                raise SourceError(CHANGED)
            return section
    return ""


def parse_gog(text: str, now: float) -> list[Gift]:
    props = _dict(_json(text).get("properties"))
    product, end = _dict(props.get("product")), _time(props.get("endDate"))
    name = _name(product.get("title"))
    if not name:
        raise SourceError(CHANGED)
    if end and end <= now:
        return []
    # A game can be given away again later, so the day it ends belongs to the key.
    key = f"{GOG}:{_slug(str(product.get('slug') or name))}:{_day(end) if end else ''}"
    return [Gift(key, GOG, name, now, end, GOG_PAGE, live=True)]


class _Lines(HTMLParser):
    """Headings and list entries of a page, in their order."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[tuple[str, str]] = []
        self._tag, self._text = "", ""

    def handle_starttag(self, tag: str, attrs: Any) -> None:
        if tag in ("h1", "h2", "h3", "h4", "li"):
            self._close()
            self._tag = tag

    def handle_endtag(self, tag: str) -> None:
        if tag == self._tag:
            self._close()

    def handle_data(self, data: str) -> None:
        if self._tag:
            self._text += data

    def _close(self) -> None:
        if self._tag and self._text.strip():
            self.out.append((self._tag[0], _name(self._text)))
        self._tag, self._text = "", ""


_PRIME_LINE = re.compile(r"(.+?)\s*\(([A-Za-z]{3,9})\.? (\d{1,2}), ([^()]{2,40})\)")


def parse_prime(text: str, year: int, month: int) -> list[Gift]:
    """The PC games of one monthly announcement: ``Bloodshed (December 3, Epic Games Store)``."""
    page = _Lines()
    page.feed(text)
    page.close()
    out: list[Gift] = []
    inside = False
    for kind, line in page.out:
        if kind == "h":
            inside = line.rstrip(": ").upper() == "PC"
            continue
        found = _PRIME_LINE.fullmatch(line) if inside else None
        named = next((i for i, m in enumerate(MONTHS, 1) if found and m.startswith(found[2].lower()[:3])), 0)
        if not found or not named:
            continue
        # A list for January may still name a day of December.
        try:
            start = dt.datetime(year + (named < month - 6) - (named > month + 6), named, int(found[3]), PRIME_HOUR,
                                tzinfo=dt.timezone.utc).timestamp()
        except ValueError:
            continue
        name = _name(found[1])
        out.append(Gift(f"{PRIME}:{year}-{month:02}:{_slug(name)}", PRIME, name, start, 0.0, PRIME_PAGE, via=found[4]))
    if not out:
        raise SourceError(CHANGED)
    return out


def _months(now: float, days: int) -> list[tuple[int, int]]:
    """The months whose games may still be listed, the current one first."""
    today, oldest = (dt.datetime.fromtimestamp(x, dt.timezone.utc) for x in (now, now - days * 86400))
    year, month, out = today.year, today.month, []
    while (year, month) >= (oldest.year, oldest.month):
        out.append((year, month))
        year, month = (year, month - 1) if month > 1 else (year - 1, 12)
    return out


def look_prime(get: Fetch, now: float, days: int, have: Iterable[Gift]) -> list[Gift]:
    """This month is always read, an older one only until it is known."""
    known: dict[str, list[Gift]] = {}
    for g in have:
        known.setdefault(g.key.split(":")[1], []).append(g)
    out: list[Gift] = []
    for i, (year, month) in enumerate(_months(now, days)):
        kept = known.get(f"{year}-{month:02}")
        if i and kept:
            out += kept
            continue
        try:
            out += parse_prime(get(PRIME_NEWS.format(month=MONTHS[month - 1], year=year)), year, month)
        except Missing:         # usual on the first days of a month; later the address must have changed
            if i == 0 and dt.datetime.fromtimestamp(now, dt.timezone.utc).day > 7:
                raise SourceError(CHANGED) from None
    return out


def look(store: str, o: dict[str, Any], country: str, now: float, have: Iterable[Gift] = (),
         get: Fetch = fetch) -> list[Gift]:
    """What ``store`` gives away now and soon. Raises :class:`SourceError`."""
    try:
        if store == EPIC:
            return parse_epic(get(EPIC_LIST.format(country=country)))
        if store == GOG:
            section = gog_section(get(GOG_START.format(country=country)))
            return parse_gog(get(GOG_SECTION.format(section=section, country=country)), now) if section else []
        return look_prime(get, now, o["gw_prime_days"], have)
    except Missing:
        raise SourceError(CHANGED) from None


# -- what is remembered --------------------------------------------------------------------------------
def _num(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


class Memory:
    """``giveaways.json``. Belongs to one thread; the window only gets :class:`Row`."""

    def __init__(self, path: Path) -> None:
        self.path = path
        data = _dict(safe_store.read_json(path, {}, expect=dict))
        stores = _dict(data.get("stores"))
        self.gifts: dict[str, list[Gift]] = {}
        self.checked: dict[str, float] = {}         # last try
        self.error: dict[str, str] = {}
        for store in STORES:
            part = _dict(stores.get(store))
            self.gifts[store] = [g for g in (self._gift(store, r) for r in _list(part.get("gifts"))) if g is not None]
            self.checked[store] = _num(part.get("checked"))
            error = part.get("error")
            self.error[store] = error if error in (NET, BUSY, CHANGED) else ""
        self.told = {str(k): {n: _num(v.get(n)) for n in NOTICES if v.get(n)}
                     for k, v in _dict(data.get("told")).items() if isinstance(v, dict)}
        self.done = {str(k): _num(v) for k, v in _dict(data.get("done")).items()}

    @staticmethod
    def _gift(store: str, row: Any) -> Optional[Gift]:
        row = _dict(row)
        key, name, url = str(row.get("key") or ""), _name(row.get("name")), str(row.get("url") or "")
        if not key.startswith(store + ":") or not name:
            return None
        return Gift(key, store, name, _num(row.get("start")), _num(row.get("end")),
                    url if url.startswith(("https://store.epicgames.com/", GOG_PAGE, PRIME_PAGE)) else PAGES[store],
                    row.get("extra") is True, str(row.get("via") or "")[:40], row.get("live") is True)

    def save(self) -> None:
        stores = {s: {"checked": self.checked[s], "error": self.error[s],
                      "gifts": [{"key": g.key, "name": g.name, "start": g.start, "end": g.end, "url": g.url,
                                 "extra": g.extra, "via": g.via, "live": g.live} for g in self.gifts[s]]} for s in STORES}
        try:
            safe_store.atomic_write_json(self.path, {"stores": stores, "told": self.told, "done": self.done})
        except OSError as exc:
            dlog_warn("giveaways", f"state not saved: {exc.__class__.__name__}")

    def answer(self, store: str, found: Any, now: float) -> None:
        """``found`` = the list, or the code of the error."""
        self.checked[store] = now
        if isinstance(found, str):
            self.error[store] = found
            return
        self.error[store] = ""
        begun = {g.key: g.start for g in self.gifts[store]}
        if store == GOG:            # GOG names no start: the first look that saw it counts
            found = [Gift(g.key, g.store, g.name, begun.get(g.key, g.start), g.end, g.url, live=True) for g in found]
        self.gifts[store] = list(found)
        alive = {g.key for rows in self.gifts.values() for g in rows}
        for marks in (self.done, self.told):
            for key in [k for k in marks if k not in alive]:
                stamp = marks[key] if isinstance(marks[key], float) else max(marks[key].values(), default=0.0)
                if now - stamp > KEEP:
                    del marks[key]


@dataclass(frozen=True)
class Row:
    gift: Gift
    state: str              # now or soon
    ending: bool = False
    done: bool = False


def rows(m: Memory, o: dict[str, Any], now: float) -> list[Row]:
    """What the list shows: free now first, what ends next on top."""
    out = []
    for store in o["gw_stores"]:
        for g in m.gifts[store]:
            until = g.end or (g.start + o["gw_prime_days"] * 86400 if store == PRIME else now + 1)
            if until <= now or g.extra and not o["gw_extras"]:
                continue
            # An announced name is often a wrapping ("Mystery Game 10"): only the store knows when it is open.
            begun = g.start <= now if store == PRIME else g.live
            out.append(Row(g, NOW if begun else SOON, begun and 0 < g.end - now <= o["gw_end_hours"] * 3600,
                           g.key in m.done))
    return sorted(out, key=lambda r: (r.state != NOW, r.gift.start if r.state == SOON else r.gift.end or 9e12,
                                      STORES.index(r.gift.store), -r.gift.start, r.gift.name.casefold()))


def notices(m: Memory, o: dict[str, Any], now: float) -> list[tuple[str, Gift]]:
    """News nobody has heard yet; they count as told from here on."""
    out = []
    for r in rows(m, o, now):
        told = m.told.get(r.gift.key, {})
        fits = [NEXT] if r.state == SOON and r.gift.start > now else \
            [NEW, *([ENDING] if r.ending else [])] if r.state == NOW else []
        fresh = [n for n in fits if n in o["gw_tell"] and n not in told]
        if r.done or not fresh:
            continue
        out.append((ENDING if ENDING in fresh else fresh[0], r.gift))      # one line per game, not two
        m.told[r.gift.key] = {**told, **{n: now for n in fresh}}
    return out


def due(m: Memory, o: dict[str, Any], now: float) -> list[str]:
    """The stores whose turn it is."""
    if not o["gw_on"]:
        return []
    out = []
    for store in o["gw_stores"]:
        last = m.checked[store]
        late = [g.start for g in m.gifts[store] if o["gw_on_time"] and store != PRIME and not g.live and g.start <= now]
        wait = min(RETRY, o["gw_hours"] * 3600) if m.error[store] or late else o["gw_hours"] * 3600
        begins = any(last < start + ON_TIME <= now for start in late)
        if last > now or now - last >= wait or begins:          # "> now": the clock was wrong once
            out.append(store)
    return out
