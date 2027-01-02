"""Main window of the Qt interface: Fluent look, navigation on the left."""
from __future__ import annotations

import contextlib
import io
import os
import sys
import time
from typing import Optional

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QKeySequence, QLinearGradient, QPainter, QPen, QPixmap, QShortcut
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ColorPickerButton, ComboBox,
                                ExpandGroupSettingCard, FlowLayout, FluentIcon as FIF, FluentWindow, InfoBarIcon,
                                MessageBox, NavigationDisplayMode, NavigationItemPosition, PushButton, ScrollArea, SettingCard,
                                SettingCardGroup, StrongBodyLabel, SwitchButton, Theme, TitleLabel, isDarkTheme,
                                qrouter, setTheme, themeColor)
    from qfluentwidgets.common.style_sheet import styleSheetManager

from .. import __version__, autostart, control, folder_desk, font_store, handoff, plans, playlists, start_order, update_tools, updater, window_choice
from ..config import Settings, save_settings
from ..debug_log import LVL_WARN, dlog_debug, dlog_info, get_logger
from ..library import Game
from . import achievements_dialog, designs, font_use, knot, part_languages, quick_styles, scrolling
from .background import Background
from .boom import BoomBar
from .phone_login_dialog import CodeWatch
from .power_dialog import PowerWatch
from .common import (LIST_ZOOM, UI_ZOOM, IntBox, apply_scrolling, ask, clamp, guard_wheel, in_background, list_zoom, mnemonic_safe,
                     plain, tell)
from .font_dice import FontDice
from .glow import GlowOverlay
from .late_pages import LatePages, Slot
from .list_pictures import Pictures
from .list_size import ListSizes
from .live import ACHIEVEMENTS, PLAYTIME, Live
from .log_page import LogPage
from .overview_page import OverviewPage
from .restyle import Restyler
from .steam_login import SteamLogin
from .stop_buttons import StopButtons, end_server
from .tables import ListTable
from .title_buttons import TitleButtons
from .updates import Updates

quick_styles.install()

THEMES = {"auto": Theme.AUTO, "light": Theme.LIGHT, "dark": Theme.DARK}
SAVE_NOTE = "save-failed"       # tag of the notice that the settings could not be saved
SAVE_AGAIN_MS = 60_000
INCLUDES = frozenset({"include_games", "include_free", "include_apps", "include_tools", "include_demos", "include_unclear", "include_family", "include_extra"})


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
        self._shows: list = []          # (option, control, puts the value into it)
        t, s = win.t, win.settings
        self.setWidgetResizable(True)
        body = QWidget(self)
        body.setObjectName("lookBody")
        self.setWidget(body)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body.setStyleSheet("#lookBody{background:transparent}")
        lay = QVBoxLayout(body)
        lay.setContentsMargins(4, 0, 22, 20)
        lay.setSpacing(16)
        lay.addWidget(TitleLabel(t("qt_settings_title"), body))
        hint = CaptionLabel(t("qt_settings_hint"), body)
        hint.setWordWrap(True)
        lay.addWidget(hint)

        zoom = SettingCardGroup(t("qt_zoom"), body)
        card = SettingCard(FIF.ZOOM_IN, t("qt_list_zoom"), t("qt_list_zoom_hint"), zoom)
        self.list_zoom = IntBox(card)
        self.list_zoom.setRange(*LIST_ZOOM[:2])
        self.list_zoom.setSingleStep(5)
        self.list_zoom.setValue(list_zoom(s))
        self.list_zoom.setMinimumWidth(160)
        self.list_zoom.valueChanged.connect(lambda v: win.set_option("qt_list_zoom", int(v)))
        win.list_zoomed.connect(self._list_zoomed)
        card.hBoxLayout.addWidget(self.list_zoom, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        zoom.addSettingCard(card)
        card = SettingCard(FIF.FULL_SCREEN, t("qt_ui_zoom"), t("qt_ui_zoom_hint"), zoom)
        self.ui_zoom = ComboBox(card)
        self.ui_zoom.addItems([f"{z} %" for z in UI_ZOOM])
        now = clamp(s.qt_ui_zoom, UI_ZOOM[0], UI_ZOOM[-1], 100)
        self.ui_zoom.setCurrentIndex(min(range(len(UI_ZOOM)), key=lambda i: abs(UI_ZOOM[i] - now)))
        self._shows.append(("qt_ui_zoom", self.ui_zoom, lambda v: self.ui_zoom.setCurrentIndex(UI_ZOOM.index(v))))
        self._shows.append(("qt_list_zoom", self.list_zoom, self.list_zoom.setValue))
        self.ui_zoom.currentIndexChanged.connect(lambda i: win.zoom_window(UI_ZOOM[i]))
        guard_wheel(self.ui_zoom)
        card.hBoxLayout.addWidget(self.ui_zoom, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        zoom.addSettingCard(card)
        lay.addWidget(zoom)
        size = ExpandGroupSettingCard(FIF.ALIGNMENT, t("qt_list_size"), t("qt_list_size_hint"), body)
        size.addGroupWidget(self._switch_row(size, "qt_zoom_snap", "qt_zoom_snap"))
        size.addGroupWidget(self._spin_row(size, "qt_zoom_rows", "qt_zoom_rows", 1, 5, 1))
        size.addGroupWidget(self._switch_row(size, "qt_scroll_snap", "qt_scroll_snap", on_value="row", off_value="pixel"))
        size.addGroupWidget(self._spin_row(size, "qt_scroll_rows", "qt_scroll_rows", 1, 10, 3))
        lay.addWidget(size)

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
        self._shows.append(("qt_theme", self.theme, lambda v: self.theme.setCurrentIndex(self._theme_keys.index(v))))
        card.hBoxLayout.addWidget(self.theme, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        basic.addSettingCard(card)
        # accent
        card = SettingCard(FIF.PALETTE, t("qt_accent"), t("qt_accent_hint"), basic)
        self.accent = ColorPickerButton(QColor(s.qt_accent or "#66c0f4"), t("qt_accent"), card)
        self.accent.colorChanged.connect(self._accent_changed)
        self._shows.append(("qt_accent", self.accent, lambda v: self.accent.setColor(QColor(v))))
        card.hBoxLayout.addWidget(self.accent, 0, Qt.AlignmentFlag.AlignRight)
        card.hBoxLayout.addSpacing(16)
        basic.addSettingCard(card)
        # fonts
        card = SettingCard(FIF.FONT, t("fonts_title"), t("fonts_short"), basic)
        fonts = PushButton(mnemonic_safe(plain(t("fonts_open"))), card)
        fonts.clicked.connect(lambda _c=False: self._open_fonts())
        card.hBoxLayout.addWidget(fonts, 0, Qt.AlignmentFlag.AlignRight)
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
        card = self._combo_card(glow, FIF.LINK, "qt_knot", "qt_knot_hint", "qt_knot", knot.MODES)
        card.contentLabel.setWordWrap(True)         # what the colours mean takes more than one line
        for box, item in ((card.vBoxLayout, card.contentLabel), (card.hBoxLayout, card.vBoxLayout)):
            box.setAlignment(Qt.AlignmentFlag(0))
            box.setAlignment(item, Qt.AlignmentFlag(0))
        card.vBoxLayout.insertStretch(0, 1)
        card.vBoxLayout.addStretch(1)
        card.hBoxLayout.setStretchFactor(card.vBoxLayout, 100)
        card.setFixedHeight(92)
        glow.addSettingCard(card)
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
        adv.addGroupWidget(self._combo_row(adv, "qt_scroll_style", "qt_scroll_style", scrolling.STYLES))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_ms", "qt_scroll_ms", 0, 600, scrolling.DEFAULT_MS, step=20))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_fps", "qt_scroll_fps", 0, 360, 0, step=1))
        adv.addGroupWidget(self._switch_row(adv, "qt_scroll_accel", "qt_scroll_accel"))
        adv.addGroupWidget(self._switch_row(adv, "qt_alt_rows", "qt_alt_rows"))
        adv.addGroupWidget(self._switch_row(adv, "row_numbers", "row_numbers"))
        adv.addGroupWidget(self._spin_row(adv, "qt_row_height", "qt_row_height", 20, 60, 30))
        adv.addGroupWidget(self._spin_row(adv, "qt_font_scale", "qt_font_scale", 80, 150, 100))
        adv.addGroupWidget(self._spin_row(adv, "qt_demo_rows", "qt_demo_rows", 0, 200_000, 0, step=10_000))
        lay.addWidget(adv)
        lay.addStretch(1)

    def _open_fonts(self) -> None:
        self.win.settings_page.open("fonts")        # v3.6.6: a page of their own

    def _list_zoomed(self, percent: int) -> None:
        if self.list_zoom.value() != percent:
            self.list_zoom.blockSignals(True)
            self.list_zoom.setValue(percent)
            self.list_zoom.blockSignals(False)

    # helpers ---------------------------------------------------------------
    def _switch(self, parent, icon, title_key, hint_key, attr) -> SettingCard:
        card = SettingCard(icon, self.win.t(title_key), self.win.t(hint_key), parent)
        sw = SwitchButton(card)
        sw.setOnText(self.win.t("qt_on"))
        sw.setOffText(self.win.t("qt_off"))
        sw.setChecked(bool(getattr(self.win.settings, attr)))
        sw.checkedChanged.connect(lambda v, a=attr: self.win.set_option(a, bool(v)))
        self._shows.append((attr, sw, sw.setChecked))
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
        self._shows.append((attr, sw, lambda v: sw.setChecked(v == on_value)))
        lay.addWidget(sw)
        return w

    def _spin_row(self, parent, title_key, attr, low, high, default, step=1) -> QWidget:
        w, lay = self._row(parent, title_key)
        sp = IntBox(w)
        sp.setRange(low, high)
        sp.setSingleStep(step)
        sp.setValue(clamp(getattr(self.win.settings, attr), low, high, default))
        sp.setMinimumWidth(160)
        sp.valueChanged.connect(lambda v, a=attr: self.win.set_option(a, int(v)))
        self._shows.append((attr, sp, sp.setValue))
        lay.addWidget(sp)
        return w

    def _combo(self, parent, attr, keys) -> ComboBox:
        box = ComboBox(parent)
        box.addItems([self.win.t(f"{attr}_{k}") for k in keys])
        value = getattr(self.win.settings, attr)
        box.setCurrentIndex(keys.index(value) if value in keys else 0)
        box.currentIndexChanged.connect(lambda i, a=attr: self.win.set_option(a, keys[i]))
        self._shows.append((attr, box, lambda v: box.setCurrentIndex(keys.index(v))))
        guard_wheel(box)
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
        self._shows.append((attr, btn, lambda v: btn.setColor(QColor(v))))
        return btn

    def sync(self) -> None:
        """v3.1.5: show what a phone has changed, without saying it back."""
        for attr, control, show in self._shows:
            control.blockSignals(True)
            try:
                show(getattr(self.win.settings, attr))
            except ValueError:          # a value from config.json that is not in the list
                pass
            finally:
                control.blockSignals(False)
        self._sync_design()

    def _design_chosen(self, key: str) -> None:
        self.win.set_design(key)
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


class PageFrame(QObject):
    """The card behind the pages, painted instead of styled: a style sheet on the parent of all pages makes Qt
    style every widget of the program again when the theme changes (5,300 of them, 1.5 s in one go)."""

    def __init__(self, stack: QWidget) -> None:
        super().__init__(stack)
        stack.setFrameShape(QFrame.Shape.NoFrame)
        stack.layout().setContentsMargins(1, 1, 0, 0)       # the room of the border
        stack.installEventFilter(self)

    def eventFilter(self, stack, e) -> bool:  # noqa: N802
        if e.type() != QEvent.Type.Paint:
            return False
        dark = isDarkTheme()
        p = QPainter(stack)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(QColor(0, 0, 0, 46 if dark else 17))
        p.setBrush(QColor(255, 255, 255, 8 if dark else 128))
        # right and bottom edge lie outside: round corner and border only at the top left
        p.drawRoundedRect(QRectF(0.5, 0.5, stack.width() + 20, stack.height() + 20), 10, 10)
        p.end()
        return True


class MainWindow(FluentWindow):
    left = Signal()     # closed for good; hidden next to the clock does not count
    list_zoomed = Signal(int)
    NAV_WIDE = 1100     # from this width on the menu shows its names
    LISTS = ("free", "store", "saves", "media", "inventory")        # pages with a list and a panel beside it

    # Made by the first who asks for them, see late_pages.py. ``pages.made(name)`` asks without making one.
    free = property(lambda self: self.pages.get("free"))
    store = property(lambda self: self.pages.get("store"))
    saves = property(lambda self: self.pages.get("saves"))
    media = property(lambda self: self.pages.get("media"))
    inventory = property(lambda self: self.pages.get("inventory"))
    stats = property(lambda self: self.pages.get("stats"))
    chat = property(lambda self: self.pages.get("chat"))
    settings_page = property(lambda self: self.pages.get("settings"))
    look = property(lambda self: self.settings_page.look)

    def __init__(self, settings: Settings, tr) -> None:
        super().__init__()
        styleSheetManager.deregister(self.stackedWidget)      # the frame below draws it now
        self.stackedWidget.setStyleSheet("")
        self._frame = PageFrame(self.stackedWidget)
        # v3.9.4: rows of buttons that wrap tell the window how high it has to be at least. On Windows, Qt then makes it higher
        # than the monitor, and upwards: full screen stood 53 pixels above the edge, title bar and all. The page takes what it gets.
        self.stackedWidget.hasHeightForWidth = lambda: False
        # A page that glides in is painted again for every step, all of it: on a large screen that crawled.
        self.stackedWidget.setAnimationEnabled(False)
        self.navigationInterface.panel.expandAni.setDuration(0)      # the same with the menu that opens
        self.settings = settings
        self.t = tr
        self.setWindowTitle(f"{tr('title')} v{__version__}")
        room = QApplication.primaryScreen().availableSize()      # small with a large zoom of the window
        self.resize(min(1360, room.width()), min(860, room.height()))
        self.setMinimumSize(min(900, room.width()), min(600, room.height()))
        self._beeped = -9.0          # last sound of the messenger
        self._wheel = 0.0            # part of a notch of Ctrl + wheel
        self._save_timer = QTimer(self, singleShot=True, interval=500)
        self.restyler = Restyler(self)
        self._save_timer.timeout.connect(self._save)
        self._write_again = QTimer(self, singleShot=True, interval=SAVE_AGAIN_MS)       # v3.8.5: the last save failed
        self._write_again.timeout.connect(lambda: self._write(by_itself=True))
        self._save_told = 0.0           # when the notice about it came up, 0 = everything is saved
        self._changed: set[str] = set()
        self._fresh = False         # v3.1.6: they were saved with the button, see save_options
        self.live = Live(settings, self)
        self.pictures = Pictures(settings, self.live.engine.log, self, archive=self.live.engine.store_pictures)
        self.steam_login = SteamLogin(self)
        self.background = Background(self)
        self.live.event_note.connect(self._event_note)
        self.live.desktop_note.connect(self.background.system_note)
        self.live.setting.connect(self._set_from_phone)
        self.live.party.connect(self._party)
        self.live.languages.connect(lambda code, reason: part_languages.news(self, code, reason))
        self.updates = Updates(self)
        self._leaving = False        # no more questions while closing
        self.account_dialog = None   # progress of a change of the Steam account
        self.store_facts: dict = {}  # facts of the store the collection rules asked for, kept until the program ends
        self.live.wishlist.connect(self._wishlist_checked)
        self.live.free_notice.connect(lambda text, error: tell(self, text, error=error))
        self.live.free_login.connect(self._login_renewed)
        self.live.account.connect(self._account_news)
        self.live.login_wanted.connect(lambda _x: self.steam_login.restore())

        self.sizes = ListSizes(self)
        self.overview = OverviewPage(self)
        self.log = LogPage(self)            # collects the lines from the start on
        self._catalog_news = None
        self.live.catalog.connect(lambda status: setattr(self, "_catalog_news", status))
        self.pages = LatePages(self, {
            "settings": self._make_settings, "free": self._make_free, "store": self._make_store,
            "inventory": self._make_inventory, "saves": self._make_saves, "media": self._make_media,
            "stats": self._make_stats, "chat": self._make_chat}, always=("inventory",))      # its logbook is kept on every page
        self._build_menu()
        self.stopper = StopButtons(self)
        self.boom = BoomBar(self)
        self.power = PowerWatch(self)
        self.login_code = CodeWatch(self)
        self.title_buttons = TitleButtons(self)
        self.font_dice = FontDice(self)
        self._bg_pixmap: Optional[QPixmap] = None
        self.apply_mica()
        self.glow = GlowOverlay(self, self._glow_targets, self._scrolling)
        self.glow.configure(settings)
        rgb = self.live.engine.rgb           # the PC lighting follows the light in the window
        rgb.phase = lambda: self.glow.phase if self.glow.running else None
        QApplication.instance().applicationStateChanged.connect(
            lambda state: setattr(rgb, "front", state == Qt.ApplicationState.ApplicationActive))
        self.live.line.connect(lambda line: self.log.ui_line(line[10:]))   # without its own time stamp
        self.live.library.connect(self._show_stats)
        self.live.post(lambda: self.live.engine.set_demo(settings.qt_demo_rows))
        for keys, step in ((("Ctrl++", "Ctrl+="), 1), (("Ctrl+-",), -1), (("Ctrl+0",), 0)):
            for key in keys:
                QShortcut(QKeySequence(key), self).activated.connect(lambda n=step: self.zoom_lists(n))
        if settings.start_pages == start_order.PAGES_TOGETHER:
            self.pages.make_all()
        QTimer.singleShot(50, self._begin)

    def _updateStackedBackground(self) -> None:  # noqa: N802 (name of QFluentWidgets)
        """Every page has the same card behind it; the original sets a new style after every change of the page."""

    # -- pages that come later ------------------------------------------------------
    def _make_free(self) -> QWidget:
        from .free_page import FreePage
        return FreePage(self)

    def _make_store(self) -> QWidget:
        from .store_page import StorePage
        page = StorePage(self)
        if self._catalog_news is not None:
            page.on_catalog(self._catalog_news)
        return page

    def _make_saves(self) -> QWidget:
        from .saves_page import SavesPage
        return SavesPage(self)

    def _make_media(self) -> QWidget:
        from .media_page import MediaPage
        return MediaPage(self)

    def _make_inventory(self) -> QWidget:
        from .inventory_page import InventoryPage
        return InventoryPage(self)

    def _make_stats(self) -> QWidget:
        from .stats_page import StatsPage
        return StatsPage(self)

    def _make_chat(self) -> QWidget:
        from .chat_page import ChatPage
        return ChatPage(self)

    def _make_settings(self) -> QWidget:
        from .settings_page import SettingsPage
        return SettingsPage(self, LookSettingsPage(self))

    def switchTo(self, interface: QWidget) -> None:  # noqa: N802 (name of QFluentWidgets)
        """The menu still knows the empty place of a page, so it is looked up by its name."""
        name = interface.name if isinstance(interface, Slot) else ""
        page = self.pages.get(name) if name else interface
        if page.objectName() == "free" and page is not self.stackedWidget.currentWidget():
            page.start_tab()
        super().switchTo(page)

    def _show_stats(self, _games=None) -> None:
        page = self.pages.made("stats")
        if page is not None and page.isVisible():
            page.render_soon()

    # -- menu ---------------------------------------------------------------------
    def _build_menu(self) -> None:
        """Every job has its own entry; playtime and achievements are two entries of the same page."""
        tr, nav, middle = self.t, self.navigationInterface, NavigationItemPosition.SCROLL
        self.overview.setProperty("isStackedTransparent", False)
        self.stackedWidget.addWidget(self.overview)
        self.stackedWidget.currentChanged.connect(self._onCurrentInterfaceChanged)
        qrouter.setDefaultRouteKey(self.stackedWidget, self.overview.objectName())

        nav.addItemHeader(plain(tr("nav_idle")), middle)
        self.mode_items = {}
        for mode, icon in ((PLAYTIME, FIF.STOP_WATCH), (ACHIEVEMENTS, FIF.CERTIFICATE)):
            name = self.overview.names[mode]
            self.mode_items[mode] = nav.addItem(mode, icon, name, lambda *_a, m=mode: self.show_mode(m),
                                                position=middle, tooltip=name)
        self.addSubInterface(self.pages.slot("free"), FIF.TAG, plain(tr("view_free")), middle)
        nav.addItemHeader(plain(tr("nav_games")), middle)
        self.addSubInterface(self.pages.slot("store"), FIF.SHOPPING_CART, plain(tr("ss_tab")), middle)
        self.addSubInterface(self.pages.slot("inventory"), FIF.LIBRARY, plain(tr("mk_tab_items")), middle)
        self.addSubInterface(self.pages.slot("saves"), FIF.SAVE, plain(tr("svt_tab")), middle)
        self.addSubInterface(self.pages.slot("media"), FIF.PHOTO, plain(tr("med_title")), middle)
        nav.addItemHeader(plain(tr("nav_insight")), middle)
        self.addSubInterface(self.pages.slot("stats"), FIF.PIE_SINGLE, plain(tr("tab_stats")), middle)
        self.addSubInterface(self.log, FIF.DOCUMENT, plain(tr("tab_log")), middle)
        self.chat_item = self.addSubInterface(self.pages.slot("chat"), FIF.CHAT, tr("ch_title"), NavigationItemPosition.BOTTOM)
        self.addSubInterface(self.pages.slot("settings"), FIF.SETTING, plain(tr("tab_settings")), NavigationItemPosition.BOTTOM)
        nav.setCurrentItem(self.overview.mode)
        nav.setExpandWidth(248)
        nav.setMinimumExpandWidth(self.NAV_WIDE)
        nav.panel.menuButton.clicked.connect(self._menu_toggled)
        nav.displayModeChanged.connect(lambda _m: QTimer.singleShot(0, self._fit_menu))
        self.overview.mode_changed.connect(lambda _m: self._mark_page())
        self.live.snapshot.connect(self._show_running)
        self.live.chat.connect(self._chat_news)

    def _menu_toggled(self) -> None:
        if self.width() >= self.NAV_WIDE:       # on a small window the menu only opens for a moment
            self.set_option("qt_nav_open", bool(self.navigationInterface.panel.expandAni.property("expand")))

    def _fit_menu(self) -> None:
        """Open the menu again as soon as there is room, if the user wants it open."""
        nav = getattr(self, "navigationInterface", None)
        if nav is not None and self.settings.qt_nav_open and self.width() >= self.NAV_WIDE \
                and nav.panel.displayMode == NavigationDisplayMode.COMPACT:
            nav.expand(useAni=False)

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self._fit_menu()

    def page_key(self) -> str:
        """The entry of the menu that is shown now; a restart opens the same one."""
        page = self.stackedWidget.currentWidget()
        return self.overview.mode if page is self.overview else page.objectName() if page is not None else ""

    def open_page(self, key: str) -> None:
        if key in self.mode_items:
            self.show_mode(key)
            return
        pages = (self.stackedWidget.widget(i) for i in range(self.stackedWidget.count()))
        page = next((p for p in pages if p.objectName() == key), None)
        if page is not None:
            self.switchTo(page)

    def show_mode(self, mode: str) -> None:
        if self.page_key() != mode:
            self.overview.start_tab(mode)
        self.overview.set_mode(mode)
        self.switchTo(self.overview)

    def _mark_page(self) -> None:
        self.navigationInterface.setCurrentItem(self.page_key())

    def _onCurrentInterfaceChanged(self, index: int) -> None:  # noqa: N802 (name of QFluentWidgets)
        self._mark_page()
        qrouter.push(self.stackedWidget, self.stackedWidget.widget(index).objectName())
        self._updateStackedBackground()

    def _show_running(self, snap) -> None:
        for mode, state in ((PLAYTIME, snap.playtime), (ACHIEVEMENTS, snap.achievements)):
            text = self.overview.names[mode] + (f" · {state.active}" if state.on and state.active else "")
            if self.mode_items[mode].text() != text:
                self.mode_items[mode].setText(text)

    def _chat_news(self, news: int) -> None:
        if self.pages.made("settings") is not None:
            self.settings_page.sync()               # another device may have changed something here
        self.overview.sync_panel()
        unread = self.live.engine.chat.unread()
        self.chat_item.setText(self.t("ch_title") + (f" · {unread}" if unread else ""))
        if news and self.settings.chat_sound and time.monotonic() - self._beeped > 2:
            self._beeped = time.monotonic()
            QApplication.beep()

    # -- zoom ---------------------------------------------------------------------
    def zoom_lists(self, step: int) -> None:
        """One step larger or smaller, 0 = as recommended."""
        now = list_zoom(self.settings)
        fits = self.sizes.next_zoom(step) if step and self.settings.qt_zoom_snap else None
        new = LIST_ZOOM[2] if not step else fits if fits is not None else (now // 10 + 1) * 10 if step > 0 else (now - 1) // 10 * 10
        new = max(LIST_ZOOM[0], min(LIST_ZOOM[1], new))
        if new != now:
            self.set_option("qt_list_zoom", new)

    def wheel_zoom(self, notches: float) -> None:
        self._wheel += notches
        while abs(self._wheel) >= 1:
            step = 1 if self._wheel > 0 else -1
            self._wheel -= step
            self.zoom_lists(step)

    def zoom_window(self, percent: int) -> None:
        """Qt reads the size of everything only once, at the start."""
        if percent == self.settings.qt_ui_zoom:
            return
        self.set_option("qt_ui_zoom", percent)
        if ask(self, self.t("qt_ui_zoom_ask", value=percent), self.t("qt_zoom")):
            self.updates.restart(window_choice.restart_command())

    def _event_note(self, title: str, text: str) -> None:
        """News about Steam events: in the window while it is open, else next to the clock."""
        if self.background.hidden or self.isMinimized():
            self.background.notify(title, text, always=True)
        else:
            tell(self, text, title=title)

    def _party(self, row) -> None:
        """v3.0.7: the total playtime has reached a goal."""
        from .milestone_dialog import celebrate
        celebrate(self, row)

    def _begin(self) -> None:
        dlog_debug("start", f"window there after {handoff.process_age():.1f} s")
        self.live.start()
        self.overview.refresh()
        self.overview.load()
        self.background.sync()
        self.updates.begin()
        self.pages.begin()
        self.font_dice.begin()
        in_background(self, update_tools.tidy_names, lambda _res: None)
        in_background(self, control.find_running, self._other_program)

    def _other_program(self, client) -> None:
        """Two programs must not idle the same games: a running server mode is asked to end first."""
        live = self.live
        if isinstance(client, Exception) or client is None or client.kind != control.KIND_SERVER:
            live.post(live.engine.allow_control)
        elif self.isVisible() and not self.isMinimized() and ask(self, self.t("cli_server_ask")):
            in_background(self, lambda: end_server(client), lambda _res: live.post(
                lambda: (live.engine.log(self.t("cli_server_ended")), live.engine.allow_control())))
        else:   # its control file stays: the command line keeps talking to the server
            live.post(lambda: live.engine.log(self.t("cli_server_runs")))

    def start(self, argv: list[str]) -> None:
        """Show the window as the start asks for it, and carry on with what the last program left behind."""
        live = self.live
        updated, baton = update_tools.after_update(argv, self.settings)
        self.background.restore_window()
        if updated and not (baton and baton.version_from == __version__):   # the same version: only another window
            old = (baton.version_from if baton else "") or "?"
            live.post(lambda: live.engine.log(self.t("update_done_log", version=__version__, old=old)))
        if baton is not None:
            live.post(lambda: live.engine.take_over(baton))
            self.open_page(str(baton.extra.get("page") or ""))
            if self.settings.update_tell_after and updater.is_newer(__version__, baton.version_from or "0"):
                QTimer.singleShot(2500, lambda: self.updates.tell_installed(baton.version_from or "?"))
        by_system = autostart.started_by_autostart(argv)
        dlog_info("app", f"process {os.getpid()} started by process {os.getppid()} with: {' '.join(argv) or 'no options'}")
        if by_system:
            live.post(live.engine.resume_after_sign_in)
        if by_system and self.settings.autostart_minimized:
            self.background.start_quietly()
        else:
            self.background.come_back(str(baton.extra.get("window") or "front") if baton is not None else "front")

    def _login_renewed(self, sessionid: str, secure: str) -> None:
        self.set_option("free_sessionid", sessionid)
        self.set_option("free_steam_login_secure", secure)

    def _account_news(self, news) -> None:
        """A switch of the Steam account goes on or is over (see engine_accounts)."""
        if self.account_dialog is not None:
            self.account_dialog.show_news(news)
        elif news.done:
            tell(self, news.text, error=not news.good, title=self.t("acc_title"))
        if news.changed:
            self.overview.reread()
            for name, again in (("free", "sync"), ("media", "forget"), ("inventory", "forget")):
                page = self.pages.made(name)
                if page is not None:
                    getattr(page, again)()
            QTimer.singleShot(1500, self.steam_login.restore)
        if news.done:
            if self.pages.made("settings") is not None:
                self.settings_page.sync()
            self.overview.sync_panel()
            self.overview.refresh()

    def _wishlist_checked(self, res) -> None:
        for deal in res.deals[:3]:
            tell(self, self.t("wish_deal", name=deal.display_name, pct=deal.discount_pct, price=deal.price_text,
                              was=deal.original_text or "–"), title=self.t("wish_title"))

    def open_plan(self, section: str = "") -> None:
        """v3.1.7: the Playtime page with the blocks of the plan and everything that counts for a whole run."""
        self.show_mode(PLAYTIME)
        self.overview.open_plan(section)

    def open_settings(self, group: str, section: str = "") -> None:
        if group in ("run", "boom"):
            self.open_plan(section)
            return
        self.switchTo(self.settings_page)
        self.settings_page.open(group, section)

    def open_saves(self, appid: int, edit: bool = False) -> None:
        self.switchTo(self.saves)
        self.saves.focus(appid, edit)

    def open_cheats(self, appid: int = 0) -> None:
        from .cheat_dialog import CheatDialog
        CheatDialog(self, appid).exec()

    def open_achievements(self, appid: int, name: str) -> None:
        achievements_dialog.open_achievements(self, appid, name)

    def games(self) -> list[Game]:
        engine = self.live.engine
        return (engine.kept.games if engine.games is None else engine.games) + engine.demo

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
        self._fit_menu()
        boxes = getattr(self, "title_buttons", None)
        if boxes is not None:
            boxes.fit()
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
        page = self.stackedWidget.currentWidget()
        if page is not None and page.objectName() in (self.overview.objectName(), *self.LISTS) \
                and not isinstance(page, Slot) and page.isVisible():
            widgets = []
            if where in ("cards", "all"):
                widgets += [(c, 3.0) for c in getattr(page, "cards", ())]
            if where in ("table", "all"):
                shown = page.tables() if page is self.overview else [page.table]
                widgets += [(table, 4.0) for table in shown if table.isVisible()]
            out += [(QRect(w.mapTo(self, QPoint(0, 0)), w.size()), r, False) for w, r in widgets]
        return out

    def _scrolling(self) -> bool:
        page = self.stackedWidget.currentWidget()       # the others cannot move
        if page is self.overview:
            moving = [table.scrollDelagate for table in page.tables()]
        elif isinstance(page, Slot) or page is self.log or page is None:
            moving = []
        elif hasattr(page, "delegates"):
            moving = page.delegates()
        elif hasattr(page, "table"):
            moving = [page.table.scrollDelagate, page.panel.scrollDelagate]
        else:
            moving = [page.scrollDelagate]
        return any(scrolling.is_moving(d) for d in moving)

    def set_design(self, key: str) -> None:
        self.set_option("qt_design", key)
        if key != "custom":   # the design brings its accent colour; it can be changed afterwards
            self.set_option("qt_accent", designs.BY_KEY[key].accent)
        if self.pages.made("settings") is not None:
            self.look.accent.setColor(QColor(self.settings.qt_accent))

    def set_option(self, attr: str, value) -> None:
        setattr(self.settings, attr, value)
        if attr == "update_mode":
            update_tools.set_mode(self.settings, value)
            self._changed.add("update_auto_download")
        if attr in ("qt_theme", "qt_design"):
            self.restyler.set(theme=THEMES.get(designs.mode(self.settings), Theme.AUTO))
            self.apply_mica()
        elif attr in ("qt_bg1", "qt_bg2"):
            self.apply_mica()
        elif attr == "qt_accent":
            self.restyler.set(color=value)
        elif attr == "qt_mica":
            self.apply_mica()
        elif attr == "qt_font_scale":
            apply_font_scale(QApplication.instance(), value)
        elif attr in font_store.ROLES:
            self.fonts_changed()
        elif attr.startswith("font_shuffle") or attr == "font_favourites":
            self.font_dice.set(attr)
        elif attr == "font_folders":
            self.font_dice.fonts_changed()
        if attr in INCLUDES:
            self.overview.sync_kinds()
            if self.pages.made("settings") is not None:
                self.settings_page.sync()
        if attr == "qt_knot":
            self.overview.knot.set_mode(value)
            self.overview._place_knot()
        if attr.startswith("qt_glow") or attr in ("qt_design", "qt_accent"):
            self.glow.configure(self.settings)
        if self.pages.made("settings") is not None:
            for tile in self.look.tiles:
                tile.update()
        if attr in ("qt_font_scale", "qt_row_height", "qt_alt_rows", "qt_smooth_scroll", "qt_scroll_ms", "qt_scroll_fps",
                    "qt_scroll_accel", "qt_scroll_snap", "qt_scroll_rows", "qt_scroll_style", "qt_row_cache",
                    "row_numbers"):
            self._pages_look()
        elif attr in ("qt_list_zoom", "qt_zoom_snap"):
            self.overview.apply_look()
            for name in ("stats", "chat"):
                if self.pages.made(name) is not None:
                    self.pages.get(name).apply_look()
            for made in self.findChildren(ListTable):       # those in open windows as well
                made.apply_look(self.settings)
            self.list_zoomed.emit(list_zoom(self.settings))
        if attr in ("rank_ladder", "ladder_key"):
            self.live.engine._ladder_next = 0.0     # do not let anybody wait for the first answer
        if attr == "stop_all_buttons":
            self.stopper.sync()
        if attr.startswith("qt_title_"):
            self.updates.changed.emit()
        if attr in ("close_action", "minimize_to_tray", "tray_always"):
            self.background.sync()
        if attr.startswith(("pic_", "qt_pic_")) or attr == "sgdb_key":
            self.pictures.configure()
        if attr.startswith("chat_") and attr != "chat_sound" or attr in ("remote_sync_phones", "remote_control_settings"):
            self.live.engine.chat.wake()
            if self.pages.made("chat") is not None:
                self.chat.refresh()
        self._changed.add(attr)
        self._save_timer.start()

    def _pages_look(self) -> None:
        self.overview.apply_look()
        for page in self.pages.all_made():
            page.apply_look()
        if self.pages.made("settings") is not None:
            apply_scrolling(self.settings, self.look.scrollDelagate, self.look)

    def fonts_changed(self) -> None:
        """Other fonts were chosen, or drawn by the shuffle."""
        font_use.apply(self.settings, self.t.language, self.live.engine.log)
        self.restyler.set()
        self._pages_look()

    def save_options(self, values: dict, fresh: bool = True) -> None:
        """v3.1.6: a Save button. All values count at once, and a running Playtime run begins again with them."""
        for key, value in values.items():
            self.set_option(key, value)
        if values:
            self._fresh = self._fresh or fresh
            self._save_timer.stop()
            self._save()

    def _set_from_phone(self, order: tuple) -> None:
        """v2.9.8: a phone has changed a setting (checked and confirmed there, see ``remote_settings``)."""
        values, fresh, done = order
        try:
            for key, value in values.items():
                if key.startswith("inventory_"):
                    self.inventory.panel.put(key, value)
                elif key == "qt_design":
                    self.set_design(value)
                elif not fresh:
                    self.set_option(key, value)
            if fresh:
                self.save_options(values)
                self.overview.sync_playlists()
            if self.pages.made("settings") is not None:
                self.settings_page.sync()
                self.look.sync()
            self.overview.sync_panel()
        finally:
            done.set()

    def _save(self) -> None:
        if self.live.engine.account_moved():      # config.json belongs to another account right now
            self._save_timer.start()
            return
        if plans.follow(self.settings, self._changed, lambda ident: playlists.label(self.t, self.settings, ident)):
            self._changed.update(plans.KEYS)        # an older phone app, --option … still use the keys of before
            self.overview.sync_playlists()
        self._write()
        changed, self._changed = self._changed, set()
        fresh, self._fresh = self._fresh, False
        self.live.options_changed(changed, fresh)
        if "qt_demo_rows" in changed:
            self.overview.refresh()

    def _write(self, by_itself: bool = False) -> None:
        """Into config.json. If that fails, the window says so until it works, and tries again every minute (v3.8.5)."""
        self._write_again.stop()
        if self.live.engine.account_moved():
            self._write_again.start()
            return
        try:
            save_settings(self.settings)
        except Exception as exc:  # noqa: BLE001
            get_logger().error("store", f"config.json: {exc}")
            self._write_again.start()
            now = time.monotonic()
            if not self._save_told or not by_itself and now - self._save_told >= SAVE_AGAIN_MS / 1000:
                self._save_told = now
                text = self.t("save_failed", file="config.json", error=type(exc).__name__)
                self.live.engine.log(text, LVL_WARN)
                self.updates.notices.show(SAVE_NOTE, plain(self.t("title")), text, icon=InfoBarIcon.ERROR)
        else:
            if self._save_told:
                self._save_told = 0.0
                self.updates.notices.close(SAVE_NOTE)

    def flush(self) -> None:
        """Save now: take over a text that is still being typed, then everything that waits for the timer."""
        field = self.focusWidget()
        if field is not None:
            field.clearFocus()
        if self._save_timer.isActive():
            self._save_timer.stop()
            self._save()
        elif self._write_again.isActive():
            self._write(by_itself=True)

    def tell_moved(self, result) -> None:
        """What became of the folders this start has finished moving (:mod:`part_folders`)."""
        text = folder_desk.result_text(self.t, result)
        self.live.engine.log(text)
        bad = result.error is not None or bool(result.left)
        QTimer.singleShot(1200, lambda: tell(self, text, error=bad, title=self.t("fold_title")))

    def closeEvent(self, e) -> None:  # noqa: N802
        app = QApplication.instance()
        if self.stopper.quitting and not self._leaving and not app.isSavingSession():
            e.ignore()          # it closes by itself in a moment
            return
        if not self._leaving and not app.isSavingSession():     # signing out of the system: no questions
            if self.background.closing() != "quit" or (
                    self.live.busy() and not MessageBox(self.t("title"), self.live.quit_question(), self).exec()):
                e.ignore()
                return
        self._leaving = True
        self.background.save_window()
        self.background.remove_icon()
        self.flush()
        self.steam_login.stop()
        self.pictures.stop()
        self.live.stop()   # main() waits until every game is closed properly
        super().closeEvent(e)
        self.left.emit()

    @property
    def closing_down(self) -> bool:
        return self._leaving or self.stopper.quitting

    def leave(self, *, ask_first: bool = True) -> None:
        """End the program, whatever the X would do."""
        if self._leaving or (ask_first and self.live.busy() and not ask(self, self.live.quit_question())):
            return
        self._leaving = True
        self.close()


def apply_font_scale(app: QApplication, percent) -> None:
    pct = clamp(percent, 80, 150, 100)
    base = getattr(app, "_sia_base_pt", None)
    if base is None:
        base = app.font().pointSizeF() or 9.0
        app._sia_base_pt = base  # type: ignore[attr-defined]
    font = QFont(app.font())
    font.setPointSizeF(base * pct / 100.0)
    app.setFont(font)
