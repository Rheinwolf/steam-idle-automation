"""Overview of the Qt window: start and stop runs, live numbers, the whole library as a table."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from dataclasses import replace
from typing import Callable, Optional
from urllib.parse import quote

from PySide6.QtCore import QPoint, Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication, QHBoxLayout, QHeaderView, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import (Action, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, HyperlinkButton, InfoBar,
                                InfoBarIcon, InfoBarPosition, MessageBox, PrimaryPushButton, ProgressBar, PushButton,
                                RoundMenu, SearchLineEdit, SegmentedWidget, SpinBox, StrongBodyLabel,
                                TitleLabel, ToggleButton)

from .. import beat_times, config as cfg, demo_check, dlc_sets, family, game_cheats, hidden_games, licence, list_start, plans, playlists, slot_share
from ..cache_manager import age_text
from ..config import ACH_ORDER_MODES, ACH_ORDER_RANDOM, PT_ORDER_MODES, PT_ORDER_RANDOM, STEAM_PARALLEL_LIMIT, Settings
from ..eta import format_eta_duration
from ..plain_text import capitals
from ..library import KIND_APP, KIND_DEMO, KIND_EXTRA, KIND_FAMILY, KIND_FREE, KIND_GAME, KIND_TOOL
from ..progress import (ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_OPEN, ACH_TABS, PT_TABS, LibraryView, Row,
                        count_achievement_tabs)
from . import boom, cards_dialog, chase_dialog, companions_dialog, dice_dialog, dlc_dialog, gpu_guard, perfect_dialog, hidden_dialog, jotter_dialog, plan_fields as pf, playlists_dialog, scrolling, settings_fields as sf
from .ach_table import AchTable
from .achievements_dialog import ask_own_price, ask_text
from .common import add_tabs, flow_row, in_background, mnemonic_safe, plain, tell
from .extras_view import open_quickest
from .fast_table import FastTable
from .news_dialog import open_news
from .knot import ACHIEVEMENT, PACKAGE, Knot
from .live import ACHIEVEMENTS, PLAYTIME, RunState, Snapshot
from .models import (COL_APPID, COL_BEAT, COL_KIND, COL_NAME, COL_OWNER, COL_PLACE, COL_PLAYED, COL_PROGRESS, COL_STATE,
                     COLUMNS, NO_SORT, ROW_ROLE, LibraryModel)
from .plan_panel import PlanPanel
from .rows import FIRST_DEMO_APPID
from .run_tables import LowerTable, TableStack, make_table
from .storage_dialog import open_preview
from .tables import (ColumnSearch, StatCard, WideColumn, ZoomBar, apply_list_look, counter_header,
                     zoom_from)

KIND_OPTIONS = ((KIND_GAME, "include_games"), (KIND_FREE, "include_free"), (KIND_APP, "include_apps"), (KIND_TOOL, "include_tools"), (KIND_DEMO, "include_demos"),
                (KIND_FAMILY, "include_family"), (KIND_EXTRA, "include_extra"))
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


class RunButton(PrimaryPushButton):
    """"Start playtime" that turns into "Stop playtime" while the run is on."""

    def __init__(self, page: "OverviewPage", mode: str) -> None:
        super().__init__(page)
        t = page.win.t
        self.texts = (plain(t("tray_start_" + mode)), plain(t("tray_stop_" + mode)))
        self.setToolTip(t("start_hint" if mode == PLAYTIME else "start_hint_ach"))
        self.on: Optional[bool] = None
        self.show_state(False)

    def show_state(self, on: bool) -> None:
        if on != self.on:
            self.on = on
            self.setText(self.texts[on])
            self.setIcon(FIF.PAUSE_BOLD if on else FIF.PLAY_SOLID)

GPU_EVERY_S = 60.0      # how often the program looks whether something started to draw through the graphics card


class OverviewPage(QWidget):
    """One page for playtime and achievements: the menu has an entry for each, :meth:`set_mode` switches."""
    REFRESH_MS = 1000
    TIGHT = 740         # below this height the notes of that table move into its tooltip
    LIST_LEFT = 110     # what the list keeps before the table of achievements comes up by itself
    LOW = 640           # below this height the numbers above the list get smaller
    WIDE, KNOT = 1180, 212      # from this width on the knot is big, and how big at most
    ROOMY = 900         # below this height the big knot must not cost the list a single row
    mode_changed = Signal(str)

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("overview")
        self.win = win
        t, s = win.t, win.settings
        self.mode = PLAYTIME
        self.last: Optional[Snapshot] = None
        self._table_asked = False        # the table of achievements was opened by hand
        self._waiting: Optional[Snapshot] = None   # arrived while the list was scrolling
        self._views: dict[str, Snapshot] = {}      # the last numbers of each view, shown at once after a switch
        self._places: dict[str, int] = {}          # the row at the top of the list of each view
        self._ach_loaded = False
        self._not_before = self._next_gpu = 0.0
        self._mode_of_boxes = ""
        self._linked: list[FastTable] = []         # tables whose glide this page listens to

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 20, 28, 16)
        root.setSpacing(10)

        self.names = {PLAYTIME: plain(t("view_playtime")), ACHIEVEMENTS: plain(t("view_achievements"))}
        self.title = TitleLabel(self.names[self.mode], self)
        self.head = QHBoxLayout()               # title, buttons and numbers; in a wide window the big knot beside them
        self.head.setSpacing(24)
        top = self.beside = QVBoxLayout()
        top.setSpacing(10)
        top.addWidget(self.title)
        self.head.addLayout(top, 1)
        root.addLayout(self.head)

        # start / stop
        line = QHBoxLayout()
        run = flow_row()
        self.run_buttons = {mode: RunButton(self, mode) for mode in (PLAYTIME, ACHIEVEMENTS)}
        for mode, btn in self.run_buttons.items():
            btn.clicked.connect(lambda _c=False, m=mode: self.toggle_run(m))
            run.addWidget(btn)
        self.what = ComboBox(self)               # v2.0.8: whole library, paid games or a playlist
        self.what.setMinimumWidth(220)
        self.what.currentIndexChanged.connect(self._what_changed)
        self.what_pair = self._pair(CaptionLabel(plain(t("pl_what")), self), self.what)
        run.addWidget(self.what_pair)
        self.plan_btn = ToggleButton(FIF.EDIT, plain(t("plan_edit")), self)
        self.plan_btn.setToolTip(plain(t("plan_edit_tip")))
        self.plan_btn.clicked.connect(lambda _c=False: self._show_panel())
        run.addWidget(self.plan_btn)
        self.lists_btn = PushButton(FIF.MUSIC, plain(t("pl_manage")), self)
        self.lists_btn.clicked.connect(lambda: playlists_dialog.open_playlists(win))
        run.addWidget(self.lists_btn)
        self.slots_label = CaptionLabel("", self)
        self.slots = SpinBox(self)
        self.slots.setRange(1, STEAM_PARALLEL_LIMIT)
        self.slots.setFixedWidth(130)
        self.slots.valueChanged.connect(lambda v: self.win.set_option(self._slots_key(), int(v)))
        run.addWidget(self._pair(self.slots_label, self.slots))
        self.order = ComboBox(self)
        self.order.setMinimumWidth(280)
        self.order.currentIndexChanged.connect(self._order_changed)
        self.order_pair = self._pair(CaptionLabel(t("playtime_order") + ":", self), self.order)
        run.addWidget(self.order_pair)
        self.shuffle_btn = PushButton(FIF.ROTATE, plain(t("ach_order_reshuffle")), self)
        self.shuffle_btn.clicked.connect(lambda: self.win.live.reshuffle(self.mode))
        run.addWidget(self.shuffle_btn)
        self.test_btn = PushButton(FIF.SPEED_HIGH, plain(t("test")), self)
        self.test_btn.clicked.connect(lambda: win.live.start_test())
        run.addWidget(self.test_btn)
        self.show_btn = PushButton(FIF.VIEW, plain(t("show")), self)
        self.show_btn.clicked.connect(lambda: open_preview(win))
        run.addWidget(self.show_btn)
        self.fast_btn = PushButton(FIF.CERTIFICATE, plain(t("xt_fast_btn")), self)
        self.fast_btn.clicked.connect(lambda: open_quickest(win))
        run.addWidget(self.fast_btn)
        line.addLayout(run, 1)
        self.state_label = StrongBodyLabel("", self)
        line.addWidget(self.state_label)
        top.addLayout(line)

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
        top.addLayout(cards)
        self.knot = Knot(self.card_running, may_move=self._knot_may_move)      # v4.0.0
        self.knot.set_mode(s.qt_knot)
        self.knot.annoyed.connect(self._bad_request)
        self._knot_seen: dict[int, int] = {}            # what the last ring was for: achievements, packages
        win.live.free_status.connect(self._knot_free)
        self.card_running.set_picture(self.knot)
        self.knot_big = False
        self.overall = ProgressBar(self)
        self.overall.setRange(0, 1000)
        self.overall.setFixedHeight(6)
        root.addWidget(self.overall)
        self.overall_text = CaptionLabel("", self)
        self.overall_text.setWordWrap(True)
        self.total_text = CaptionLabel("", self)     # all modes side by side
        below = QHBoxLayout()
        below.addWidget(self.overall_text, 1)
        below.addWidget(self.total_text)
        root.addLayout(below)
        self.ach_table = AchTable(self)
        root.addWidget(self.ach_table)

        # v3.1.7: the list, or in its place the blocks of the Playtime plan
        self.panel: Optional[PlanPanel] = None
        self.list_box = QWidget(self)
        listed = QVBoxLayout(self.list_box)
        listed.setContentsMargins(0, 0, 0, 0)
        listed.setSpacing(10)
        root.addWidget(self.list_box, 1)
        self.panel_place = root

        # what belongs to the run
        flt = flow_row(12)
        flt.addWidget(StrongBodyLabel(t("library"), self))
        self.kind_boxes: dict[str, CheckBox] = {}
        for kind, key in KIND_OPTIONS:
            box = CheckBox(mnemonic_safe(t(key)), self)
            box.setChecked(bool(getattr(s, key)))
            box.stateChanged.connect(lambda _v, k=key, b=box: self._kind_changed(k, b.isChecked()))
            flt.addWidget(box)
            self.kind_boxes[kind] = box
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
        self.zoom_bar = ZoomBar(win, self)
        flt.addWidget(self.zoom_bar)
        listed.addLayout(flt)
        self.demo_note = CaptionLabel("", self)         # v4.0.6: demos are switched on, or Steam leaves a title open
        self.demo_note.setWordWrap(True)
        self.demo_note.setTextColor("#b3261e", "#ff9c94")
        self.demo_note.hide()
        listed.addWidget(self.demo_note)

        # the status tabs; each view keeps its own choice
        bar = QHBoxLayout()
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, ((tab, t("ach_tab_" + tab, n=0)) for tab in ACH_TABS), self.set_tab)
        self._tab_of = {mode: list_start.tab(s, mode) for mode in (PLAYTIME, ACHIEVEMENTS)}
        bar.addWidget(self.tabs)
        self.retry_btn = PushButton(FIF.UPDATE, t("ach_retry_menu_all", n=0), self)
        self.retry_btn.setToolTip(t("ach_retry_menu_hint"))
        self.retry_btn.clicked.connect(lambda: self.retry_protected())
        bar.addWidget(self.retry_btn)
        self.dlc_btn = PushButton(FIF.APPLICATION, t("dlcs_btn", n=0), self)
        self.dlc_btn.clicked.connect(lambda: dlc_dialog.open_missing(win))
        self.dlc_btn.hide()
        bar.addWidget(self.dlc_btn)
        self.perfect_btn = PushButton(FIF.CERTIFICATE, t("perfect_btn", n=0), self)
        self.perfect_btn.clicked.connect(lambda: perfect_dialog.open_perfect(win))
        self.perfect_btn.hide()
        bar.addWidget(self.perfect_btn)
        win.live.perfect.connect(lambda _none: self._show_perfect())
        bar.addStretch(1)
        self.ach_table_btn = ToggleButton(FIF.CERTIFICATE, t("ar_btn"), self)
        self.ach_table_btn.setToolTip(t("ach_table_on"))
        self.ach_table_btn.clicked.connect(self._fold_ach_table)
        bar.addWidget(self.ach_table_btn)
        # beside the tabs there is always room; one more button further up can take a whole line from the list
        self.dice_btn = PushButton(FIF.GAME, plain(t("dice_title")), self)
        self.dice_btn.clicked.connect(lambda: dice_dialog.open_dice(win))
        bar.addWidget(self.dice_btn)
        self.cards_btn = PushButton(FIF.TILES, plain(t("cards_open")), self)
        self.cards_btn.setToolTip(plain(t("cards_title")))
        self.cards_btn.clicked.connect(lambda: cards_dialog.open_cards(win))
        win.live.cards.connect(self._cards_text)
        bar.addWidget(self.cards_btn)
        listed.addLayout(bar)

        # the table
        self.model = LibraryModel(t, self)
        self.table, self.visible_rows = make_table(self, self.model, win.pictures, self._scrolling)
        hh = self.table.horizontalHeader()
        WideColumn(self.table, COL_NAME)
        for col, width in ((COL_PLACE, 64), (COL_APPID, 100), (COL_KIND, 150), (COL_OWNER, 130), (COL_PLAYED, 90), (COL_BEAT, 130), (COL_PROGRESS, 230),
                           (COL_STATE, 170)):
            hh.setSectionResizeMode(col, QHeaderView.ResizeMode.Interactive)
            self.table.setColumnWidth(col, width)
        hh.setSortIndicatorClearable(True)   # third click: back to the order of the run
        hh.setSortIndicator(NO_SORT, Qt.SortOrder.AscendingOrder)
        self.table.setSortingEnabled(True)
        counter_header(hh, self.model, (COL_PLACE,))
        self.table.doubleClicked.connect(lambda ix: self._open_store(ix.data(ROW_ROLE)))
        self.table.customContextMenuRequested.connect(lambda pos: self._context_menu(self.table, pos))
        self.table.setColumnHidden(COL_BEAT, True)   # until a time is known
        self.table.setColumnHidden(COL_OWNER, True)  # until something is borrowed
        self.kind_boxes[KIND_FAMILY].hide()
        self.column_search = ColumnSearch(self, self.table, (c for c in COLUMNS if c != COL_PLACE), t)
        self.column_search.changed.connect(self.apply_search)
        self.upper_head = StrongBodyLabel("", self)     # v3.0.3: free and paid games in two tables
        self.upper_head.hide()
        listed.addWidget(self.upper_head)
        listed.addWidget(self.column_search)
        self.stack = TableStack(self, self.table, int(s.qt_run_split))
        self.stack.moved.connect(lambda percent: win.set_option("qt_run_split", percent))
        win.sizes.add(self.table.room)
        listed.addWidget(self.stack, 1)
        self.lower: Optional[LowerTable] = None         # made when it is needed for the first time
        self._order: tuple[str, ...] = ()               # the groups or blocks of the two tables, () = one table

        bottom = QHBoxLayout()
        self.count_label = CaptionLabel("", self)
        bottom.addWidget(self.count_label)
        self.hidden_btn = HyperlinkButton(self)         # v3.2.2
        self.hidden_btn.clicked.connect(lambda: hidden_dialog.open_hidden(win))
        self.hidden_btn.hide()
        bottom.addWidget(self.hidden_btn)
        bottom.addStretch(1)
        self.render_label = CaptionLabel("", self)
        bottom.addWidget(self.render_label)
        listed.addLayout(bottom)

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

    def _pair(self, label: QWidget, box: QWidget) -> QWidget:
        """A name and its box stay side by side when the line breaks."""
        both = QWidget(self)
        lay = QHBoxLayout(both)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(label)
        lay.addWidget(box)
        return both

    # -- look -------------------------------------------------------------------
    def apply_look(self) -> None:
        s = self.win.settings
        for table in self.tables():
            apply_list_look(s, table)
            engine = scrolling.engine_of(table.scrollDelagate)
            if engine is not None and table not in self._linked:
                self._linked.append(table)
                engine.stopped.connect(self._rested)
                engine.zoom = lambda notches: zoom_from(self, notches)
            table.row_cache = bool(s.qt_row_cache)
            table.setColumnHidden(COL_PLACE, not s.row_numbers)
            table.forget_rows()
            table.viewport().update()
        if self.lower is not None:
            self.lower.follow.columns()
        self.column_search.place()

    # -- one or two tables (v3.0.3) ------------------------------------------------
    def tables(self) -> list[FastTable]:
        """Those that exist; the lower one can be hidden."""
        return [self.table] if self.lower is None else [self.table, self.lower.table]

    def models(self) -> list[LibraryModel]:
        return [self.model] if self.lower is None else [self.model, self.lower.model]

    def _all_rows(self) -> list[Row]:
        return [r for model in self.models() for r in model.all_rows()]

    def _make_lower(self) -> LowerTable:
        win = self.win
        low = self.lower = LowerTable(self, self.table, win.t, win.pictures, self._scrolling)
        upper = self.visible_rows
        upper.mates, low.visible_rows.mates = (low.visible_rows,), (upper,)
        low.table.doubleClicked.connect(lambda ix: self._open_store(ix.data(ROW_ROLE)))
        low.table.customContextMenuRequested.connect(lambda pos: self._context_menu(low.table, pos))
        for a, b in ((self.table, low.table), (low.table, self.table)):     # one marked game, not one in each table
            a.selectionModel().selectionChanged.connect(
                lambda new, _old, other=b: other.clearSelection() if not new.isEmpty() else None)
        low.model.tab, low.model.needle, low.model.kinds = self.model.tab, self.model.needle, self.model.kinds
        low.model.queries = self.model.queries
        low.follow.sort()
        self.stack.addWidget(low)
        self.apply_look()
        return low

    def _show_split(self, rows: list[Row], achievements: bool) -> tuple[list[Row], list[Row]]:
        """Decides whether there are two tables now; the rows of the upper and of the lower one."""
        order = self._groups(rows) if not achievements else ()
        if not any(r.group for r in rows):      # numbers from before the choice, or no prices yet
            order = ()
        if order != self._order:
            self._stand_still()
            self._order = order
            low = self.lower if self.lower is not None else self._make_lower() if order else None
            if low is not None:
                low.setVisible(bool(order))
            self.upper_head.setVisible(bool(order))
            self.stack.share()
            for table in self.tables():
                table.verticalScrollBar().setValue(0)
            self.column_search.place()
        if not order:
            return rows, []
        return [r for r in rows if r.group == order[0]], [r for r in rows if r.group != order[0]]

    def _groups(self, rows: list[Row]) -> tuple[str, ...]:
        """What the upper table shows, then what the lower one shows. With a plan: the block it is at, then all others."""
        plan = plans.active(self.win.settings)
        if plan is None:
            return playlists.split(self.win.settings)
        idents = [b["id"] for b in plan["blocks"]]
        if len(idents) < 2:
            return ()
        open_ones = {r.group for r in rows if r.fraction < 1.0 and r.counts}
        now = next((i for i in idents if i in open_ones), idents[0])
        return (now, *(i for i in idents if i != now))

    def _show_heads(self) -> None:
        plan = plans.active(self.win.settings)
        if self._order and plan is not None:
            t, blocks = self.win.t, {b["id"]: b for b in plan["blocks"]}
            texts = [plain(plans.block_text(t, blocks[i], self.win.settings)) for i in self._order if i in blocks]
            for head, key, words, model in ((self.upper_head, "plan_head_now", texts[:1], self.model),
                                            (self.lower.head, "plan_head_later", texts[1:], self.lower.model)):
                head.setText(t(key, name=" · ".join(words), n=number(model.rowCount())))
        elif self._order:
            t = self.win.t
            for head, key, group, model in ((self.upper_head, "pl_head_first", self._order[0], self.model),
                                            (self.lower.head, "pl_head_then", self._order[1], self.lower.model)):
                head.setText(t(key, name=t("pl_group_" + group), n=number(model.rowCount())))

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._place_knot()
        low = self.height() < self.LOW
        if low != self.cards[0].low:
            for card in self.cards:
                card.set_low(low)
            self.title.setHidden(low)       # the menu says it as well
            self._show_search_row()
        QTimer.singleShot(0, self, self._show_ach_table)       # the list knows its new height only then

    def _fold_ach_table(self) -> None:
        self._table_asked = self.ach_table_btn.isChecked()
        self.win.set_option("ach_table_on", self._table_asked)
        self._show_ach_table()
        self.refresh()

    def _show_perfect(self) -> None:
        """The button is only there when a game has lost its 100 %."""
        lost = self.win.live.engine.perfect.open_for(hidden_games.TOOLS) if self.mode == ACHIEVEMENTS else 0
        self.perfect_btn.setText(self.win.t("perfect_btn", n=f"{lost:,}"))
        self.perfect_btn.setVisible(lost > 0)

    def _show_ach_table(self) -> None:
        """Library, free packages, all of Steam. In a low window the list needs the place, unless somebody asks."""
        achievements, card = self.mode == ACHIEVEMENTS, self.ach_table
        table = self.last.ach_table if self.last is not None and achievements and self.win.settings.ach_table_on else None
        if table is not None:
            card.set_tight(self.height() < self.TIGHT)
            card.fill(table)
            if not self._table_asked:
                left = self.stack.height() - (0 if card.isVisible() else card.sizeHint().height() + 10)
                if self.isVisible() and left < self.LIST_LEFT:
                    table = None
        card.show_table(table)
        self.ach_table_btn.setVisible(achievements)
        self.ach_table_btn.setChecked(table is not None)

    def _show_search_row(self) -> None:
        """A low window needs the place for the list; a search that is in use stays visible."""
        self.column_search.setVisible(self.height() >= self.LOW or any(self.column_search.queries().values()))

    # -- live data ----------------------------------------------------------------
    def load(self) -> None:
        achievements = self.mode == ACHIEVEMENTS
        self._ach_loaded |= achievements
        self.win.live.load(achievements)

    def refresh(self) -> None:
        self.win.live.ask(self.mode)

    def _place_knot(self) -> None:
        """A wide window has room beside the buttons: there the knot is as high as title, buttons and numbers together."""
        big = self.width() >= self.WIDE and self.height() >= self.LOW and self.knot.mode != "off"
        side = self.KNOT
        if big and self.height() < self.ROOMY:
            edge = self.layout().contentsMargins()
            room = self.width() - edge.left() - edge.right()
            high = self.beside.heightForWidth(room)
            side = min(side, high)
            # beside the knot the buttons could need one more line: then it stays in its card
            big = self.beside.heightForWidth(room - side - self.head.spacing()) <= high
        if big:
            self.knot.set_side(side)
        if big != self.knot_big:
            self.knot_big = big
            if big:
                self.card_running.set_picture(None)
                self.head.addWidget(self.knot, 0, Qt.AlignmentFlag.AlignCenter)
                self.knot.show()
            else:
                self.head.removeWidget(self.knot)
                self.knot.setParent(self.card_running)
                self.card_running.set_picture(self.knot)
                self.knot.set_mode(self.knot.mode)

    def _feed_knot(self) -> None:
        """The knot shows all that runs, whichever list is open: both kinds of run share the 32 places at Steam."""
        states = [self._state(mode) for mode in (PLAYTIME, ACHIEVEMENTS)]
        self.knot.set_work(*(0 if state.standby else state.active for state in states))
        if self.last is not None:
            self._knot_ring(ACHIEVEMENT, self.last.unlocked)
        self._knot_tip()

    def _knot_free(self, status) -> None:
        self.knot.set_work(self.knot.play, self.knot.achievements, bool(status.claiming))
        self._knot_ring(PACKAGE, status.claimed)
        self._knot_tip()

    def _knot_ring(self, what: int, count: int) -> None:
        before = self._knot_seen.get(what)
        self._knot_seen[what] = count
        if before is not None and count > before:
            self.knot.ring(what, count - before)

    def _knot_tip(self) -> None:
        t, k = self.win.t, self.knot
        lines = [t(key, n=n) for key, n in (("knot_tip_play", k.play), ("knot_tip_ach", k.achievements)) if n]
        if k.packages:
            lines.append(t("knot_tip_free"))
        k.setToolTip("\n".join(lines) or t("knot_tip_cold"))

    def _knot_may_move(self) -> bool:
        win, s = self.window(), self.win.settings
        return not (win.isMinimized() or (s.qt_glow_only_active and not win.isActiveWindow())
                    or (s.qt_glow_pause_scroll and self._scrolling()))

    def _bad_request(self) -> None:
        """Four quick clicks on the knot, in version 4.0.0: the answer of the web to a request that makes no sense."""
        t = self.win.t
        bar = InfoBar(InfoBarIcon.ERROR, t("knot_400_title"), t("knot_400_text", n=self._state(self.mode).slots or STEAM_PARALLEL_LIMIT),
                      orient=Qt.Orientation.Vertical, duration=12000, position=InfoBarPosition.NONE, parent=self)
        bar.show()
        bar.adjustSize()
        spot = self.knot.mapTo(self, self.knot.rect().bottomLeft())         # right below the knot, and inside the page
        bar.move(max(8, min(spot.x(), self.width() - bar.width() - 28)), spot.y() + 8)

    def _scrolling(self) -> bool:
        return any(scrolling.is_moving(table.scrollDelagate) for table in self.tables())

    def _rested(self) -> None:
        """The list stands still: show what arrived meanwhile."""
        if self._waiting is not None:
            QTimer.singleShot(0, self._show_waiting)

    def _show_waiting(self) -> None:
        if self._waiting is not None and not self._scrolling():
            self.on_snapshot(self._waiting)

    def _second(self) -> None:
        self._show_waiting()
        last = self.last
        if last is None or not self.isVisible() or self.window().isMinimized() or self._scrolling():
            return
        if self.mode not in self._views:     # the first numbers of this view failed or got lost: ask again
            self.refresh()
            return
        if time.monotonic() < self._not_before:
            return
        if last.playtime.on or last.achievements.on or last.playtime.starting or last.achievements.starting:
            self.refresh()

    def on_snapshot(self, snap: Snapshot) -> None:
        self._views[snap.mode] = snap
        if snap.mode != self.mode:   # the view was switched meanwhile (its own numbers are on the way), or a look ahead
            return
        if self._scrolling():        # never let new numbers disturb the glide
            self._waiting = snap
            return
        self._waiting = None
        self._show(snap)
        other = ACHIEVEMENTS if self.mode == PLAYTIME else PLAYTIME
        if snap.view.rows and other not in self._views:
            self.win.live.ask(other)         # so that the first switch finds its list as well

    def _show(self, snap: Snapshot) -> None:
        self.last = snap
        self._not_before = time.monotonic() + 10 * snap.cost
        state = self._state(self.mode)
        achievements = self.mode == ACHIEVEMENTS
        endless = self.win.t("endless_label") if state.endless else ""
        parts = self._show_split(snap.view.rows, achievements)
        for model, rows in zip(self.models(), parts):
            model.set_rows(rows, achievements=achievements, loading=snap.loading, endless=endless)
        self.win.pictures.library(r.appid for r in snap.view.rows)
        self._show_extra_columns()
        self._update_numbers()
        self._say_demos()

    def _say_demos(self) -> None:
        text = demo_check.warning(self.win.t, self.win.settings)
        if text != self.demo_note.text():
            self.demo_note.setText(text)
        self.demo_note.setVisible(bool(text))

    def sync_kinds(self) -> None:
        """v4.0.6: the boxes were ticked somewhere else, on the settings page or on a phone."""
        for kind, key in KIND_OPTIONS:
            box = self.kind_boxes[kind]
            box.blockSignals(True)
            box.setChecked(bool(getattr(self.win.settings, key)))
            box.blockSignals(False)
        self._say_demos()
        self.apply_search()

    def _show_extra_columns(self) -> None:
        """Playthrough times and owners only take room when they are wanted and at least one is known."""
        s = self.win.settings
        for col, wanted in ((COL_BEAT, s.beat_column and beat_times.any_shown()), (COL_OWNER, family.shows_owner(s))):
            if self.table.isColumnHidden(col) == bool(wanted):
                if not wanted:
                    self.column_search.box(col).clear()
                for table in self.tables():
                    table.setColumnHidden(col, not wanted)
                self.column_search.place()
        self.kind_boxes[KIND_FAMILY].setVisible(family.borrowed_count(family.current()) > 0)

    def _cards_text(self, st) -> None:
        """While the sweep runs, the button counts down."""
        name = plain(self.win.t("cards_open"))
        self.cards_btn.setText(f"{name} · {st.drops}" if st.on and st.drops else name)

    def _state(self, mode: str) -> RunState:
        if self.last is None:
            return RunState()
        return self.last.playtime if mode == PLAYTIME else self.last.achievements

    def _state_text(self) -> str:
        t, snap = self.win.t, self.last
        state = self._state(self.mode)
        if snap is None or not (state.on or state.starting):
            return ""
        if state.takeover:
            return t("takeover_row", count=state.takeover)
        if snap.waiting_for_steam:
            return t("qt_wait_steam")
        net = self.win.live.engine.net
        if net.offline:
            return "📡 " + t("net_state_offline", clock=format_eta_duration(t, net.seconds()))
        if state.starting:
            return t("qt_starting")
        if snap.own_play:
            return t("play_paused_status", games=", ".join(snap.own_play))
        if snap.other_play:
            return t("od_paused_status", games=snap.other_play)
        if self.mode in snap.schedule_paused:
            return t("qt_paused_schedule")
        if snap.loads and state.on:
            return t("dl_wait")
        if snap.cards_held and state.on:
            return t("cards_paused")
        if snap.used >= STEAM_PARALLEL_LIMIT:
            running = [f"{sign}{self._state(mode).active}" for mode, sign in ((PLAYTIME, "⏱"), (ACHIEVEMENTS, "🏆"))
                       if self._state(mode).on]
            return t("pill_pool_full", parts=" · ".join(running) or str(snap.used))
        return t("standby_card_value") if state.standby else ""

    def _update_numbers(self) -> None:
        t, snap = self.win.t, self.last
        for mode, btn in self.run_buttons.items():
            btn.setVisible(mode == self.mode)
            state = self._state(mode)
            btn.show_state(state.on or state.starting)
        self.test_btn.setEnabled(not (self._state(PLAYTIME).on or self._state(PLAYTIME).takeover))
        self.state_label.setText(self._state_text())
        self.reload_btn.setEnabled(not (snap and snap.loading))
        achievements = self.mode == ACHIEVEMENTS
        self.card_done.title.setText(capitals(t("card_done_ach" if achievements else "card_done")))
        view = snap.view if snap else None
        if view is None or not view.rows:
            for card in self.cards:
                card.set("–")
            state = self._state(self.mode)
            if state.takeover:       # right after an update the games already run
                self.card_running.set(f"{state.takeover} / {state.slots}")
            self.overall.setValue(0)
            self.overall_text.setText(t("library_missing") if snap and not snap.loading else t("library_loading"))
        else:
            state = self._state(self.mode)
            waiting = state.queued if state.on else snap.hidden_open + sum(1 for r in view.rows if r.counts and r.fraction < 1.0
                                                                            and r.state in ("open", "waiting"))
            self.card_running.set(t("standby_card_value") if state.standby else f"{state.active} / {state.slots}")
            self.card_queue.set(number(waiting))
            self.card_done.set(f"{number(view.done)} / {number(view.counted)}", f"{view.fraction * 100:.1f} %")
            self.card_eta.set(snap.eta.value, snap.eta.sub)
            self.card_eta.setToolTip(snap.eta.why)
            self.overall.setValue(int(view.fraction * 1000))
            if achievements and snap.ach_line:
                text = snap.ach_line
            else:
                text = t("overall_text", percent=f"{view.fraction * 100:.1f}", done=number(view.done),
                         total=number(view.counted), all=number(len(view.rows)))
            if snap.kept:
                text += "  ·  " + t("kept_from", age=age_text(snap.kept))
            if snap.loading:
                text += "  ·  " + t("library_loading")
            self.overall_text.setText(text)
        self._feed_knot()
        self._show_ach_table()
        every = self._all_rows()
        counts = count_achievement_tabs(every)
        for tab, n in counts.items():
            self.tabs.setItemText(tab, t("ach_tab_" + tab, n=number(n)))
        if achievements:
            self.retry_btn.setText(t("ach_retry_menu_all", n=number(counts[ACH_TAB_CHECKED])))
            self.retry_btn.setVisible(self.model.tab == ACH_TAB_CHECKED and counts[ACH_TAB_CHECKED] > 0)
        missing = sum(1 for r in every if r.blocked) if achievements and self.win.settings.dlc_button else 0
        self.dlc_btn.setText(t("dlcs_btn", n=number(missing)))
        self.dlc_btn.setVisible(missing > 0)
        self._show_perfect()
        self.count_label.setText(t("qt_rows_shown", shown=number(sum(m.rowCount() for m in self.models())),
                                   total=number(len(every))))
        hidden = snap.hidden if snap and self.win.settings.hide_note else 0
        self.hidden_btn.setText(t("hide_count_line", n=number(hidden)))
        self.hidden_btn.setVisible(hidden > 0)
        self._show_heads()
        total = snap.total if snap else None
        self.total_text.setVisible(bool(total and total.why))
        if total and total.why:
            self.total_text.setText(f"{t('total_eta_title')}: {total.value}" + (f" · {total.sub}" if total.sub else ""))
            self.total_text.setToolTip(total.why)
        self._look_for_gpu()

    def _look_for_gpu(self) -> None:
        """Windows needs several hundred calls to name the libraries of a program, and after each of them the window
        waits for Python's lock. Once a second and in the window that made it hang."""
        now = time.monotonic()
        if now < self._next_gpu:
            return
        self._next_gpu = now + GPU_EVERY_S

        def show(gpu: object) -> None:
            t = self.win.t
            self.render_label.setText(t("qt_gpu_warn", dlls=", ".join(gpu)) if gpu and isinstance(gpu, list)
                                      else t("qt_render_info", backend=gpu_guard.qt_render_backend()))
        in_background(self, gpu_guard.gpu_render_modules, show)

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
        ids = [r.appid for r in self._all_rows() if r.state == "checked"]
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
        self._stand_still()
        bar, height = self.table.verticalScrollBar(), max(1, self.table.verticalHeader().defaultSectionSize())
        self._places[self.mode] = bar.value() // height if self.mode in self._views else 0
        self._waiting = None
        self.mode = mode
        self.title.setText(self.names[mode])
        self.mode_changed.emit(mode)
        self._sync_mode_boxes()
        if mode == ACHIEVEMENTS and not self._ach_loaded:
            self._ach_loaded = True
            self.win.live.load(True, silent=True)
        known, last = self._views.get(mode), self.last
        if known is not None:       # at once, the engine sends today's numbers right after
            self._show(replace(known, playtime=last.playtime, achievements=last.achievements, loading=last.loading)
                       if last is not None else known)
            self.table.updateGeometries()       # the scroll bar learns the new length now, not later
            bar.setValue(self._places.get(mode, 0) * height)
        elif last is not None:      # never the list of the other view: it looked as if the switch did nothing
            self._show(replace(last, mode=mode, view=LibraryView([], 0.0, 0, 0), loading=True, ach_line="", ach_table=None))
        else:
            self._update_numbers()
        self.refresh()

    def reread(self) -> None:
        """Other settings are loaded (another Steam account): show them instead of writing the old ones back."""
        s = self.win.settings
        self.search_timer.stop()
        widgets = [(self.search, lambda: self.search.setText(s.name_filter or ""))]
        widgets += [(box, lambda b=box, k=key: b.setChecked(bool(getattr(s, k))))
                    for (kind, key) in KIND_OPTIONS for box in (self.kind_boxes[kind],)]
        for widget, show in widgets:
            widget.blockSignals(True)
            show()
            widget.blockSignals(False)
        self._sync_mode_boxes()
        self.apply_search()

    def _slots_key(self) -> str:
        """With shared places the number of all places counts, not the fixed one for playtime."""
        return slot_share.slots_key(self.win.settings) if self.mode == PLAYTIME else SLOT_KEYS[self.mode]

    def _sync_mode_boxes(self) -> None:
        """Order list and number of games at once belong to the shown mode."""
        s, t = self.win.settings, self.win.t
        key, prefix, orders, random_order = ORDERS[self.mode]
        self.order.blockSignals(True)
        if self._mode_of_boxes != self.mode:
            self._mode_of_boxes = self.mode
            self.order.clear()
            self.order.addItems([t(prefix + o) for o in orders])
        value = getattr(s, key)
        self.order.setCurrentIndex(orders.index(value) if value in orders else 0)
        self.order.blockSignals(False)
        plan = plans.active(s) if self.mode == PLAYTIME else None
        self.order_pair.setVisible(plan is None)        # every block has an order of its own
        if plan is not None:
            value = random_order if any(b["order"] == random_order for b in plan["blocks"]) else ""
        self.slots_label.setText(t("achievements_max_parallel") + ":")
        self.shuffle_btn.setVisible(value == random_order)
        for tab in ACH_TABS:
            self.tabs.widget(tab).setVisible(self.mode == ACHIEVEMENTS or tab in PT_TABS)
        for model in self.models():
            model.tab = self._tab_of[self.mode]     # the rows follow in _show()
        self.tabs.setCurrentItem(self.model.tab)
        self.fast_btn.setVisible(self.mode == ACHIEVEMENTS)
        self.test_btn.setVisible(self.mode == PLAYTIME)
        self.what_pair.setVisible(self.mode == PLAYTIME)
        self.lists_btn.setVisible(self.mode == PLAYTIME)
        self.plan_btn.setVisible(plan is not None)
        self._show_panel()
        self.dice_btn.setVisible(self.mode == PLAYTIME)
        self.cards_btn.setVisible(self.mode == PLAYTIME)
        self.sync_playlists()               # and the number of games at once
        self.retry_btn.setVisible(False)

    def sync_playlists(self) -> None:
        """The box shows the plans and lists as they are now."""
        if self.panel is not None:
            self.panel.sync()
        else:
            self.show_plans()

    def show_plans(self) -> None:
        s, t = self.win.settings, self.win.t
        shown = self.panel.shown() if self.panel is not None else s
        planned = plans.active(shown) is not None
        entries = [(i, plain(sf.choice_text(t, text))) for i, text in pf.plan_choices(t, shown)] if planned else \
            [(i, plain(text)) for i, text in playlists.choices(t, s)]
        entries.append((boom.MENU, plain(t("boom_name"))))      # only opens the warning
        if [(self.what.itemData(i), self.what.itemText(i)) for i in range(self.what.count())] != entries \
                or self.what.currentData() != (shown.plan_active if planned else s.playlist_active):
            self.what.blockSignals(True)
            self.what.clear()
            for ident, text in entries:
                self.what.addItem(text, userData=ident)
            self.what.setCurrentIndex(max(0, self.what.findData(shown.plan_active if planned else s.playlist_active)))
            self.what.blockSignals(False)
        self._show_slots()

    def sync_panel(self) -> None:
        """Something was changed elsewhere: on a phone, in a dialog."""
        if self.panel is not None:
            self.panel.sync()

    def _the_panel(self) -> PlanPanel:
        if self.panel is None:
            self.panel = PlanPanel(self.win, self)
            self.panel_place.addWidget(self.panel, 1)
            self.panel.hide()
        return self.panel

    def _show_panel(self) -> None:
        """The blocks of the plan in place of the list, or the list again."""
        on = self.mode == PLAYTIME and self.plan_btn.isChecked()
        if on or self.panel is not None:
            self._the_panel().setVisible(on)
        self.list_box.setVisible(not on)

    def open_plan(self, section: str = "") -> None:
        self.plan_btn.setChecked(True)
        self._show_panel()
        if section:
            self._the_panel().show_section(section)

    def _show_slots(self) -> None:
        """A playlist brings its own number of games at once; then the box only shows it."""
        s, value, own = self.win.settings, getattr(self.win.settings, self._slots_key()), False
        chosen = playlists.active(s) if self.mode == PLAYTIME else None
        plan = plans.compiled(s) if self.mode == PLAYTIME else None
        if plan is not None:
            value = slot_share.playtime_slots(playlists.view(s))
            own = plan.most > 0 or any(b["parallel"] for b in plan.plan["blocks"])
        if chosen is not None and (chosen["id"] not in playlists.MODES or chosen["parallel"] > 0):
            value, own = slot_share.playtime_slots(playlists.view(s)), True
        self.slots.blockSignals(True)
        self.slots.setValue(value)
        self.slots.setEnabled(not own)
        self.slots.blockSignals(False)

    def _what_changed(self, _i: int) -> None:
        if self.what.currentData() == boom.MENU:
            self.sync_playlists()           # what was chosen stays chosen
            self.win.boom.open()
            return
        ident = self.what.currentData() or ""
        if plans.active(self.win.settings) is not None:
            if ident.startswith(plans.NEW):
                self.open_plan()
            self._the_panel().choose(ident)
        else:
            playlists_dialog.choose(self.win, ident)
        self._sync_mode_boxes()
        self.refresh()

    def _order_changed(self, i: int) -> None:
        key, _prefix, orders, _random = ORDERS[self.mode]
        if 0 <= i < len(orders) and getattr(self.win.settings, key) != orders[i]:
            self.win.set_option(key, orders[i])
            self._sync_mode_boxes()
            self.refresh()

    def _stand_still(self) -> None:
        """Another list is about to be shown: a glide of the old one ends here."""
        for table in self.tables():
            engine = scrolling.engine_of(table.scrollDelagate)
            if engine is not None:
                engine.stop()

    def set_tab(self, tab: str) -> None:
        self._stand_still()
        self._tab_of[self.mode] = tab
        for model, table in zip(self.models(), self.tables()):
            model.set_filter(tab=tab)
            table.verticalScrollBar().setValue(0)
        self._update_numbers()

    def start_tab(self, mode: str) -> None:
        """The view is about to be opened: with the list the settings name (v3.0.3)."""
        tab = list_start.tab(self.win.settings, mode)
        if not list_start.every_time(self.win.settings) or tab == self._tab_of[mode]:
            return
        self._places[mode] = 0
        if mode == self.mode:
            self.tabs.setCurrentItem(tab)
            self.set_tab(tab)
        else:
            self._tab_of[mode] = tab

    def _kind_changed(self, key: str, on: bool) -> None:
        self.win.set_option(key, on)
        self._say_demos()
        self.apply_search()
        self.refresh()

    def apply_search(self) -> None:
        text = self.search.text().strip()
        # The name search also limits what a start includes; a number is only looked up.
        name = "" if text.isdigit() else text
        if name != self.win.settings.name_filter:
            self.win.set_option("name_filter", name)
            self.refresh()
        for model in self.models():
            model.set_filter(needle=text, kinds={k for k, b in self.kind_boxes.items() if b.isChecked()},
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

        missing = demo_check.tip(t, row.appid) or licence.tip(t, row.appid)
        if missing:
            why = Action(FIF.INFO, mnemonic_safe(plain(missing)), menu)
            why.setEnabled(False)
            menu.addAction(why)
            menu.addSeparator()
        if self.mode == ACHIEVEMENTS:
            add(FIF.CERTIFICATE, "lib_ctx_start_ach", lambda: self._start_single_achievements(row))
            if row.state in ("done", "checked"):
                add(FIF.SYNC, "lib_ctx_requeue_ach", lambda: live.requeue([row.appid], row.name))
            if row.state == "checked":
                add(FIF.UPDATE, "dlcs_again" if row.detail == dlc_sets.MISSING else "lic_retry" if row.detail else "lib_ctx_retry_protected", lambda: live.requeue([row.appid], protected=True))
            if row.blocked:
                add(FIF.INFO, "dlcs_ctx", lambda: dlc_dialog.open_missing(self.win, row.appid))
        else:
            add(FIF.PLAY, "lib_ctx_start_playtime", lambda: live.start_single(PLAYTIME, row.appid))
            if row.appid < FIRST_DEMO_APPID:
                add(FIF.TAG, "price_ctx_own", lambda: ask_own_price(self.win, row.appid, row.name))
                add(FIF.HISTORY, "beat_ctx_own", lambda: self.ask_own_time(row))
                add(FIF.EDIT, "jot_open", lambda: jotter_dialog.open_note(self.win, row.appid, row.name))
                add(FIF.SEARCH, "beat_ctx_lookup", lambda: webbrowser.open(beat_times.LOOKUP_PAGE + quote(row.name)))
                add(FIF.SPEED_HIGH, "chase_open", lambda: chase_dialog.open_chase(self.win, row.appid))
                menu.addMenu(playlists_dialog.menu(self.win, menu, row.appid))
                menu.addMenu(companions_dialog.menu(self.win, menu, row.appid))
        menu.addSeparator()
        if row.appid < FIRST_DEMO_APPID:
            add(FIF.CERTIFICATE, "lib_ctx_ach_view", lambda: self.win.open_achievements(row.appid, row.name))
            add(FIF.DOCUMENT, "gn_open", lambda: open_news(self.win, row.appid, row.name))
        add(FIF.GLOBE, "free_ctx_open_steam", lambda: self._open_store(row))
        if row.appid < FIRST_DEMO_APPID:
            add(FIF.EDIT, "sed_open_btn", lambda: self.win.open_saves(row.appid, True))
            if game_cheats.Definitions.load().game(row.appid) is not None:
                menu.addAction(Action(FIF.GAME, mnemonic_safe(plain(game_cheats.menu_label(t.language))), menu,
                                      triggered=lambda *_a: self.win.open_cheats(row.appid)))
            add(FIF.SAVE, "save_open", lambda: self.win.open_saves(row.appid))
        if row.appid in hidden_games.ids(self.win.settings):        # it runs, so it is shown all the same
            add(FIF.VIEW, "hide_back", lambda: hidden_dialog.set_hidden(self.win, [row.appid], False))
        else:
            add(FIF.HIDE, "hide_btn", lambda: hidden_dialog.hide_game(self.win, row.appid, row.name))
        add(FIF.COPY, "lib_ctx_copy_appid", lambda: self._copy(str(row.appid)), appid=row.appid)
        return menu

    def _copy(self, appid: str) -> None:
        QApplication.clipboard().setText(appid)
        tell(self.win, self.win.t("free_copied_id", id_label=f"App {appid}"))

    def ask_own_time(self, row: Row) -> None:
        t, path = self.win.t, cfg.DATA_DIR / beat_times.OWN_FILE_NAME
        own = beat_times.load_own(path)
        answer = ask_text(self.win, plain(t("beat_own_title")), plain(t("beat_own_prompt", name=row.name)),
                          f"{own[row.appid]:g}" if row.appid in own else "")
        if answer is not None:
            self.save_own_time(row, answer.strip())

    def save_own_time(self, row: Row, text: str) -> None:
        t, path = self.win.t, cfg.DATA_DIR / beat_times.OWN_FILE_NAME
        hours, own = beat_times.parse_hours(text), beat_times.load_own(path)
        if hours is None and text:
            tell(self.win, t("beat_own_bad"), error=True)
            return
        own.pop(row.appid, None)
        if hours is not None:
            own[row.appid] = hours
        try:
            beat_times.save_own(path, own)
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            return
        tell(self.win, t("beat_own_saved", name=row.name, hours=beat_times.text(hours)))
        self.win.live.refresh_targets()

    def _start_single_achievements(self, row: Row) -> None:
        t = self.win.t
        if self._ask(plain(t("lib_ctx_start_ach")), f"{row.name}\n\n{t('tray_confirm_achievements')}"):
            self.win.live.start_single(ACHIEVEMENTS, row.appid)

    def _context_menu(self, table: FastTable, pos: QPoint) -> None:
        row = table.indexAt(pos).data(ROW_ROLE)
        if row is not None:
            self.game_menu(row).exec(table.viewport().mapToGlobal(pos))
