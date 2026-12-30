"""News and patch notes of the own games (v3.2.4): the rules, Steam's answers and what is kept, no window.

Everything comes from two official addresses that need neither a key nor a sign-in: the news interface of Steam's Web
API (``ISteamNews/GetNewsForApp``, one game per question) and, for the translated text of one article, the news feed of
the store. Only the number of the game goes along, never who asks.

A library can hold thousands of games, so nobody asks for all of them at once: :func:`due` puts them in line. What was
played lately is looked at every few hours, the rest once a week, and never more questions per hour than the settings
allow. :mod:`game_news_desk` does the asking.

An article is turned into plain blocks (heading, paragraph, list item, quote). No picture, script or foreign link of it
ever reaches the window or the phone.
"""
from __future__ import annotations

import html
import http.client
import json
import re
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Mapping, NamedTuple, Optional

from . import cache_store, market as mk, safe_store
from .debug_log import dlog_warn

DOC = "game_news"                       # a document in steam_cache.db
STATE_FILE = "news_marks.json"      # what was read, stars, hidden games: not a cache, so it has another name than the document
VERSION = 1
API_URL = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/"
FEED_URL = "https://store.steampowered.com/feeds/news/app/{}"
OFFICIAL_FEED = "steam_community_announcements"
STORE_NEWS = "https://store.steampowered.com/news/app/{}"
SAFE_HOSTS = frozenset({"store.steampowered.com", "steamcommunity.com", "steamstore-a.akamaihd.net"})
MAX_BYTES = 4 * 1024 * 1024
SNIPPET = 220                           # letters of the text in the list
TITLE_MAX = 200
BLOCKS_MAX = 600
TEXT_MAX = 40_000                       # letters of one article; a phone gets the same
READ_MAX = 4000                         # posts that are remembered as read one by one
DAY = 86400.0

PATCH, NEWS, PRESS = KINDS = ("patch", "news", "press")
ALL = "all"
VIEWS = (ALL, *KINDS)
RECENT, PLAYED = "recent", "played"
WHICH = (ALL, PLAYED, RECENT)           # which games are looked at
OFF, STAR = "off", "star"
NOTIFY = (OFF, STAR, RECENT, PLAYED, ALL)
NET, BUSY, CHANGED = "net", "busy", "changed"
ERRORS = {NET: "gn_err_net", BUSY: "gn_err_busy", CHANGED: "gn_err_changed"}

SWITCHES = {
    "gn_on": True,              # look by itself
    "gn_press": False,          # also articles of the press, not only of the makers
    "gn_guess": True,           # a title like "Update 1.2" counts as patch notes, also without Steam's mark
    "gn_translate": True,       # the article in the language of the app where the makers translated it
    "gn_open_reads": True,      # opening a post marks it as read
    "gn_unread": False,         # the page starts with unread posts only
    "gn_desktop": True,         # message on the PC
    "gn_phone": True,           # message on the phone
}
# key: (default, lowest, highest)
LIMITS = {
    "gn_hours_recent": (6, 1, 168),         # games with a star or played in the last two weeks: every … hours
    "gn_hours_played": (24, 1, 720),        # games that were played at some time
    "gn_hours_rest": (168, 6, 2160),        # everything else
    "gn_most_hour": (240, 10, 1200),        # questions per hour at most
    "gn_pause": (2, 1, 60),                 # seconds between two questions
    "gn_each": (5, 1, 20),                  # newest posts per game
    "gn_keep_days": (90, 7, 730),           # older posts leave the list
    "gn_bundle": (60, 0, 1440),             # minutes: news are collected into one message
}
CHOICES = {"gn_games": WHICH, "gn_notify": NOTIFY, "gn_view": VIEWS}
DEFAULTS: dict[str, Any] = {**SWITCHES, **{k: v[0] for k, v in LIMITS.items()}, "gn_games": ALL, "gn_notify": STAR,
                            "gn_view": ALL, "gn_tell": [PATCH, NEWS]}


def options_from(source: Any) -> dict[str, Any]:
    """Every ``gn_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if key in SWITCHES:
            out[key] = value if isinstance(value, bool) else default
        elif key in LIMITS:
            out[key] = int(max(LIMITS[key][1], min(LIMITS[key][2], mk.to_number(value, default))))
        elif key in CHOICES:
            out[key] = value if value in CHOICES[key] else default
        else:
            out[key] = [k for k in KINDS if k in value] if isinstance(value, (list, tuple)) else list(default)
    return out


# -- posts -------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Post:
    """One article as the list knows it."""
    appid: int
    gid: str
    title: str
    date: int = 0
    kind: str = NEWS
    source: str = ""            # who wrote it, only for the press
    url: str = ""
    text: str = ""              # its first words
    local: str = ""             # the translated title, known once the article was opened

    @property
    def name(self) -> str:
        return self.local or self.title


_TITLE = re.compile(r"""(?ix) \b(?:
      patch(?:[\s-]?notes?)? | hot\s?-?fix(?:es)? | change\s?-?logs? | (?:release|update|version|build)\s+notes?
    | (?:update|updated|version|build|release|ver|v)\.?\s*\#?\d+(?:[.,]\d+)* | \d+\.\d+(?:\.\d+)+
    | (?:small|minor|major|client|server|game|content|balance|maintenance|weekly|monthly|title)\s+update
    | update\s+(?:released|is\s+(?:out|live|now)|now\s+(?:live|available|out)) )\b""")


_CHAT = re.compile(r"(?i)\b(?:community|dev(?:eloper|elopment)?|status|progress|roadmap|sale|holiday)\s+updates?\b")


def looks_like_patch(title: str) -> bool:
    """Many makers forget Steam's mark for patch notes; most titles say it anyway."""
    if _CHAT.search(title):
        return False
    return _TITLE.search(title) is not None or title.casefold().rstrip(" !.").endswith(" update")


def _word(value: Any) -> str:
    return " ".join(html.unescape(value).split()) if isinstance(value, str) else ""


def safe_url(url: Any) -> str:
    """The address if it leads to Steam, else nothing."""
    try:
        parts = urllib.parse.urlsplit(str(url))
        good = parts.scheme == "https" and (parts.hostname or "") in SAFE_HOSTS and parts.port in (None, 443) and not parts.username
    except ValueError:
        return ""
    return str(url) if good else ""


def post_url(post: Post) -> str:
    """Where "Open on Steam" leads; a foreign address is never opened, then the news page of the game is."""
    return safe_url(post.url) or STORE_NEWS.format(post.appid)


def post_of(raw: Any, appid: int, guess: bool) -> Optional[Post]:
    if not isinstance(raw, dict):
        return None
    gid, title = str(raw.get("gid") or ""), _word(raw.get("title"))[:TITLE_MAX]
    if not re.fullmatch(r"-?\d{1,24}", gid) or not title:
        return None
    tags = raw.get("tags") if isinstance(raw.get("tags"), list) else []
    if raw.get("feed_type") != 1 and raw.get("feedname") != OFFICIAL_FEED:
        kind = PRESS
    else:
        kind = PATCH if "patchnotes" in tags or guess and looks_like_patch(title) else NEWS
    date = raw.get("date")
    return Post(appid, gid, title, int(date) if isinstance(date, (int, float)) and 0 < date < 1e11 else 0, kind,
                _word(raw.get("feedlabel"))[:80] if kind == PRESS else "", str(raw.get("url") or "")[:500],
                snippet(raw.get("contents")))


def snippet(contents: Any) -> str:
    raw = re.sub(r"\\(?=[^\[\]\s])", " ", str(contents or ""))      # shortening takes "\\[ MAPS ]" away and leaves the "\\"
    text = " ".join(b.text for b in to_blocks(raw, most=12))
    return text if len(text) <= SNIPPET else text[:SNIPPET - 1].rstrip() + "…"


# -- text of an article ------------------------------------------------------------------------------
class Block(NamedTuple):
    kind: str                   # h heading | p paragraph | li list item | q quote
    text: str


_ESCAPED = {r"\[": "\ue000", r"\]": "\ue001"}
_LOC = re.compile(r"\{STEAM_[A-Z_]+\}\S*")
_BB = re.compile(r"\[(/?)(\*|[a-z][a-z0-9_]*)(?:[ =][^\]]*)?/?\]", re.IGNORECASE)
_BB_TAGS = {"*": "li", "list": "ul", "olist": "ol", "quote": "blockquote", "url": "a", "td": "td", "th": "td", "tr": "tr",
            "h1": "h2", "h2": "h2", "h3": "h2", "h4": "h2", "h5": "h2", "h6": "h2", "p": "p", "code": "p",
            "img": "drop", "video": "drop", "previewyoutube": "drop", "youtube": "drop", "carousel": "div", "table": "div",
            "hr": "p"}
_BB_PLAIN = frozenset({"b", "i", "u", "s", "strike", "spoiler", "noparse", "color", "size", "center", "c", "sup", "sub", "expand",
                       "font", "left", "right", "dynamiclink", "emoticon", "sticker", "price", "speedlink", "tradingcard"})
_HEADS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})
_BREAKS = frozenset({"p", "div", "br", "ul", "ol", "tr", "table", "hr", "figure", "section", "article"})
_SILENT = frozenset({"script", "style", "drop", "iframe", "video", "svg", "head", "title", "noscript", "button"})
_VOID = frozenset({"br", "hr", "img", "input", "meta", "link", "source", "embed", "wbr", "area", "base", "col", "track", "param"})


def _bb_to_html(text: str) -> str:
    """Steam's own marks in square brackets become the few HTML ones the reader below knows."""
    for mark, stand_in in _ESCAPED.items():
        text = text.replace(mark, stand_in)
    text = html.escape(text, quote=False).replace("\n", "<br>")

    def tag(found: re.Match) -> str:
        close, name = found.group(1), found.group(2).lower()
        if name in _BB_PLAIN:
            return ""
        known = _BB_TAGS.get(name)
        return f"<{close}{known}>" if known else found.group(0)     # "[ MAPS ]" and "[Linux]" are words
    return _BB.sub(tag, text)


class _Reader(HTMLParser):
    def __init__(self, most: int) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[Block] = []
        self._most, self._now, self._letters = most, "", 0
        self._quotes = self._silent = 0
        self._lists = [False]           # one per open list, the first for a point without a list: is a point open?
        self._head = False
        self.cut = False

    def _kind(self) -> str:
        return "h" if self._head else "li" if any(self._lists) else "q" if self._quotes else "p"

    def flush(self) -> None:
        text, self._now = " ".join(_LOC.sub(" ", self._now).split()), ""
        if not text.strip("•-–—·*_=~ "):
            return
        if len(self.blocks) >= self._most or self._letters >= TEXT_MAX:
            self.cut = True
            return
        text = text.replace("\ue000", "[").replace("\ue001", "]")
        room = TEXT_MAX - self._letters
        if len(text) > room:
            text, self.cut = text[:room].rstrip() + "…", True
        self._letters += len(text)
        self.blocks.append(Block(self._kind(), text))

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in _SILENT:
            self._silent += tag not in _VOID
            return
        style = next((v or "" for k, v in attrs if k == "class"), "")
        head = tag in _HEADS or re.search(r"\bbb_h\d\b", style) is not None
        if tag == "td":
            self._now += "  "
        elif tag in _BREAKS or tag in ("li", "blockquote") or head:
            self.flush()
        if tag == "li":
            self._lists[-1] = True
        elif tag in ("ul", "ol"):
            self._lists.append(False)
        elif tag == "blockquote":
            self._quotes += 1
        elif head:
            self._head = True

    def handle_startendtag(self, tag: str, attrs: list) -> None:
        if tag not in _SILENT:
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag in _SILENT:
            self._silent = max(0, self._silent - 1)
            return
        if tag in _BREAKS or tag in _HEADS or tag in ("li", "blockquote"):
            self.flush()
            self._head = False
        if tag == "li":
            self._lists[-1] = False
        elif tag in ("ul", "ol"):       # "[*]" often has no end, the list ends it
            self._lists = self._lists[:-1] or [False]
        elif tag == "blockquote":
            self._quotes = max(0, self._quotes - 1)

    def handle_data(self, data: str) -> None:
        if not self._silent and len(self._now) < TEXT_MAX:
            self._now += data


_BB_SURE = re.compile(r"\[(?:/?p|/?list|/h[1-6]|/url|/b|/i|\*)\]", re.IGNORECASE)      # only the makers write like this


def _read(text: str, most: int) -> _Reader:
    if _BB_SURE.search(text) or not re.search(r"<(?:p|div|br|ul|li|a|b|i|strong|h\d|span|img)\b", text, re.IGNORECASE):
        text = _bb_to_html(text)
    reader = _Reader(most)
    reader.feed(text[:MAX_BYTES])
    reader.close()
    reader.flush()
    return reader


def to_blocks(text: str, most: int = BLOCKS_MAX) -> tuple[Block, ...]:
    """BBCode or HTML of an article as plain blocks."""
    return tuple(_read(text, most).blocks)


@dataclass(frozen=True)
class Article:
    post: Post
    blocks: tuple[Block, ...] = ()
    cut: bool = False           # longer than what is shown
    translated: bool = False


# -- Steam -------------------------------------------------------------------------------------------
class SourceError(Exception):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


class _NoOtherPlace(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith(("https://store.steampowered.com/", "https://api.steampowered.com/")):
            raise SourceError(CHANGED)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url: str, timeout: float = 25.0, opener: Any = None) -> bytes:
    """Neither cookies nor anything about the person go along. ``b""`` = Steam knows no such game or news."""
    request = urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"})
    try:
        with (opener or urllib.request.build_opener(_NoOtherPlace).open)(request, timeout=timeout) as answer:
            raw = answer.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        # Steam says 403 with "{}" for a number it has no news for; a real block comes with a page.
        if exc.code == 404 or exc.code == 403 and exc.read(64).strip() == b"{}":
            return b""
        raise SourceError(BUSY) from None
    except (OSError, ValueError, http.client.HTTPException):
        raise SourceError(NET) from None
    if len(raw) > MAX_BYTES:
        raise SourceError(CHANGED)
    return raw


Fetch = Callable[[str], bytes]


def ask_url(appid: int, count: int, press: bool, letters: int = 0) -> str:
    query = {"appid": appid, "count": count, **({} if press else {"feeds": OFFICIAL_FEED}), **({"maxlength": letters} if letters else {})}
    return API_URL + "?" + urllib.parse.urlencode(query)


def _items(raw: bytes) -> list:
    if not raw:
        return []
    try:
        box = json.loads(raw.decode("utf-8", "replace")).get("appnews")
        rows = box.get("newsitems")
    except (ValueError, AttributeError):
        raise SourceError(CHANGED) from None
    return rows if isinstance(rows, list) else []


def read_game(appid: int, opts: Mapping[str, Any], count: int = 0, get: Fetch = fetch) -> list[Post]:
    """The newest posts of one game, newest first."""
    rows = _items(get(ask_url(appid, count or opts["gn_each"], opts["gn_press"], 600)))
    posts = {p.gid: p for r in rows if (p := post_of(r, appid, opts["gn_guess"])) is not None}
    official = {(p.title.casefold(), p.date // 7200 + n) for p in posts.values() if p.kind != PRESS for n in (-1, 0, 1)}
    return sorted((p for p in posts.values() if p.kind != PRESS or (p.title.casefold(), p.date // 7200) not in official),
                  key=lambda p: -p.date)


class FeedEntry(NamedTuple):
    date: int
    title: str
    body: str


def parse_feed(text: str) -> list[FeedEntry]:
    """The items of the store's feed. Read by hand: an XML reader would follow whatever a foreign document tells it to."""
    out = []
    for item in re.findall(r"<item\b[^>]*>(.*?)</item>", text, re.DOTALL)[:100]:
        def part(name: str, item: str = item) -> str:
            found = re.search(rf"<{name}\b[^>]*>(.*?)</{name}>", item, re.DOTALL)
            inner = found.group(1).strip() if found else ""
            return inner[9:-3] if inner.startswith("<![CDATA[") and inner.endswith("]]>") else html.unescape(inner)
        try:
            date = int(parsedate_to_datetime(part("pubDate")).timestamp())
        except (TypeError, ValueError, OverflowError):
            continue
        out.append(FeedEntry(date, _word(part("title"))[:TITLE_MAX], part("description")))
    return out


def read_feed(appid: int, language: str, get: Fetch = fetch) -> list[FeedEntry]:
    return parse_feed(get(FEED_URL.format(int(appid)) + "?" + urllib.parse.urlencode({"l": language})).decode("utf-8", "replace"))


def read_article(post: Post, opts: Mapping[str, Any], language: str, get: Fetch = fetch) -> tuple[Article, dict[int, str]]:
    """The whole text, and the translated titles that came along ({date: title}).

    The feed carries the translations but only the latest posts; it has other numbers than the interface, so the
    second of the publication tells which is which."""
    titles: dict[int, str] = {}
    if post.kind != PRESS and opts["gn_translate"] and language != "english":
        try:
            entries = read_feed(post.appid, language, get)
        except SourceError as exc:
            if exc.code == BUSY:
                raise
            entries = []
        dates = [e.date for e in entries]
        titles = {e.date: e.title for e in entries if e.title and dates.count(e.date) == 1}
        body = next((e.body for e in entries if e.date == post.date and post.date in titles), "")
        if body:
            read = _read(body, BLOCKS_MAX)
            if read.blocks:
                local = titles[post.date]
                post = replace(post, local=local if local != post.title else "")
                return Article(post, tuple(read.blocks), read.cut, bool(post.local)), titles
    for raw in _items(get(API_URL + "?" + urllib.parse.urlencode({
            "appid": post.appid, "count": 5, "enddate": post.date + 1,
            **({} if post.kind == PRESS else {"feeds": OFFICIAL_FEED})}))):
        if isinstance(raw, dict) and str(raw.get("gid")) == post.gid:
            read = _read(str(raw.get("contents") or ""), BLOCKS_MAX)
            return Article(post, tuple(read.blocks), read.cut), titles
    return Article(post), titles


# -- what is kept ------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Shelf:
    """The posts of one game as Steam had them at ``at``."""
    at: float = 0.0
    name: str = ""
    posts: tuple[Post, ...] = ()


def _to_row(p: Post) -> list:
    return [p.gid, p.title, p.date, p.kind, p.source, p.url, p.text, p.local]


def _from_row(appid: int, row: Any) -> Optional[Post]:
    if not isinstance(row, list) or len(row) != 8 or row[3] not in KINDS or not isinstance(row[2], int):
        return None
    if not all(isinstance(row[i], str) for i in (0, 1, 4, 5, 6, 7)):
        return None
    return Post(appid, *row)


class Book:
    """What Steam said, in the cache database. The caller holds the lock."""

    def __init__(self, folder: Path) -> None:
        self.folder, self.path = folder, folder / f"{DOC}.json"
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        self.shelves: dict[int, Shelf] = {}
        try:
            raw = cache_store.load(self.path, {})
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("cache", f"{DOC} not read: {exc.__class__.__name__}")
            return
        games = raw.get("games") if isinstance(raw, dict) and raw.get("version") == VERSION else None
        for key, row in (games.items() if isinstance(games, dict) else ()):
            if str(key).isdigit() and isinstance(row, list) and len(row) == 3 and isinstance(row[2], list):
                appid = int(key)
                posts = tuple(p for r in row[2] if (p := _from_row(appid, r)) is not None)
                self.shelves[appid] = Shelf(float(mk.to_number(row[0], 0.0)), str(row[1]), posts)

    def look_again(self) -> bool:
        """The cache overview emptied it: what was in memory does not come back."""
        if self._seen == cache_store.generation(self.path):
            return False
        self._read()
        return True

    def save(self, appids: Iterable[int]) -> None:
        rows = {str(a): [round(s.at), s.name, [_to_row(p) for p in s.posts]] for a in appids if (s := self.shelves.get(a)) is not None}
        try:
            cache_store.write_rows(self.path, {"games": rows}, {"games": [a for a in appids if a not in self.shelves]},
                                   {"version": VERSION})
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("cache", f"{DOC} not saved: {exc.__class__.__name__}")

    def take(self, appid: int, name: str, posts: Iterable[Post], now: float, opts: Mapping[str, Any],
             old_ones: bool = False) -> list[Post]:
        """Puts the posts away and says which are new. The first look at a game is never news. ``old_ones``: for the
        page of one game also what is too old for the list; the next usual look drops it again."""
        old = self.shelves.get(appid)
        before = {p.gid: p for p in old.posts} if old is not None else {}
        fresh = []
        kept: dict[str, Post] = {}
        oldest = now - opts["gn_keep_days"] * DAY
        for p in posts:
            was = before.get(p.gid)
            if was is None and old is not None and p.date > old.at - DAY:
                fresh.append(p)
            if p.date >= oldest or old_ones:
                kept[p.gid] = replace(p, local=was.local) if was is not None and was.title == p.title else p
        for gid, p in before.items():           # a page of its own had asked for more than the usual few
            if gid not in kept and p.date >= oldest and (p.kind != PRESS or opts["gn_press"]):
                kept[gid] = p
        self.shelves[appid] = Shelf(now, name, tuple(sorted(kept.values(), key=lambda p: -p.date)))
        return [p for p in fresh if p.gid in kept]

    def put_off(self, appid: int, name: str, now: float) -> None:
        """An answer nobody understands: the game is asked again at its next turn."""
        self.shelves[appid] = replace(self.shelves.get(appid) or Shelf(name=name), at=now)

    def titles(self, appid: int, titles: Mapping[int, str]) -> bool:
        """Translated titles that came with an article."""
        shelf = self.shelves.get(appid)
        if shelf is None:
            return False
        posts = tuple(replace(p, local=new if (new := titles[p.date]) != p.title else "") if p.date in titles and p.kind != PRESS else p
                      for p in shelf.posts)
        changed = posts != shelf.posts
        if changed:
            self.shelves[appid] = replace(shelf, posts=posts)
        return changed

    def find(self, appid: int, gid: str) -> Optional[Post]:
        shelf = self.shelves.get(appid)
        return next((p for p in shelf.posts if p.gid == gid), None) if shelf is not None else None


class Marks:
    """What the person did: read posts, stars, hidden games. In the data folder, a cleared cache does not touch it."""

    def __init__(self, path: Path) -> None:
        self.path = path
        data = safe_store.read_json(path, {}, expect=dict) or {}
        self.new = not data
        read, stars, hidden, unread = (data.get(k) for k in ("read", "stars", "hidden", "unread"))
        self.all_until = int(mk.to_number(data.get("all_until"), 0))        # everything up to here counts as read
        self.read = {str(k): int(mk.to_number(v, 0)) for k, v in read.items()} if isinstance(read, dict) else {}
        self.unread = {str(k): int(mk.to_number(v, 0)) for k, v in unread.items()} if isinstance(unread, dict) else {}    # by hand, in spite of the day
        self.stars = {a for a in stars if isinstance(a, int) and a > 0} if isinstance(stars, list) else set()
        self.hidden = {a for a in hidden if isinstance(a, int) and a > 0} if isinstance(hidden, list) else set()

    def save(self) -> None:
        for box in (self.read, self.unread):
            for gid in sorted(box, key=lambda k: -box[k])[READ_MAX:]:       # the oldest go first
                del box[gid]
        self.read = {k: v for k, v in self.read.items() if not 0 < v <= self.all_until}
        try:
            safe_store.atomic_write_json(self.path, {"version": VERSION, "all_until": self.all_until, "read": self.read,
                                                     **({"unread": self.unread} if self.unread else {}),
                                                     "stars": sorted(self.stars), "hidden": sorted(self.hidden)})
        except OSError as exc:
            dlog_warn("news", f"marks not saved: {exc.__class__.__name__}")

    def is_read(self, p: Post) -> bool:
        return p.gid not in self.unread and (p.date <= self.all_until or p.gid in self.read)


# -- whose turn it is --------------------------------------------------------------------------------
@dataclass(frozen=True)
class Owned:
    """A game of the library, as much as the order needs."""
    appid: int
    name: str = ""
    minutes: int = 0
    recent: int = 0


def owned(games: Iterable[Any]) -> list[Owned]:
    return [Owned(g.appid, g.name, g.playtime_minutes, g.recent_minutes) for g in games]


def rank_of(g: Owned, stars: Iterable[int]) -> int:
    """0 = a star or played in the last two weeks, 1 = played at some time, 2 = the rest."""
    return 0 if g.appid in stars or g.recent > 0 else 1 if g.minutes > 0 else 2


HOURS = ("gn_hours_recent", "gn_hours_played", "gn_hours_rest")


def wanted(games: Iterable[Owned], opts: Mapping[str, Any], marks: Marks) -> list[Owned]:
    """The games that are looked at at all. A star always counts."""
    last = {RECENT: 0, PLAYED: 1}.get(opts["gn_games"], 2)
    return [g for g in games if g.appid not in marks.hidden and rank_of(g, marks.stars) <= last]


def due(games: Iterable[Owned], shelves: Mapping[int, Shelf], opts: Mapping[str, Any], marks: Marks, now: float,
        limit: int) -> list[Owned]:
    """Whose turn it is, the most urgent first: never read before too old, and too old by how many times its interval."""
    line = []
    for g in wanted(games, opts, marks):
        shelf, rank = shelves.get(g.appid), rank_of(g, marks.stars)
        if shelf is None or shelf.at > now + DAY:       # a clock that was wrong must not lock a game out
            line.append((0, rank, -g.recent, -g.minutes, g.appid, g))
            continue
        late = (now - shelf.at) / (opts[HOURS[rank]] * 3600)
        if late >= 1:
            line.append((1, -late, rank, -g.minutes, g.appid, g))
    return [row[-1] for row in sorted(line, key=lambda r: r[:-1])[:max(0, limit)]]


def first_ones(games: Iterable[Owned], opts: Mapping[str, Any], marks: Marks, limit: int) -> list[Owned]:
    """For "Look now": stars first, then what was played lately and most."""
    return sorted(wanted(games, opts, marks), key=lambda g: (g.appid not in marks.stars, rank_of(g, marks.stars), -g.recent, -g.minutes,
                                                             g.name.casefold()))[:limit]


# -- the list ----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    post: Post
    game: str
    read: bool = False
    star: bool = False


def rows(games: Iterable[Owned], shelves: Mapping[int, Shelf], marks: Marks, opts: Mapping[str, Any], now: float, *,
         view: str = ALL, unread: bool = False, stars: bool = False, appid: int = 0, words: str = "",
         skip: Collection[int] = ()) -> list[Row]:
    """The posts, newest first. ``appid``: only this game, then also a hidden one. ``skip``: AppIDs that stay out of the list of all."""
    names = {g.appid: g.name for g in games}
    oldest, words = now - opts["gn_keep_days"] * DAY, words.casefold().strip()
    out = []
    for a, shelf in (((appid, shelves[appid]),) if appid in shelves else () if appid else list(shelves.items())):
        if not appid and (a in marks.hidden or a in skip or names and a not in names or stars and a not in marks.stars):
            continue
        name = names.get(a) or shelf.name or f"App {a}"
        for p in shelf.posts:
            if p.date < oldest and not appid or view != ALL and p.kind != view or p.kind == PRESS and not opts["gn_press"]:
                continue
            read = marks.is_read(p)
            if unread and read or words and words not in f"{name}\n{p.title}\n{p.local}".casefold():
                continue
            out.append(Row(p, name, read, a in marks.stars))
    return sorted(out, key=lambda r: (-r.post.date, r.game.casefold(), r.post.gid))


def worth_telling(posts: Iterable[Post], games: Iterable[Owned], opts: Mapping[str, Any], marks: Marks) -> list[Post]:
    """Which new posts make a message."""
    known = {g.appid: g for g in games}
    most = {OFF: -1, STAR: -1, RECENT: 0, PLAYED: 1, ALL: 2}[opts["gn_notify"]]
    out = []
    for p in posts:
        if opts["gn_notify"] == OFF or p.kind not in opts["gn_tell"] or p.appid in marks.hidden or marks.is_read(p):
            continue
        g = known.get(p.appid)
        if p.appid in marks.stars or g is not None and rank_of(g, marks.stars) <= most:
            out.append(p)
    return out


def merge_marks(theirs: dict, ours: dict, _newer: bool = True) -> dict:
    """Two data folders become one: what was read, starred or hidden on either side stays."""
    def part(side: dict, key: str, kind: type) -> Any:
        return side[key] if isinstance(side.get(key), kind) else kind()
    return {"version": VERSION, "all_until": max(int(mk.to_number(s.get("all_until"), 0)) for s in (theirs, ours)),
            "read": {**part(theirs, "read", dict), **part(ours, "read", dict)}, "unread": {**part(theirs, "unread", dict), **part(ours, "unread", dict)},
            **{k: sorted({a for s in (theirs, ours) for a in part(s, k, list) if isinstance(a, int)}) for k in ("stars", "hidden")}}
