"""Table model for the overview: holds plain rows, Qt only asks for what is visible.

A QTableView asks ``data()`` only for the cells on screen, so 100 000 rows cost
nothing while scrolling – the opposite of Tk's Treeview, which builds every row
as a real widget item up front (the "slow build" and the tearing Tobias saw).
"""
from __future__ import annotations

from typing import Callable

from PySide6.QtCore import QAbstractTableModel, QModelIndex, QSortFilterProxyModel, Qt

from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME
from .rows import STATE_DONE, STATE_EXCLUDED, STATE_NO_ACH, STATE_OPEN, STATE_SKIPPED, Row

COL_NAME, COL_APPID, COL_KIND, COL_PLAYED, COL_PROGRESS, COL_STATE = range(6)
COLUMNS = (COL_NAME, COL_APPID, COL_KIND, COL_PLAYED, COL_PROGRESS, COL_STATE)
PROGRESS_ROLE = Qt.ItemDataRole.UserRole + 1   # float 0..1 for the bar
SORT_ROLE = Qt.ItemDataRole.UserRole + 2
KIND_ROLE = Qt.ItemDataRole.UserRole + 3
CELL_ROLE = Qt.ItemDataRole.UserRole + 4       # (text, right aligned, colour or "", progress) in one call


class LibraryModel(QAbstractTableModel):
    def __init__(self, tr: Callable[..., str], parent=None) -> None:
        super().__init__(parent)
        self._t = tr
        self._rows: list[Row] = []
        self._headers = [tr("col_name"), tr("col_appid"), tr("col_kind"), tr("col_played"),
                         tr("col_progress"), tr("col_state")]
        self._kind_text = {k: tr("kind_" + k) for k in (KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA)}
        self._state_text = {
            STATE_OPEN: tr("qt_state_open"), STATE_DONE: tr("state_finished"),
            STATE_SKIPPED: tr("qt_state_skipped"), STATE_EXCLUDED: tr("qt_state_excluded"),
            STATE_NO_ACH: tr("qt_state_no_ach"),
        }
        self.state_colors: dict[str, str] = {STATE_DONE: "#5fb85f", STATE_SKIPPED: "#8f98a0",
                                             STATE_EXCLUDED: "#c27b7b", STATE_NO_ACH: "#8f98a0"}

    # -- data -----------------------------------------------------------------
    def set_rows(self, rows: list[Row]) -> None:
        self.beginResetModel()
        self._rows = rows
        self.endResetModel()

    def rows(self) -> list[Row]:
        return self._rows

    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: N802 (Qt name)
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(COLUMNS)

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if orientation == Qt.Orientation.Horizontal and role == Qt.ItemDataRole.DisplayRole:
            return self._headers[section]
        return None

    def _text(self, r: Row, c: int) -> str:
        if c == COL_NAME:
            return r.name
        if c == COL_APPID:
            return str(r.appid)
        if c == COL_KIND:
            return self._kind_text.get(r.kind, r.kind)
        if c == COL_PLAYED:
            return f"{r.hours:,.1f}"
        if c == COL_PROGRESS:
            return r.progress_text
        return self._state_text.get(r.state, r.state)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        r = self._rows[index.row()]
        c = index.column()
        if role == CELL_ROLE:   # the delegate paints from this: one call per cell instead of about ten
            return (self._text(r, c), c in (COL_APPID, COL_PLAYED),
                    self.state_colors.get(r.state, "") if c == COL_STATE else "", r.progress)
        if role == Qt.ItemDataRole.DisplayRole:
            return self._text(r, c)
        if role == SORT_ROLE:
            return (r.name.casefold(), r.appid, r.kind, r.hours, r.progress, r.state)[c]
        elif role == PROGRESS_ROLE:
            return r.progress
        elif role == KIND_ROLE:
            return r.kind
        elif role == Qt.ItemDataRole.TextAlignmentRole:
            if c in (COL_APPID, COL_PLAYED):
                return int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            return int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        elif role == Qt.ItemDataRole.ForegroundRole and c == COL_STATE:
            from PySide6.QtGui import QColor
            color = self.state_colors.get(r.state)
            return QColor(color) if color else None
        elif role == Qt.ItemDataRole.ToolTipRole and c == COL_NAME:
            return f"{r.name}\nAppID {r.appid}"
        return None


class LibraryFilter(QSortFilterProxyModel):
    """Search text (name or AppID) + which kinds are shown."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._needle = ""
        self._kinds = {KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA}
        self.setSortRole(SORT_ROLE)
        self.setDynamicSortFilter(False)

    def _refilter(self, change) -> None:
        """Qt 6.10+ wants begin/endFilterChange; older Qt only has invalidateRowsFilter."""
        if hasattr(self, "beginFilterChange"):
            self.beginFilterChange()
            change()
            self.endFilterChange(QSortFilterProxyModel.Direction.Rows)
        else:
            change()
            self.invalidateRowsFilter()

    def set_search(self, text: str) -> None:
        self._refilter(lambda: setattr(self, "_needle", text.strip().casefold()))

    def kinds(self) -> set[str]:
        return set(self._kinds)

    def set_kinds(self, kinds: set[str]) -> None:
        self._refilter(lambda: setattr(self, "_kinds", set(kinds)))

    def filterAcceptsRow(self, source_row, source_parent) -> bool:  # noqa: N802
        model = self.sourceModel()
        r: Row = model.rows()[source_row]  # type: ignore[attr-defined]
        if r.kind not in self._kinds:
            return False
        if self._needle:
            return self._needle in r.name.casefold() or self._needle == str(r.appid)
        return True
