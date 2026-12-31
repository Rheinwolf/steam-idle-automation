"""The Steam level and the cheapest way to the next one (v3.3.5): a few plain lines, the badges to make, and its lines in the settings.

The sums are in :mod:`steam_idle.steam_level`. The page never buys: Steam's own page opens in the browser.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any

from PySide6.QtCore import QTimer, Signal

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, ProgressBar, StrongBodyLabel

from .. import card_buy as cb, hidden_games, steam_level as sl
from ..i18n import decimal_comma
from ..market import HOST, money_text
from ..steam_level_desk import ERRORS, LevelDesk
from .card_buy_dialog import status_text as cards_text
from .common import DecimalBox, guard_wheel, mnemonic_safe, plain, tell
from .market_dialog import PlanDialog
from .part_base import Part
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show

SOON_MS = 200


def big(t, number: int) -> str:
    text = f"{number:,}"
    return text.replace(",", ".") if decimal_comma(t.language) else text


def money(t, desk: LevelDesk, cents: int) -> str:
    cards = desk.deck()
    comma = decimal_comma(t.language)
    return cards.money(cents, comma) if cards is not None else money_text(cents, 3, comma)


def head_text(t, desk: LevelDesk) -> str:
    """``Level 57 · 17.340 XP · 460 XP to level 58``"""
    now = desk.view.now
    return t("lv_now", level=now.level, xp=big(t, now.xp)) + " · " + t("lv_left", left=big(t, max(0, sl.xp_for(now.level + 1) - now.xp)), next=now.level + 1)


def state_text(t, desk: LevelDesk) -> str:
    """What is going on with the level itself."""
    v = desk.view
    if v.running:
        return t("lv_reading")
    out = [t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(v.at)))] if v.at else []
    if v.error:
        out.append(t(ERRORS[v.error]))
    return " · ".join(out)


def story(t, desk: LevelDesk, goal: int) -> list[str]:
    """Where the XP come from, how fast they grow and what the goal is good for."""
    v = desk.view
    if not v.at:
        return []
    out = [t("lv_from", badges=big(t, v.now.badges), cards=big(t, v.now.cards_xp), foil=big(t, v.now.foil_xp), other=big(t, v.now.other_xp))]
    name = desk.rare(hidden_games.TOOLS)
    if name:
        out.append(t("lv_rare", name=name, people=big(t, v.now.rare_people)))
    if v.gained and v.days:
        when = desk.reached_on(goal)
        out.append(t("lv_pace", xp=big(t, v.gained), days=v.days) + (", " + t("lv_when", goal=goal, date=when) if when else ""))
    out.append(t("lv_gives", goal=goal, friends=sl.friends_at(goal), showcases=sl.showcases_at(goal), booster=sl.booster_at(goal)))
    return out


def plan_text(t, desk: LevelDesk, plan: sl.Plan) -> str:
    if not desk.view.at:
        return ""
    if not plan.need:
        return t("lv_reached", goal=plan.goal)
    out = [t("lv_need", goal=plan.goal, need=big(t, plan.need))]
    if plan.steps:
        out.append(t("lv_plan", steps=plan.steps, free=plan.free, cost=money(t, desk, plan.cost), reaches=plan.reaches))
    cards = desk.deck()
    if cards is None:
        out.append(t("lv_login"))
    elif not cards.book.badges_time:
        out.append(t("lv_first"))
    elif plan.held:
        out.append(t("lv_held"))
    elif not plan.steps and (plan.unpriced or not plan.why):
        out.append(t("lv_ask" if plan.unpriced else "lv_none"))
    if cards is not None:
        out += [t("lv_out_" + why, n=n) for why, n in plan.why]
    if plan.opened:
        out.append(t("lv_opened", n=len(plan.opened)))
    if plan.unpriced:
        out.append(t("lv_unknown", n=len(plan.unpriced)))
    return "\n".join(out)


class LevelDialog(ToolDialog):
    news = Signal()             # from the thread that reads the cards

    def __init__(self, win) -> None:
        super().__init__(win, "lv_title", "lv_hint", 1080, 780)
        t, s, self.desk = self.t, self.s, win.live.engine.level
        self.going = False                  # Steam's page opens once the prices are there
        self.keys: tuple[str, ...] = ()     # … for these lines, () = all
        self.queue: list[cb.Page] = []      # pages of Steam that are still to come
        self.page_count = 0
        self.head = StrongBodyLabel("", self)
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.lines = CaptionLabel("", self)
        self.lines.setWordWrap(True)
        for part in (self.head, self.bar, self.lines):
            self.viewLayout.addWidget(part)
        self.which = ComboBox(self)
        for name in sl.GOALS:
            self.which.addItem(plain(t("lv_goal_" + name)), userData=name)
        self.which.setCurrentIndex(sl.GOALS.index(self.desk.options["lv_goal"]))
        guard_wheel(self.which)
        self.which.setMinimumWidth(260)
        self.which.currentIndexChanged.connect(lambda i: self._set("lv_goal", sl.GOALS[max(0, i)]))
        self.own = self.number("lv_own", *sl.LIMITS["lv_own"][1:])
        self.own.setAccessibleName(plain(t("lv_own")))
        self.own.valueChanged.connect(lambda _v: self.refresh())
        self.most = DecimalBox(self)
        self.most.setRange(*sl.MONEY["lv_budget"][1:])
        self.most.setValue(s.lv_budget)
        self.most.setFixedWidth(140)
        self.most.valueChanged.connect(lambda v: self._set("lv_budget", round(float(v), 2)))
        self.row(t("lv_goal"), self.which, self.own, t("lv_budget"), self.most)
        self.sum = BodyLabel("", self)
        self.sum.setWordWrap(True)
        self.viewLayout.addWidget(self.sum)

        def price(line: sl.Line) -> str:
            return money(t, self.desk, line.cost) if line.cost else ""

        def state(line: sl.Line) -> str:
            return t("lv_free") if not line.cost else t("buy_state_ready") if line.current else t("lv_old")
        self.table = self.list((
            Column(t("mk_col_game"), lambda r: r.badge.name + (" ✨" if r.badge.foil else "")),
            Column(t("lv_col_badge"), lambda r: f"{r.badge.level} → {r.badge.level + r.count}", 100, key=lambda r: r.count, right=True),
            Column("XP", lambda r: f"+{r.count * sl.BADGE_XP}", 80, key=lambda r: r.count, right=True),
            Column(t("buy_col_need"), lambda r: str(r.pieces or ""), 100, key=lambda r: r.pieces, right=True),
            Column(t("buy_col_cost"), price, 110, key=lambda r: r.cost, right=True),
            Column(t("mk_col_state"), state, 340, color=lambda r: GREEN if not r.cost else GREY if r.current else AMBER)), lambda r: r.key, multi=True)
        self.table.show_pictures(win.pictures, 0, lambda r: r.badge.appid)
        self.table.activated.connect(self.open_badge)
        self.cart_btn = self.button("buy_yes", self.cart, primary=True)
        self.price_btn = self.button("lv_prices", self.prices)
        self.look_btn = self.button("lv_look", lambda: win.live.post(self.desk.start))
        self.stop_btn = self.button("mk_stop", self.stop)
        self.button("tab_settings", self.open_options)
        self.soon = QTimer(self, singleShot=True, interval=SOON_MS)
        self.soon.timeout.connect(self.refresh)
        self.news.connect(lambda: self.soon.isActive() or self.soon.start())
        win.live.level.connect(self._level)
        self.desk.cards.changed = self._told
        win.live.post(lambda: self.desk.wake(True))
        self.refresh()

    def _told(self) -> None:
        with contextlib.suppress(RuntimeError):      # the dialog is gone
            self.news.emit()

    def _level(self, _none) -> None:
        self.refresh()

    def on_close(self) -> None:
        self.going = False
        self.win.live.level.disconnect(self._level)
        self.desk.cards.changed = lambda: None

    def open_options(self) -> None:
        self.reject()
        self.win.open_settings("level")

    def _set(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.forget_pages()
        self.refresh()

    # -- what is shown -------------------------------------------------------------------------------
    def refresh(self) -> None:
        if self.closed:
            return
        t, desk = self.t, self.desk
        plan, now, cards = desk.plan(hidden_games.TOOLS), desk.view.now, desk.deck()
        known, busy = bool(desk.view.at), cards is not None and cards.running
        self.own.setVisible(self.which.currentData() == sl.OWN)
        self.head.setText(head_text(t, desk) if known else state_text(t, desk))
        base = sl.xp_for(now.level)
        self.bar.setVisible(known)
        self.bar.setValue(round(1000 * (now.xp - base) / (sl.xp_for(now.level + 1) - base)))
        self.lines.setText("\n".join(story(t, desk, plan.goal)))
        self.lines.setVisible(known)
        self.sum.setText(plan_text(t, desk, plan))
        self.sum.setVisible(known)
        self.table.set_rows(plan.lines)
        self.status.setText("\n".join(x for x in (state_text(t, desk) if known else "", cards_text(t, cards) if cards is not None and (busy or cards.error) else "") if x))
        self.look_btn.setEnabled(not desk.view.running)
        self.price_btn.setEnabled(known and cards is not None and not busy and (bool(plan.unpriced) or not cards.fresh))
        self.stop_btn.setEnabled(busy)
        self.cart_btn.setEnabled(bool(self.queue) or not busy and any(r.cost for r in plan.lines))
        self.cart_btn.setText(mnemonic_safe(plain(
            t("buy_next", n=self.page_count - len(self.queue) + 1, total=self.page_count) if self.queue else t("buy_yes"))))
        if self.going and not busy:
            self.going = False
            if cards is not None and not cards.error:
                self._open()

    def open_badge(self, line: sl.Line) -> None:
        """Steam's page of this badge: that is where it is made."""
        cards = self.desk.deck()
        if cards is not None:
            webbrowser.open(f"{HOST}/profiles/{cards.me}/gamecards/{line.badge.appid}/" + ("?border=1" if line.badge.foil else ""))

    # -- reading and opening ---------------------------------------------------------------------------
    def stop(self) -> None:
        self.going = False
        self.desk.cards.stop()

    def forget_pages(self) -> None:
        self.queue, self.going = [], False

    def prices(self) -> None:
        self.forget_pages()
        self.desk.ask_prices(hidden_games.TOOLS)
        self.refresh()

    def cart(self) -> None:
        """One click: old prices are read again first, then comes the preview, then Steam's page."""
        if self.queue:
            self._next_page()
            return
        self.keys = tuple(r.key for r in self.table.selected())
        self._open()

    def _open(self) -> None:
        desk, t, cards = self.desk, self.t, self.desk.deck()
        plan = desk.plan(hidden_games.TOOLS)
        lines = [x for x in plan.lines if x.cost and (not self.keys or x.key in self.keys)]
        if cards is None or not lines:
            tell(self.win, t("buy_nothing"), error=True)
            return
        old = [*plan.opened, *(x.key for x in lines if not x.current)]
        if old:                                 # never by old numbers, nor before it is known what was bought last time: that would buy too many
            self.going = desk.ask_prices(hidden_games.TOOLS, keys=old)
            self.refresh()
            return
        rows = sl.basket(cards, lines)
        found = cards.pages(rows)
        text = "\n".join(f"{r.badge.name}: {n.count} × {n.card.name}  ({money(t, desk, n.cost or 0)})" for r in rows for n in r.basket)
        head = t("buy_confirm", pieces=sum(p.pieces for p in found), n=len(rows), cost=money(t, desk, sum(p.cost for p in found)))
        if len(found) > 1:
            head += "\n" + t("buy_pages", n=len(found))
        if self.preview(head + "\n\n" + t("buy_note"), text):
            self.queue, self.page_count = found, len(found)
            self._next_page()

    def preview(self, head: str, lines: str) -> bool:
        return bool(PlanDialog(self.win, self.t("lv_title"), head, lines, plain(self.t("buy_yes"))).exec())

    def _next_page(self) -> None:
        page, cards = self.queue.pop(0), self.desk.deck()
        webbrowser.open(page.url)
        if cards is not None:
            cards.note_opened(page.keys)
        tell(self.win, self.t("buy_opened"))
        self.refresh()


def open_level(win) -> LevelDialog:
    dialog = LevelDialog(win)
    show(dialog)
    return dialog


class SteamLevel(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.level
        self.look = self.button("lv_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("lv_open", lambda: open_level(self.win), FIF.CERTIFICATE))
        self.state = self.note()
        self.win.live.level.connect(lambda _none: self.sync())
        self.win.live.post(self.desk.wake)

    def sync(self) -> None:
        v = self.desk.view
        self.say(self.state, "\n".join(x for x in (head_text(self.t, self.desk) if v.at else "", state_text(self.t, self.desk)) if x))
        self.look.setEnabled(not v.running)
