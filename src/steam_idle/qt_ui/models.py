"""Table model of the overview: holds plain rows, filters and sorts them, Qt only asks for what is visible.

A QTableView asks ``data()`` only for the cells on screen, so 100 000 rows cost
nothing while scrolling – the opposite of Tk's Treeview, which builds every row
as a real widget item up front (the "slow build" and the tearing Tobias saw).

Filtering and sorting is done here with plain lists instead of a QSortFilterProxyModel:
that one calls back into Python for every single comparison (0.3 s for 20 000 rows,
once per second while games run), a Python sort needs a few milliseconds.
"""
from __future__ import annotations

from typing import Callable, Optional

from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt

from .. import beat_times, column_filter, dlc_sets, family
from ..library import KIND_APP, KIND_EXTRA, KIND_FAMILY, KIND_FREE, KIND_GAME
from ..progress import ACH_TAB_ALL, ORDER, ROW_RUNNING, Row, achievement_tab_of
from .rows import STATE_COLORS, progress_text, state_text

COL_PLACE, COL_NAME, COL_APPID, COL_KIND, COL_OWNER, COL_PLAYED, COL_BEAT, COL_PROGRESS, COL_STATE = range(9)
COLUMNS = (COL_PLACE, COL_NAME, COL_APPID, COL_KIND, COL_OWNER, COL_PLAYED, COL_BEAT, COL_PROGRESS, COL_STATE)
COLUMN_KEYS = ("place", "name", "appid", "kind", "owner", "played", "beat", "progress", "state")
CELL_ROLE = Qt.ItemDataRole.UserRole + 4       # (text, right aligned, colour or "", progress) in one call
ROW_ROLE = Qt.ItemDataRole.UserRole + 5        # the Row itself
PLACE_COLOR = "#8a8a8a"
LIVE = "live"                                  # instead of a colour: this game runs right now, the row is green
NO_SORT = -1                                   # the order in which the games are worked through


class LibraryModel(QAbstractTableModel):
    def __init__(self, tr: Callable[..., str], parent=None) -> None:
        super().__init__(parent)
        self._t = tr
        self._all: list[Row] = []
        self._rows: list[Row] = []
        self._headers = ["#" if k == "place" else tr("col_" + k) for k in COLUMN_KEYS]
        self._kind_text = {k: tr("kind_" + k) for k in (KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA, KIND_FAMILY)}
        self.achievements = False
        self.loading = False
        self.endless = ""
        self.sort_column, self.sort_reverse = NO_SORT, False
        self.needle = ""
        self.kinds = {KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA, KIND_FAMILY}
        self.tab = ACH_TAB_ALL
        self.pictures = None                   # list_pictures.Pictures: names who made a picture
        self.queries: dict[int, str] = {}      # column -> text of its own search box

    # -- content ----------------------------------------------------------------
    def set_rows(self, rows: list[Row], *, achievements: bool = False, loading: bool = False,
                 endless: str = "") -> None:
        self.achievements, self.loading, self.endless = achievements, loading, endless
        self._all = rows
        self.refresh()

    def all_rows(self) -> list[Row]:
        return self._all

    def rows(self) -> list[Row]:
        return self._rows

    @staticmethod
    def key(row: Row) -> int:
        """Tells two rows apart, so that the mark stays on its game."""
        return row.appid

    def set_filter(self, *, needle: Optional[str] = None, kinds: Optional[set[str]] = None,
                   tab: Optional[str] = None, queries: Optional[dict[int, str]] = None) -> None:
        if needle is not None:
            self.needle = needle.strip().casefold()
        if kinds is not None:
            self.kinds = set(kinds)
        if tab is not None:
            self.tab = tab
        if queries is not None:
            self.queries = {c: q for c, q in queries.items() if q.strip()}
        self.refresh()

    def _wanted(self, r: Row) -> bool:
        if r.kind not in self.kinds:
            return False
        if self.needle and self.needle not in r.name.casefold() and self.needle != str(r.appid):
            return False
        if self.tab != ACH_TAB_ALL and achievement_tab_of(r.state) != self.tab:
            return False
        return all(column_filter.cell_matches(q, self.text(r, c)) for c, q in self.queries.items())

    def _sort_key(self) -> Callable[[Row], object]:
        return {COL_NAME: lambda r: r.name.casefold(), COL_APPID: lambda r: r.appid, COL_KIND: lambda r: r.kind,
                COL_OWNER: lambda r: family.owner_text(r.appid).casefold(),
                COL_PLAYED: lambda r: r.played_hours, COL_BEAT: lambda r: beat_times.shown(r.appid), COL_PROGRESS: lambda r: r.fraction,
                COL_STATE: lambda r: (ORDER[r.state], r.state)}[self.sort_column]

    def refresh(self) -> None:
        """Filter and sort again; selection and scroll position stay on their games."""
        shown = [r for r in self._all if self._wanted(r)]
        if self.sort_column != NO_SORT:
            shown.sort(key=self._sort_key(), reverse=self.sort_reverse)
        old = self._rows
        if len(old) != len(shown):
            self.beginResetModel()
            self._rows = shown
            self.endResetModel()
            return
        if not shown:
            return
        if any(a.appid != b.appid for a, b in zip(old, shown)):
            self.layoutAboutToBeChanged.emit()
            before = self.persistentIndexList()
            place = {r.appid: i for i, r in enumerate(shown)} if before else {}
            self._rows = shown
            if before:
                self.changePersistentIndexList(before, [
                    self.index(place[old[ix.row()].appid], ix.column()) if old[ix.row()].appid in place
                    else QModelIndex() for ix in before])
            self.layoutChanged.emit()
            return
        self._rows = shown
        self.dataChanged.emit(self.index(0, 0), self.index(len(shown) - 1, len(COLUMNS) - 1))

    def sort(self, column: int, order=Qt.SortOrder.AscendingOrder) -> None:
        if column == COL_PLACE:                # only a counter (tables.counter_header puts the arrow back)
            return
        self.sort_column, self.sort_reverse = column, order == Qt.SortOrder.DescendingOrder
        self.refresh()

    # -- Qt -----------------------------------------------------------------------
    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: N802 (Qt name)
        return 0 if parent.isValid() else len(self._rows)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(COLUMNS)

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if orientation == Qt.Orientation.Horizontal and role == Qt.ItemDataRole.DisplayRole and section >= 0:
            return self._headers[section]
        return None

    def text(self, r: Row, c: int) -> str:
        if c == COL_NAME:
            return r.name
        if c == COL_APPID:
            return str(r.appid)
        if c == COL_KIND:
            return self._kind_text.get(r.kind, r.kind)
        if c == COL_OWNER:
            return family.owner_text(r.appid)
        if c == COL_PLAYED:
            return f"{r.played_hours:,.1f}"
        if c == COL_BEAT:
            return beat_times.text(beat_times.shown(r.appid))
        if c == COL_PROGRESS:
            return progress_text(r, achievements=self.achievements, loading=self.loading, endless=self.endless)
        return state_text(r, self._t)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        r = self._rows[index.row()]
        c = index.column()
        if c == COL_PLACE:                     # the place in the list as it is shown right now, not a value of the game
            place = f"{index.row() + 1:,}"
            return ((place, True, LIVE if r.state == ROW_RUNNING else PLACE_COLOR, 0.0) if role == CELL_ROLE else place if role == Qt.ItemDataRole.DisplayRole
                    else r if role == ROW_ROLE else None)
        if role == CELL_ROLE:   # the delegate paints from this: one call per cell instead of about ten
            return (self.text(r, c), c in (COL_APPID, COL_PLAYED, COL_BEAT),
                    LIVE if r.state == ROW_RUNNING else STATE_COLORS.get(r.state, "") if c == COL_STATE else "",
                    r.fraction)
        if role == Qt.ItemDataRole.DisplayRole:
            return self.text(r, c)
        if role == ROW_ROLE:
            return r
        if role == Qt.ItemDataRole.ToolTipRole and c == COL_NAME:
            author = self.pictures.author(r.appid) if self.pictures is not None else ""
            return "\n".join(filter(None, (r.name, f"AppID {r.appid}", family.tip(self._t, r.appid),
                                           dlc_sets.tip(self._t, r.appid, r.name) if self.achievements else "",
                                           self._t("pic_by", name=author) if author else "")))
        if role == Qt.ItemDataRole.ToolTipRole and c in (COL_KIND, COL_OWNER):
            return family.tip(self._t, r.appid) or None
        if role == Qt.ItemDataRole.ToolTipRole and c in (COL_STATE, COL_PROGRESS) and self.achievements:
            return dlc_sets.tip(self._t, r.appid, r.name) or None
        if role == Qt.ItemDataRole.ToolTipRole and c == COL_BEAT:
            return beat_times.tip(self._t, r.appid) or None
        return None
