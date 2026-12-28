"""What was really paid for the games, out of Steam's own purchase history (v3.3.0) – no window in here.

Steam shows every person their purchases at ``store.steampowered.com/account/history``. With the web login the
program has for the free packages it can read that page, so nobody has to type prices by hand. Only reading:
nothing is bought, returned or changed there. Kept in ``purchases.json``, per Steam account, on this PC.

The page knows names, not AppIDs, so a purchase is matched by its name: exactly as written, or without what a
shop adds to it ("Deluxe Edition"). What does not match is listed and can be assigned by hand. A cart has only one
total; it is shared out in the proportion of the normal prices, and such a price is marked as an estimate.
"""
from __future__ import annotations

import calendar
import html
import json
import re
import threading
import time
import unicodedata
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import price_target, safe_store

FILE = "purchases.json"
VERSION = 1
HISTORY_URL = "https://store.steampowered.com/account/history/"
MORE_URL = "https://store.steampowered.com/account/AjaxLoadMoreHistory/"
HELP_URL = "https://help.steampowered.com/en/wizard/HelpWithMyPurchase?transid="
PAGES_MAX = 200                         # of 50 to 100 lines each; market traders have many
PAGE_BYTES = 8 * 1024 * 1024
ROWS_MAX = 20000
DAY = 86400.0
REFUND_DAYS, REFUND_MINUTES = 14, 120   # Steam's rule for giving a game back

BUY, GIFT, INGAME, REFUND = KINDS = ("buy", "gift", "ingame", "refund")
DEADLINE, CHEAPER = NOTICES = ("deadline", "cheaper")
REGULAR, CURRENT, NOTHING = ELSE = ("regular", "current", "none")      # a game without a known purchase
BY_PRICE, EVEN = SPLIT = ("price", "even")
NOT_A_GAME = 0                          # assigned by hand: this line is no game of the library

SWITCHES = {"paid_on": False, "paid_dlc": False, "paid_gifts": True, "paid_ingame": True, "paid_guard": True, "paid_desktop": True,
            "paid_phone": True}
# key: (default, lowest, highest)
LIMITS = {"paid_days": (1, 1, 30), "paid_tell_days": (2, 1, 13), "paid_cheaper": (20, 1, 90)}
CHOICES = {"paid_else": (ELSE, REGULAR), "paid_split": (SPLIT, BY_PRICE)}


def options_from(source: Any) -> dict[str, Any]:
    """All ``paid_*`` settings, checked. ``source`` = Settings or a dict."""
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
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    value = get("paid_tell", NOTICES)
    out["paid_tell"] = [n for n in NOTICES if n in value] if isinstance(value, (list, tuple)) else list(NOTICES)
    return out


# -- one purchase --------------------------------------------------------------------------------------
@dataclass
class Item:
    name: str
    back: bool = False          # this one was refunded


@dataclass
class Buy:
    """One line of the purchase history. ``cents``: the whole of it, always positive."""
    id: str
    at: float
    kind: str
    cents: int
    currency: str
    items: list[Item] = field(default_factory=list)

    @property
    def all_back(self) -> bool:
        return bool(self.items) and all(i.back for i in self.items)

    def to_dict(self) -> dict:
        return {"id": self.id, "at": int(self.at), "kind": self.kind, "cents": self.cents, "currency": self.currency,
                "items": [{"name": i.name, **({"back": True} if i.back else {})} for i in self.items]}

    @classmethod
    def read(cls, raw: Any) -> Optional["Buy"]:
        if not isinstance(raw, dict) or raw.get("kind") not in KINDS or not isinstance(raw.get("items"), list):
            return None
        items = [Item(_clean(i.get("name")), i.get("back") is True) for i in raw["items"] if isinstance(i, dict) and _clean(i.get("name"))]
        return cls(str(raw.get("id") or "")[:80], float(_whole(raw.get("at"))), raw["kind"], _whole(raw.get("cents")),
                   str(raw.get("currency") or "")[:3], items)


def _whole(value: Any) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e15 else 0


def _clean(value: Any) -> str:
    return " ".join(str(value or "").split())[:200]


# -- reading the page ----------------------------------------------------------------------------------
_VOID = {"br", "img", "input", "hr", "meta", "link", "wbr", "source", "area", "col"}
_CELL = re.compile(r"\bwht_(date|type|items|total)\b")


@dataclass
class _Node:
    tag: str
    classes: str
    parts: list = field(default_factory=list)       # texts and nodes

    def text(self, skip: str = "") -> str:
        return "".join(p if isinstance(p, str) else " " if skip and skip in p.classes else f" {p.text(skip)} " for p in self.parts)

    def nodes(self) -> list["_Node"]:
        return [p for p in self.parts if isinstance(p, _Node)]

    def marked(self, word: str) -> bool:
        return word in self.classes or any(n.marked(word) for n in self.nodes())


class _Rows(HTMLParser):
    """Collects the lines ``wallet_table_row`` with their cells. Survives tags that are not closed."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[tuple[str, dict[str, _Node]]] = []
        self._cells: Optional[dict[str, _Node]] = None
        self._stack: list[_Node] = []

    def handle_starttag(self, tag: str, attrs: list) -> None:
        a = {k: v or "" for k, v in attrs}
        classes = a.get("class", "")
        if tag == "tr":
            self._stack, self._cells = [], None
            if "wallet_table_row" in classes:
                self._cells = {}
                self.rows.append((a.get("onclick", "") + " " + a.get("data-href", ""), self._cells))
        elif self._cells is not None and tag == "td":
            found = _CELL.search(classes)
            node = _Node(tag, classes)
            self._stack = [node]
            if found:
                self._cells[found[1]] = node
        elif self._stack:
            if tag == "br":
                self._stack[-1].parts.append("\n")
            if tag not in _VOID:
                node = _Node(tag, classes)
                self._stack[-1].parts.append(node)
                self._stack.append(node)
            href = a.get("href", "")
            if "transid=" in href and self.rows:
                self.rows[-1] = (self.rows[-1][0] + " " + href, self.rows[-1][1])

    def handle_endtag(self, tag: str) -> None:
        if tag in ("tr", "table"):
            self._stack, self._cells = [], None
            return
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i].tag == tag:
                del self._stack[i:]
                return

    def handle_data(self, data: str) -> None:
        if self._stack:
            self._stack[-1].parts.append(data)


_MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}


def day_of(text: str) -> float:
    """``"12 Jul, 2024"`` or ``"Jul 12, 2024"`` at noon UTC, 0 = no date."""
    words = re.findall(r"[A-Za-z]+|\d+", text)
    month = next((_MONTHS[w[:3].lower()] for w in words if w[:3].lower() in _MONTHS), 0)
    numbers = [int(w) for w in words if w.isdigit()]
    year = next((n for n in numbers if 2000 <= n < 2200), 0)
    day = next((n for n in numbers if 1 <= n <= 31), 0)
    if not month or not year or not day or day > calendar.monthrange(year, month)[1]:
        return 0.0
    return float(calendar.timegm((year, month, day, 12, 0, 0)))


_AMOUNT = re.compile(r"\d[\d.,\s\u00a0\u202f']*(?:--)?")


def amount_of(text: str) -> Optional[tuple[int, str]]:
    """``"1.234,56€"`` -> ``(123456, "EUR")``. Steam writes cents with two digits or not at all: ``"¥ 1,200"``, ``"5,--€"``."""
    found = _AMOUNT.search(text)
    if found is None:
        return None
    number = re.sub(r"[\s\u00a0\u202f']", "", found[0]).replace("--", "00").rstrip(".,")
    if len(number) >= 3 and number[-3] in ".,":
        whole, cents = number[:-3], number[-2:]
    else:
        whole, cents = number, "00"
    whole = re.sub(r"\D", "", whole)
    return int((whole or "0") + cents), price_target.currency_of(text)


_WALLET = re.compile(r"\bwallet (credit|code|funds)\b|\bsteam wallet\b", re.I)


def _kind(label: str) -> str:
    """The word in the column "Type"; "" = nothing that was bought (market, wallet, conversion)."""
    label = label.casefold()
    if "market" in label or "conversion" in label:
        return ""
    if "refund" in label:
        return REFUND
    if "gift" in label:
        return GIFT
    if "game" in label:                 # "In-Game Purchase"
        return INGAME
    return BUY if "purchase" in label else ""


def parse_rows(text: str) -> tuple[list[Buy], int]:
    """The purchases in a piece of the page, and how many lines it had (market and wallet included)."""
    parser = _Rows()
    parser.feed(text)
    parser.close()
    out: list[Buy] = []
    for link, cells in parser.rows:
        if not {"date", "items", "type", "total"} <= set(cells):
            continue
        labels = [n.text() for n in cells["type"].nodes() if n.text().strip()] or [cells["type"].text()]
        kind, at, sum_ = _kind(labels[0]), day_of(cells["date"].text()), amount_of(cells["total"].text("wth_payment"))
        if not kind or not at or sum_ is None:
            continue
        cell = cells["items"]
        whole = "refunded" in cell.classes or "refunded" in cells["total"].classes
        lines = [n for n in cell.nodes() if n.tag == "div" and "wth_payment" not in n.classes]
        items = [Item(_clean(n.text("wth_payment")), whole or n.marked("refunded")) for n in lines] if lines else \
            [Item(_clean(cell.text("wth_payment")), whole or cell.marked("refunded"))]
        items = [i for i in items if i.name]
        if kind == REFUND:
            for i in items:
                i.back = True
        if not items or all(_WALLET.search(i.name) for i in items):
            continue                    # topping up the wallet is no spending: that comes with what is bought from it
        found = re.search(r"transid=(\d+)", html.unescape(link))
        ident = found[1] if found else f"{int(at)}:{kind}:{sum_[0]}:{items[0].name}"
        out.append(Buy(f"{ident}:refund" if kind == REFUND else ident, at, kind, sum_[0], sum_[1], items))
    return out, len(parser.rows)


def cursor_of(page: str) -> Optional[dict]:
    """``g_historyCursor = {…}``: where the next piece begins; ``None`` = this was all."""
    found = re.search(r"g_historyCursor\s*=\s*(\{.*?\})\s*;", page, re.S)
    if found is None:
        return None
    try:
        raw = json.loads(found[1])
    except ValueError:
        return None
    return raw if isinstance(raw, dict) and raw else None


def _form(cursor: Mapping[str, Any], sessionid: str) -> bytes:
    pairs = [(f"cursor[{k}]", "" if v is None else str(v)) for k, v in cursor.items() if isinstance(v, (str, int, float, type(None)))]
    return urllib.parse.urlencode([*pairs, ("sessionid", sessionid)]).encode()


class HistoryError(Exception):
    """``code``: login (Steam does not know who asks), page (the page looks different), net."""

    def __init__(self, code: str, text: str = "") -> None:
        super().__init__(text or code)
        self.code = code


LOGIN, PAGE, NET = "login", "page", "net"


def fetch(session: Any, known: Iterable[str] = (), *, stop: Callable[[], bool] = lambda: False, pause: Callable[[float], None] = time.sleep,
          step: Callable[[int], None] = lambda _n: None) -> tuple[list[Buy], bool]:
    """Reads the purchase history, the newest first. Stops at a piece whose purchases are all in ``known``.

    The second value: ``True`` = read to the very end, ``False`` = the older ones are the known ones."""
    from .freepackages import USER_AGENT

    known, headers = set(known), {"User-Agent": USER_AGENT, "Accept-Language": "en"}
    with session.open(urllib.request.Request(HISTORY_URL + "?l=english", headers=headers), timeout=40) as resp:
        page = resp.read(PAGE_BYTES).decode("utf-8", errors="replace")
        final = str(getattr(resp, "geturl", lambda: "")())
    if "/login" in final or "wallet_history_table" not in page and "g_historyCursor" not in page:
        raise HistoryError(LOGIN if "/login" in final or "global_action_link" in page and "/login/" in page else PAGE)
    found = re.search(r'g_sessionID\s*=\s*"([^"]+)"', page)
    sessionid = found[1] if found else session.current_sessionid()
    rows, lines = parse_rows(page)
    if not lines and cursor_of(page) is None and "wallet_history_table" in page and "<td" in page:
        raise HistoryError(PAGE)
    out, cursor, seen = list(rows), cursor_of(page), 0
    for number in range(2, PAGES_MAX + 1):
        step(len(out))
        if cursor is None:
            return out, True
        if known and rows and all(b.id in known for b in rows):
            return out, False
        if stop():
            raise HistoryError(NET, "stopped")
        pause(1.0)
        request = urllib.request.Request(MORE_URL, data=_form(cursor, sessionid), headers={
            **headers, "X-Requested-With": "XMLHttpRequest", "Referer": HISTORY_URL, "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"})
        with session.open(request, timeout=40) as resp:
            try:
                raw = json.loads(resp.read(PAGE_BYTES).decode("utf-8", errors="replace"))
            except ValueError:
                raise HistoryError(PAGE, f"page {number}") from None
        if not isinstance(raw, dict):
            raise HistoryError(PAGE, f"page {number}")
        rows, lines = parse_rows(f"<table>{raw.get('html') or ''}</table>")
        out += rows
        following = raw.get("cursor")
        seen = seen + 1 if not lines else 0
        cursor = following if isinstance(following, dict) and following and following != cursor and seen < 3 else None
    return out, False


# -- names -> AppIDs -------------------------------------------------------------------------------------
# Not "bundle", "pack" or "upgrade": those are several games, or an extra.
_EXTRA = r"(?:the |digital |standard |deluxe |super |ultimate |gold |premium |complete |definitive |special |legendary |enhanced |limited |collector s |goty |" \
         r"game of the year |launch |starter |full |anniversary |supporter |founder s |day one |early access |vr )"
_EDITION = re.compile(rf" {_EXTRA}*(?:edition|version)$|(?<=\S) (?:goty|game of the year|early access|retail|steam key|key|row|ru vpn|cis)$")


def key_of(name: str) -> str:
    """The name without capital letters, signs and accents: ``"DOOM® Eternal"`` -> ``"doom eternal"``."""
    text = unicodedata.normalize("NFKD", re.sub(r"[™®©]|\((?:tm|r|c)\)", "", name, flags=re.I)).casefold()
    text = "".join(ch if ch.isalnum() else "" if unicodedata.combining(ch) else " " for ch in text.replace("'", " ").replace("’", " ").replace("&", " and "))
    return " ".join(text.split())


def without_edition(key: str) -> str:
    """``"hades deluxe edition"`` -> ``"hades"``; what is only an edition stays as it is."""
    while True:
        short = _EDITION.sub("", " " + key).strip()
        if not short or short == key:
            return key
        key = short


class Names:
    """Finds the game a purchase belongs to. Two games with the same name are nobody's: that has to be told by hand."""

    def __init__(self, games: Mapping[int, str], hand: Optional[Mapping[str, int]] = None) -> None:
        self.hand, self.games = dict(hand or {}), games
        self._full: dict[str, int] = {}
        self._short: dict[str, int] = {}
        for table, make in ((self._full, key_of), (self._short, lambda n: without_edition(key_of(n)))):
            for appid, name in games.items():
                key = make(name)
                if key:
                    table[key] = -1 if key in table else appid

    def find(self, name: str) -> Optional[int]:
        """The AppID, ``NOT_A_GAME`` (told so by hand) or ``None`` = not known."""
        key = key_of(name)
        if key in self.hand:
            return self.hand[key]
        short = without_edition(key)
        for table, word in ((self._full, key), (self._full, short), (self._short, short)):
            if table.get(word, -1) > 0:
                return table[word]
        return None

    def base_of(self, name: str) -> Optional[int]:
        """The game an extra belongs to: ``"Hades - Soundtrack"`` -> Hades."""
        for cut in reversed([m.start() for m in re.finditer(r"\s[-–—]\s|:\s", name)]):
            appid = self._full.get(key_of(name[:cut]), -1)
            if appid > 0:
                return appid
        return None


# -- what came out of it ---------------------------------------------------------------------------------
@dataclass(frozen=True)
class Line:
    """One item of one purchase, as the lists show it."""
    id: str                     # purchase and place in it
    at: float
    kind: str
    name: str
    cents: int                  # its share
    currency: str
    appid: Optional[int] = None     # None = not known, 0 = no game, told by hand
    guess: bool = False         # shared out of a cart
    back: bool = False          # refunded
    extra: bool = False         # an extra of this game (DLC, soundtrack)


@dataclass(frozen=True)
class Sum:
    """Everything in the main currency."""
    currency: str = ""
    spent: int = 0
    refunded: int = 0
    years: tuple[tuple[int, int], ...] = ()     # the newest first
    others: tuple[tuple[str, int], ...] = ()    # other currencies


def shares(cents: int, weights: list[Optional[int]]) -> list[int]:
    """Shares ``cents`` out in the proportion of ``weights``; evenly when one of them is not known. The sum stays exact."""
    if not weights:
        return []
    known = [w for w in weights if w is not None and w > 0]
    parts = [float(w or 0) for w in weights] if len(known) == len(weights) else [1.0] * len(weights)
    whole, out, done, run = sum(parts), [], 0, 0.0
    for part in parts:
        run += part
        upto = round(cents * run / whole)
        out.append(upto - done)
        done = upto
    return out


def main_currency(buys: Iterable[Buy]) -> str:
    """The currency of the newest purchase: a person who has moved compares with today's prices."""
    newest = max((b for b in buys if b.kind != REFUND and b.currency), key=lambda b: b.at, default=None)
    return newest.currency if newest is not None else ""


def lines_of(buys: Iterable[Buy], names: Names, regular: Callable[[int], Optional[int]], opts: Mapping[str, Any]) -> list[Line]:
    """Every bought item with its share, the newest first. ``regular``: the normal price of a game in cents."""
    out: list[Line] = []
    for b in buys:
        if b.kind == REFUND:
            continue
        ids = [None if b.kind in (GIFT, INGAME) else names.find(i.name) for i in b.items]
        weights = [regular(a) if a else None for a in ids] if opts["paid_split"] == BY_PRICE else [None] * len(ids)
        for n, (item, appid, cents) in enumerate(zip(b.items, ids, shares(b.cents, weights))):
            base = names.base_of(item.name) if appid is None and b.kind == BUY else None
            out.append(Line(f"{b.id}/{n}", b.at, b.kind, item.name, cents, b.currency, base if appid is None else appid,
                            len(b.items) > 1, item.back, base is not None))
    return sorted(out, key=lambda x: (-x.at, x.name.casefold()))


def prices_of(lines: Iterable[Line], currency: str, opts: Mapping[str, Any]) -> dict[int, tuple[int, bool, float]]:
    """AppID -> (cents, only shared out, day of the purchase). The newest purchase of a game counts, refunded ones do not."""
    out: dict[int, tuple[int, bool, float]] = {}
    lines = [x for x in lines if x.appid and x.kind == BUY and not x.back and x.currency == currency]
    for x in sorted((x for x in lines if not x.extra), key=lambda x: x.at):
        out[x.appid] = (x.cents, x.guess, x.at)     # type: ignore[index]
    if opts["paid_dlc"]:
        for x in lines:
            if x.extra and x.appid in out:          # an extra alone does not tell what the game has cost
                cents, guess, at = out[x.appid]
                out[x.appid] = (cents + x.cents, guess or x.guess, at)
    return out


def total(buys: Iterable[Buy], opts: Mapping[str, Any]) -> Sum:
    """What was spent, refunds taken off. A purchase that was returned as a whole never counts, whether Steam lists the
    refund as a line of its own or not."""
    buys = [b for b in buys if (b.kind != GIFT or opts["paid_gifts"]) and (b.kind != INGAME or opts["paid_ingame"])]
    main = main_currency(buys)
    gone = [(b.cents, b.currency) for b in buys if b.kind != REFUND and b.all_back]
    years: dict[int, int] = {}
    others: dict[str, int] = {}
    refunded = sum(cents for cents, currency in gone if currency == main)
    for b in buys:
        if b.kind == REFUND:
            if (b.cents, b.currency) in gone:
                gone.remove((b.cents, b.currency))
                continue
            cents = -b.cents
            if b.currency == main:
                refunded += b.cents
        elif b.all_back:
            continue
        else:
            cents = b.cents
        if b.currency == main:
            year = time.gmtime(b.at).tm_year
            years[year] = years.get(year, 0) + cents
        else:
            others[b.currency] = others.get(b.currency, 0) + cents
    return Sum(main, sum(years.values()), refunded, tuple(sorted(years.items(), reverse=True)), tuple(sorted(others.items())))


def refund_until(at: float, minutes: float, now: float) -> float:
    """Until when Steam takes the game back without asking, 0 = no longer."""
    until = at + REFUND_DAYS * DAY
    return until if at and now < until and minutes < REFUND_MINUTES else 0.0


# -- the file ----------------------------------------------------------------------------------------------
@dataclass
class Book:
    """What is known about one account."""
    good: float = 0.0           # when Steam answered last, 0 = never
    full: bool = False          # read to the very first purchase
    buys: list[Buy] = field(default_factory=list)
    hand: dict[str, int] = field(default_factory=dict)      # name (key_of): AppID, 0 = no game
    told: list[str] = field(default_factory=list)           # news that was reported: kind:line

    def take(self, buys: Iterable[Buy], full: bool, now: float) -> int:
        """New purchases; one that is known already gets its newest state (a refund). Returns how many are new."""
        old = {b.id: b for b in self.buys}
        fresh = {b.id: b for b in buys}
        new = sum(ident not in old for ident in fresh)
        self.full = full or self.full and bool(old)
        merged = fresh if full else {**old, **fresh}
        self.buys = sorted(merged.values(), key=lambda b: (-b.at, b.id))[:ROWS_MAX]
        self.good = now
        return new

    def assign(self, name: str, appid: Optional[int]) -> None:
        """By hand: this line is that game; ``None`` = let the program find it again."""
        key = key_of(name)
        if not key:
            return
        if appid is None:
            self.hand.pop(key, None)
        else:
            self.hand[key] = appid

    def to_dict(self) -> dict:
        return {"good": int(self.good), "full": self.full, "buys": [b.to_dict() for b in self.buys],
                "hand": dict(sorted(self.hand.items())), "told": sorted(set(self.told))}

    @classmethod
    def read(cls, raw: Any) -> "Book":
        raw = raw if isinstance(raw, dict) else {}
        buys, hand, told = raw.get("buys"), raw.get("hand"), raw.get("told")
        rows = [Buy.read(b) for b in buys] if isinstance(buys, list) else []
        return cls(float(_whole(raw.get("good"))), raw.get("full") is True, [b for b in rows if b is not None and b.id and b.at],
                   {str(k): _whole(v) for k, v in hand.items() if k} if isinstance(hand, dict) else {},
                   [str(x) for x in told] if isinstance(told, list) else [])


def books_from(raw: Any) -> dict[str, Book]:
    accounts = raw.get("accounts") if isinstance(raw, dict) else None
    return {str(k): Book.read(v) for k, v in accounts.items()} if isinstance(accounts, dict) else {}


def books_to(books: Mapping[str, Book]) -> dict:
    return {"version": VERSION, "accounts": {k: b.to_dict() for k, b in books.items()}}


def load(path: Path) -> dict[str, Book]:
    return books_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, books: Mapping[str, Book]) -> None:
    safe_store.atomic_write_json(path, books_to(books))


def merge(theirs: Any, ours: Any, newer: bool) -> dict:
    """Two data folders become one. ``newer``: ``theirs`` is the newer file. Purchases only ever get more; what was read last wins."""
    a, b = books_from(theirs), books_from(ours)
    out: dict[str, Book] = {}
    for account in {**b, **a}:
        first, second = a.get(account) or Book(), b.get(account) or Book()
        if first.good < second.good or first.good == second.good and not newer:
            first, second = second, first
        buys = {x.id: x for x in (*second.buys, *first.buys)}
        out[account] = Book(first.good, first.full or second.full, sorted(buys.values(), key=lambda x: (-x.at, x.id)),
                            {**second.hand, **first.hand}, sorted({*first.told, *second.told}))
    return books_to(out)


# -- for the parts of the program that need a price or a day --------------------------------------------------
_lock = threading.Lock()
_days: dict[int, float] = {}            # appid: when it was bought


def set_known(prices: Mapping[int, tuple[int, bool, float]], opts: Mapping[str, Any]) -> None:
    global _days
    with _lock:
        _days = {a: at for a, (_cents, _guess, at) in prices.items()} if opts["paid_guard"] else {}
    price_target.set_paid({a: cents / 100 for a, (cents, _guess, _at) in prices.items()}, opts["paid_else"])


def first_days(first: Mapping[int, float]) -> dict[int, float]:
    """For the refund guard: the real day of the purchase instead of the day the program saw the game first."""
    with _lock:
        return {**first, **{a: at for a, at in _days.items() if a in first}}
