"""Inventory, badges, boosters and market (v1.6.1, v1.8.9) in the Qt window. What may be sent is decided in :mod:`market_desk`."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Callable, Iterable, Optional, Union

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, MessageBoxBase, PlainTextEdit,
                                PrimaryPushButton, PushButton, ScrollArea, SegmentedWidget, SubtitleLabel)

from .. import inventory, market as mk, market_desk as md, trade_stock as ts
from .common import DecimalBox, IntBox, add_tabs, ask, flow_row, guard_wheel, mnemonic_safe, plain, tell
from .sale_bar import SaleBar
from .side_panel import CheckLine, Fold
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog, cookies, show

TABS = ("items", "badges", "boosters", "listings", "options")
LINKS = ("mk_open_market", "buy_btn", "mk_trade_open", "mk_trade_matcher")       # not work of this desk, always possible


class PlanDialog(MessageBoxBase):
    """The exact list before anything is offered. Without a line in it there is nothing to say yes to."""

    def __init__(self, win, title: str, head: str, rows: str, yes: str) -> None:
        super().__init__(win)
        self.viewLayout.addWidget(SubtitleLabel(title, self))
        label = BodyLabel(head, self)
        label.setWordWrap(True)
        self.viewLayout.addWidget(label)
        self.box = PlainTextEdit(self)
        self.box.setReadOnly(True)
        self.box.setPlainText(rows)
        self.box.setMinimumSize(620, 320)
        self.viewLayout.addWidget(self.box)
        self.yesButton.setText(yes)
        self.yesButton.setVisible(bool(yes))
        self.cancelButton.setText(plain(win.t("free_skipped_close")))


class MarketDialog(ToolDialog):
    moved = Signal()        # from the worker thread

    def __init__(self, win, desk: Optional[md.MarketDesk] = None, tab: str = "items") -> None:
        super().__init__(win, "mk_title", "mk_hint", 1360, 780)
        t = self.t
        found = desk or md.open_desk(lambda: win.settings, t, changed=self._changed,
                                     allowed=lambda: not win.live.engine.account_busy)
        assert found is not None        # open_market asked for the login
        self.desk: md.MarketDesk = found
        self.lender = getattr(desk, "changed", None)     # the inventory page lends its desk for a while
        self.lent = isinstance(desk, inventory.InventoryDesk)
        if isinstance(desk, inventory.InventoryDesk):
            desk.careful = True
        self.desk.changed = self._changed
        self.moved.connect(self.refresh)
        self.work_buttons: list[PushButton] = []
        self.buttons: dict[str, PushButton] = {}
        self.tabs = SegmentedWidget(self)
        self.stack = QStackedWidget(self)
        for page in (self._items_page(), self._badges_page(), self._boosters_page(), self._listings_page(),
                     self._options_page()):
            self.stack.addWidget(page)
        add_tabs(self.tabs, ((name, plain(t("mk_tab_" + name))) for name in TABS), self.set_tab)
        self.viewLayout.addWidget(self.tabs)
        self.viewLayout.addWidget(self.stack, 1)
        self.viewLayout.addWidget(self.status)
        self.sale = SaleBar(self, win, lambda: self.desk, self._pace)
        self.viewLayout.addWidget(self.sale)
        self.stop_btn = self.button("mk_stop", self.desk.stop)
        self.stoppable("market", self.desk.stop, lambda: bool(found.busy))
        self.set_tab("items")
        self.refresh()
        if tab != "items":
            self.set_tab(tab)
        elif not self.desk.young("items"):
            self.desk.load()

    def _changed(self) -> None:
        with contextlib.suppress(RuntimeError):      # the dialog is gone
            self.moved.emit()

    def on_close(self) -> None:
        if not self.lent:
            self.desk.stop()
            return
        self.desk.careful = False       # type: ignore[attr-defined]
        self.desk.changed = self.lender
        self.desk.changed()

    def set_tab(self, name: str) -> None:
        self.tabs.setCurrentItem(name)
        self.stack.setCurrentIndex(TABS.index(name))
        if name == "badges" and not self.desk.young("badges"):
            self.desk.load_badges()
        elif name == "boosters" and not self.desk.young("boosters"):
            self.desk.load_boosters()
        elif name == "listings" and not self.desk.young("listings"):
            self.desk.load_listings()

    # -- pages -------------------------------------------------------------------------------------
    def _page(self, columns: Iterable[Column], key: Callable[[Any], Any], buttons: Iterable[tuple], multi: bool = True,
              ) -> tuple[QWidget, ListTable]:
        page = QWidget(self)
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)
        table = ListTable(columns, key, self.t, page, multi=multi)
        table.apply_look(self.s)
        lay.addWidget(table, 1)
        row = flow_row(6)
        for text, fn, *primary in buttons:
            btn = (PrimaryPushButton if primary else PushButton)(mnemonic_safe(plain(self.t(text))), page)
            btn.clicked.connect(lambda _c=False, f=fn: f())
            row.addWidget(btn)
            self.buttons[text] = btn
            if text not in LINKS:
                self.work_buttons.append(btn)
        lay.addLayout(row)
        return page, table

    def _items_page(self) -> QWidget:
        t, desk = self.t, self.desk

        def cents(value: Callable[[mk.Item], Optional[int]]) -> dict[str, Any]:
            return {"key": lambda i: -1 if (v := value(i)) is None else v, "right": True}

        def offer(item: mk.Item) -> Optional[int]:
            price = desk.price_of(item)
            return price.lowest if price is not None else None

        page, self.items = self._page((
            Column(t("mk_col_name"), lambda i: i.name),
            Column(t("mk_col_game"), lambda i: i.game, 180),
            Column(t("mk_col_kind"), lambda i: t("mk_kind_" + i.kind), 110),
            Column(t("mk_col_count"), lambda i: str(i.count), 70, key=lambda i: i.count, right=True),
            Column(t("mk_col_price"), lambda i: desk.money(offer(i)), 170, **cents(offer)),
            Column(t("mk_col_order"), lambda i: desk.money(desk.highest_order(i.market_key)), 170,
                   **cents(lambda i: desk.highest_order(i.market_key))),
            Column(t("mk_col_net"), lambda i: desk.money(desk.net_of(i)), 110, **cents(desk.net_of)),
            Column(t("mk_col_gems"), lambda i: "–" if desk.gems_of(i) is None else str(desk.gems_of(i)), 90,
                   **cents(desk.gems_of)),
            Column(t("mk_col_better"), desk.better_text, 135, color=lambda i: "" if i.marketable else GREY),
            Column(t("mk_col_note"), lambda i: i.note, 150)), lambda i: i.key, (
            ("mk_load", desk.load), ("mk_prices", lambda: desk.load_prices(self.chosen() or desk.items)),
            ("mk_orders", lambda: desk.load_orders(self.chosen() or desk.items)),
            ("mk_gems", lambda: desk.load_gems(self.chosen() or desk.items)), ("mk_suggest", self.suggest),
            ("mk_sell", self.sell, True), ("mk_sell_order", self.sell_order), ("mk_unpack", self.unpack),
            ("mk_grind", self.grind),
            ("mk_open_market", lambda: self._browse(i.market_key for i in self.chosen()))))
        return page

    def _badges_page(self) -> QWidget:
        t, desk = self.t, self.desk
        page, self.badges = self._page((
            Column(t("mk_col_game"), lambda b: b.name),
            Column(t("mk_col_kind"), lambda b: t("mk_kind_foil" if b.foil else "mk_kind_card"), 130),
            Column(t("mk_col_level"), lambda b: str(b.level), 80, key=lambda b: b.level, right=True),
            Column(t("mk_col_set"), lambda b: f"{b.have} / {b.total}", 100, key=lambda b: b.have, right=True),
            Column(t("mk_col_state"), desk.badge_state, 200, key=lambda b: (not b.ready, b.missing),
                   color=lambda b: GREEN if b.ready else AMBER if b.missing == 1 else ""),
            Column(t("mk_trade_col"), desk.trade_text, 170, key=desk.trade_rank,
                   color=lambda b: GREEN if not desk.trade_rank(b)[0] else "")), lambda b: b.key, (
            ("mk_load", desk.load_badges), ("mk_set", self.show_set), ("mk_craft", self.craft),
            ("buy_btn", self.buy_missing),
            ("mk_trade_load", desk.load_trade), ("mk_trade_open", self.open_bot),
            ("mk_trade_matcher", lambda: webbrowser.open(ts.MATCHER_URL))), multi=False)
        self.cards = ListTable((
            Column(t("mk_kind_card"), lambda c: c.name),
            Column(t("mk_col_count"), lambda c: str(c.owned), 90, key=lambda c: c.owned, right=True),
            Column(t("mk_col_price"), lambda c: "" if c.owned else desk.money(desk.card_price(self.set_badge, c)), 150,
                   right=True),
            Column(t("mk_trade_col"), lambda c: desk.bot_card_text(self.set_badge, c), 220)),
            lambda c: c.name, self.t, page, search=False)
        self.cards.apply_look(self.s)
        self.cards.setMaximumHeight(190)
        self.cards.activated.connect(lambda c: self._browse([desk.card_offer(self.set_badge, c)[0]]))
        self.cards.hide()
        self.set_badge: Optional[mk.Badge] = None
        page.layout().insertWidget(1, self.cards)
        self.trade_hint = CaptionLabel(plain(t("mk_trade_hint")), page)
        self.trade_hint.setWordWrap(True)
        page.layout().addWidget(self.trade_hint)
        return page

    def buy_missing(self) -> None:
        from .card_buy_dialog import open_card_buy      # it takes the preview of this file
        open_card_buy(self.win)

    def _boosters_page(self) -> QWidget:
        t, desk = self.t, self.desk

        def money(value: Callable[[mk.Booster], Optional[int]]) -> dict[str, Any]:
            return {"key": lambda b: -10 ** 9 if (v := value(b)) is None else v, "right": True}

        def gain(b: mk.Booster) -> str:
            profit = desk.booster_profit(b)
            return "" if profit is None else GREEN if profit > 0 else RED

        page, self.boosters = self._page((
            Column(t("mk_col_game"), lambda b: b.name),
            Column(t("mk_col_cost"), lambda b: str(b.gems), 165, key=lambda b: b.gems, right=True),
            Column(t("mk_col_worth"), lambda b: desk.money(desk.gem_money(b.gems)), 170,
                   **money(lambda b: desk.gem_money(b.gems))),
            Column(t("mk_col_net"), lambda b: desk.money(desk.booster_net(b)), 130, **money(desk.booster_net)),
            Column(t("mk_col_profit"), lambda b: desk.money(desk.booster_profit(b)), 120, color=gain,
                   **money(desk.booster_profit)),
            Column(t("mk_col_state"), desk.booster_state, 230, color=lambda b: "" if b.ready else GREY)),
            lambda b: str(b.appid), (
            ("mk_load", desk.load_boosters),
            ("mk_prices", lambda: desk.load_booster_prices(self.boosters.selected() or desk.boosters)),
            ("mk_create", self.create),
            ("mk_open_market", lambda: self._browse(b.hash_name for b in self.boosters.selected()))))
        return page

    def _listings_page(self) -> QWidget:
        t, desk = self.t, self.desk

        def dearer(x: mk.Listing) -> str:
            offer = desk.listing_offer(x)
            return "" if offer is None else RED if x.price > offer else GREEN

        page, self.listings = self._page((
            Column(t("mk_col_name"), lambda x: x.name),
            Column(t("mk_col_game"), lambda x: x.game, 240),
            Column(t("mk_col_ask"), lambda x: desk.money(x.price), 120, key=lambda x: x.price, right=True,
                   color=dearer),
            Column(t("mk_col_price"), lambda x: desk.money(desk.listing_offer(x)), 170,
                   key=lambda x: desk.listing_offer(x) or -1, right=True),
            Column(t("mk_col_net"), lambda x: desk.money(x.net), 110, key=lambda x: x.net, right=True),
            Column(t("mk_col_state"), desk.listing_state, 210,
                   color=lambda x: "" if x.active else AMBER)), lambda x: x.listing_id, (
            ("mk_load", desk.load_listings), ("mk_prices", desk.load_listing_prices),
            ("mk_reprice", self.reprice, True), ("mk_cancel", self.cancel),
            ("mk_open_market", lambda: self._browse(x.hash_name for x in self.listings.selected()))))
        return page

    def _options_page(self) -> QWidget:
        area = ScrollArea(self)
        area.setWidgetResizable(True)
        area.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body = QWidget(area)
        body.setObjectName("marketOptions")
        body.setStyleSheet("#marketOptions{background:transparent}")
        area.setWidget(body)
        lay = QVBoxLayout(body)
        lay.setSpacing(6)
        self.controls: dict[str, Any] = {}
        for key, kind in md.BASIC_OPTIONS:
            self._option(lay, key, kind)
        more = Fold(plain(self.t("pace_advanced")), body)
        more.toggled.connect(more.set_open)
        for key, kind in md.MORE_OPTIONS:
            self._option(more.lay, key, kind)
        to_cache = PushButton(FIF.SAVE, mnemonic_safe(plain(self.t("cache_jump"))), body)
        to_cache.clicked.connect(lambda _c=False: (self.close(), self.win.open_settings("cache", "mk_tab_items")))
        lay.addWidget(to_cache)
        lay.addWidget(more)
        lay.addStretch(1)
        return area

    def _option(self, lay: QVBoxLayout, key: str, kind: str) -> None:
        t, value, label = self.t, getattr(self.s, key), md.option_label(self.t, key)

        def put(new: Any) -> None:
            self.win.set_option(key, new)
            self.refresh()

        if kind == "check":
            line = CheckLine(label, self)
            line.show_value(bool(value))
            line.changed.connect(lambda on: put(bool(on)))
            self.controls[key] = line
            lay.addWidget(line)
            return
        box: QWidget
        if kind in md.CHOICES or kind == "currency":
            chosen, start = md.CHOICES.get(kind, (sorted(mk.CURRENCIES, key=lambda c: mk.CURRENCIES[c]), ""))
            values = list(chosen)
            box = ComboBox(self)
            box.addItems([plain(t(start + v)) if start else mk.CURRENCIES[v] for v in values])
            box.setCurrentIndex(values.index(value))
            box.currentIndexChanged.connect(lambda i: put(values[i]))
            guard_wheel(box)
        elif kind == "kinds":
            box = QWidget(self)
            inner = QHBoxLayout(box)
            inner.setContentsMargins(0, 0, 0, 0)
            ticks = {}
            for name in mk.KINDS:
                tick = ticks[name] = CheckBox(plain(t("mk_kind_" + name)), box)
                tick.setChecked(name in value.split(","))
                tick.toggled.connect(lambda _on: put(",".join(k for k, b in ticks.items() if b.isChecked())))
                inner.addWidget(tick)
            self.kind_boxes = ticks
        elif kind == "text":
            box = LineEdit(self)
            box.setText(value)
            box.setMinimumWidth(320)
            box.editingFinished.connect(lambda: put(mk.options_from({key: box.text()})[key]))
        else:
            low, high = mk._RANGES[key]
            box = IntBox(self) if kind == "int" else DecimalBox(self)
            box.setRange(low, high)
            box.setValue(value)
            box.setFixedWidth(150)
            box.valueChanged.connect(lambda v: put(int(v) if kind == "int" else round(float(v), 2)))
        self.controls[key] = box
        row = QVBoxLayout() if kind == "kinds" else QHBoxLayout()
        text = BodyLabel(label, self)
        text.setWordWrap(kind == "kinds")
        row.addWidget(text)
        row.addWidget(box)
        if kind != "kinds":
            row.addStretch(1)
        lay.addLayout(row)

    def _pace(self, key: str, value: Any) -> None:
        """From the bar of a running sale; the options page has the same number."""
        self.controls[key].setValue(value)

    # -- showing -----------------------------------------------------------------------------------
    def refresh(self) -> None:
        if self.closed:
            return
        desk = self.desk
        self.items.set_rows(desk.items)
        self.badges.set_rows(desk.shown_badges())
        self._show_trade(bool(self.s.market_trade_bot))
        self.boosters.set_rows(desk.boosters)
        self.listings.set_rows(desk.listings)
        if self.set_badge is not None:
            cards = desk.sets.get(self.set_badge.key, [])
            self.cards.set_rows(sorted(cards, key=lambda c: c.owned > 0))
            self.cards.setVisible(bool(cards))
        self.status.setText(desk.status)
        self.sale.refresh()
        self.status.setTextColor(*((RED, RED) if desk.problem else ("#606060", "#a5a5a5")))
        for btn in self.work_buttons:
            btn.setEnabled(not desk.busy)
        self.stop_btn.setEnabled(bool(desk.busy))
        if not desk.busy and (plan := desk.take_plan()) is not None:
            self.confirm_sale(plan)

    def _show_trade(self, on: bool) -> None:
        for widget in (self.trade_hint, *(self.buttons[k] for k in self.buttons if k.startswith("mk_trade_"))):
            widget.setVisible(on)
        for table in (self.badges, self.cards):
            last = len(table.model.columns) - 1
            if table.table.isColumnHidden(last) == on:
                table.table.setColumnHidden(last, not on)
                if table.search is not None:
                    table.search.place()

    def open_bot(self) -> None:
        """The bot's page of the marked game; the trade itself happens there."""
        rows = self.badges.selected()
        if self._picked(rows):
            webbrowser.open(ts.game_url(rows[0].appid))

    def chosen(self) -> list[mk.Item]:
        return self.items.selected()

    def _browse(self, names: Iterable[str]) -> None:
        for name in list(dict.fromkeys(n for n in names if n))[:5]:
            webbrowser.open(mk.market_url(name))

    def suggest(self) -> None:
        keys = {i.key for i in self.desk.suggested()}
        self.items.select(lambda i: i.key in keys)

    def _picked(self, rows: list) -> bool:
        if not rows:
            tell(self.win, self.t("mk_select_first"), error=True)
        return bool(rows)

    def _switched_on(self, key: str, text: str) -> bool:
        if not getattr(self.s, key):
            tell(self.win, self.t(text), error=True)
            self.set_tab("options")
            return False
        return True

    # -- sending -----------------------------------------------------------------------------------
    def _send(self, fn: Callable[[], bool]) -> None:
        try:
            fn()
        except md.NotAllowed as exc:
            text = {"wallet": "mk_no_wallet", "busy": "acc_busy", "market_destroy_enabled": "mk_destroy_off"}
            tell(self.win, self.t(text.get(str(exc), "mk_sell_off")), error=True)

    def sell(self) -> None:
        items = self.chosen()
        if self._switched_on("market_sell_enabled", "mk_sell_off") and self._picked(items):
            self.desk.prepare(items)        # refresh() shows the finished plan

    def sell_order(self) -> None:
        items = self.chosen()
        if self._switched_on("market_sell_enabled", "mk_sell_off") and self._picked(items):
            self.desk.prepare_orders(items)

    def reprice(self) -> None:
        rows = self.listings.selected()
        if self._switched_on("market_sell_enabled", "mk_sell_off") and self._picked(rows):
            self.desk.prepare_reprice(rows)

    def confirm_sale(self, plan: Union[mk.Plan, mk.PricePlan]) -> None:
        head, rows = self.desk.preview(plan)
        prices = isinstance(plan, mk.PricePlan)
        yes = plain(self.t("mk_price_yes" if prices else "mk_plan_yes")) if plan.lines else ""
        title = plain(self.t("mk_price_title" if prices else "mk_plan_title"))
        if PlanDialog(self.win, title, head, rows, yes).exec() and plan.lines:
            self._send(lambda: self.desk.reprice(plan, confirmed=True) if isinstance(plan, mk.PricePlan) else
                       self.desk.sell(plan, confirmed=True))

    def unpack(self) -> None:
        items = self.chosen()
        if not self._switched_on("market_destroy_enabled", "mk_destroy_off") or not self._picked(items):
            return
        plan = self.desk.unpack_plan(items)
        if not plan:
            tell(self.win, self.t("mk_plan_empty"), error=True)
            return
        rows = "\n".join(f"{len(assets)} × {item.name} ({item.game})" for item, assets in plan)
        text = self.t("mk_ask_unpack", n=sum(len(assets) for _item, assets in plan))
        if PlanDialog(self.win, plain(self.t("mk_unpack")).rstrip(" …"), text, rows, self.t("mk_unpack")).exec():
            self._send(lambda: self.desk.unpack(plan, confirmed=True))

    def create(self) -> None:
        rows = self.boosters.selected()
        if not self._switched_on("market_destroy_enabled", "mk_destroy_off") or not self._picked(rows):
            return
        take, head, text = self.desk.booster_preview(rows)
        yes = self.t("mk_create") if take else ""
        if PlanDialog(self.win, plain(self.t("mk_create")).rstrip(" …"), head, text, yes).exec() and take:
            self._send(lambda: self.desk.create_boosters(take, confirmed=True))

    def grind(self) -> None:
        items = self.chosen()
        if not self._switched_on("market_destroy_enabled", "mk_destroy_off") or not self._picked(items):
            return
        plan = self.desk.gem_plan(items)
        if not plan:
            tell(self.win, self.t("mk_plan_empty"), error=True)
            return
        n = sum(len(assets) for _item, assets, _gems in plan)
        rows = "\n".join(f"{len(assets)} × {item.name} ({item.game}): {gems}" for item, assets, gems in plan)
        text = self.t("mk_ask_grind", n=n, gems=sum(len(a) * g for _i, a, g in plan))
        if PlanDialog(self.win, plain(self.t("mk_grind")).rstrip(" …"), text, rows, self.t("mk_grind")).exec():
            self._send(lambda: self.desk.to_gems(plan, confirmed=True))

    def show_set(self) -> None:
        rows = self.badges.selected()
        if self._picked(rows):
            self.set_badge = rows[0]
            self.desk.load_set(rows[0])

    def craft(self) -> None:
        rows = [b for b in self.badges.selected() if b.ready]
        if self._switched_on("market_destroy_enabled", "mk_destroy_off") and self._picked(rows) \
                and ask(self.win, self.t("mk_ask_craft", name=rows[0].name), plain(self.t("mk_title"))):
            self._send(lambda: self.desk.craft(rows[0], confirmed=True))

    def cancel(self) -> None:
        rows = self.listings.selected()
        if self._picked(rows) and ask(self.win, self.t("mk_ask_cancel", n=len(rows)), plain(self.t("mk_title"))):
            self._send(lambda: self.desk.cancel(rows, confirmed=True))


def open_market(win) -> None:
    """On the desk of the Inventory page, so that only one of the two talks to Steam."""
    show(MarketDialog(win, win.inventory.open_desk()) if cookies(win) else None)
