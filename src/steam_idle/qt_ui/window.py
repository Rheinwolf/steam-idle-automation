"""Main window of the Qt interface: Fluent look, navigation on the left."""
from __future__ import annotations

import contextlib
import io
import sys
from typing import Optional

from PySide6.QtCore import QPoint, QRect, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QApplication, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, ColorPickerButton, ComboBox,
                                ExpandGroupSettingCard, FlowLayout, FluentIcon as FIF, FluentWindow, InfoBar,
                                MessageBox, NavigationItemPosition, ScrollArea, SettingCard, SettingCardGroup,
                                StrongBodyLabel, SwitchButton, Theme, TitleLabel, isDarkTheme, setTheme,
                                setThemeColor, themeColor)

from .. import __version__, autostart, control, update_tools, window_choice
from ..config import Settings, save_settings
from ..library import Game
from . import achievements_dialog, designs, scrolling
from .background import Background
from .cheat_dialog import CheatDialog
from .common import IntBox, apply_scrolling, ask, clamp, guard_wheel, in_background, plain, tell
from .free_page import FreePage
from .glow import GlowOverlay
from .list_pictures import Pictures
from .live import Live
from .log_page import LogPage
from .media_page import MediaPage
from .overview_page import OverviewPage
from .saves_page import SavesPage
from .settings_page import SettingsPage
from .stats_page import StatsPage
from .steam_login import SteamLogin
from .store_page import StorePage
from .updates import Updates

THEMES = {"auto": Theme.AUTO, "light": Theme.LIGHT, "dark": Theme.DARK}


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
        adv.addGroupWidget(self._combo_row(adv, "qt_scroll_style", "qt_scroll_style", scrolling.STYLES))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_ms", "qt_scroll_ms", 0, 600, scrolling.DEFAULT_MS, step=20))
        adv.addGroupWidget(self._spin_row(adv, "qt_scroll_fps", "qt_scroll_fps", 0, 360, 0, step=1))
        adv.addGroupWidget(self._switch_row(adv, "qt_scroll_accel", "qt_scroll_accel"))
        adv.addGroupWidget(self._switch_row(adv, "qt_row_cache", "qt_row_cache"))
        adv.addGroupWidget(self._switch_row(adv, "qt_alt_rows", "qt_alt_rows"))
        adv.addGroupWidget(self._switch_row(adv, "row_numbers", "row_numbers"))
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
        sp = IntBox(w)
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
    left = Signal()     # closed for good; hidden next to the clock does not count

    def __init__(self, settings: Settings, tr) -> None:
        super().__init__()
        self.settings = settings
        self.t = tr
        self.setWindowTitle(f"{tr('title')} v{__version__}")
        self.resize(1180, 780)
        self.setMinimumSize(900, 600)
        self._save_timer = QTimer(self, singleShot=True, interval=500)
        self._save_timer.timeout.connect(self._save)
        self._changed: set[str] = set()
        self.live = Live(settings, self)
        self.pictures = Pictures(settings, self.live.engine.log, self, archive=self.live.engine.store_pictures)
        self.steam_login = SteamLogin(self)
        self.background = Background(self)
        self.live.event_note.connect(self._event_note)
        self.updates = Updates(self)
        self._leaving = False        # no more questions while closing
        self.account_dialog = None   # progress of a change of the Steam account
        self.store_facts: dict = {}  # facts of the store the collection rules asked for, kept until the program ends
        self.last_wishlist = None    # answer of the last check, for the wishlist window
        self.live.wishlist.connect(self._wishlist_checked)
        self.live.free_notice.connect(lambda text, error: tell(self, text, error=error))
        self.live.free_login.connect(self._login_renewed)
        self.live.account.connect(self._account_news)

        self.overview = OverviewPage(self)
        self.free = FreePage(self)
        self.store = StorePage(self)
        self.saves = SavesPage(self)
        self.media = MediaPage(self)
        self.stats = StatsPage(self)
        self.log = LogPage(self)
        self.look = LookSettingsPage(self)
        self.settings_page = SettingsPage(self, self.look)
        self.addSubInterface(self.overview, FIF.HOME, plain(tr("tab_dashboard")))
        self.addSubInterface(self.free, FIF.TAG, plain(tr("view_free")))
        self.addSubInterface(self.store, FIF.SHOPPING_CART, plain(tr("ss_tab")))
        self.addSubInterface(self.saves, FIF.SAVE, plain(tr("svt_tab")))
        self.addSubInterface(self.media, FIF.PHOTO, plain(tr("med_title")))
        self.addSubInterface(self.stats, FIF.PIE_SINGLE, plain(tr("tab_stats")))
        self.addSubInterface(self.log, FIF.DOCUMENT, plain(tr("tab_log")))
        self.addSubInterface(self.settings_page, FIF.SETTING, plain(tr("tab_settings")), NavigationItemPosition.BOTTOM)
        self.navigationInterface.addItem("classic", FIF.LINK, tr("qt_btn_open_classic"), self.open_classic,
                                         selectable=False, position=NavigationItemPosition.BOTTOM)
        self._bg_pixmap: Optional[QPixmap] = None
        self.apply_mica()
        self.glow = GlowOverlay(self, self._glow_targets, self._scrolling)
        self.glow.configure(settings)
        self.live.line.connect(lambda line: self.log.ui_line(line[10:]))   # without its own time stamp
        self.live.library.connect(lambda _games: self.stats.render_stats() if self.stats.isVisible() else None)
        self.live.post(lambda: self.live.engine.set_demo(settings.qt_demo_rows))
        QTimer.singleShot(50, self._begin)

    def _event_note(self, title: str, text: str) -> None:
        """News about Steam events: in the window while it is open, else next to the clock."""
        if self.background.hidden or self.isMinimized():
            self.background.notify(title, text, always=True)
        else:
            tell(self, text, title=title)

    def _begin(self) -> None:
        self.live.start()
        self.overview.refresh()
        self.overview.load()
        QTimer.singleShot(3000, self.steam_login.restore)
        self.background.sync()
        self.updates.begin()
        in_background(self, control.find_running, self._other_program)

    def _other_program(self, client) -> None:
        """Two programs must not idle the same games: a running server mode is asked to end first."""
        live = self.live
        if isinstance(client, Exception) or client is None or client.kind != control.KIND_SERVER:
            live.post(live.engine.allow_control)
        elif self.isVisible() and not self.isMinimized() and ask(self, self.t("cli_server_ask")):
            in_background(self, lambda: _end_server(client), lambda _res: live.post(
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
            page = next((p for p in (self.stackedWidget.widget(i) for i in range(self.stackedWidget.count()))
                         if p.objectName() == baton.extra.get("page")), None)
            if page is not None:
                self.switchTo(page)
            if baton.extra.get("auto") and self.settings.update_tell_after and baton.version_from != __version__:
                QTimer.singleShot(2500, lambda: self.updates.tell_installed(baton.version_from or "?"))
        by_system = autostart.started_by_autostart(argv)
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
            self.last_wishlist = None
            self.overview.reread()
            self.free.sync()
            self.media.forget()
            QTimer.singleShot(1500, self.steam_login.restore)
        if news.done:
            self.settings_page.sync()
            self.overview.refresh()

    def _wishlist_checked(self, res) -> None:
        if not res.error:
            self.last_wishlist = res
        for deal in res.deals[:3]:
            tell(self, self.t("wish_deal", name=deal.display_name, pct=deal.discount_pct, price=deal.price_text,
                              was=deal.original_text or "–"), title=self.t("wish_title"))

    def open_settings(self, group: str) -> None:
        self.switchTo(self.settings_page)
        self.settings_page.open(group)

    def open_saves(self, appid: int, edit: bool = False) -> None:
        self.switchTo(self.saves)
        self.saves.focus(appid, edit)

    def open_cheats(self, appid: int = 0) -> None:
        CheatDialog(self, appid).exec()

    def open_achievements(self, appid: int, name: str) -> None:
        achievements_dialog.open_achievements(self, appid, name)

    def games(self) -> list[Game]:
        engine = self.live.engine
        return (engine.games or []) + engine.demo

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
        page = self.stackedWidget.currentWidget()
        if page in (self.overview, self.free, self.store, self.saves, self.media) and page.isVisible():
            widgets = []
            if where in ("cards", "all"):
                widgets += [(c, 3.0) for c in getattr(page, "cards", ())]
            if where in ("table", "all"):
                widgets.append((page.table, 4.0))
            out += [(QRect(w.mapTo(self, QPoint(0, 0)), w.size()), r, False) for w, r in widgets]
        return out

    def _scrolling(self) -> bool:
        return any(scrolling.is_moving(d) for d in (self.overview.table.scrollDelagate, self.free.table.scrollDelagate,
                             self.free.panel.scrollDelagate, self.store.table.scrollDelagate,
                             self.store.panel.scrollDelagate, self.saves.table.scrollDelagate,
                             self.saves.panel.scrollDelagate, *self.media.delegates(),
                             self.stats.scrollDelagate, *self.settings_page.delegates()))

    def set_option(self, attr: str, value) -> None:
        setattr(self.settings, attr, value)
        if attr == "update_mode":
            update_tools.set_mode(self.settings, value)
            self._changed.add("update_auto_download")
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
                    "qt_scroll_accel", "qt_scroll_snap", "qt_scroll_rows", "qt_scroll_style", "qt_row_cache",
                    "row_numbers"):
            self.overview.apply_look()
            self.free.apply_look()
            self.store.apply_look()
            self.saves.apply_look()
            self.media.apply_look()
            self.stats.apply_look()
            apply_scrolling(self.settings, self.look.scrollDelagate, self.look)
            self.settings_page.apply_look()
        if attr in ("close_action", "minimize_to_tray"):
            self.background.sync()
        if attr.startswith(("pic_", "qt_pic_")) or attr == "sgdb_key":
            self.pictures.configure()
        self._changed.add(attr)
        self._save_timer.start()

    def _save(self) -> None:
        if self.live.engine.account_moved():      # config.json belongs to another account right now
            self._save_timer.start()
            return
        try:
            save_settings(self.settings)
        except Exception as exc:  # noqa: BLE001
            InfoBar.error("config.json", str(exc), duration=6000, parent=self)
        changed, self._changed = self._changed, set()
        self.live.options_changed(changed)
        if "qt_demo_rows" in changed:
            self.overview.refresh()

    def flush(self) -> None:
        """Save now: take over a text that is still being typed, then everything that waits for the timer."""
        field = self.focusWidget()
        if field is not None:
            field.clearFocus()
        if self._save_timer.isActive():
            self._save_timer.stop()
            self._save()

    def open_classic(self) -> None:
        """Restart with the classic (Tk) window; it takes over the running games like a new version does."""
        why = window_choice.problem(window_choice.CLASSIC)
        if why:
            tell(self, why, error=True, title=self.t("qt_btn_open_classic"))
        elif ask(self, self.t("qt_switch_ask"), self.t("qt_btn_open_classic")):
            self.set_option("ui_window", window_choice.CLASSIC)
            self.updates.restart(window_choice.restart_command())

    def closeEvent(self, e) -> None:  # noqa: N802
        app = QApplication.instance()
        if not self._leaving and not app.isSavingSession():     # signing out of the system: no questions
            if self.background.closing() != "quit" or (
                    self.live.busy() and not MessageBox(self.t("title"), self.t("confirm_quit"), self).exec()):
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

    def leave(self, *, ask_first: bool = True) -> None:
        """End the program, whatever the X would do."""
        if self._leaving or (ask_first and self.live.busy() and not ask(self, self.t("confirm_quit"))):
            return
        self._leaving = True
        self.close()


def _end_server(client) -> None:
    import time
    try:
        client.call("quit")
        until = time.monotonic() + 45
        while control.find_running() is not None and time.monotonic() < until:
            time.sleep(0.5)
    except control.NotRunning:
        pass


def apply_font_scale(app: QApplication, percent) -> None:
    pct = clamp(percent, 80, 150, 100)
    base = getattr(app, "_sia_base_pt", None)
    if base is None:
        base = app.font().pointSizeF() or 9.0
        app._sia_base_pt = base  # type: ignore[attr-defined]
    font = QFont(app.font())
    font.setPointSizeF(base * pct / 100.0)
    app.setFont(font)
