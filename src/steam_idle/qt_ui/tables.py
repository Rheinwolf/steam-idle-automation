"""Lists of the Qt window: fast painting, a search box above every column, sorting, right-click menu."""
from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass, replace
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import (QAbstractTableModel, QEvent, QItemSelection, QItemSelectionModel, QModelIndex, QObject, QPoint, QPointF,
                            QRect, QRectF, Qt, QTimer, Signal)
from PySide6.QtGui import QColor, QFont, QFontMetrics, QKeySequence, QPainter, QShortcut, QStaticText
from PySide6.QtWidgets import QApplication, QHBoxLayout, QHeaderView, QStyleOptionViewItem, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (CaptionLabel, FluentIcon as FIF, LineEdit, SimpleCardWidget, TableItemDelegate, TableView,
                                TitleLabel, TransparentPushButton, TransparentToolButton, getFont, isDarkTheme,
                                themeColor)

from .. import column_filter
from ..config import Settings
from ..plain_text import capitals
from . import font_use, list_size, scrolling
from .common import LIST_ZOOM, apply_scrolling, list_text_percent, list_zoom, plain, size_rows
from .fast_table import FastTable
from .list_pictures import VisibleRows
from .list_size import Room
from .models import CELL_ROLE, LIVE, NO_SORT, PLACE_COLOR, ROW_ROLE

LIVE_COLORS = ("#8fd694", "#1e7d32")        # games that run right now: dark, light


class ListDelegate(TableItemDelegate):
    """Paints the cells of a list: row background, text, and the bar of the progress column if there is one.

    QFluentWidgets' own delegate asks the model about ten times per cell and lays the
    text out again on every frame. While scrolling that is most of the work, so this one
    asks once per cell and keeps the finished text layouts.
    """
    CACHE = 6000

    def __init__(self, parent, bar_column: int = -1) -> None:
        super().__init__(parent)
        self.bar_column = bar_column
        self.pictures = None                    # list_pictures.Pictures, for lists with game pictures
        self.picture_column = 0
        self.picture_of: Callable[[Any], int] = lambda row: row.appid
        self.picture_switch = "on"              # which setting of ``pictures`` counts here
        self.no_picture: Callable[[], None] = lambda: None
        self.own_cells: dict[int, Callable[[QPainter, QRect, Any, QColor], None]] = {}      # columns that are painted by their page
        self._texts: dict[tuple[str, int], QStaticText] = {}
        self.style_number = 0                   # rises when finished rows would look different
        self.set_font_scale(100)

    def set_font_scale(self, percent: int) -> None:
        self.font = font_use.list_font(round(13 * percent / 100))
        self._metrics = QFontMetrics(self.font)
        self.style_number += 1
        self._texts.clear()

    def _layout(self, text: str, width: int) -> QStaticText:
        key = (text, width)
        found = self._texts.get(key)
        if found is None:
            if len(self._texts) >= self.CACHE:
                self._texts.clear()
            found = QStaticText(self._metrics.elidedText(text, Qt.TextElideMode.ElideRight, width))
            found.setTextFormat(Qt.TextFormat.PlainText)
            found.prepare(font=self.font)
            self._texts[key] = found
        return found

    cell_role = CELL_ROLE

    def _row_alpha(self, row: int, dark: bool) -> int:
        pressed, hover = self.pressedRow == row, self.hoverRow == row
        if row in self.selectedRows:
            return (15 if dark else 9) if pressed else 25 if hover else 17
        if pressed:
            return 9 if dark else 6
        if hover:
            return 12
        return 5 if row % 2 == 0 and self.parent().alternatingRowColors() else 0

    @property
    def with_pictures(self) -> bool:
        return self.pictures is not None and getattr(self.pictures, self.picture_switch)

    def row_look(self, item: Any, row: int) -> tuple:
        """Everything besides the data that changes how a row looks; :class:`FastTable` compares it."""
        picture = None
        shown = self.with_pictures
        if shown:
            picture = self.pictures.get(self.picture_of(item))
            if picture is None:
                self.no_picture()
        return (row in self.selectedRows, self.pressedRow == row, self.hoverRow == row,
                shown, id(picture) if picture is not None else 0)

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex) -> None:
        cell = index.data(CELL_ROLE)
        if cell is None:
            return
        text, right, color, progress = cell
        live = color == LIVE
        row, column = index.row(), index.column()
        dark = isDarkTheme()
        if live:
            color = LIVE_COLORS[0 if dark else 1]
        rect = QRect(option.rect)               # the background below makes option.rect smaller
        painter.save()
        painter.setClipRect(rect)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        if live:
            tint = QColor(color)
            tint.setAlpha(34 if dark else 26)
            painter.fillRect(rect.adjusted(0, 1, 0, -1), tint)
        alpha = self._row_alpha(row, dark)
        if alpha:
            c = 255 if dark else 0
            painter.setBrush(QColor(c, c, c, alpha))
            option.rect = rect.adjusted(0, self.margin, 0, -self.margin)
            self._drawBackground(painter, option, index)
        if column == 0 and row in self.selectedRows and self.parent().horizontalScrollBar().value() == 0:
            self._drawIndicator(painter, option, index)
        left, width = rect.left() + (16 if column == 0 else 11), rect.width() - (24 if column == 0 else 20)
        if column == self.picture_column and self.with_pictures:
            shift = self._paint_picture(painter, rect, left, index, dark)
            left, width = left + shift, width - shift
        if column == self.bar_column:
            bar_h = 6.0
            bar = QRectF(rect.left() + 8, rect.center().y() - bar_h / 2, (rect.width() - 18) * 0.5, bar_h)
            painter.setBrush(QColor(255, 255, 255, 30) if dark else QColor(0, 0, 0, 25))
            painter.drawRoundedRect(bar, 3, 3)
            if progress > 0:
                painter.setBrush(QColor(color) if live else QColor("#5fb85f") if progress >= 1.0 else themeColor())
                painter.drawRoundedRect(QRectF(bar.left(), bar.top(), max(bar_h, bar.width() * progress), bar_h), 3, 3)
            left, width = int(bar.right()) + 10, rect.right() - int(bar.right()) - 14
        if column in self.own_cells:
            self.own_cells[column](painter, rect.adjusted(11, 2, -9, -2), index.data(ROW_ROLE), QColor(255, 255, 255) if dark else QColor(0, 0, 0))
        elif text and width > 0:
            layout = self._layout(text, width)
            size = layout.size()
            rtl = option.direction == Qt.LayoutDirection.RightToLeft and column != self.bar_column
            x = left + width - size.width() if right != rtl else left
            painter.setPen(QColor(color) if color else QColor(255, 255, 255) if dark else QColor(0, 0, 0))
            painter.setFont(self.font)
            painter.drawStaticText(QPointF(x, rect.center().y() + 1 - size.height() / 2), layout)
        painter.restore()


    def _paint_picture(self, painter: QPainter, rect, left: int, index: QModelIndex, dark: bool) -> int:
        """The game's picture in front of its name, or a quiet empty frame. Returns the room it takes."""
        height = rect.height() - 4
        width = self.pictures.set_size(height, self.parent().devicePixelRatioF())
        pix = self.pictures.get(self.picture_of(index.data(ROW_ROLE)))
        if pix is None:
            painter.setBrush(QColor(255, 255, 255, 14) if dark else QColor(0, 0, 0, 12))
            painter.drawRect(left, rect.top() + 2, width, height)
            self.no_picture()
        else:
            painter.drawPixmap(left, rect.top() + 2, pix)
        return width + 9


PICTURE_GAP, PICTURE_TEXT = 5, 120     # around the picture of a card, and what its words keep


class StatCard(SimpleCardWidget):
    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 10, 16, 10)
        lay.setSpacing(2)
        self.title = CaptionLabel(capitals(title), self)
        self.value = TitleLabel("–", self)
        self.sub = CaptionLabel("", self)
        for w in (self.title, self.value, self.sub):
            lay.addWidget(w)
        self.sub.hide()
        self.low = False
        self.picture: Optional[QWidget] = None

    def set_picture(self, picture: Optional[QWidget]) -> None:
        """A square picture at the far end of the card. It takes no height of its own."""
        self.picture = picture
        self._place_picture()

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._place_picture()

    def _place_picture(self) -> None:
        if self.picture is None:
            return
        side = max(0, min(self.height() - 2 * PICTURE_GAP, self.width() - PICTURE_TEXT))
        self.picture.set_side(side)
        left = self.isLeftToRight()
        self.picture.move(self.width() - side - 2 * PICTURE_GAP if left else 2 * PICTURE_GAP, (self.height() - side) // 2)

    def set_low(self, low: bool) -> None:
        """Without the second line and with a smaller number, for a low window."""
        self.low = low
        self.layout().setContentsMargins(16, *((4, 16, 4) if low else (10, 16, 10)))
        self.value.setFont(getFont(18 if low else 28, QFont.Weight.DemiBold))
        self.sub.setVisible(not low and bool(self.sub.text()))

    def set(self, value: str, sub: str = "") -> None:
        self.value.setText(value)
        self.sub.setText(sub)
        self.sub.setVisible(bool(sub) and not self.low)


def counter_header(header: QHeaderView, model: Any, counters: Iterable[int]) -> None:
    """A click on a counter column ("#") sorts nothing: the arrow goes back to where it was."""
    counters = frozenset(counters)

    def back(column: int, _order) -> None:
        if column in counters:
            header.setSortIndicator(model.sort_column, Qt.SortOrder.DescendingOrder if model.sort_reverse
                                    else Qt.SortOrder.AscendingOrder)
    header.sortIndicatorChanged.connect(back)


class WideColumn(QObject):
    """Lets one column take the rest of the width, but never less than ``least``: then the table scrolls sideways.

    The other columns grow with the zoom of the lists, and a little on a very wide window. Otherwise the
    names had 1,600 pixels for themselves there and the numbers stood at the far end of the screen.
    """
    ROOMY = 1150        # with this width (at 100 %) the columns have the size their page asked for
    LEAST, MOST = 0.85, 1.4

    def __init__(self, table: TableView, column: int, least: int = 180) -> None:
        super().__init__(table)
        self.table, self.column, self.least = table, column, least
        self._busy = self._ready = False     # ready = the page has given every column its size
        self.leads = getattr(table, "wide_column", None) is None     # a second one leaves the sizes to the first
        if self.leads:
            table.wide_column = self
        self.zoom, self._scale = 1.0, 1.0
        self._sizes: dict[int, float] = {}      # width of each column at 100 %
        table.viewport().installEventFilter(self)
        header = table.horizontalHeader()
        header.setSectionResizeMode(column, QHeaderView.ResizeMode.Stretch)
        header.sectionResized.connect(self._resized)

    def eventFilter(self, obj, event) -> bool:  # noqa: N802
        if event.type() == QEvent.Type.Resize:
            self.place()
        return False

    def _resized(self, column: int, _old: int, new: int) -> None:
        if column == self.column or self._busy:
            return
        if new and self._ready:         # by hand; 0 = hidden
            self._sizes[column] = new / self._scale
        self.place()

    def set_zoom(self, percent: int) -> None:
        self.zoom, self._ready = percent / 100, True
        self.place()

    def _scale_columns(self, header: QHeaderView) -> None:
        room = self.table.viewport().width() / (self.ROOMY * self.zoom)
        scale = self.zoom * max(self.LEAST, min(self.MOST, room))
        if abs(scale - self._scale) < 0.01:
            return
        for c in range(header.count()):
            if header.sectionResizeMode(c) != QHeaderView.ResizeMode.Interactive:
                continue
            size = self._sizes.setdefault(c, header.sectionSize(c) / self._scale)
            if size:
                header.resizeSection(c, round(size * scale))
        self._scale = scale

    def place(self) -> None:
        if self._busy:
            return
        self._busy = True
        header = self.table.horizontalHeader()
        if self.leads and self._ready:
            self._scale_columns(header)
        least = round(self.least * self.zoom)
        rest = self.table.viewport().width() - sum(header.sectionSize(c) for c in range(header.count())
                                                   if c != self.column)
        mode = QHeaderView.ResizeMode.Stretch if rest >= least else QHeaderView.ResizeMode.Fixed
        if header.sectionResizeMode(self.column) != mode:
            header.setSectionResizeMode(self.column, mode)
        if mode == QHeaderView.ResizeMode.Fixed and header.sectionSize(self.column) != least:
            header.resizeSection(self.column, least)
        self._busy = False


class ZoomBar(QWidget):
    """"− 115 % +": the size of all lists. A click on the number goes back to the recommendation."""

    def __init__(self, win: Any, parent: QWidget) -> None:
        super().__init__(parent)
        t = win.t
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)
        self.less, self.more = TransparentToolButton(FIF.REMOVE, self), TransparentToolButton(FIF.ADD, self)
        self.value = TransparentPushButton("", self)
        self.value.setMinimumWidth(64)
        for btn, key, fn in ((self.less, "qt_zoom_out", lambda: win.zoom_lists(-1)),
                             (self.value, "qt_zoom_reset", lambda: win.zoom_lists(0)),
                             (self.more, "qt_zoom_in", lambda: win.zoom_lists(1))):
            text = t(key, value=LIST_ZOOM[2])
            btn.setToolTip(text)
            btn.setAccessibleName(text)
            btn.clicked.connect(lambda _c=False, go=fn: go())
            lay.addWidget(btn)
        win.list_zoomed.connect(self.show_zoom)
        self.show_zoom(list_zoom(win.settings))

    def show_zoom(self, percent: int) -> None:
        self.value.setText(f"{percent} %")
        self.less.setEnabled(percent > LIST_ZOOM[0])
        self.more.setEnabled(percent < LIST_ZOOM[1])


def zoom_from(widget: QWidget, notches: float) -> None:
    """Ctrl + wheel over a list, also in a dialog: the main window knows how to zoom."""
    while widget is not None and not hasattr(widget, "wheel_zoom"):
        widget = widget.parentWidget()
    if widget is not None:
        widget.wheel_zoom(notches)


def apply_list_look(s: Settings, table: TableView) -> None:
    """Rows, text and columns of a list in the size the settings ask for."""
    row = size_rows(s, table)
    list_size.look(s, table)
    table.setAlternatingRowColors(bool(s.qt_alt_rows))
    table.delegate.set_font_scale(list_text_percent(s))
    if getattr(table, "wide_column", None) is not None:
        table.wide_column.set_zoom(list_text_percent(s))
    apply_scrolling(s, table.scrollDelagate, table, row_px=row)


class ColumnSearch(QWidget):
    """One small search box above every column, always as wide as its column."""

    changed = Signal()

    def __init__(self, page: QWidget, table: TableView, columns: Iterable[int], tr: Callable[..., str]) -> None:
        super().__init__(page)
        self.table = table
        self.columns = tuple(columns)
        self._typing = QTimer(self, singleShot=True, interval=150)
        self._typing.timeout.connect(self.changed)
        self.setFixedHeight(32)
        self.boxes: list[LineEdit] = []
        for _col in self.columns:
            box = LineEdit(self)
            box.setFixedHeight(28)
            box.setPlaceholderText(plain(tr("col_filter_placeholder")))
            box.setToolTip(tr("col_filter_hint"))
            box.setClearButtonEnabled(True)
            box.textChanged.connect(lambda _t: self._typing.start())
            self.boxes.append(box)
        header = table.horizontalHeader()
        # New rows make the header set up all its columns again, for a moment with the hidden ones. Whatever
        # is placed then stands too far right, so the boxes are placed once more when that is over.
        self._settled = QTimer(self, singleShot=True, interval=0)
        self._settled.timeout.connect(self.place)
        header.sectionResized.connect(lambda *_a: (self.place(), self._settled.start()))
        header.geometriesChanged.connect(lambda: (self.place(), self._settled.start()))
        for signal in (table.model().modelReset, table.model().layoutChanged):
            signal.connect(lambda *_a: self._settled.start())
        table.horizontalScrollBar().valueChanged.connect(lambda _v: self.place())

    def box(self, column: int) -> LineEdit:
        return self.boxes[self.columns.index(column)]

    def place(self) -> None:
        header = self.table.horizontalHeader()
        # the table need not have the same parent (it can stand in a splitter)
        shift = self.mapFromGlobal(header.mapToGlobal(QPoint(0, 0))).x()
        for col, box in zip(self.columns, self.boxes):
            box.setVisible(not header.isSectionHidden(col))
            box.setGeometry(shift + header.sectionViewportPosition(col) + 2, 2, max(20, header.sectionSize(col) - 4), 28)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.place()

    def queries(self) -> dict[int, str]:
        return {col: box.text() for col, box in zip(self.columns, self.boxes)}


@dataclass(frozen=True)
class Column:
    title: str
    text: Callable[[Any], str]
    width: int = 0                                      # 0 = takes the rest of the width
    key: Optional[Callable[[Any], Any]] = None          # what to sort by, otherwise the text
    right: bool = False
    color: Optional[Callable[[Any], str]] = None
    number: bool = False                                # shows the place in the list
    search: bool = True                                 # has a search box above it
    bar: Optional[Callable[[Any], float]] = None        # 0-1: a bar in front of the text (one column per list)


class ListModel(QAbstractTableModel):
    """Any rows with any columns. ``key`` tells two rows apart, so scroll position and selection stay."""

    def __init__(self, columns: Iterable[Column], key: Callable[[Any], Any], parent=None) -> None:
        super().__init__(parent)
        self.columns = tuple(columns)
        self.key = key
        self._all: list = []
        self._rows: list = []
        self.keep: Optional[Callable[[Any], bool]] = None
        self.queries: dict[int, str] = {}
        self.sort_column, self.sort_reverse = NO_SORT, False

    def all_rows(self) -> list:
        return self._all

    def rows(self) -> list:
        return self._rows

    def set_rows(self, rows: Iterable[Any]) -> None:
        self._all = list(rows)
        self.refresh()

    def refresh(self) -> None:
        shown = self._all if self.keep is None else [r for r in self._all if self.keep(r)]
        for c, query in self.queries.items():
            text = self.columns[c].text
            shown = [r for r in shown if column_filter.cell_matches(query, text(r))]
        if self.sort_column != NO_SORT:
            col = self.columns[self.sort_column]
            shown = sorted(shown, key=col.key or (lambda r: col.text(r).casefold()), reverse=self.sort_reverse)
        old, key = self._rows, self.key
        if len(old) != len(shown):
            self.beginResetModel()
            self._rows = shown
            self.endResetModel()
        elif any(key(a) != key(b) for a, b in zip(old, shown)):
            self.layoutAboutToBeChanged.emit()
            before = self.persistentIndexList()
            place = {key(r): i for i, r in enumerate(shown)} if before else {}
            self._rows = shown
            for ix in before:
                row = place.get(key(old[ix.row()]))
                self.changePersistentIndex(ix, self.index(row, ix.column()) if row is not None else QModelIndex())
            self.layoutChanged.emit()
        elif shown:
            self._rows = shown
            self.dataChanged.emit(self.index(0, 0), self.index(len(shown) - 1, len(self.columns) - 1))

    def sort(self, column: int, order=Qt.SortOrder.AscendingOrder) -> None:
        if column != NO_SORT and self.columns[column].number:      # only a counter
            return
        self.sort_column, self.sort_reverse = column, order == Qt.SortOrder.DescendingOrder
        self.refresh()

    # -- Qt --------------------------------------------------------------------------------------
    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: N802 (Qt name)
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(self.columns)

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if orientation == Qt.Orientation.Horizontal and role == Qt.ItemDataRole.DisplayRole and section >= 0:
            return self.columns[section].title
        return None

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        row, col = self._rows[index.row()], self.columns[index.column()]
        if col.number and role in (CELL_ROLE, Qt.ItemDataRole.DisplayRole):
            text = f"{index.row() + 1:,}"
            return (text, True, PLACE_COLOR, 0.0) if role == CELL_ROLE else text
        if role == CELL_ROLE:
            return col.text(row), col.right, col.color(row) if col.color else "", col.bar(row) if col.bar else 0.0
        if role in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.ToolTipRole):
            return col.text(row)
        return row if role == ROW_ROLE else None


class ListTable(QWidget):
    """A ready list: search row, table, double click and right-click."""
    activated = Signal(object)          # the row
    menu = Signal(object, QPoint)       # the row, where on the screen
    marked = Signal(list, bool)         # rows to tick or untick; True = all of them on (Shift)
    shown = Signal()                    # another set of rows is visible

    def __init__(self, columns: Iterable[Column], key: Callable[[Any], Any], tr: Callable[..., str], parent=None, *,
                 search: bool = True, multi: bool = False, on_header: Optional[Callable[[int], None]] = None) -> None:
        """``on_header``: the owner sorts by itself, e.g. because the list only shows a part of its hits."""
        super().__init__(parent)
        self.model = ListModel(columns, key, self)
        self._linked = False
        self._waiting: Optional[list] = None      # rows that arrived while the list was scrolling
        self.table = FastTable(self)
        bars = [i for i, c in enumerate(self.model.columns) if c.bar is not None]
        self.table.delegate = ListDelegate(self.table, bars[0] if bars else -1)
        self.table.setItemDelegate(self.table.delegate)
        self.table.setModel(self.model)
        self.table.setBorderVisible(True)
        self.table.setBorderRadius(8)
        self.table.setWordWrap(False)
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(TableView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(TableView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(TableView.SelectionMode.ExtendedSelection if multi
                                    else TableView.SelectionMode.SingleSelection)
        header = self.table.horizontalHeader()
        for i, col in enumerate(self.model.columns):
            if col.width:
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.Interactive)
                self.table.setColumnWidth(i, col.width)
            elif len(self.model.columns) > 1:
                WideColumn(self.table, i)
            else:
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        header.setSortIndicatorClearable(on_header is None)     # third click: back to the original order
        header.setSortIndicator(NO_SORT, Qt.SortOrder.AscendingOrder)
        if on_header is None:
            self.table.setSortingEnabled(True)
            counter_header(header, self.model, (i for i, c in enumerate(self.model.columns) if c.number))
        else:
            header.setSectionsClickable(True)
            header.setSortIndicatorShown(True)
            header.sectionClicked.connect(on_header)
        self.mark_column, self._mark_from = -1, -1
        self.table.doubleClicked.connect(lambda ix: self._mark(ix) if ix.column() == self.mark_column
                                         else self.activated.emit(ix.data(ROW_ROLE)))
        self.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self._menu)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(4)
        self.search: Optional[ColumnSearch] = None
        if search:
            self.search = ColumnSearch(self, self.table, (i for i, c in enumerate(self.model.columns)
                                                          if c.search and not c.number), tr)
            self.search.changed.connect(self._searched)
            lay.addWidget(self.search)
        self.room = Room(self, self.table, self.table)      # v3.0.5: ends with a whole row
        lay.addWidget(self.room, 1)
        self._after = QTimer(self, interval=120)
        self._after.timeout.connect(self._catch_up)

    def set_title(self, column: int, title: str) -> None:
        """Another heading for a column, e.g. the name of the person chosen."""
        columns = self.model.columns
        if columns[column].title != title:
            self.model.columns = (*columns[:column], replace(columns[column], title=title), *columns[column + 1:])
            self.model.headerDataChanged.emit(Qt.Orientation.Horizontal, column, column)

    def show_pictures(self, pictures: Any, column: int, appid_of: Callable[[Any], int]) -> None:
        """The game's picture in front of the text of this column (v1.7.4)."""
        delegate, rows = self.table.delegate, self.model.rows
        delegate.pictures, delegate.picture_column, delegate.picture_of = pictures, column, appid_of
        delegate.picture_switch = "on_in_store"
        self.visible_rows = VisibleRows(self.table, pictures, lambda i: appid_of(rows()[i]) if i < len(rows()) else None,
                                        self.scrolling)
        delegate.no_picture = self.visible_rows.painted_without

    def show_marks(self, column: int) -> None:
        """This column holds check marks (v2.1.1): a click, or the space bar on the chosen row, ticks it."""
        self.mark_column = column
        self.table.clicked.connect(lambda ix: self._mark(ix) if ix.column() == column else None)
        key = QShortcut(QKeySequence(Qt.Key.Key_Space), self.table, context=Qt.ShortcutContext.WidgetShortcut)
        key.activated.connect(lambda: self._mark(self.table.currentIndex()))

    def _mark(self, ix: QModelIndex) -> None:
        """With Shift every row since the last tick."""
        rows, row = self.model.rows(), ix.row()
        if not 0 <= row < len(rows):
            return
        shift = bool(QApplication.keyboardModifiers() & Qt.KeyboardModifier.ShiftModifier)
        extend = shift and 0 <= self._mark_from < len(rows)
        low, high = sorted((self._mark_from, row)) if extend else (row, row)
        self._mark_from = row
        self.marked.emit(rows[low:high + 1], extend)

    def repaint_rows(self) -> None:
        """The rows are the same but look different, e.g. another one is marked."""
        self.table.forget_rows()
        self.table.viewport().update()

    def apply_look(self, s: Settings) -> None:
        apply_list_look(s, self.table)
        engine = scrolling.engine_of(self.table.scrollDelagate)
        if engine is not None and not self._linked:
            self._linked = True
            engine.stopped.connect(self._catch_up)
            engine.zoom = lambda notches: zoom_from(self, notches)
        self.table.row_cache = bool(s.qt_row_cache)
        for i, col in enumerate(self.model.columns):
            if col.number:
                self.table.setColumnHidden(i, not s.row_numbers)
        self.table.forget_rows()
        self.table.viewport().update()

    def scrolling(self) -> bool:
        return scrolling.is_moving(self.table.scrollDelagate)

    def set_rows(self, rows: Iterable[Any]) -> None:
        if self.scrolling():          # never let new rows disturb the glide
            self._waiting = list(rows)
            self._after.start()
            return
        self._waiting = None
        self.model.set_rows(rows)
        self.shown.emit()

    def _catch_up(self) -> None:
        if self._waiting is None:
            self._after.stop()
        elif not self.scrolling():
            self.set_rows(self._waiting)

    def set_keep(self, keep: Optional[Callable[[Any], bool]]) -> None:
        self.model.keep = keep
        self.model.refresh()
        self.shown.emit()

    def show_columns(self, wanted: Callable[[int], bool]) -> None:
        """Hide the other columns; what was typed above them no longer counts."""
        for i in range(len(self.model.columns)):
            hide = not wanted(i)
            self.table.setColumnHidden(i, hide)
            if hide and self.search is not None and i in self.search.columns:
                self.search.box(i).clear()
        if self.search is not None:
            QTimer.singleShot(0, self.search.place)

    def _searched(self) -> None:
        self.model.queries = {c: q for c, q in self.search.queries().items() if q.strip()} if self.search else {}
        self.model.refresh()
        self.shown.emit()

    def selected(self) -> list:
        rows = self.model.rows()
        return [rows[ix.row()] for ix in self.table.selectionModel().selectedRows()]

    def select(self, wanted: Callable[[Any], bool]) -> None:
        """Mark exactly these rows."""
        model, picked = self.table.selectionModel(), QItemSelection()
        for i, row in enumerate(self.model.rows()):
            if wanted(row):
                ix = self.model.index(i, 0)
                picked.select(ix, ix)
        flags = QItemSelectionModel.SelectionFlag
        model.select(picked, flags.ClearAndSelect | flags.Rows)

    def _menu(self, pos: QPoint) -> None:
        row = self.table.indexAt(pos).data(ROW_ROLE)
        if row is not None:
            self.menu.emit(row, self.table.viewport().mapToGlobal(pos))
