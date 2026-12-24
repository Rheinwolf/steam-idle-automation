"""The Inventory tab (v4.3.6): every Steam inventory in one place, and a sale of everything shown.

Builds on :mod:`market` (prices, fees, plan) and :class:`market_desk.MarketDesk` (one piece of work at a
time, nothing is sent without a confirmed list). New here:

* the inventories of games such as CS2, Dota 2 or TF2 next to Steam's own cards and backgrounds,
* filters, totals and a list by game,
* own rules for clearing out: by default nothing is kept back except what is expensive or protected,
* a protection for single items that holds for every way of selling or destroying them.

It is checked with ``tests/fixtures/shared/inventory.json``.
"""

from __future__ import annotations

import csv
import io
import json
import math
import re
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional, Union

from . import cache_store, config as cfg, inventory_log as il, market as mk, market_desk as md, price_history as ph
from .debug_log import dlog_warn

STATES = ("all", "sellable", "locked", "protected")
DOUBLE_ACTIONS = ("market", "protect", "sell")
COLUMNS = ("name", "game", "kind", "count", "price", "order", "net", "total", "trend", "age", "gems", "state")
SHOWN = ("name", "game", "kind", "count", "net", "total", "state")      # what fits beside the panel

UPDATE_EVERY = (0, 1, 3, 7, 14, 30, 60, 90)
DEFAULTS: dict[str, Any] = {
    "inventory_filter": {},             # game, kind, state, low, high, twice – see Filter
    "inventory_protect": [],            # items (Item.market_key) that are never sold or destroyed
    "inventory_kinds": "card,foil,booster,background,emoticon,other",    # what "sell everything" takes
    # clearing out has its own rules, so that the careful ones of the market window can stay as they are
    "inventory_keep_copies": 0,
    "inventory_keep_foil": False,
    "inventory_min_price": 0.03,
    "inventory_review_above": 2.0,      # dearer items are only listed one at a time, 0 = no limit
    "inventory_daily_items": 0,         # 0 = no limit
    "inventory_daily_value": 0.0,
    "inventory_fresh_hours": 6,         # before a sale older prices are asked for again
    "inventory_autoload": True,         # load when the tab is opened for the first time
    "inventory_autoprice": False,       # and ask for the prices right after that
    "inventory_skip_games": "",         # AppIDs whose inventory is not loaded
    "inventory_load_pause": 3.0,        # seconds between two inventories
    "inventory_double": "market",       # double-click: market | protect | sell
    "inventory_columns": list(SHOWN),
    # v4.7.6: what is kept
    "inventory_old_prices": True,       # go on showing prices older than market_price_hours, in grey
    "inventory_worth": True,            # write down once a day what everything is worth
    "inventory_history_auto": False,    # ask for the price history with the prices: twice the questions
    "inventory_history_hours": 168,     # younger histories are not asked for again
    "inventory_history_days": 0,        # days kept per item, 0 = everything Steam knows
    "inventory_chart_days": 365,        # last chosen span of the charts, 0 = everything
    # v4.7.8: the logbook, what was there when (inventory_log.py)
    "inventory_log_keep": il.OFF,       # off | 3 | 7 | 14 | 30 | 90 | 180 | 365 | all | own
    "inventory_log_own_days": 60,       # with "own"
    "inventory_log_items": {},          # Item.market_key -> off | 3 | … | all, for things that differ from that
    "inventory_log_counts": True,       # a line when the number of pieces changes; new and gone always count
    "inventory_log_prices": True,       # and when the price does
    "inventory_log_step": il.STEPS[0],  # prices: every change, or at most one line per hour or day
    "inventory_log_auto_hours": 24,     # read the inventory in the background, 0 = only by hand
    "inventory_update_days": 1,         # v4.8.2: contents and prices again by itself, 0 = only by hand
    "inventory_log_auto_prices": False,     # and ask for the prices then: one question per item
}
# which rule of the market takes its value from here
RULES = {"market_keep_copies": "inventory_keep_copies", "market_keep_foil": "inventory_keep_foil",
         "market_min_price": "inventory_min_price", "market_review_above": "inventory_review_above",
         "market_daily_items": "inventory_daily_items", "market_daily_value": "inventory_daily_value"}
RANGES = {**{own: mk._RANGES[rule] for rule, own in RULES.items() if rule in mk._RANGES},
          "inventory_fresh_hours": (1, 72), "inventory_load_pause": (1.0, 60.0),
          "inventory_history_hours": (1, 8760), "inventory_history_days": (0, 9999), "inventory_chart_days": (0, 9999),
          "inventory_log_own_days": (1, 9999), "inventory_log_auto_hours": (0, 720), "inventory_update_days": (0, 90)}
# options of the panel: key and kind of control. market_… are shared with the market window.
SELL_OPTIONS = (("market_sell_enabled", "check"), ("market_strategy", "choice"), ("inventory_min_price", "money"),
                ("inventory_review_above", "money"), ("inventory_keep_copies", "int"), ("inventory_keep_foil", "check"),
                ("inventory_kinds", "kinds"))
MORE_OPTIONS = (("market_undercut", "int"), ("market_adjust_percent", "int"), ("inventory_daily_items", "int"),
                ("inventory_daily_value", "money"), ("market_exclude", "text"),
                ("market_price_pause", "seconds"), ("market_sell_pause", "seconds"),
                ("market_backoff_minutes", "int"), ("market_destroy_enabled", "check"))
VIEW_OPTIONS = (("inventory_double", "choice"),
                ("inventory_skip_games", "text"), ("inventory_load_pause", "seconds"))
# v4.8.1: these two stand among the cache settings
KEEP_OPTIONS = (("inventory_autoload", "check"), ("inventory_autoprice", "check"), ("inventory_fresh_hours", "int"),
                ("inventory_old_prices", "check"), ("inventory_worth", "check"), ("inventory_history_auto", "check"),
                ("inventory_history_hours", "int"), ("inventory_history_days", "int"))
LOG_OPTIONS = (("inventory_log_keep", "choice"), ("inventory_log_own_days", "int"), ("inventory_log_counts", "check"),
               ("inventory_log_prices", "check"), ("inventory_log_step", "choice"), ("inventory_log_auto_hours", "int"),
               ("inventory_log_auto_prices", "check"))


def options_from(source: Any) -> dict[str, Any]:
    """Every ``inventory_*`` option of the settings (object or map), cleaned up."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value is True if not default else value is not False
        elif key in RANGES:
            low, high = RANGES[key]
            out[key] = max(low, min(high, mk.to_number(value, default)))
        else:
            out[key] = value
    wanted = set(re.findall(r"[a-z]+", str(out["inventory_kinds"] or "")))
    out["inventory_kinds"] = ",".join(k for k in mk.KINDS if k in wanted)
    out["inventory_skip_games"] = ", ".join(str(n) for n in sorted(mk.app_ids(out["inventory_skip_games"])))
    out["inventory_update_days"] = min(UPDATE_EVERY, key=lambda n: abs(n - out["inventory_update_days"]))
    if out["inventory_double"] not in DOUBLE_ACTIONS:
        out["inventory_double"] = DEFAULTS["inventory_double"]
    if (keep := str(out["inventory_log_keep"])) not in il.KEEPS:
        keep = il.OFF
    out["inventory_log_keep"] = keep
    single = out["inventory_log_items"] if isinstance(out["inventory_log_items"], Mapping) else {}
    out["inventory_log_items"] = {str(k): str(v) for k, v in sorted(single.items(), key=lambda x: str(x[0]))
                                  if k and v and str(v) in il.ITEM_KEEPS}
    if out["inventory_log_step"] not in il.STEPS:
        out["inventory_log_step"] = DEFAULTS["inventory_log_step"]
    guard = out["inventory_protect"]
    out["inventory_protect"] = sorted({str(k) for k in guard if isinstance(k, str) and k}) \
        if isinstance(guard, (list, tuple, set)) else []
    columns = out["inventory_columns"] if isinstance(out["inventory_columns"], (list, tuple)) else SHOWN
    out["inventory_columns"] = [c for c in COLUMNS if c == "name" or c in columns]
    out["inventory_filter"] = Filter.from_dict(out["inventory_filter"]).to_dict()
    return out


def option_key(key: str) -> str:
    """The text key of an option; rules that also exist in the market window share its words."""
    shared = {own: rule for rule, own in RULES.items()}.get(key, key)
    return "mk_opt_" + shared.removeprefix("market_") if shared.startswith("market_") else "inv_opt_" + key.removeprefix(
        "inventory_")


def option_default(key: str) -> Any:
    return DEFAULTS[key] if key in DEFAULTS else mk.DEFAULTS[key]


def option_range(key: str) -> tuple[Any, Any]:
    return RANGES[key] if key in RANGES else mk._RANGES[key]


def clean(key: str, value: Any) -> Any:
    """``value`` as the settings may keep it."""
    return (options_from if key in DEFAULTS else mk.options_from)({key: value})[key]


def option_label(t: Callable[..., str], key: str) -> str:
    """The text of an option with its recommended value where one word says it."""
    label, value = t(option_key(key)), option_default(key)
    if key == "market_strategy":
        return t("pace_rec", label=label, value=t("mk_strategy_" + value))
    if isinstance(value, (bool, str)):
        return label
    text = f"{value:g}"
    return t("pace_rec", label=label, value=text.replace(".", ",") if t("mk_comma") == "," else text)


# -- filter --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Filter:
    game: str = ""              # name as shown, "" = all: Steam's own items name a game, too
    kind: str = ""              # one of market.KINDS
    state: str = "all"
    low: float = 0.0            # what one piece brings after the fees, 0 = no limit
    high: float = 0.0
    twice: bool = False         # only things that are there more than once

    @staticmethod
    def from_dict(data: Any) -> "Filter":
        d = data if isinstance(data, Mapping) else {}
        kind, state = str(d.get("kind") or ""), str(d.get("state") or "all")
        return Filter(str(d.get("game") or ""), kind if kind in mk.KINDS else "", state if state in STATES else "all",
                      max(0.0, mk.to_number(d.get("low"), 0.0)), max(0.0, mk.to_number(d.get("high"), 0.0)),
                      d.get("twice") is True)

    def to_dict(self) -> dict[str, Any]:
        """Only what differs from "show everything"."""
        return {k: v for k, v in self.__dict__.items() if v != getattr(Filter, k)}

    def matches(self, item: mk.Item, net: Optional[int], protected: bool) -> bool:
        if self.game and item.game != self.game or self.kind and item.kind != self.kind:
            return False
        if self.twice and item.count < 2:
            return False
        if self.state != "all" and self.state != state_of(item, protected):
            return False
        # without a price nobody knows whether it fits, so a price limit leaves it out
        if self.low and (net is None or net < round(self.low * 100)):
            return False
        return not (self.high and (net is None or net > round(self.high * 100)))


def state_of(item: mk.Item, protected: bool) -> str:
    return "protected" if protected else "sellable" if item.marketable else "locked"


def for_sale(items: Iterable[mk.Item], opts: Mapping[str, Any], protect: Iterable[str]) -> list[mk.Item]:
    """What "sell everything shown" takes; the plan then applies prices and limits.

    ``opts`` holds the market rules and ``inventory_kinds``.
    """
    kinds, never, guard = set(opts["inventory_kinds"].split(",")), mk.app_ids(opts["market_exclude"]), set(protect)
    return [i for i in items if i.marketable and not i.stacked and i.kind in kinds and i.game_appid not in never
            and i.market_key not in guard and not (i.is_foil and opts["market_keep_foil"])]


def toggled(protect: Iterable[str], items: Iterable[mk.Item]) -> list[str]:
    """The new protection list: all of ``items`` protected, or none if they already are."""
    old, keys = set(protect), {i.market_key for i in items}
    return sorted(old - keys if keys <= old else old | keys)


# -- totals --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Totals:
    name: str = ""
    lines: int = 0              # different items
    pieces: int = 0
    sellable: int = 0           # pieces the market takes now
    value: int = 0              # after the fees, as far as prices are known
    unpriced: int = 0           # sellable lines without a price


def totals(items: Iterable[mk.Item], net_of: Callable[[mk.Item], Optional[int]], name: str = "") -> Totals:
    lines = pieces = sellable = value = unpriced = 0
    for i in items:
        lines, pieces = lines + 1, pieces + i.count
        if i.marketable:
            net = net_of(i)
            sellable, value = sellable + i.count, value + (net or 0) * i.count
            unpriced += net is None
    return Totals(name, lines, pieces, sellable, value, unpriced)


def by_game(items: Iterable[mk.Item], net_of: Callable[[mk.Item], Optional[int]]) -> list[Totals]:
    """One line per game, the most valuable first."""
    games: dict[str, list[mk.Item]] = {}
    for i in items:
        games.setdefault(i.game, []).append(i)
    return sorted((totals(rows, net_of, name) for name, rows in games.items()),
                  key=lambda x: (-x.value, -x.pieces, x.name.lower()))


def minutes(steps: int, pause: float) -> int:
    """How long ``steps`` requests with a pause between them take, in full minutes."""
    return math.ceil(max(0, steps - 1) * pause / 60)


# -- which inventories there are ------------------------------------------------------------------
@dataclass(frozen=True)
class Source:
    app: int
    context: int
    name: str
    count: int = 0


STEAM = Source(mk.STEAM_APP, mk.STEAM_CONTEXT, "Steam")


def parse_sources(page: str) -> list[Source]:
    """The inventories Steam's inventory page names, Steam's own first. Always has at least that one."""
    found = re.search(r"g_rgAppContextData\s*=\s*(?=\{)", page or "")
    try:
        data = json.JSONDecoder().raw_decode(page, found.end())[0] if found else {}
    except ValueError:
        data = {}
    out = []
    for app, about in data.items():
        contexts = about.get("rgContexts") if isinstance(about, dict) else None
        for number, context in (contexts.items() if isinstance(contexts, dict) else ()):
            if not str(app).isdigit() or not str(number).isdigit() or not isinstance(context, dict):
                continue
            count = mk.to_number(context.get("asset_count"), 0)
            # Steam also keeps gifts and coupons; they have no market
            if count > 0 and (int(app) != mk.STEAM_APP or int(number) == mk.STEAM_CONTEXT):
                out.append(Source(int(app), int(number), str(about.get("name") or f"App {app}"), count))
    if not any(s.app == mk.STEAM_APP for s in out):
        out.append(STEAM)
    return sorted(out, key=lambda s: (s.app != mk.STEAM_APP, s.name.lower(), s.context))


# -- the desk --------------------------------------------------------------------------------------
class InventoryDesk(md.MarketDesk):
    """The market desk with every inventory and the rules of this tab."""

    ON_SHELF: dict[str, str] = {}

    def __init__(self, *args: Any, **kw: Any) -> None:
        self._own_rules = mk.Cleaned(options_from, DEFAULTS)
        self.past = ph.Book(Path(kw["prices"]).parent)      # v4.7.6: what things used to cost
        self.logbook = il.Log(Path(kw["prices"]).parent)    # v4.7.8: what was there when
        self.read_at = 0.0                  # when the list came from Steam, 0 = it is the kept one
        self.missing: set[int] = set()      # games whose inventory that list does not show
        super().__init__(*args, **kw)
        self.sources: list[Source] = []
        self.failed: list[str] = []         # games whose inventory Steam did not hand out
        self.loaded = self.young("items")   # the list of the last time (v4.5.7)
        self.login = ("", "")               # the cookies its client was made from
        self.careful = False                # the market window is open on this desk: its rules count

    @property
    def own(self) -> dict[str, Any]:
        return self._own_rules(self._options())

    @property
    def sell_options(self) -> dict[str, Any]:
        if self.careful:
            return self.options
        own = self.own
        return {**self.options, **{rule: own[key] for rule, key in RULES.items()},
                "inventory_kinds": own["inventory_kinds"]}

    @property
    def fresh_hours(self) -> float:
        return super().fresh_hours if self.careful else self.own["inventory_fresh_hours"]

    @property
    def view_hours(self) -> float:
        """The market window has its own rule; here an old price is better than none (v4.7.6)."""
        return super().view_hours if self.careful or not self.own["inventory_old_prices"] else math.inf

    @property
    def currency(self) -> int:
        kept = 0 if self.wallet.known else self.past.accounts.get(str(self.client.steamid), 0)
        return kept or super().currency

    @property
    def closed(self) -> bool:
        """Without a login: only what was kept can be looked at."""
        return isinstance(self.client, ClosedClient)

    def price_time(self, item: mk.Item) -> float:
        """When Steam named the price that is shown, 0 = never."""
        price = self.price_of(item) if item.marketable else None
        return price.time if price is not None else 0.0

    def is_old(self, item: mk.Item) -> bool:
        """The price is shown, but Steam would be asked again for it."""
        price = self.price_of(item)
        return price is not None and not 0 <= time.time() - price.time < self.options["market_price_hours"] * 3600

    def trend(self, item: mk.Item) -> Optional[ph.Short]:
        return self.past.look(item.market_key, self.currency) if item.marketable else None

    def run(self, name: str, work: Callable[[], Optional[str]]) -> bool:
        def noted() -> Optional[str]:
            text = work()
            if name in ("load", "prices", "history"):
                self._note()
                if name != "load":          # that one has done it already
                    self.note_log(False)
            return text
        return super().run(name, noted)

    def _note(self) -> None:
        """For looking without a line, and for the chart of the whole inventory."""
        try:
            if self.wallet.known:
                self.past.note_account(self.client.steamid, self.currency)
            sums = totals(self.items, self.net_of)
            if self.own["inventory_worth"] and sums.value and not self.careful:
                self.past.note_worth(self.client.steamid, self.currency, sums.value, sums.pieces, sums.unpriced, time.time())
        except OSError as exc:              # a full disk must not hide what Steam said
            dlog_warn("market", f"worth not kept: {exc}")

    def note_log(self, counted: bool = True) -> int:
        """Write down what is different (v4.7.8), from a thread. ``counted``: the list was just read; the
        kept one of last time would only repeat an old state. Returns how many things changed."""
        rules = il.rules_from(self.own)
        if not rules.on or counted and not self.read_at:
            return 0
        things: dict[str, il.Thing] = {}
        for i in list(self.items):
            price = self.price_of(i) if i.marketable and not self.is_old(i) else None
            old = things.get(i.market_key)
            things[i.market_key] = il.Thing(i.name, i.game, i.game_appid, i.count + (old.count if old else 0),
                                            price.lowest if price is not None else old.price if old else None)
        return il.safe_note(self.logbook, self.client.steamid, things, self.currency, rules,
                            self.read_at if counted else time.time(), missing=self.missing, counted=counted)

    def load_history(self, items: Iterable[mk.Item]) -> bool:
        """What these things used to cost. Every answer is written down at once."""
        names = [i.market_key for i in items if i.marketable]

        def work() -> str:
            self._ask_history(names)
            return self.t("inv_history_done", n=self.done) if self.total else self.t("inv_history_fresh")
        return self.run("history", work)

    def _ask_history(self, names: Iterable[str]) -> None:
        self._need_wallet()
        own, currency = self.own, self.currency
        wanted = [n for n in dict.fromkeys(names) if not self.past.young(n, currency, own["inventory_history_hours"])]
        self.done, self.total = 0, len(wanted)
        for number, name in enumerate(wanted):
            if number:
                self.pause(self.options["market_price_pause"])
            self.past.put(name, currency, self._patient(lambda n=name: ph.fetch(self.client, n)),
                          own["inventory_history_days"])
            self.done = number + 1
            self._say(self.t("inv_historying", n=self.done, total=self.total))

    def _with_prices(self, names: Iterable[str]) -> None:
        if self.own["inventory_history_auto"] and not self.careful:
            self._ask_history(names)

    def release(self) -> None:
        """Nobody shows it any more, e.g. after a change of the account."""
        self.stop()
        self.changed = lambda: None

    def is_protected(self, item: mk.Item) -> bool:
        return item.market_key in self.protected

    def state(self, item: mk.Item) -> str:
        return state_of(item, self.is_protected(item))

    def shown(self, wanted: Filter) -> list[mk.Item]:
        guard = self.protected
        return [i for i in self.items if wanted.matches(i, self.net_of(i) if i.marketable else None,
                                                        i.market_key in guard)]

    def for_sale(self, items: Iterable[mk.Item]) -> list[mk.Item]:
        return for_sale(items, self.sell_options, self.protected)

    def load(self, prices: bool = False) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            self._read_items()
            self.note_log()                 # at once: the prices may still fail
            if prices or self.own["inventory_autoprice"]:
                names = [i.market_key for i in self.items if i.marketable]
                self._ask_prices(names)
                self._with_prices(names)
                self.note_log(False)
                self._updated()
            return self.summary()
        return self.run("load", work)

    # -- by itself (v4.8.2) ------------------------------------------------------------------------
    @property
    def _update_mark(self) -> str:
        return f"inventory_updated:{self.client.steamid}"

    def _updated(self) -> None:
        try:
            cache_store.set_meta(self.past.path.parent, self._update_mark, str(int(time.time())))
        except OSError as exc:
            dlog_warn("market", f"update not noted: {exc}")

    def update_due(self) -> bool:
        """Is it time for contents and prices again? Never before somebody has loaded this inventory once.
        Reads a file: not on the window's thread."""
        days = self.own["inventory_update_days"]
        if not days or not self.items:              # the kept list counts, however old it is
            return False
        last = mk.to_number(cache_store.get_meta(self.past.path.parent, self._update_mark), 0.0)
        return not 0 <= time.time() - last < days * 86400

    def load_prices(self, items: Iterable[mk.Item]) -> bool:
        names = [i.market_key for i in items if i.marketable]

        def work() -> str:
            self._ask_prices(names)
            if self.options["market_orders_with_prices"]:
                self._ask_orders(names)
            self._with_prices(names)
            return self.summary()
        return self.run("prices", work)

    def _read_items(self) -> None:
        own = self.own
        self.wallet = self._patient(self.client.wallet)
        skip = mk.app_ids(own["inventory_skip_games"])
        sources = [s for s in self._patient(self.client.sources) if s.app not in skip]
        self.sources, self.failed, found = sources, [], []
        missing = set(skip)
        self.total = len(sources)
        for number, source in enumerate(sources):
            if number:
                self.pause(own["inventory_load_pause"])
            self._say(self.t("inv_loading_game", name=source.name, n=number + 1, total=len(sources)))
            try:
                found += self._patient(lambda s=source: self.client.inventory(
                    s.app, s.context, pause=lambda: self.pause(own["inventory_load_pause"]), owner=s.name))
            except mk.MarketError as exc:
                # one closed inventory must not hide the others; without a login or a line nothing works
                if exc.code in ("login", "limit", "offline") or len(sources) == 1:
                    raise
                self.failed.append(source.name)
                missing.add(source.app)
            self.done = number + 1
        # only now: a stopped or broken run leaves the old list as it was
        self.items = sorted(found, key=lambda i: (i.game.lower(), i.name.lower(), i.key))
        self.loaded, self.read_at, self.missing = True, time.time(), missing
        self._keep("items")

    def summary(self) -> str:
        text = super().summary()
        return f"{text} {self.t('inv_failed', names=', '.join(self.failed))}" if self.failed else text

    def progress(self) -> str:
        """How long the running work still takes, "" when nobody knows."""
        pause = {"prices": "market_price_pause", "orders": "market_price_pause", "prepare": "market_price_pause", "history": "market_price_pause",
                 "sell": "market_sell_pause", "reprice": "market_sell_pause"}.get(self.busy)
        left = minutes(self.total - self.done + 1, self.options[pause]) if pause and self.total > self.done else 0
        return self.t("inv_left", minutes=left) if left else ""

    def preview(self, plan: Union[mk.Plan, mk.PricePlan]) -> tuple[str, str]:
        head, rows = super().preview(plan)
        if isinstance(plan, mk.Plan) and plan.lines and not self.careful:
            time_needed = max(1, minutes(plan.pieces, self.options["market_sell_pause"]))
            head += "\n\n" + self.t("inv_plan_phone", minutes=time_needed)
        return head, rows

    def history(self) -> list[dict]:
        """What was listed with this account, newest first."""
        mine = [e for e in self.log.entries() if str(e.get("account")) == str(self.client.steamid)]
        return mine[::-1]

    def history_text(self, rows: list[dict]) -> str:
        """Only the sales in today's currency can be added up."""
        same = [e for e in rows if mk.to_number(e.get("currency"), 0) == self.currency]
        return self.t("inv_sold_summary", n=len(rows),
                      value=self.money(sum(mk.to_number(e.get("net"), 0) for e in same)))


class InventoryClient(mk.MarketClient):
    def sources(self) -> list[Source]:
        page, url = self._send(f"/profiles/{self.steamid}/inventory/", {"l": "english"})
        if mk.looks_logged_out(page, url):
            raise mk.MarketError("login")
        return parse_sources(page)


class ClosedClient(InventoryClient):
    """Stands in while there is no login (v4.7.6): the kept inventory can be looked at, nothing is asked."""

    def __init__(self, steamid: int) -> None:
        super().__init__(None, steamid, self._refuse)

    @staticmethod
    def _refuse(*_args: Any, **_kw: Any) -> Any:
        raise mk.MarketError("login")


def open_desk(settings: Callable[[], Any], t: Callable[..., str], *, changed: Callable[[], None],
              allowed: Callable[[], bool]) -> Optional[InventoryDesk]:
    """The desk for the account of the web login. Without one what was kept of the account in the settings
    can still be looked at; ``None`` when there is nothing."""
    desk = md.open_desk(settings, t, changed=changed, allowed=allowed, kind=InventoryDesk, client=InventoryClient)
    steam_id = str(getattr(settings(), "steam_id", "") or "").strip()
    if desk is None and steam_id.isdigit():
        desk = InventoryDesk(settings, ClosedClient(int(steam_id)), t, prices=cfg.CACHE_DIR / mk.PRICES_FILE,
                             log=cfg.DATA_DIR / mk.LOG_FILE, changed=changed, allowed=allowed)
        desk.signed_out = True
        if not desk.items:
            return None
    return desk  # type: ignore[return-value]


def desk_for(old: Optional[InventoryDesk], settings: Callable[[], Any], t: Callable[..., str], *,
             changed: Callable[[], None], allowed: Callable[[], bool]) -> Optional[InventoryDesk]:
    """The desk for the login of this moment; a renewed login of the same account keeps the loaded list."""
    s = settings()
    login = (s.free_sessionid, s.free_steam_login_secure)
    if old is not None and login == old.login:
        return old
    new = open_desk(settings, t, changed=changed, allowed=allowed)
    if old is not None and new is not None and old.client.steamid == new.client.steamid:
        old.client, old.login, old.signed_out = new.client, login, new.closed
        return old
    if old is not None:
        old.release()
    if new is not None:
        new.login = login
    return new


# -- file ------------------------------------------------------------------------------------------
def csv_text(rows: Iterable[tuple[str, ...]], heads: Iterable[str]) -> str:
    out = io.StringIO()
    writer = csv.writer(out, delimiter=";", lineterminator="\r\n")
    writer.writerow(list(heads))
    # a leading = + - @ would be a formula for Excel, and item names come from strangers
    writer.writerows([["'" + c if c[:1] in ("=", "+", "-", "@", "\t", "\r") else c for c in row] for row in rows])
    return out.getvalue()


def export_csv(path: Path, rows: Iterable[tuple[str, ...]], heads: Iterable[str]) -> int:
    lines = list(rows)
    Path(path).write_bytes(("\ufeff" + csv_text(lines, heads)).encode("utf-8"))
    return len(lines)


def when(entry: Mapping[str, Any]) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(mk.to_number(entry.get("time"), 0)))
