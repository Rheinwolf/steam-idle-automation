"""The Inventory tab (v4.3.6): every Steam inventory in one place, and a sale of everything shown.

Builds on :mod:`market` (prices, fees, plan) and :class:`market_desk.MarketDesk` (one piece of work at a
time, nothing is sent without a confirmed list). New here:

* the inventories of games such as CS2, Dota 2 or TF2 next to Steam's own cards and backgrounds,
* filters, totals and a list by game,
* own rules for clearing out: by default nothing is kept back except what is expensive or protected,
* a protection for single items that holds for every way of selling or destroying them.

``flutter_preview/lib/core/inventory.dart`` follows the same rules; both are checked with
``tests/fixtures/shared/inventory.json``.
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

from . import market as mk, market_desk as md

STATES = ("all", "sellable", "locked", "protected")
DOUBLE_ACTIONS = ("market", "protect", "sell")
COLUMNS = ("name", "game", "kind", "count", "price", "order", "net", "total", "gems", "state")
SHOWN = ("name", "game", "kind", "count", "net", "total", "state")      # what fits beside the panel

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
}
# which rule of the market takes its value from here
RULES = {"market_keep_copies": "inventory_keep_copies", "market_keep_foil": "inventory_keep_foil",
         "market_min_price": "inventory_min_price", "market_review_above": "inventory_review_above",
         "market_daily_items": "inventory_daily_items", "market_daily_value": "inventory_daily_value"}
RANGES = {**{own: mk._RANGES[rule] for rule, own in RULES.items() if rule in mk._RANGES},
          "inventory_fresh_hours": (1, 72), "inventory_load_pause": (1.0, 60.0)}
# options of the panel: key and kind of control. market_… are shared with the market window.
SELL_OPTIONS = (("market_sell_enabled", "check"), ("market_strategy", "choice"), ("inventory_min_price", "money"),
                ("inventory_review_above", "money"), ("inventory_keep_copies", "int"), ("inventory_keep_foil", "check"),
                ("inventory_kinds", "kinds"))
MORE_OPTIONS = (("market_undercut", "int"), ("market_adjust_percent", "int"), ("inventory_daily_items", "int"),
                ("inventory_daily_value", "money"), ("market_exclude", "text"), ("inventory_fresh_hours", "int"),
                ("market_price_pause", "seconds"), ("market_sell_pause", "seconds"),
                ("market_backoff_minutes", "int"), ("market_destroy_enabled", "check"))
VIEW_OPTIONS = (("inventory_autoload", "check"), ("inventory_autoprice", "check"), ("inventory_double", "choice"),
                ("inventory_skip_games", "text"), ("inventory_load_pause", "seconds"))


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
    if out["inventory_double"] not in DOUBLE_ACTIONS:
        out["inventory_double"] = DEFAULTS["inventory_double"]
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
        super().__init__(*args, **kw)
        self.sources: list[Source] = []
        self.failed: list[str] = []         # games whose inventory Steam did not hand out
        self.loaded = self.young("items")   # the list of the last time (v4.5.7)
        self.login = ("", "")               # the cookies its client was made from
        self.careful = False                # the market window is open on this desk: its rules count

    @property
    def own(self) -> dict[str, Any]:
        return options_from(self._options())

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

    def load(self) -> bool:
        def work() -> str:
            self._say(self.t("mk_loading"))
            self._read_items()
            if self.own["inventory_autoprice"]:
                self._ask_prices([i.market_key for i in self.items if i.marketable])
            return self.summary()
        return self.run("load", work)

    def _read_items(self) -> None:
        own = self.own
        self.wallet = self._patient(self.client.wallet)
        skip = mk.app_ids(own["inventory_skip_games"])
        sources = [s for s in self._patient(self.client.sources) if s.app not in skip]
        self.sources, self.failed, found = sources, [], []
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
            self.done = number + 1
        # only now: a stopped or broken run leaves the old list as it was
        self.items = sorted(found, key=lambda i: (i.game.lower(), i.name.lower(), i.key))
        self.loaded = True
        self._keep("items")

    def summary(self) -> str:
        text = super().summary()
        return f"{text} {self.t('inv_failed', names=', '.join(self.failed))}" if self.failed else text

    def progress(self) -> str:
        """How long the running work still takes, "" when nobody knows."""
        pause = {"prices": "market_price_pause", "orders": "market_price_pause", "prepare": "market_price_pause",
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


def open_desk(settings: Callable[[], Any], t: Callable[..., str], *, changed: Callable[[], None],
              allowed: Callable[[], bool]) -> Optional[InventoryDesk]:
    """The desk for the account of the web login, ``None`` without one."""
    return md.open_desk(settings, t, changed=changed, allowed=allowed, kind=InventoryDesk,  # type: ignore[return-value]
                        client=InventoryClient)


def desk_for(old: Optional[InventoryDesk], settings: Callable[[], Any], t: Callable[..., str], *,
             changed: Callable[[], None], allowed: Callable[[], bool]) -> Optional[InventoryDesk]:
    """The desk for the login of this moment; a renewed login of the same account keeps the loaded list."""
    s = settings()
    login = (s.free_sessionid, s.free_steam_login_secure)
    if old is not None and login == old.login:
        return old
    new = open_desk(settings, t, changed=changed, allowed=allowed)
    if old is not None and new is not None and old.client.steamid == new.client.steamid:
        old.client, old.login = new.client, login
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
