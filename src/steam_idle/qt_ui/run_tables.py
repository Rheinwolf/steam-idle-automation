"""The library table of the overview, and the second one below it (v3.0.3).

With "free games first" or "paid games first" both kinds have a table of their own, one above the other.
The upper one stays the table the overview always had. The lower one is only made when it is needed and
follows the upper one: same columns, widths, sorting and sideways position. It has no header of its own,
so there is one place to sort and to search, and it counts for both.
"""
from __future__ import annotations

import contextlib
import io
from typing import Callable

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QHeaderView, QSplitter, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import StrongBodyLabel, TableView

from .fast_table import FastTable
from .list_pictures import VisibleRows
from .list_size import Room
from .models import COL_NAME, COL_PROGRESS, LibraryModel
from .tables import ListDelegate

LEAST_HEIGHT = 90           # neither table can be pushed together further than this
LOW, HIGH = 15, 85          # percent of the height for the upper table


def make_table(parent: QWidget, model: LibraryModel, pictures, scrolling: Callable[[], bool]) -> tuple[FastTable, VisibleRows]:
    """A table of the library that shows ``model``, without widths and sorting."""
    table = FastTable(parent)
    table.delegate = ListDelegate(table, COL_PROGRESS)
    table.delegate.picture_column = COL_NAME
    table.delegate.pictures = model.pictures = pictures
    table.setItemDelegate(table.delegate)
    table.setModel(model)
    table.setBorderVisible(True)
    table.setBorderRadius(8)
    table.setWordWrap(False)
    table.verticalHeader().hide()
    table.setEditTriggers(TableView.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(TableView.SelectionBehavior.SelectRows)
    table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
    rows = model.rows
    visible = VisibleRows(table, pictures, lambda i: rows()[i].appid if i < len(rows()) else None, scrolling)
    table.delegate.no_picture = visible.painted_without
    return table, visible


class Follow(QObject):
    """Keeps the lower table like the upper one."""

    def __init__(self, upper: FastTable, lower: FastTable) -> None:
        super().__init__(lower)
        self.upper, self.lower = upper, lower
        head, own = upper.horizontalHeader(), lower.horizontalHeader()
        own.setMinimumSectionSize(1)
        own.setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        own.hide()
        self._later = QTimer(self, singleShot=True, interval=0)     # one time for all columns
        self._later.timeout.connect(self.columns)
        for signal in (head.sectionResized, head.geometriesChanged):
            signal.connect(lambda *_a: self._later.start())
        head.sortIndicatorChanged.connect(lambda *_a: self.sort())
        bars = upper.horizontalScrollBar(), lower.horizontalScrollBar()
        bars[0].valueChanged.connect(bars[1].setValue)
        bars[1].valueChanged.connect(bars[0].setValue)

    def columns(self) -> None:
        head, own = self.upper.horizontalHeader(), self.lower.horizontalHeader()
        for c in range(head.count()):
            hidden = head.isSectionHidden(c)
            if own.isSectionHidden(c) != hidden:
                self.lower.setColumnHidden(c, hidden)
            if not hidden and own.sectionSize(c) != head.sectionSize(c):
                own.resizeSection(c, head.sectionSize(c))

    def sort(self) -> None:
        """The upper table has sorted (or not, for a counter column): do the same."""
        a, b = self.upper.model(), self.lower.model()
        if (a.sort_column, a.sort_reverse) != (b.sort_column, b.sort_reverse):
            b.sort(a.sort_column, Qt.SortOrder.DescendingOrder if a.sort_reverse else Qt.SortOrder.AscendingOrder)


class LowerTable(QWidget):
    """Heading and table for the games that run afterwards."""

    def __init__(self, parent: QWidget, upper: FastTable, tr: Callable[..., str], pictures, scrolling) -> None:
        super().__init__(parent)
        box = QVBoxLayout(self)
        box.setContentsMargins(0, 6, 0, 0)
        box.setSpacing(6)
        self.head = StrongBodyLabel("", self)
        box.addWidget(self.head)
        self.model = LibraryModel(tr, self)
        self.table, self.visible_rows = make_table(self, self.model, pictures, scrolling)
        box.addWidget(Room(self, self.table, self.table), 1)
        self.setMinimumHeight(LEAST_HEIGHT + 24)
        self.follow = Follow(upper, self.table)


class TableStack(QSplitter):
    """The place of the tables in the page. Whoever drags the edge between them keeps that share."""
    moved = Signal(int)         # percent for the upper table

    def __init__(self, parent: QWidget, table: FastTable, percent: int) -> None:
        super().__init__(Qt.Orientation.Vertical, parent)
        self.setChildrenCollapsible(False)
        self.setHandleWidth(8)
        self.percent = max(LOW, min(HIGH, percent))
        self.addWidget(Room(self, table, table))
        self._save = QTimer(self, singleShot=True, interval=400)
        self._save.timeout.connect(lambda: self.moved.emit(self.percent))
        self.splitterMoved.connect(self._dragged)

    def _dragged(self, *_a) -> None:
        upper, lower = self.sizes()[:2]
        if upper + lower > 0:
            self.percent = max(LOW, min(HIGH, round(100 * upper / (upper + lower))))
            self._save.start()

    def share(self) -> None:
        if self.count() > 1:
            self.setSizes([self.percent * 10, (100 - self.percent) * 10])

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.share()
