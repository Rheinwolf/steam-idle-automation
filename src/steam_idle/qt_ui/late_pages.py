"""Pages that are made when somebody needs them (v4.9.5).

The window used to build all nine pages before it showed the first one: more than half of the time until it
appeared. Now it opens with the overview, and an empty :class:`Slot` keeps the place of every other page.
:class:`LatePages` swaps it for the real page, either because somebody opens it, or one after the other in a quiet
moment afterwards.
"""
from __future__ import annotations

import time
from typing import Any, Callable, Iterator, Optional

from PySide6.QtCore import QEvent, QObject, QTimer
from PySide6.QtGui import QCursor, QGuiApplication
from PySide6.QtWidgets import QStackedWidget, QWidget

from ..debug_log import dlog_debug
from ..start_order import PAGES_NEEDED

LOOK_EVERY_MS = 250         # is this a quiet moment?
PATIENCE_S = 60.0           # somebody who never lets go of the mouse gets the pages in the end as well
BUSY = {QEvent.Type.Wheel, QEvent.Type.KeyPress, QEvent.Type.MouseButtonPress, QEvent.Type.TouchUpdate}


class Slot(QWidget):
    """Stands in the stack of pages until the page itself is there; it has the same name."""

    def __init__(self, name: str, parent: QWidget) -> None:
        super().__init__(parent)
        self.name = name
        self.setObjectName(name)


class LatePages(QObject):
    def __init__(self, win: QWidget, makers: dict[str, Callable[[], QWidget]], always: tuple[str, ...] = ()) -> None:
        """``always``: pages that also work while nobody looks, they are made in the end whatever the user chose."""
        super().__init__(win)
        self.win, self.makers, self.always = win, makers, always
        self.slots: dict[str, Slot] = {}
        self._pages: dict[str, QWidget] = {}
        self._making: list[str] = []
        self._where = QCursor.pos()
        self._still_since = self._waiting_since = 0.0
        self._handle = None
        self._timer = QTimer(self, interval=LOOK_EVERY_MS)
        self._timer.timeout.connect(self._look)

    # -- pages ---------------------------------------------------------------------------------
    def made(self, name: str) -> Optional[QWidget]:
        """The page if it is there already; asking does not make it."""
        return self._pages.get(name)

    def all_made(self) -> Iterator[QWidget]:
        return iter(list(self._pages.values()))

    def slot(self, name: str) -> QWidget:
        """What belongs into the stack right now."""
        if name in self._pages:
            return self._pages[name]
        if name not in self.slots:
            self.slots[name] = Slot(name, self.win)
        return self.slots[name]

    def get(self, name: str) -> Any:
        page = self._pages.get(name)
        if page is not None:
            return page
        if name in self._making:        # a page that asks for itself while it is being made
            raise RuntimeError(f"page {name} is not finished yet")
        began = time.perf_counter()
        self._making.append(name)
        try:
            page = self.makers[name]()
        finally:
            self._making.remove(name)
        self._pages[name] = page
        self._put_in(name, page)
        dlog_debug("start", f"page {name}: {(time.perf_counter() - began) * 1000:.0f} ms")
        return page

    def _put_in(self, name: str, page: QWidget) -> None:
        slot = self.slots.pop(name, None)
        if slot is None:
            return
        view = self.win.stackedWidget.view
        at = view.indexOf(slot)
        if at >= 0:
            shown = view.currentIndex() == at
            page.setProperty("isStackedTransparent", slot.property("isStackedTransparent"))
            # QFluentWidgets only knows "at the end"; its list for the animations has to match the stack
            quiet = view.blockSignals(True)
            QStackedWidget.insertWidget(view, at, page)
            view.aniInfos[at].widget = page
            QStackedWidget.removeWidget(view, slot)
            if shown:
                QStackedWidget.setCurrentIndex(view, at)
            view.blockSignals(quiet)
        slot.setObjectName("")      # it lives until the next turn of the loop, and names lead to pages
        slot.deleteLater()

    # -- the quiet moments afterwards ----------------------------------------------------------
    def missing(self) -> list[str]:
        mode = self.win.settings.start_pages
        return [n for n in self.makers if n not in self._pages and (mode != PAGES_NEEDED or n in self.always)]

    def make_all(self) -> None:
        for name in self.missing():
            self.get(name)

    def begin(self) -> None:
        """The window is on the screen."""
        if self.missing():
            self._still_since = self._waiting_since = time.monotonic()
            self._handle = self.win.windowHandle()      # gets every key and wheel turn, but no other events
            if self._handle is not None:
                self._handle.installEventFilter(self)
            self._timer.start()

    def eventFilter(self, _watched, event) -> bool:  # noqa: N802 (name of Qt)
        if event.type() in BUSY:
            self._still_since = time.monotonic()
        return False

    def _look(self) -> None:
        now, where = time.monotonic(), QCursor.pos()
        if where != self._where or QGuiApplication.mouseButtons() or self.win._scrolling():
            self._where, self._still_since = where, now
        rest = self.win.settings.start_pages_seconds
        if now - self._still_since < rest and now - self._waiting_since < PATIENCE_S + rest:
            return
        names = self.missing()
        if names:
            self.get(names[0])
        self._waiting_since = time.monotonic()
        if len(names) <= 1:
            self._timer.stop()
            if self._handle is not None:
                self._handle.removeEventFilter(self)
