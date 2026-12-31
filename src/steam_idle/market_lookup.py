"""What things are worth on Steam's market, for the pages the browser shows (v3.6.4).

Three questions of the extension end here, and none of them can buy or sell anything:

* ``things`` – the signs on many things at once (search, inventory, trade offer). Only from the caches the market and
  the inventory of the program fill anyway, so a page full of cards costs Steam no question.
* ``thing``  – the one thing whose page is open. If its price is too old, Steam is asked without any login; the change
  over a month and a year and the span of the last year come from the price history.
* ``cards``  – what is missing for a badge and what it costs, from the list of ``card_buy``. Reading it is a click of the
  person, and Steam's page for buying is only an address: the button is pressed there.
"""
from __future__ import annotations

import re
import sqlite3
import threading
import time
import urllib.request
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import cache_store, card_buy as cb, card_farming as cf, kept, market as mk, market_catalog as mc, price_history as ph
from .debug_log import dlog_debug

ASK_SECONDS = 6.0           # each of the two questions; the extension waits 20 seconds
WAIT_SECONDS = 5.0          # for another page that is asking right now; then the caches have to do
AGAIN_SECONDS = 300.0       # a question that failed is not put again before that
HISTORY_HOURS = 72          # the change over a month is no other one tomorrow
KEEP_SECONDS = 15.0         # an inventory page asks several times in a row; the list is read once
MAX_THINGS, MAX_ASSETS = 100, 300
MAX_FAILED = 500
FOREVER = 24 * 366 * 50.0   # hours: an old price is better than none, its age is told
_ASSET = re.compile(r"\d{1,10}_\d{1,20}_\d{1,20}", re.A)
_NO_PRICE = mk.Price()


def key_of(app: Any, name: Any) -> str:
    if type(app) is not int or not 0 < app < 2 ** 32 or not isinstance(name, str) or not 0 < len(name) <= 300:
        raise ValueError("thing")
    return mk.market_key(app, name)


def money(cents: Optional[int]) -> Optional[float]:
    return None if cents is None else cents / 100


class _Mine:
    """The kept inventory of one account."""

    def __init__(self, items: Iterable[mk.Item] = (), fetched: float = 0.0) -> None:
        self.items = [i for i in items if i.hash_name]
        self.fetched = fetched
        self.by_asset: dict[str, mk.Item] = {}
        self.by_key: dict[str, mk.Item] = {}
        self.count: dict[str, int] = {}
        for i in self.items:
            self.by_key.setdefault(i.market_key, i)
            self.count[i.market_key] = self.count.get(i.market_key, 0) + i.count
            for asset in i.assets:
                self.by_asset[f"{i.app}_{i.context}_{asset}"] = i


class MarketLookup:
    def __init__(self, settings: Callable[[], Any], folder: Callable[[], Path], cards: Callable[[], Optional[cb.Desk]] = lambda: None,
                 opener: Callable[..., Any] = urllib.request.urlopen, clock: Callable[[], float] = time.time) -> None:
        self.settings, self.folder, self._cards, self._clock = settings, folder, cards, clock
        self.client = mk.OpenMarket(lambda req, timeout=ASK_SECONDS: opener(req, timeout=min(timeout, ASK_SECONDS)))
        self._rules = mk.Cleaned(mk.options_from, mk.DEFAULTS)
        self._lock = threading.Lock()           # one question at a time, however many pages are open
        self._failed: dict[str, float] = {}
        self._rest = 0.0                        # Steam said "too many requests": quiet until then
        self._mine: tuple[tuple, _Mine] = ((), _Mine())
        self._mine_at = 0.0

    @property
    def on(self) -> bool:
        return bool(self.settings().browser_market)

    # -- what is there already ---------------------------------------------------------------------
    def _path(self, name: str) -> Path:
        return Path(self.folder()) / name

    def _entries(self, name: str, part: str, keys: Iterable[str]) -> dict[str, Any]:
        """A broken or missing cache is only a missing sign."""
        try:
            found = cache_store.load_entries(self._path(name), part, keys)
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_debug("browser", f"{name} not read: {exc.__class__.__name__}")
            return {}
        return {k: v for k, v in found.items() if isinstance(v, dict)}

    def _account(self) -> tuple[str, int]:
        """Whose inventory it is and in which currency that account counts."""
        s = self.settings()
        steam_id = str(cf.steamid_from_login_secure(s.free_steam_login_secure) or str(s.steam_id or "").strip())
        try:
            accounts = cache_store.load_head(self._path(ph.CACHE_FILE)).get("accounts")
        except (OSError, ValueError, sqlite3.Error):
            accounts = None
        known = mk.to_number(accounts.get(steam_id), 0) if isinstance(accounts, dict) else 0
        return steam_id, known if known in mk.CURRENCIES else self._rules(s)["market_currency"]

    def _own(self, steam_id: str) -> _Mine:
        path = self._path(kept.INVENTORY + ".json")
        sign, now = (str(path), steam_id, cache_store.generation(path)), time.monotonic()
        if sign != self._mine[0] or now - self._mine_at > KEEP_SECONDS:
            found = _Mine()
            if steam_id.isdigit():
                lists = kept.Shelf(steam_id, path.parent).lists({"items": mk.Item, "steam_items": mk.Item})
                # the inventory page reads everything, the market window only Steam's own things
                found = _Mine(*next((lists[n] for n in ("items", "steam_items") if lists.get(n, ([], 0.0))[0]), ([], 0.0)))
            self._mine, self._mine_at = (sign, found), now
        return self._mine[1]

    def _prices(self, keys: Iterable[str], currency: int) -> dict[str, mk.Price]:
        wanted = {f"{currency}|{k}": k for k in keys}
        out = {}
        for name, row in self._entries(mk.PRICES_FILE, "prices", wanted).items():
            if "time" in row:
                price = mk.Price(row.get("lowest"), row.get("median"), mk.to_number(row.get("volume"), 0), float(mk.to_number(row["time"], 0.0)))
                if price.known:
                    out[wanted[name]] = price
        return out

    def _rate(self, currency: int) -> Optional[float]:
        """How much of ``currency`` a US dollar is, as the walk through the market learned it."""
        if currency == mc.USD:
            return 1.0
        try:
            rates = cache_store.load_head(self._path(mc.CACHE_FILE)).get("rates")
        except (OSError, ValueError, sqlite3.Error):
            return None
        found = rates.get(str(currency)) if isinstance(rates, dict) else None
        rate = mk.to_number(found[0], 0.0) if isinstance(found, list) and found else 0.0
        return rate if rate > 0 else None

    def _walked(self, keys: Iterable[str], currency: int) -> dict[str, mk.Price]:
        """What the catalogue of the whole market knows, turned into the own currency. Good for a sign, not for a sale."""
        rate = self._rate(currency)
        if rate is None:
            return {}
        games: dict[int, list[str]] = {}
        for key in keys:
            app, name = mk.split_key(key)
            games.setdefault(app, []).append(name)
        out = {}
        for app, names in games.items():
            try:
                rows = cache_store.load_entries(self._path(mc.CACHE_FILE), mc.part_of(app), names)
            except (OSError, ValueError, sqlite3.Error):
                continue
            for name, row in rows.items():
                thing = mc.from_row(app, name, row)
                if thing is not None and thing.price > 0:
                    out[mk.market_key(app, name)] = mk.Price(max(1, round(thing.price * rate)), None, 0, thing.day * float(ph.DAY))
        return out

    def _net(self, price: Optional[mk.Price], currency: int, item: Optional[mk.Item]) -> Optional[int]:
        """What the seller gets by the price rule of the market window, the same sum as in the inventory of the program."""
        asked = mk.asking_price(price, self._rules(self.settings()))
        return mk.seller_gets(asked, mk.Wallet(currency), item.game_fee if item is not None else None) if asked else None

    def _line(self, price: Optional[mk.Price], currency: int, item: Optional[mk.Item], owned: int, about: bool) -> dict[str, Any]:
        price = price or _NO_PRICE
        return {"price": money(price.lowest if price.lowest is not None else price.median), "net": money(self._net(price, currency, item)),
                "owned": owned, "asked": round(price.time), "about": about}

    # -- many things -------------------------------------------------------------------------------
    def things(self, names: Any, assets: Any, whole: bool = False) -> Optional[dict[str, Any]]:
        """``names``: pairs of AppID and market name, ``assets``: ``app_context_id`` as Steam writes it into the page."""
        if not isinstance(names, list) or len(names) > MAX_THINGS or not isinstance(assets, list) or len(assets) > MAX_ASSETS \
                or not all(isinstance(n, list) and len(n) == 2 for n in names):
            raise ValueError("things")
        asked = {key_of(*n): n for n in names}
        wanted = [a for a in assets if isinstance(a, str) and _ASSET.fullmatch(a)]
        if not self.on:
            return None
        steam_id, currency = self._account()
        mine = self._own(steam_id) if wanted or whole or asked else _Mine()
        found = {a: mine.by_asset[a] for a in wanted if a in mine.by_asset}
        keys = {*asked, *(i.market_key for i in found.values() if i.marketable)}
        if whole:
            keys.update(i.market_key for i in mine.items if i.marketable)
        prices = self._prices(keys, currency)
        shown = {*asked, *(i.market_key for i in found.values() if i.marketable)}
        walked = self._walked(shown - prices.keys(), currency)

        def line(key: str, owned: int) -> dict[str, Any]:
            return self._line(prices.get(key) or walked.get(key), currency, mine.by_key.get(key), owned, key not in prices and key in walked)
        out: dict[str, Any] = {
            "currency": mk.CURRENCIES[currency],
            "things": [line(key, mine.count.get(key, 0)) for key in asked],     # in the order of the question
            "assets": {a: line(i.market_key, i.count) for a, i in found.items() if i.marketable}}
        if len(out["things"]) != len(names):        # the same thing twice: the page asks for each only once
            raise ValueError("things")
        if whole:
            out["inventory"] = self._sum(mine, prices, currency)
        return out

    def _sum(self, mine: _Mine, prices: dict[str, mk.Price], currency: int) -> Optional[dict[str, Any]]:
        if not mine.items:
            return None
        value = unpriced = 0
        for i in mine.items:
            if i.marketable:
                net = self._net(prices.get(i.market_key), currency, i)
                value += (net or 0) * i.count
                unpriced += i.count if net is None else 0
        return {"pieces": sum(i.count for i in mine.items), "value": money(value), "unpriced": unpriced, "asked": round(mine.fetched)}

    # -- one thing ---------------------------------------------------------------------------------
    def thing(self, app: Any, name: Any) -> Optional[dict[str, Any]]:
        key = key_of(app, name)
        if not self.on:
            return None
        steam_id, currency = self._account()
        now = self._clock()
        turn = self._lock.acquire(timeout=WAIT_SECONDS)
        try:
            price = self._prices([key], currency).get(key)
            hours = self._rules(self.settings())["market_price_hours"]
            if turn and (price is None or not 0 <= now - price.time < hours * 3600):
                fresh = self._ask("price", key, lambda: self.client.price(key, currency))
                if fresh is not None and fresh.known:
                    price = fresh
                    self._keep_price(key, currency, fresh)
                elif fresh is not None:
                    self._note(f"price {key}")          # nobody offers it: once in a while is enough
            short, days = self._history(key, currency, turn)
        finally:
            if turn:
                self._lock.release()
        walked = {} if price is not None else self._walked([key], currency)
        mine = self._own(steam_id)
        out = self._line(price or walked.get(key), currency, mine.by_key.get(key), mine.count.get(key, 0), key in walked)
        out.update(currency=mk.CURRENCIES[currency], sold=price.volume if price is not None else 0,
                   month=short.month if short is not None else None, year=short.year if short is not None else None, low=None, high=None)
        if days is not None:
            rate = 1.0 if days.currency == currency else self._rate(currency) if days.currency == mc.USD else None
            year = [p for day, p, _sold in days.days if day > now // ph.DAY - 365]
            if rate is not None and year:
                out.update(low=money(max(1, round(min(year) * rate))), high=money(max(1, round(max(year) * rate))))
        return out

    def _note(self, what: str) -> None:
        if len(self._failed) >= MAX_FAILED:
            self._failed.clear()
        self._failed[what] = self._clock()

    def _ask(self, kind: str, key: str, question: Callable[[], Any]) -> Any:
        """``None`` = not now. After "too many requests" everything here is quiet as long as the market window would be."""
        now, what = self._clock(), f"{kind} {key}"
        if now < self._rest or 0 <= now - self._failed.get(what, 0.0) < AGAIN_SECONDS:
            return None
        try:
            return question()
        except mk.MarketError as exc:
            dlog_debug("browser", f"market {kind}: {exc.code}")
            if exc.code == "limit":
                self._rest = now + 60 * self._rules(self.settings())["market_backoff_minutes"]
            self._note(what)
            return None

    def _keep_price(self, key: str, currency: int, price: mk.Price) -> None:
        """Beside the prices of the market window, without touching what it keeps in memory."""
        name = f"{currency}|{key}"
        row = self._entries(mk.PRICES_FILE, "prices", [name]).get(name, {})
        try:
            cache_store.write_rows(self._path(mk.PRICES_FILE), {"prices": {name: {
                **row, "lowest": price.lowest, "median": price.median, "volume": price.volume, "time": price.time}}})
        except (OSError, sqlite3.Error) as exc:
            dlog_debug("browser", f"price not kept: {exc.__class__.__name__}")

    def _history(self, key: str, currency: int, ask: bool = True) -> tuple[Optional[ph.Short], Optional[ph.History]]:
        name = f"{currency}|{key}"
        row = self._entries(ph.CACHE_FILE, ph.SHORT, [name]).get(name)
        fetched = float(mk.to_number(row.get("time"), 0.0)) if row else 0.0
        if ask and not 0 <= self._clock() - fetched < HISTORY_HOURS * 3600:
            fresh = self._ask("history", key, lambda: ph.fetch(self.client, key))
            if fresh is not None:
                counts_in = fresh.currency or currency
                fresh = ph.History(counts_in, fresh.days, fresh.time)
                short = ph.shorten(fresh)
                try:
                    cache_store.write_rows(self._path(ph.CACHE_FILE), {
                        ph.ITEMS: {f"{counts_in}|{key}": ph.to_row(fresh)},
                        ph.SHORT: {name: {"time": int(short.time), "last": short.last, "month": short.month, "year": short.year, "in": counts_in}}},
                        head={"version": 1})
                except (OSError, sqlite3.Error) as exc:
                    dlog_debug("browser", f"history not kept: {exc.__class__.__name__}")
                return short, fresh
        if row is None:
            return None, None
        counts_in = mk.to_number(row.get("in"), 0) or currency
        old = f"{counts_in}|{key}"
        return (ph.Short(fetched, row.get("last"), row.get("month"), row.get("year"), counts_in),
                ph.from_row(counts_in, self._entries(ph.CACHE_FILE, ph.ITEMS, [old]).get(old)))

    # -- the cards of a badge ----------------------------------------------------------------------
    def cards(self, appid: int, foil: bool = False, do: str = "") -> Optional[dict[str, Any]]:
        """``do``: ``read`` asks for the badge and its prices, ``opened`` notes that Steam's page for buying was opened."""
        if do not in ("", "read", "opened"):
            raise ValueError("do")
        if not self.on:
            return None
        desk = self._cards()
        if desk is None:
            return {"login": False}
        key = f"{appid}{'f' if foil else ''}"
        if do == "read" and not desk.running:
            desk.ask_prices([key], cb.TOP_LEVEL[foil])
        elif do == "opened":
            desk.note_opened([key])
        out: dict[str, Any] = {"login": True, "job": desk.job, "wait": desk.wait, "error": desk.error, "currency": mk.CURRENCIES[desk.currency],
                               "read": False, "known": False}
        row = desk.row(key, cb.TOP_LEVEL[foil])
        if row is None:
            out["looked"] = desk.fresh          # the badges are known and this one is not among them
            return out
        found, badge = desk.book.sets.get(key), row.badge
        out.update(known=True, level=badge.level, top=row.target, have=badge.have, total=badge.total, read=row.read)
        if not row.read or badge.level >= row.target:
            return out
        one = desk.row(key, badge.level + 1)
        if one is None or not one.read:     # the badges are being read anew at this very moment
            return {**out, "read": False}
        current = desk.current(row)
        out.update(
            asked=round(found.time) if found is not None else 0, current=current,
            next=self._need(one), full=self._need(row), pages=[p.url for p in desk.pages([one])] if current and one.basket else [],
            cards=[{"name": n.card.name, "owned": n.card.owned, "need": n.count, "price": money(n.cost) if n.on_sale else None,
                    "market": n.card.hash_name} for n in one.needs if n.count])
        return out

    @staticmethod
    def _need(row: cb.Row) -> dict[str, Any]:
        return {"cards": row.pieces, "cost": None if row.pieces and not row.basket else money(row.cost), "nowhere": row.nowhere}
