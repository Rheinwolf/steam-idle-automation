"""The Inventory page (v1.9.3): every Steam inventory as one list, filters, protection and a bulk sale.

What may be sold is decided in :mod:`steam_idle.inventory` and :mod:`steam_idle.market_desk`; this page only
shows it. Nothing is sent before the person has said yes to the exact list.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Union

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import (QApplication, QFileDialog, QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, PrimaryPushButton,
                                PushButton, RoundMenu, SegmentedWidget, TitleLabel, ToggleButton, ToolButton)

from .. import inventory as inv, inventory_log as il, market as mk, market_desk as md, price_history as ph, sale_pace as sp
from ..cache_manager import age_text
from ..engine_catalog import num
from .card_buy_dialog import open_card_buy
from .common import (DecimalBox, IntBox, add_tabs, ask, flow_row, guard_wheel, in_background, mnemonic_safe, plain,
                     show_path, tell)
from .inventory_log_view import LogDialog, LogView
from .market_dialog import MarketDialog, PlanDialog
from .market_view import MarketView
from .price_chart import PriceDialog, WorthView
from .sale_bar import PaceRow, SaleBar
from .side_panel import CheckLine, Fold, RoomForList, SidePanel, name_of
from .tables import Column, ListTable, StatCard, ZoomBar
from .swap_view import SwapView
from .tool_dialogs import AMBER, GREEN, GREY, RED, show
from .watch_view import WatchView

VIEWS = ("items", "games", "sold", "log", "worth", "market", "watch", "swap")
WHOLE_VIEWS = ("market", "watch", "swap")       # with a filter of their own, not about the inventory
BUTTON_VIEWS = ("items", "games", "sold")       # where the buttons below the list mean something
FILTER_KEYS = tuple(inv.Filter.__dataclass_fields__)
COLUMN_TEXTS = {"name": "mk_col_name", "game": "mk_col_game", "kind": "mk_col_kind", "count": "mk_col_count",
                "price": "mk_col_price", "order": "mk_col_order", "net": "mk_col_net",
                "total": "inv_col_total", "trend": "inv_col_trend", "age": "inv_col_age", "gems": "mk_col_gems",
                "state": "mk_col_state"}


class InventoryPanel(SidePanel):
    """Filter, rules for selling and how the page looks."""
    OPEN_KEY = "qt_inventory_open"
    filtered = Signal()
    ruled = Signal(str)         # an option changed

    def __init__(self, page: "InventoryPage", win) -> None:
        super().__init__(page, win)
        self.page, t = page, self.t
        self.moneys: dict[str, DecimalBox] = {}
        self.ticks: dict[str, dict[str, CheckBox]] = {}

        fold = self._fold("filter", name_of(t, "qt_filter"))
        self.game = ComboBox(fold)
        self.game.setAccessibleName(name_of(t, "mk_col_game"))
        self.game.setMaxVisibleItems(16)
        self.game.currentIndexChanged.connect(lambda i: self.change("game", self.games[i]) if i >= 0 else None)
        self.games = [""]
        self.game.addItems([name_of(t, "inv_all_games")])
        guard_wheel(self.game)
        fold.lay.addWidget(self.game)
        self._choice(fold, "kind", {"": "inv_all_kinds", **{k: "mk_kind_" + k for k in mk.KINDS}})
        self._choice(fold, "state", {k: "inv_state_" + k for k in inv.STATES}, "mk_col_state")
        self._money(fold, "low", name_of(t, "inv_low"), (0.0, 9999.0))
        self._money(fold, "high", name_of(t, "inv_high"), (0.0, 9999.0))
        self._check(fold, "twice", "inv_twice")
        self._button(fold, "inv_reset", self.reset, FIF.CANCEL)

        fold = self._fold("rules", name_of(t, "inv_rules"))
        self._label(fold, t("inv_rules_hint"))
        for key, kind in inv.SELL_OPTIONS:
            self._option(fold, key, kind)
        fold = self._fold("more", name_of(t, "pace_advanced"))
        for key, kind in inv.MORE_OPTIONS:
            self._option(fold, key, kind)
        fold = self._fold("view", name_of(t, "qt_settings_title"))
        for key, kind in inv.VIEW_OPTIONS:
            self._option(fold, key, kind)
        fold = self._fold("keep", name_of(t, "inv_keep"))
        self._label(fold, t("inv_keep_hint"))
        self._to_cache(fold, "mk_tab_items")
        fold = self._fold("columns", name_of(t, "inv_opt_columns"))
        self._tick_row(fold, "inventory_columns", [c for c in inv.COLUMNS if c != "name"],
                       lambda c: name_of(t, COLUMN_TEXTS[c]))
        self.lay.addStretch(1)
        self.sync()

    # -- where the values live ---------------------------------------------------------------------
    @property
    def wanted(self) -> inv.Filter:
        return inv.Filter.from_dict(self.s.inventory_filter)

    def value(self, key: str) -> Any:
        return getattr(self.wanted, key) if key in FILTER_KEYS else super().value(key)

    def change(self, key: str, value: Any) -> None:
        if self.value(key) == value:
            return
        if key in FILTER_KEYS:
            self.win.set_option("inventory_filter",
                                inv.Filter.from_dict({**self.s.inventory_filter, key: value}).to_dict())
            self.filtered.emit()
        elif key in ("inventory_log_keep", "inventory_log_own_days"):
            # a shorter time drops what is older: ask first
            new = {k: getattr(self.s, k) for k in ("inventory_log_keep", "inventory_log_own_days")} | {key: value}
            self.page.unless_lost(il.days_of(*new.values()), "", lambda: self.put(key, value), self.show_settings)
        else:
            self.put(key, value)

    def put(self, key: str, value: Any) -> None:
        self.win.set_option(key, inv.clean(key, value))
        self.show_settings()
        self.ruled.emit(key)

    def show_settings(self) -> None:
        """Here and on the settings page, where the options of the cache stand."""
        self.sync()
        self.win.settings_page.sync()

    def reset(self) -> None:
        self.win.set_option("inventory_filter", {})
        self.show_games(self.games[1:])
        self.sync()
        self.filtered.emit()

    def show_games(self, names: Iterable[str]) -> None:
        """The saved choice stays in the list even if nothing of that game is there any more."""
        chosen = self.wanted.game
        games = ["", *sorted({n for n in names if n} | ({chosen} - {""}), key=str.casefold)]
        self.game.blockSignals(True)
        if games != self.games:
            self.games = games
            self.game.clear()
            self.game.addItems([name_of(self.t, "inv_all_games"), *games[1:]])
        self.game.setCurrentIndex(games.index(chosen))
        self.game.blockSignals(False)

    # -- building blocks ---------------------------------------------------------------------------
    def _money(self, fold: Fold, key: str, text: str, limits: tuple[float, float]) -> None:
        self._label(fold, text)
        box = self.moneys[key] = DecimalBox(fold)
        box.setRange(*limits)
        box.setSingleStep(0.1 if limits[1] > 60 else 0.5)
        box.setAccessibleName(text)
        box.valueChanged.connect(lambda v: self.change(key, round(float(v), 2)))
        fold.lay.addWidget(box)

        def show_value() -> None:
            box.blockSignals(True)
            box.setValue(float(self.value(key)))
            box.blockSignals(False)
        self._syncs.append(show_value)

    def _tick_row(self, fold: Fold, key: str, names: list[str], text: Callable[[str], str]) -> None:
        """Several boxes for one option, a list or a text with commas."""
        ticks: dict[str, CheckBox] = {}
        self.ticks[key] = ticks

        def chosen() -> list[str]:
            value = self.value(key)
            return value.split(",") if isinstance(value, str) else value

        def put(_on: bool) -> None:
            new = [n for n in names if ticks[n].isChecked()]
            self.change(key, ",".join(new) if isinstance(self.value(key), str) else ["name", *new])

        for name in names:
            tick = ticks[name] = CheckBox(mnemonic_safe(text(name)), fold)
            tick.toggled.connect(put)
            fold.lay.addWidget(tick)

        def show_value() -> None:
            for name, tick in ticks.items():
                tick.blockSignals(True)
                tick.setChecked(name in chosen())
                tick.blockSignals(False)
        self._syncs.append(show_value)

    def _option(self, fold: Fold, key: str, kind: str) -> None:
        text = inv.option_label(self.t, key)
        if kind == "check":
            line = self.checks[key] = CheckLine(plain(text), fold)
            line.changed.connect(lambda on: self.change(key, bool(on)))
            fold.lay.addWidget(line)
            self._syncs.append(lambda: line.show_value(bool(self.value(key))))
        elif kind in ("choice", "sell_order"):
            self._label(fold, text)
            names = {"market_strategy": {v: "mk_strategy_" + v for v in mk.STRATEGIES},
                     "market_sell_order": {v: "sp_order_" + v for v in sp.ORDERS},
                     "inventory_double": {v: "inv_double_" + v for v in inv.DOUBLE_ACTIONS}}[key]
            self._choice(fold, key, names)
        elif kind == "kinds":
            self._label(fold, text)
            self._tick_row(fold, key, list(mk.KINDS), lambda k: name_of(self.t, "mk_kind_" + k))
        elif kind == "text":
            self._line(fold, key, inv.option_key(key))
        elif kind == "int":
            low, high = inv.option_range(key)
            self._label(fold, text)
            box = self.numbers[key] = IntBox(fold)
            box.setRange(int(low), int(high))
            box.setAccessibleName(text)
            box.valueChanged.connect(lambda v: self.change(key, int(v)))
            fold.lay.addWidget(box)

            def show_value() -> None:
                box.blockSignals(True)
                box.setValue(int(self.value(key)))
                box.blockSignals(False)
            self._syncs.append(show_value)
        else:
            self._money(fold, key, text, inv.option_range(key))


class SaleDialog(PlanDialog):
    """The list before a sale, with its speed and order (v3.2.5). What stands in the list is what is sent."""

    def __init__(self, page: "InventoryPage", title: str, head: str, plan: mk.Plan, yes: str) -> None:
        self.page, self.plan, self.desk = page, plan, page.desk
        self.listed = list(plan.lines)
        super().__init__(page.win, title, head, "", yes)
        t = page.t
        self.pace = PaceRow(self, t, page.panel.value, page.panel.change)
        self.order = ComboBox(self.pace)
        self.order.addItems([plain(t("sp_order_" + v)) for v in sp.ORDERS])
        self.order.setAccessibleName(plain(t("mk_opt_sell_order")))
        self.order.setToolTip(plain(t("mk_opt_sell_order")))
        self.order.setCurrentIndex(sp.ORDERS.index(self.desk.options["market_sell_order"]))
        self.order.currentIndexChanged.connect(lambda i: self._change("market_sell_order", sp.ORDERS[i]))
        self.pace.row.addWidget(self.order)
        self.pace.changed.connect(self.refresh)
        self.viewLayout.insertWidget(2, self.pace)
        self.takes = CaptionLabel("", self)
        self.takes.setWordWrap(True)
        self.viewLayout.insertWidget(3, self.takes)
        self.box.setMinimumSize(620, 240)
        self.refresh()

    def _change(self, key: str, value: Any) -> None:
        self.page.panel.change(key, value)
        self.refresh()

    def refresh(self) -> None:
        t, opts = self.page.t, self.desk.options
        self.plan.lines = sp.ordered(self.listed, opts["market_sell_order"])
        self.box.setPlainText(self.desk.preview(self.plan)[1])
        needed = sp.seconds(self.plan.pieces, opts)
        done = time.strftime("%H:%M", time.localtime(time.time() + needed))
        self.takes.setText(t("sp_takes", time=sp.span(t, needed), clock=done) + " " + t("sp_tip"))


class InventoryPage(QWidget):
    LOG_EVERY = 5 * 60_000      # how often it looks whether the logbook wants a new reading
    LOW = 640           # below this height the numbers above the list get smaller
    moved = Signal()    # from the worker thread

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("inventory")
        self.win, self.t = win, win.t
        self.desk: Optional[inv.InventoryDesk] = None
        self.view = "items"
        self.dialog: Optional[MarketDialog] = None
        self._asking = False
        win.live.engine.stop_tools["inventory"] = (lambda: self.desk and self.desk.stop(),
                                                   lambda: bool(self.desk and self.desk.busy))     # v1.9.7
        win.live.engine.sale_desk = lambda: self.desk          # v3.2.5: the phones see a running sale
        t, s = self.t, win.settings

        outer = QHBoxLayout(self)
        outer.setContentsMargins(28, 20, 28, 16)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)

        top = QHBoxLayout()
        top.setSpacing(8)
        self.title = TitleLabel(plain(t("mk_tab_items")), self)
        top.addWidget(self.title)
        top.addStretch(1)
        self.badges_btn, self.listings_btn = (
            self._button(icon, key, lambda name=tab: self.open_market(name)) for icon, key, tab in (
                (FIF.CERTIFICATE, "mk_tab_badges", "badges"), (FIF.TAG, "mk_tab_listings", "listings")))
        self.buy_btn = self._button(FIF.SHOPPING_CART, "buy_btn", lambda: open_card_buy(self.win))
        self.export_btn = self._button(FIF.SAVE_AS, "ss_export", self.export)
        self.top_pairs: list[tuple[PushButton, ToolButton]] = []
        for btn, icon in ((self.badges_btn, FIF.CERTIFICATE), (self.buy_btn, FIF.SHOPPING_CART), (self.listings_btn, FIF.TAG),
                          (self.export_btn, FIF.SAVE_AS)):
            small = ToolButton(icon, self)
            small.setToolTip(btn.text().replace("&&", "&"))
            small.setAccessibleName(small.toolTip())
            small.clicked.connect(btn.click)
            small.hide()
            self.top_pairs.append((btn, small))
            top.addWidget(btn)
            top.addWidget(small)
        self.filter_btn = ToggleButton(FIF.FILTER, name_of(t, "qt_filter"), self)
        self.filter_btn.setChecked(bool(s.qt_inventory_panel))
        self.filter_btn.toggled.connect(self._panel_toggled)
        top.addWidget(self.filter_btn)
        root.addLayout(top)
        self.hint = self._caption(t("inv_hint"))
        root.addWidget(self.hint)

        self.login_row = QWidget(self)
        row = QHBoxLayout(self.login_row)
        row.setContentsMargins(0, 0, 0, 0)
        row.addWidget(self._caption(t("inv_need_login")), 1)
        to_login = PrimaryPushButton(mnemonic_safe(plain(t("inv_to_login"))), self.login_row)
        to_login.clicked.connect(lambda: win.switchTo(win.free))
        row.addWidget(to_login)
        root.addWidget(self.login_row)

        row = QHBoxLayout()
        row.setSpacing(10)
        self.card_shown, self.card_sell, self.card_value = self.cards = tuple(
            StatCard(plain(t(key)), self) for key in ("inv_card_shown", "inv_card_sellable", "inv_card_value"))
        for card in self.cards:
            row.addWidget(card, 1)
        root.addLayout(row)

        row = flow_row()                    # so many tabs and the zoom do not always fit side by side
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, ((name, plain(t("inv_view_" + name))) for name in VIEWS), self.set_view)
        self.view_box = ComboBox(self)      # instead of the tabs in a window that is too narrow for them
        self.view_box.addItems([plain(t("inv_view_" + name)) for name in VIEWS])
        self.view_box.setMaxVisibleItems(len(VIEWS))
        self.view_box.setAccessibleName(plain(t("mk_tab_items")))
        self.view_box.currentIndexChanged.connect(lambda i: self.set_view(VIEWS[i]) if VIEWS[i] != self.view else None)
        guard_wheel(self.view_box)
        self.view_box.hide()
        row.addWidget(self.tabs)
        row.addWidget(self.view_box)
        row.addWidget(ZoomBar(win, self))
        root.addLayout(row)

        self.stack = QStackedWidget(self)
        self.items, self.games, self.sold = self._items_list(), self._games_list(), self._sold_list()
        self.log, self.worth, self.market = LogView(self), WorthView(self), MarketView(self)
        self.watch = WatchView(self)
        self.swap = SwapView(self)
        for made in (self.items, self.games, self.sold, self.log, self.worth, self.market, self.watch, self.swap):
            self.stack.addWidget(made)
        self.table = self.items.table
        root.addWidget(self.stack, 1)
        for made in (self.items, self.games, self.sold):
            win.sizes.add("inventory", self, made.room, made.table)

        self.status = self._caption("")
        root.addWidget(self.status)
        self.sale = SaleBar(self, win, lambda: self.desk, lambda key, value: self.panel.change(key, value))
        root.addWidget(self.sale)
        self.buttons = QWidget(self)
        row = flow_row()
        self.work: list[PushButton] = []
        for icon, key, fn, kind in ((FIF.SYNC, "mk_load", self.load, PushButton),
                                    (FIF.MARKET, "mk_prices", self.load_prices, PushButton),
                                    (FIF.HISTORY, "inv_history", self.load_history, PushButton),
                                    (FIF.SHOPPING_CART, "inv_sell_all", self.sell_all, PrimaryPushButton),
                                    (FIF.SHOPPING_CART, "inv_sell_some", self.sell_some, PushButton),
                                    (FIF.SPEED_HIGH, "mk_sell_order", self.sell_order, PushButton),
                                    (FIF.VPN, "inv_protect", self.protect, PushButton),
                                    (FIF.LEAF, "mk_grind", self.grind, PushButton)):
            btn = self._button(icon, key, fn, kind)
            row.addWidget(btn)
            if fn != self.protect:
                self.work.append(btn)
        self.stop_btn = self._button(FIF.CANCEL, "mk_stop", lambda: self.desk.stop() if self.desk else None)
        row.addWidget(self.stop_btn)
        self.buttons.setLayout(row)
        root.addWidget(self.buttons)

        outer.addLayout(root, 1)
        self.panel = InventoryPanel(self, win)
        self.panel.setVisible(self.filter_btn.isChecked())
        self.room = RoomForList(self, self.panel, self.filter_btn)
        self.panel.filtered.connect(self.refresh)
        self.panel.ruled.connect(self._ruled)
        outer.addWidget(self.panel)
        # many steps a second must not each fill the lists again
        self._soon = QTimer(self, singleShot=True, interval=80)
        self._soon.timeout.connect(self.refresh)
        self.moved.connect(self._refresh_soon)
        self._log_after = 0.0               # after a failed reading in the background it waits an hour
        self._log_timer = QTimer(self, interval=self.LOG_EVERY)
        self._log_timer.timeout.connect(self.read_for_log)
        self._log_timer.start()
        self.tabs.setCurrentItem("items")
        self._columns()
        self.apply_look()
        self.refresh()

    # -- building blocks ---------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any], kind=PushButton) -> PushButton:
        btn = kind(icon, mnemonic_safe(plain(self.t(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def money(self, cents: Optional[int]) -> str:
        return self.desk.money(cents) if self.desk is not None else "–"

    def _net(self, item: mk.Item) -> Optional[int]:
        return self.desk.net_of(item) if self.desk is not None and item.marketable else None

    def _offer(self, item: mk.Item) -> Optional[int]:
        price = self.desk.price_of(item) if self.desk is not None else None
        return price.lowest if price is not None else None

    def _order(self, item: mk.Item) -> Optional[int]:
        return self.desk.highest_order(item.market_key) if self.desk is not None else None

    def _state(self, item: mk.Item) -> str:
        return self.desk.state(item) if self.desk is not None else "locked"

    def _items_list(self) -> ListTable:
        t = self.t

        def cents(value: Callable[[mk.Item], Optional[int]], width: int) -> dict[str, Any]:
            return {"width": width, "right": True, "key": lambda i: -1 if (v := value(i)) is None else v}

        def old(item: mk.Item) -> str:
            return GREY if self.desk is not None and self.desk.is_old(item) else ""

        def trend(item: mk.Item) -> Optional[int]:
            short = self.desk.trend(item) if self.desk is not None else None
            return short.month if short is not None else None

        def since(item: mk.Item) -> float:
            return self.desk.price_time(item) if self.desk is not None else 0.0

        def total(item: mk.Item) -> Optional[int]:
            net = self._net(item)
            return None if net is None else net * item.count

        def gems(item: mk.Item) -> Optional[int]:
            return self.desk.gems_of(item) if self.desk is not None else None

        def state(item: mk.Item) -> str:
            text = plain(t("inv_state_" + self._state(item)))
            return f"{text} · {item.note}" if item.note else text

        made = {"name": dict(text=lambda i: i.name),
                "game": dict(text=lambda i: i.game, width=150),
                "kind": dict(text=lambda i: t("mk_kind_" + i.kind) if i.kind != mk.OTHER or not i.type else i.type,
                             width=110),
                "count": dict(text=lambda i: str(i.count), width=66, key=lambda i: i.count, right=True),
                "price": dict(text=lambda i: self.money(self._offer(i)), color=old, **cents(self._offer, 120)),
                "order": dict(text=lambda i: self.money(self._order(i)), **cents(self._order, 120)),
                "net": dict(text=lambda i: self.money(self._net(i)), color=old, **cents(self._net, 112)),
                "total": dict(text=lambda i: self.money(total(i)), color=old, **cents(total, 100)),
                "trend": dict(text=lambda i: ph.percent(trend(i)), width=90, right=True,
                              key=lambda i: -1000 if (v := trend(i)) is None else v,
                              color=lambda i: "" if not (v := trend(i)) else GREEN if v > 0 else RED),
                "age": dict(text=lambda i: age_text(since(i)) or "–", width=90, right=True, key=lambda i: -since(i),
                            color=lambda _i: GREY),
                "gems": dict(text=lambda i: "–" if gems(i) is None else str(gems(i)), **cents(gems, 80)),
                "state": dict(text=state, width=120,
                              color=lambda i: {"protected": AMBER, "locked": GREY}.get(self._state(i), ""))}
        table = ListTable([Column(plain(t(COLUMN_TEXTS[k])), **made[k]) for k in inv.COLUMNS], lambda i: i.key, t, self,
                          multi=True)
        table.show_pictures(self.win.pictures, 0, lambda i: i.game_appid)
        table.activated.connect(self.activate)
        table.menu.connect(lambda item, pos: self.row_menu(item).exec(pos))
        return table

    def _games_list(self) -> ListTable:
        t = self.t
        table = ListTable((
            Column(plain(t("mk_col_game")), lambda x: x.name),
            Column(plain(t("mk_col_count")), lambda x: str(x.pieces), 110, key=lambda x: x.pieces, right=True),
            Column(plain(t("inv_card_sellable")), lambda x: str(x.sellable), 130, key=lambda x: x.sellable, right=True),
            Column(plain(t("inv_card_value")), lambda x: self.money(x.value), 180, key=lambda x: x.value, right=True),
            Column("", lambda x: t("inv_unpriced", n=x.unpriced) if x.unpriced else "", 200, color=lambda _x: GREY)),
            lambda x: x.name, t, self, multi=True)
        table.activated.connect(lambda x: self.show_game(x.name))
        return table

    def _sold_list(self) -> ListTable:
        t = self.t

        def money(field: str) -> dict[str, Any]:
            return {"text": lambda e: mk.money_text(mk.to_number(e.get(field), 0), mk.to_number(e.get("currency"), 0),
                                                    t("mk_comma") == ","),
                    "key": lambda e: mk.to_number(e.get(field), 0), "right": True, "width": 140}
        table = ListTable((
            Column(plain(t("inv_col_time")), inv.when, 160),
            Column(plain(t("mk_col_name")), lambda e: str(e.get("name") or "")),
            Column(plain(t("mk_col_ask")), **money("price")), Column(plain(t("mk_col_net")), **money("net"))),
            lambda e: (e.get("time"), e.get("hash_name"), e.get("place")), t, self)
        table.activated.connect(lambda e: self._browse([str(e.get("hash_name") or "")]))
        return table

    # -- look --------------------------------------------------------------------------------------
    def apply_look(self) -> None:
        for made in (self.items, self.games, self.sold):
            made.apply_look(self.win.settings)
        self.log.apply_look(self.win.settings)
        self.market.apply_look(self.win.settings)
        self.watch.apply_look(self.win.settings)
        self.swap.apply_look(self.win.settings)
        self.panel.apply_look()

    def delegates(self) -> tuple:
        return (self.items.table.scrollDelagate, self.games.table.scrollDelagate, self.sold.table.scrollDelagate,
                self.market.list.table.scrollDelagate, self.log.changes.table.scrollDelagate,
                self.log.state.table.scrollDelagate,
                self.watch.list.table.scrollDelagate, self.watch.past.table.scrollDelagate,
                self.swap.people.table.scrollDelagate, self.swap.pairs.table.scrollDelagate,
                self.panel.scrollDelagate)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        low = self.height() < self.LOW
        if low != self.cards[0].low:
            for card in self.cards:
                card.set_low(low)
            self.title.setHidden(low)       # the menu says it as well
        QTimer.singleShot(0, self, self._fit_top)       # after the panel has made room

    def _fit_top(self) -> None:
        """Without room for all words the buttons at the top only show their icon, the text moves to the tooltip."""
        whole = self.view in WHOLE_VIEWS
        self.filter_btn.setHidden(whole)
        self.panel.setVisible(self.filter_btn.isChecked() and not whole)
        swap = self.view == "swap"              # two lists need the room, and it says itself what it does
        self.hint.setHidden(swap or self.cards[0].low)
        for card in self.cards:
            card.setHidden(swap)
        row = [btn for btn, _small in self.top_pairs] + ([] if whole else [self.filter_btn]) + (
            [] if self.title.isHidden() else [self.title])
        room = self.width() - 56 - (self.panel.width() + 12 if self.filter_btn.isChecked() and not whole else 0)
        narrow = self.tabs.sizeHint().width() > room
        self.tabs.setHidden(narrow)
        self.view_box.setHidden(not narrow)
        tight = sum(w.sizeHint().width() + 8 for w in row) > room
        for btn, small in self.top_pairs:
            btn.setHidden(tight)
            small.setHidden(not tight)

    def _panel_toggled(self, on: bool) -> None:
        self._fit_top()
        self.win.set_option("qt_inventory_panel", bool(on))

    def _columns(self) -> None:
        wanted = self.win.settings.inventory_columns
        self.items.show_columns(lambda i: inv.COLUMNS[i] == "name" or inv.COLUMNS[i] in wanted)

    def _ruled(self, key: str) -> None:
        if key == "inventory_columns":
            self._columns()
        elif key.startswith("inventory_log_") and "_auto_" not in key:
            self.note_log()
        self.refresh()

    # -- the logbook (v2.4.0) ------------------------------------------------------------------------
    def note_log(self) -> None:
        """The rules have changed: write the state of now down, from the list or with a new reading."""
        desk = self.desk or self.open_desk()        # the settings may be used before this page was ever open
        if desk is None or desk.busy or not il.rules_from(desk.own).on:
            return
        if desk.read_at:
            in_background(self, desk.note_log, lambda _got: self.log.refresh() if self.view == "log" else None)
        elif not desk.closed:
            desk.load()

    def unless_lost(self, days: Optional[int], key: str, yes: Callable[[], Any], no: Callable[[], Any]) -> None:
        """``yes`` at once, or after a question if lines older than ``days`` would go (of ``key``, "" = of all)."""
        desk = self.desk or (self.open_desk() if days else None)
        if not days or desk is None:
            yes()
            return
        me = desk.client.steamid

        def oldest() -> int:
            if key:
                return il.lost((e for e in [desk.logbook.entry(me, key)] if e is not None), days, time.time())
            single = self.win.settings.inventory_log_items      # these have a time of their own
            return il.lost((e for e in desk.logbook.entries(me) if e.key not in single), days, time.time())

        def known(got: Any) -> None:
            (yes if not isinstance(got, int) or not got or ask(self.win, self.t("il_shorter_ask", n=days, date=self.log.words.date(got)),
                                    plain(self.t("inv_log"))) else no)()
        in_background(self, oldest, known)

    def keep_item(self, key: str, choice: str, undo: Callable[[], Any]) -> None:
        """This one thing is kept longer, shorter or not at all."""
        s = self.win.settings
        rest = {k: v for k, v in s.inventory_log_items.items() if k != key}
        days = il.days_of(choice or s.inventory_log_keep, s.inventory_log_own_days)
        self.unless_lost(days, key, lambda: self.panel.put("inventory_log_items",
                                                           {**rest, key: choice} if choice else rest), undo)

    def show_log(self, key: str, name: str) -> None:
        if self.desk is not None:
            self.one = LogDialog(self, key, name)
            show(self.one)

    def read_for_log(self) -> None:
        """Nobody has to open this page: contents, prices and the logbook are brought up to date when it is time."""
        own, engine = inv.options_from(self.win.settings), self.win.live.engine
        hours = own["inventory_log_auto_hours"] if il.rules_from(own).on else 0
        if not hours and not own["inventory_update_days"] or time.monotonic() < self._log_after \
                or engine.hold.blocks("tools") or engine.account_busy:
            return
        desk = self.open_desk()
        if desk is None or desk.closed or desk.busy:
            return

        def known(last: Any) -> None:
            if isinstance(last, Exception) or desk is not self.desk or desk.busy:
                return
            read, due = last
            if due or hours and time.time() - read >= hours * 3600:
                self._log_after = time.monotonic() + 3600       # after a failure it waits that long
                desk.load(prices=due or own["inventory_log_auto_prices"])
        in_background(self, lambda: (desk.logbook.last_read(desk.client.steamid), desk.update_due()), known)

    def set_view(self, name: str) -> None:
        self.view = name
        self.tabs.setCurrentItem(name)
        self.view_box.setCurrentIndex(VIEWS.index(name))
        self.stack.setCurrentIndex(VIEWS.index(name))
        self._fit_top()
        self.refresh()

    def show_game(self, name: str) -> None:
        self.panel.change("game", name)
        self.panel.show_games(self.panel.games)
        self.set_view("items")

    # -- the desk ----------------------------------------------------------------------------------
    def open_desk(self) -> Optional[inv.InventoryDesk]:
        self.desk = inv.desk_for(self.desk, lambda: self.win.settings, self.t, changed=self._changed,
                                 allowed=lambda: not self.win.live.engine.account_busy)
        return self.desk

    def forget(self) -> None:
        """Another Steam account: nothing of the old one may stay on the screen."""
        if self.desk is not None:
            self.desk.release()
        self.desk = None
        self.log.forget()
        self.swap.forget()
        self.refresh()
        if self.isVisible():
            self.showEvent(None)

    def _changed(self) -> None:
        with contextlib.suppress(RuntimeError):      # the window is gone
            self.moved.emit()

    def _refresh_soon(self) -> None:
        # v2.4.2: nobody sees the lists while another page is open; showEvent and the end of the work bring them up to date
        if not self._soon.isActive() and (self.isVisible() or self.desk is None or not self.desk.busy):
            self._soon.start()

    def showEvent(self, e) -> None:  # noqa: N802
        if e is not None:
            super().showEvent(e)
        desk = self.open_desk()
        self.panel.sync()
        self.refresh()
        if desk is not None and not desk.closed and not desk.loaded and not desk.busy and not desk.problem \
                and self.win.settings.inventory_autoload:
            desk.load()

    def open_market(self, tab: str = "items") -> None:
        """Badges and own listings, on the same desk: only one of the two windows talks to Steam."""
        desk = self._need_desk()
        if desk is not None:
            self.dialog = MarketDialog(self.win, desk, tab)
            show(self.dialog)

    def _need_desk(self) -> Optional[inv.InventoryDesk]:
        desk = self.open_desk()
        if desk is None or desk.closed:         # what was kept can only be looked at
            tell(self.win, self.t("free_need_cookies"), error=True)
            return None
        return desk

    # -- showing -----------------------------------------------------------------------------------
    def refresh(self) -> None:
        desk, t = self.desk, self.t
        self._soon.stop()
        everything = desk.items if desk is not None else []
        self.panel.show_games(i.game for i in everything)
        shown = desk.shown(self.panel.wanted) if desk is not None else []
        if self.view == "items":
            self.items.set_rows(shown)
        elif self.view == "games":
            self.games.set_rows(inv.by_game(shown, self._net))
        elif self.view == "log":
            self.log.refresh()
        elif self.view == "worth":
            self.worth.refresh()
        elif self.view == "market":
            self.market.refresh()
        elif self.view == "watch":
            self.watch.refresh()
        elif self.view == "swap":
            self.swap.refresh()
        else:
            # two equal cards can be listed in the same second: the place keeps the lines apart
            rows = desk.history() if desk is not None else []
            self.sold.set_rows([{**e, "place": len(rows) - n} for n, e in enumerate(rows)])
        if desk is not None and desk.wallet.known:
            self.win.live.engine.wallet_currency = desk.currency
        self.buttons.setVisible(self.view in BUTTON_VIEWS)
        sums = inv.totals(shown, self._net)
        self.card_shown.set(num(t, sums.pieces))
        self.card_sell.set(num(t, sums.sellable))
        self.card_value.set(self.money(sums.value) if shown else "–",
                            t("inv_unpriced", n=sums.unpriced) if sums.unpriced else "")
        text = "" if desk is None else desk.history_text(rows) if self.view == "sold" and not desk.busy else desk.status
        more = desk.progress() if desk is not None and desk.busy else ""
        self.status.setText(" · ".join(x for x in (text, more) if x))
        self.status.setVisible(bool(self.status.text()))
        problem = desk is not None and desk.problem
        self.status.setTextColor(*(("#c42b1c", "#ff99a4") if problem else ("#606060", "#a5a5a5")))
        self.login_row.setVisible(desk is None or desk.signed_out)
        for btn in self.work:
            btn.setEnabled(desk is not None and not desk.busy and not desk.closed)
        self.stop_btn.setEnabled(desk is not None and bool(desk.busy))
        self.sale.refresh()
        for btn in self.top_pairs[-1]:
            btn.setEnabled(bool(everything))
        if desk is not None and not desk.busy and not desk.careful and not self._asking \
                and (plan := desk.take_plan()) is not None:
            self.confirm_sale(plan)

    # -- what is meant -----------------------------------------------------------------------------
    def visible_items(self) -> list[mk.Item]:
        """Exactly what the person sees: panel, search boxes above the columns and view all count."""
        if self.desk is None:
            return []
        if self.view == "items":
            return list(self.items.model.rows())
        if self.view == "games":
            names = {x.name for x in self.games.model.rows()}
            return [i for i in self.desk.shown(self.panel.wanted) if i.game in names]
        return []

    def chosen(self) -> list[mk.Item]:
        if self.view == "items":
            return self.items.selected()
        names = {x.name for x in self.games.selected()} if self.view == "games" else set()
        return [i for i in self.visible_items() if i.game in names]

    def _picked(self) -> list[mk.Item]:
        rows = self.chosen()
        if not rows:
            tell(self.win, self.t("mk_select_first"), error=True)
        return rows

    # -- work --------------------------------------------------------------------------------------
    def load(self) -> None:
        if (desk := self._need_desk()) is not None:
            desk.load()

    def load_prices(self) -> None:
        if (desk := self._need_desk()) is not None:
            desk.load_prices(self.chosen() or self.visible_items() or desk.items)

    def load_history(self) -> None:
        """What the chosen or shown things used to cost; one question for each."""
        if (desk := self._need_desk()) is None:
            return
        rows = self.chosen() or self.visible_items() or desk.items
        if not desk.past.short and "trend" not in self.win.settings.inventory_columns:
            self.panel.change("inventory_columns", [*self.win.settings.inventory_columns, "trend"])  # where it is shown
        desk.load_history(rows)

    def show_history(self, key: str, name: str) -> None:
        self.prices = PriceDialog(self.win, key, name, self.desk)
        show(self.prices)

    def sell_all(self) -> None:
        if self.view == "sold":
            self.set_view("items")
        if (desk := self._need_desk()) is not None:
            self._prepare(desk, desk.for_sale(self.visible_items()))

    def sell_some(self) -> None:
        if (desk := self._need_desk()) is not None and (rows := self._picked()):
            # chosen by hand: the kinds of "sell everything" do not matter, protection and limits still do
            self._prepare(desk, rows)

    def sell_order(self) -> None:
        """At once to whoever pays the most, instead of waiting for a buyer."""
        if (desk := self._need_desk()) is not None and (rows := self._picked()) and self._selling_allowed():
            desk.prepare_orders(rows)

    def _prepare(self, desk: inv.InventoryDesk, rows: list[mk.Item]) -> None:
        if not rows:
            tell(self.win, self.t("inv_nothing"), error=True)
        elif self._selling_allowed():
            desk.prepare(rows)              # refresh() shows the finished plan

    def _selling_allowed(self) -> bool:
        if not self.win.settings.market_sell_enabled:
            if not ask(self.win, self.t("inv_allow_ask"), plain(self.t("mk_plan_title"))):
                return False
            self.panel.change("market_sell_enabled", True)
        return True

    def confirm_sale(self, plan: Union[mk.Plan, mk.PricePlan]) -> None:
        desk = self.desk
        assert desk is not None
        head, rows = desk.preview(plan)
        # new prices for own listings: the market window was closed before their list was ready
        prices = isinstance(plan, mk.PricePlan)
        yes = plain(self.t("mk_price_yes" if prices else "mk_plan_yes")) if plan.lines else ""
        title = plain(self.t("mk_price_title" if prices else "mk_plan_title"))
        self._asking = True         # the lists may go on changing behind the question
        try:
            said_yes = (PlanDialog(self.win, title, head, rows, yes) if prices or not plan.lines else
                        SaleDialog(self, title, head, plan, yes)).exec()
        finally:
            self._asking = False
        if said_yes and plan.lines and desk is self.desk:
            self._send(lambda: desk.reprice(plan, confirmed=True) if isinstance(plan, mk.PricePlan) else
                       desk.sell(plan, confirmed=True))

    def _send(self, fn: Callable[[], bool]) -> None:
        try:
            fn()
        except md.NotAllowed as exc:
            text = {"wallet": "mk_no_wallet", "busy": "acc_busy", "market_destroy_enabled": "mk_destroy_off"}
            tell(self.win, self.t(text.get(str(exc), "mk_sell_off")), error=True)

    def protect(self) -> None:
        if self._need_desk() is not None and (rows := self._picked()):
            self.toggle_protection(rows)

    def toggle_protection(self, rows: list[mk.Item]) -> None:
        self.win.set_option("inventory_protect", inv.toggled(self.win.settings.inventory_protect, rows))
        self.refresh()

    def grind(self) -> None:
        desk = self._need_desk()
        if desk is None or not (rows := self._picked()):
            return
        if not self.win.settings.market_destroy_enabled:
            tell(self.win, self.t("mk_destroy_off"), error=True)
            self.panel.open_fold("more", True)
            self.filter_btn.setChecked(True)
            return
        unknown = [i for i in rows if i.gem_type[0] and desk.gems_of(i) is None]
        if unknown:
            desk.load_gems(rows)            # first the values, then the person can decide
            return
        plan = desk.gem_plan(rows)
        if not plan:
            tell(self.win, self.t("mk_plan_empty"), error=True)
            return
        text = "\n".join(f"{len(assets)} × {item.name} ({item.game}): {gems}" for item, assets, gems in plan)
        head = self.t("mk_ask_grind", n=sum(len(a) for _i, a, _g in plan), gems=sum(len(a) * g for _i, a, g in plan))
        if PlanDialog(self.win, plain(self.t("mk_grind")).rstrip(" …"), head, text, plain(self.t("mk_grind"))).exec():
            self._send(lambda: desk.to_gems(plan, confirmed=True))

    # -- rows --------------------------------------------------------------------------------------
    @staticmethod
    def _browse(keys: Iterable[str]) -> None:
        for key in list(dict.fromkeys(k for k in keys if k))[:5]:
            webbrowser.open(mk.market_url(key))

    def activate(self, item: mk.Item) -> None:
        action = self.win.settings.inventory_double
        if action == "protect":
            self.toggle_protection([item])
        elif action == "sell":
            if self.desk is not None and not self.desk.busy and not self.desk.closed:
                self._prepare(self.desk, [item])
        else:
            self._browse([item.market_key])

    def row_menu(self, item: mk.Item) -> RoundMenu:
        """For the whole selection if the click was inside it, otherwise for this line."""
        rows = self.items.selected()
        rows = rows if any(i.key == item.key for i in rows) else [item]
        menu = RoundMenu(parent=self)
        idle = self.desk is not None and not self.desk.busy and not self.desk.closed

        def add(icon, key: str, fn: Callable[[], Any], on: bool = True) -> None:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            action.setEnabled(on)
            menu.addAction(action)

        add(FIF.CALENDAR, "il_title", lambda: self.show_log(item.market_key, item.name), bool(item.market_key))
        add(FIF.HISTORY, "ph_title", lambda: self.show_history(item.market_key, item.name), item.marketable)
        add(FIF.TAG, "mw_add", lambda: self.watch.add((i.market_key, i.name, i.game) for i in rows if i.marketable),
            any(i.marketable for i in rows))
        add(FIF.GLOBE, "mk_open_market", lambda: self._browse(i.market_key for i in rows))
        add(FIF.SHOPPING_CART, "mk_sell", lambda: self._prepare(self.desk, rows), idle)
        add(FIF.MARKET, "mk_prices", lambda: self.desk.load_prices(rows), idle)
        add(FIF.PEOPLE, "mk_orders", lambda: self.desk.load_orders(rows), idle)
        menu.addSeparator()
        add(FIF.VPN, "inv_protect", lambda: self.toggle_protection(rows))
        add(FIF.REMOVE_FROM, "inv_never_game", lambda: self.never_sell({i.game_appid for i in rows}))
        menu.addSeparator()
        add(FIF.COPY, "ss_ctx_copy_name", lambda: QApplication.clipboard().setText("\n".join(i.name for i in rows)))
        return menu

    def never_sell(self, appids: set[int]) -> None:
        old = mk.app_ids(self.win.settings.market_exclude)
        self.panel.change("market_exclude", ", ".join(str(n) for n in sorted((old | appids) - {0})))
        self.refresh()

    # -- file --------------------------------------------------------------------------------------
    def export(self) -> None:
        target, _kind = QFileDialog.getSaveFileName(self.win, name_of(self.t, "ss_export"), "steam-inventory.csv",
                                                    "CSV (*.csv)")
        if target:
            self.write_csv(Path(target))

    def write_csv(self, path: Path) -> None:
        columns = self.items.model.columns
        items = self.visible_items() or list(self.desk.items if self.desk is not None else ())
        rows = [tuple(c.text(i) for c in columns) for i in items]

        def done(answer: Any) -> None:
            if isinstance(answer, Exception):
                tell(self.win, str(answer), error=True)
            else:
                show_path(self.win, path)
        in_background(self, lambda: inv.export_csv(path, rows, [c.title for c in columns]), done)
