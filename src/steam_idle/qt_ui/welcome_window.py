"""The welcome screen (v4.3.0): a painted room to look into, and a bar with the choices below it.

A program of its own, started by :mod:`steam_idle.welcome`. It says ``go`` or ``stop`` on its
standard output and closes when its standard input ends, i.e. when the main window is there.
"""
from __future__ import annotations

import os
import sys
import threading
import webbrowser
from pathlib import Path
from typing import Callable, Optional

from PySide6.QtCore import QPoint, QPointF, QPropertyAnimation, QRect, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QIcon, QLinearGradient, QPainter, QPainterPath, QPalette, QPen, QPixmap
from PySide6.QtWidgets import (QApplication, QBoxLayout, QButtonGroup, QComboBox, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QLineEdit, QPushButton, QScrollArea, QStackedWidget, QVBoxLayout, QWidget)

from .. import account_switch, config as cfg, welcome, window_choice
from ..i18n import AUTO_LANGUAGE_LABEL, LANGUAGE_NAMES, Translator, decimal_comma
from ..library import find_steam_folder
from . import designs
from .welcome_room import TITLES, Look, tick
from .welcome_stage import Stage

SIZE, LEAST = QSize(1180, 720), QSize(800, 540)
MARGIN = 18
BAR, NARROW = 196, 1080           # height of the bar; below this width its columns stand on top of each other
KEY_PAGE = "https://steamcommunity.com/dev/apikey"
CLASSIC_COLORS = designs.Design("classic", "", "dark", ("#1b2838", "#171a21"), "#66c0f4", ("#66c0f4", "#1a9fff", "#a4d007"))
WAIT_FOR_WINDOW = 45_000        # ms; then the screen goes even without an answer
TOUR = 2                        # stack pages: 0 choices, 1 account, 2–5 introduction
LAST = 5


class Tile(QPushButton):
    """A choice with a small picture: a window or a design."""

    def __init__(self, design: designs.Design, name: str, size: QSize, look: Callable[[], designs.Design]) -> None:
        super().__init__()
        self.design, self.look = design, look
        self.setText(name)
        self.setCheckable(True)
        self.setFixedSize(size)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(name)
        self.setToolTip(name)

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.maximumSize()

    def paintEvent(self, _e) -> None:  # noqa: N802
        d, own = self.design, self.look()
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        text = 20 if self.height() > 50 else 0
        box = QRectF(2, 2, self.width() - 4, self.height() - 4 - text)
        dark = is_dark(d)
        c1, c2 = d.bg if d.bg[0] else (("#2b2f38", "#1c1f26") if dark else ("#ffffff", "#e6ebf2"))
        g = QLinearGradient(box.topLeft(), box.bottomRight())
        g.setColorAt(0, QColor(c1))
        g.setColorAt(1, QColor(c2))
        hot = self.isChecked() or self.hasFocus()
        p.setPen(QPen(QColor(own.accent) if hot else QColor(128, 128, 128, 110), 2.4 if hot else 1))
        p.setBrush(g)
        p.drawRoundedRect(box, 8, 8)
        ink = QColor(255, 255, 255, 46) if dark else QColor(0, 0, 0, 36)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(ink)
        if text:                                    # a little window
            classic = d.key == "classic"
            if classic:
                p.drawRect(QRectF(box.x() + 8, box.y() + 8, box.width() - 16, 6))
            else:
                p.drawRoundedRect(QRectF(box.x() + 8, box.y() + 8, 12, box.height() - 16), 4, 4)
            left = box.x() + (8 if classic else 27)
            for i in range(3):
                y = box.y() + 20 + i * 10
                if y + 6 < box.bottom():
                    p.drawRoundedRect(QRectF(left, y, box.right() - left - 8, 5), 0 if classic else 2.5, 0 if classic else 2.5)
            p.setBrush(QColor(d.accent))
            p.drawRoundedRect(QRectF(left, box.y() + 20, 26, 5), 2, 2)
            p.setPen(self.palette().color(QPalette.ColorRole.WindowText))
            p.drawText(QRectF(0, self.height() - text, self.width(), text), int(Qt.AlignmentFlag.AlignCenter), self.text())
        else:
            for i, color in enumerate(d.glow):
                p.setBrush(QColor(color))
                p.drawEllipse(QRectF(box.center().x() - 16 + i * 11, box.center().y() - 5, 10, 10))
        if self.isChecked():
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor(own.accent))
            at = QRectF(box.right() - 17, box.y() + 3, 14, 14)
            p.drawEllipse(at)
            tick(p, at.center(), 7, 1.0, QColor("#0c1018"))


class Choice(QComboBox):
    """The style sheet takes the arrow away, so it is drawn here."""

    def paintEvent(self, e) -> None:  # noqa: N802
        super().paintEvent(e)
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(QPen(self.palette().color(QPalette.ColorRole.Text), 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        x = 18 if self.isRightToLeft() else self.width() - 18
        y = self.height() / 2
        p.drawPolyline([QPointF(x - 4.5, y - 2), QPointF(x, y + 2.5), QPointF(x + 4.5, y - 2)])


class Dots(QWidget):
    def __init__(self, count: int) -> None:
        super().__init__()
        self.count, self.at, self.color = count, 0, QColor("white")
        self.setFixedSize(count * 14 + 14, 12)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        x = 0.0
        for i in range(self.count):
            wide = 20 if i == self.at else 8
            p.setBrush(self.color if i == self.at else QColor(128, 136, 150, 130))
            p.drawRoundedRect(QRectF(x, 2, wide, 8), 4, 4)
            x += wide + 6


def is_dark(d: designs.Design) -> bool:
    if d.mode:
        return d.mode == "dark"
    return QApplication.styleHints().colorScheme() != Qt.ColorScheme.Light


def round_picture(file: Path, size: int, ratio: float) -> QPixmap:
    pix = QPixmap(round(size * ratio), round(size * ratio))
    pix.setDevicePixelRatio(ratio)
    pix.fill(Qt.GlobalColor.transparent)
    img = QPixmap(str(file))
    if img.isNull():
        return img
    p = QPainter(pix)
    p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
    path = QPainterPath()
    path.addEllipse(0, 0, size, size)
    p.setClipPath(path)
    p.drawPixmap(QRect(0, 0, size, size), img)
    p.end()
    return pix


class Panel(QFrame):
    """The bar with the choices. Everything in it is a normal control, reachable with the keyboard."""

    def __init__(self, win: "WelcomeWindow") -> None:
        super().__init__(win)
        self.win = win
        self.setObjectName("panel")
        lay = QHBoxLayout(self)
        lay.setContentsMargins(26, 15, 22, 15)
        lay.setSpacing(24)
        self.columns: list[QBoxLayout] = []
        self.stack = QStackedWidget()
        lay.addWidget(self.stack, 1)
        self.stack.addWidget(self._choices())
        self.stack.addWidget(self._account())
        self.tour_labels = [self._tour_page() for _ in range(4)]
        self.side = QWidget()
        self.side.setObjectName("page")
        self.side.setFixedWidth(196)
        way = QVBoxLayout(self.side)
        way.setContentsMargins(0, 0, 0, 0)
        way.setSpacing(8)
        self.dots = Dots(6)
        way.addWidget(self.dots, 0, Qt.AlignmentFlag.AlignHCenter)
        way.addStretch(1)
        self.main, self.other, self.back = QPushButton(), QPushButton(), QPushButton()
        self.main.setObjectName("main")
        self.main.setDefault(True)
        for b, action in ((self.main, win.forward), (self.other, win.other_way), (self.back, win.backward)):
            if b is not self.main:
                b.setObjectName("quiet")
            b.clicked.connect(action)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            way.addWidget(b)
        way.addStretch(1)
        lay.addWidget(self.side)

    # -- pages -----------------------------------------------------------------------------
    def _page(self, *widths: int) -> tuple[QWidget, list[QVBoxLayout]]:
        """A page of columns; it scrolls on small screens instead of cutting something off."""
        page = QWidget()
        page.setObjectName("page")
        row = QBoxLayout(QBoxLayout.Direction.LeftToRight, page)
        row.setContentsMargins(0, 0, 4, 0)
        row.setSpacing(24)
        self.columns.append(row)
        out = []
        for width in widths:
            lay = QVBoxLayout()
            lay.setSpacing(6)
            row.addLayout(lay, width)
            out.append(lay)
        return page, out

    def arrange(self, narrow: bool) -> None:
        for row in self.columns:
            row.setDirection(QBoxLayout.Direction.TopToBottom if narrow else QBoxLayout.Direction.LeftToRight)

    def _scrolled(self, page: QWidget) -> QScrollArea:
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.Shape.NoFrame)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setWidget(page)
        return area

    @staticmethod
    def _label(name: str, lay: QVBoxLayout) -> QLabel:
        label = QLabel()
        label.setObjectName(name)
        label.setWordWrap(True)
        lay.addWidget(label)
        return label

    def _choices(self) -> QWidget:
        win = self.win
        page, (words, lay, colors) = self._page(24, 27, 31)
        self.title, self.intro = self._label("title", words), self._label("text", words)
        words.addStretch(1)
        self.language_label = self._label("caption", lay)
        self.language = Choice()
        # As wide as the panel, not as its longest entry: Windows fonts need more room.
        self.language.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.language.setMinimumContentsLength(8)
        for code, name in (("", AUTO_LANGUAGE_LABEL), *LANGUAGE_NAMES.items()):
            self.language.addItem(name, code)
        self.language.setCurrentIndex(max(0, self.language.findData(win.settings.language)))
        self.language.currentIndexChanged.connect(lambda i: win.choose_language(self.language.itemData(i)))
        lay.addWidget(self.language)
        self.window_label = self._label("caption", lay)
        row = QHBoxLayout()
        row.setSpacing(10)
        self.windows = QButtonGroup(self)
        self.window_tiles = {}
        for kind, design in ((window_choice.QT, designs.BY_KEY["fluent"]), (window_choice.CLASSIC, CLASSIC_COLORS)):
            tile = Tile(design, "", QSize(166, 72), lambda: win.design)
            tile.setMinimumWidth(90)
            tile.setChecked(win.settings.ui_window == kind)
            tile.clicked.connect(lambda _c=False, k=kind: win.choose_window(k))
            self.windows.addButton(tile)
            self.window_tiles[kind] = tile
            row.addWidget(tile, 1)
        lay.addLayout(row)
        self.design_box = QWidget()
        box = QVBoxLayout(self.design_box)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(6)
        self.design_label = self._label("caption", box)
        grid = QGridLayout()
        grid.setSpacing(8)
        self.design_group = QButtonGroup(self)
        shown = [d for d in designs.DESIGNS if d.key != "custom"]
        for i, d in enumerate(shown):
            tile = Tile(d, d.name, QSize(62, 38), lambda: win.design)
            tile.setMinimumWidth(40)
            tile.setChecked(win.settings.qt_design == d.key)
            tile.clicked.connect(lambda _c=False, k=d.key: win.choose_design(k))
            self.design_group.addButton(tile)
            grid.addWidget(tile, i // 5, i % 5)
        box.addLayout(grid)
        lay.addStretch(1)
        colors.addWidget(self.design_box)
        colors.addStretch(1)
        return self._scrolled(page)

    def _account(self) -> QWidget:
        win = self.win
        page, (words, middle, lay) = self._page(24, 26, 30)
        self.account_title, self.account_text = self._label("title", words), self._label("text", words)
        words.addStretch(1)
        people = QGridLayout()
        people.setSpacing(7)
        self.accounts = QButtonGroup(self)
        self.account_buttons: list[QPushButton] = []
        fixed = win.settings.steam_id
        shown = [a for a in win.accounts if a.steam_id == fixed] if fixed else win.accounts[:6]
        for i, acc in enumerate(shown):
            b = QPushButton("  " + acc.name.replace("&", "&&"))
            b.setObjectName("account")
            b.setCheckable(True)
            b.setIconSize(QSize(30, 30))
            b.setToolTip(acc.name)
            b.setMinimumWidth(60)
            file = welcome.avatar(win.steam, acc.steam_id)
            if file:
                b.setIcon(QIcon(round_picture(file, 30, win.devicePixelRatioF())))
            b.setChecked(acc.steam_id == (fixed or win.accounts[0].steam_id))
            b.setProperty("steam_id", acc.steam_id)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            self.accounts.addButton(b)
            self.account_buttons.append(b)
            # up to three stand below each other, more side by side
            people.addWidget(b, i // 2 if len(shown) > 3 else i, i % 2 if len(shown) > 3 else 0)
        middle.addLayout(people)
        self.by_hand = QLineEdit(fixed)
        self.by_hand.setPlaceholderText("7656119…")
        self.by_hand.setMaxLength(17)
        self.by_hand.setReadOnly(bool(fixed))
        self.by_hand.setVisible(not self.account_buttons)
        self.by_hand.textEdited.connect(lambda _x: self.check())
        middle.addWidget(self.by_hand)
        self.problem = self._label("problem", middle)
        middle.addStretch(1)
        self.key_label, self.key_text = self._label("caption", lay), self._label("text", lay)
        row = QHBoxLayout()
        self.key = QLineEdit(win.settings.api_key)
        self.key.setEchoMode(QLineEdit.EchoMode.Password)
        self.key.textEdited.connect(lambda _x: self.check())
        self.key_get = QPushButton()
        self.key_get.setObjectName("quiet")
        self.key_get.clicked.connect(lambda: webbrowser.open(KEY_PAGE))
        row.addWidget(self.key, 1)
        row.addWidget(self.key_get)
        lay.addLayout(row)
        lay.addStretch(1)
        return self._scrolled(page)

    def _tour_page(self) -> tuple[QLabel, QLabel, QLabel]:
        page, (lay,) = self._page(1)
        lay.addStretch(1)
        step, title, text = (self._label(n, lay) for n in ("caption", "big", "lead"))
        lay.addStretch(1)
        self.stack.addWidget(self._scrolled(page))
        return step, title, text

    # -- texts and values ---------------------------------------------------------------------
    def chosen_id(self) -> str:
        chosen = self.accounts.checkedButton()
        return str(chosen.property("steam_id")) if chosen else self.by_hand.text().strip()

    def check(self) -> str:
        """What is wrong with the entries, ``""`` = nothing."""
        t, steam_id, key = self.win.t, self.chosen_id(), self.key.text().strip()
        text = ""
        if steam_id and not account_switch.valid_steam_id(steam_id):
            text = t("wel_id_bad")
        elif key and len(key) != 32:
            text = t("wel_key_bad")
        self.problem.setText(text)
        return text

    def retranslate(self) -> None:
        t, fixed = self.win.t, bool(self.win.settings.steam_id)
        self.title.setText(t("wel_title"))
        self.intro.setText(t("wel_text"))
        self.language_label.setText(t("wel_language"))
        self.window_label.setText(t("wel_window"))
        for kind, tile in self.window_tiles.items():
            tile.setText(t("wel_window_" + kind))
            tile.setAccessibleName(t("wel_window_" + kind))
            tile.setToolTip(t("wel_window_" + kind))
        self.design_label.setText(t("wel_design"))
        self.account_title.setText(t("wel_account"))
        self.account_text.setText(t("wel_account_set" if fixed else
                                    "wel_account_pick" if self.account_buttons else "wel_account_none"))
        self.key_label.setText(t("wel_key"))
        self.key_text.setText(t("wel_key_text"))
        self.key_get.setText(t("wel_key_get"))
        self.key.setAccessibleName(t("wel_key"))
        self.by_hand.setAccessibleName("SteamID64")
        for i, (step, title, text) in enumerate(self.tour_labels):
            name = ("run", "unlock", "grab", "relax")[i]
            step.setText(f"{i + 1} / 4")
            title.setText(t(TITLES[i]))
            text.setText(t("wel_text_" + name))
        if self.problem.text():
            self.check()

    def show_page(self, page: int) -> None:
        win, t = self.win, self.win.t
        self.stack.setCurrentIndex(page)
        self.dots.count = LAST + 1 if win.opts["welcome_tour"] else 2
        self.dots.at = page
        if win.replaying:
            self.dots.count, self.dots.at = 4, page - TOUR
        self.dots.update()
        self.back.setText(t("wel_back"))
        self.back.setVisible(page > win.first)
        last = page == win.last
        self.main.setText(t("wel_start" if last or win.quick else "wel_next"))
        if win.replaying:
            self.main.setText(t("wel_close" if last else "wel_next"))
        self.other.setText(t("wel_tour" if win.quick else "wel_skip_tour" if page >= TOUR else "wel_start_now"))
        self.other.setVisible(not last and (not win.quick or win.opts["welcome_tour"]))

    def paintEvent(self, _e) -> None:  # noqa: N802
        d = self.win.design
        dark = is_dark(d)
        c1, c2 = d.bg if d.bg[0] else (("#272b34", "#1b1e25") if dark else ("#ffffff", "#eef2f7"))
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        g = QLinearGradient(0, 0, self.width() * .4, self.height())
        g.setColorAt(0, QColor(c1).lighter(118 if dark and c1 != "#000000" else 100))
        g.setColorAt(1, QColor(c2))
        p.setPen(QPen(QColor(255, 255, 255, 40) if dark else QColor(0, 0, 0, 30), 1))
        p.setBrush(g)
        p.drawRoundedRect(QRectF(self.rect()).adjusted(.5, .5, -.5, -.5), 18, 18)


class CloseButton(QPushButton):
    def __init__(self, parent) -> None:
        super().__init__(parent)
        self.setFixedSize(38, 38)
        self.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#d9534f") if self.underMouse() or self.hasFocus() else QColor(0, 0, 0, 110))
        p.drawEllipse(QRectF(2, 2, 34, 34))
        p.setPen(QPen(QColor("white"), 1.8, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(14, 14, 24, 24)
        p.drawLine(24, 14, 14, 24)


class WelcomeWindow(QWidget):
    answered = Signal(str)              # go · stop

    def __init__(self, settings, replaying: bool = False) -> None:
        super().__init__(None, Qt.WindowType.Window | Qt.WindowType.FramelessWindowHint)
        self.settings, self.replaying = settings, replaying
        self.opts = welcome.options_from(settings)
        if welcome.system_wants_calm():
            self.opts["welcome_animation"] = False
        if replaying:
            self.opts.update(welcome_tour=True, welcome_auto_seconds=0)
        self.t = Translator(settings.language)
        self.steam = find_steam_folder(settings.steam_path)
        self.accounts = account_switch.read_accounts(self.steam)
        self.first, self.last = (TOUR, LAST) if replaying else (0, LAST if self.opts["welcome_tour"] else 1)
        self.quick = not replaying and self.opts["welcome_seen"] > 0     # not the first time: one click is enough
        self.page = self.first
        self.over = False
        self.saw_account = False        # an account is only taken over when it was on the screen
        self.seconds = self.opts["welcome_auto_seconds"] if self.quick else 0
        self._icon = QPixmap(_icon_file())
        self.setWindowTitle("Steam Idle Automation")
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.stage = Stage(self, self.opts, self._look())
        self.panel = Panel(self)
        self.close_button = CloseButton(self)
        self.close_button.clicked.connect(self.close)
        self.stage.opened.connect(self._opened)
        self.stage.panel_at.connect(self._move_panel)
        self.panel.hide()
        self._countdown = QTimer(self)
        self._countdown.setInterval(1000)
        self._countdown.timeout.connect(self._count)
        room = self.screen().availableGeometry()
        self.setFixedSize(SIZE.boundedTo(QSize(round(room.width() * .94), round(room.height() * .94))).expandedTo(LEAST))
        self.move(room.center() - QPoint(self.width() // 2, self.height() // 2))
        self._apply_language()
        self._apply_design()

    # -- look ----------------------------------------------------------------------------------
    @property
    def design(self) -> designs.Design:
        if self.settings.ui_window == window_choice.CLASSIC:
            return CLASSIC_COLORS
        d = designs.get(self.settings)
        if d.key == "custom":
            return designs.Design("custom", "", d.mode, designs.background(self.settings),
                                  designs.valid_color(self.settings.qt_accent, d.accent), d.glow)
        return d

    def _look(self) -> Look:
        d, dark = self.design, is_dark(self.design)
        screen = d.bg if d.bg[0] else (("#20242d", "#0d0f14") if dark else ("#dfe8f3", "#b9c9de"))
        return Look(QColor(d.accent), [QColor(c) for c in d.glow], QFont(QApplication.font()), text=self.t,
                    comma=decimal_comma(self.t.language), classic=self.settings.ui_window == window_choice.CLASSIC,
                    screen=screen, dark=dark, icon=self._icon)

    def _apply_design(self) -> None:
        d, dark = self.design, is_dark(self.design)
        self.stage.set_look(self._look())
        ink, soft = ("#f2f5f9", "#aab4c2") if dark else ("#18202b", "#55606f")
        field = "rgba(255,255,255,0.08)" if dark else "rgba(255,255,255,0.9)"
        edge = "rgba(255,255,255,0.16)" if dark else "rgba(0,0,0,0.18)"
        accent = QColor(d.accent)
        on_accent = "#0c1018" if accent.lightnessF() > .45 else "#ffffff"
        listing = "#272c36" if dark else "#ffffff"
        self.panel.dots.color = accent
        self.panel.setStyleSheet(f"""
            QWidget {{ color: {ink}; font-size: 14px; }}
            #page, QScrollArea, QStackedWidget {{ background: transparent; }}
            #title {{ font-size: 23px; font-weight: 800; }}
            #big {{ font-size: 28px; font-weight: 800; }}
            #lead {{ color: {soft}; font-size: 16px; }}
            #text {{ color: {soft}; font-size: 13px; }}
            #caption {{ color: {accent.name() if dark else accent.darker(125).name()}; font-size: 12px; font-weight: 700; }}
            #problem {{ color: {'#ff8f8a' if dark else '#b3261e'}; font-size: 13px; }}
            QComboBox, QLineEdit {{ background: {field}; border: 1px solid {edge}; border-radius: 9px; padding: 6px 11px; }}
            QComboBox:focus, QLineEdit:focus {{ border: 1px solid {accent.name()}; }}
            QComboBox::drop-down {{ border: none; width: 26px; }}
            QComboBox QAbstractItemView {{ background: {listing}; border: 1px solid {edge}; padding: 4px;
                                           selection-background-color: {accent.name()}; selection-color: {on_accent}; }}
            #main {{ background: {accent.name()}; color: {on_accent}; border: 2px solid transparent; border-radius: 13px;
                     padding: 11px; font-size: 16px; font-weight: 700; }}
            #main:hover {{ background: {accent.lighter(112).name()}; }}
            #main:focus {{ border: 2px solid {ink}; }}
            #quiet {{ background: {field}; border: 1px solid {edge}; border-radius: 10px; padding: 8px 12px; font-size: 13px; }}
            #quiet:hover, #account:hover, #quiet:focus {{ border: 1px solid {accent.name()}; }}
            #account {{ background: {field}; border: 1px solid {edge}; border-radius: 11px; padding: 5px 10px;
                        text-align: left; font-weight: 600; }}
            #account:checked {{ border: 2px solid {accent.name()}; }}
            QScrollBar:vertical {{ background: transparent; width: 6px; }}
            QScrollBar::handle:vertical {{ background: {edge}; border-radius: 3px; min-height: 24px; }}
            QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; }}
        """)
        self.panel.design_box.setVisible(self.settings.ui_window != window_choice.CLASSIC)
        self.panel.update()

    def _apply_language(self) -> None:
        QApplication.setLayoutDirection(Qt.LayoutDirection.RightToLeft if self.t.language == "ar"
                                        else Qt.LayoutDirection.LeftToRight)
        self.panel.retranslate()
        self.panel.show_page(self.page)
        self.close_button.setAccessibleName(self.t("wel_close"))
        self.close_button.setToolTip(self.t("wel_close"))

    # -- places --------------------------------------------------------------------------------------
    def resizeEvent(self, _e) -> None:  # noqa: N802
        narrow = self.width() < NARROW
        high = min(BAR + 50 * narrow, round(self.height() * .48))
        self._panel_rect = QRect(MARGIN, self.height() - high - MARGIN, self.width() - 2 * MARGIN, high)
        self.panel.arrange(narrow)
        self.stage.panel = self._panel_rect
        self.stage.setGeometry(self.rect())
        self.panel.resize(self._panel_rect.size())
        self.close_button.move(self.width() - 50, 12)
        self.close_button.raise_()

    def _move_panel(self, part: float) -> None:
        if part > 0:
            r = self._panel_rect
            self.panel.move(r.x(), round(r.y() + (1 - part) * (r.height() + 2 * MARGIN)))
            self.panel.show()

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        if not self.stage._clock.isValid():
            self.setFocus()             # not the first button: any key skips the opening
            _round_corners(int(self.winId()))
            self.stage.begin()

    def load_pictures(self) -> None:
        self.stage.load(*welcome.choose_pictures(self.settings, self.opts))

    # -- choices ----------------------------------------------------------------------------------------
    def choose_language(self, code: str) -> None:
        self.settings.language = code
        self.t = Translator(code)
        self._apply_language()
        self._apply_design()

    def choose_window(self, kind: str) -> None:
        self.settings.ui_window = kind
        self._apply_design()

    def choose_design(self, key: str) -> None:
        self.settings.qt_design = key
        self.settings.qt_accent = designs.BY_KEY[key].accent
        self._apply_design()

    # -- the way through ------------------------------------------------------------------------------------
    def go_to(self, page: int) -> None:
        self.quick = self.quick and page == 0
        self.page = max(self.first, min(self.last, page))
        self.saw_account |= self.page == 1
        self.panel.show_page(self.page)
        self.stage.set_page(self.page - TOUR)
        self.panel.main.setFocus()

    def forward(self) -> None:
        self._stop_counting()
        if self.page == 1 and self.panel.check():
            return
        if self.page == self.last or self.quick:
            self.finish()
        else:
            self.go_to(self.page + 1)

    def backward(self) -> None:
        self.go_to(self.page - 1)

    def other_way(self) -> None:
        """The quiet button: straight to the program, or (not the first time) into the introduction."""
        self._stop_counting()
        if self.quick:
            self.go_to(TOUR)
        elif self.page == 1 and self.panel.check():
            return
        else:
            self.finish()

    def finish(self) -> None:
        if self.over:
            return
        self.over = True
        if self.replaying:
            self.leave()
            return
        s = self.settings
        steam_id, key = self.panel.chosen_id(), self.panel.key.text().strip()
        if self.saw_account and not s.steam_id and account_switch.valid_steam_id(steam_id):
            s.steam_id = steam_id
        if len(key) in (0, 32):
            s.api_key = key
        s.welcome_seen = welcome.EDITION
        try:
            cfg.save_settings(s)
        except Exception as exc:  # noqa: BLE001 - the program must open all the same
            print(f"could not save: {exc}", file=sys.stderr)
        self.panel.hide()               # the monitor says what happens now
        self.close_button.hide()
        self.stage.panel = QRect()
        self.stage.leaving = True
        self.stage.set_page(self.stage.page)
        QTimer.singleShot(WAIT_FOR_WINDOW, self.leave)
        self.answered.emit(welcome.GO)

    def leave(self) -> None:
        """Fade out and end."""
        self.over = True
        if self.stage.calm or not self.isVisible():
            self._end()
            return
        self._fade = QPropertyAnimation(self, b"windowOpacity", self)
        self._fade.setDuration(280)
        self._fade.setEndValue(0.0)
        self._fade.finished.connect(self._end)
        self._fade.start()

    def _end(self) -> None:
        self.stage.stop()
        QApplication.quit()

    def closeEvent(self, e) -> None:  # noqa: N802
        if not self.over:
            self.over = True
            self.answered.emit(welcome.STOP)
        self._end()
        e.accept()

    # -- start by itself after some seconds -----------------------------------------------------------------
    def _opened(self) -> None:
        self.stage.set_page(self.page - TOUR)
        self.panel.main.setFocus()
        if self.seconds:
            self._count_text()
            self._countdown.start()

    def _count_text(self) -> None:
        self.panel.main.setText(f"{self.t('wel_start')}  ({self.seconds})")

    def _count(self) -> None:
        self.seconds -= 1
        self._count_text()
        if self.seconds <= 0:
            self._countdown.stop()
            self.finish()

    def _stop_counting(self) -> None:
        if self._countdown.isActive():
            self._countdown.stop()
            self.panel.show_page(self.page)

    # -- mouse and keyboard -------------------------------------------------------------------------------------
    def mousePressEvent(self, e) -> None:  # noqa: N802
        self._stop_counting()
        if not self.stage.over:
            self.stage.skip()
        elif self.stage.poke(e.position()):
            pass
        elif e.button() == Qt.MouseButton.LeftButton and self.windowHandle():
            self.windowHandle().startSystemMove()

    def keyPressEvent(self, e) -> None:  # noqa: N802
        key = e.key()
        if not self.stage.over:
            self.stage.skip()
        elif key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.forward()
        elif key == Qt.Key.Key_Escape and self._countdown.isActive():
            self._stop_counting()
        elif key == Qt.Key.Key_Escape and self.replaying:
            self.close()
        elif key == Qt.Key.Key_PageDown and self.page < self.last:
            self.forward()
        elif key == Qt.Key.Key_PageUp:
            self.backward()
        else:
            super().keyPressEvent(e)


def _icon_file() -> str:
    from .main import _find_icon
    icon = Path(_find_icon() or "")
    png = icon.with_name("icon.png")
    return str(png if png.is_file() else icon)


def _round_corners(hwnd: int) -> None:
    """Windows 11 rounds a frameless window only when asked."""
    if sys.platform != "win32":
        return
    import ctypes
    try:
        value = ctypes.c_int(2)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 33, ctypes.byref(value), 4)
    except (AttributeError, OSError):
        pass


def _let_the_program_come_to_front() -> None:
    """Windows lets only the program in front open another window in front."""
    if sys.platform == "win32":
        import ctypes
        try:
            ctypes.windll.user32.AllowSetForegroundWindow(ctypes.c_uint(0xFFFFFFFF))
        except (AttributeError, OSError):
            pass


class Ear(QWidget):
    """Hears when the program that opened us is done (its end of the pipe closes)."""
    ended = Signal()

    def listen(self) -> None:
        def wait() -> None:
            if sys.stdin is None:
                return
            try:
                while sys.stdin.buffer.read(1):
                    pass
            except (AttributeError, OSError, ValueError):
                return
            try:
                self.ended.emit()
            except RuntimeError:
                pass
        threading.Thread(target=wait, daemon=True).start()


def main(argv: Optional[list[str]] = None) -> int:
    from .main import set_window_zoom
    argv = list(sys.argv[1:] if argv is None else argv)
    for var in ("QT_WIDGETS_RHI", "QT_WIDGETS_RHI_BACKEND", "QT_QUICK_BACKEND"):
        os.environ.pop(var, None)       # software painting only, see main.py
    cfg.ensure_data_dir()
    settings = cfg.load_settings()
    cfg.set_cache_dir(settings.cache_dir)
    set_window_zoom(settings.qt_ui_zoom)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication(["steam-idle-welcome"])
    app.setStyle("Fusion")              # the same controls everywhere; the colours come from the design
    app.setApplicationName("Steam Idle Automation")
    app.setQuitOnLastWindowClosed(False)
    icon = _icon_file()
    if icon:
        app.setWindowIcon(QIcon(icon))
    replaying = welcome.REPLAY in argv
    win = WelcomeWindow(settings, replaying)
    ear = Ear()

    def answer(word: str) -> None:
        if word == welcome.GO:
            _let_the_program_come_to_front()
        try:
            print(word, flush=True)
        except (AttributeError, OSError, ValueError):
            pass

    if not replaying:
        win.answered.connect(answer)
        ear.ended.connect(win.leave)
        ear.listen()
    win.show()
    win.activateWindow()
    QTimer.singleShot(0, win.load_pictures)
    code = app.exec()
    sys.stdout and sys.stdout.flush()
    os._exit(code)                      # the listening thread may still wait
