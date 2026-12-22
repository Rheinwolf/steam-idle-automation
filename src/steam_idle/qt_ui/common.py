"""Small helpers shared by the pages of the Qt interface."""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import threading
import unicodedata
from pathlib import Path
from typing import Any, Callable

from PySide6.QtCore import QEvent, QObject, Qt, Signal
from PySide6.QtWidgets import QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (DoubleSpinBox, InfoBar, LineEdit, MessageBox, MessageBoxBase, PlainTextEdit, SpinBox,
                                SubtitleLabel)

from ..config import Settings
from . import scrolling


def plain(text: str) -> str:
    """Label without the leading emoji the Tk version uses (Fluent shows real icons)."""
    text = (text or "").strip()
    while text and not (unicodedata.category(text[0])[0] == "L" or text[0].isdecimal() or text[0] in "([\"'„“«「") \
            or text[:1] == "ℹ":   # Unicode calls this one a letter
        text = text[1:].lstrip()
    return text


def mnemonic_safe(text: str) -> str:
    return text.replace("&", "&&")   # Qt would turn "&" into a keyboard shortcut


def clamp(value, low, high, default):
    try:
        return max(low, min(high, int(value)))
    except (TypeError, ValueError):
        return default


def apply_scrolling(s: Settings, delegate, widget, row_px: int = 0) -> None:
    snap = row_px if (row_px and s.qt_scroll_snap != "pixel") else 0
    scrolling.apply(delegate, widget, enabled=bool(s.qt_smooth_scroll),
                    duration_ms=clamp(s.qt_scroll_ms, 0, 600, scrolling.DEFAULT_MS),
                    fps=clamp(s.qt_scroll_fps, 0, 360, 0), acceleration=bool(s.qt_scroll_accel),
                    snap_px=snap, rows_per_notch=clamp(s.qt_scroll_rows, 1, 10, 3))


def open_path(target: Path) -> None:
    """Open a file or folder with the system's own program."""
    if sys.platform == "win32":
        import os
        os.startfile(str(target))  # type: ignore[attr-defined]
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", str(target)])


def open_folder(folder: Path) -> None:
    """Open one of the program's own folders; it is created if nothing was saved there yet."""
    folder.mkdir(parents=True, exist_ok=True)
    open_path(folder)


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
            self.box.setStyleSheet(self.box.styleSheet() + "\nPlainTextEdit{font-family:Consolas,monospace}")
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


def ask(win, text: str, title: str = "") -> bool:
    return bool(MessageBox(title or win.t("title"), text, win).exec())


def tell(win, text: str, *, error: bool = False, title: str = "") -> None:
    (InfoBar.warning if error else InfoBar.success)(title or win.t("title"), text, duration=8000 if error else 5000,
                                                    parent=win)
