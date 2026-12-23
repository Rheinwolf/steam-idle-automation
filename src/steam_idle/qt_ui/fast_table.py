"""A table that draws every row once and then only copies the finished picture (v4.1.5).

Qt asks the delegate for every visible cell again on every frame of a scroll: with 31 rows and six
columns that are thousands of calls between Python and C++ per frame. While the engine works in its own
thread each of them can also mean a wait for Python's lock, and that was the hanging. Here the rows are
drawn into a sheet about three screens high. A frame copies one piece of it and draws only rows that
have just come into view.

Analogy: a film strip behind a window. Scrolling pulls the strip along instead of painting every
picture again.

The sheet has the colour of the page behind the table: Qt draws text on a see-through picture a little
bolder and without ClearType. Only where the page itself is see-through (Mica) the sheet is so too.
And a widget draws the rows (:class:`_Hand`): a painter used on a picture directly never gives ClearType.

A row is drawn again when it could look different: other data, column widths, font, theme or size, or
when it is marked or under the mouse.
"""
from __future__ import annotations

import contextlib
import io
from typing import Callable, Optional

from PySide6.QtCore import QEvent, QItemSelectionModel, QModelIndex, QPoint, QRect, QSize, Qt
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap, QRegion
from PySide6.QtWidgets import QStyleOptionViewItem, QWidget

from .click_away import ClickAway
from .scrolling import is_moving

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import TableView, isDarkTheme, themeColor


class _Hand(QWidget):
    """Never shown; draws into the sheet, so that the text gets the same smoothing as in the window."""

    def __init__(self) -> None:
        super().__init__()
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
        self._job: Optional[Callable[[QPainter], None]] = None

    def draw(self, sheet: QPixmap, size: QSize, region: QRegion, job: Callable[[QPainter], None]) -> None:
        self.resize(size)
        self._job = job
        try:
            self.render(sheet, region.boundingRect().topLeft(), region, QWidget.RenderFlag(0))
        finally:
            self._job = None

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self._job is None:
            return
        painter = QPainter(self)
        try:
            self._job(painter)
        finally:
            painter.end()            # an error in one row must not leave the sheet locked for ever


class FastTable(TableView):
    row_cache = True
    _states: dict = {}                   # row -> how it looks on the sheet; made here because QFluentWidgets
    _sheet: Optional[QPixmap] = None     # already changes the style while the table is being made
    _first = 0                           # the row at the top of the sheet
    _look: tuple = ()
    _ground = QColor(0, 0, 0, 0)         # what lies behind the rows

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._states = {}
        self._hand = _Hand()
        self._cells: dict = {}               # row -> what stood in it when it was drawn
        self._doubt = False                  # the data changed: compare before anything is copied
        ClickAway(self)
        self._marks: list = []               # keys of the marked rows while the model is exchanged
        self._mark_now = None
        header = self.horizontalHeader()
        for signal in (header.sectionResized, header.sectionMoved, header.sectionCountChanged):
            signal.connect(self.forget_rows)

    def forget_rows(self, *_args) -> None:
        self._states.clear()

    def _data_changed(self, *_args) -> None:
        """While games run the numbers arrive every second, but only a few visible rows really differ."""
        self._doubt = True

    def _row_cells(self, model, row: int) -> tuple:
        role = getattr(self.delegate, "cell_role", None)
        return tuple(model.index(row, column).data(role) for column in range(model.columnCount())
                     if not self.isColumnHidden(column))

    def _compare(self, model, first: int, last: int) -> None:
        self._doubt = False
        if getattr(self.delegate, "cell_role", None) is None:
            self._states.clear()
            return
        self._states = {row: state for row, state in self._states.items()
                        if first <= row <= last and self._cells.get(row) == self._row_cells(model, row)}

    def setModel(self, model) -> None:  # noqa: N802
        super().setModel(model)
        self.forget_rows()
        if hasattr(model, "key"):
            model.modelAboutToBeReset.connect(self._note_marks)
            model.modelReset.connect(self._mark_again)
        if model is not None:
            for signal in (model.dataChanged, model.layoutChanged, model.modelReset, model.rowsInserted,
                           model.rowsRemoved, model.rowsMoved):
                signal.connect(self._data_changed)

    def _note_marks(self) -> None:
        """Fewer or more rows than before: Qt forgets what is marked, the classic window did not."""
        model, chosen = self.model(), self.selectionModel()
        rows, now = model.rows(), self.currentIndex().row()
        self._marks = [model.key(rows[ix.row()]) for ix in chosen.selectedRows()] if chosen is not None else []
        self._mark_now = model.key(rows[now]) if 0 <= now < len(rows) and self._marks else None

    def _mark_again(self) -> None:
        marks, self._marks = set(self._marks), []
        if not marks:
            return
        model, chosen, flag = self.model(), self.selectionModel(), QItemSelectionModel.SelectionFlag
        for i, row in enumerate(model.rows()):
            key = model.key(row)
            if key in marks:
                chosen.select(model.index(i, 0), flag.Select | flag.Rows)
                if key == self._mark_now:
                    chosen.setCurrentIndex(model.index(i, 0), flag.NoUpdate)
        self.updateSelectedRows()       # what the delegate paints

    def keyPressEvent(self, e) -> None:  # noqa: N802
        """Enter does what a double click does."""
        now: QModelIndex = self.currentIndex()
        if (e.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter) and not e.isAutoRepeat() and now.isValid()
                and self.selectionModel().isRowSelected(now.row(), QModelIndex())):
            self.doubleClicked.emit(now)
            return
        super().keyPressEvent(e)

    def changeEvent(self, e) -> None:  # noqa: N802
        if e.type() in (QEvent.Type.StyleChange, QEvent.Type.FontChange, QEvent.Type.PaletteChange,
                        QEvent.Type.LayoutDirectionChange):
            self.forget_rows()
        super().changeEvent(e)

    def ground(self) -> QColor:
        """The colour of the page behind the rows; see-through when it is not one solid colour."""
        view = self.viewport()
        spots = (QPoint(view.width() // 8, view.height() // 8), QPoint(view.width() * 7 // 8, view.height() * 7 // 8))
        behind, widget = [], view.parentWidget()
        while widget is not None:
            behind.append(widget)
            widget = None if widget.isWindow() else widget.parentWidget()
        spot = QImage(len(spots), 1, QImage.Format.Format_ARGB32_Premultiplied)
        spot.fill(Qt.GlobalColor.transparent)
        for widget in reversed(behind):
            for x, point in enumerate(spots):
                widget.render(spot, QPoint(x, 0), QRegion(QRect(view.mapTo(widget, point), QSize(1, 1))),
                              QWidget.RenderFlag(0))
        first, second = spot.pixelColor(0, 0), spot.pixelColor(1, 0)
        return first if first == second and first.alpha() == 255 else QColor(0, 0, 0, 0)

    def paintEvent(self, e) -> None:  # noqa: N802
        look_of, model = getattr(self.delegate, "row_look", None), self.model()
        height = self.verticalHeader().defaultSectionSize()
        if not self.row_cache or look_of is None or model is None or self.showGrid() or height < 1:
            super().paintEvent(e)
            return
        view, area = self.viewport(), e.rect()
        first, last, count = self.rowAt(area.top()), self.rowAt(area.bottom()), model.rowCount()
        if first < 0 or not count:
            return
        last = count - 1 if last < 0 else last
        width, ratio = view.width(), view.devicePixelRatioF()
        if not self._states or not is_moving(self.scrollDelagate):    # it cannot change during a glide
            self._ground = self.ground()
        look = (self._ground.rgba(), width, height, ratio, self.horizontalOffset(), isDarkTheme(), themeColor().rgba(),
                self.delegate.style_number, self.alternatingRowColors())
        room = view.height() // height + 2       # rows of one screen
        if look != self._look or self._sheet is None or self._sheet.height() < round(3 * room * height * ratio):
            self._look = look
            self._sheet = self._new_sheet(width, 3 * room * height, ratio)
            self._first = max(0, first - room)
            self._states.clear()
        elif not self._first <= first <= last < self._first + 3 * room:
            self._move_sheet(max(0, first - room), 3 * room, width, height, ratio)
        if self._doubt:
            self._compare(model, first, last)
        states, rows, top = self._states, model.rows(), self._first
        stale = [(row, state) for row in range(first, last + 1)
                 if states.get(row) != (state := look_of(rows[row], row))]
        if stale:
            region = QRegion()
            for row, _state in stale:
                region += QRect(0, (row - top) * height, width, height)

            def job(painter: QPainter) -> None:
                for row, state in stale:
                    self._draw(painter, model, row, (row - top) * height, width, height)
                    states[row] = state
                    self._cells[row] = self._row_cells(model, row)
            self._hand.draw(self._sheet, QSize(width, 3 * room * height), region, job)
        # In whole pixels of the screen, so that text stays sharp at 125 % or 150 % as well.
        y, away = round(self.rowViewportPosition(first) * ratio), round((first - top) * height * ratio)
        tall = round((last + 1 - top) * height * ratio) - away
        self._sheet.setDevicePixelRatio(1.0)
        painter = QPainter(view)
        painter.scale(1 / ratio, 1 / ratio)
        painter.drawPixmap(0, y, self._sheet, 0, away, self._sheet.width(), tall)
        painter.end()
        self._sheet.setDevicePixelRatio(ratio)

    def _new_sheet(self, width: int, height: int, ratio: float) -> QPixmap:
        sheet = QPixmap(round(width * ratio), round(height * ratio))
        sheet.setDevicePixelRatio(ratio)
        sheet.fill(self._ground)
        return sheet

    def _move_sheet(self, first: int, rows: int, width: int, height: int, ratio: float) -> None:
        """The visible rows leave the sheet: a new one that starts elsewhere, with the rows both have."""
        old, before, states = self._sheet, self._first, self._states
        self._sheet, self._first = self._new_sheet(width, rows * height, ratio), first
        self._states = {row: state for row, state in states.items() if first <= row < first + rows}
        shift = (before - first) * height * ratio
        if self._states and shift == round(shift):
            old.setDevicePixelRatio(1.0)
            self._sheet.setDevicePixelRatio(1.0)
            painter = QPainter(self._sheet)
            painter.drawPixmap(0, round(shift), old)
            painter.end()
            self._sheet.setDevicePixelRatio(ratio)
        else:
            self._states = {}            # half pixels would blur the text: draw again

    def _draw(self, painter: QPainter, model, row: int, y: int, width: int, height: int) -> None:
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(0, y, width, height, self._ground)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        option = QStyleOptionViewItem()
        self.initViewItemOption(option)
        for column in range(model.columnCount()):
            if self.isColumnHidden(column):
                continue
            left, wide = self.columnViewportPosition(column), self.columnWidth(column)
            if left + wide <= 0 or left >= width:
                continue
            option.rect = QRect(left, y, wide, height)
            self.delegate.paint(painter, option, model.index(row, column))
