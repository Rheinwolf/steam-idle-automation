"""Screenshots and Workshop files of this PC: look at them, export, tidy up, add own pictures."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from collections import OrderedDict
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import QAbstractListModel, QModelIndex, QObject, QRectF, QRunnable, QSize, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QImageReader, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import (QAbstractItemView, QFileDialog, QHBoxLayout, QListView, QSplitter, QStyle,
                               QStyledItemDelegate, QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, FlowLayout, FluentIcon as FIF, ListView, PrimaryPushButton,
                                PushButton, RoundMenu, SearchLineEdit, SegmentedWidget, TitleLabel, ToggleButton,
                                getFont, isDarkTheme, themeColor)

from .. import hidden_games, media_library as ml, shot_guard
from ..engine_catalog import num
from ..media_tools import MediaTools, Workshop
from ..storage import human_size
from .click_away import ClickAway
from .common import apply_scrolling, ask, in_background, mnemonic_safe, open_path, plain, tell
from .side_panel import RoomForList, SidePanel, name_of
from .tables import Column, ListTable, ZoomBar
from .tool_dialogs import AMBER, GREY, RED, ToolDialog

SHOTS, WORKSHOP = "shots", "workshop"
SHOT_ROLE = Qt.ItemDataRole.UserRole + 1
STATE_COLORS = {ml.W_OUTDATED: AMBER, ml.W_GONE: RED, ml.W_MISSING: RED, ml.W_UNLISTED: GREY, ml.W_ORPHAN: GREY}


def when(stamp: float, clock: bool = True) -> str:
    return time.strftime("%d.%m.%Y %H:%M" if clock else "%d.%m.%Y", time.localtime(stamp)) if stamp else ""


def encode_picture(source: Path, target: Path, small: Path, quality: int, max_side: int,
                   max_pixels: int) -> tuple[int, int]:
    """Any picture -> JPG as Steam wants it, plus the small copy. Raises ``ValueError`` if it is no picture."""
    reader = QImageReader(str(source))
    reader.setAutoTransform(True)           # photos carry their rotation beside the picture
    image = reader.read()
    if image.isNull():
        raise ValueError(reader.errorString())
    width, height = image.width(), image.height()
    factor = min(1.0, max_side / max(width, height), (max_pixels / (width * height)) ** 0.5)
    if factor < 1.0:
        image = image.scaled(max(1, int(width * factor)), max(1, int(height * factor)),
                             Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation)
    if image.hasAlphaChannel():             # JPG knows no transparency; without this it turns black
        flat = QImage(image.size(), QImage.Format.Format_RGB32)
        flat.fill(Qt.GlobalColor.white)
        painter = QPainter(flat)
        painter.drawImage(0, 0, image)
        painter.end()
        image = flat
    thumb = image.scaledToWidth(min(ml.THUMB_WIDTH, image.width()), Qt.TransformationMode.SmoothTransformation)
    if not image.save(str(target), "JPG", quality) or not thumb.save(str(small), "JPG", 90):
        raise OSError(f"{target} cannot be written")
    return image.width(), image.height()


# -- the previews -----------------------------------------------------------------------------------------------
class _Loaded(QObject):
    ready = Signal(str, int, QImage)


class _Load(QRunnable):
    def __init__(self, shot: ml.Shot, width: int, out: _Loaded) -> None:
        super().__init__()
        self.shot, self.width, self.out = shot, width, out

    def run(self) -> None:
        small = self.shot.thumb is not None and self.width <= ml.THUMB_WIDTH
        reader = QImageReader(str(self.shot.thumb if small else self.shot.path))
        size = reader.size()
        if size.isValid() and size.width() > self.width:
            reader.setScaledSize(QSize(self.width, max(1, round(size.height() * self.width / size.width()))))
        image = reader.read()
        with contextlib.suppress(RuntimeError):     # the window was closed meanwhile
            self.out.ready.emit(str(self.shot.path), self.width, image)


class GalleryModel(QAbstractListModel):
    """Pictures of a list; each is only read from the disk once it comes into view."""
    CACHE = 600

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.shots: list[ml.Shot] = []
        self.width = 160
        self._pixmaps: OrderedDict[str, QPixmap] = OrderedDict()
        self._asked: set[str] = set()
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(2)
        self._out = _Loaded(self)
        self._out.ready.connect(self._ready)

    def set_shots(self, shots: list[ml.Shot]) -> None:
        if shots == self.shots:
            return
        self._pool.clear()
        self._asked.clear()
        self.beginResetModel()
        self.shots = shots
        self.endResetModel()

    def set_width(self, width: int) -> None:
        if width != self.width:
            self._pool.clear()
            self._asked.clear()
            self._pixmaps.clear()
            self.width = width
            self.layoutChanged.emit()

    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(self.shots)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        shot = self.shots[index.row()]
        if role == SHOT_ROLE:
            return shot
        if role == Qt.ItemDataRole.DecorationRole:
            return self._pixmap(shot)
        if role == Qt.ItemDataRole.ToolTipRole:
            return "\n".join(filter(None, (shot.caption, shot.path.name, f"{shot.width} × {shot.height}"
                                           if shot.width else "", human_size(shot.size))))
        return when(shot.taken) if role in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.AccessibleTextRole) else None

    def _pixmap(self, shot: ml.Shot) -> Optional[QPixmap]:
        key = str(shot.path)
        found = self._pixmaps.get(key)
        if found is not None:
            self._pixmaps.move_to_end(key)
        elif key not in self._asked:
            self._asked.add(key)
            self._pool.start(_Load(shot, self.width, self._out))
        return found

    def _ready(self, key: str, width: int, image: QImage) -> None:
        self._asked.discard(key)
        if width != self.width:
            return
        self._pixmaps[key] = QPixmap.fromImage(image)       # an unreadable picture stays empty and is not asked again
        while len(self._pixmaps) > self.CACHE:
            self._pixmaps.popitem(last=False)
        row = next((i for i, s in enumerate(self.shots) if str(s.path) == key), -1)
        if row >= 0:
            self.dataChanged.emit(self.index(row), self.index(row), [Qt.ItemDataRole.DecorationRole])


class GalleryDelegate(QStyledItemDelegate):
    PAD, TEXT = 6, 22

    # QFluentWidgets' list tells its delegate about the mouse; here Qt's own state is enough
    def setHoverRow(self, _row: int) -> None: ...  # noqa: N802
    def setPressedRow(self, _row: int) -> None: ...  # noqa: N802
    def setSelectedRows(self, _rows) -> None: ...  # noqa: N802

    def sizeHint(self, _option, index) -> QSize:  # noqa: N802
        width = index.model().width
        return QSize(width + 2 * self.PAD, width * 9 // 16 + 2 * self.PAD + self.TEXT)

    def paint(self, painter: QPainter, option, index) -> None:
        shot, pixmap = index.data(SHOT_ROLE), index.data(Qt.ItemDataRole.DecorationRole)
        dark = isDarkTheme()
        ink = QColor(255, 255, 255) if dark else QColor(0, 0, 0)
        chosen = bool(option.state & QStyle.StateFlag.State_Selected)
        rect = QRectF(option.rect).adjusted(2, 2, -2, -2)
        painter.save()
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        if chosen or option.state & QStyle.StateFlag.State_MouseOver:
            back = QColor(ink)
            back.setAlpha(34 if chosen else 14)
            painter.setBrush(back)
            painter.setPen(QPen(themeColor(), 2) if chosen else Qt.PenStyle.NoPen)
            painter.drawRoundedRect(rect, 6, 6)
        box = QRectF(rect.left() + 4, rect.top() + 4, rect.width() - 8, rect.height() - 8 - self.TEXT)
        clip = QPainterPath()
        clip.addRoundedRect(box, 4, 4)
        empty = QColor(ink)
        empty.setAlpha(16)
        painter.fillPath(clip, empty)
        if pixmap is not None and not pixmap.isNull():
            size = pixmap.size().scaled(box.size().toSize(), Qt.AspectRatioMode.KeepAspectRatio)
            place = QRectF(box.center().x() - size.width() / 2, box.center().y() - size.height() / 2, size.width(),
                           size.height())
            painter.setClipPath(clip)
            painter.drawPixmap(place, pixmap, QRectF(pixmap.rect()))
            painter.setClipping(False)
        line = QRectF(box.left(), box.bottom() + 3, box.width(), self.TEXT - 2)
        painter.setFont(getFont(12))
        painter.setPen(ink)
        painter.drawText(line, int(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter), when(shot.taken))
        if shot.uploaded:
            FIF.CLOUD.render(painter, QRectF(line.right() - 16, line.top() + 2, 15, 15))
        painter.restore()


class Gallery(ListView):
    activated_shot = Signal(object)

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        ClickAway(self)
        self.pictures = GalleryModel(self)
        self.setModel(self.pictures)
        self.setItemDelegate(GalleryDelegate(self))
        self.setViewMode(QListView.ViewMode.IconMode)
        self.setResizeMode(QListView.ResizeMode.Adjust)
        self.setMovement(QListView.Movement.Static)
        self.setUniformItemSizes(True)
        self.setLayoutMode(QListView.LayoutMode.Batched)
        self.setBatchSize(400)
        self.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.doubleClicked.connect(lambda ix: self.activated_shot.emit(ix.data(SHOT_ROLE)))

    def selected(self) -> list[ml.Shot]:
        return [ix.data(SHOT_ROLE) for ix in sorted(self.selectedIndexes(), key=lambda ix: ix.row())]


# -- options and dialogs --------------------------------------------------------------------------------------------
class MediaPanel(SidePanel):
    OPEN_KEY = "qt_media_open"
    shown = Signal()            # only the lists look different
    searched = Signal()         # the folders have to be read again

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page, win)
        t = self.t
        fold = self._fold("shots", t("med_tab_shots"))
        self._choice(fold, "shots_show", {k: f"med_opt_show_{k}" for k in ml.SHOWS})
        self._choice(fold, "shots_sort", {k: f"med_opt_sort_{k}" for k in ml.SORTS}, "med_opt_sort")
        self._choice(fold, "shots_double", {"open": "med_open", "folder": "med_folder", "steam": "med_steam"},
                     "med_opt_double")
        self._number(fold, "shots_thumb_size", "med_opt_thumb", 400, 20, 80)
        self._check(fold, "shots_autoscan", "med_opt_autoscan")
        self._check(fold, "shots_all_accounts", "med_opt_accounts")

        fold = self._fold("workshop", t("med_tab_workshop"))
        self._choice(fold, "workshop_show", {k: f"med_opt_w_{k}" for k in ml.W_SHOWS})
        self._choice(fold, "workshop_double", {"web": "med_web", "steam": "med_in_steam", "folder": "med_folder"},
                     "med_opt_double")
        self._check(fold, "workshop_titles", "med_opt_titles")

        fold = self._fold("export", t("med_opt_export"))
        self._choice(fold, "shots_export_kind", {k: f"med_opt_kind_{k}" for k in ml.EXPORT_KINDS})
        self._check(fold, "shots_export_readable", "med_opt_readable")
        self._check(fold, "shots_export_folders", "med_opt_folders")

        fold = self._fold("guard", t("ssg_title"))
        self._check(fold, "ssg_on", "ssg_on")
        self._line(fold, "ssg_dir", "ssg_dir")
        self._button(fold, "ssg_pick", self.pick_copies, FIF.FOLDER)
        self._choice(fold, "ssg_layout", {k: f"ssg_layout_{k}" for k in shot_guard.LAYOUTS}, "ssg_layout")
        self._button(fold, "asv_more", lambda: win.open_settings("shot_guard"), FIF.SETTING)

        fold = self._fold("add", t("med_opt_add"))
        self._choice(fold, "shots_add_date", {k: f"med_opt_date_{k}" for k in ml.IMPORT_DATES})
        self._number(fold, "shots_add_quality", "med_opt_quality", 100, 5, 50)
        self._number(fold, "shots_add_max_side", "med_opt_side", ml.STEAM_MAX_SIDE, 160)

        fold = self._fold("backups", t("med_opt_backup"))
        self._line(fold, "shots_backup_dir", "med_opt_backup_dir")
        self._button(fold, "med_opt_pick", self.pick_folder, FIF.FOLDER)
        self._number(fold, "shots_backup_keep", "med_opt_keep", 999)
        self.lay.addStretch(1)
        self.sync()

    def value(self, key: str) -> Any:
        value = super().value(key)
        if key == "ssg_dir":
            return value or str(shot_guard.target({"ssg_dir": ""}))
        return value or str(MediaTools(self.win.live.engine).folder()) if key == "shots_backup_dir" else value

    def change(self, key: str, value: Any) -> None:
        if key in ("shots_backup_dir", "ssg_dir") and value == self.value(key):
            return
        super().change(key, value)
        if key in ("shots_show", "shots_sort", "shots_thumb_size", "workshop_show"):
            self.shown.emit()
        elif key in ("shots_all_accounts", "workshop_titles"):
            self.searched.emit()

    def pick_folder(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self.win, self.t("med_opt_backup_dir"), self.value("shots_backup_dir"))
        if chosen:
            self.change("shots_backup_dir", str(Path(chosen)))

    def pick_copies(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self.win, self.t("ssg_dir"), self.value("ssg_dir"))
        if chosen:
            self.change("ssg_dir", str(Path(chosen)))


class GameDialog(ToolDialog):
    """Which game do own pictures belong to?"""

    def __init__(self, win, games: list[tuple[str, str]], chosen: Callable[[str], None]) -> None:
        super().__init__(win, win.t("med_pick_game"), width=620, height=520)
        self.games, self.chosen = games, chosen
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(self.t("med_search"))
        self.search.textChanged.connect(lambda _x: self.show_games())
        self.viewLayout.addWidget(self.search)
        self.table = self.list((Column(self.t("med_col_game"), lambda g: g[1]),
                                Column("AppID", lambda g: g[0], 180, key=lambda g: int(g[0]), right=True)),
                               lambda g: g[0])
        self.table.activated.connect(self.take)
        self.button("med_add", self.take, primary=True)
        self.show_games()
        self.search.setFocus()

    def show_games(self) -> None:
        words = self.search.text().casefold().split()
        self.table.set_rows([g for g in self.games if all(w in f"{g[1]} {g[0]}".casefold() for w in words)])

    def take(self, game: Optional[tuple[str, str]] = None) -> None:
        rows = self.table.selected() or (self.table.model.rows() if len(self.table.model.rows()) == 1 else [])
        game = game or (rows[0] if rows else None)
        if game is None:
            self.status.setText(self.t("med_pick_first"))
            return
        self.done(0)
        self.chosen(game[0])


class BackupsDialog(ToolDialog):
    def __init__(self, win, tools: MediaTools, restore: Callable[[ml.Backup], None]) -> None:
        super().__init__(win, win.t("med_opt_backup"), width=760, height=460)
        t, name = self.t, tools.namer()
        self.tools, self.put_back = tools, restore
        self.table = self.list((
            Column(t("med_col_newest"), lambda b: when(b.created), 150, key=lambda b: b.created),
            Column(t("med_col_game"), lambda b: ", ".join(name(g) for g in b.games)),
            Column(t("med_col_count"), lambda b: num(t, b.files), 80, key=lambda b: b.files, right=True),
            Column(t("med_col_size"), lambda b: human_size(b.size), 100, key=lambda b: b.size, right=True)),
            lambda b: str(b.path))
        rows = ml.list_backups(tools.folder())
        self.table.set_rows(rows)
        self.status.setText("" if rows else t("med_no_backups"))
        self.button("med_restore", self.take, primary=True)
        self.button("med_folder", self.open_folder)

    def take(self) -> None:
        rows = self.table.selected()
        if not rows:
            self.status.setText(self.t("med_pick_first"))
            return
        self.done(0)
        self.put_back(rows[0])

    def open_folder(self) -> None:
        try:
            open_path(self.tools.folder())
        except OSError as exc:              # e.g. nothing was saved there yet
            self.status.setText(str(exc))


# -- the page -----------------------------------------------------------------------------------------------------------
class MediaPage(QWidget):
    progress = Signal(int, int)         # from the exporting thread

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("media")
        self.win, self.t = win, win.t
        self.tools = MediaTools(win.live.engine)
        self.report: Optional[ml.ShotReport] = None
        self.items: Optional[Workshop] = None
        self.busy = False
        self._again = False
        self.tab = SHOTS
        t = self.t

        outer = QHBoxLayout(self)
        outer.setContentsMargins(28, 20, 28, 16)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)
        top = QHBoxLayout()
        top.setSpacing(8)
        top.addWidget(TitleLabel(t("med_title"), self))
        top.addStretch(1)
        self.scan_btn = self._button(FIF.SYNC, "med_scan", self.scan)
        top.addWidget(self.scan_btn)
        self.panel_btn = ToggleButton(FIF.SETTING, plain(t("tab_settings")), self)
        self.panel_btn.setChecked(bool(win.settings.qt_media_panel))
        self.panel_btn.toggled.connect(self._panel_toggled)
        top.addWidget(self.panel_btn)
        root.addLayout(top)
        root.addWidget(self._caption(t("med_hint")))

        row = QHBoxLayout()
        row.setSpacing(8)
        self.tabs = SegmentedWidget(self)
        self.tabs.addItem(SHOTS, t("med_tab_shots"), lambda: self.set_tab(SHOTS))
        self.tabs.addItem(WORKSHOP, t("med_tab_workshop"), lambda: self.set_tab(WORKSHOP))
        self.tabs.setCurrentItem(SHOTS)
        row.addWidget(self.tabs)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("med_search"))
        self.search.textChanged.connect(lambda _x: self.render_rows())
        row.addWidget(self.search, 1)
        row.addWidget(ZoomBar(win, self))
        root.addLayout(row)

        self.games = ListTable((
            Column(t("med_col_game"), lambda r: r.name),
            Column(t("med_col_count"), lambda r: num(t, r.count), 70, key=lambda r: r.count, right=True),
            Column(t("med_col_size"), lambda r: human_size(r.size), 84, key=lambda r: r.size, right=True),
            Column(t("med_col_newest"), lambda r: when(r.newest, False), 96, key=lambda r: r.newest)),
            lambda r: r.game, t, self, search=False, multi=True)
        self.gallery = Gallery(self)
        self.split = QSplitter(Qt.Orientation.Horizontal, self)
        self.split.setChildrenCollapsible(False)
        self.split.addWidget(self.games)
        self.split.addWidget(self.gallery)
        self.split.setStretchFactor(0, 2)
        self.split.setStretchFactor(1, 3)
        self.workshop = ListTable((
            Column(t("med_col_item"), lambda i: i.title or i.item),
            Column(t("med_col_game"), lambda i: self.tools.namer()(i.appid), 190),
            Column(t("med_col_size"), lambda i: human_size(i.size) if i.size else "", 84, key=lambda i: i.size, right=True),
            Column(t("med_col_updated"), lambda i: when(i.updated, False), 100, key=lambda i: i.updated),
            Column(t("med_col_subs"), lambda i: num(t, i.subscribers) if i.subscribers else "", 100,
                   key=lambda i: i.subscribers, right=True),
            Column(t("med_col_state"), lambda i: t(f"med_state_{i.state}"), 190,
                   color=lambda i: STATE_COLORS.get(i.state, ""))),
            lambda i: (str(i.library), i.appid, i.item), t, self, search=False, multi=True)
        self.games.table.selectionModel().selectionChanged.connect(lambda *_a: self.render_pictures())
        self.gallery.activated_shot.connect(lambda s: self.act(self.win.settings.shots_double, [s]))
        self.gallery.customContextMenuRequested.connect(self._picture_menu)
        self.games.menu.connect(lambda r, pos: self._game_menu(r).exec(pos))
        self.workshop.activated.connect(lambda i: self.act_item(self.win.settings.workshop_double, i))
        self.workshop.menu.connect(lambda i, pos: self._item_menu(i).exec(pos))
        root.addWidget(self.split, 1)
        root.addWidget(self.workshop, 1)
        for made in (self.games, self.workshop):
            win.sizes.add("media", self, made.room, made.table)

        self.bars = {SHOTS: QWidget(self), WORKSHOP: QWidget(self)}
        for tab, parts in {
            SHOTS: ((FIF.PHOTO, "med_open", lambda: self.act("open")), (FIF.FOLDER, "med_folder", lambda: self.act("folder")),
                    (FIF.SAVE_AS, "med_export", self.export), (FIF.ADD, "med_add", self.add),
                    (FIF.DELETE, "med_delete", self.delete), (FIF.HISTORY, "med_backups", self.show_backups),
                    (FIF.CLOUD, "med_steam", lambda: webbrowser.open(ml.STEAM_SHOTS_URL))),
            WORKSHOP: ((FIF.GLOBE, "med_web", lambda: self.act_item("web")),
                       (FIF.GAME, "med_in_steam", lambda: self.act_item("steam")),
                       (FIF.FOLDER, "med_folder", lambda: self.act_item("folder")),
                       (FIF.TAG, "med_subs", lambda: self.act_item("subs")),
                       (FIF.PEOPLE, "med_own", lambda: webbrowser.open(ml.own_items_url())),
                       (FIF.DELETE, "med_clean", self.clean))}.items():
            lay = FlowLayout(self.bars[tab])
            lay.setContentsMargins(0, 0, 0, 0)
            lay.setHorizontalSpacing(8)
            lay.setVerticalSpacing(6)
            for i, (icon, key, fn) in enumerate(parts):
                lay.addWidget(self._button(icon, key, fn, primary=i == 0))
            root.addWidget(self.bars[tab])
        self.status = self._caption("")
        root.addWidget(self.status)

        outer.addLayout(root, 1)
        self.panel = MediaPanel(self, win)
        self.panel.setVisible(self.panel_btn.isChecked())
        self.room = RoomForList(self, self.panel, self.panel_btn)
        self.panel.shown.connect(self._look_changed)
        self.panel.searched.connect(self._rescan)
        outer.addWidget(self.panel)
        self.progress.connect(lambda done, total: self.status.setText(f"{t('med_loading')} {done} / {total}"))
        win.live.library.connect(lambda _games: self.render_rows())
        self.apply_look()
        self.set_tab(SHOTS)

    # -- building blocks -----------------------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any], primary: bool = False) -> PushButton:
        btn = (PrimaryPushButton if primary else PushButton)(icon, mnemonic_safe(self.t(key)), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def _menu(self, *parts: tuple[Any, str, Callable[[], Any]]) -> RoundMenu:
        menu = RoundMenu(parent=self)
        for icon, key, fn in parts:
            action = Action(icon, mnemonic_safe(self.t(key)), menu)
            action.triggered.connect(lambda *_a, f=fn: f())
            menu.addAction(action)
        return menu

    def delegates(self) -> tuple:
        return (self.games.table.scrollDelagate, self.gallery.scrollDelegate, self.workshop.table.scrollDelagate,
                self.panel.scrollDelagate)

    @property
    def table(self):
        return (self.games if self.tab == SHOTS else self.workshop).table

    def apply_look(self) -> None:
        s = self.win.settings
        self.games.apply_look(s)
        self.workshop.apply_look(s)
        apply_scrolling(s, self.gallery.scrollDelegate, self.gallery)
        self.gallery.pictures.set_width(s.shots_thumb_size)
        self.panel.apply_look()

    def _look_changed(self) -> None:
        self.gallery.pictures.set_width(self.win.settings.shots_thumb_size)
        self.render_rows()

    def _panel_toggled(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.win.set_option("qt_media_panel", bool(on))

    def set_tab(self, tab: str) -> None:
        self.tab = tab
        self.tabs.setCurrentItem(tab)
        self.split.setVisible(tab == SHOTS)
        self.workshop.setVisible(tab == WORKSHOP)
        for name, bar in self.bars.items():
            bar.setVisible(name == tab)
        self.render_rows()
        self._first_look()

    # -- reading -------------------------------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.panel.sync()
        self.render_rows()
        self._first_look()

    def _first_look(self) -> None:
        missing = self.report is None if self.tab == SHOTS else self.items is None
        if self.isVisible() and missing and self.win.settings.shots_autoscan:
            self.scan()

    def _rescan(self) -> None:
        if (self.report if self.tab == SHOTS else self.items) is not None or self.busy:
            self.scan()

    def forget(self) -> None:
        """Another Steam account: its pictures are read when the page is looked at."""
        self.report = self.items = None
        self.render_rows()
        self._first_look()

    def scan(self) -> None:
        """Read the folders behind the open tab."""
        if self.busy:
            self._again = True
            return
        tab = self.tab
        self._work(self.tools.shots if tab == SHOTS else self.tools.workshop, lambda answer: self._read(tab, answer))

    def _read(self, tab: str, answer: Any) -> None:
        if tab == SHOTS:
            self.report = answer
        else:
            self.items = answer
        self.render_rows()
        if tab == SHOTS and answer.problems:
            tell(self.win, self.t("med_err_index", detail=answer.problems[0]), error=True)
        elif tab == WORKSHOP and answer.problem:
            tell(self.win, answer.problem, error=True)

    def _work(self, work: Callable[[], Any], done: Callable[[Any], None]) -> None:
        """One job at a time on a helper thread; errors become a sentence for the person."""
        if self.busy:
            self.status.setText(self.t("med_loading"))
            return
        self.busy, self._again = True, False
        self.scan_btn.setEnabled(False)
        self.status.setText(self.t("med_loading"))

        def finish(answer: Any) -> None:
            self.busy = False
            self.scan_btn.setEnabled(True)
            self.render_rows()
            if isinstance(answer, Exception):
                text = self.tools.explain(answer)
                self.status.setText(text)
                tell(self.win, text, error=True)
            else:
                done(answer)
            if self._again:
                self.scan()
            else:
                self._first_look() if not isinstance(answer, Exception) else None

        in_background(self, work, finish)

    # -- rows -------------------------------------------------------------------------------------------------------------
    def _hit(self, *texts: str) -> bool:
        words, text = self.search.text().casefold().split(), " ".join(texts).casefold()
        return all(w in text for w in words)

    def _gone(self) -> frozenset[str]:
        """The folder names of hidden games (v3.2.2)."""
        return frozenset(map(str, hidden_games.gone(self.win.settings, hidden_games.FILES)))

    def shots(self) -> list[ml.Shot]:
        """What the options and the search box leave over."""
        s, name, gone = self.win.settings, self.tools.namer(), self._gone()
        return [x for x in ml.pick(self.report.shots if self.report else (), s.shots_show, s.shots_sort)
                if str(x.game) not in gone and self._hit(name(x.game), x.game, x.path.name, x.caption)]

    def render_rows(self) -> None:
        if not self.isVisible():
            return
        t, name, gone = self.t, self.tools.namer(), self._gone()
        if self.tab == SHOTS:
            shots = self.shots()
            rows = ml.by_game(shots, name)
            self.games.set_rows(rows)
            self.render_pictures(shots)
            text = t("med_sum_shots", n=num(t, len(shots)), size=human_size(sum(s.size for s in shots)),
                     u=num(t, sum(s.uploaded for s in shots)), g=num(t, len(rows))) if self.report else ""
        else:
            items = [i for i in ml.pick_items(self.items.items if self.items else (), self.win.settings.workshop_show)
                     if str(i.appid) not in gone and self._hit(i.title, i.item, name(i.appid), str(i.appid))]
            self.workshop.set_rows(items)
            text = t("med_sum_items", n=num(t, len(items)), size=human_size(sum(i.size for i in items)),
                     o=num(t, sum(i.state == ml.W_OUTDATED for i in items)),
                     r=num(t, sum(i.state == ml.W_ORPHAN for i in items))) if self.items else ""
        if not self.busy:
            self.status.setText(text)

    def render_pictures(self, shots: Optional[list[ml.Shot]] = None) -> None:
        """Pictures of the chosen games, or of all of them if none is chosen."""
        chosen = {r.game for r in self.games.selected()}
        shots = self.shots() if shots is None else shots
        self.gallery.pictures.set_shots([s for s in shots if not chosen or s.game in chosen])

    def picked(self) -> list[ml.Shot]:
        """Chosen pictures, otherwise every picture of the chosen games."""
        return self.gallery.selected() or (list(self.gallery.pictures.shots) if self.games.selected() else [])

    def _picture_menu(self, pos) -> None:
        if self.gallery.selected():
            self._menu((FIF.PHOTO, "med_open", lambda: self.act("open")), (FIF.FOLDER, "med_folder", lambda: self.act("folder")),
                       (FIF.SAVE_AS, "med_export", self.export), (FIF.DELETE, "med_delete", self.delete)
                       ).exec(self.gallery.viewport().mapToGlobal(pos))

    def _game_menu(self, row: ml.GameShots) -> RoundMenu:
        return self._menu((FIF.FOLDER, "med_folder", lambda: self.act("folder", row.shots)),
                          (FIF.SAVE_AS, "med_export", self.export), (FIF.ADD, "med_add", lambda: self.add(row.game)),
                          (FIF.DELETE, "med_delete", self.delete))

    def _item_menu(self, item: ml.WorkshopItem) -> RoundMenu:
        return self._menu(*((icon, key, lambda n=name: self.act_item(n, item)) for icon, key, name in (
            (FIF.GLOBE, "med_web", "web"), (FIF.GAME, "med_in_steam", "steam"), (FIF.FOLDER, "med_folder", "folder"),
            (FIF.TAG, "med_subs", "subs"))))

    # -- screenshots --------------------------------------------------------------------------------------------------------
    def act(self, action: str, shots: Optional[list[ml.Shot]] = None) -> None:
        """open | folder | steam"""
        if action == "steam":
            webbrowser.open(ml.STEAM_SHOTS_URL)
            return
        shots = shots or self.picked()
        if not shots:
            self.status.setText(self.t("med_pick_first"))
            return
        target = shots[0].path if action == "open" else shots[0].path.parent
        if target.exists():
            open_path(target)

    def export(self) -> None:
        shots, t = self.picked(), self.t
        if not shots:
            self.status.setText(t("med_pick_first"))
            return
        if self.win.settings.shots_export_kind == "zip":
            start = str(Path.home() / f"Steam-Screenshots-{time.strftime('%Y-%m-%d')}.zip")
            path, _kind = QFileDialog.getSaveFileName(self.win, plain(t("med_opt_export")), start, "ZIP (*.zip)")
            if path and not path.lower().endswith(".zip"):
                path += ".zip"
        else:
            path = QFileDialog.getExistingDirectory(self.win, plain(t("med_opt_export")), str(Path.home()))
        if not path:
            return
        target = Path(path)
        self._work(lambda: self.tools.export(shots, target, self._progress), lambda out: self._finished(
            out, t("med_exported", n=num(t, out.done), size=human_size(out.size), path=str(target))))

    def _progress(self, done: int, total: int) -> None:
        with contextlib.suppress(RuntimeError):     # the window was closed meanwhile
            self.progress.emit(done, total)

    def _finished(self, out: ml.Outcome, text: str, again: bool = False) -> None:
        if again:
            self.scan()
        tell(self.win, text)
        if out.problems:
            tell(self.win, self.t("med_failed", n=len(out.problems), detail=out.problems[0]), error=True)

    def delete(self) -> None:
        shots, t = self.picked(), self.t
        if not shots:
            self.status.setText(t("med_pick_first"))
            return
        size = human_size(sum(s.size for s in shots))
        if not ask(self.win, t("med_ask_delete", n=num(t, len(shots)), size=size, u=num(t, sum(s.uploaded for s in shots))),
                   t("med_title")):
            return
        self._work(lambda: self.tools.delete(shots), lambda out: self._finished(
            out, t("med_deleted", n=num(t, out.done), size=human_size(out.size), path=str(out.backup or "–")), True))

    def show_backups(self) -> None:
        BackupsDialog(self.win, self.tools, self.restore).exec()

    def restore(self, backup: ml.Backup) -> None:
        t = self.t
        if ask(self.win, t("med_ask_restore", n=num(t, backup.files), date=when(backup.created)), t("med_title")):
            self._work(lambda: self.tools.restore(backup), lambda out: self._finished(
                out, t("med_restored", n=num(t, out.done), s=num(t, out.skipped)), True))

    def add(self, game: str = "") -> None:
        kinds = " ".join(f"*{s}" for s in ml.PICTURE_SUFFIXES)
        paths, _kind = QFileDialog.getOpenFileNames(self.win, plain(self.t("med_add")), "", f"({kinds})")
        if not paths:
            return
        chosen = self.games.selected()
        game = game or (chosen[0].game if len(chosen) == 1 else "")
        if game:
            self.add_to(game, [Path(p) for p in paths])
            return
        self._work(self.tools.targets, lambda games: GameDialog(
            self.win, [g for g in games if g[0] not in self._gone()], lambda g: self.add_to(g, [Path(p) for p in paths])).exec())

    def add_to(self, game: str, pictures: list[Path]) -> None:
        self._work(lambda: self.tools.add(pictures, game, encode_picture), lambda out: self._finished(
            out, self.t("med_added", n=num(self.t, out.done)), True))

    # -- Workshop --------------------------------------------------------------------------------------------------------------
    def act_item(self, action: str, item: Optional[ml.WorkshopItem] = None) -> None:
        """web | steam | folder | subs"""
        rows = self.workshop.selected()
        item = item or (rows[0] if rows else None)
        if item is None:
            self.status.setText(self.t("med_pick_first"))
        elif action == "folder":
            if item.folder.is_dir():
                open_path(item.folder)
            else:
                self.status.setText(self.t("med_state_missing"))
        else:
            webbrowser.open({"web": item.url, "steam": item.steam_url}.get(action) or ml.subscriptions_url(item.appid))

    def clean(self) -> None:
        t, name = self.t, self.tools.namer()
        orphans = [i for i in (self.items.items if self.items else ()) if i.state == ml.W_ORPHAN]
        chosen = {(i.library, i.appid) for i in self.workshop.selected()}
        if any((i.library, i.appid) in chosen for i in orphans):    # chosen leftovers only, otherwise all of them
            orphans = [i for i in orphans if (i.library, i.appid) in chosen]
        if not orphans:
            self.status.setText(t("med_nothing"))
            return
        games = sorted({name(i.appid) for i in orphans}, key=str.casefold)
        listed = "\n".join(games[:12]) + ("\n…" if len(games) > 12 else "")
        if ask(self.win, t("med_ask_clean", n=num(t, len(games)), size=human_size(sum(i.size for i in orphans)),
                           games=listed), t("med_title")):
            self._work(lambda: self.tools.clean(orphans), lambda out: self._finished(
                out, t("med_cleaned", n=num(t, out.done), size=human_size(out.size)), True))
