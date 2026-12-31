"""Lists that fill their page in every window, and never a row cut in half (v3.0.5, always full since v3.7.6).

A :class:`Room` takes the place a table has in its page. Its frame always goes to the edges of that place. The
table inside gets exactly the height of whole rows, so what is left over is a narrow strip within the frame.
The zoom changes the rows, never the frame. :class:`ListSizes` finds the zoom steps that leave hardly any strip.

Analogy: a picture frame screwed to the wall. The zoom swaps the picture in it, the frame stays where it is.
"""
from __future__ import annotations

import contextlib
import io
from typing import Any, Optional

from PySide6.QtCore import QEvent, QObject, QRectF, QSize, QTimer
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QSizePolicy, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import isDarkTheme, setCustomStyleSheet

from ..config import Settings
from .common import LIST_ZOOM, clamp, list_row, list_zoom

RADIUS = 8                  # corners of the frame
OWN_FRAME = f"QTableView[isBorderVisible=true] {{ border-color: transparent; border-radius: {RADIUS}px }}"


class Room(QWidget):
    """Holds one widget and fills all the place it is given. Around a table it draws the frame."""

    def __init__(self, parent: QWidget, child: QWidget, table: Optional[Any] = None) -> None:
        """``table``: the child is a table and ends with a whole row."""
        super().__init__(parent)
        self.child, self.table = child, table
        self.whole = True
        child.setParent(self)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        if table is not None:
            table.room = self
            setCustomStyleSheet(table, OWN_FRAME, OWN_FRAME)        # its own frame would end with the last whole row
            self._again = QTimer(self, singleShot=True, interval=0)     # the header has another height now
            self._again.timeout.connect(self.place)
            table.viewport().installEventFilter(self)

    def sizeHint(self) -> QSize:  # noqa: N802
        return self.child.sizeHint().expandedTo(self.child.minimumSize())

    def minimumSizeHint(self) -> QSize:  # noqa: N802
        return self.child.minimumSizeHint().expandedTo(self.child.minimumSize())

    def eventFilter(self, _view, e) -> bool:  # noqa: N802
        if e.type() == QEvent.Type.Resize and self._cut():
            self._again.start()
        return False

    def _cut(self) -> bool:
        return self.whole and self.table.viewport().height() % self.row() != 0

    def row(self) -> int:
        return max(1, self.table.verticalHeader().defaultSectionSize())

    def frame(self) -> int:
        """Header and border of the table."""
        return max(0, self.table.height() - self.table.viewport().height())

    def place(self) -> None:
        for _again in range(2):             # a new height can bring or take a scroll bar at the bottom
            height = self.height()
            if self.table is not None and self.whole:
                rows = (height - self.frame()) // self.row()
                if rows > 0:
                    height = self.frame() + rows * self.row()
            self.child.setGeometry(0, 0, self.width(), max(0, height))
            if self.table is None or not self._cut():
                break

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.place()

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self.table is None:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QColor(255, 255, 255, 21) if isDarkTheme() else QColor(0, 0, 0, 15))     # as QFluentWidgets has it
        painter.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5), RADIUS, RADIUS)
        painter.end()


def look(s: Settings, table: Any) -> None:
    """The rows of this table have a new height, or the settings have changed."""
    room = getattr(table, "room", None)
    if room is not None:
        room.whole = bool(s.qt_zoom_snap)
        room.place()


class ListSizes(QObject):
    """The large lists of the pages, for the zoom."""

    def __init__(self, win: Any) -> None:
        super().__init__(win)
        self.win = win
        self.rooms: list[Room] = []

    def add(self, room: Room) -> None:
        """``room`` is the one around the table itself."""
        self.rooms.append(room)

    def in_view(self) -> Optional[Room]:
        return next((r for r in self.rooms if r.isVisible()), self.rooms[0] if self.rooms else None)

    def next_zoom(self, step: int) -> Optional[int]:
        """The zoom that shows ``step`` steps fewer (larger rows) or more rows, filling the list as far as it goes.
        None: there is no list to go by."""
        s, room = self.win.settings, self.in_view()
        if room is None or room.height() <= 0:
            return None
        now, s_rows, space = list_zoom(s), clamp(s.qt_zoom_rows, 1, 5, 1), room.height() - room.frame()

        def rows(zoom: int) -> int:
            return max(1, space // list_row(s, zoom))

        low, high, _usual = LIST_ZOOM
        if step > 0:
            goal = max(1, rows(now) - s_rows)
            fits = [z for z in range(now + 1, high + 1) if rows(z) >= goal and list_row(s, z) > list_row(s, now)]
            return max(fits, default=high)
        goal = rows(now) + s_rows
        fits = [z for z in range(low, now) if rows(z) >= goal]
        return max(fits, default=low)
