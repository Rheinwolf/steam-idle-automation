"""The cards of the welcome screen (v4.7.9): one question of the setup assistant on each of them.

Only controls and texts; what an answer changes is in :mod:`steam_idle.setup_guide`, the way from card to card in
:mod:`welcome_window`. Everything is a normal Qt control, reachable with the keyboard and for screen readers.
"""
from __future__ import annotations

import re
import webbrowser
from pathlib import Path
from typing import Callable

from PySide6.QtCore import QPointF, QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QIcon, QLinearGradient, QPainter, QPainterPath, QPalette, QPen, QPixmap
from PySide6.QtWidgets import (QApplication, QButtonGroup, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout,
                               QLabel, QLayout, QLineEdit, QPushButton, QScrollArea, QSizePolicy, QStackedWidget, QStyle,
                               QStyleOptionButton, QStylePainter, QVBoxLayout, QWidget)

from .. import account_switch, config as cfg, setup_guide as sg, welcome
from ..i18n import AUTO_LANGUAGE_LABEL, LANGUAGE_NAMES, decimal_comma
from ..storage import human_size
from . import designs
from .welcome_screen import tick

KEY_PAGE = "https://steamcommunity.com/dev/apikey"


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
            p.drawRoundedRect(QRectF(box.x() + 8, box.y() + 8, 12, box.height() - 16), 4, 4)
            left = box.x() + 27
            for i in range(3):
                y = box.y() + 20 + i * 10
                if y + 6 < box.bottom():
                    p.drawRoundedRect(QRectF(left, y, box.right() - left - 8, 5), 2.5, 2.5)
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


def breakable(folder: str) -> str:
    """A path may break after every folder, and a very long name inside; one long word would widen the whole card."""
    return re.sub(r"([\\/]|[^\\/\u200b]{24})", "\\1\u200b", folder)


class Line(QPushButton):
    """A line of the summary: a long name ends in "\u2026" instead of widening the card."""

    def __init__(self) -> None:
        super().__init__()
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return QSize(80, super().minimumSizeHint().height())

    def paintEvent(self, _e) -> None:  # noqa: N802
        option = QStyleOptionButton()
        self.initStyleOption(option)
        room = self.style().subElementRect(QStyle.SubElement.SE_PushButtonContents, option, self).width()
        option.text = self.fontMetrics().elidedText(self.text(), Qt.TextElideMode.ElideRight, room, int(Qt.TextFlag.TextShowMnemonic))
        QStylePainter(self).drawControl(QStyle.ControlElement.CE_PushButton, option)


class Answer(QPushButton):
    """One answer: its name, how much room it takes, what speaks for it and what against it."""

    def __init__(self, question: str, answer: str) -> None:
        super().__init__()
        self.question, self.answer = question, answer
        self.setObjectName("answer")
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        policy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        policy.setHeightForWidth(True)
        self.setSizePolicy(policy)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(15, 7, 15, 8)
        lay.setSpacing(2)
        head = QHBoxLayout()
        self.name, self.extra = QLabel(), QLabel()
        self.name.setObjectName("name")
        self.extra.setObjectName("extra")
        head.addWidget(self.name, 1)
        head.addWidget(self.extra)
        lay.addLayout(head)
        self.pro, self.con = QLabel(), QLabel()
        for label, sign in ((self.pro, "pro"), (self.con, "con")):
            row = QHBoxLayout()
            row.setSpacing(7)
            mark = QLabel("+" if sign == "pro" else "\u2212")
            mark.setObjectName(sign)
            mark.setFixedWidth(11)
            label.setObjectName("why")
            row.addWidget(mark, 0, Qt.AlignmentFlag.AlignTop)
            row.addWidget(label, 1)
            lay.addLayout(row)
        for label in self.findChildren(QLabel):
            label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        for label in (self.name, self.pro, self.con):
            label.setWordWrap(True)

    def hasHeightForWidth(self) -> bool:  # noqa: N802
        return True

    def heightForWidth(self, width: int) -> int:  # noqa: N802
        return self.layout().totalHeightForWidth(width)

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.layout().totalSizeHint()

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return QSize(120, self.layout().totalMinimumSize().height())

    def translate(self, t: Callable[..., str], extra: str = "") -> None:
        key = f"sg_{self.question}_{self.answer}"
        a, b = sg.STORE_HOURS
        self.name.setText(t(key))
        self.pro.setText(t(key + "_pro"))
        self.con.setText(t(key + "_con", a=a, b=b))
        best = sg.RECOMMENDED[self.question] == self.answer
        self.extra.setText(" \u00b7 ".join(x for x in (extra, t("sg_recommended") if best else "") if x))
        self.setAccessibleName(f"{t(key)}. + {self.pro.text()}. \u2212 {self.con.text()}. {self.extra.text()}")


class Card(QFrame):
    """The card on the left. ``win`` is the :class:`welcome_window.WelcomeWindow`."""
    STEPS = ("start", "look", sg.PHONE, sg.AI, sg.PICTURES, sg.PROGRAM, "end")

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.setObjectName("card")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 18, 24, 18)
        lay.setSpacing(6)
        top = QHBoxLayout()
        self.step = QLabel()
        self.step.setObjectName("caption")
        self.dots = Dots(len(self.STEPS))
        top.addWidget(self.step, 1)
        top.addWidget(self.dots)
        lay.addLayout(top)
        self.title = self._label("title", lay)
        self.stack = QStackedWidget()
        lay.addWidget(self.stack, 1)
        self.answers: dict[str, QButtonGroup] = {}
        self.buttons: dict[str, list[Answer]] = {}
        self.folder: str = win.settings.cache_dir
        for name in self.STEPS:
            page = {"start": self._start, "look": self._look, "end": self._end}.get(name)
            self.stack.addWidget(self._scrolled(page() if page else self._question(name)))
        way = QHBoxLayout()
        way.setSpacing(8)
        self.back, self.later, self.main = QPushButton(), QPushButton(), QPushButton()
        self.main.setObjectName("main")
        self.main.setDefault(True)
        for b, action in ((self.back, win.backward), (self.later, win.other_way), (self.main, win.forward)):
            if b is not self.main:
                b.setObjectName("quiet")
            b.clicked.connect(action)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
        way.addWidget(self.back)
        way.addWidget(self.later)
        way.addStretch(1)
        way.addWidget(self.main)
        lay.addLayout(way)

    # -- pages -----------------------------------------------------------------------------
    @staticmethod
    def _page() -> tuple[QWidget, QVBoxLayout]:
        page = QWidget()
        page.setObjectName("page")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 2, 6, 2)
        lay.setSpacing(8)
        return page, lay

    @staticmethod
    def _scrolled(page: QWidget) -> QScrollArea:
        """Scrolls on small screens instead of cutting something off."""
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.Shape.NoFrame)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        area.setWidget(page)
        return area

    @staticmethod
    def _label(name: str, lay) -> QLabel:
        label = QLabel()
        label.setObjectName(name)
        label.setWordWrap(True)
        lay.addWidget(label)
        return label

    def _start(self) -> QWidget:
        win = self.win
        page, lay = self._page()
        self.intro = self._label("text", lay)
        self.language_label = self._label("caption", lay)
        self.language = Choice()
        # As wide as the card, not as its longest entry: Windows fonts need more room.
        self.language.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.language.setMinimumContentsLength(8)
        for code, name in (("", AUTO_LANGUAGE_LABEL), *LANGUAGE_NAMES.items()):
            self.language.addItem(name, code)
        self.language.setCurrentIndex(max(0, self.language.findData(win.settings.language)))
        self.language.currentIndexChanged.connect(lambda i: win.choose_language(self.language.itemData(i)))
        lay.addWidget(self.language)
        self.account_box = QWidget()
        self.account_box.setObjectName("page")
        lay.addWidget(self.account_box)
        # Beside the running program there is no account to ask for: this is how things are now.
        self.now = self._lines(self.STEPS[1:-1], lay) if win.again else {}
        lay.addStretch(1)
        lay = QVBoxLayout(self.account_box)
        lay.setContentsMargins(0, 6, 0, 0)
        lay.setSpacing(6)
        self.account_title, self.account_text = self._label("caption", lay), self._label("text", lay)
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
            people.addWidget(b, i // 2, i % 2)
        lay.addLayout(people)
        self.by_hand = QLineEdit(fixed)
        self.by_hand.setPlaceholderText("7656119\u2026")
        self.by_hand.setMaxLength(17)
        self.by_hand.setReadOnly(bool(fixed))
        self.by_hand.setVisible(not self.account_buttons)
        self.by_hand.textEdited.connect(lambda _x: self.check())
        lay.addWidget(self.by_hand)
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
        self.problem = self._label("problem", lay)
        self.account_box.setVisible(not win.again)
        return page

    def _look(self) -> QWidget:
        win = self.win
        page, lay = self._page()
        self.look_text = self._label("text", lay)
        grid = QGridLayout()
        grid.setSpacing(8)
        self.design_group = QButtonGroup(self)
        shown = [d for d in designs.DESIGNS if d.key != "custom"]
        for i, d in enumerate(shown):
            tile = Tile(d, d.name, QSize(124, 82), lambda: win.design)
            tile.setMinimumWidth(80)
            tile.setChecked(win.settings.qt_design == d.key)
            tile.clicked.connect(lambda _c=False, k=d.key: win.choose_design(k))
            self.design_group.addButton(tile)
            grid.addWidget(tile, i // 3, i % 3)
        lay.addLayout(grid)
        lay.addStretch(1)
        return page

    def _question(self, question: str) -> QWidget:
        page, lay = self._page()
        group = self.answers[question] = QButtonGroup(self)
        self.buttons[question] = []
        now = self.win.before[question]
        for answer in sg.QUESTIONS[question]:
            b = Answer(question, answer)
            b.setChecked(answer == now)
            group.addButton(b)
            self.buttons[question].append(b)
            lay.addWidget(b)
        if question == sg.PICTURES:
            group.buttonClicked.connect(lambda _b: self.show_place())
            self._where(lay)
        lay.addStretch(1)
        return page

    def _where(self, lay: QVBoxLayout) -> None:
        self.where_box = QWidget()
        self.where_box.setObjectName("page")
        lay.addWidget(self.where_box)
        lay = QVBoxLayout(self.where_box)
        lay.setContentsMargins(0, 2, 0, 0)
        lay.setSpacing(5)
        self.where = self._label("name", lay)
        row = QHBoxLayout()                          # a line of its own: beside the question it is too wide on Windows
        self.standard, self.pick = QPushButton(), QPushButton()
        self.places = QButtonGroup(self)
        for b in (self.standard, self.pick):
            b.setObjectName("place")
            b.setCheckable(True)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            self.places.addButton(b)
            row.addWidget(b)
        row.addStretch(1)
        self.standard.clicked.connect(lambda: self.choose_folder(""))
        self.pick.clicked.connect(self._browse)
        lay.addLayout(row)
        self.place_text = self._label("text", lay)
        self.place_problem = self._label("problem", lay)

    def _lines(self, names, lay) -> dict[str, QPushButton]:
        """One line for each question, a click leads there."""
        lines = {}
        for name in names:
            lines[name] = b = Line()
            b.setObjectName("line")
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda _c=False, i=self.STEPS.index(name): self.win.go_to(i))
            lay.addWidget(b)
        return lines

    def _end(self) -> QWidget:
        page, lay = self._page()
        self.end_text = self._label("text", lay)
        self.lines = self._lines(self.STEPS[:-1], lay)
        self.then = self._label("text", lay)
        lay.addStretch(1)
        return page

    # -- the folder for the pictures ------------------------------------------------------------
    def answer(self, question: str) -> str:
        chosen = self.answers[question].checkedButton()
        return chosen.answer if chosen else self.win.before[question]

    def _size(self, n: int) -> str:
        text = human_size(n)
        return text.replace(".", ",") if decimal_comma(self.win.t.language) else text

    def put_back(self, question: str) -> None:
        """The question was put off: show again what is true now."""
        for b in self.buttons.get(question, ()):
            b.setChecked(b.answer == self.win.before[question])
        if question == sg.PICTURES:
            self.folder = self.win.settings.cache_dir
            self.show_place()

    def _browse(self) -> None:
        start = self.folder or str(cfg.CACHE_DIR)
        chosen = QFileDialog.getExistingDirectory(self.win, self.win.t("sg_where"), start)
        if chosen:
            self.choose_folder(chosen)
        else:
            self.show_place()

    def choose_folder(self, chosen: str) -> None:
        """``""`` = the standard folder."""
        if chosen:
            place = sg.look_at(chosen, self.win.need(self.answer(sg.PICTURES)))
            if place.problem in ("bad", "write") or not place.folder:
                self.show_place()
                self.place_problem.setText(self.win.t("sg_" + (place.problem or "bad")))
                return
            chosen = place.folder
        self.folder = chosen
        self.show_place()

    def show_place(self) -> None:
        t, answer = self.win.t, self.answer(sg.PICTURES)
        self.where_box.setVisible(answer != sg.OFF)
        self.standard.setChecked(not self.folder)
        self.pick.setChecked(bool(self.folder))
        folder = self.folder or str(cfg.default_cache_dir())
        free, need = sg.free_bytes(folder), self.win.need(answer)
        parts = [breakable(folder)]
        if free:
            parts.append(t("sg_free", size=self._size(free)))
        if self.folder != self.win.settings.cache_dir and sg.caches_exist():
            parts.append(t("sg_moves"))
        self.place_text.setText(" \u00b7 ".join(parts))
        self.place_problem.setText(
            t("sg_room") if free and need and free < need + sg.SPARE_BYTES else
            t("sg_cloud") if sg.folder_move.in_cloud(Path(folder)) else "")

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
        win = self.win
        t, fixed = win.t, bool(win.settings.steam_id)
        self.intro.setText(t("wel_text"))
        self.language_label.setText(t("wel_language"))
        self.account_title.setText(t("wel_account"))
        self.account_text.setText(t("wel_account_set" if fixed else
                                    "wel_account_pick" if self.account_buttons else "wel_account_none"))
        self.key_label.setText(t("wel_key"))
        self.key_text.setText(t("wel_key_text"))
        self.key_get.setText(t("wel_key_get"))
        self.key.setAccessibleName(t("wel_key"))
        self.by_hand.setAccessibleName("SteamID64")
        self.look_text.setText(t("sg_look_text"))
        for question, buttons in self.buttons.items():
            for b in buttons:
                need = win.need(b.answer) if question == sg.PICTURES else 0
                b.translate(t, t("sg_about", size=self._size(need)) if need else "")
        self.where.setText(t("sg_where"))
        self.standard.setText(t("sg_standard"))
        self.pick.setText(t("sg_pick"))
        self.end_text.setText(t("sg_end_text"))
        self.show_place()
        if self.problem.text():
            self.check()

    def _sum_up(self) -> None:
        """Every answer once more on the last card, and beside the running program on the first one too."""
        win, t = self.win, self.win.t
        chosen = self.accounts.checkedButton()
        who = chosen.text().strip().replace("&&", "&") if chosen else self.by_hand.text().strip()
        said = {"start": (t("wel_account"), who or "\u2013"), "look": (t("wel_design"), win.design.name or t("wel_design"))}
        if win.again:
            said["start"] = (t("wel_language"), self.language.currentText())
        for question in self.answers:
            answer = win.answers.get(question, win.before[question])
            said[question] = (t("sg_n_" + question), t(f"sg_{question}_{answer}"))
        for name, (what, value) in said.items():
            for lines in (self.lines, self.now):
                if name in lines:
                    lines[name].setText(f"{what}:  {value}".replace("&", "&&"))
                    lines[name].setToolTip(value)
        todo = sg.result(win.settings, win.answers, win.folder)["setup_todo"]
        self.then.setText("\n".join([t("sg_then")] + ["\u2022 " + t("sg_todo_" + name) for name in todo]) if todo else "")

    def show_page(self, page: int) -> None:
        win, t = self.win, self.win.t
        name = self.STEPS[page]
        last = page == len(self.STEPS) - 1
        if last or self.now and page == 0:
            self._sum_up()
        self.stack.setCurrentIndex(page)
        self.stack.currentWidget().verticalScrollBar().setValue(0)
        self.dots.at = page
        self.dots.update()
        self.step.setText(t("sg_step", n=page + 1, all=len(self.STEPS)))
        self.title.setText(self._title(name))
        self.back.setText(t("wel_back"))
        self.back.setVisible(page > 0)
        self.main.setText(t("wel_start" if last and not win.again or win.quick else "wel_close" if last else "wel_next"))
        self.later.setText(t("wel_next" if win.quick else "wel_start_now" if page == 0 else "sg_later"))
        self.later.setVisible(not last and name != "look" and not (win.again and page == 0))

    def _measure(self) -> None:
        for i in range(self.stack.count()):
            page = self.stack.widget(i).widget()
            for part in page.findChildren(QLayout) + page.findChildren(QWidget):
                part.invalidate() if isinstance(part, QLayout) else part.updateGeometry()   # now, not with the next events

    def width_for_texts(self) -> int:
        """What the widest page and the widest row of buttons need."""
        self._measure()
        t, edge = self.win.t, self.layout().contentsMargins()

        def row(*buttons: tuple[QPushButton, str]) -> int:
            return sum(b.sizeHint().width() + b.fontMetrics().horizontalAdvance(t(key))
                       - b.fontMetrics().horizontalAdvance(b.text()) + 8 for b, key in buttons)

        back, later, main = self.back, self.later, self.main
        most = max(row((later, "wel_start_now"), (main, "wel_next")), row((later, "wel_next"), (main, "wel_start")),
                   row((back, "wel_back"), (later, "sg_later"), (main, "wel_next")),
                   row((back, "wel_back"), (main, "wel_start")), row((back, "wel_back"), (main, "wel_close")),
                   *(self.stack.widget(i).widget().layout().totalMinimumSize().width() + 6 for i in range(self.stack.count())))
        return most + edge.left() + edge.right()

    def height_for(self, width: int) -> int:
        """So high that no page has to scroll; the same for all of them, so the buttons stay where they are."""
        lay = self.layout()
        edge = lay.contentsMargins()
        inner = width - edge.left() - edge.right()
        metrics, wrap = self.title.fontMetrics(), int(Qt.TextFlag.TextWordWrap)
        self._measure()
        most = 0
        for i, name in enumerate(self.STEPS):
            page = self.stack.widget(i).widget()
            title = metrics.boundingRect(QRect(0, 0, inner, 1000), wrap, self._title(name)).height()
            inside = page.layout()
            most = max(most, title + (inside.totalHeightForWidth(inner - 6) if inside.hasHeightForWidth()   # 6 = scroll bar
                                      else inside.totalSizeHint().height()))
        bars = max(self.step.sizeHint().height(), self.dots.height()) + self.main.sizeHint().height()
        return most + bars + edge.top() + edge.bottom() + lay.spacing() * (lay.count() - 1) + 4

    def _title(self, name: str) -> str:
        return self.win.t({"start": "wel_title", "end": "sg_end"}.get(name, "sg_" + name))

    def paintEvent(self, _e) -> None:  # noqa: N802
        d = self.win.design
        dark = is_dark(d)
        c1, c2 = d.bg if d.bg[0] else (("#272b34", "#1b1e25") if dark else ("#ffffff", "#eef2f7"))
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        g = QLinearGradient(0, 0, self.width() * .4, self.height())
        for at, color in ((0, QColor(c1).lighter(118 if dark and c1 != "#000000" else 100)), (1, QColor(c2))):
            color.setAlpha(236)         # the room shines through a little
            g.setColorAt(at, color)
        p.setPen(QPen(QColor(255, 255, 255, 46) if dark else QColor(0, 0, 0, 30), 1))
        p.setBrush(g)
        p.drawRoundedRect(QRectF(self.rect()).adjusted(.5, .5, -.5, -.5), 20, 20)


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
