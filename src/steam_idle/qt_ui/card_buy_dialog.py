"""Buy missing cards (v3.2.7): which sets on the left, the list with its cards on the right, and one button that opens Steam.

The sums and the reading are in :mod:`steam_idle.card_buy`. The page never buys: Steam's own page opens in the browser.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Iterable, Mapping, Optional

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, ComboBox, ScrollArea, StrongBodyLabel

from .. import card_buy as cb, card_round as cr, hidden_games, market as mk
from ..eta import format_eta_duration
from ..i18n import decimal_comma
from .common import DecimalBox, IntBox, apply_scrolling, guard_wheel, mnemonic_safe, plain, tell
from .market_dialog import PlanDialog
from .side_panel import CheckLine
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, cookies, show

SOON_MS = 200
ORDER_TEXTS = {cb.FEWEST: "buy_order_fewest", cb.CHEAP: "buy_order_cheap", cb.PLAYED: "cards_order_most_played", cb.NAME: "buy_order_name"}
GOAL_TEXTS = {cb.SET: "buy_goal_set", cb.LEVEL: "buy_goal_level"}
ERRORS = {"login": "mk_err_login", "limit": "mk_err_limit", "offline": "mk_err_offline", "refused": "mk_err_refused",
          "unknown": "mk_err_unknown", "changed": "mk_err_changed"}


def day(when: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(when))


def state_text(t, desk: cb.Desk, row: cb.Row) -> str:
    if row.opened and not desk.current(row):
        return t("buy_state_opened", date=day(row.opened))
    if not row.ready:
        return t("buy_state_failed" if row.key in desk.round.failed else "buy_state_soon" if desk.round.state in (cr.RUN, cr.WAIT) else "buy_state_new")
    return t("buy_state_short", n=row.nowhere) if row.nowhere else \
        t("buy_state_ready") if desk.current(row) else t("buy_state_from", date=day(desk.priced_at(row) or desk.age_from(row)))


WAITS = {cr.BUSY: "buy_all_busy", cr.OFFLINE: "mk_err_offline", cr.LOGIN: "mk_err_login", cr.FAILED: "buy_all_trouble"}


def round_text(t, desk: cb.Desk, rows: Iterable[cb.Row]) -> str:
    """How far the background is with the prices of the list, and why some are still missing."""
    info = desk.round.info(rows)
    if not info["total"] or info["state"] == cr.NEVER:
        return ""
    lines = [t("buy_all_done", done=info["done"], total=info["total"])]
    missing = info["done"] + info["failed"] < info["total"]
    if info["failed"]:
        lines.append(t("buy_all_failed", n=info["failed"]))
    if info["state"] == cr.RUN:
        lines.append(t("buy_all_run", time=format_eta_duration(t, info["left"] * 60).rstrip(".")) if missing else t("buy_all_renew"))
    elif info["state"] == cr.WAIT and info["why"] == cr.LIMIT:
        lines.append(t("buy_all_limit", time=time.strftime("%H:%M", time.localtime(info["until"]))))
    elif info["state"] == cr.WAIT and info["why"] in WAITS:
        lines.append(t(WAITS[info["why"]]))
    elif info["state"] == cr.HELD:
        lines.append(t("stopall_held"))
    elif info["state"] == cr.REST:
        lines.append(t("buy_all_rest", button=plain(t("buy_prices"))))
    elif info["state"] == cr.OFF:
        lines.append(t("buy_all_off"))
    return " ".join(lines)


def gain_text(t, desk: cb.Desk, rows: Iterable[cb.Row], level: Any) -> str:
    """v4.0.1: the way to the next Steam level, what the whole list would bring, and what comes for nothing. ``level``: the LevelDesk."""
    comma = decimal_comma(t.language)

    def big(number: int) -> str:
        return f"{number:,}".replace(",", ".") if comma else f"{number:,}"
    g = desk.gain(rows)
    steam = level.with_more(hidden_games.TOOLS, g["xp"]) if level is not None else None
    lines = []
    if steam is not None:
        lines.append(t("buy_gain_next_open", left=big(steam["left"]), next=steam["next"], need=steam["badges"]) if steam["cost"] is None else
                     t("buy_gain_next", left=big(steam["left"]), next=steam["next"], need=steam["badges"], cost=desk.money(steam["cost"], comma)))
    if g["sets"]:
        cost = desk.money(g["cost"], comma)
        cost = cost if not g["open"] else f"{cost} + ?" if g["cost"] else "?"      # a part of the prices is not the price
        whole = [t("buy_gain_all", sets=big(g["sets"]), xp=big(g["xp"]), cost=cost)]
        if steam is not None and steam["reaches"] > steam["level"]:
            whole.append(t("buy_gain_reach", level=steam["reaches"]))
        whole += [t(key, n=big(g[n])) for key, n in (("buy_gain_open", "open"), ("buy_gain_short", "short")) if g[n]]
        lines.append(" ".join(whole))
    if g["made"]:
        lines.append(t("buy_gain_made", n=big(g["made"]), xp=big(g["made_xp"])))
    if g["cards"]:
        lines.append(" ".join([t("buy_gain_drops", cards=big(g["cards"]), games=big(g["games"])),
                               *([t("buy_gain_full", n=big(g["full"]), xp=big(g["full_xp"]))] if g["full"] else [])]))
    return "\n".join(lines)


def status_text(t, desk: cb.Desk) -> str:
    if desk.wait:
        return t("mk_waiting", minutes=desk.wait)
    if desk.running:
        return t("buy_reading", done=desk.done, total=desk.total) if desk.total else t("mk_loading")
    lines = [t(ERRORS[desk.error])] if desk.error else []
    if desk.book.badges_time:
        lines.append(t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(desk.book.badges_time))))
    return "\n".join(lines)


class CardBuyDialog(ToolDialog):
    news = Signal()             # from the reading thread

    def __init__(self, win, desk: cb.Desk) -> None:
        super().__init__(win, "buy_title", "buy_hint", 1380, 820)
        self.desk = desk
        self.comma = decimal_comma(self.t.language)
        self.going = False                  # the basket opens once the prices are there
        self.wanted: tuple[str, ...] = ()   # … of these sets, () = the suggestion
        self.queue: list[cb.Page] = []      # pages of Steam that are still to come
        self.page_count = 0
        self.boxes: dict[str, QWidget] = {}
        body = QHBoxLayout()
        body.setSpacing(20)
        body.addWidget(self._options(), 0)
        body.addLayout(self._lists(), 1)
        self.viewLayout.addLayout(body, 1)
        self.viewLayout.addWidget(self.status)
        self.cart_btn = self.button("buy_cart", self.cart, primary=True)
        self.price_btn = self.button("buy_prices", self.prices)
        self.load_btn = self.button("buy_load", self.load)
        self.stop_btn = self.button("mk_stop", self.stop)
        self.button("tab_settings", self.open_options)
        self.soon = QTimer(self, singleShot=True, interval=SOON_MS)
        self.soon.timeout.connect(self.refresh)
        self.news.connect(lambda: self.soon.isActive() or self.soon.start())
        win.live.engine.card_buy.changed = self._told
        self.level = win.live.engine.level
        win.live.level.connect(self._level)
        self.level.wake(True)                # the lines about the next level need it
        self.refresh()
        if desk.options["buy_open"] and not desk.fresh:
            desk.load()

    def _told(self) -> None:
        with contextlib.suppress(RuntimeError):      # the dialog is gone
            self.news.emit()

    def on_close(self) -> None:
        self.going = False
        self.win.live.engine.card_buy.changed = lambda: None
        self.win.live.level.disconnect(self._level)

    def _level(self, _none) -> None:
        self._told()

    def open_options(self) -> None:
        self.reject()
        self.win.open_settings("buy")

    # -- the options -----------------------------------------------------------------------------
    def _options(self) -> QWidget:
        area = ScrollArea(self)
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setFixedWidth(400)
        inner = QWidget(area)
        self.side = QVBoxLayout(inner)
        self.side.setContentsMargins(0, 0, 14, 0)
        self.side.setSpacing(8)
        self._choice("buy_goal", GOAL_TEXTS)
        self._number("buy_level")
        self._number("buy_min_have")
        self._number("buy_min_share", 5)
        self._decimal("buy_min_hours", 1, 1.0)
        self._number("buy_max_sets")
        self._choice("buy_order", ORDER_TEXTS)
        self._decimal("buy_max_card", 2, 0.05)
        self._decimal("buy_max_set", 2, 0.5)
        self._decimal("buy_budget", 2, 1.0)
        for key in ("buy_foil", "buy_skip_drops"):
            tick = self.boxes[key] = CheckLine(plain(self.t(key)), inner)
            tick.show_value(getattr(self.s, key))
            tick.changed.connect(lambda on, k=key: self._set(k, bool(on)))
            self.side.addWidget(tick)
        self.side.addStretch(1)
        area.setWidget(inner)
        area.enableTransparentBackground()       # only works once the content is there
        apply_scrolling(self.s, area.scrollDelagate, area)
        return area

    def _set(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.forget_pages()
        self.refresh()

    def _line(self, key: str, part: QWidget) -> None:
        text = plain(self.t(key)).rstrip(" :：")
        line, label = QHBoxLayout(), BodyLabel(text, self)
        label.setWordWrap(True)
        part.setAccessibleName(text)
        part.setFixedWidth(140 if not isinstance(part, ComboBox) else 290 if key == "buy_goal" else 215)
        line.addWidget(label, 1)
        line.addWidget(part)
        self.side.addLayout(line)
        self.boxes[key] = part

    def _choice(self, key: str, texts: Mapping[str, str]) -> None:
        box, values = ComboBox(self), tuple(texts)
        box.addItems([plain(self.t(text)) for text in texts.values()])
        box.setCurrentIndex(values.index(self.desk.options[key]))
        guard_wheel(box)
        box.currentIndexChanged.connect(lambda i: self._set(key, values[max(0, i)]))
        self._line(key, box)

    def _number(self, key: str, step: int = 1) -> None:
        box = IntBox(self)
        box.setRange(*cb.RANGES[key])
        box.setSingleStep(step)
        box.setValue(int(getattr(self.s, key)))
        box.valueChanged.connect(lambda v: self._set(key, int(v)))
        self._line(key, box)

    def _decimal(self, key: str, digits: int, step: float) -> None:
        box = DecimalBox(self, digits)
        box.setRange(*cb.RANGES[key])
        box.setSingleStep(step)
        box.setValue(float(getattr(self.s, key)))
        box.valueChanged.connect(lambda v: self._set(key, float(v)))
        self._line(key, box)

    # -- the lists -------------------------------------------------------------------------------
    def _lists(self) -> QVBoxLayout:
        t, desk, lay = self.t, self.desk, QVBoxLayout()
        lay.setSpacing(6)
        self.sum = StrongBodyLabel("", self)
        self.sum.setWordWrap(True)
        lay.addWidget(self.sum)
        self.gain = CaptionLabel("", self)
        self.gain.setWordWrap(True)
        lay.addWidget(self.gain)

        def hours(r: cb.Row) -> str:
            text = "" if r.hours is None else f"{r.hours:.1f}"
            return text.replace(".", ",") if self.comma else text

        def tint(r: cb.Row) -> str:
            return AMBER if r.nowhere else GREEN if desk.current(r) else GREY
        self.table = ListTable((
            Column(t("mk_col_game"), lambda r: r.badge.name),
            Column(t("mk_col_level"), lambda r: f"{r.badge.level} / {r.target}", 72, key=lambda r: r.badge.level, right=True, search=False),
            Column(t("mk_col_set"), lambda r: f"{r.badge.have} / {r.badge.total}", 82, key=lambda r: r.badge.missing, right=True, search=False),
            Column(t("cards_col_hours"), hours, 82, key=lambda r: r.hours or 0.0, right=True, search=False),
            Column(t("buy_col_need"), lambda r: "" if r.pieces is None else str(r.pieces), 98, key=lambda r: r.pieces or 0, right=True,
                   search=False),
            Column(t("buy_col_cost"), lambda r: "" if r.cost is None else desk.money(r.cost, self.comma), 104,
                   key=lambda r: -1 if r.cost is None else r.cost, right=True, search=False),
            Column("XP", lambda r: f"+{r.xp}", 66, key=lambda r: r.xp, right=True, search=False),
            Column(t("mk_col_state"), lambda r: state_text(t, desk, r), 170, color=tint, search=False)),
            lambda r: r.key, t, self, multi=True)
        self.table.show_pictures(self.win.pictures, 0, lambda r: r.appid)
        self.cards = ListTable((
            Column(t("mk_kind_card"), lambda n: n.card.name),
            Column(t("buy_col_owned"), lambda n: str(n.card.owned), 100, key=lambda n: n.card.owned, right=True),
            Column(t("buy_col_need"), lambda n: str(n.count), 110, key=lambda n: n.count, right=True),
            Column(t("buy_col_cost"), lambda n: desk.money(n.cost, self.comma) if n.on_sale else t("buy_gone") if n.count and (
                n.card.gone or n.offers is not None) else "", 150, key=lambda n: n.cost or 0, right=True)),
            lambda n: n.card.name, t, self, search=False)
        self.cards.setMaximumHeight(230)
        self.cards.activated.connect(lambda n: webbrowser.open(mk.market_url(n.card.hash_name)) if n.card.hash_name else None)
        for table in (self.table, self.cards):
            table.apply_look(self.s)
            lay.addWidget(table, 1)
        self.table.table.selectionModel().selectionChanged.connect(lambda *_a: self._picked())
        self.note = CaptionLabel(t("buy_note"), self)
        self.note.setWordWrap(True)
        lay.addWidget(self.note)
        return lay

    def refresh(self) -> None:
        if self.closed:
            return
        t, desk = self.t, self.desk
        rows = desk.rows()
        self.table.set_rows(rows)
        self.status.setText("\n".join(filter(None, (status_text(t, desk), round_text(t, desk, rows)))))
        text = gain_text(t, desk, rows, self.level) if desk.book.badges_time else ""
        self.gain.setText(text)
        self.gain.setVisible(bool(text))
        if not desk.running and not rows:
            hours_unknown = self.s.buy_min_hours and not any(r.hours is not None for r in desk.every())
            text = "buy_never" if not desk.book.badges_time else "buy_library" if hours_unknown else "buy_none"
            self.sum.setText(t(text))
        self._picked()
        if self.going and not desk.running:
            self.going = False
            if not desk.error:
                self._open()

    def _picked(self) -> None:
        if self.closed:
            return
        t, desk, busy = self.t, self.desk, self.desk.running
        chosen, rows = self.table.selected(), self.table.model.rows()
        self.cards.setVisible(len(chosen) == 1 and bool(chosen[0].needs))
        self.cards.set_rows(chosen[0].needs if len(chosen) == 1 else ())
        if rows:
            n, pieces, cost = cb.totals(chosen or desk.suggested())
            self.sum.setText(t("buy_picked" if chosen else "buy_sum", sets=len(rows), n=n, pieces="?" if pieces is None else pieces,
                               cost="?" if cost is None else desk.money(cost, self.comma)))
        for btn in (self.cart_btn, self.price_btn):
            btn.setEnabled(bool(rows) and not busy or bool(self.queue) and btn is self.cart_btn)
        self.load_btn.setEnabled(not busy)
        self.stop_btn.setEnabled(busy or desk.round.state in (cr.RUN, cr.WAIT))
        self.cart_btn.setText(mnemonic_safe(plain(
            t("buy_next", n=self.page_count - len(self.queue) + 1, total=self.page_count) if self.queue else t("buy_cart"))))

    # -- reading and opening ----------------------------------------------------------------------
    def stop(self) -> None:
        self.going = False
        self.desk.rest()

    def load(self) -> None:
        self.desk.round.resume()
        self.desk.load()

    def forget_pages(self) -> None:
        self.queue, self.going = [], False

    def rows_wanted(self) -> list[cb.Row]:
        return self.desk.chosen(self.wanted) if self.wanted else self.desk.suggested()

    def prices(self) -> None:
        self.forget_pages()
        self.desk.round.resume()
        self.desk.ask_prices(r.key for r in self.table.selected() or self.desk.suggested())

    def cart(self) -> None:
        """One click: missing prices are read first, then comes the preview, then Steam's page."""
        if self.queue:
            self._next_page()
            return
        self.wanted = tuple(r.key for r in self.table.selected())
        self._open()

    def _open(self) -> None:
        desk, t = self.desk, self.t
        rows = self.rows_wanted()
        old = [r.key for r in rows if not desk.current(r)]
        if old:                                 # never by old numbers: that would buy too many
            self.going = desk.ask_prices(old)
            return
        found = desk.pages(rows)
        if not found:
            tell(self.win, t("buy_nothing"), error=True)
            return
        lines = [f"{r.badge.name}: {n.count} × {n.card.name}  ({desk.money(n.cost, self.comma)})" for r in rows for n in r.basket]
        head = t("buy_confirm", pieces=sum(p.pieces for p in found), n=sum(bool(r.basket) for r in rows),
                 cost=desk.money(sum(p.cost for p in found), self.comma))
        if len(found) > 1:
            head += "\n" + t("buy_pages", n=len(found))
        if self.preview(head + "\n\n" + t("buy_note"), "\n".join(lines)):
            self.queue, self.page_count = found, len(found)
            self._next_page()

    def preview(self, head: str, lines: str) -> bool:
        return bool(PlanDialog(self.win, self.t("buy_title"), head, lines, plain(self.t("buy_yes"))).exec())

    def _next_page(self) -> None:
        page = self.queue.pop(0)
        webbrowser.open(page.url)
        self.desk.note_opened(page.keys)
        tell(self.win, self.t("buy_opened"))
        self._picked()


def open_card_buy(win) -> Optional[CardBuyDialog]:
    desk = win.live.engine.card_buy.get() if cookies(win) else None
    if desk is None:
        return None
    dialog = CardBuyDialog(win, desk)
    show(dialog)
    return dialog
