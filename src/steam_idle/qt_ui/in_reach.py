"""The window stays within reach when monitors come and go (v3.9.4).

Analogy: a tablecloth trick. When a monitor is switched off, Windows pulls the cloth away and throws the window around: it was seen
as full screen and maximized at once, and then as a normal window whose title bar hung 53 pixels above the edge of the screen,
where nobody can take hold of it. This class remembers how the table was laid, waits until the cloth lies still again, and puts
everything back in its place.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from typing import Optional

from PySide6.QtCore import QEvent, QObject, QRect, Qt, QTimer
from PySide6.QtGui import QGuiApplication
from shiboken6 import isValid

from .. import window_memory as memory
from ..debug_log import dlog_info

FULL, ZOOMED, SMALL = Qt.WindowState.WindowFullScreen, Qt.WindowState.WindowMaximized, Qt.WindowState.WindowMinimized
SETTLE_MS = 3000        # the jumping went on for four seconds after the monitors were gone, with pauses of two
STEADY_MS = 2000        # only what stood still this long counts as the place the user chose
BACK_MS = 400           # after coming back from the taskbar or the tray
SLACK = 12              # a maximized window may reach this far over the edge


def monitors() -> list[memory.Monitor]:
    primary = QGuiApplication.primaryScreen()
    out = []
    for screen in QGuiApplication.screens():
        g, w = screen.geometry(), screen.availableGeometry()
        out.append(memory.Monitor(g.x(), g.y(), g.width(), g.height(), (w.x(), w.y(), w.width(), w.height()),
                                  screen is primary, screen.name()))
    return out


def fitted(rect: QRect, mons: list[memory.Monitor], low: tuple[int, int], name: str = "", old: Optional[list] = None) -> QRect:
    """``rect``, moved and shrunk so that it lies on a monitor that exists, with its title bar."""
    saved = memory.WindowState(*rect.getRect(), "normal", name, old or [])
    return QRect(*memory.restore_rect(saved, mons, *low)[0])


def true_rect(win) -> QRect:
    """Where the window really is. After monitors were switched, what Qt believes and what Windows shows can differ."""
    if sys.platform != "win32":
        return win.geometry()
    import win32gui
    left, top, right, bottom = win32gui.GetWindowRect(int(win.winId()))
    for screen in QGuiApplication.screens():        # Qt: the corner of a monitor counts in real pixels, the way from there in scaled ones
        g, ratio = screen.geometry(), screen.devicePixelRatio()
        if g.x() <= (left + right) / 2 < g.x() + g.width() * ratio and g.y() <= (top + bottom) / 2 < g.y() + g.height() * ratio:
            return QRect(round(g.x() + (left - g.x()) / ratio), round(g.y() + (top - g.y()) / ratio),
                         round((right - left) / ratio), round((bottom - top) / ratio))
    return win.geometry()


@dataclass
class Place:
    """How the window stood: its state, its place as a normal window, and the monitor."""
    state: str
    rect: QRect
    monitor: str
    monitor_rect: list


class InReach(QObject):
    def __init__(self, win, full) -> None:
        super().__init__(win)
        self.win, self.full = win, full
        self.steady: Optional[Place] = None     # the last place that stood still
        self.home: Optional[Place] = None       # where it belongs as soon as its monitor is back
        self._parked: Optional[Place] = None    # where it waits until then
        self.busy = False                       # monitors are coming or going right now
        self._late = False                      # the window was not to be seen when they had settled
        self._settle = QTimer(self, interval=SETTLE_MS, singleShot=True)
        self._settle.timeout.connect(self.settled)
        self._still = QTimer(self, interval=STEADY_MS, singleShot=True)
        self._still.timeout.connect(self.note)
        app = QGuiApplication.instance()
        app.screenAdded.connect(self._added)
        app.screenRemoved.connect(lambda screen: self.stir(f"monitor gone: {screen.name()}"))
        app.primaryScreenChanged.connect(lambda _screen: self.stir("another main monitor"))
        for screen in QGuiApplication.screens():
            self._watch(screen)
        win.installEventFilter(self)

    def _added(self, screen) -> None:
        self._watch(screen)
        self.stir(f"new monitor: {screen.name()}")

    def _watch(self, screen) -> None:
        # not availableGeometryChanged: the taskbar alone moves nothing out of reach
        screen.geometryChanged.connect(lambda rect: self.stir(f"monitor is now {rect.width()}x{rect.height()} at {rect.x()},{rect.y()}"))

    # -- what is ------------------------------------------------------------------------------------------------
    def _alive(self) -> bool:
        win = getattr(self, "win", None)
        return win is not None and isValid(win)

    def _seen(self) -> bool:
        return self.win.isVisible() and not self.win.windowState() & SMALL

    def now(self) -> Place:
        from .full_screen import normal_rect
        win = self.win
        state = "fullscreen" if win.isFullScreen() else "zoomed" if win.isMaximized() else "normal"
        rect = self.full.rect if state == "fullscreen" and self.full.rect is not None else normal_rect(win)
        mon = memory.monitor_of(*true_rect(win).getRect(), monitors())
        return Place(state, QRect(rect), mon.name if mon else "", [mon.x, mon.y, mon.w, mon.h] if mon else [])

    def lies_well(self, state: str) -> bool:
        """Does the window fill its monitor as it should, or can its title bar be taken hold of?"""
        win, rect, mons = self.win, true_rect(self.win), monitors()
        mon = memory.monitor_of(*rect.getRect(), mons)
        if mon is None:
            return False
        if state == "normal":
            return memory._title_visible(rect.x(), rect.y(), rect.width(), mons)
        if sys.platform == "win32" and state == "zoomed":
            import win32gui
            from win32con import SW_SHOWMAXIMIZED
            if win32gui.GetWindowPlacement(int(win.winId()))[1] != SW_SHOWMAXIMIZED:
                return False
        x, y, w, h = mon.work if state == "zoomed" else (mon.x, mon.y, mon.w, mon.h)
        want = QRect(x, y, w, h)
        return want.adjusted(-SLACK, -SLACK, SLACK, SLACK).contains(rect) and rect.adjusted(-SLACK, -SLACK, SLACK, SLACK).contains(want)

    # -- what happens -------------------------------------------------------------------------------------------
    def eventFilter(self, obj: QObject, e: QEvent) -> bool:  # noqa: N802
        if not self._alive() or obj is not self.win:
            return False
        kind = e.type()
        if kind in (QEvent.Type.WindowStateChange, QEvent.Type.Show) and self._late and self._seen():
            self._settle.start(BACK_MS)
        elif kind in (QEvent.Type.Move, QEvent.Type.Resize, QEvent.Type.WindowStateChange, QEvent.Type.Show):
            (self._settle if self.busy else self._still).start()
        return False

    def stir(self, what: str) -> None:
        """The monitors change. Whatever happens to the window from now on is not what the user wanted."""
        if not self._alive():
            return
        dlog_info("window", what)
        self._still.stop()
        if not self.busy:
            self.busy = True
            self.home = self.home or self.steady
            self._parked = None
        self._settle.start(SETTLE_MS)

    def settled(self) -> None:
        if not self._alive():
            return
        self._late = not self._seen()
        if self._late:
            self.busy = False
            return                              # once it is to be seen again
        home, self._late = self.home, False
        if home is not None:
            there = any(m.name == home.monitor for m in monitors())
            self.put(home, home.state)
            if there:
                self.home = None
        elif not self.lies_well(self.now().state):
            self.put(self.now(), self.now().state)
        self.busy = False
        self._still.start()

    def note(self) -> None:
        """The window has been standing still for a while: this is its place now."""
        if not self._alive() or self.busy or self._late or not self._seen():
            return
        if QGuiApplication.mouseButtons() != Qt.MouseButton.NoButton:
            self._still.start()                 # still held by the mouse
            return
        now = self.now()
        if not self.lies_well(now.state):
            self.put(now, now.state)
            now = self.now()
        if self.home is not None:               # its monitor is missing
            if self._parked is None:
                self._parked = now
            elif now != self._parked:           # the user has chosen another place meanwhile
                self.home = self._parked = None
        self.steady = now

    def put(self, place: Place, state: str) -> None:
        """Back to ``place``, or as close to it as today's monitors allow."""
        win, mons = self.win, monitors()
        if not mons:
            return
        low = win.minimumSize()
        rect = fitted(place.rect, mons, (low.width(), low.height()), place.monitor, place.monitor_rect)
        target = memory.monitor_of(*rect.getRect(), mons)
        mon = memory.monitor_of(*true_rect(win).getRect(), mons)
        self.full.remember(rect, self.full.zoomed)
        if self.now().state == state and mon is target and self.lies_well(state) and (state != "normal" or win.geometry() == rect):
            return
        dlog_info("window", f"put back: {state} at {rect.x()},{rect.y()} {rect.width()}x{rect.height()} on {target.name if target else '?'}")
        if win.windowState() & (FULL | ZOOMED):
            win.showNormal()
        win.setGeometry(rect)
        if sys.platform == "win32" and true_rect(win) != rect:
            self._force(rect)
        if state != "normal":
            win.showFullScreen() if state == "fullscreen" else win.showMaximized()

    def _force(self, rect: QRect) -> None:
        """Qt does nothing when it believes that the window is there already."""
        import win32con
        import win32gui
        screen = QGuiApplication.screenAt(rect.center()) or self.win.screen()
        g, ratio = screen.geometry(), screen.devicePixelRatio()
        win32gui.SetWindowPos(int(self.win.winId()), None, round(g.x() + (rect.x() - g.x()) * ratio), round(g.y() + (rect.y() - g.y()) * ratio),
                              round(rect.width() * ratio), round(rect.height() * ratio), win32con.SWP_NOZORDER | win32con.SWP_NOACTIVATE)
