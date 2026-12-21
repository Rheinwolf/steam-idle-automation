"""Overview of the Qt window: start and stop runs, live numbers, the whole library as a table."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Callable, Optional

from PySide6.QtCore import QModelIndex, QPoint, QPointF, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QFontMetrics, QPainter, QStaticText
from PySide6.QtWidgets import QApplication, QHBoxLayout, QHeaderView, QStyleOptionViewItem, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import (Action, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, InfoBar,
                                InfoBarPosition, LineEdit, MessageBox, PrimaryPushButton, ProgressBar, PushButton,
                                RoundMenu, SearchLineEdit, SegmentedWidget, SimpleCardWidget, SpinBox,
                                StrongBodyLabel, TableItemDelegate, TableView, TitleLabel, getFont, isDarkTheme,
                                themeColor)

from ..config import ACH_ORDER_MODES, ACH_ORDER_RANDOM, PT_ORDER_MODES, PT_ORDER_RANDOM, STEAM_PARALLEL_LIMIT, Settings
from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME
from ..progress import ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_OPEN, ACH_TABS, Row, count_achievement_tabs
from . import gpu_guard
from .common import apply_scrolling, clamp, mnemonic_safe, plain
from .live import ACHIEVEMENTS, PLAYTIME, RunState, Snapshot
from .models import (CELL_ROLE, COL_APPID, COL_KIND, COL_NAME, COL_PLAYED, COL_PROGRESS, COL_STATE, COLUMNS, NO_SORT,
                     ROW_ROLE, LibraryModel)
from .rows import FIRST_DEMO_APPID

KIND_OPTIONS = ((KIND_GAME, "include_games"), (KIND_FREE, "include_free"), (KIND_APP, "include_apps"),
                (KIND_EXTRA, "include_extra"))
ORDERS = {PLAYTIME: ("playtime_order", "pt_order_", PT_ORDER_MODES, PT_ORDER_RANDOM),
          ACHIEVEMENTS: ("achievements_order", "ach_order_", ACH_ORDER_MODES, ACH_ORDER_RANDOM)}
SLOT_KEYS = {PLAYTIME: "max_parallel", ACHIEVEMENTS: "achievements_max_parallel"}


def number(value: float) -> str:
    return f"{value:,.0f}".replace(",", ".")


def pacing_summary(s: Settings, t: Callable[..., str]) -> str:
    """How fast achievements will be unlocked, for the question before the start."""
    par = t("par_one") if s.achievements_max_parallel == 1 else t("par_many", n=s.achievements_max_parallel)
    if s.achievements_max <= 0 and s.achievements_delay_seconds <= 0:
        return t("pacing_summary_all_instant", par=par)
    low, high = s.achievements_delay_seconds, s.achievements_delay_max_seconds
    delay = t("pacing_instant") if low <= 0 else t("pacing_every_random", lo=f"{low:g}", hi=f"{high:g}") \
        if high > low else t("pacing_every", sec=f"{low:g}")
    if s.achievements_natural:
        delay += ", " + t("pacing_natural_short")
    return t("pacing_summary_custom", par=par, max=str(s.achievements_max) if s.achievements_max > 0
             else t("pacing_all"), delay=delay)


class LibraryDelegate(TableItemDelegate):
    """Paints the library cells: row background, text, and the bar of the progress column.

    QFluentWidgets' own delegate asks the model about ten times per cell and lays the
    text out again on every frame. While scrolling that is most of the work, so this one
    asks once per cell and keeps the finished text layouts.
    """
    CACHE = 6000

    def __init__(self, parent) -> None:
        super().__init__(parent)
        self._texts: dict[tuple[str, int], QStaticText] = {}
        self.set_font_scale(100)

    def set_font_scale(self, percent: int) -> None:
        self.font = getFont(round(13 * percent / 100))
        self._metrics = QFontMetrics(self.font)
        self._texts.clear()

    def _layout(self, text: str, width: int) -> QStaticText:
        key = (text, width)
        found = self._texts.get(key)
        if found is None:
            if len(self._texts) >= self.CACHE:
                self._texts.clear()
            found = QStaticText(self._metrics.elidedText(text, Qt.TextElideMode.ElideRight, width))
            found.setTextFormat(Qt.TextFormat.PlainText)
            found.prepare(font=self.font)
            self._texts[key] = found
        return found

    def _row_alpha(self, row: int, dark: bool) -> int:
        pressed, hover = self.pressedRow == row, self.hoverRow == row
        if row in self.selectedRows:
            return (15 if dark else 9) if pressed else 25 if hover else 17
        if pressed:
            return 9 if dark else 6
        if hover:
            return 12
        return 5 if row % 2 == 0 and self.parent().alternatingRowColors() else 0

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex) -> None:
        cell = index.data(CELL_ROLE)
        if cell is None:
            return
        text, right, color, progress = cell
        row, column = index.row(), index.column()
        dark = isDarkTheme()
        rect = option.rect
        painter.save()
        painter.setClipRect(rect)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        alpha = self._row_alpha(row, dark)
        if alpha:
            c = 255 if dark else 0
            painter.setBrush(QColor(c, c, c, alpha))
            option.rect = rect.adjusted(0, self.margin, 0, -self.margin)
            self._drawBackground(painter, option, index)
        if column == 0 and row in self.selectedRows and self.parent().horizontalScrollBar().value() == 0:
            self._drawIndicator(painter, option, index)
        left, width = rect.left() + (16 if column == 0 else 11), rect.width() - (24 if column == 0 else 20)
        if column == COL_PROGRESS:
            bar_h = 6.0
            bar = QRectF(rect.left() + 8, rect.center().y() - bar_h / 2, (rect.width() - 18) * 0.5, bar_h)
            painter.setBrush(QColor(255, 255, 255, 30) if dark else QColor(0, 0, 0, 25))
            painter.drawRoundedRect(bar, 3, 3)
            if progress > 0:
                painter.setBrush(QColor("#5fb85f") if progress >= 1.0 else themeColor())
                painter.drawRoundedRect(QRectF(bar.left(), bar.top(), max(bar_h, bar.width() * progress), bar_h), 3, 3)
            left, width = int(bar.right()) + 10, rect.right() - int(bar.right()) - 14
        if text and width > 0:
            layout = self._layout(text, width)
            size = layout.size()
            rtl = option.direction == Qt.LayoutDirection.RightToLeft and column != COL_PROGRESS
            x = left + width - size.width() if right != rtl else left
            painter.setPen(QColor(color) if color else QColor(255, 255, 255) if dark else QColor(0, 0, 0))
            painter.setFont(self.font)
            painter.drawStaticText(QPointF(x, rect.center().y() + 1 - size.height() / 2), layout)
        painter.restore()


class StatCard(SimpleCardWidget):
    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 10, 16, 10)
        lay.setSpacing(2)
        self.title = CaptionLabel(title.upper(), self)
        self.value = TitleLabel("–", self)
        self.sub = CaptionLabel("", self)
        for w in (self.title, self.value, self.sub):
            lay.addWidget(w)
        self.sub.hide()

    def set(self, value: str, sub: str = "") -> None:
        self.value.setText(value)
        self.sub.setText(sub)
        self.sub.setVisible(bool(sub))


class ColumnSearch(QWidget):
    """One small search box above every column, always as wide as its column."""

    def __init__(self, page: "OverviewPage", table: TableView) -> None:
        super().__init__(page)
        self.table = table
        self.setFixedHeight(32)
        self.boxes: list[LineEdit] = []
        for col in COLUMNS:
            box = LineEdit(self)
            box.setFixedHeight(28)
            box.setPlaceholderText(plain(page.win.t("col_filter_placeholder")))
            box.setToolTip(page.win.t("col_filter_hint"))
            box.setClearButtonEnabled(True)
            box.textChanged.connect(lambda _t: page.search_timer.start())
            self.boxes.append(box)
        header = table.horizontalHeader()
        header.sectionResized.connect(lambda *_a: self.place())
        header.geometriesChanged.connect(self.place)
        table.horizontalScrollBar().valueChanged.connect(lambda _v: self.place())

    def place(self) -> None:
        header, table = self.table.horizontalHeader(), self.table
        shift = header.mapTo(table, QPoint(0, 0)).x() + table.x() - self.x()
        for col, box in zip(COLUMNS, self.boxes):
            box.setGeometry(shift + header.sectionViewportPosition(col) + 2, 2, max(20, header.sectionSize(col) - 4), 28)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.place()

    def queries(self) -> dict[int, str]:
        return {col: box.text() for col, box in zip(COLUMNS, self.boxes)}


class RunButton(PrimaryPushButton):
    """"Start playtime" that turns into "Stop playtime" while the run is on."""

    def __init__(self, page: "OverviewPage", mode: str) -> None:
        super().__init__(page)
        t = page.win.t
        self.texts = (plain(t("tray_start_" + mode)), plain(t("tray_stop_" + mode)))
        self.on: Optional[bool] = None
        self.show_state(False)

    def show_state(self, on: bool) -> None:
        if on != self.on:
            self.on = on
            self.setText(self.texts[on])
            self.setIcon(FIF.PAUSE_BOLD if on else FIF.PLAY_SOLID)


class OverviewPage(QWidget):
    REFRESH_MS = 1000

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("overview")
        self.win = win
        t, s = win.t, win.settings
        self.mode = PLAYTIME
        self.last: Optional[Snapshot] = None
        self._waiting: Optional[Snapshot] = None   # arrived while the list was scrolling
        self._ach_loaded = False
        self._not_before = 0.0
        self._mode_of_boxes = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 20, 28, 16)
        root.setSpacing(10)

        # title row + mode switch
        top = QHBoxLayout()
        top.addWidget(TitleLabel(plain(t("tab_dashboard")), self))
        top.addStretch(1)
        self.modes = SegmentedWidget(self)
        self.modes.addItem(PLAYTIME, t("view_playtime"), lambda: self.set_mode(PLAYTIME))
        self.modes.addItem(ACHIEVEMENTS, t("view_achievements"), lambda: self.set_mode(ACHIEVEMENTS))
        self.modes.setCurrentItem(PLAYTIME)
        top.addWidget(self.modes)
        root.addLayout(top)

        # start / stop
        run = QHBoxLayout()
        run.setSpacing(8)
        self.run_buttons = {mode: RunButton(self, mode) for mode in (PLAYTIME, ACHIEVEMENTS)}
        for mode, btn in self.run_buttons.items():
            btn.clicked.connect(lambda _c=False, m=mode: self.toggle_run(m))
            run.addWidget(btn)
        self.test_btn = PushButton(FIF.SPEED_HIGH, plain(t("test")), self)
        self.test_btn.clicked.connect(lambda: win.live.start_test())
        run.addWidget(self.test_btn)
        run.addSpacing(10)
        self.slots_label = CaptionLabel("", self)
        self.slots = SpinBox(self)
        self.slots.setRange(1, STEAM_PARALLEL_LIMIT)
        self.slots.setFixedWidth(130)
        self.slots.valueChanged.connect(lambda v: self.win.set_option(SLOT_KEYS[self.mode], int(v)))
        run.addWidget(self.slots_label)
        run.addWidget(self.slots)
        run.addStretch(1)
        self.state_label = StrongBodyLabel("", self)
        run.addWidget(self.state_label)
        root.addLayout(run)

        # numbers
        cards = QHBoxLayout()
        cards.setSpacing(10)
        self.card_running = StatCard(t("card_running"), self)
        self.card_queue = StatCard(t("card_queue"), self)
        self.card_done = StatCard(t("card_done"), self)
        self.card_eta = StatCard(t("card_remaining"), self)
        self.cards = (self.card_running, self.card_queue, self.card_done, self.card_eta)
        for c in self.cards:
            cards.addWidget(c, 1)
        root.addLayout(cards)
        self.overall = ProgressBar(self)
        self.overall.setRange(0, 1000)
        self.overall.setFixedHeight(6)
        root.addWidget(self.overall)
        self.overall_text = CaptionLabel("", self)
        self.overall_text.setWordWrap(True)
        root.addWidget(self.overall_text)

        # what belongs to the run
        flt = QHBoxLayout()
        flt.addWidget(StrongBodyLabel(t("library"), self))
        flt.addSpacing(10)
        self.kind_boxes: dict[str, CheckBox] = {}
        for kind, key in KIND_OPTIONS:
            box = CheckBox(mnemonic_safe(t(key)), self)
            box.setChecked(bool(getattr(s, key)))
            box.stateChanged.connect(lambda _v, k=key, b=box: self._kind_changed(k, b.isChecked()))
            flt.addWidget(box)
            self.kind_boxes[kind] = box
        flt.addStretch(1)
        self.reload_btn = PushButton(FIF.SYNC, plain(t("reload")), self)
        self.reload_btn.clicked.connect(lambda: self.load())
        flt.addWidget(self.reload_btn)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(240)
        self.search.setText(s.name_filter or "")
        self.search_timer = QTimer(self, singleShot=True, interval=150)
        self.search_timer.timeout.connect(lambda: self.apply_search())
        self.search.textChanged.connect(lambda _t: self.search_timer.start())
        flt.addWidget(self.search)
        root.addLayout(flt)

        # order, and the status tabs of the achievements view
        bar = QHBoxLayout()
        self.tabs = SegmentedWidget(self)
        for tab in ACH_TABS:
            self.tabs.addItem(tab, t("ach_tab_" + tab, n=0), lambda k=tab: self.set_tab(k))
        self.tabs.setCurrentItem(ACH_TAB_ALL)
        bar.addWidget(self.tabs)
        self.retry_btn = PushButton(FIF.UPDATE, t("ach_retry_menu_all", n=0), self)
        self.retry_btn.clicked.connect(lambda: self.retry_protected())
        bar.addWidget(self.retry_btn)
        bar.addStretch(1)
        bar.addWidget(CaptionLabel(t("playtime_order") + ":", self))
        self.order = ComboBox(self)
        self.order.setMinimumWidth(280)
        self.order.currentIndexChanged.connect(self._order_changed)
        bar.addWidget(self.order)
        self.shuffle_btn = PushButton(FIF.ROTATE, plain(t("ach_order_reshuffle")), self)
        self.shuffle_btn.clicked.connect(lambda: self.win.live.reshuffle(self.mode))
        bar.addWidget(self.shuffle_btn)
        root.addLayout(bar)

        # the table
        self.model = LibraryModel(t, self)
        self.table = TableView(self)
        self.table.delegate = LibraryDelegate(self.table)
        self.table.setItemDelegate(self.table.delegate)
        self.table.setModel(self.model)
        self.table.setBorderVisible(True)
        self.table.setBorderRadius(8)
        self.table.setWordWrap(False)
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(TableView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(TableView.SelectionBehavior.SelectRows)
        hh = self.table.horizontalHeader()
        hh.setSectionResizeMode(COL_NAME, QHeaderView.ResizeMode.Stretch)
        for col, width in ((COL_APPID, 100), (COL_KIND, 150), (COL_PLAYED, 90), (COL_PROGRESS, 230),
                           (COL_STATE, 170)):
            hh.setSectionResizeMode(col, QHeaderView.ResizeMode.Interactive)
            self.table.setColumnWidth(col, width)
        hh.setSortIndicatorClearable(True)   # third click: back to the order of the run
        hh.setSortIndicator(NO_SORT, Qt.SortOrder.AscendingOrder)
        self.table.setSortingEnabled(True)
        self.table.doubleClicked.connect(lambda ix: self._open_store(ix.data(ROW_ROLE)))
        self.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self._context_menu)
        self.column_search = ColumnSearch(self, self.table)
        root.addWidget(self.column_search)
        root.addWidget(self.table, 1)

        bottom = QHBoxLayout()
        self.count_label = CaptionLabel("", self)
        bottom.addWidget(self.count_label)
        bottom.addStretch(1)
        self.render_label = CaptionLabel("", self)
        bottom.addWidget(self.render_label)
        root.addLayout(bottom)

        live = win.live
        live.snapshot.connect(self.on_snapshot)
        for signal in (live.loading, live.library, live.run_changed, live.steam):
            signal.connect(lambda *_a: self.refresh())
        live.failed.connect(self._load_failed)
        live.answer.connect(self._notice)
        self._clock = QTimer(self, interval=self.REFRESH_MS)
        self._clock.timeout.connect(self._second)
        self._clock.start()
        self.apply_look()
        self._sync_mode_boxes()
        self.apply_search()
        self._update_numbers()

    # -- look -------------------------------------------------------------------
    def apply_look(self) -> None:
        s = self.win.settings
        self.table.verticalHeader().setDefaultSectionSize(clamp(s.qt_row_height, 20, 60, 30))
        self.table.setAlternatingRowColors(bool(s.qt_alt_rows))
        self.table.delegate.set_font_scale(clamp(s.qt_font_scale, 80, 150, 100))
        apply_scrolling(s, self.table.scrollDelagate, self.table,
                        row_px=self.table.verticalHeader().defaultSectionSize())
        self.table.viewport().update()

    # -- live data ----------------------------------------------------------------
    def load(self) -> None:
        achievements = self.mode == ACHIEVEMENTS
        self._ach_loaded |= achievements
        self.win.live.load(achievements)

    def refresh(self) -> None:
        self.win.live.ask(self.mode)

    def _scrolling(self) -> bool:
        return bool(self.table.scrollDelagate.verticalSmoothScroll.fixedStepScrollEngine.stepsLeftQueue)

    def _second(self) -> None:
        if self._waiting is not None and not self._scrolling():
            self.on_snapshot(self._waiting)
        last = self.last
        if last is None or not self.isVisible() or self.window().isMinimized() or self._scrolling():
            return
        if time.monotonic() < self._not_before:
            return
        if last.playtime.on or last.achievements.on or last.playtime.starting or last.achievements.starting:
            self.refresh()

    def on_snapshot(self, snap: Snapshot) -> None:
        if snap.mode != self.mode:   # the view was switched while the engine was still counting
            self.refresh()
            return
        if self._scrolling():        # never let new numbers disturb the glide
            self._waiting = snap
            return
        self._waiting = None
        self.last = snap
        self._not_before = time.monotonic() + 10 * snap.cost
        state = self._state(self.mode)
        achievements = self.mode == ACHIEVEMENTS
        self.model.set_rows(snap.view.rows, achievements=achievements, loading=snap.loading,
                            endless=self.win.t("endless_label") if state.endless else "")
        self._update_numbers()

    def _state(self, mode: str) -> RunState:
        if self.last is None:
            return RunState()
        return self.last.playtime if mode == PLAYTIME else self.last.achievements

    def _state_text(self) -> str:
        t, snap = self.win.t, self.last
        state = self._state(self.mode)
        if snap is None or not (state.on or state.starting):
            return ""
        if snap.waiting_for_steam:
            return t("qt_wait_steam")
        if state.starting:
            return t("qt_starting")
        if snap.own_play:
            return t("play_paused_status", games=", ".join(snap.own_play))
        if self.mode in snap.schedule_paused:
            return t("qt_paused_schedule")
        return t("standby_card_value") if state.standby else ""

    def _update_numbers(self) -> None:
        t, snap = self.win.t, self.last
        for mode, btn in self.run_buttons.items():
            state = self._state(mode)
            btn.show_state(state.on or state.starting)
        self.test_btn.setEnabled(not self._state(PLAYTIME).on)
        self.state_label.setText(self._state_text())
        self.reload_btn.setEnabled(not (snap and snap.loading))
        achievements = self.mode == ACHIEVEMENTS
        self.card_done.title.setText(t("card_done_ach" if achievements else "card_done").upper())
        view = snap.view if snap else None
        if view is None or not view.rows:
            for card in self.cards:
                card.set("–")
            self.overall.setValue(0)
            self.overall_text.setText(t("library_missing") if snap and not snap.loading else t("library_loading"))
        else:
            state = self._state(self.mode)
            waiting = state.queued if state.on else sum(1 for r in view.rows if r.counts and r.fraction < 1.0
                                                         and r.state in ("open", "waiting"))
            self.card_running.set(t("standby_card_value") if state.standby else f"{state.active} / {state.slots}")
            self.card_queue.set(number(waiting))
            self.card_done.set(f"{number(view.done)} / {number(view.counted)}", f"{view.fraction * 100:.1f} %")
            self.card_eta.set(*snap.eta)
            self.overall.setValue(int(view.fraction * 1000))
            if achievements and view.achievements_total:
                text = "  ·  ".join((t("overall_ach_base", percent=f"{view.fraction * 100:.1f}", done=number(view.done),
                                       total=number(view.counted)),
                                     t("overall_ach_library", unlocked=number(view.unlocked_total),
                                       ach_total=number(view.achievements_total))))
            else:
                text = t("overall_text", percent=f"{view.fraction * 100:.1f}", done=number(view.done),
                         total=number(view.counted), all=number(len(view.rows)))
            if snap.loading:
                text += "  ·  " + t("library_loading")
            self.overall_text.setText(text)
        if achievements:
            counts = count_achievement_tabs(self.model.all_rows())
            for tab, n in counts.items():
                self.tabs.setItemText(tab, t("ach_tab_" + tab, n=number(n)))
            self.retry_btn.setText(t("ach_retry_menu_all", n=number(counts[ACH_TAB_CHECKED])))
            self.retry_btn.setVisible(self.model.tab == ACH_TAB_CHECKED and counts[ACH_TAB_CHECKED] > 0)
        self.count_label.setText(t("qt_rows_shown", shown=number(self.model.rowCount()),
                                   total=number(len(self.model.all_rows()))))
        gpu = gpu_guard.gpu_render_modules()
        self.render_label.setText(t("qt_gpu_warn", dlls=", ".join(gpu)) if gpu
                                  else t("qt_render_info", backend=gpu_guard.qt_render_backend()))

    def _load_failed(self, text: str) -> None:
        InfoBar.warning(self.win.t("library"), text, duration=8000, position=InfoBarPosition.TOP_RIGHT,
                        parent=self.win)
        self.refresh()

    def _notice(self, text: str) -> None:
        InfoBar.info("", plain(text), duration=4000, position=InfoBarPosition.TOP_RIGHT, parent=self.win)
        self.refresh()

    # -- runs -------------------------------------------------------------------
    def toggle_run(self, mode: str) -> None:
        live, state = self.win.live, self._state(mode)
        if state.on or state.starting:
            live.stop_mode(mode)
        elif mode == PLAYTIME or self._confirm_achievements():
            self.set_mode(mode)
            live.start_mode(mode)
        self.refresh()

    def _ask(self, title: str, text: str) -> bool:
        return bool(MessageBox(title, text, self.win).exec())

    def _confirm_achievements(self) -> bool:
        t = self.win.t
        return self._ask(plain(t("start_ach")), t("confirm_ach_only", pacing=pacing_summary(self.win.settings, t)))

    def retry_protected(self) -> None:
        ids = [r.appid for r in self.model.all_rows() if r.state == "checked"]
        t = self.win.t
        if ids and self._ask(plain(t("ach_retry_protected_btn")).rstrip(" ▾"),
                             t("ach_retry_protected_confirm", n=number(len(ids)))):
            self.win.live.requeue(ids, protected=True)
            self.tabs.setCurrentItem(ACH_TAB_OPEN)
            self.set_tab(ACH_TAB_OPEN)

    # -- view ---------------------------------------------------------------------
    def set_mode(self, mode: str) -> None:
        if mode == self.mode:
            return
        self.mode = mode
        self.modes.setCurrentItem(mode)
        self._sync_mode_boxes()
        if mode == ACHIEVEMENTS and not self._ach_loaded:
            self._ach_loaded = True
            self.win.live.load(True, silent=True)
        self.refresh()

    def _sync_mode_boxes(self) -> None:
        """Order list and number of games at once belong to the shown mode."""
        s, t = self.win.settings, self.win.t
        key, prefix, orders, random_order = ORDERS[self.mode]
        for w in (self.order, self.slots):
            w.blockSignals(True)
        if self._mode_of_boxes != self.mode:
            self._mode_of_boxes = self.mode
            self.order.clear()
            self.order.addItems([t(prefix + o) for o in orders])
        value = getattr(s, key)
        self.order.setCurrentIndex(orders.index(value) if value in orders else 0)
        self.slots.setValue(getattr(s, SLOT_KEYS[self.mode]))
        for w in (self.order, self.slots):
            w.blockSignals(False)
        self.slots_label.setText(t("achievements_max_parallel") + ":")
        self.shuffle_btn.setVisible(value == random_order)
        self.tabs.setVisible(self.mode == ACHIEVEMENTS)
        self.retry_btn.setVisible(False)

    def _order_changed(self, i: int) -> None:
        key, _prefix, orders, _random = ORDERS[self.mode]
        if 0 <= i < len(orders) and getattr(self.win.settings, key) != orders[i]:
            self.win.set_option(key, orders[i])
            self._sync_mode_boxes()
            self.refresh()

    def set_tab(self, tab: str) -> None:
        self.model.set_filter(tab=tab)
        self._update_numbers()

    def _kind_changed(self, key: str, on: bool) -> None:
        self.win.set_option(key, on)
        self.apply_search()
        self.refresh()

    def apply_search(self) -> None:
        text = self.search.text().strip()
        # As in the classic window the name search also limits what a start includes; a number is only looked up.
        name = "" if text.isdigit() else text
        if name != self.win.settings.name_filter:
            self.win.set_option("name_filter", name)
            self.refresh()
        self.model.set_filter(needle=text, kinds={k for k, b in self.kind_boxes.items() if b.isChecked()},
                              queries=self.column_search.queries())
        self._update_numbers()

    # -- one game -----------------------------------------------------------------
    def _open_store(self, row: Optional[Row]) -> None:
        if row is not None and row.appid < FIRST_DEMO_APPID:
            webbrowser.open(f"https://store.steampowered.com/app/{row.appid}/")

    def game_menu(self, row: Row) -> RoundMenu:
        t, live, menu = self.win.t, self.win.live, RoundMenu(parent=self)

        def add(icon, key: str, fn, **kw) -> None:
            action = Action(icon, mnemonic_safe(plain(t(key, **kw))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)

        if self.mode == ACHIEVEMENTS:
            add(FIF.CERTIFICATE, "lib_ctx_start_ach", lambda: self._start_single_achievements(row))
            if row.state in ("done", "checked"):
                add(FIF.SYNC, "lib_ctx_requeue_ach", lambda: live.requeue([row.appid], row.name))
            if row.state == "checked":
                add(FIF.UPDATE, "lib_ctx_retry_protected", lambda: live.requeue([row.appid], protected=True))
        else:
            add(FIF.PLAY, "lib_ctx_start_playtime", lambda: live.start_single(PLAYTIME, row.appid))
        menu.addSeparator()
        add(FIF.GLOBE, "free_ctx_open_steam", lambda: self._open_store(row))
        add(FIF.COPY, "lib_ctx_copy_appid", lambda: QApplication.clipboard().setText(str(row.appid)), appid=row.appid)
        return menu

    def _start_single_achievements(self, row: Row) -> None:
        t = self.win.t
        if self._ask(plain(t("lib_ctx_start_ach")), f"{row.name}\n\n{t('tray_confirm_achievements')}"):
            self.win.live.start_single(ACHIEVEMENTS, row.appid)

    def _context_menu(self, pos: QPoint) -> None:
        row = self.table.indexAt(pos).data(ROW_ROLE)
        if row is not None:
            self.game_menu(row).exec(self.table.viewport().mapToGlobal(pos))
