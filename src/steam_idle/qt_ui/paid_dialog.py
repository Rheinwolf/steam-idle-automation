"""What was really paid for the games (v3.3.0): the list of the purchases, and the lines about it in the settings."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Callable, Optional

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, FluentIcon as FIF, RoundMenu, SearchLineEdit

from .. import hidden_games, paid_prices as pp
from ..i18n import decimal_comma
from ..paid_desk import ERRORS, Facts, PaidDesk, cash, per_hour_of_all
from ..stats_dashboard import hours_text
from .common import mnemonic_safe
from .part_base import Part
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp else ""


def sum_lines(t, desk: PaidDesk) -> list[str]:
    """The sum, what an hour has cost, and the years. Plain lines of text."""
    v = desk.view
    if not v.lines:
        return []
    each = per_hour_of_all(v, desk.minutes())
    first = [desk.summary()]
    if each is not None:
        first.append(t("paid_per_hour", price=cash(t, round(each * 100), v.sum.currency)))
    if v.sum.refunded:
        first.append(t("paid_refunded", sum=cash(t, v.sum.refunded, v.sum.currency)))
    first += [cash(t, cents, currency) for currency, cents in v.sum.others if cents]
    return [" · ".join(first), " · ".join(f"{year}: {cash(t, cents, v.sum.currency)}" for year, cents in v.sum.years)]


def status_text(t, desk: PaidDesk) -> str:
    v = desk.view
    if v.running:
        return t("paid_looking")
    lines = sum_lines(t, desk)
    if v.good:
        tail = [t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.good)))]
        if v.unknown:
            tail.insert(0, t("paid_unknown", n=f"{v.unknown:,}"))
        lines.append(" · ".join(tail))
    if v.error:
        lines.append(t(ERRORS[v.error]))
    return "\n".join(lines) or t("paid_never")


def state_text(t, f: Facts, name_of: Callable[[int], str]) -> str:
    x = f.line
    if x.back:
        return t("paid_state_back")
    if x.kind != pp.BUY:
        return t("paid_kind_" + x.kind)
    if x.appid is None:
        return t("paid_state_unknown")
    if not x.appid:
        return t("paid_state_none")
    if x.extra:
        return t("paid_state_extra", name=name_of(x.appid))
    if f.until:
        return t("paid_state_until", date=day(f.until))
    game = name_of(x.appid)
    return "" if pp.key_of(game) == pp.key_of(x.name) else game


def colour(f: Facts) -> Optional[str]:
    x = f.line
    if x.back or x.kind != pp.BUY or x.appid == pp.NOT_A_GAME:
        return GREY
    return AMBER if x.appid is None else GREEN if f.until else None


class PickDialog(ToolDialog):
    """Which game of the library is it?"""

    def __init__(self, win, name: str, picked: Callable[[int], Any]) -> None:
        super().__init__(win, win.t("paid_pick", name=name), "", 700, 560)
        t, german, self.picked = self.t, decimal_comma(self.t.language), picked
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.textChanged.connect(lambda _x: self.refresh())
        self.viewLayout.addWidget(self.search)
        self.table = self.list((
            Column(t("col_name"), lambda g: g.name),
            Column(t("col_hours"), lambda g: hours_text(g.playtime_hours, german), 120, key=lambda g: g.playtime_hours, right=True),
            Column(t("col_appid"), lambda g: str(g.appid), 110, key=lambda g: g.appid, right=True)), lambda g: g.appid)
        self.table.show_pictures(win.pictures, 0, lambda g: g.appid)
        self.table.activated.connect(self.take)
        self.ok_btn = self.button("paid_assign", self.take, primary=True)
        words = pp.key_of(name).split()
        self.search.setText(words[0] if words and any(words[0] in g.name.casefold() for g in win.games()) else "")
        self.refresh()
        self.search.setFocus()

    def refresh(self) -> None:
        words = self.search.text().casefold().split()
        self.table.set_rows(sorted((g for g in self.win.games() if all(w in g.name.casefold() or w == str(g.appid) for w in words)),
                                   key=lambda g: g.name.casefold()))

    def take(self, game: Any = None) -> None:
        chosen = [game] if game is not None else self.table.selected()
        if chosen:
            self.done(0)
            self.picked(chosen[0].appid)


class PaidDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "paid_title", "paid_hint", 1120, 720)
        t, self.desk = self.t, win.live.engine.paid
        self.names: dict[int, str] = {}
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.search)
        self.table = self.list((
            Column(t("paid_col_item"), lambda f: f.line.name),
            Column(t("paid_col_day"), lambda f: day(f.line.at), 130, key=lambda f: f.line.at),
            Column(t("paid_col_paid"), lambda f: ("≈ " if f.line.guess else "") + cash(t, f.line.cents, f.line.currency), 130, key=lambda f: f.line.cents, right=True),
            Column(t("paid_col_hour"), lambda f: "" if f.per_hour is None else cash(t, round(f.per_hour * 100), f.line.currency), 120,
                   key=lambda f: -1.0 if f.per_hour is None else f.per_hour, right=True),
            Column(t("gw_col_state"), lambda f: state_text(t, f, self.name_of), 270, color=colour)), lambda f: f.line.id)
        self.table.show_pictures(win.pictures, 0, lambda f: f.line.appid or 0)
        self.table.activated.connect(self.open_line)
        self.table.menu.connect(lambda f, pos: self.line_menu(f).exec(pos))
        self.look_btn = self.button("paid_look", lambda: win.live.post(self.desk.start), primary=True)
        self.button("tab_settings", self.open_options)
        win.live.paid.connect(self._news)
        self.fill()

    def on_close(self) -> None:
        self.win.live.paid.disconnect(self._news)

    def _news(self, _none) -> None:
        self.fill()

    def name_of(self, appid: int) -> str:
        return self.names.get(appid, f"App {appid}")

    def fill(self) -> None:
        self.names = {g.appid: g.name for g in self.win.games()}
        words = self.search.text().casefold().split()
        self.table.set_rows([f for f in self.desk.rows(hidden_games.TOOLS) if all(w in f.line.name.casefold() for w in words)])
        self.status.setText(status_text(self.t, self.desk))
        self.look_btn.setEnabled(not self.desk.view.running)

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("paid")

    def open_line(self, f: Facts) -> None:
        """The game, or the question which one it is."""
        x = f.line
        if x.appid:
            self.done(0)
            self.win.open_achievements(x.appid, self.name_of(x.appid))
        elif x.kind == pp.BUY:
            self.pick(f)

    def assign(self, name: str, appid: Optional[int]) -> None:
        self.win.live.post(lambda: self.desk.assign(name, appid))

    def pick(self, f: Facts) -> None:
        show(PickDialog(self.win, f.line.name, lambda appid: self.assign(f.line.name, appid)))

    def _action(self, menu: RoundMenu, icon, text: str, fn: Callable[[], Any]) -> None:
        action = Action(icon, mnemonic_safe(text), menu)
        action.triggered.connect(lambda *_a: fn())
        menu.addAction(action)

    def line_menu(self, f: Facts) -> RoundMenu:
        menu, x, t = RoundMenu(parent=self), f.line, self.t
        if x.appid:
            self._action(menu, FIF.CERTIFICATE, t("lib_ctx_ach_view"), lambda: self.open_line(f))
        if x.kind == pp.BUY:
            self._action(menu, FIF.EDIT, t("paid_assign"), lambda: self.pick(f))
            if x.appid != pp.NOT_A_GAME:
                self._action(menu, FIF.REMOVE, t("paid_state_none"), lambda: self.assign(x.name, pp.NOT_A_GAME))
            if self.desk.by_hand(x.name):
                self._action(menu, FIF.SYNC, t("paid_find"), lambda: self.assign(x.name, None))
        number = x.id.split("/")[0]
        if number.isdigit():            # only looks at Steam's page; giving something back is done there, by the person
            self._action(menu, FIF.LINK, t("paid_help"), lambda: webbrowser.open(pp.HELP_URL + number))
        return menu


def open_paid(win) -> PaidDialog:
    dialog = PaidDialog(win)
    show(dialog)
    return dialog


class Paid(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.paid
        self.look = self.button("paid_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("paid_show", lambda: open_paid(self.win), FIF.MENU))
        self.state = self.note()
        self.win.live.paid.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, status_text(self.t, self.desk))
        self.look.setEnabled(not self.desk.running)
