"""The party at a goal (v3.0.7): the picture, a little confetti, and the note that leads here."""
from __future__ import annotations

import contextlib
import io
import random
import re
import time
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QDate, QLocale, QPointF, QRectF, Qt, QVariantAnimation
from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QLinearGradient, QPainter
from PySide6.QtWidgets import QFileDialog, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import ComboBox, FluentIcon as FIF, InfoBarIcon, ToolButton, getFont, isDarkTheme

from .. import milestones as ms
from ..milestone_desk import days_text, goal_text, joke, message
from ..rank_words import Words
from .common import guard_wheel, mnemonic_safe, plain, tell
from .part_base import Part
from .tool_dialogs import ToolDialog, show

TAG = "party"
FALL_MS = 4200
FLAKES = 90
DOTS = 46                   # confetti that lies on the picture
COLOURS = ("#3ddc84", "#4aa8ff", "#ffc83d", "#ff6b81", "#b18cff")
DARK = {"top": "#1b2029", "bottom": "#101319", "ink": "#ffffff", "muted": "#9aa4b2", "line": "#3ddc84"}
LIGHT = {"top": "#ffffff", "bottom": "#eef2f7", "ink": "#12161d", "muted": "#5d6878", "line": "#0b7a3b"}


def date_text(t, at: float) -> str:
    """The day as this language writes it, without the weekday; "" when nobody knows."""
    if at <= 0:
        return ""
    day, locale = time.localtime(at), QLocale(t.language.replace("-", "_"))
    form = re.sub(r"\s*[,،]?\s*dddd\s*[,،]?\s*", "", locale.dateFormat(QLocale.FormatType.LongFormat))
    return locale.toString(QDate(day.tm_year, day.tm_mon, day.tm_mday), form)


def line(t, row: ms.Reached) -> str:
    """"20,000 h reached on …" for the statistics page and the list."""
    when = date_text(t, row.at)
    return t("pty_line", goal=goal_text(t, row), when=when) if when else t("pty_line_old", goal=goal_text(t, row))


def is_dark(opts: dict) -> bool:
    look = opts["party_pic_look"]
    return isDarkTheme() if look == "auto" else look == "dark"


def words(t, row: ms.Reached, opts: dict) -> dict[str, str]:
    """Everything that is written on the picture; "" = left out."""
    facts = [date_text(t, row.at) if opts["party_pic_date"] else "",
             t("pty_pic_games", n=Words(t).number(row.games)) if opts["party_pic_games"] and row.games else ""]
    head = t("pty_pic_total") + ("" if row.view == "all" else " · " + t("rank_view_" + row.view))
    return {"head": head, "name": row.name, "number": Words(t).hours(row.hours),
            "days": t("pty_pic_days", days=days_text(t, row.hours)) if opts["party_pic_days"] else "",
            "joke": joke(t, row) if opts["party_humor"] else "",
            "facts": " · ".join(x for x in facts if x), "who": opts["party_pic_name"]}


def _font(pixels: float, weight: QFont.Weight = QFont.Weight.Normal, italic: bool = False) -> QFont:
    font = QFont(getFont(14))
    font.setPixelSize(max(1, round(pixels)))
    font.setWeight(weight)
    font.setItalic(italic)
    return font


def _write(p: QPainter, box: QRectF, text: str, pixels: float, colour: str, weight=QFont.Weight.Normal, italic: bool = False) -> None:
    """One centred text, made smaller until it fits; long sentences may take two lines."""
    flags = int(Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap)
    while pixels > 12:
        p.setFont(_font(pixels, weight, italic))
        need = p.boundingRect(box, flags, text)
        if need.width() <= box.width() + 1 and need.height() <= box.height() + 1:
            break
        pixels *= 0.94
    p.setPen(QColor(colour))
    p.drawText(box, flags, text)


def paint(p: QPainter, size: tuple[int, int], what: dict[str, str], dark: bool) -> None:
    w, h = size
    look = DARK if dark else LIGHT
    p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing)
    ground = QLinearGradient(0, 0, 0, h)
    ground.setColorAt(0, QColor(look["top"]))
    ground.setColorAt(1, QColor(look["bottom"]))
    p.fillRect(QRectF(0, 0, w, h), ground)
    unit = min(w, h) / 100
    dice = random.Random(20_000)
    p.setPen(Qt.PenStyle.NoPen)
    for _ in range(DOTS):           # only along the upper and the lower edge, the number stays alone
        near = dice.random() ** 2 * 0.17
        _flake(p, dice, QPointF(dice.uniform(0.02, 0.98) * w, (near if dice.random() < 0.62 else 1 - near * 0.6) * h), unit, 0.75)
    left, wide, mid = w * 0.08, w * 0.84, h / 2

    def box(top: float, high: float) -> QRectF:
        return QRectF(left, mid + top * unit, wide, high * unit)

    _write(p, box(-31, 6), what["head"], 4 * unit, look["muted"])
    if what["name"]:
        _write(p, box(-25, 8), what["name"], 5.4 * unit, look["line"], QFont.Weight.DemiBold)
    _write(p, box(-17, 24), what["number"], 21 * unit, look["ink"], QFont.Weight.Bold)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor(look["line"]))
    p.drawRoundedRect(QRectF(w / 2 - 22 * unit, mid + 8.6 * unit, 44 * unit, 0.8 * unit), 0.4 * unit, 0.4 * unit)
    top = 12.0
    for key, high, pixels, colour, italic in (("days", 7, 5.2, "ink", False), ("joke", 9, 3.5, "muted", True), ("facts", 6, 3.3, "muted", False)):
        if what[key]:
            _write(p, box(top, high), what[key], pixels * unit, look[colour], italic=italic)
            top += high + 0.6
    if what["who"]:
        _write(p, QRectF(left, h - 14.5 * unit, wide, 6 * unit), what["who"], 4 * unit, look["ink"], QFont.Weight.DemiBold)
    _write(p, QRectF(left, h - 8 * unit, wide, 4 * unit), "Steam Idle Automation", 2.4 * unit, look["muted"])


def _flake(p: QPainter, dice: random.Random, at: QPointF, unit: float, alpha: float, turn: Optional[float] = None) -> None:
    colour = QColor(dice.choice(COLOURS))
    colour.setAlphaF(max(0.0, min(1.0, alpha)))
    size, tilt = dice.uniform(0.8, 1.5) * unit, dice.uniform(0, 360)
    p.save()
    p.setBrush(colour)
    p.translate(at)
    p.rotate(tilt if turn is None else tilt + turn)
    p.drawRoundedRect(QRectF(-size / 2, -size / 4, size, size / 2), size / 8, size / 8)
    p.restore()


def picture(t, row: ms.Reached, opts: dict, dark: Optional[bool] = None) -> QImage:
    size = ms.FORMS[opts["party_pic_form"]]
    image = QImage(*size, QImage.Format.Format_RGB32)
    p = QPainter(image)
    paint(p, size, words(t, row, opts), is_dark(opts) if dark is None else dark)
    p.end()
    return image


class Preview(QWidget):
    """The picture as it will be saved. The falling confetti belongs to the window, not to the picture."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.image: Optional[QImage] = None
        self.setMinimumSize(320, 240)
        self.fall = QVariantAnimation(self, startValue=0.0, endValue=1.0, duration=FALL_MS)
        self.fall.valueChanged.connect(lambda _v: self.update())
        self.fall.finished.connect(self.update)

    def show_picture(self, image: Optional[QImage], spoken: str) -> None:
        self.image = image
        self.setAccessibleName(spoken)
        self.update()

    def frame(self) -> QRectF:
        assert self.image is not None
        scale = min(self.width() / self.image.width(), self.height() / self.image.height())
        w, h = self.image.width() * scale, self.image.height() * scale
        return QRectF((self.width() - w) / 2, (self.height() - h) / 2, w, h)

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self.image is None:
            return
        p, frame = QPainter(self), self.frame()
        ratio = self.devicePixelRatioF()
        small = self.image.scaled(round(frame.width() * ratio), round(frame.height() * ratio), Qt.AspectRatioMode.IgnoreAspectRatio,
                                  Qt.TransformationMode.SmoothTransformation)
        p.drawImage(frame, small)
        if self.fall.state() == QVariantAnimation.State.Running:
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.setPen(Qt.PenStyle.NoPen)
            p.setClipRect(frame)
            now, dice = float(self.fall.currentValue() or 0.0), random.Random(7)
            for _ in range(FLAKES):
                x, late, fast, sway = dice.random(), dice.random() * 0.35, dice.uniform(1.1, 1.7), dice.uniform(-0.05, 0.05)
                y = (now - late) * fast * 1.15 - 0.05
                at = QPointF(frame.x() + (x + sway * y) * frame.width(), frame.y() + y * frame.height())
                _flake(p, dice, at, max(5.0, frame.height() / 90), 1.0 if now < 0.8 else (1 - now) * 5, now * 900 * (sway * 20))
        p.end()


class MilestoneDialog(ToolDialog):
    """Every goal that is behind, and its picture."""

    def __init__(self, win, hours: float = 0.0, party: bool = False) -> None:
        super().__init__(win, "pty_window", "pty_hint", width=1080, height=860)
        t = self.t
        self.rows = win.live.engine.milestones.rows
        self.pick = self._combo([(row.hours, line(t, row)) for row in self.rows], hours, 340)
        self.form = self._combo([(key, t("party_pic_form_" + key)) for key in ms.FORMS], self.s.party_pic_form, 200)
        self.look = self._combo([(key, t("party_pic_look_" + key)) for key in ms.LOOKS], self.s.party_pic_look, 150)
        gear = ToolButton(FIF.SETTING, self)
        gear.setToolTip(plain(t("tab_settings")))
        gear.clicked.connect(lambda _c=False: self._settings())
        self.row(self.pick, self.form, self.look, gear)
        self.view = Preview(self)
        self.viewLayout.addWidget(self.view, 1)
        self.viewLayout.addWidget(self.status)
        self.save_btn = self.button("rv_save", self.save, primary=True)
        self.copy_btn = self.button("pty_copy", self.copy)
        for box in (self.pick, self.form, self.look, self.save_btn, self.copy_btn):
            box.setEnabled(bool(self.rows))
        if not self.rows:
            self.status.setText(t("pty_none"))
        self.pick.currentIndexChanged.connect(lambda _i: self.sync())
        self.form.currentIndexChanged.connect(lambda _i: self._option("party_pic_form", self.form))
        self.look.currentIndexChanged.connect(lambda _i: self._option("party_pic_look", self.look))
        self.sync()
        if party and self.rows and self.s.party_animate:
            self.view.fall.start()

    def _combo(self, rows: list[tuple], chosen, width: int) -> ComboBox:
        box = ComboBox(self)
        guard_wheel(box)
        for value, text in rows:
            box.addItem(plain(text), userData=value)
        box.setMinimumWidth(width)
        index = next((i for i, (value, _text) in enumerate(rows) if value == chosen), 0)
        if rows:
            box.setCurrentIndex(index)
        return box

    @property
    def reached(self) -> Optional[ms.Reached]:
        return next((r for r in self.rows if r.hours == self.pick.currentData()), None)

    def _option(self, key: str, box: ComboBox) -> None:
        self.win.set_option(key, box.currentData())
        self.sync()

    def _settings(self) -> None:
        self.reject()
        self.win.open_settings("rank", "pty_section")

    def image(self) -> Optional[QImage]:
        row = self.reached
        return picture(self.t, row, ms.options_from(self.s)) if row is not None else None

    def sync(self) -> None:
        row = self.reached
        spoken = "" if row is None else ". ".join(x for x in words(self.t, row, ms.options_from(self.s)).values() if x)
        self.view.show_picture(self.image(), spoken)

    def save(self) -> None:
        row, image = self.reached, self.image()
        if row is None or image is None:
            return
        name = str(Path.home() / f"steam-{int(row.hours)}-h.png")
        path, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("rv_save")), name, "PNG (*.png)")
        if not path:
            return
        target = Path(path if path.lower().endswith(".png") else path + ".png")
        if image.save(str(target), "PNG"):
            self.status.setText(self.t("rv_saved", path=target))
        else:
            tell(self.win, str(target), error=True)

    def copy(self) -> None:
        image = self.image()
        if image is not None:
            QGuiApplication.clipboard().setImage(image)
            self.status.setText(self.t("pty_copied"))

    def on_close(self) -> None:
        self.view.fall.stop()


def open_milestones(win, hours: float = 0.0, party: bool = False) -> MilestoneDialog:
    dialog = MilestoneDialog(win, hours, party)
    show(dialog)
    return dialog


def celebrate(win, row: ms.Reached) -> None:
    """A goal was reached: the picture right away if the person wants that and is here, else a note that waits."""
    def look() -> None:
        win.background.show_window()
        open_milestones(win, row.hours, True)

    if win.settings.party_show == "open" and win.isActiveWindow() and not win.background.hidden and win.findChild(ToolDialog) is None:
        open_milestones(win, row.hours, True)
        return
    title, text = message(win.t, row, ms.options_from(win.settings))
    win.updates.notices.show(TAG, "🎉 " + title, text, (("show", plain(win.t("pty_show")), look),), click=look, icon=InfoBarIcon.SUCCESS)


class Milestones(Part):
    """In the settings: the way to the pictures."""

    def build(self) -> None:
        self.row(self.button("pty_window", lambda: open_milestones(self.win), FIF.PHOTO))
        self.state = self.note()
        self.win.live.milestones.connect(lambda _none: self.sync())

    def sync(self) -> None:
        rows = self.win.live.engine.milestones.rows
        self.say(self.state, line(self.t, rows[0]) if rows else self.t("pty_none"))


def link_text(t, row: ms.Reached) -> str:
    return "🎉 " + mnemonic_safe(plain(line(t, row)))
