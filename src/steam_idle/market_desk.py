"""The Market window without a window (v1.6.1, exchange bot v1.9.1): what is loaded, what runs, what may be sent.

The Python window shows a :class:`MarketDesk`. Slow work runs on one
background thread at a time and can be stopped; ``changed`` is called from that thread after every
step. Selling, new prices, turning into gems, crafting, booster packs and taking listings back need
``confirmed=True``, which the windows only pass after the person has said yes to the exact list.
"""

from __future__ import annotations

import math
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Sequence, Union

from . import card_farming as cf, community_login, config as cfg, kept, market as mk, sale_pace as sp, trade_stock as ts
from .cache_manager import age_text
from .debug_log import dlog_info, dlog_warn

SELL_PRICE_HOURS = 1.0      # before a sale older prices are asked for again
SELL_ORDER_HOURS = 0.1      # buy orders move faster
SKIP_PROTECTED = "protected"
SAVE_EVERY = 25             # prices of a long run are written down in between (v2.3.8)


# the options page: key and kind of control; the rest is folded away under "Advanced"
BASIC_OPTIONS = (("market_sell_enabled", "check"), ("market_strategy", "choice"), ("market_min_price", "money"),
                 ("market_keep_copies", "int"), ("market_keep_foil", "check"), ("market_daily_items", "int"),
                 ("market_sell_pause", "seconds"),
                 ("market_trade_bot", "check"), ("market_trade_filter", "trade_filter"))
MORE_OPTIONS = (("market_undercut", "int"), ("market_adjust_percent", "int"), ("market_review_above", "money"),
                ("market_daily_value", "money"), ("market_kinds", "kinds"), ("market_exclude", "text"),
                *sp.OPTIONS[1:], ("market_price_pause", "seconds"), ("market_backoff_minutes", "int"),
                ("market_currency", "currency"), ("market_destroy_enabled", "check"),
                ("market_orders_with_prices", "check"), ("market_order_min_percent", "int"),
                ("market_order_levels", "int"), ("market_reprice_raise", "check"), ("market_reprice_max_drop", "int"),
                ("market_reprice_min_change", "int"), ("market_reprice_min_days", "int"),
                ("market_booster_keep", "int"), ("market_booster_gems_keep", "int"), ("market_booster_max", "int"),
                ("market_booster_untradable", "check"),
                ("market_trade_max_missing", "int"), ("market_trade_max_credits", "int"), ("market_trade_auto", "check"),
                ("market_trade_details", "check"))
CACHE_OPTIONS = (("market_price_hours", "int"), ("market_trade_hours", "int"))      # v2.4.3: in the cache settings
# choices of one word: values and the beginning of their texts
CHOICES = {"choice": (mk.STRATEGIES, "mk_strategy_"), "sell_order": (sp.ORDERS, "sp_order_"), "trade_filter": (mk.TRADE_FILTERS, "mk_trade_filter_")}


def option_label(t: Callable[..., str], key: str) -> str:
    """The text of an option with its recommended value where one word says it."""
    label = t("mk_opt_" + key.removeprefix("market_"))
    value = mk.DEFAULTS[key]
    if key == "market_strategy":
        return t("pace_rec", label=label, value=t("mk_strategy_" + value))
    if key == "market_trade_filter":
        return t("pace_rec", label=label, value=t("mk_trade_filter_" + value))
    if isinstance(value, (bool, str)) or key == "market_currency":
        return label
    text = f"{value:g}"
    return t("pace_rec", label=label, value=text.replace(".", ",") if t("mk_comma") == "," else text)


class NotAllowed(Exception):
    """Something would be sent although it is switched off or was not confirmed."""


class Stopped(Exception):
    """The person stopped it, or its text says why it cannot go on."""


class MarketDesk:
    def __init__(self, options: Callable[[], Any], client: mk.MarketClient, t: Callable[..., str], *,
                 prices: Path, log: Path, changed: Callable[[], None] = lambda: None,
                 allowed: Callable[[], bool] = lambda: True, sleep: Optional[Callable[[float], None]] = None,
                 stock: Optional[Path] = None, trader: Optional[ts.TradeClient] = None) -> None:
        self._options, self.client, self.t, self.changed, self.allowed = options, client, t, changed, allowed
        self._market_rules = mk.Cleaned(mk.options_from, mk.DEFAULTS)
        self.book, self.log = mk.PriceBook(prices), mk.SalesLog(log)
        self.stock, self.trader = ts.StockBook(stock or prices.with_name(ts.STOCK_FILE)), trader or ts.TradeClient()
        self.items: list[mk.Item] = []
        self.badges: list[mk.Badge] = []
        self.listings: list[mk.Listing] = []
        self.sets: dict[str, list[mk.SetCard]] = {}
        self.gems: dict[tuple[int, int, int], int] = {}
        self.wallet = mk.Wallet()
        self.boosters: list[mk.Booster] = []
        self.purse = mk.GemPurse()
        self.ready: Union[mk.Plan, mk.PricePlan, None] = None   # made by a prepare…(), waits for the preview
        self.status = ""
        self.problem = False
        self.signed_out = False         # Steam Community did not take the login
        self.busy = ""              # name of the running work
        self.done, self.total = 0, 0
        self._stop = threading.Event()
        self._start = threading.Lock()
        self._sleep = sleep or self._stop.wait
        self._thread: Optional[threading.Thread] = None
        self.pace = sp.Pace()       # v3.2.5: what a running sale waits for
        self.shelf = kept.Shelf(getattr(client, "steamid", ""), prices.parent)     # v2.1.4: the lists of the last time
        self.old: dict[str, float] = {}     # lists that come from the cache -> when Steam said so
        self._recall()

    KEPT = {"items": mk.Item, "badges": mk.Badge, "listings": mk.Listing, "boosters": mk.Booster}
    ON_SHELF = {"items": "steam_items"}     # only Steam's own inventory; the Inventory tab keeps all of them
    PACED = ("sell", "reprice")     # work that Steam wants confirmed piece by piece
    CHANGES = frozenset({"sell", "grind", "unpack", "craft", "reprice", "create", "cancel"})

    def _recall(self) -> None:
        """Show what was there last time. Before anything is sold, Steam is asked again (:meth:`_fresh_items`)."""
        if not self.shelf.steam_id.isdigit():
            return
        found = self.shelf.lists({self.ON_SHELF.get(name, name): kind for name, kind in self.KEPT.items()})
        for name in self.KEPT:
            rows, fetched = found.get(self.ON_SHELF.get(name, name), ([], 0.0))
            if rows:
                setattr(self, name, rows)
                self.old[name] = fetched
        if "items" in self.old:
            self.status = self.t("kept_from", age=age_text(self.old["items"]))

    def _keep(self, *names: str) -> None:
        for name in names:
            self.old.pop(name, None)
        if names and self.shelf.steam_id.isdigit():
            self.shelf.put(**{self.ON_SHELF.get(name, name): getattr(self, name) for name in names})

    def young(self, name: str) -> bool:
        """The list was read just now, or is still young enough by the rule of the cache overview."""
        if name == "boosters" and name in self.old:     # the gems of this moment belong to it
            return False
        return bool(getattr(self, name)) and (name not in self.old or kept.is_young(
            self.old[name], kept.hours_for(self._options(), kept.INVENTORY, kept.INVENTORY_HOURS)))

    def _need_wallet(self) -> None:
        """Lists from the cache come without the wallet: its currency has to be known before prices are asked for."""
        if self.old and not self.wallet.known:
            self.wallet = self._patient(self.client.wallet)

    # -- helpers ---------------------------------------------------------------------------------
    @property
    def options(self) -> dict[str, Any]:
        return self._market_rules(self._options())

    @property
    def sell_options(self) -> dict[str, Any]:
        """The rules of a sale; the inventory page has its own (see :mod:`inventory`)."""
        return self.options

    @property
    def protected(self) -> set[str]:
        """Items (``market_key``) the person never wants to lose, whatever else is allowed (v1.9.3)."""
        source = self._options()
        keys = source.get("inventory_protect") if isinstance(source, dict) else getattr(source, "inventory_protect", ())
        return {str(k) for k in keys or ()}

    @property
    def fresh_hours(self) -> float:
        """Before a sale prices older than this are asked for again."""
        return SELL_PRICE_HOURS

    @property
    def view_hours(self) -> float:
        """Prices up to this age are shown; for a sale only :attr:`fresh_hours` counts."""
        return self.options["market_price_hours"]

    @property
    def currency(self) -> int:
        return self.wallet.currency if self.wallet.known else self.options["market_currency"]

    def money(self, cents: Optional[int]) -> str:
        return "–" if cents is None else mk.money_text(cents, self.currency, self.t("mk_comma") == ",")

    def _say(self, text: str, problem: bool = False) -> None:
        self.status, self.problem = text, problem
        self.changed()

    def pause(self, seconds: float) -> None:
        self._sleep(seconds)
        if self._stop.is_set():
            raise Stopped

    def error_text(self, exc: Exception) -> str:
        if isinstance(exc, mk.MarketError):
            text = self.t("mk_err_" + exc.code)
            return f"{text} ({exc.detail})" if exc.detail else text
        return str(exc) or exc.__class__.__name__

    def run(self, name: str, work: Callable[[], Optional[str]]) -> bool:
        """Start ``work`` on the background thread; its answer becomes the status line."""
        with self._start:
            if self.busy:
                return False
            self.busy, self.done, self.total = name, 0, 0
            self.pace = sp.Pace()
            self._stop.clear()

        def body() -> None:
            text, problem = "", False
            self.signed_out = False
            try:
                text = work() or ""
            except Stopped as exc:
                text = str(exc) or self.t("mk_stopped")
            except Exception as exc:  # noqa: BLE001 - shown in the window
                dlog_warn("market", f"{name}: {exc.__class__.__name__}: {exc}")
                text, problem = self.error_text(exc), True
                self.signed_out = isinstance(exc, mk.MarketError) and exc.code == "login"
            if name in self.CHANGES:        # what was sold or used is gone from the kept lists, too
                self._keep(*(n for n in self.KEPT if n not in self.old and getattr(self, n)))
            self.busy = ""
            self._say(text, problem)

        self._thread = threading.Thread(target=body, name="market", daemon=True)
        self._thread.start()
        self.changed()
        return True

    def stop(self) -> None:
        self._stop.set()

    def join(self, seconds: float = 30.0) -> None:
        if self._thread is not None:
            self._thread.join(seconds)

    def _patient(self, ask: Callable[[], Any], tries: int = 3) -> Any:
        """``ask`` again after a long wait when Steam says "too many requests"."""
        for attempt in range(tries):
            try:
                return ask()
            except mk.MarketError as exc:
                if exc.code == "login":     # Steam ended this login: the next try fetches a new one
                    community_login.drop()
                if exc.code != "limit" or attempt == tries - 1:
                    raise
            minutes = self.options["market_backoff_minutes"] * (attempt + 1)
            self._say(self.t("mk_waiting", minutes=minutes))
            self.pause(minutes * 60)

    # -- reading ---------------------------------------------------------------------------------
    def load(self) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            self._read_items()
            return self.summary()
        return self.run("load", work)

    def _read_items(self) -> None:
        self.wallet = self._patient(self.client.wallet)
        self.items = self._patient(lambda: self.client.inventory(pause=lambda: self.pause(2)))
        self._keep("items")

    def _fresh_items(self, chosen: list[mk.Item]) -> list[mk.Item]:
        """The chosen lines as Steam has them now; a kept list only says what was there last time."""
        if "items" not in self.old:
            return chosen
        self._say(self.t("mk_loading"))
        self._read_items()
        wanted = {i.key for i in chosen}
        return [i for i in self.items if i.key in wanted]

    def summary(self) -> str:
        value = sum((self.net_of(i) or 0) * i.count for i in self.items if i.marketable)
        text = self.t("mk_summary", lines=len(self.items), pieces=sum(i.count for i in self.items),
                      value=self.money(value))
        return text if self.wallet.known else text + " " + self.t("mk_no_wallet")

    def price_of(self, item: mk.Item) -> Optional[mk.Price]:
        return self.book.get(item.market_key, self.currency, self.view_hours)

    def net_of(self, item: mk.Item) -> Optional[int]:
        """What one piece brings by the chosen rule, after the fees."""
        price = mk.asking_price(self.price_of(item), self.options)
        return mk.seller_gets(price, self.wallet, item.game_fee) if price else None

    def gems_of(self, item: mk.Item) -> Optional[int]:
        return self.gems.get(item.gem_type) if item.gem_type[0] else None

    def gem_money(self, gems: Optional[int]) -> Optional[int]:
        """What that many gems bring when a full sack is sold."""
        sack = self.book.get(mk.SACK_OF_GEMS, self.currency, self.options["market_price_hours"])
        price = mk.asking_price(sack, self.options)
        return None if gems is None or not price else gems * mk.seller_gets(price, self.wallet) // mk.GEMS_PER_SACK

    def better(self, item: mk.Item) -> str:
        """"sell", "gems" or "" when one of the two is not known."""
        net, gems = self.net_of(item) if item.marketable else 0, self.gem_money(self.gems_of(item))
        return "" if net is None or gems is None else "gems" if gems > net else "sell"

    def _ask_prices(self, names: Iterable[str], hours: Optional[float] = None) -> int:
        self._need_wallet()
        currency, hours = self.currency, hours or self.options["market_price_hours"]
        wanted = [n for n in dict.fromkeys(names) if self.book.get(n, currency, hours) is None]
        self.done, self.total = 0, len(wanted)
        try:
            for number, name in enumerate(wanted):
                if number:
                    self.pause(self.options["market_price_pause"])
                self.book.put(name, currency, self._patient(lambda n=name: self.client.price(n, currency)))
                self.done = number + 1
                if self.done % SAVE_EVERY == 0:
                    self.book.save()
                self._say(self.t("mk_pricing", n=self.done, total=self.total))
        finally:
            if self.done:
                self.book.save()
        return len(wanted)

    def load_prices(self, items: Iterable[mk.Item]) -> bool:
        names = [i.market_key for i in items if i.marketable]

        def work() -> str:
            self._ask_prices(names)
            if self.options["market_orders_with_prices"]:
                self._ask_orders(names)
            return self.summary()
        return self.run("prices", work)

    def orders_of(self, hash_name: str, hours: Optional[float] = None) -> Optional[mk.Orders]:
        return self.book.orders(hash_name, self.currency, hours or self.options["market_price_hours"])

    def highest_order(self, hash_name: str) -> Optional[int]:
        """The most somebody offers to pay right now, ``None`` = not asked for or nobody."""
        found = self.orders_of(hash_name, self.view_hours)
        return found.highest if found is not None else None

    def _ask_orders(self, names: Iterable[str], hours: Optional[float] = None) -> None:
        self._need_wallet()
        currency = self.currency
        wanted = [n for n in dict.fromkeys(names) if self.orders_of(n, hours) is None]
        self.done, self.total = 0, len(wanted)
        try:
            for number, name in enumerate(wanted):
                if number:
                    self.pause(self.options["market_price_pause"])
                self.book.put_orders(name, currency, self._patient(lambda n=name: self.client.orders(n, currency)))
                self.done = number + 1
                self._say(self.t("mk_ordering", n=self.done, total=self.total))
        finally:
            if self.done:
                self.book.save()

    def load_orders(self, items: Iterable[mk.Item]) -> bool:
        names = [i.market_key for i in items if i.marketable]

        def work() -> str:
            self._ask_orders(names)
            return self.summary()
        return self.run("orders", work)

    def load_gems(self, items: Iterable[mk.Item]) -> bool:
        kinds = {i.gem_type: i for i in items if i.gem_type[0]}

        def work() -> str:
            self._ask_prices([mk.SACK_OF_GEMS])
            wanted = [k for k in kinds if k not in self.gems]
            self.done, self.total = 0, len(wanted)
            for number, kind in enumerate(wanted):
                if number:
                    self.pause(1.5)
                self.gems[kind] = self._patient(lambda k=kind: self.client.gem_value(kinds[k]))
                self.done = number + 1
                self._say(self.t("mk_gemming", n=self.done, total=self.total))
            return self.summary()
        return self.run("gems", work)

    def load_badges(self) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            self._read_badges()
            opts = self.options
            return self._trade_text() if opts["market_trade_bot"] and opts["market_trade_auto"] else self.badge_summary()
        return self.run("badges", work)

    def _read_badges(self) -> None:
        self.badges = self._patient(lambda: self.client.badges(pause=lambda: self.pause(1.5)))
        self._keep("badges")

    # -- the exchange bot (v1.9.1): only looked at -----------------------------------------------
    def load_trade(self) -> bool:
        """Which missing cards the bot of SteamCardExchange has. One request for all games."""
        def work() -> str:
            if not self.badges:
                self._say(self.t("mk_loading"))
                self._read_badges()
            return self._trade_text(True)
        return self.run("trade", work)

    def _trade_text(self, tell: bool = False) -> str:
        """Fetches the list when the old one is too old; the badges stay useful when that fails."""
        if not self.stock.fresh(self.options["market_trade_hours"]):
            self._say(self.t("mk_trade_loading"))
            try:
                self.stock.put(self.trader.stock())
            except ts.TradeError as exc:
                text = self.t("mk_trade_failed", error=exc)
                if tell:
                    raise RuntimeError(text) from exc
                return f"{self.badge_summary()} {text}"
        return self.trade_summary()

    def bot_game(self, badge: mk.Badge) -> Optional[ts.BotGame]:
        return self.stock.games.get(badge.appid)

    def bot_card(self, badge: mk.Badge, card: mk.SetCard) -> Optional[ts.BotCard]:
        """Stock of one card of an opened set, ``None`` while the page of the game was not read."""
        cards = None if badge.foil else self.stock.cards(badge.appid, self.options["market_trade_hours"])
        return ts.find_card(cards, card.name) if cards else None

    def trade_range(self, badge: mk.Badge) -> tuple[int, int]:
        """The certain and the possible number of missing cards in stock; equal once the set was opened."""
        found = ts.available(badge, self.bot_game(badge))
        cards = self.stock.cards(badge.appid, self.options["market_trade_hours"]) if found[1] else None
        exact = ts.exact(self.sets[badge.key], cards) if cards and badge.key in self.sets else None
        return found if exact is None else (exact, exact)

    def trade_text(self, badge: mk.Badge) -> str:
        if not self.stock.games:
            return ""
        if badge.foil or badge.ready or not badge.missing:
            return "–"
        low, high = self.trade_range(badge)
        if not high:
            return self.t("mk_trade_none")
        if low == badge.missing:
            return self.t("mk_trade_all", n=low)
        return self.t("mk_trade_some" if low == high else "mk_trade_range", low=low, n=high, total=badge.missing)

    def trade_rank(self, badge: mk.Badge) -> tuple[bool, float, int]:
        """Sorts the column: complete sets first, then by the share that is there."""
        low, high = self.trade_range(badge)
        missing = badge.missing or 1
        return not (high and low == badge.missing), -(low + high) / missing, badge.missing

    def bot_card_text(self, badge: Optional[mk.Badge], card: mk.SetCard) -> str:
        found = None if badge is None or card.owned else self.bot_card(badge, card)
        if found is None:
            return ""
        if not found.stock:
            return self.t("mk_trade_none")
        return self.t("mk_trade_card", n=found.stock, credits="?" if found.price is None else found.price)

    def shown_badges(self) -> list[mk.Badge]:
        """The badge list with the chosen filter; without a list of the bot there is nothing to filter."""
        opts = self.options
        if not opts["market_trade_bot"] or not self.stock.games:
            return self.badges
        return [b for b in self.badges if ts.fits(b, self.bot_game(b), opts, self.trade_range(b))]

    def trade_summary(self) -> str:
        found = [(b, self.trade_range(b)) for b in self.badges]
        return self.t("mk_trade_summary", some=sum(high > 0 for _b, (_low, high) in found),
                      complete=sum(high > 0 and low == b.missing for b, (low, high) in found),
                      time=time.strftime("%H:%M", time.localtime(self.stock.time)))

    def _read_bot_page(self, badge: mk.Badge) -> None:
        """The bot's cards of one game, only after the list said that there are some."""
        opts, game = self.options, self.bot_game(badge)
        if not (opts["market_trade_bot"] and opts["market_trade_details"]) or badge.foil or not game or not game.stocked \
                or self.stock.cards(badge.appid, opts["market_trade_hours"]) is not None:
            return
        try:
            self.stock.put_cards(badge.appid, self.trader.cards(badge.appid))
        except ts.TradeError as exc:        # the prices are still worth showing
            dlog_warn("market", f"exchange bot: {exc}")

    def badge_summary(self) -> str:
        return self.t("mk_badge_summary", n=len(self.badges), ready=sum(b.ready for b in self.badges),
                      almost=sum(b.missing == 1 for b in self.badges))

    def load_set(self, badge: mk.Badge) -> bool:
        """Which cards are missing and what they cost now."""
        def work() -> str:
            self._say(self.t("mk_loading"))
            cards = self._patient(lambda: self.client.card_set(badge))
            self.sets[badge.key] = cards
            self._read_bot_page(badge)
            missing = [c for c in cards if not c.owned]
            first = [mk.card_hash_names(badge.appid, c.name, badge.foil)[0] for c in missing]
            self._ask_prices(first)
            unknown = [c for c in missing if self.card_price(badge, c) is None]
            if unknown:
                self._ask_prices([mk.card_hash_names(badge.appid, c.name, badge.foil)[1] for c in unknown])
            return self.set_summary(badge)
        return self.run("set", work)

    def card_offer(self, badge: mk.Badge, card: mk.SetCard) -> tuple[str, Optional[int]]:
        """Market name and cheapest offer of one card of the set."""
        names = mk.card_hash_names(badge.appid, card.name, badge.foil)
        for name in names:
            price = self.book.get(name, self.currency, self.options["market_price_hours"])
            if price is not None and price.known:
                return name, price.lowest if price.lowest is not None else price.median
        return names[0], None

    def card_price(self, badge: mk.Badge, card: mk.SetCard) -> Optional[int]:
        return self.card_offer(badge, card)[1]

    def set_summary(self, badge: mk.Badge) -> str:
        missing = [c for c in self.sets.get(badge.key, []) if not c.owned]
        costs = [self.card_price(badge, c) for c in missing]
        return self.t("mk_set_summary", name=badge.name, missing=len(missing),
                      cost=self.money(sum(c for c in costs if c is not None)), unknown=sum(c is None for c in costs))

    def load_listings(self) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            return self._read_listings()
        return self.run("listings", work)

    def _read_listings(self) -> str:
        self.listings = self._patient(lambda: self.client.listings(pause=lambda: self.pause(1.5)))
        self._keep("listings")
        return self.listing_summary()

    def listing_summary(self) -> str:
        return self.t("mk_listing_summary", n=len(self.listings), waiting=sum(x.waiting for x in self.listings),
                      value=self.money(sum(x.net for x in self.listings)))

    def load_listing_prices(self) -> bool:
        names = [x.hash_name for x in self.listings if x.hash_name]

        def work() -> str:
            self._ask_prices(names)
            return self.listing_summary()
        return self.run("prices", work)

    def listing_offer(self, listing: mk.Listing) -> Optional[int]:
        """The cheapest offer of everybody, to compare the own listing with."""
        price = self.book.get(listing.hash_name, self.currency, self.options["market_price_hours"])
        return price.lowest if price is not None else None

    def load_boosters(self) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            self.boosters, self.purse = self._patient(self.client.booster_games)
            self._keep("boosters")
            self._ask_prices([mk.SACK_OF_GEMS])
            return self.booster_summary()
        return self.run("boosters", work)

    def load_booster_prices(self, boosters: Iterable[mk.Booster]) -> bool:
        names = [mk.SACK_OF_GEMS, *(b.hash_name for b in boosters)]

        def work() -> str:
            self._ask_prices(names)
            return self.booster_summary()
        return self.run("prices", work)

    def booster_summary(self) -> str:
        return self.t("mk_booster_summary", n=len(self.boosters), ready=sum(b.ready for b in self.boosters),
                      gems=self.purse.total, tradable=self.purse.tradable)

    def booster_net(self, booster: mk.Booster) -> Optional[int]:
        """What the pack brings by the chosen price rule, after the fees."""
        price = self.book.get(booster.hash_name, self.currency, self.options["market_price_hours"])
        asked = mk.asking_price(price, self.options)
        return mk.seller_gets(asked, self.wallet) if asked else None

    def booster_profit(self, booster: mk.Booster) -> Optional[int]:
        """The pack against selling its gems as a sack; ``None`` while a price is missing."""
        net, cost = self.booster_net(booster), self.gem_money(booster.gems)
        return None if net is None or cost is None else net - cost

    # -- words for the windows ---------------------------------------------------------------------
    def badge_state(self, badge: mk.Badge) -> str:
        return self.t("mk_state_ready") if badge.ready else self.t("mk_state_missing", n=badge.missing)

    def listing_state(self, listing: mk.Listing) -> str:
        return self.t("mk_state_waiting" if listing.waiting else "mk_state_hold" if listing.held else
                      "mk_state_listed")

    def booster_state(self, booster: mk.Booster) -> str:
        if not booster.ready:
            return self.t("mk_state_later", when=booster.when or "?")
        mine = self.purse.total if self.options["market_booster_untradable"] else self.purse.tradable
        return self.t("mk_state_gems" if booster.gems > mine else "mk_state_possible")

    def better_text(self, item: mk.Item) -> str:
        if not item.marketable:
            return self.t("mk_locked")
        found = self.better(item)
        return self.t("mk_better_" + found) if found else ""

    def preview(self, plan: Union[mk.Plan, mk.PricePlan]) -> tuple[str, str]:
        """What the question before a sale or a change says, and the exact list below it."""
        t = self.t
        if isinstance(plan, mk.PricePlan):
            old, new = sum(x.listing.net for x in plan.lines), sum(x.net for x in plan.lines)
            head = t("mk_price_text", n=len(plan.lines), old=self.money(old), new=self.money(new)) \
                if plan.lines else t("mk_price_empty")
            rows = [f"{x.listing.name} ({x.listing.game}): {self.money(x.listing.price)} → {self.money(x.price)}"
                    for x in plan.lines]
            if plan.skipped:
                rows += ["", t("mk_skipped", n=len(plan.skipped))]
                rows += [f"– {x.name} ({x.game}): {t('mk_skip_' + why)}" for x, why in plan.skipped]
            return head, "\n".join(rows).strip()
        head = t("mk_plan_text", pieces=plan.pieces, gross=self.money(plan.gross), net=self.money(plan.net)) \
            if plan.lines else t("mk_plan_empty")
        if plan.to_orders and plan.lines:
            head += " " + t("mk_order_note")
        rows = [f"{len(x.assets)} × {x.item.name} ({x.item.game}): {self.money(x.price)} → {self.money(x.net)}"
                for x in plan.lines]
        if plan.skipped:
            rows += ["", t("mk_skipped", n=len(plan.skipped))]
            rows += [f"– {item.name} ({item.game}): {t('mk_skip_' + why)}" for item, why in plan.skipped]
        return head, "\n".join(rows).strip()

    # -- sending ---------------------------------------------------------------------------------
    def plan(self, items: Iterable[mk.Item], to_orders: bool = False) -> mk.Plan:
        sold, value = self.log.today(self.client.steamid)
        chosen = list(items)
        # what is only shown because nothing newer is known must not become an offer (v2.3.8)
        hours = max(self.fresh_hours, self.options["market_price_hours"])
        prices = {i.market_key: p for i in chosen
                  if (p := self.book.get(i.market_key, self.currency, hours)) is not None}
        orders = {i.market_key: o for i in chosen if (o := self.orders_of(i.market_key, SELL_ORDER_HOURS)) is not None}
        guard = self.protected
        plan = mk.make_plan([i for i in chosen if i.market_key not in guard], prices, self.wallet, self.sell_options,
                            sold, value, orders if to_orders else None)
        plan.lines = sp.ordered(plan.lines, self.options["market_sell_order"])
        plan.skipped += [(i, SKIP_PROTECTED) for i in chosen if i.market_key in guard]
        return plan

    def prepare(self, items: Iterable[mk.Item]) -> bool:
        """Fresh prices for the chosen items, then :attr:`ready` holds the plan to show."""
        chosen = list(items)

        def work() -> str:
            now = self._fresh_items(chosen)
            self._ask_prices([i.market_key for i in now if i.marketable], hours=self.fresh_hours)
            self.ready = self.plan(now)
            return self.summary()
        return self.run("prepare", work)

    def prepare_orders(self, items: Iterable[mk.Item]) -> bool:
        """The same for a sale to the buy orders, which are asked for right now."""
        chosen = list(items)

        def work() -> str:
            now = self._fresh_items(chosen)
            self._ask_orders([i.market_key for i in now if i.marketable], hours=SELL_ORDER_HOURS)
            self.ready = self.plan(now, to_orders=True)
            return self.summary()
        return self.run("prepare", work)

    def prepare_reprice(self, listings: Iterable[mk.Listing]) -> bool:
        """New prices for own listings by the price rule."""
        chosen = list(listings)

        def work() -> str:
            nonlocal chosen
            if "listings" in self.old:      # prices may have changed since then
                wanted = {x.listing_id for x in chosen}
                self._read_listings()
                chosen = [x for x in self.listings if x.listing_id in wanted]
            self._ask_prices([x.hash_name for x in chosen if x.active and x.hash_name], hours=SELL_PRICE_HOURS)
            prices = {x.hash_name: p for x in chosen
                      if (p := self.book.get(x.hash_name, self.currency, SELL_PRICE_HOURS)) is not None}
            self.ready = mk.make_price_plan(chosen, self.listings, prices, self.wallet, self.options)
            return self.listing_summary()
        return self.run("prepare", work)

    def take_plan(self) -> Union[mk.Plan, mk.PricePlan, None]:
        plan, self.ready = self.ready, None
        return plan

    def suggested(self) -> list[mk.Item]:
        return mk.suggested(self.items, self.options)

    def _permit(self, key: str, confirmed: bool) -> None:
        if confirmed is not True or key and not self.options[key]:
            raise NotAllowed(key or "confirmation")
        if not self.allowed():
            raise NotAllowed("busy")

    def sell(self, plan: mk.Plan, confirmed: bool = False) -> bool:
        """List exactly what ``plan`` says, piece by piece."""
        self._permit("market_sell_enabled", confirmed)
        if not self.wallet.known or plan.currency != self.wallet.currency:
            raise NotAllowed("wallet")
        queue = [(line, asset) for line in plan.lines for asset in line.assets]

        def work() -> str:
            confirm = 0

            def send(job: tuple[mk.Line, str]) -> None:
                nonlocal confirm
                line, asset = job
                confirm += self._noted(self._patient(lambda: self.client.sell(asset, line.net, line.item.app,
                                                                              line.item.context)))
                self.log.add(self.client.steamid, line, plan.currency)
                dlog_info("market", f"listed {line.item.hash_name} for {line.price} (net {line.net})")
                self._gone(line.item, asset)

            listed, trouble, lost = self._one_by_one(queue, send, lambda job: job[0].item.name, "mk_selling",
                                                     self._wait_turn)
            if lost:
                return lost
            text = self.t("mk_sold", n=listed, total=len(queue))
            if confirm:
                text += " " + self.t("mk_confirm_app", n=confirm)
            return f"{text} {trouble}".strip()
        return self.run("sell", work)

    # -- the pace of a sale (v3.2.5) ---------------------------------------------------------------
    def _noted(self, sold: mk.Sold) -> bool:
        """Count what the person has to confirm; the program never does that itself."""
        if sold.confirm:
            self.pace.sent += 1
            if self.pace.open is not None:
                self.pace.open += 1
        return bool(sold.confirm)

    def _wait_turn(self, number: int) -> None:
        """Until piece ``number`` may go out: the pause is over, nobody holds it, not too many are unconfirmed.

        Goes in small steps, so that a changed option counts at once.
        """
        p, waited, asked, fails = self.pace, 0.0, -sp.CHECK_EVERY, 0
        p.number = number
        while True:
            opts = self.options
            limit, left, step = opts["market_sell_waiting"], sp.gap(number, opts) - waited, sp.STEP
            if p.held:
                why = "held"
            elif left > 1e-6:
                why, step = "rest" if sp.is_rest(number, opts) else "pause", min(sp.STEP, left)
            elif limit and (p.open is None or p.open >= limit):
                if waited - asked >= sp.CHECK_EVERY:
                    asked, fails = waited, 0 if self._count_open(fails) else fails + 1
                    continue
                why = "full" if p.open is not None else "pause"
            else:
                p.why, p.left, p.waited = "", 0.0, 0.0
                return
            changed = why != p.why
            p.why, p.left, p.waited = why, max(0.0, left), min(waited, sp.gap(number, opts))    # while it is held or full the time that is left stands still
            if changed:
                self.changed()
            self.pause(step)
            waited += step

    def _count_open(self, fails: int) -> bool:
        try:
            self.pace.open = self._patient(self.client.unconfirmed)
            return True
        except mk.MarketError as exc:
            dlog_warn("market", f"unconfirmed listings: {exc.code} {exc.detail}")
            if exc.code == "login" or fails + 1 >= sp.CHECK_FAILS:
                raise Stopped(f"{self.t('sp_no_count')} {self.error_text(exc)}") from exc
            return False

    def hold(self, on: bool = True) -> bool:
        """Pause a running sale, or let it go on. What was sent stays sent."""
        if self.busy not in self.PACED:
            return False
        self.pace.held = on
        self.changed()
        return True

    def sale_state(self) -> Optional[dict[str, Any]]:
        """The running sale in numbers for window and phones, ``None`` without one."""
        busy, p, opts = self.busy, self.pace, self.options
        if busy not in self.PACED or not self.total:
            return None
        ahead = max(p.number, 1) if p.why else p.number + 1
        return {"kind": busy, "done": self.done, "total": self.total, "held": p.held, "why": p.why,
                "next": math.ceil(p.left), "left": max(0, math.ceil(sp.seconds(self.total, opts, ahead) - p.waited)),
                "sent": p.sent, "open": p.open, "limit": opts["market_sell_waiting"], "pause": opts["market_sell_pause"]}

    def _one_by_one(self, queue: Sequence[Any], send: Callable[[Any], None], name: Callable[[Any], str], words: str,
                    wait: Union[float, Callable[[int], None]]) -> tuple[int, str, str]:
        """Send one after the other: how many went through, Steam's refusal, and a text when it had to break off.

        A lost answer ends it, because nobody knows whether Steam did it. Nothing is ever sent twice.
        """
        self.total, good, trouble = len(queue), 0, ""
        for number, job in enumerate(queue):
            try:
                if callable(wait):
                    wait(number)
                elif number:
                    self.pause(wait)
                send(job)
            except Stopped as exc:
                trouble = str(exc) or trouble
                break
            except mk.MarketError as exc:
                dlog_warn("market", f"{words} {name(job)}: {exc.code} {exc.detail}")
                if exc.code not in ("refused", "cooldown"):     # lost answer, login or limit
                    return good, trouble, self.t("mk_sell_broke", n=good, total=len(queue), name=name(job),
                                                 error=self.error_text(exc))
                trouble = self.error_text(exc)
                if number - good >= 2:      # three refusals: something is wrong in general
                    break
                continue
            good += 1
            self.done = number + 1
            self._say(self.t(words, n=good, total=len(queue), name=name(job)))
        return good, trouble, ""

    def reprice(self, plan: mk.PricePlan, confirmed: bool = False) -> bool:
        """Give own listings exactly the prices of ``plan``. They stay on the market."""
        self._permit("market_sell_enabled", confirmed)
        if not self.wallet.known or plan.currency != self.wallet.currency:
            raise NotAllowed("wallet")
        queue = list(plan.lines)

        def work() -> str:
            confirm = 0

            def send(line: mk.NewPrice) -> None:
                nonlocal confirm
                confirm += self._noted(self._patient(lambda: self.client.reprice(line.listing, line.net)))
                dlog_info("market", f"new price {line.listing.hash_name}: {line.listing.price} -> {line.price}")
                self.listings = [mk.replace(x, price=line.price, net=line.net)
                                 if x.listing_id == line.listing.listing_id else x for x in self.listings]

            good, trouble, lost = self._one_by_one(queue, send, lambda x: x.listing.name, "mk_repricing",
                                                   self._wait_turn)
            if lost:
                return lost
            text = self.t("mk_repriced", n=good, total=len(queue))
            if confirm:
                text += " " + self.t("mk_confirm_app", n=confirm)
            return f"{text} {trouble}".strip()
        return self.run("reprice", work)

    def _gone(self, item: mk.Item, asset: str) -> None:
        """Take one piece out of the shown inventory."""
        for i, other in enumerate(self.items):
            if other.key == item.key and asset in other.assets:
                rest = tuple(a for a in other.assets if a != asset)
                self.items[i:i + 1] = [mk.replace(other, assets=rest, count=other.count - 1)] if rest else []
                return

    def cancel(self, listings: Iterable[mk.Listing], confirmed: bool = False) -> bool:
        self._permit("", confirmed)
        queue = list(listings)

        def work() -> str:
            self.total = len(queue)
            for number, listing in enumerate(queue):
                if number:
                    self.pause(1.5)
                self._patient(lambda x=listing: self.client.cancel(x.listing_id))
                self.done = number + 1
                self._say(self.t("mk_cancelling", n=self.done, total=self.total))
            return self._read_listings()
        return self.run("cancel", work)

    def gem_plan(self, items: Iterable[mk.Item]) -> list[tuple[mk.Item, tuple[str, ...], int]]:
        """Item, pieces and gems per piece – with the same protection as a sale."""
        opts, out = self.sell_options, []
        for item in items:
            gems, spare = self.gems_of(item), min(item.count, len(item.assets)) - opts["market_keep_copies"]
            if gems and spare > 0 and not item.stacked and item.game_appid not in mk.app_ids(opts["market_exclude"]) \
                    and not (item.is_foil and opts["market_keep_foil"]) and item.market_key not in self.protected:
                out.append((item, item.assets[:spare], gems))
        return out

    def to_gems(self, plan: list[tuple[mk.Item, tuple[str, ...], int]], confirmed: bool = False) -> bool:
        self._permit("market_destroy_enabled", confirmed)
        queue = [(item, asset, gems) for item, assets, gems in plan for asset in assets]

        def work() -> str:
            self.total, got = len(queue), 0
            for number, (item, asset, gems) in enumerate(queue):
                if number:
                    self.pause(2)
                got += self._patient(lambda: self.client.to_gems(item, asset, gems))
                self._gone(item, asset)
                self.done = number + 1
                self._say(self.t("mk_grinding", n=self.done, total=self.total))
            return self.t("mk_ground", n=self.done, gems=got)
        return self.run("grind", work)

    def craft(self, badge: mk.Badge, confirmed: bool = False) -> bool:
        self._permit("market_destroy_enabled", confirmed)

        def work() -> str:
            self._patient(lambda: self.client.craft(badge))
            self.sets.pop(badge.key, None)
            self.badges = self._patient(lambda: self.client.badges(pause=lambda: self.pause(1.5)))
            self._keep("badges")
            return self.t("mk_crafted", name=badge.name)
        return self.run("craft", work)

    # -- booster packs -----------------------------------------------------------------------------
    def unpack_plan(self, items: Iterable[mk.Item]) -> list[tuple[mk.Item, tuple[str, ...]]]:
        """The chosen booster packs without the copies that stay closed."""
        keep, guard = self.options["market_booster_keep"], self.protected
        return [(i, i.assets[:spare]) for i in items
                if i.kind == "booster" and not i.stacked and i.market_key not in guard
                 and (spare := min(i.count, len(i.assets)) - keep) > 0]

    def unpack(self, plan: list[tuple[mk.Item, tuple[str, ...]]], confirmed: bool = False) -> bool:
        self._permit("market_destroy_enabled", confirmed)
        queue = [(item, asset) for item, assets in plan for asset in assets]

        def work() -> str:
            cards: list[str] = []

            def send(job: tuple[mk.Item, str]) -> None:
                cards.extend(self._patient(lambda: self.client.open_booster(*job)))
                self._gone(*job)

            good, trouble, lost = self._one_by_one(queue, send, lambda job: job[0].name, "mk_unpacking", 2)
            text = self.t("mk_unpacked", n=good, total=len(queue), cards=", ".join(cards) or "–")
            if good:
                try:        # the new cards belong into the list
                    found = self.client.inventory(pause=lambda: self.pause(2))
                    found += [i for i in self.items if i.app != mk.STEAM_APP]
                    self.items = sorted(found, key=lambda i: (i.game.lower(), i.name.lower(), i.key))
                except (mk.MarketError, Stopped):
                    pass
            return f"{text} {lost or trouble}".strip()
        return self.run("unpack", work)

    def booster_plan(self, boosters: Iterable[mk.Booster],
                     ) -> tuple[list[mk.Booster], list[tuple[mk.Booster, str]]]:
        return mk.plan_boosters(boosters, self.purse, self.options)

    def booster_preview(self, chosen: Iterable[mk.Booster]) -> tuple[list[mk.Booster], str, str]:
        """The packs that would be made, the question and the list below it."""
        t = self.t
        take, skipped = self.booster_plan(chosen)
        head = t("mk_ask_create", n=len(take), gems=sum(b.gems for b in take)) if take else t("mk_plan_empty")
        rows = [f"{b.name}: {b.gems} · {t('mk_col_profit')}: {self.money(self.booster_profit(b))}" for b in take]
        if skipped:
            rows += ["", t("mk_skipped", n=len(skipped))] + [f"– {b.name}: {t('mk_skip_' + w)}" for b, w in skipped]
        return take, head, "\n".join(rows).strip()

    def create_boosters(self, chosen: Iterable[mk.Booster], confirmed: bool = False) -> bool:
        """Spend gems on exactly these packs, if Steam still asks the same price for them."""
        self._permit("market_destroy_enabled", confirmed)
        wanted = {(b.appid, b.series): b.gems for b in chosen}

        def work() -> str:
            self._say(self.t("mk_loading"))
            self.boosters, self.purse = self._patient(self.client.booster_games)
            self._keep("boosters")
            queue, _left = self.booster_plan(b for b in self.boosters if wanted.get((b.appid, b.series)) == b.gems)

            def send(booster: mk.Booster) -> None:
                self.purse = self._patient(lambda: self.client.create_booster(booster, self.purse))
                dlog_info("market", f"booster made: {booster.appid} for {booster.gems} gems")
                self.boosters = [mk.replace(b, ready=False) if b.appid == booster.appid else b for b in self.boosters]

            good, trouble, lost = self._one_by_one(queue, send, lambda b: b.name, "mk_creating", 2)
            text = self.t("mk_created", n=good, total=len(wanted), gems=self.purse.total)
            return f"{text} {lost or trouble}".strip()
        return self.run("create", work)


def open_desk(settings: Callable[[], Any], t: Callable[..., str], *, changed: Callable[[], None],
              allowed: Callable[[], bool], kind: type[MarketDesk] = MarketDesk,
              client: type[mk.MarketClient] = mk.MarketClient) -> Optional[MarketDesk]:
    """A desk for the account of the web login, ``None`` without one."""
    s = settings()
    session = cf.CommunitySession(s.free_sessionid, s.free_steam_login_secure)
    steamid = cf.steamid_from_login_secure(s.free_steam_login_secure)
    if not session.is_configured or steamid is None:
        return None
    return kind(settings, client(session, steamid), t, prices=cfg.CACHE_DIR / mk.PRICES_FILE,
                      log=cfg.DATA_DIR / mk.LOG_FILE, changed=changed, allowed=allowed)
