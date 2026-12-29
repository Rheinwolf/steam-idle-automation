"""All open trading cards in one sweep (v3.0.4): the options on the left, games and arrived cards on the right.

The work itself is in :mod:`steam_idle.card_farming` and :mod:`steam_idle.engine_extras`.
"""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any

from PySide6.QtCore import QDateTime, QLocale, Qt, QTimer
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, ComboBox, ScrollArea, StrongBodyLabel

from .. import card_farming as cf, hidden_games
from ..eta import format_eta_duration
from ..i18n import decimal_comma
from .common import DecimalBox, IntBox, apply_scrolling, guard_wheel, locale_of, plain
from .side_panel import CheckLine, Fold, name_of
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, cookies, show

TICK_MS = 10_000            # how often the times on the right count down


def _num(t, text: str) -> str:
    return text.replace(".", ",") if decimal_comma(t.language) else text


def state_text(t, g: cf.CardGame, st: Any) -> str:
    """When the next card of a game comes, or why it does not come yet."""
    if g.appid not in st.running:
        return t("cards_state_wait") if st.on else ""
    p = st.progress.get(g.appid, cf.Progress())
    if p.warm is not None:
        return t("cards_state_warm", time=format_eta_duration(t, p.warm * 60))
    if p.next is None:
        return t("cards_state_wait")
    return t("cards_state_next", time=format_eta_duration(t, p.next * 60)) if p.next >= 1 else t("cards_state_soon")


def summary(t, st: Any) -> str:
    """One line about the whole sweep."""
    if st.loading:
        return t("cards_loading")
    if not st.games:
        return st.error or t("cards_none")
    parts = [t("cards_sum", games=len(st.games), drops=st.drops)]
    if st.minutes:
        parts.append(t("cards_sum_time", time=format_eta_duration(t, st.minutes * 60)))
    if st.on and st.now:
        parts.append(t("cards_sum_now", n=st.now))
    if st.paused:
        parts.append(t("cards_sum_paused"))
    return (st.error + "\n" if st.error else "") + " · ".join(parts)


class CardsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "cards_title", "cards_hint", 1200, 740)
        t = self.t
        self.st: Any = None
        self.locale_ = locale_of(t.language)
        self.sum = StrongBodyLabel("", self)
        self.sum.setWordWrap(True)
        self.viewLayout.addWidget(self.sum)
        body = QHBoxLayout()
        body.setSpacing(20)
        body.addWidget(self._options(), 0)
        body.addLayout(self._lists(), 1)
        self.viewLayout.addLayout(body, 1)
        self.viewLayout.addWidget(self.status)
        self.start_btn = self.button("cards_start", self.start, primary=True)
        self.stop_btn = self.button("cards_stop", lambda: win.live.post(win.live.engine.stop_cards_by_hand))
        self.reload_btn = self.button("lic_reload", lambda: win.live.post(win.live.engine.load_cards))
        self.timer = QTimer(self, interval=TICK_MS)
        self.timer.timeout.connect(self.ask)
        self.timer.start()
        win.live.cards.connect(self.show_status)
        self._explain()
        win.live.call(win.live.engine.card_status, self, self._first)

    # -- the options -----------------------------------------------------------------------------
    def _options(self) -> QWidget:
        area = ScrollArea(self)
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setFixedWidth(430)
        inner = QWidget(area)
        lay = QVBoxLayout(inner)
        lay.setContentsMargins(0, 0, 14, 0)
        lay.setSpacing(6)
        self.boxes: dict[str, QWidget] = {}
        self._combo(lay, "cards_mode", cf.MODES, "cards_mode_")
        self.mode_tip = CaptionLabel("", inner)
        self.mode_tip.setWordWrap(True)
        lay.addWidget(self.mode_tip)
        self._combo(lay, "cards_order", cf.ORDERS, "cards_order_")
        self._combo(lay, "cards_tell", cf.TELL, "cards_tell_")
        hold = self.boxes["cards_hold_others"] = CheckLine(plain(self.t("cards_hold_others")), inner)
        hold.show_value(self.s.cards_hold_others)
        hold.changed.connect(lambda on: self._set("cards_hold_others", bool(on)))
        lay.addWidget(hold)
        watch = self.boxes["cw_on"] = CheckLine(plain(self.t("cw_on")), inner)       # v3.3.1, its other options are in the settings
        watch.setToolTip(plain(self.t("cw_hint")))
        watch.show_value(self.s.cw_on)
        watch.changed.connect(lambda on: self._set("cw_on", bool(on)))
        lay.addWidget(watch)
        self.watch_tip = CaptionLabel("", inner)
        self.watch_tip.setWordWrap(True)
        lay.addWidget(self.watch_tip)
        self.more = Fold(name_of(self.t, "pace_advanced"), inner)
        self.more.toggled.connect(self.more.set_open)
        lay.addWidget(self.more)
        never = self.t("cards_tell_off")
        self._decimal("cards_sweep_hours", cf.WARMUP_MAX_HOURS)
        self._number("cards_quick_minutes", 0, cf.QUICK_MAX, 1, never)
        self._number("cards_check_minutes", cf.MIN_CHECK_MINUTES, cf.MAX_CHECK_MINUTES, 5)
        self._decimal("cards_skip_hours", cf.SKIP_MAX_HOURS, never)
        self._number("cards_parallel", 1, cf.MAX_GAMES)
        self._decimal("cards_warmup_hours", cf.WARMUP_MAX_HOURS)
        self._number("cards_warmup_parallel", 1, cf.MAX_GAMES)
        lay.addStretch(1)
        area.setWidget(inner)
        area.enableTransparentBackground()       # only works once the content is there
        apply_scrolling(self.s, area.scrollDelagate, area)
        return area

    def _set(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.win.flush()
        self._explain()
        self.ask()

    def _line(self, lay: QVBoxLayout, key: str, part: QWidget) -> None:
        text = plain(self.t(key)).rstrip(" :：")
        line, label = QHBoxLayout(), BodyLabel(text, self)
        label.setWordWrap(True)
        part.setAccessibleName(text)
        part.setFixedWidth(250 if isinstance(part, ComboBox) else 170)
        line.addWidget(label, 1)
        line.addWidget(part)
        lay.addLayout(line)
        self.boxes[key] = part

    def _combo(self, lay: QVBoxLayout, key: str, values: tuple[str, ...], prefix: str) -> None:
        box, now = ComboBox(self), getattr(self.s, key)
        box.addItems([plain(self.t(prefix + v)) for v in values])
        box.setCurrentIndex(values.index(now) if now in values else 0)
        guard_wheel(box)
        box.currentIndexChanged.connect(lambda i: self._set(key, values[max(0, i)]))
        self._line(lay, key, box)

    def _number(self, key: str, low: int, high: int, step: int = 1, zero: str = "") -> None:
        box = IntBox(self)
        box.setRange(low, high)
        box.setSingleStep(step)
        box.setSpecialValueText(zero)
        box.setValue(int(getattr(self.s, key)))
        box.valueChanged.connect(lambda v: self._set(key, int(v)))
        self._line(self.more.lay, key, box)

    def _decimal(self, key: str, high: float, zero: str = "") -> None:
        box = DecimalBox(self, 1)
        box.setRange(0, high)
        box.setSingleStep(0.5)
        box.setSpecialValueText(zero)
        box.setValue(float(getattr(self.s, key)))
        box.valueChanged.connect(lambda v: self._set(key, float(v)))
        self._line(self.more.lay, key, box)

    def _explain(self) -> None:
        """What the chosen way does, and which numbers belong to it."""
        mode = self.s.cards_mode
        self.mode_tip.setText(self.t(f"cards_mode_{mode}_tip", hours=_num(self.t, f"{self.s.cards_sweep_hours:g}")))
        self.boxes["cards_sweep_hours"].setEnabled(mode == cf.SWEEP)
        for key in ("cards_parallel", "cards_warmup_hours", "cards_warmup_parallel"):
            self.boxes[key].setEnabled(mode == cf.OWN)

    # -- the lists -------------------------------------------------------------------------------
    def _lists(self) -> QVBoxLayout:
        t, lay = self.t, QVBoxLayout()
        lay.setSpacing(6)
        self.table = ListTable((
            Column(t("cards_col_name"), lambda g: g.name),
            Column(t("cards_col_drops"), lambda g: str(g.drops), 130, key=lambda g: g.drops, right=True),
            Column(t("cards_col_hours"), lambda g: _num(t, f"{g.hours:.1f}"), 80, key=lambda g: g.hours, right=True),
            Column("", lambda g: state_text(t, g, self.st) if self.st else "", 290,
                   color=lambda g: GREY if not self.st or g.appid not in self.st.running else AMBER)),
            lambda g: g.appid, t, self, search=False)
        self.came = ListTable((
            Column(t("cards_col_when"), self._when, 155, key=lambda r: r["at"]),
            Column(t("cards_col_name"), lambda r: r["name"]),
            Column(t("cards_col_card"), lambda r: r["card"] or "–", 180, color=lambda _r: GREEN),
            Column(t("cards_col_drops"), lambda r: str(r["left"]), 130, key=lambda r: r["left"], right=True)),
            lambda r: (r["at"], r["appid"], r["left"], r["card"]), t, self, search=False)
        self.came_title = BodyLabel(t("cards_came"), self)
        for table in (self.table, self.came):
            table.apply_look(self.s)
        lay.addWidget(self.table, 3)
        lay.addWidget(self.came_title)
        lay.addWidget(self.came, 2)
        return lay

    def _when(self, row: dict) -> str:
        at = QDateTime.fromSecsSinceEpoch(row["at"])
        clock = self.locale_.toString(at.time(), QLocale.FormatType.ShortFormat)
        return clock if time.localtime(row["at"])[:3] == time.localtime()[:3] else \
            f"{self.locale_.toString(at.date(), QLocale.FormatType.ShortFormat)} {clock}"

    # -- what the engine says --------------------------------------------------------------------
    def ask(self) -> None:
        self.win.live.call(self.win.live.engine.card_status, self, self.show_status)

    def _first(self, status) -> None:
        self.show_status(status)
        if not isinstance(status, Exception) and not status.on and not status.games:
            self.win.live.post(self.win.live.engine.load_cards)

    def start(self) -> None:
        self.win.flush()
        self.win.live.call(self.win.live.engine.start_cards_by_hand, self,
                           lambda missing: self.status.setText(missing) if isinstance(missing, str) and missing else None)

    def show_status(self, st) -> None:
        if self.closed or isinstance(st, Exception):
            return
        self.st = st
        self.sum.setText(summary(self.t, st))
        gone = hidden_games.gone(self.s, hidden_games.TOOLS, st.running)
        self.table.set_rows([g for g in st.games if g.appid not in gone])
        self.came.set_rows([r for r in st.came if r["appid"] not in gone])
        self.came_title.setText(self.t("cards_came") if st.came else self.t("cards_came_none"))
        self.came.setVisible(bool(st.came))
        self.status.setText(self.t("cards_hold_note") if self.s.cards_hold_others else "")
        text = self.win.live.engine.card_watch_text()
        self.watch_tip.setText(text)
        self.watch_tip.setVisible(bool(text))
        self.start_btn.setEnabled(not st.on)
        self.stop_btn.setEnabled(st.on and not st.stopping)
        self.reload_btn.setEnabled(not st.loading and not st.on)


def open_cards(win) -> None:
    show(CardsDialog(win) if cookies(win) else None)
