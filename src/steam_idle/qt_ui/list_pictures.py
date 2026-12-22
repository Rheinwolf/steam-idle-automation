"""The game pictures of the library list: finding them in the background, ready to paint.

:class:`Pictures` belongs to the window. The list asks for a picture while painting and gets it
at once or not at all; the missing ones of the visible rows are looked for when the list stands
still. Files are read and made small outside the window thread, so scrolling stays smooth.
"""
from __future__ import annotations

from collections import OrderedDict
from pathlib import Path
from typing import Callable, Iterable, Optional

from PySide6.QtCore import QObject, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QImage, QImageReader, QPixmap

from .. import config as cfg, pictures as gp
from .rows import FIRST_DEMO_APPID

RATIO = 460 / 215


def read_picture(file: Path, size: QSize) -> QImage:
    """The picture filling ``size``; a null image when the file is damaged. Works in any thread."""
    reader = QImageReader(str(file))
    reader.setDecideFormatFromContent(True)          # SteamGridDB also has PNG, the name always ends in .jpg
    image = reader.read()
    if image.isNull():
        return image
    image = image.scaled(size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
    left, top = (image.width() - size.width()) // 2, (image.height() - size.height()) // 2
    return image.copy(left, top, size.width(), size.height())


class Pictures(QObject):
    KEEP = 1500                                      # finished pictures in memory, about 7 MB at normal size
    changed = Signal()                               # new pictures can be painted
    _ready = Signal(int, int, QImage)                # game, generation, picture (from the finder's threads)

    def __init__(self, settings, log: Callable[[str], None], parent=None, opener=None) -> None:
        super().__init__(parent)
        self.settings, self._log, self._opener = settings, log, opener
        self._made: OrderedDict[int, QPixmap] = OrderedDict()
        self._size, self._ratio = QSize(56, 26), 1.0
        self._generation = 0                         # rises with the size: late pictures of the old size are dropped
        self._asked: tuple[int, ...] = ()
        self._finder: Optional[gp.Finder] = None
        self._ready.connect(self._keep, Qt.ConnectionType.QueuedConnection)

    @property
    def on(self) -> bool:
        return bool(self.settings.pic_library)

    @property
    def store(self) -> gp.Store:
        return self.finder.store

    @property
    def finder(self) -> gp.Finder:
        """Made at first use, and again when the cache folder moved."""
        old = self._finder
        if old is None or old.store.folder != Path(cfg.CACHE_DIR) / gp.FOLDER:
            if old is not None:
                old.close()
            extra = {"opener": self._opener} if self._opener else {}
            self._finder = gp.Finder(gp.Store(cfg.CACHE_DIR), gp.options_from(self.settings), self.settings.sgdb_key,
                                     self._found, log=self._log, **extra)
            self._asked = ()
        return self._finder

    def configure(self) -> None:
        """The settings changed."""
        if self._finder is not None:
            self._finder.configure(gp.options_from(self.settings), self.settings.sgdb_key)
        self._asked = ()
        self.changed.emit()

    def set_size(self, height: int, ratio: float) -> int:
        """Height in the list; returns the width."""
        size = QSize(round(height * RATIO), height)
        if size != self._size or ratio != self._ratio:
            self._size, self._ratio = size, ratio
            self._forget()
        return size.width()

    def _forget(self) -> None:
        self._generation += 1
        self._made.clear()
        self._asked = ()

    def get(self, appid: int) -> Optional[QPixmap]:
        pix = self._made.get(appid)
        if pix is not None:
            self._made.move_to_end(appid)
        return pix

    def want(self, appids: Iterable[int]) -> None:
        """These games are on the screen."""
        if not self.on:
            return
        missing = tuple(a for a in appids if a not in self._made and 0 < a < FIRST_DEMO_APPID)
        if missing != self._asked:
            self._asked = missing
            self.finder.want(missing)

    def _found(self, appid: int) -> None:
        """Called in a thread of the finder."""
        generation, finder = self._generation, self._finder
        if finder is None:
            return
        file, size = finder.store.path(appid), self._size * self._ratio
        image = read_picture(file, size)
        if image.isNull():
            file.unlink(missing_ok=True)             # damaged: loaded again next time
            return
        self._ready.emit(appid, generation, image)

    def _keep(self, appid: int, generation: int, image: QImage) -> None:
        if generation != self._generation:
            return
        pix = QPixmap.fromImage(image)
        pix.setDevicePixelRatio(self._ratio)
        self._made[appid] = pix
        while len(self._made) > self.KEEP:
            self._made.popitem(last=False)
        self.changed.emit()

    def author(self, appid: int) -> str:
        """Who made the picture, for those from SteamGridDB."""
        if not self.on or appid not in self._made:
            return ""
        note = self.store.note(appid)
        return str(note.get("by") or "?") if note.get("src") == gp.SRC_SGDB else ""

    def search_again(self) -> None:
        self.finder.retry()
        self._asked = ()
        self.changed.emit()

    def clear(self) -> int:
        count = self.store.clear()
        self._forget()
        self.changed.emit()
        return count

    def stop(self) -> None:
        if self._finder is not None:
            self._finder.close()


class VisibleRows(QObject):
    """Tells :class:`Pictures` which games a table shows, once it stands still."""

    def __init__(self, table, pictures: Pictures, appid_of: Callable[[int], Optional[int]],
                 scrolling: Callable[[], bool]) -> None:
        super().__init__(table)
        self.table, self.pictures, self._appid_of, self._scrolling = table, pictures, appid_of, scrolling
        self._timer = QTimer(self, singleShot=True, interval=120)
        self._timer.timeout.connect(self._tell)
        pictures.changed.connect(table.viewport().update)

    def painted_without(self) -> None:
        """A row was painted that has no picture yet."""
        if not self._timer.isActive():
            self._timer.start()

    def _tell(self) -> None:
        if not self.table.isVisible():
            return
        if self._scrolling():
            self._timer.start()
            return
        top, bottom = self.table.rowAt(0), self.table.rowAt(self.table.viewport().height() - 1)
        count = self.table.model().rowCount()
        if top < 0 or not count:
            return
        rows = range(top, (bottom if bottom >= 0 else count - 1) + 1)
        self.pictures.want(a for a in map(self._appid_of, rows) if a)
