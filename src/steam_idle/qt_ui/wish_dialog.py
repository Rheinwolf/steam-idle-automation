"""The Steam wishlist with today's prices and a wish price for every game (v3.3.3), and its lines in the settings."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Optional

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, RoundMenu, SearchLineEdit

from .. import hidden_games, wish_prices as wp, wishlist
from ..wish_desk import ERRORS, WishDesk, cash
from .common import DecimalBox, IntBox, mnemonic_safe, plain
from .part_base import Part
from .side_panel import CheckLine
from .tables import Column
from .tool_dialogs import GREEN, GREY, ToolDialog, show

SHOWN = ("all", "sale", "fits", "own")


def wish_text(t, r: wp.Row) -> str:
    """``≤ 9,99 € · ≥ 50 %``"""
    w, parts = r.wish, []
    if w.mute:
        return t("wp_silent")
    if w.most:
        parts.append("≤ " + cash(t, w.most, w.currency))
    if w.cut:
        parts.append(f"≥ {w.cut} %")
    if w.low:
        parts.append(t("wp_col_low"))
    return " · ".join(parts)


def low_text(t, r: wp.Row) -> str:
    """The lowest price with its story, "" while nobody knows it."""
    if not r.lowest:
        return ""
    price = cash(t, r.lowest, r.currency)
    if r.kind == "seen":
        return t("wp_low_seen", date=wp.day(r.since), price=price)
    return t("wp_low_ever", price=price + (f" ({wp.day(r.at)})" if r.at else ""))


def status_text(t, desk: WishDesk) -> str:
    v, out = desk.view, []
    if v.running:
        return t("wish_loading")
    if v.rows:
        out.append(t("wp_sum", n=f"{len(v.rows):,}", sale=v.sale, fits=v.fits))
    if v.good:
        out.append(t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.good))))
    if v.error:
        out.append(t(ERRORS[v.error]))
    return " · ".join(out) or t("wish_press_check")


class WishDialog(ToolDialog):
    """What may this one game cost?"""

    def __init__(self, win, row: wp.Row) -> None:
        super().__init__(win, win.t("wp_set") + ": " + row.item.display_name, "wp_own_hint", 560, 380)
        t, w, self.appid = self.t, row.wish, row.appid
        today = CaptionLabel("\n".join(x for x in (t("wp_today", price=row.item.price_text), low_text(t, row)) if x), self)
        today.setWordWrap(True)
        self.viewLayout.addWidget(today)
        self.currency = (row.currency if row.item.final_text else "") or win.live.engine.wishes.known_currency()       # "" = the first price will tell
        self.most = DecimalBox(self)
        self.most.setRange(0, wp.MAX_CENTS / 100)
        self.most.setValue(w.most / 100 if w.currency == self.currency else 0)
        self.most.setFixedWidth(150)
        self.cut = IntBox(self)
        self.cut.setRange(0, 100)
        self.cut.setSingleStep(5)
        self.cut.setValue(w.cut)
        self.cut.setFixedWidth(150)
        self.row(t("wp_most"), self.most, self.currency)
        self.row(t("wp_cut"), self.cut)
        self.low, self.mute = CheckLine(plain(t("wp_at_low")), self), CheckLine(plain(t("wp_mute")), self)
        self.low.show_value(w.low)
        self.mute.show_value(w.mute)
        self.viewLayout.addWidget(self.low)
        self.viewLayout.addWidget(self.mute)
        self.viewLayout.addStretch(1)
        self.button("save_button", self.save, primary=True)
        if not w.empty:
            self.button("wp_clear", lambda: self.give(wp.Wish()))
        self.most.setFocus()

    def save(self) -> None:
        self.give(wp.Wish(round(self.most.value() * 100), self.currency, self.cut.value(), self.low.box.isChecked(), self.mute.box.isChecked()))

    def give(self, wish: wp.Wish) -> None:
        desk, appid = self.win.live.engine.wishes, self.appid
        self.win.live.post(lambda: desk.set_wish(appid, wish))
        self.accept()


class WishlistDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "wish_title", "wp_hint", 1120, 720)
        t, s, self.desk = self.t, self.s, win.live.engine.wishes
        self.price = DecimalBox(self)
        self.price.setRange(0, 10_000)
        self.price.setValue(s.wishlist_max_price)
        self.price.setFixedWidth(140)
        self.price.valueChanged.connect(lambda v: win.set_option("wishlist_max_price", round(float(v), 2)))
        self.country = LineEdit(self)
        self.country.setText(s.wishlist_country)
        self.country.setPlaceholderText(wishlist.default_country())
        self.country.setMaxLength(2)
        self.country.setFixedWidth(60)
        self.country.editingFinished.connect(self._country_changed)
        self.row(t("wish_every"), self.number("wishlist_check_hours", 0, wishlist.HOURS_MAX), t("wish_hours_off"),
                 t("wish_country"), self.country)
        self.row(t("wish_min_discount"), self.number("wishlist_min_discount", 0, 100, 5), t("wish_max_price"), self.price)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.which = ComboBox(self)
        for name in SHOWN:
            self.which.addItem(plain(t("wp_show_" + name)), userData=name)
        self.which.currentIndexChanged.connect(lambda _i: self.fill())
        self.row(self.search, self.which)
        big = 10 ** 9
        self.table = self.list((
            Column(t("wish_col_name"), lambda r: r.item.display_name, color=self._color),
            Column(t("wish_col_price"), lambda r: r.item.price_text, 105, key=lambda r: r.item.final_cents if r.item.final_cents is not None else 0 if r.item.is_free else big,
                   right=True, color=self._color),
            Column(t("wish_col_was"), lambda r: r.item.original_text if r.item.on_sale else "", 105, key=lambda r: r.item.original_cents or 0, right=True),
            Column(t("wish_col_discount"), lambda r: f"-{r.item.discount_pct} %" if r.item.on_sale else "", 90, key=lambda r: r.item.discount_pct, right=True),
            Column(t("wp_col_low"), lambda r: cash(t, r.lowest, r.currency) if r.lowest else "", 115, key=lambda r: r.lowest or big, right=True),
            Column(t("wp_col_wish"), lambda r: wish_text(t, r), 190),
            Column(t("wish_col_ends"), lambda r: time.strftime("%d.%m. %H:%M", time.localtime(r.item.discount_end)) if r.item.discount_end else "", 135,
                   key=lambda r: r.item.discount_end or 0)), lambda r: r.appid)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid)
        self.table.activated.connect(self.wish_for)
        self.table.menu.connect(lambda r, pos: self.line_menu(r).exec(pos))
        self.check_btn = self.button("wish_check_now", self.check, primary=True)
        self.button("wp_set", self.wish_chosen)
        self.button("wish_open_store", self.open_store)
        self.button("cal_btn", self.open_calendar)
        self.button("tab_settings", self.open_options)
        win.live.wishes.connect(self._news)
        win.live.post(self.desk.wake)       # the list of the last time, until "Check now" is pressed
        self.fill()

    def on_close(self) -> None:
        self.win.live.wishes.disconnect(self._news)

    def _news(self, _none) -> None:
        self.fill()

    def _color(self, r: wp.Row) -> Optional[str]:
        return GREY if r.wish.mute else GREEN if r.why else None

    def fill(self) -> None:
        words, which = self.search.text().casefold().split(), self.which.currentData()
        keep = {"sale": lambda r: r.item.on_sale, "fits": lambda r: bool(r.why), "own": lambda r: not r.wish.empty}.get(which, lambda _r: True)
        self.table.set_rows([r for r in self.desk.rows(hidden_games.TOOLS) if keep(r) and all(w in r.item.display_name.casefold() for w in words)])
        self.status.setText(status_text(self.t, self.desk))
        self.check_btn.setEnabled(not self.desk.view.running)

    def _country_changed(self) -> None:
        value = wishlist.normalize_country(self.country.text())
        self.country.setText(value)
        if value != self.s.wishlist_country:
            self.win.set_option("wishlist_country", value)

    def check(self) -> None:
        self._country_changed()
        self.win.live.post(lambda: self.win.live.engine.check_wishlist(manual=True))

    def wish_for(self, row: wp.Row) -> None:
        show(WishDialog(self.win, row))

    def wish_chosen(self) -> None:
        for row in self.table.selected()[:1]:
            self.wish_for(row)

    def open_store(self) -> None:
        for row in self.table.selected():
            webbrowser.open(row.item.url)

    def line_menu(self, r: wp.Row) -> RoundMenu:
        menu, t, w = RoundMenu(parent=self), self.t, r.wish
        lines: list[tuple[Any, str, Any]] = [(FIF.EDIT, t("wp_set"), lambda: self.wish_for(r)), (FIF.LINK, t("wish_open_store"), lambda: webbrowser.open(r.item.url))]
        if not w.empty:
            lines.append((FIF.REMOVE, t("wp_clear"), lambda: self.win.live.post(lambda: self.desk.set_wish(r.appid, wp.Wish()))))
        low = low_text(t, r)
        for icon, text, fn in lines:
            action = Action(icon, mnemonic_safe(text), menu)
            action.triggered.connect(lambda *_a, fn=fn: fn())
            menu.addAction(action)
        if low:
            action = Action(FIF.TAG, mnemonic_safe(low), menu)
            action.setEnabled(False)
            menu.addAction(action)
        return menu

    def open_calendar(self) -> None:
        from .releases_dialog import open_releases
        self.done(0)
        open_releases(self.win)

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("wishes")


def open_wishlist(win) -> WishlistDialog:
    dialog = WishlistDialog(win)
    show(dialog)
    return dialog


class Wishes(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.wishes
        self.look = self.button("wish_check_now", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("wish_open", lambda: open_wishlist(self.win), FIF.HEART))
        self.state = self.note()
        self.win.live.wishes.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, status_text(self.t, self.desk))
        self.look.setEnabled(not self.desk.view.running)
