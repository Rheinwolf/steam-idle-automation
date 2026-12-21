"""Main window of the Qt preview: Fluent look, navigation on the left."""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import threading
from typing import Optional

from PySide6.QtCore import QModelIndex, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QStyleOptionViewItem,
                               QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ColorPickerButton, ComboBox,
                                ExpandGroupSettingCard, FluentIcon as FIF, FluentWindow, InfoBar,
                                InfoBarPosition, NavigationItemPosition, PrimaryPushButton,
                                ProgressBar, PushButton, ScrollArea, SearchLineEdit, SegmentedWidget,
                                SettingCard, SettingCardGroup, SimpleCardWidget, SpinBox, StrongBodyLabel,
                                SwitchButton, TableItemDelegate, TableView, Theme,
                                TitleLabel, isDarkTheme, setTheme, setThemeColor, themeColor)

from .. import __version__
from .. import config as cfg
from ..config import Settings, save_settings
from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, Game
from . import gpu_guard, scrolling
from .models import (COL_APPID, COL_KIND, COL_NAME, COL_PLAYED, COL_PROGRESS, COL_STATE, PROGRESS_ROLE,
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


class ProgressDelegate(TableItemDelegate):
    """Draws a rounded progress bar behind the text of the progress column."""

    def initStyleOption(self, option: QStyleOptionViewItem, index: QModelIndex) -> None:  # noqa: N802
        super().initStyleOption(option, index)
        if index.column() == COL_PROGRESS:
            option.text = ""   # drawn below, next to the bar

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex) -> None:
        super().paint(painter, option, index)   # row background, hover, selection
        if index.column() != COL_PROGRESS:
            return
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        value = float(index.data(PROGRESS_ROLE) or 0.0)
        rect = QRectF(option.rect.adjusted(8, 0, -10, 0))
        bar_h = 6.0
        bar = QRectF(rect.left(), rect.center().y() - bar_h / 2, rect.width() * 0.5, bar_h)
        track = QColor(255, 255, 255, 30) if isDarkTheme() else QColor(0, 0, 0, 25)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(track)
        painter.drawRoundedRect(bar, 3, 3)
        if value > 0:
            fill = QRectF(bar.left(), bar.top(), max(bar_h, bar.width() * value), bar_h)
            painter.setBrush(QColor("#5fb85f") if value >= 1.0 else themeColor())
            painter.drawRoundedRect(fill, 3, 3)
        painter.setPen(QColor(230, 230, 230) if isDarkTheme() else QColor(30, 30, 30))
        painter.setFont(option.font)
        text_rect = QRectF(bar.right() + 10, rect.top(), rect.width() - bar.width() - 10, rect.height())
        painter.drawText(text_rect, int(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft),
                         str(index.data() or ""))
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
        self.table.delegate = ProgressDelegate(self.table)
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

        basic = SettingCardGroup(t("qt_group_basic"), body)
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
        self.apply_mica()
        QTimer.singleShot(50, self.overview.load)

    def apply_mica(self) -> None:
        self.setMicaEffectEnabled(bool(self.settings.qt_mica))

    def set_option(self, attr: str, value) -> None:
        setattr(self.settings, attr, value)
        if attr == "qt_theme":
            setTheme(THEMES.get(value, Theme.AUTO))
            self.apply_mica()
        elif attr == "qt_accent":
            setThemeColor(QColor(value))
        elif attr == "qt_mica":
            self.apply_mica()
        elif attr == "qt_font_scale":
            apply_font_scale(QApplication.instance(), value)
        if attr in ("qt_row_height", "qt_alt_rows", "qt_smooth_scroll", "qt_scroll_ms", "qt_scroll_fps",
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
