"""Main window of the Qt preview: Fluent look, navigation on the left."""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import threading
from typing import Optional

from PySide6.QtCore import QModelIndex, QPoint, QPointF, QRect, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QLinearGradient, QPainter, QPen, QPixmap, QStaticText
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QStyleOptionViewItem,
                               QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ColorPickerButton, ComboBox,
                                ExpandGroupSettingCard, FlowLayout, FluentIcon as FIF, FluentWindow, InfoBar,
                                InfoBarPosition, NavigationItemPosition, PrimaryPushButton,
                                ProgressBar, PushButton, ScrollArea, SearchLineEdit, SegmentedWidget,
                                SettingCard, SettingCardGroup, SimpleCardWidget, SpinBox, StrongBodyLabel,
                                SwitchButton, TableItemDelegate, TableView, Theme,
                                TitleLabel, getFont, isDarkTheme, setTheme, setThemeColor, themeColor)

from .. import __version__
from .. import config as cfg
from ..config import Settings, save_settings
from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, Game
from . import designs, gpu_guard, scrolling
from .glow import GlowOverlay
from .models import (CELL_ROLE, COL_APPID, COL_KIND, COL_NAME, COL_PLAYED, COL_PROGRESS, COL_STATE,
                     LibraryFilter, LibraryModel)
from .rows import STATE_DONE, STATE_OPEN, build_rows, demo_games

THEMES = {"auto": Theme.AUTO, "light": Theme.LIGHT, "dark": Theme.DARK}


def plain(text: str) -> str:
    """Label without the leading emoji the Tk version uses (Fluent shows real icons)."""
    text = (text or "").strip()
    while text and not (text[0].isalnum() or text[0] in "([\"'"):
        text = text[1:].lstrip()
    return text


def mnemonic_safe(text: str) -> str:
    return text.replace("&", "&&")   # Qt would turn "&" into a keyboard shortcut


def clamp(value, low, high, default):
    try:
        return max(low, min(high, int(value)))
    except (TypeError, ValueError):
        return default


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


class OverviewPage(QWidget):
    loaded = Signal(object, object)   # games (list[Game] | None), error text

    def __init__(self, win: "MainWindow") -> None:
        super().__init__(win)
        self.setObjectName("overview")
        self.win = win
        t = win.t
        self.mode = "playtime"
        self.games: list[Game] = []
        self.load_error = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 20, 28, 16)
        root.setSpacing(12)

        # title row + mode switch
        top = QHBoxLayout()
        top.addWidget(TitleLabel(plain(t("tab_dashboard")), self))
        top.addStretch(1)
        self.modes = SegmentedWidget(self)
        self.modes.addItem("playtime", t("view_playtime"), lambda: self.set_mode("playtime"))
        self.modes.addItem("achievements", t("view_achievements"), lambda: self.set_mode("achievements"))
        self.modes.setCurrentItem("playtime")
        top.addWidget(self.modes)
        root.addLayout(top)

        banner = CaptionLabel("💡 " + t("qt_preview_banner"), self)
        banner.setWordWrap(True)
        root.addWidget(banner)

        # stat cards
        cards = QHBoxLayout()
        cards.setSpacing(10)
        self.card_total = StatCard(t("st_games"), self)
        self.card_open = StatCard(t("qt_state_open"), self)
        self.card_done = StatCard(plain(t("state_finished")), self)
        self.card_hours = StatCard(t("st_hours"), self)
        for c in (self.card_total, self.card_open, self.card_done, self.card_hours):
            cards.addWidget(c, 1)
        self.cards = (self.card_total, self.card_open, self.card_done, self.card_hours)
        root.addLayout(cards)

        self.overall = ProgressBar(self)
        self.overall.setRange(0, 1000)
        self.overall.setFixedHeight(6)
        root.addWidget(self.overall)

        # filters
        flt = QHBoxLayout()
        flt.addWidget(StrongBodyLabel(t("library"), self))
        flt.addSpacing(10)
        self.kind_boxes: dict[str, CheckBox] = {}
        s = win.settings
        for kind, key in ((KIND_GAME, "include_games"), (KIND_FREE, "include_free"),
                          (KIND_APP, "include_apps"), (KIND_EXTRA, "include_extra")):
            box = CheckBox(mnemonic_safe(t(key)), self)
            box.setChecked(bool(getattr(s, key, True)))
            box.stateChanged.connect(self._kinds_changed)
            flt.addWidget(box)
            self.kind_boxes[kind] = box
        flt.addStretch(1)
        self.reload_btn = PushButton(FIF.SYNC, plain(t("reload")), self)
        self.reload_btn.clicked.connect(lambda: self.load(force=True))
        flt.addWidget(self.reload_btn)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.setText(s.name_filter or "")
        self._search_timer = QTimer(self, singleShot=True, interval=120)
        self._search_timer.timeout.connect(lambda: self._apply_search())
        self.search.textChanged.connect(lambda _t: self._search_timer.start())
        flt.addWidget(self.search)
        root.addLayout(flt)

        # the table
        self.model = LibraryModel(t, self)
        self.proxy = LibraryFilter(self)
        self.proxy.setSourceModel(self.model)
        self.table = TableView(self)
        self.table.delegate = LibraryDelegate(self.table)
        self.table.setItemDelegate(self.table.delegate)
        self.table.setModel(self.proxy)
        self.table.setSortingEnabled(True)
        self.table.setBorderVisible(True)
        self.table.setBorderRadius(8)
        self.table.setWordWrap(False)
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(TableView.EditTrigger.NoEditTriggers)
        hh = self.table.horizontalHeader()
        hh.setSectionResizeMode(COL_NAME, QHeaderView.ResizeMode.Stretch)
        for col, width in ((COL_APPID, 100), (COL_KIND, 150), (COL_PLAYED, 90), (COL_PROGRESS, 230),
                           (COL_STATE, 150)):
            hh.setSectionResizeMode(col, QHeaderView.ResizeMode.Interactive)
            self.table.setColumnWidth(col, width)
        self.table.sortByColumn(COL_NAME, Qt.SortOrder.AscendingOrder)
        self.table.doubleClicked.connect(self._open_store)
        root.addWidget(self.table, 1)

        bottom = QHBoxLayout()
        self.count_label = CaptionLabel("", self)
        bottom.addWidget(self.count_label)
        bottom.addStretch(1)
        self.render_label = CaptionLabel("", self)
        bottom.addWidget(self.render_label)
        root.addLayout(bottom)

        self.loaded.connect(self._on_loaded)
        self._kinds_changed()
        self.apply_look()

    # -- look -------------------------------------------------------------------
    def apply_look(self) -> None:
        s = self.win.settings
        self.table.verticalHeader().setDefaultSectionSize(clamp(s.qt_row_height, 20, 60, 30))
        self.table.setAlternatingRowColors(bool(s.qt_alt_rows))
        self.table.delegate.set_font_scale(clamp(s.qt_font_scale, 80, 150, 100))
        apply_scrolling(s, self.table.scrollDelagate, self.table,
                        row_px=self.table.verticalHeader().defaultSectionSize())
        self.table.viewport().update()

    # -- data -------------------------------------------------------------------
    def load(self, force: bool = False) -> None:
        s = self.win.settings
        self.reload_btn.setEnabled(False)
        self.count_label.setText(self.win.t("loading"))
        demo = clamp(s.qt_demo_rows, 0, 200_000, 0)

        def work() -> None:
            games: Optional[list[Game]] = None
            err = ""
            if s.api_key or s.steam_path or not s.validate():
                try:
                    from ..library import fetch_library
                    games = fetch_library(s.api_key, s.steam_id, s.steam_path, s.extra_appids)
                except Exception as exc:  # noqa: BLE001 – shown in the window
                    err = str(exc)
            games = list(games or [])
            if demo:
                games += demo_games(demo)
            self.loaded.emit(games, err)

        threading.Thread(target=work, name="qt-load-library", daemon=True).start()

    def _on_loaded(self, games, err) -> None:
        self.games = games or []
        self.load_error = err
        self.reload_btn.setEnabled(True)
        if err:
            InfoBar.warning(self.win.t("library"), err, duration=8000, position=InfoBarPosition.TOP_RIGHT,
                            parent=self.win)
        self.rebuild()

    def rebuild(self) -> None:
        s = self.win.settings
        done = cfg.load_done(cfg.DONE_FILE) if self.mode == "playtime" else set()
        ach_done = cfg.load_done(cfg.ACHIEVEMENTS_DONE_FILE) if self.mode == "achievements" else set()
        rows = build_rows(self.games, mode=self.mode, done=done, ach_done=ach_done,
                          excluded=set(s.excluded or []), target_hours=float(s.hours_per_game or 0),
                          skip_above_hours=float(s.skip_above_hours or 0))
        self.model.set_rows(rows)
        self.table.sortByColumn(self.table.horizontalHeader().sortIndicatorSection(),
                                self.table.horizontalHeader().sortIndicatorOrder())
        self._update_numbers()

    def _update_numbers(self) -> None:
        t = self.win.t
        kinds = self.proxy.kinds()
        rows = [r for r in self.model.rows() if r.kind in kinds]
        total = len(rows)
        done = sum(1 for r in rows if r.state == STATE_DONE)
        open_ = sum(1 for r in rows if r.state == STATE_OPEN)
        hours = sum(r.hours for r in rows)
        self.card_total.set(f"{total:,}".replace(",", "."))
        self.card_open.set(f"{open_:,}".replace(",", "."))
        self.card_done.set(f"{done:,}".replace(",", "."), f"{(done / total * 100) if total else 0:.1f} %")
        self.card_hours.set(f"{hours:,.0f} h".replace(",", "."))
        self.overall.setValue(int(1000 * done / total) if total else 0)
        shown = self.proxy.rowCount()
        if not self.model.rows() and not self.load_error:
            self.count_label.setText(t("qt_not_loaded"))
        else:
            self.count_label.setText(t("qt_rows_shown", shown=f"{shown:,}".replace(",", "."),
                                       total=f"{len(self.model.rows()):,}".replace(",", ".")))
        gpu = gpu_guard.gpu_render_modules()
        self.render_label.setText(t("qt_gpu_warn", dlls=", ".join(gpu)) if gpu
                                  else t("qt_render_info", backend=gpu_guard.qt_render_backend()))

    def set_mode(self, mode: str) -> None:
        if mode != self.mode:
            self.mode = mode
            self.rebuild()

    def _kinds_changed(self, *_a) -> None:
        self.proxy.set_kinds({k for k, b in self.kind_boxes.items() if b.isChecked()})
        self._update_numbers()

    def _apply_search(self) -> None:
        self.proxy.set_search(self.search.text())
        self._update_numbers()

    def _open_store(self, index: QModelIndex) -> None:
        appid = self.proxy.index(index.row(), COL_APPID).data()
        if appid and int(appid) < 9_000_000:
            import webbrowser
            webbrowser.open(f"https://store.steampowered.com/app/{appid}/")


def apply_scrolling(s: Settings, delegate, widget, row_px: int = 0) -> None:
    snap = row_px if (row_px and s.qt_scroll_snap != "pixel") else 0
    scrolling.apply(delegate, widget, enabled=bool(s.qt_smooth_scroll),
                    duration_ms=clamp(s.qt_scroll_ms, 0, 600, scrolling.DEFAULT_MS),
                    fps=clamp(s.qt_scroll_fps, 0, 360, 0), acceleration=bool(s.qt_scroll_accel),
                    snap_px=snap, rows_per_notch=clamp(s.qt_scroll_rows, 1, 10, 3))


class PlaceholderPage(QWidget):
    def __init__(self, name: str, title: str, win: "MainWindow") -> None:
        super().__init__(win)
        self.setObjectName(name)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 20, 28, 20)
        lay.addWidget(TitleLabel(plain(title), self))
        text = BodyLabel(win.t("qt_coming_soon"), self)
        text.setWordWrap(True)
        lay.addWidget(text)
        btn = PrimaryPushButton(FIF.LINK, win.t("qt_btn_open_classic"), self)
        btn.clicked.connect(win.open_classic)
        btn.setFixedWidth(260)
        lay.addWidget(btn)
        lay.addStretch(1)


class DesignTile(QWidget):
    """Small picture of a design: background, two cards, a list and the accent colour."""
    clicked = Signal(str)

    def __init__(self, design: designs.Design, name: str, win: "MainWindow", parent=None) -> None:
        super().__init__(parent)
        self.design, self.name, self.win = design, name, win
        self.setFixedSize(136, 104)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.setAccessibleName(name)
        self.setToolTip(name)

    def mouseReleaseEvent(self, e) -> None:  # noqa: N802
        if e.button() == Qt.MouseButton.LeftButton and self.rect().contains(e.position().toPoint()):
            self.clicked.emit(self.design.key)

    def keyPressEvent(self, e) -> None:  # noqa: N802
        if e.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.clicked.emit(self.design.key)
        else:
            super().keyPressEvent(e)

    def paintEvent(self, _e) -> None:  # noqa: N802
        s, d = self.win.settings, self.design
        chosen = designs.get(s).key == d.key
        dark = d.mode == "dark" or (not d.mode and isDarkTheme())
        bg = designs.background(s) if d.key == "custom" else d.bg
        c1, c2 = (QColor(c) for c in (bg if bg[0] else (("#202020", "#2b2b2b") if dark else ("#f3f3f3", "#e8ecf2"))))
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        box = QRectF(3, 3, self.width() - 6, 72)
        grad = QLinearGradient(box.topLeft(), box.bottomRight())
        grad.setColorAt(0, c1)
        grad.setColorAt(1, c2)
        focus = chosen or self.hasFocus()
        p.setPen(QPen(themeColor() if focus else QColor(128, 128, 128, 90), 2.5 if focus else 1))
        p.setBrush(grad)
        p.drawRoundedRect(box, 7, 7)
        ink = QColor(255, 255, 255) if dark else QColor(0, 0, 0)
        p.setPen(Qt.PenStyle.NoPen)
        ink.setAlpha(38)
        p.setBrush(ink)
        for x in (14, 48, 82):
            p.drawRoundedRect(QRectF(x, 13, 29, 16), 3, 3)
        for y in (46, 55, 64):
            p.drawRoundedRect(QRectF(14, y, 97, 4), 2, 2)
        p.setBrush(QColor(s.qt_accent if d.key == "custom" else d.accent))
        p.drawRoundedRect(QRectF(14, 36, 58, 4), 2, 2)
        p.setPen(QColor(235, 235, 235) if isDarkTheme() else QColor(30, 30, 30))
        p.drawText(QRectF(0, 78, self.width(), 24), int(Qt.AlignmentFlag.AlignCenter), self.name)


class LookSettingsPage(ScrollArea):
    def __init__(self, win: "MainWindow") -> None:
        super().__init__(win)
        self.setObjectName("look")
        self.win = win
        t, s = win.t, win.settings
        self.setWidgetResizable(True)
        body = QWidget(self)
        body.setObjectName("lookBody")
        self.setWidget(body)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body.setStyleSheet("#lookBody{background:transparent}")
        lay = QVBoxLayout(body)
        lay.setContentsMargins(28, 20, 28, 20)
        lay.setSpacing(16)
        lay.addWidget(TitleLabel(t("qt_settings_title"), body))
        hint = CaptionLabel(t("qt_settings_hint"), body)
        hint.setWordWrap(True)
        lay.addWidget(hint)

        # designs
        lay.addWidget(StrongBodyLabel(t("qt_design"), body))
        tiles = QWidget(body)
        flow = FlowLayout(tiles)
        flow.setContentsMargins(0, 0, 0, 0)
        flow.setHorizontalSpacing(10)
        flow.setVerticalSpacing(8)
        self.tiles = []
        for d in designs.DESIGNS:
            tile = DesignTile(d, d.name or t("qt_design_custom"), win, tiles)
            tile.clicked.connect(self._design_chosen)
            flow.addWidget(tile)
            self.tiles.append(tile)
        lay.addWidget(tiles)

        basic = SettingCardGroup(t("qt_group_basic"), body)
        self.bg_card = SettingCard(FIF.BACKGROUND_FILL, t("qt_bg"), t("qt_bg_hint"), basic)
        for attr in ("qt_bg1", "qt_bg2"):
            self.bg_card.hBoxLayout.addWidget(self._color(self.bg_card, attr, "qt_bg"), 0, Qt.AlignmentFlag.AlignRight)
            self.bg_card.hBoxLayout.addSpacing(16)
        basic.addSettingCard(self.bg_card)
        # theme
        card = SettingCard(FIF.BRUSH, t("qt_theme"), t("qt_theme_hint"), basic)
        self.theme = ComboBox(card)
        self._theme_keys = ["auto", "light", "dark"]
        self.theme.addItems([t("qt_theme_auto"), t("qt_theme_light"), t("qt_theme_dark")])
        self.theme.setCurrentIndex(self._theme_keys.index(s.qt_theme) if s.qt_theme in self._theme_keys else 0)
        self.theme.currentIndexChanged.connect(self._theme_changed)
        card.hBoxLayout.addWidget(self.theme, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        basic.addSettingCard(card)
        # accent
        card = SettingCard(FIF.PALETTE, t("qt_accent"), t("qt_accent_hint"), basic)
        self.accent = ColorPickerButton(QColor(s.qt_accent or "#66c0f4"), t("qt_accent"), card)
        self.accent.colorChanged.connect(self._accent_changed)
        card.hBoxLayout.addWidget(self.accent, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        basic.addSettingCard(card)
        # mica
        basic.addSettingCard(self._switch(basic, FIF.TRANSPARENT, "qt_mica", "qt_mica_hint", "qt_mica"))
        lay.addWidget(basic)

        # light running around the window
        glow = SettingCardGroup(t("qt_glow"), body)
        glow.addSettingCard(self._combo_card(glow, FIF.HIGHTLIGHT, "qt_glow_where", "qt_glow_where_hint", "qt_glow",
                                             designs.GLOW_TARGETS))
        glow.addSettingCard(self._combo_card(glow, FIF.PALETTE, "qt_glow_colors", "qt_glow_colors_hint",
                                             "qt_glow_colors", designs.GLOW_COLORS))
        lay.addWidget(glow)
        more = ExpandGroupSettingCard(FIF.SPEED_HIGH, t("qt_glow_more"), t("qt_glow_more_hint"), body)
        more.addGroupWidget(self._combo_row(more, "qt_glow_style", "qt_glow_style", designs.GLOW_STYLES))
        more.addGroupWidget(self._spin_row(more, "qt_glow_seconds", "qt_glow_seconds", 1, 60, 6))
        more.addGroupWidget(self._spin_row(more, "qt_glow_width", "qt_glow_width", 1, 8, 2))
        more.addGroupWidget(self._spin_row(more, "qt_glow_soft", "qt_glow_soft", 0, 24, 8))
        more.addGroupWidget(self._spin_row(more, "qt_glow_strength", "qt_glow_strength", 10, 100, 90, step=5))
        more.addGroupWidget(self._spin_row(more, "qt_glow_tail", "qt_glow_tail", 5, 100, 35, step=5))
        row, row_lay = self._row(more, "qt_glow_own")
        for attr in ("qt_glow_c1", "qt_glow_c2", "qt_glow_c3"):
            row_lay.addWidget(self._color(row, attr, "qt_glow_own"))
        more.addGroupWidget(row)
        more.addGroupWidget(self._spin_row(more, "qt_glow_fps", "qt_glow_fps", 10, 120, 30, step=5))
        for key in ("qt_glow_reverse", "qt_glow_pause_scroll", "qt_glow_only_active"):
            more.addGroupWidget(self._switch_row(more, key, key))
        lay.addWidget(more)
        self._sync_design()

        apply_scrolling(s, self.scrollDelagate, self)
        adv = ExpandGroupSettingCard(FIF.DEVELOPER_TOOLS, t("qt_group_advanced"), t("qt_group_advanced_hint"), body)
        adv.addGroupWidget(self._switch_row(adv, "qt_smooth_scroll", "qt_smooth_scroll"))
        adv.addGroupWidget(self._switch_row(adv, "qt_scroll_snap", "qt_scroll_snap",
                                            on_value="row", off_value="pixel"))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_rows", "qt_scroll_rows", 1, 10, 3))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_ms", "qt_scroll_ms", 0, 600, scrolling.DEFAULT_MS, step=20))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_fps", "qt_scroll_fps", 0, 360, 0, step=1))
        adv.addGroupWidget(self._switch_row(adv, "qt_scroll_accel", "qt_scroll_accel"))
        adv.addGroupWidget(self._switch_row(adv, "qt_alt_rows", "qt_alt_rows"))
        adv.addGroupWidget(self._spin_row(adv, "qt_row_height", "qt_row_height", 20, 60, 30))
        adv.addGroupWidget(self._spin_row(adv, "qt_font_scale", "qt_font_scale", 80, 150, 100))
        adv.addGroupWidget(self._spin_row(adv, "qt_demo_rows", "qt_demo_rows", 0, 200_000, 0, step=10_000))
        lay.addWidget(adv)
        lay.addStretch(1)

    # helpers ---------------------------------------------------------------
    def _switch(self, parent, icon, title_key, hint_key, attr) -> SettingCard:
        card = SettingCard(icon, self.win.t(title_key), self.win.t(hint_key), parent)
        sw = SwitchButton(card)
        sw.setOnText(self.win.t("qt_on"))
        sw.setOffText(self.win.t("qt_off"))
        sw.setChecked(bool(getattr(self.win.settings, attr)))
        sw.checkedChanged.connect(lambda v, a=attr: self.win.set_option(a, bool(v)))
        card.hBoxLayout.addWidget(sw, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        return card

    def _row(self, parent, title_key) -> tuple[QWidget, QHBoxLayout]:
        w = QWidget(parent)
        lay = QHBoxLayout(w)
        lay.setContentsMargins(48, 12, 48, 12)
        lay.addWidget(BodyLabel(self.win.t(title_key), w))
        lay.addStretch(1)
        return w, lay

    def _switch_row(self, parent, title_key, attr, on_value=True, off_value=False) -> QWidget:
        w, lay = self._row(parent, title_key)
        sw = SwitchButton(w)
        sw.setOnText(self.win.t("qt_on"))
        sw.setOffText(self.win.t("qt_off"))
        sw.setChecked(getattr(self.win.settings, attr) == on_value if on_value is not True
                      else bool(getattr(self.win.settings, attr)))
        sw.checkedChanged.connect(lambda v, a=attr: self.win.set_option(a, on_value if v else off_value))
        lay.addWidget(sw)
        return w

    def _spin_row(self, parent, title_key, attr, low, high, default, step=1) -> QWidget:
        w, lay = self._row(parent, title_key)
        sp = SpinBox(w)
        sp.setRange(low, high)
        sp.setSingleStep(step)
        sp.setValue(clamp(getattr(self.win.settings, attr), low, high, default))
        sp.setMinimumWidth(160)
        sp.valueChanged.connect(lambda v, a=attr: self.win.set_option(a, int(v)))
        lay.addWidget(sp)
        return w

    def _combo(self, parent, attr, keys) -> ComboBox:
        box = ComboBox(parent)
        box.addItems([self.win.t(f"{attr}_{k}") for k in keys])
        value = getattr(self.win.settings, attr)
        box.setCurrentIndex(keys.index(value) if value in keys else 0)
        box.currentIndexChanged.connect(lambda i, a=attr: self.win.set_option(a, keys[i]))
        return box

    def _combo_card(self, parent, icon, title_key, hint_key, attr, keys) -> SettingCard:
        card = SettingCard(icon, self.win.t(title_key), self.win.t(hint_key), parent)
        card.hBoxLayout.addWidget(self._combo(card, attr, keys), 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        return card

    def _combo_row(self, parent, title_key, attr, keys) -> QWidget:
        w, lay = self._row(parent, title_key)
        lay.addWidget(self._combo(w, attr, keys))
        return w

    def _color(self, parent, attr, title_key) -> ColorPickerButton:
        btn = ColorPickerButton(QColor(getattr(self.win.settings, attr)), self.win.t(title_key), parent)
        btn.colorChanged.connect(lambda c, a=attr: self.win.set_option(a, c.name()))
        return btn

    def _design_chosen(self, key: str) -> None:
        design = designs.BY_KEY[key]
        self.win.set_option("qt_design", key)
        if key != "custom":   # the design brings its accent colour; it can be changed afterwards
            self.win.set_option("qt_accent", design.accent)
            self.accent.setColor(QColor(design.accent))
        self._sync_design()

    def _sync_design(self) -> None:
        design = designs.get(self.win.settings)
        self.theme.setEnabled(not design.mode)
        for tile in self.tiles:
            tile.update()

    def _theme_changed(self, i: int) -> None:
        self.win.set_option("qt_theme", self._theme_keys[i])

    def _accent_changed(self, color: QColor) -> None:
        self.win.set_option("qt_accent", color.name())


class MainWindow(FluentWindow):
    def __init__(self, settings: Settings, tr) -> None:
        super().__init__()
        self.settings = settings
        self.t = tr
        self.setWindowTitle(f"{tr('title')} v{__version__} – Qt {tr('qt_preview_tag')}")
        self.resize(1180, 780)
        self.setMinimumSize(900, 600)
        self._save_timer = QTimer(self, singleShot=True, interval=500)
        self._save_timer.timeout.connect(self._save)

        self.overview = OverviewPage(self)
        self.stats = PlaceholderPage("stats", tr("tab_stats"), self)
        self.log = PlaceholderPage("log", tr("tab_log"), self)
        self.look = LookSettingsPage(self)
        self.addSubInterface(self.overview, FIF.HOME, plain(tr("tab_dashboard")))
        self.addSubInterface(self.stats, FIF.PIE_SINGLE, plain(tr("tab_stats")))
        self.addSubInterface(self.log, FIF.DOCUMENT, plain(tr("tab_log")))
        self.addSubInterface(self.look, FIF.SETTING, tr("qt_settings_title"), NavigationItemPosition.BOTTOM)
        self.navigationInterface.addItem("classic", FIF.LINK, tr("qt_btn_open_classic"), self.open_classic,
                                         selectable=False, position=NavigationItemPosition.BOTTOM)
        self._bg_pixmap: Optional[QPixmap] = None
        self.apply_mica()
        self.glow = GlowOverlay(self, self._glow_targets, self._scrolling)
        self.glow.configure(settings)
        QTimer.singleShot(50, self.overview.load)

    def apply_mica(self) -> None:
        """Window background: Mica glass, or the two colours of the chosen design."""
        plain_bg = not designs.background(self.settings)[0]
        self.setMicaEffectEnabled(bool(self.settings.qt_mica) and plain_bg)
        self._bg_pixmap = None
        self.update()

    def paintEvent(self, e) -> None:  # noqa: N802
        c1, c2 = designs.background(self.settings)
        if not c1:
            super().paintEvent(e)
            return
        # drawn once per size: scrolling then only copies pixels instead of computing the gradient
        ratio = self.devicePixelRatioF()
        size = self.size() * ratio
        if self._bg_pixmap is None or self._bg_pixmap.size() != size:
            pix = QPixmap(size)
            pix.setDevicePixelRatio(ratio)
            grad = QLinearGradient(0, 0, self.width(), self.height())
            grad.setColorAt(0, QColor(c1))
            grad.setColorAt(1, QColor(c2))
            painter = QPainter(pix)
            painter.fillRect(self.rect(), grad)
            painter.end()
            self._bg_pixmap = pix
        QPainter(self).drawPixmap(0, 0, self._bg_pixmap)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        glow = getattr(self, "glow", None)
        if glow is not None and glow.running:
            glow.setGeometry(self.rect())
            glow.refresh_targets(force=True)

    def _glow_targets(self) -> list:
        where = self.settings.qt_glow
        out: list = []
        if where in ("window", "all"):
            rounded = sys.platform in ("win32", "darwin") and not (self.isMaximized() or self.isFullScreen())
            out.append((self.rect(), 8.0 if rounded else 0.0, True))
        page = self.overview
        if page.isVisible():
            widgets = []
            if where in ("cards", "all"):
                widgets += [(c, 3.0) for c in page.cards]
            if where in ("table", "all"):
                widgets.append((page.table, 4.0))
            out += [(QRect(w.mapTo(self, QPoint(0, 0)), w.size()), r, False) for w, r in widgets]
        return out

    def _scrolling(self) -> bool:
        return any(d.verticalSmoothScroll.fixedStepScrollEngine.stepsLeftQueue
                   for d in (self.overview.table.scrollDelagate, self.look.scrollDelagate))

    def set_option(self, attr: str, value) -> None:
        setattr(self.settings, attr, value)
        if attr in ("qt_theme", "qt_design"):
            setTheme(THEMES.get(designs.mode(self.settings), Theme.AUTO))
            self.apply_mica()
        elif attr in ("qt_bg1", "qt_bg2"):
            self.apply_mica()
        elif attr == "qt_accent":
            setThemeColor(QColor(value))
        elif attr == "qt_mica":
            self.apply_mica()
        elif attr == "qt_font_scale":
            apply_font_scale(QApplication.instance(), value)
        if attr.startswith("qt_glow") or attr in ("qt_design", "qt_accent"):
            self.glow.configure(self.settings)
        for tile in self.look.tiles:
            tile.update()
        if attr in ("qt_font_scale", "qt_row_height", "qt_alt_rows", "qt_smooth_scroll", "qt_scroll_ms", "qt_scroll_fps",
                    "qt_scroll_accel", "qt_scroll_snap", "qt_scroll_rows"):
            self.overview.apply_look()
            apply_scrolling(self.settings, self.look.scrollDelagate, self.look)
        self._save_timer.start()
        if attr == "qt_demo_rows":
            self._demo_timer = getattr(self, "_demo_timer", None) or QTimer(self, singleShot=True, interval=700)
            try:
                self._demo_timer.timeout.disconnect()
            except (RuntimeError, TypeError):
                pass
            self._demo_timer.timeout.connect(self.overview.load)
            self._demo_timer.start()

    def _save(self) -> None:
        try:
            save_settings(self.settings)
        except Exception as exc:  # noqa: BLE001
            InfoBar.error("config.json", str(exc), duration=6000, parent=self)

    def open_classic(self) -> None:
        """Start the classic Tk window (same program, without --qt-preview)."""
        import os
        from pathlib import Path
        env = dict(os.environ)
        if getattr(sys, "frozen", False):
            cmd = [sys.executable, "--classic"]
        else:
            src = str(Path(__file__).resolve().parents[2])
            env["PYTHONPATH"] = src + os.pathsep + env.get("PYTHONPATH", "")
            cmd = [sys.executable, "-c", "from steam_idle.app import main; main()"]
        try:
            subprocess.Popen(cmd, close_fds=True, env=env)
        except OSError as exc:
            InfoBar.error(self.t("qt_btn_open_classic"), str(exc), duration=6000, parent=self)

    def closeEvent(self, e) -> None:  # noqa: N802
        if self._save_timer.isActive():
            self._save_timer.stop()
            self._save()
        super().closeEvent(e)


def apply_font_scale(app: QApplication, percent) -> None:
    pct = clamp(percent, 80, 150, 100)
    base = getattr(app, "_sia_base_pt", None)
    if base is None:
        base = app.font().pointSizeF() or 9.0
        app._sia_base_pt = base  # type: ignore[attr-defined]
    font = QFont(app.font())
    font.setPointSizeF(base * pct / 100.0)
    app.setFont(font)
