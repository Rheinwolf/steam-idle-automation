"""Which missing trading cards the exchange bot of SteamCardExchange has in stock (v4.3.4).

Only shown and linked: this module never sends a trade offer and never touches Steam. The site's
own inventory page reads one public list with every game; the app asks for the same list when the
person presses the button and keeps it for hours. No login, cookie or account number goes along.

The list only counts *different* cards per game ("5 of 8"), so for a badge it gives a certain and a
possible number. The page of a single game names the cards; it is read when a set is opened.
``flutter_preview/lib/core/trade_stock.dart`` follows the same rules, both are checked with
``tests/fixtures/shared/trade_stock.json``.
"""

from __future__ import annotations

import html
import json
import re
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import cache_store
from .market import Badge, SetCard

SITE = "https://www.steamcardexchange.net"
LIST_URL = SITE + "/api/request.php?GetInventory"
MATCHER_URL = "https://www.steamtradematcher.com/"     # card for card with people, needs a login there
USER_AGENT = "SteamIdleAutomation (card stock)"
STOCK_FILE = "trade_stock.json"         # a document in steam_cache.db
MAX_BYTES = 20_000_000


class TradeError(Exception):
    """The site did not answer or answered something else than its list."""


@dataclass(frozen=True)
class BotGame:
    worth: int = 0          # credits per card
    total: int = 0          # different cards of the set
    stocked: int = 0        # how many of them the bot has
    open: bool = True       # the site pauses trading for games whose cards are new


@dataclass(frozen=True)
class BotCard:
    name: str
    stock: int = 0
    price: Optional[int] = None     # credits; the last copy costs more


def game_url(appid: int) -> str:
    return f"{SITE}/index.php?inventorygame-appid-{int(appid)}"


def _whole(value: Any) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(value)
    return max(0, value)


def parse_stock(data: Any) -> dict[int, BotGame]:
    """``[[appid, name, state, enabled, marketable], worth, stock, [total, different, sets]]`` per game."""
    out: dict[int, BotGame] = {}
    for row in (data.get("data") if isinstance(data, dict) else None) or []:
        try:
            about, worth, _stock, (total, stocked, _sets) = row
            out[_whole(about[0])] = BotGame(_whole(worth), _whole(total), min(_whole(stocked), _whole(total)),
                                            bool(about[3]))
        except (TypeError, ValueError, IndexError):
            continue
    return out


_CARD_RE = re.compile(r'<div class="text-sm break-words">(.*?)</div>(.*?)(?=<div class="text-sm break-words">|\Z)', re.S)
_STOCK_RE = re.compile(r"Stock:\s*(\d+)")
_PRICE_RE = re.compile(r"You Pay\):\s*(?:<[^>]*>\s*)*(\d+)")


def parse_game(page: str) -> list[BotCard]:
    """The cards on the page of one game."""
    out = []
    for name, rest in _CARD_RE.findall(page or ""):
        stock, price = _STOCK_RE.search(rest), _PRICE_RE.search(rest)
        if stock:
            out.append(BotCard(html.unescape(re.sub(r"<[^>]+>", "", name)).strip(), int(stock[1]),
                               int(price[1]) if price else None))
    return out


def same_name(name: str) -> str:
    """Card names without the small differences between Steam and the site."""
    return " ".join(re.sub(r"\((?:Trading Card)\)\s*$", "", name, flags=re.I).split()).casefold()


def find_card(cards: Iterable[BotCard], name: str) -> Optional[BotCard]:
    wanted = same_name(name)
    return next((c for c in cards if same_name(c.name) == wanted), None)


def available(badge: Badge, game: Optional[BotGame]) -> tuple[int, int]:
    """How many of the missing cards are certainly and at most in stock.

    With 5 of 8 cards in stock and 4 missing, at most 3 of the 4 can be sold out: one is certain.
    """
    if game is None or badge.foil or badge.ready or not badge.missing or not game.open:
        return 0, 0
    most = min(badge.missing, game.stocked)
    if game.total != badge.total:       # the site knows another set: nothing is certain
        return 0, most
    return max(0, badge.missing - (game.total - game.stocked)), most


def exact(cards: Iterable[SetCard], bot: Iterable[BotCard]) -> Optional[int]:
    """How many missing cards of an opened set are in stock; ``None`` when a name is unknown there."""
    bot = list(bot)
    found = [find_card(bot, c.name) for c in cards if not c.owned]
    return None if any(f is None for f in found) else sum(f.stock > 0 for f in found if f)


def fits(badge: Badge, game: Optional[BotGame], opts: Any, found: Optional[tuple[int, int]] = None) -> bool:
    """Does the badge list show this one with the chosen filter? ``found``: a better count than the list's."""
    wanted = opts["market_trade_filter"]
    if wanted == "all":
        return True
    certain, most = found or available(badge, game)
    if not most or (wanted == "complete" and certain < badge.missing):
        return False
    missing, credits = opts["market_trade_max_missing"], opts["market_trade_max_credits"]
    return (not missing or badge.missing <= missing) and (not credits or game is None or game.worth <= credits)


class StockBook:
    """The last list and the pages already read, in the cache database next to the other caches."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        raw = cache_store.load(self.path, {}) or {}
        self.time = float(raw.get("time") or 0)
        self.games: dict[int, BotGame] = {}
        for key, row in (raw.get("games") or {}).items():
            if str(key).isdigit() and isinstance(row, list) and len(row) == 4:
                self.games[int(key)] = BotGame(int(row[0]), int(row[1]), int(row[2]), bool(row[3]))
        self.pages: dict[int, tuple[float, list[BotCard]]] = {
            int(key): (float(p.get("time") or 0), [BotCard(str(n), int(s), c) for n, s, c in p.get("cards") or []])
            for key, p in (raw.get("pages") or {}).items() if str(key).isdigit() and isinstance(p, dict)}

    def _look_again(self) -> None:
        """The cache overview refreshed or deleted it: what was in memory does not come back."""
        if self._seen != cache_store.generation(self.path):
            self._read()

    def fresh(self, hours: float, now: Optional[float] = None) -> bool:
        self._look_again()
        return bool(self.games) and _young(self.time, hours, now)

    def cards(self, appid: int, hours: float, now: Optional[float] = None) -> Optional[list[BotCard]]:
        self._look_again()
        when, cards = self.pages.get(appid, (0.0, []))
        return cards if cards and _young(when, hours, now) else None

    def put(self, games: dict[int, BotGame], now: Optional[float] = None) -> None:
        self.games, self.time = games, time.time() if now is None else now
        self.save()

    def put_cards(self, appid: int, cards: list[BotCard], now: Optional[float] = None) -> None:
        self.pages[appid] = (time.time() if now is None else now, cards)
        self.save()

    def save(self) -> None:
        with self._lock:
            cache_store.save(self.path, {
                "time": self.time,
                "games": {str(a): [g.worth, g.total, g.stocked, int(g.open)] for a, g in self.games.items()},
                "pages": {str(a): {"time": when, "cards": [[c.name, c.stock, c.price] for c in cards]}
                          for a, (when, cards) in self.pages.items()}})


def _young(when: float, hours: float, now: Optional[float]) -> bool:
    return 0 <= (time.time() if now is None else now) - when < hours * 3600


class TradeClient:
    """Two kinds of requests, both without any login."""

    def __init__(self, opener: Optional[Callable[..., Any]] = None) -> None:
        self._open = opener or urllib.request.urlopen

    def _get(self, url: str) -> str:
        try:
            with self._open(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=30) as resp:
                return resp.read(MAX_BYTES).decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            raise TradeError(f"HTTP {exc.code}") from exc
        except OSError as exc:
            raise TradeError(str(getattr(exc, "reason", exc))) from exc

    def stock(self) -> dict[int, BotGame]:
        try:
            games = parse_stock(json.loads(self._get(LIST_URL)))
        except ValueError as exc:
            raise TradeError("?") from exc
        if not games:
            raise TradeError("?")
        return games

    def cards(self, appid: int) -> list[BotCard]:
        return parse_game(self._get(game_url(appid)))
