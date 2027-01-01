"""Full screen with a way out that can be seen (v3.7.7).

Analogy: F11 used to lead into a room whose door has no handle on the inside. The system's own maximize button and a double
click only went back and forth between full screen and maximized, and a window pulled away kept the size of the whole monitor.
Now the door has a handle (the button in the title bar), and everything one tries by instinct opens it as well.
"""
from __future__ import annotations

import sys
import time
from typing import Optional

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, Qt, QTimer
from PySide6.QtGui import QCursor, QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication
from shiboken6 import isValid

from ..debug_log import dlog_info

FULL, ZOOMED, SMALL = Qt.WindowState.WindowFullScreen, Qt.WindowState.WindowMaximized, Qt.WindowState.WindowMinimized

QUICK = 1.0         # seconds: in again this soon after leaving, the window may not have its old size back yet
SYSTEM_MS = 200


def state_name(state: Qt.WindowState) -> str:
    names = [name for flag, name in ((SMALL, "minimized"), (FULL, "full screen"), (ZOOMED, "maximized")) if state & flag]
    return " + ".join(names) or "normal"


def normal_rect(win) -> QRect:
    """Where the window stands as a normal one. Of a maximized window Qt takes away a frame that this window does not have:
    it would come back 16 pixels smaller each time."""
    rect = win.normalGeometry()
    if not rect.isValid() or rect.isEmpty():
        return win.geometry()
    if sys.platform == "win32" and win.isMaximized():
        import win32gui
        left, top, right, bottom = win32gui.GetWindowPlacement(int(win.winId()))[4]
        ratio = win.devicePixelRatioF()
        wide, high = round((right - left) / ratio) - rect.width(), round((bottom - top) / ratio) - rect.height()
        if 0 <= wide <= 40 and 0 <= high <= 40:
            rect.adjust(-(wide // 2), -(high // 2), wide - wide // 2, high - high // 2)
    return rect


class FullScreen(QObject):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.zoomed = False                     # how it stood before
        self.rect: Optional[QRect] = None       # its place as a normal window
        self._last = state_name(win.windowState())
        self._press: Optional[QPoint] = None
        self._bar: Optional[QObject] = None
        self.reach = None                       # knows when monitors come and go (in_reach.py)
        self._left = 0.0                        # when full screen was left last
        self._f11 = QShortcut(QKeySequence(Qt.Key.Key_F11), win, lambda: self.toggle("F11"))
        self._f11.setAutoRepeat(False)          # a key held down went in and out 31 times a second (v3.9.4)
        self._esc = QShortcut(QKeySequence(Qt.Key.Key_Escape), win, lambda: self.leave("Esc"))
        self._esc.setEnabled(False)
        self._esc.setAutoRepeat(False)
        win.installEventFilter(self)
        self.watch_bar()

    def watch_bar(self) -> None:
        """The button and the double click of the title bar would only swap full screen for maximized and back."""
        self._bar = self.win.titleBar
        self._bar.installEventFilter(self)
        self._bar.maxBtn.installEventFilter(self)

    # -- in and out ----------------------------------------------------------------------
    def toggle(self, by: str) -> None:
        self.leave(by) if self.win.isFullScreen() else self.enter(by)

    def remember(self, rect: QRect, zoomed: bool) -> None:
        self.rect, self.zoomed = QRect(rect), zoomed

    def enter(self, by: str) -> None:
        win = self.win
        if self.rect is None or time.monotonic() - self._left > QUICK:
            self.remember(normal_rect(win), win.isMaximized())
        dlog_info("window", f"full screen on, by {by}")
        win.showFullScreen()

    def leave(self, by: str, zoomed: Optional[bool] = None) -> None:
        """Back to how it stood before. ``zoomed``: choose that instead."""
        win = self.win
        if not win.isFullScreen():
            return
        dlog_info("window", f"full screen off, by {by}")
        self._left = time.monotonic()
        win.showNormal()
        if self.rect is not None:
            from .in_reach import fitted, monitors
            low = win.minimumSize()
            win.setGeometry(fitted(self.rect, monitors(), (low.width(), low.height())))
        if self.zoomed if zoomed is None else zoomed:
            win.showMaximized()

    def pull_out(self, at: QPoint) -> None:
        """Held by the title bar and pulled: a normal window again, hanging on the mouse."""
        from qframelesswindow.utils import startSystemMove
        win, old = self.win, self.win.geometry()
        share = (at.x() - old.x()) / max(1, old.width())
        down = min(max(4, at.y() - old.y()), win.titleBar.height() - 4)
        self.leave("pulling the title bar", zoomed=False)
        win.move(at.x() - round(win.width() * share), at.y() - down)
        startSystemMove(win, at)

    # -- watching ------------------------------------------------------------------------
    def eventFilter(self, obj: QObject, e: QEvent) -> bool:  # noqa: N802
        win, kind = getattr(self, "win", None), e.type()
        if win is None or not isValid(win):
            return False        # asked once more while everything is being torn down; an error here would feed the next one
        if obj is win:
            if kind == QEvent.Type.WindowStateChange:
                self._changed()
        elif win.isFullScreen():
            if obj is self._bar:
                return self._on_bar(kind, e)
            if kind == QEvent.Type.MouseButtonRelease and e.button() == Qt.MouseButton.LeftButton:
                QTimer.singleShot(0, self, lambda: self.leave("the maximize button"))
                obj.setDown(False)
                return True
        return False

    def _on_bar(self, kind: QEvent.Type, e: QEvent) -> bool:
        if kind == QEvent.Type.MouseButtonDblClick and e.button() == Qt.MouseButton.LeftButton:
            self._press = None
            QTimer.singleShot(0, self, lambda: self.leave("a double click"))
            return True
        if kind == QEvent.Type.MouseButtonPress and e.button() == Qt.MouseButton.LeftButton:
            self._press = e.globalPosition().toPoint()
            return True         # Linux and macOS would start to move the whole screen right away
        if kind == QEvent.Type.MouseButtonRelease:
            self._press = None
        if kind == QEvent.Type.MouseMove:
            far = self._press is not None and e.buttons() & Qt.MouseButton.LeftButton and \
                (e.globalPosition().toPoint() - self._press).manhattanLength() >= QApplication.startDragDistance()
            if far:
                self._press = None
                QTimer.singleShot(0, self, lambda: self.pull_out(QCursor.pos()))
            return True
        return False

    def _changed(self) -> None:
        win = self.win
        state, full = win.windowState(), win.isFullScreen()
        name = state_name(state)
        if name != self._last:
            screen = win.screen()
            dlog_info("window", f"{self._last} -> {name}" + (f" on {screen.name()}" if screen is not None else ""))
            self._last = name
        self._esc.setEnabled(full)
        if full and state & ZOOMED and not state & SMALL:
            # the system maximized a full screen window (Win + Up): that is meant as a way out
            QTimer.singleShot(SYSTEM_MS, self, self._by_system)
        QTimer.singleShot(0, self, self._show)

    def _by_system(self) -> None:
        """Both at once also happens to a window whose monitor was just switched off. Then in_reach.py puts it back."""
        state = self.win.windowState()
        if state & FULL and state & ZOOMED and not (self.reach is not None and self.reach.busy):
            self.leave("the system", zoomed=True)

    def _show(self) -> None:
        """After the title bar has heard of it as well: it only knows maximized or not."""
        full = self.win.isFullScreen()
        self.win.titleBar.maxBtn.setMaxState(full or self.win.isMaximized())
        boxes = getattr(self.win, "title_buttons", None)
        if boxes is not None:
            boxes.sync()
