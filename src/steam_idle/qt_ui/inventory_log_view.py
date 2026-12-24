"""What lay in the inventory and when (v4.7.8): the view of all things and the page of a single one.

The lines come from :mod:`steam_idle.inventory_log`, always read on a thread.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QDate, QDateTime, QLocale
from PySide6.QtWidgets import QFileDialog, QStackedWidget, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CalendarPicker, CaptionLabel, ComboBox, FluentIcon as FIF, PrimaryPushButton, TransparentPushButton

from .. import inventory as inv, inventory_log as il, market as mk
from ..engine_catalog import num
from .common import flow_row, guard_wheel, in_background, mnemonic_safe, plain, show_path, tell
from .price_chart import PriceChart, span_box
from .side_panel import name_of
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog

COLORS = {"start": GREY, "new": GREEN, "more": GREEN, "less": AMBER, "gone": RED, "price": ""}
KINDS = {"il_show_all": il.EVENTS, "il_show_counts": tuple(e for e in il.EVENTS if e != "price"),
         "il_show_prices": ("price",)}


def keep_name(t: Callable[..., str], choice: str) -> str:
    return plain(t("ph_span_all") if choice == il.ALL else t("il_keep_" + choice) if choice in (il.OFF, il.OWN)
                 else t("il_span_" + choice))


class Words:
    """How times, prices and changes are written."""

    def __init__(self, t: Callable[..., str]) -> None:
        self.t, self.locale = t, QLocale(t.language.replace("-", "_"))

    def date(self, moment: float) -> str:
        return self.locale.toString(QDateTime.fromSecsSinceEpoch(int(moment)).date(), QLocale.FormatType.ShortFormat)

    def when(self, moment: float) -> str:
        return self.locale.toString(QDateTime.fromSecsSinceEpoch(int(moment)), QLocale.FormatType.ShortFormat)

    def money(self, cents: Optional[int], currency: int) -> str:
        return mk.money_text(cents, currency, self.t("mk_comma") == ",") if cents else "–"

    def step(self, e: il.Event) -> str:
        """From what to what."""
        before, after = e.before, e.after
        if e.what == "price":
            old = self.money(before.price, before.currency) if before is not None else "–"
            return f"{old} → {self.money(after.price, after.currency)}"
        return f"{before.count if before is not None else 0} → {after.count}" if e.what != "start" else str(after.count)

    def difference(self, e: il.Event) -> str:
        before, after = e.before, e.after
        if e.what == "start" or before is None:
            return "" if e.what == "start" else f"+{after.count}"
        if e.what != "price":
            return f"{after.count - before.count:+d}"
        if not before.price or not after.price or before.currency != after.currency:
            return ""
        return f"{100 * (after.price - before.price) / before.price:+.0f} %"


def event_columns(t: Callable[..., str], words: Words, whole: bool) -> list[Column]:
    """``whole``: for every thing, with its name; otherwise the list is about one."""
    out = [Column(plain(t("inv_col_time")), lambda e: words.when(e.time), 158, key=lambda e: e.time)]
    if whole:
        out.append(Column(plain(t("mk_col_name")), lambda e: e.entry.name))
    out += [Column(plain(t("il_col_what")), lambda e: plain(t("il_ev_" + e.what)), 132, color=lambda e: COLORS[e.what]),
            Column(plain(t("il_col_step")), words.step, 196 if whole else 0),
            Column(plain(t("mc_col_change")), words.difference, 84, right=True,
                   color=lambda e: "" if not (d := words.difference(e)) else RED if d.startswith("-") else GREEN)]
    if whole:
        out.append(Column(plain(t("mk_col_game")), lambda e: e.entry.game, 150))
    if not whole:
        out += [Column(plain(t("mk_col_count")), lambda e: num(t, e.after.count), 80, key=lambda e: e.after.count, right=True),
                Column(plain(t("il_ev_price")), lambda e: words.money(e.after.price, e.after.currency), 110,
                       key=lambda e: e.after.price, right=True),
                Column(plain(t("inv_col_total")), lambda e: words.money(e.after.price * e.after.count, e.after.currency), 110,
                       key=lambda e: e.after.price * e.after.count, right=True)]
    return out


class LogView(QWidget):
    """Every change of the inventory, or how it looked on a day."""

    def __init__(self, page) -> None:
        super().__init__(page)
        self.page, self.t = page, page.t
        t = self.t
        self.words = Words(t)
        self.entries: list[il.Entry] = []
        self.read = 0.0
        self.known = False              # the first answer of the database is there
        self._busy = self._again = False
        self._asked = 0                 # answers for an account that is not shown any more are thrown away
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        self.bar = QWidget(self)
        row = flow_row()
        self.mode = self._box(("il_mode_changes", "il_mode_day"), self._moded)
        self.span = span_box(self, t, page.win.settings.inventory_chart_days, self.pick)
        self.kinds = self._box(KINDS, lambda: self.show_rows())
        self.day = CalendarPicker(self)
        self.day.setAccessibleName(name_of(t, "il_mode_day"))
        self.day.setDate(QDate.currentDate())
        self.day.dateChanged.connect(lambda _d: self.show_rows())
        for part in (self.mode, self.span, self.kinds, self.day):
            row.addWidget(part)
        self.bar.setLayout(row)
        lay.addWidget(self.bar)
        self.numbers = CaptionLabel("", self)
        self.numbers.setWordWrap(True)
        lay.addWidget(self.numbers)
        self.start = PrimaryPushButton(mnemonic_safe(plain(t("il_switch_on"))), self)
        self.start.clicked.connect(lambda _c=False: page.panel.change("inventory_log_keep", il.ALL))
        self.start.setSizePolicy(self.start.sizePolicy().Policy.Maximum, self.start.sizePolicy().Policy.Fixed)
        lay.addWidget(self.start)
        self.options = TransparentPushButton(FIF.SAVE, mnemonic_safe(plain(t("cache_jump"))), self)
        self.options.clicked.connect(lambda _c=False: page.win.open_settings("cache", "inv_log"))
        self.options.setSizePolicy(self.options.sizePolicy().Policy.Maximum, self.options.sizePolicy().Policy.Fixed)
        lay.addWidget(self.options)
        self.stack = QStackedWidget(self)
        self.changes = ListTable(event_columns(t, self.words, True), lambda e: (e.entry.key, e.time), t, self)
        self.state = ListTable((
            Column(plain(t("mk_col_name")), lambda x: x[0].name), Column(plain(t("mk_col_game")), lambda x: x[0].game, 170),
            Column(plain(t("mk_col_count")), lambda x: num(t, x[1].count), 90, key=lambda x: x[1].count, right=True),
            Column(plain(t("il_ev_price")), lambda x: self.words.money(x[1].price, x[1].currency), 120,
                   key=lambda x: x[1].price, right=True),
            Column(plain(t("inv_col_total")), lambda x: self.words.money(x[1].price * x[1].count, x[1].currency), 120,
                   key=lambda x: x[1].price * x[1].count, right=True)), lambda x: x[0].key, t, self)
        for table, app, entry in ((self.changes, lambda e: e.entry.app, lambda e: e.entry),
                                  (self.state, lambda x: x[0].app, lambda x: x[0])):
            table.show_pictures(page.win.pictures, 1 if table is self.changes else 0, app)
            table.activated.connect(lambda x, of=entry: page.show_log(of(x).key, of(x).name))
            self.stack.addWidget(table)
        lay.addWidget(self.stack, 1)
        self.rest = QWidget(self)       # without a list the text stays at the top
        lay.addWidget(self.rest, 1)
        self._moded()

    def _box(self, keys: Iterable[str], fn: Callable[[], Any]) -> ComboBox:
        box = ComboBox(self)
        box.addItems([plain(self.t(k)) for k in keys])
        box.setCurrentIndex(0)
        box.currentIndexChanged.connect(lambda _i: fn())
        guard_wheel(box)
        return box

    def apply_look(self, settings) -> None:
        for table in (self.changes, self.state):
            table.apply_look(settings)

    @property
    def by_day(self) -> bool:
        return self.mode.currentIndex() == 1

    def _moded(self) -> None:
        self.span.setHidden(self.by_day)
        self.kinds.setHidden(self.by_day)
        self.day.setVisible(self.by_day)
        self.stack.setCurrentIndex(int(self.by_day))
        self.show_rows()

    def pick(self, days: int) -> None:
        self.page.win.set_option("inventory_chart_days", days)
        self.show_rows()

    def forget(self) -> None:
        self._asked += 1
        self._busy = self._again = self.known = False
        self.entries, self.read = [], 0.0

    def refresh(self) -> None:
        """Read again, on a thread; what is there stays on the screen until then."""
        self.span.show_days(self.page.win.settings.inventory_chart_days)
        desk = self.page.desk
        if desk is None:
            self.forget()
            self.show_rows()
            return
        if desk.busy and self.known:        # the lines are only written at the end
            return
        if self._busy:
            self._again = True
            return
        self._busy, asked, log, me = True, self._asked, desk.logbook, desk.client.steamid
        in_background(self, lambda: (log.entries(me), log.last_read(me)), lambda got: self._answered(asked, got))

    def _answered(self, asked: int, got: Any) -> None:
        if asked != self._asked:
            return
        self._busy, again, self._again = False, self._again, False
        if isinstance(got, Exception):
            tell(self.page.win, str(got), error=True)
        else:
            (self.entries, self.read), self.known = got, True
        self.show_rows()
        if again:
            self.refresh()

    def show_rows(self) -> None:
        t, words, game = self.t, self.words, self.page.panel.wanted.game if hasattr(self.page, "panel") else ""
        on = il.rules_from(inv.options_from(self.page.win.settings)).on
        entries = [e for e in self.entries if not game or e.game == game]
        self.start.setVisible(not on)
        self.bar.setVisible(bool(self.entries))
        self.stack.setVisible(bool(self.entries))
        self.rest.setHidden(bool(self.entries))
        if not self.entries:
            self.numbers.setText(t("il_off") if not on else t("il_wait") if self.known else "")
            return
        since = t("il_since", date=words.date(il.begin(self.entries)),
                  time=words.when(self.read) if self.read else "–")
        if not self.by_day:
            span = self.page.win.settings.inventory_chart_days
            rows = il.events(entries, time.time() - span * il.DAY if span else 0.0,
                             tuple(KINDS.values())[max(0, self.kinds.currentIndex())])
            self.changes.set_rows(rows)
            self.numbers.setText(f"{t('il_count', n=num(t, len(rows)))} · {since}" if rows else f"{t('il_none')} · {since}")
            return
        day = self.day.getDate()
        found = il.state_at(entries, il.evening(day.year(), day.month(), day.day()))
        self.state.set_rows(found)
        desk = self.page.desk
        currency = desk.currency if desk is not None else 0
        value = sum(p.price * p.count for _e, p in found if p.currency == currency)
        self.numbers.setText(f"{t('il_day', pieces=num(t, sum(p.count for _e, p in found)), lines=num(t, len(found)), value=words.money(value, currency))} · {since}"
                             if found else f"{t('il_day_none')} · {since}")


class LogDialog(ToolDialog):
    """How many of one thing there were and what it cost, line by line."""

    def __init__(self, page, key: str, name: str) -> None:
        super().__init__(page.win, name, width=940, height=640)
        self.page, self.key, self.name = page, key, name
        self.log, self.me = page.desk.logbook, page.desk.client.steamid
        self.words, self.entry = Words(self.t), None
        t = self.t
        self.span = span_box(self, t, self.s.inventory_chart_days, self.pick)
        self.keep = ComboBox(self)
        self.keep.addItems([t("il_like_all", value=keep_name(t, self.s.inventory_log_keep)) if k == il.LIKE_ALL
                            else keep_name(t, k) for k in il.ITEM_KEEPS])
        self.keep.setAccessibleName(plain(t("il_keep_this")))
        self.show_keep()
        self.keep.currentIndexChanged.connect(lambda i: page.keep_item(key, il.ITEM_KEEPS[i], self.show_keep))
        guard_wheel(self.keep)
        self.keep_row = QWidget(self)
        row = flow_row()
        row.addWidget(self.span)
        row.addWidget(BodyLabel(plain(t("il_keep_this")), self))
        row.addWidget(self.keep)
        self.keep_row.setLayout(row)
        self.viewLayout.addWidget(self.keep_row)
        self.numbers = CaptionLabel("", self)
        self.numbers.setWordWrap(True)
        self.viewLayout.addWidget(self.numbers)
        self.chart = PriceChart(t.language, self)
        self.chart.setMinimumHeight(170)
        self.viewLayout.addWidget(self.chart, 1)
        self.table = self.list(event_columns(t, self.words, False), lambda e: e.time)
        self.save = self.button("ss_export", self.export)
        self.button("ph_title", lambda: page.show_history(key, name))
        self.read()

    def show_keep(self) -> None:
        self.keep.blockSignals(True)
        self.keep.setCurrentIndex(il.ITEM_KEEPS.index(self.s.inventory_log_items.get(self.key, il.LIKE_ALL)))
        self.keep.blockSignals(False)

    def read(self) -> None:
        in_background(self, lambda: self.log.entry(self.me, self.key), self._answered)

    def _answered(self, got: Any) -> None:
        if self.closed:
            return
        if isinstance(got, Exception):
            self.status.setText(str(got))
            return
        self.entry = got
        self.show_entry()

    def pick(self, days: int) -> None:
        self.win.set_option("inventory_chart_days", days)
        self.show_entry()

    def rows(self) -> list[il.Event]:
        span = self.s.inventory_chart_days
        return il.events([self.entry] if self.entry else [], time.time() - span * il.DAY if span else 0.0)

    def show_entry(self) -> None:
        t, entry, words = self.t, self.entry, self.words
        rows = self.rows()
        self.table.set_rows(rows)
        self.save.setEnabled(entry is not None)
        if entry is None:
            on = il.rules_from(inv.options_from(self.s)).keep(self.key) is not None
            self.numbers.setText(t("il_wait" if on else "il_off_one"))
            self.chart.set_points([])
            return
        today, last = il.local_day(time.time()), entry.points[-1]
        span = self.s.inventory_chart_days
        days = il.daily(entry, today - span if span else 0, today, last.currency)
        priced = any(price for _d, price, _n in days)
        if priced:
            self.chart.money = lambda cents: words.money(cents, last.currency)
            self.chart.tip = lambda _d, cents, n: f"{words.money(cents, last.currency)} · {t('ph_pieces', n=num(t, n))}"
            points = [d for d in days if d[1]]
        else:                               # no price known: the line is the number of pieces
            self.chart.money = lambda n: num(t, n)
            self.chart.tip = lambda _d, n, _z: t("ph_pieces", n=num(t, n))
            points = [(d, n, 0) for d, _price, n in days]
        self.chart.set_points(points)
        counts = [n for _d, _p, n in days]
        self.numbers.setText(t("il_numbers", n=num(t, last.count), high=num(t, max(counts)), low=num(t, min(counts)),
                               price=words.money(last.price, last.currency), date=words.date(entry.points[0].time)))
        self.status.setText("" if rows else t("il_none"))

    def export(self) -> None:
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), "steam-item-history.csv",
                                                    "CSV (*.csv)")
        if target and self.entry is not None:
            columns = self.table.model.columns
            rows = [tuple(c.text(e) for c in columns) for e in il.events([self.entry])]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception)
                          else show_path(self.win, Path(target)))
