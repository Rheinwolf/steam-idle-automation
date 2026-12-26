"""Small helpers shared by the pages of the Qt interface."""
from __future__ import annotations

import contextlib
import functools
import io
import threading
import unicodedata
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, Qt, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPixmap
from PySide6.QtWidgets import QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (DoubleSpinBox, FlowLayout, InfoBar, LineEdit, MessageBox, MessageBoxBase, PlainTextEdit,
                                RadioButton, SpinBox, SubtitleLabel, setCustomStyleSheet)

from .. import qr
from ..config import Settings
from . import scrolling

MONO_QSS = "PlainTextEdit{font-family:Consolas,monospace}"     # for setCustomStyleSheet, survives a new theme


def plain(text: str) -> str:
    """Label without the leading emoji the Tk version uses (Fluent shows real icons)."""
    text = (text or "").strip()
    while text and not (unicodedata.category(text[0])[0] == "L" or text[0].isdecimal() or text[0] in "([\"'„“«「") \
            or text[:1] == "ℹ":   # Unicode calls this one a letter
        text = text[1:].lstrip()
    return text


def mnemonic_safe(text: str) -> str:
    return text.replace("&", "&&")   # Qt would turn "&" into a keyboard shortcut


class FlowRow(FlowLayout):
    """Everything as high as a button, so that labels and boxes stand in the middle of the line."""

    def addWidget(self, w: QWidget) -> None:  # noqa: N802
        w.setMinimumHeight(max(33, w.minimumHeight()))
        super().addWidget(w)

    def _doLayout(self, rect, move: bool):  # noqa: N802
        """Hidden buttons take no room (the original leaves a gap, or skips everything on a page not shown yet)."""
        items = self._items
        self._items = [i for i in items if i.widget() is None or not i.widget().isHidden()]
        try:
            height = super()._doLayout(rect, move)
        finally:
            self._items = items
        if move:    # small things (check boxes) into the middle of their line
            lines: dict[int, list] = {}
            for item in items:
                if item.widget() is not None and not item.widget().isHidden():
                    lines.setdefault(item.geometry().y(), []).append(item)
            for line in lines.values():
                tall = max(i.geometry().height() for i in line)
                for item in line:
                    box = item.geometry()
                    if box.height() < tall:
                        item.setGeometry(box.translated(0, (tall - box.height()) // 2))
        return height


def flow_row(gap: int = 8) -> FlowRow:
    """A row that goes on in a second line instead of cutting its texts off in a narrow window."""
    row = FlowRow()
    row.setContentsMargins(0, 0, 0, 0)
    row.setHorizontalSpacing(gap)
    row.setVerticalSpacing(6)
    return row


def clamp(value, low, high, default):
    try:
        return max(low, min(high, int(value)))
    except (TypeError, ValueError):
        return default


LIST_ZOOM = (70, 250, 115)      # smallest, largest, recommended (percent)
UI_ZOOM = (80, 90, 100, 110, 125, 150, 175, 200)


def list_zoom(s: Settings) -> int:
    return clamp(s.qt_list_zoom, *LIST_ZOOM)


def list_text_percent(s: Settings) -> int:
    """Text size of the lists: the general text size times the zoom of the lists."""
    return round(clamp(s.qt_font_scale, 80, 150, 100) * list_zoom(s) / 100)


def size_rows(s: Settings, table) -> int:
    """Row height of a list for the current zoom; the game at the top stays at the top."""
    head, bar = table.verticalHeader(), table.verticalScrollBar()
    old, new = head.defaultSectionSize(), round(clamp(s.qt_row_height, 20, 60, 30) * list_zoom(s) / 100)
    if old != new:
        value = bar.value()
        head.setDefaultSectionSize(new)
        if value:
            table.updateGeometries()        # the scroll bar learns its new length now, not later
            bar.setValue(round(value / old) * new)
    size = round(13 * list_text_percent(s) / 100)
    if table.property("headerText") != size:
        table.setProperty("headerText", size)
        table.horizontalHeader().setStyleSheet(f"QHeaderView::section{{font-size:{size}px}}")
    return new


def apply_scrolling(s: Settings, delegate, widget, row_px: int = 0) -> None:
    snap = row_px if (row_px and s.qt_scroll_snap != "pixel") else 0
    scrolling.apply(delegate, widget, enabled=bool(s.qt_smooth_scroll),
                    duration_ms=clamp(s.qt_scroll_ms, 0, 600, scrolling.DEFAULT_MS),
                    fps=clamp(s.qt_scroll_fps, 0, 360, 0), acceleration=bool(s.qt_scroll_accel), style=s.qt_scroll_style,
                    snap_px=snap, rows_per_notch=clamp(s.qt_scroll_rows, 1, 10, 3))


def add_tabs(bar, tabs: Iterable[tuple[str, str]], pick: Callable[[str], Any]) -> None:
    """Fill a SegmentedWidget; ``pick`` gets the key of the clicked tab.

    QFluentWidgets hands ``True`` to the function of a clicked tab. A ``lambda key=key: …`` takes that as
    its key, so the list then showed the games of a tab named "True": none (fixed in v4.1.5).
    """
    for key, text in tabs:
        bar.addItem(key, text, functools.partial(lambda wanted, *_clicked: pick(wanted), key))


def open_path(target: Path) -> None:
    """Open a file or folder with the system's own program."""
    if not QDesktopServices.openUrl(QUrl.fromLocalFile(str(target))):
        raise OSError(f"could not be opened: {target}")


class Reply(QObject):
    """Carries the result of a another thread back into the window's thread."""
    result = Signal(object)

    def __init__(self, owner: QObject, done: Callable[[Any], None]) -> None:
        super().__init__(owner)
        self._done = done
        self.result.connect(self._finish)

    def _finish(self, value: Any) -> None:
        self._done(value)
        self.deleteLater()


def in_background(owner: QObject, work: Callable[[], Any], done: Callable[[Any], None]) -> None:
    """Run ``work`` on a thread and hand its answer (or the exception it raised) to ``done`` in the window."""
    reply = Reply(owner, done)

    def run() -> None:
        try:
            value = work()
        except Exception as exc:  # noqa: BLE001 - the caller decides what an error means
            value = exc
        try:
            reply.result.emit(value)
        except RuntimeError:   # the window was closed meanwhile
            pass

    threading.Thread(target=run, daemon=True).start()


class _WheelGuard(QObject):
    """The wheel scrolls the page; it only turns a number that was clicked before."""

    def eventFilter(self, obj, event) -> bool:  # noqa: N802
        if event.type() == QEvent.Type.Wheel and not obj.hasFocus():
            event.ignore()
            return True
        return False


def guard_wheel(box: QWidget) -> None:
    box.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
    box.installEventFilter(_WheelGuard(box))


class IntBox(SpinBox):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setKeyboardTracking(False)   # "100" is one change, not 1, 10 and 100
        guard_wheel(self)


class DecimalBox(DoubleSpinBox):
    """12 instead of 12.00, and a comma or a point both work."""

    def __init__(self, parent=None, digits: int = 2, trim: bool = True) -> None:
        super().__init__(parent)
        self.trim = trim
        self.setDecimals(max(2, digits))
        self.setKeyboardTracking(False)
        guard_wheel(self)

    def textFromValue(self, value: float) -> str:  # noqa: N802
        text = super().textFromValue(value)
        point = self.locale().decimalPoint()
        return text.rstrip("0").rstrip(point) if self.trim and point in text else text

    def _swap(self, text: str) -> str:
        point = self.locale().decimalPoint()
        return text.replace("," if point == "." else ".", point)

    def validate(self, text: str, pos: int):
        return super().validate(self._swap(text), pos)

    def valueFromText(self, text: str) -> float:  # noqa: N802
        return super().valueFromText(self._swap(text))


class TextDialog(MessageBoxBase):
    """A longer text to read or copy."""

    def __init__(self, title: str, text: str, parent, close: str, mono: bool = False) -> None:
        super().__init__(parent)
        self.box = PlainTextEdit(self)
        self.box.setReadOnly(True)
        self.box.setPlainText(text)
        self.box.setMinimumSize(620, 340)
        if mono:
            setCustomStyleSheet(self.box, MONO_QSS, MONO_QSS)
            self.box.setLineWrapMode(PlainTextEdit.LineWrapMode.NoWrap)
        self.viewLayout.addWidget(SubtitleLabel(title, self))
        self.viewLayout.addWidget(self.box)
        self.yesButton.setText(close)
        self.cancelButton.hide()


class NameDialog(MessageBoxBase):
    """Asks for one short text."""

    def __init__(self, title: str, hint: str, parent, ok: str, cancel: str, value: str = "") -> None:
        super().__init__(parent)
        self.box = LineEdit(self)
        self.box.setText(value)
        self.box.setMaxLength(80)
        self.box.setMinimumWidth(360)
        self.box.setPlaceholderText(hint)
        self.box.setAccessibleName(hint)
        self.box.returnPressed.connect(lambda: self.yesButton.click())
        self.box.textChanged.connect(lambda text: self.yesButton.setEnabled(bool(text.strip())))
        self.yesButton.setEnabled(bool(value.strip()))
        self.viewLayout.addWidget(SubtitleLabel(title, self))
        self.viewLayout.addWidget(self.box)
        self.yesButton.setText(ok)
        self.cancelButton.setText(cancel)
        self.box.setFocus()

    def name(self) -> str:
        return self.box.text().strip()


def keep_ltr(w: QWidget) -> QWidget:
    """QFluentWidgets paints lists and number boxes from the left in every language: with Arabic the arrows lay on the text."""
    w.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
    return w


class Radio(RadioButton):
    """With Arabic the circle belongs to the right. QFluentWidgets left it on the left and cut the text off (v5.2.9)."""

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(parent)
        self.setText(text)

    def paintEvent(self, e) -> None:  # noqa: N802
        self.indicatorPos = QPoint(self.width() - 12 if self.isRightToLeft() else 11, 12)
        super().paintEvent(e)

    def _drawText(self, painter: QPainter) -> None:  # noqa: N802
        if not self.isEnabled():
            painter.setOpacity(0.36)
        painter.setFont(self.font())
        painter.setPen(self.textColor())
        rtl, line = self.isRightToLeft(), Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignAbsolute
        painter.drawText(QRect(0 if rtl else 29, 0, self.width() - 29, self.height()),
                         line | (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft), self.text())


def ask(win, text: str, title: str = "") -> bool:
    return bool(MessageBox(title or win.t("title"), text, win).exec())


def show_path(win, target: Path) -> None:
    """``open_path`` for a button: when the system has no program for it, the window says so."""
    try:
        open_path(target)
    except OSError as exc:
        tell(win, str(exc), error=True)


def tell(win, text: str, *, error: bool = False, title: str = "") -> None:
    bar = (InfoBar.warning if error else InfoBar.success)(title or win.t("title"), text, duration=8000 if error else 5000,
                                                          parent=win)
    for label in (bar.titleLabel, bar.contentLabel):    # names from phones, shops and Steam are never HTML
        label.setTextFormat(Qt.TextFormat.PlainText)


def qr_pixmap(text: str, size: int, ratio: float = 1.0) -> Optional[QPixmap]:
    rows = qr.matrix(text)
    if rows is None:
        return None
    n = len(rows) + 4                                       # two white modules around it
    cell = max(1, int(size * ratio) // n)                   # whole pixels: sharp edges for the camera
    side = max(int(size * ratio), cell * n)
    pix = QPixmap(side, side)
    pix.fill(QColor("white"))
    p = QPainter(pix)
    start = (side - cell * len(rows)) // 2
    for y, row in enumerate(rows):
        for x, dark in enumerate(row):
            if dark:
                p.fillRect(QRect(start + x * cell, start + y * cell, cell, cell), QColor("black"))
    p.end()
    pix.setDevicePixelRatio(ratio)
    return pix
