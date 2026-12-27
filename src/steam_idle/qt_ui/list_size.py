"""Lists of one size in every mode, and never a row cut in half (v3.0.5).

A :class:`Room` takes the place a table had in its page. It gives the table exactly the height of whole rows,
so a list always begins and ends with a complete one. :class:`ListSizes` knows how much each page needs for
everything around its list and gives all of them the height that the fullest page has left.

Analogy: books of different thickness on one shelf. The board is set once, for the tallest one.
"""
from __future__ import annotations

from typing import Any, Callable, Optional

from PySide6.QtCore import QEvent, QObject, QSize, QTimer, Signal
from PySide6.QtWidgets import QSizePolicy, QWidget

from ..config import Settings
from .common import LIST_ZOOM, clamp, list_row, list_zoom

MODES = ("playtime", "achievements", "free")
SCOPES = ("modes", "all")
SIZES_KEPT = 6              # window sizes remembered per page
MOST_ROWS = 200


class Room(QWidget):
    """Holds one widget at its top edge. What the widget does not need stays empty below it."""
    resized = Signal()

    def __init__(self, parent: QWidget, child: QWidget, table: Optional[Any] = None) -> None:
        """``table``: the child is a table and ends with a whole row."""
        super().__init__(parent)
        self.child, self.table = child, table
        self.limit: Optional[Callable[[], int]] = None      # greatest height, asked on every placing
        self.whole = True
        child.setParent(self)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        if table is not None:
            table.room = self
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
            if self.limit is not None:
                height = min(height, self.limit())
            if self.table is not None and self.whole:
                rows = (height - self.frame()) // self.row()
                if rows > 0:
                    height = self.frame() + rows * self.row()
            self.child.setGeometry(0, 0, self.width(), max(0, height))
            if self.table is None or not self._cut():
                break

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.resized.emit()         # a page that got its size while it was hidden

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.place()
        self.resized.emit()


def look(s: Settings, table: Any) -> None:
    """The rows of this table have a new height, or the settings have changed."""
    room = getattr(table, "room", None)
    if room is not None:
        room.whole = bool(s.qt_zoom_snap)
        room.place()


class Place:
    """One list of one page. ``key`` names the page, for the overview the mode it shows."""

    def __init__(self, key: Callable[[], str], page: QWidget, room: Room, table: Any) -> None:
        self.key, self.page, self.room, self.table = key, page, room, table


class ListSizes(QObject):
    def __init__(self, win: Any) -> None:
        super().__init__(win)
        self.win = win
        self.places: list[Place] = []
        self._soon = QTimer(self, singleShot=True, interval=0)
        self._soon.timeout.connect(self.measure)

    def add(self, key: Callable[[], str] | str, page: QWidget, room: Room, table: Any) -> None:
        place = Place(key if callable(key) else lambda: key, page, room, table)
        room.limit = lambda: self.limit(place)
        room.resized.connect(self._soon.start)
        self.places.append(place)

    def later(self) -> None:
        self._soon.start()

    # -- what each page needs besides its list ----------------------------------------------------
    def _together(self, key: str) -> bool:
        s = self.win.settings
        return bool(s.qt_list_same) and (key in MODES or s.qt_list_where == "all")

    @staticmethod
    def _nearest(seen: Any, page: QWidget) -> int:
        """Of the sizes this page was seen in, the one most like today's."""
        best = min((entry for entry in seen if isinstance(entry, list) and len(entry) == 3),
                   key=lambda e: abs(e[0] - page.width()) + abs(e[1] - page.height()), default=None)
        return int(best[2]) if best else 0

    def measure(self) -> None:
        """Remember it for the page in view, then give every list its height."""
        seen = self.win.settings.qt_list_seen
        for place in self.places:
            page, room = place.page, place.room
            if not room.isVisible() or page.height() <= 0:
                continue
            around = page.height() - room.height()
            known = seen.get(place.key())
            known = [e for e in known if isinstance(e, list) and len(e) == 3] if isinstance(known, list) else []
            size = [page.width() // 40 * 40, page.height() // 40 * 40]
            if [*size, around] in known:
                continue
            known = [e for e in known if e[:2] != size][-(SIZES_KEPT - 1):]
            self.win.set_option("qt_list_seen", {**seen, place.key(): [*known, [*size, around]]})
            seen = self.win.settings.qt_list_seen
        self.apply()

    def apply(self) -> None:
        for place in self.places:
            place.room.place()

    def limit(self, place: Place) -> int:
        s, page = self.win.settings, place.page
        height, key = place.room.height(), place.key()
        if self._together(key):
            around = max((self._nearest(entries, page) for other, entries in s.qt_list_seen.items()
                          if self._together(other) and isinstance(entries, list)), default=0)
            least = place.table.room.frame() + place.table.room.row()       # never less than one row
            height = min(height, max(least, page.height() - around))
            most = clamp(s.qt_list_rows, 0, MOST_ROWS, 0)
            if most:
                height = min(height, place.table.room.frame() + most * place.table.room.row())
        return height

    # -- zoom steps that fit ------------------------------------------------------------------------
    def in_view(self) -> Optional[Place]:
        return next((p for p in self.places if p.room.isVisible()), self.places[0] if self.places else None)

    def next_zoom(self, step: int) -> Optional[int]:
        """The zoom that shows ``step`` steps fewer (larger rows) or more rows, filling the list as far as it goes.
        None: there is no list to go by."""
        s, place = self.win.settings, self.in_view()
        if place is None or place.room.height() <= 0:
            return None
        now, room = list_zoom(s), place.table.room
        most, s_rows = min(place.room.height(), self._height(place)), clamp(s.qt_zoom_rows, 1, 5, 1)
        frame = room.frame()

        def rows(zoom: int) -> int:
            return max(1, (most - frame) // list_row(s, zoom))

        low, high, _usual = LIST_ZOOM
        if step > 0:
            goal = max(1, rows(now) - s_rows)
            fits = [z for z in range(now + 1, high + 1) if rows(z) >= goal and list_row(s, z) > list_row(s, now)]
            return max(fits, default=high)
        goal = rows(now) + s_rows
        fits = [z for z in range(low, now) if rows(z) >= goal]
        return max(fits, default=low)

    def _height(self, place: Place) -> int:
        """Height of the list without the number of rows somebody chose."""
        s, chosen = self.win.settings, self.win.settings.qt_list_rows
        s.qt_list_rows = 0
        try:
            return self.limit(place)
        finally:
            s.qt_list_rows = chosen
