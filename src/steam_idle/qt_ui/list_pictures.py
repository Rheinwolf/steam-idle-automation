"""The game pictures of the lists: finding them in the background, ready to paint.

They all lie in the picture database (:mod:`steam_idle.store_pictures`), the same for every window.

:class:`Pictures` belongs to the window. The list asks for a picture while painting and gets it
at once or not at all. Files are read and made small outside the window thread: first those of the
visible rows, then ahead for the whole library (v1.7.2). The internet is only asked when the list
stands still, and slowly for the rest of the library.
"""
from __future__ import annotations

import threading
import time
from collections import OrderedDict, deque
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Union

from PySide6.QtCore import QObject, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QImage, QImageReader, QPixmap

from .. import config as cfg, pictures as gp, store_pictures as sp
from .rows import FIRST_DEMO_APPID

RATIO = 460 / 215


def read_picture(source: Union[Path, bytes], size: QSize) -> QImage:
    """The picture filling ``size``; a null image when the file is damaged. Works in any thread.

    Never hand Qt a ``QBuffer`` or ``QFile`` made in Python here (v4.0.5). Qt asks its picture formats one thread at
    a time, and for every byte of such a device it needs Python. If the window holds Python meanwhile and waits for
    its own turn with a picture, both wait for ever.
    """
    if isinstance(source, bytes):
        image = QImage.fromData(source)
    else:
        reader = QImageReader(str(source))
        reader.setDecideFormatFromContent(True)      # SteamGridDB also has PNG, the name always ends in .jpg
        full = reader.size()
        if full.isValid():                           # JPEG can leave out what is not needed: many times faster
            reader.setScaledSize(full.scaled(size * 2, Qt.AspectRatioMode.KeepAspectRatioByExpanding).boundedTo(full))
        image = reader.read()
    if image.isNull():
        return image
    image = image.scaled(size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
    left, top = (image.width() - size.width()) // 2, (image.height() - size.height()) // 2
    return image.copy(left, top, size.width(), size.height())


class Reader:
    """Reads the pictures from the database on its own thread, those on the screen first.

    Up to v1.7.1 the thread that waits for downloads did this as well: one slow answer from Steam and the
    pictures lying on the disk had to wait with it.
    """
    BATCH = 12

    def __init__(self, deliver: Callable[[int, list], None], missing: Callable[[list[int], bool], None],
                 archive: Callable[[int], Optional[bytes]] = lambda _appid: None,
                 damaged: Optional[set[int]] = None) -> None:
        self._deliver, self._missing, self._archive = deliver, missing, archive
        self.damaged = damaged if damaged is not None else set()     # in the database, but not a picture
        self._wake = threading.Condition()
        self._first: deque[int] = deque()            # on the screen
        self._fresh: deque[int] = deque()            # just downloaded
        self._later: deque[int] = deque()            # the rest of the library
        self._lost: list[int] = []                   # on the screen, but not on the disk
        self._round = 0                              # rises with every new set of visible rows
        self._look = False                           # also search for those that are not on the disk
        self._job: tuple = (None, 0, QSize())        # folder, generation, size
        self._thread: Optional[threading.Thread] = None
        self._closed = False

    def _change(self, job: tuple) -> None:
        self._job = job
        if self._thread is None and not self._closed:
            self._thread = threading.Thread(target=self._run, name="picture-reader", daemon=True)
            self._thread.start()
        self._wake.notify()

    def show(self, appids: Iterable[int], job: tuple, look: bool) -> None:
        with self._wake:
            self._first, self._look, self._lost = deque(appids), look, []
            self._round += 1
            self._change(job)

    def one_more(self, appid: int) -> None:
        with self._wake:
            self._fresh.append(appid)
            self._wake.notify()

    def rest(self, appids: Iterable[int], job: tuple) -> None:
        with self._wake:
            self._later = deque(appids)
            self._change(job)

    @staticmethod
    def _state(file: Path) -> Optional[tuple]:
        try:
            info = file.stat()
        except OSError:
            return None                              # not there
        return info.st_mtime_ns, info.st_size

    def _drop_damaged(self, file: Path, before: Optional[tuple]) -> None:
        """Loaded again next time. A download that arrived while we were looking is not ours to delete."""
        try:
            if before is not None and self._state(file) == before:
                file.unlink(missing_ok=True)
        except OSError:
            pass

    def close(self) -> None:
        with self._wake:
            self._closed = True
            self._wake.notify()
        if self._thread is not None:
            self._thread.join(timeout=1.0)

    def _all_lost(self, gone: list[int], turn: int) -> list[int]:
        """Everything missing on the screen, once its last picture was read."""
        with self._wake:
            if turn != self._round or not self._look:
                return []
            self._lost += gone
            if self._first:
                return []
            lost, self._lost = self._lost, []
            return lost

    def _run(self) -> None:
        while True:
            with self._wake:
                while not self._closed and not self._first and not self._fresh and not self._later:
                    self._wake.wait()
                if self._closed:
                    return
                source = self._first or self._fresh or self._later
                urgent, ahead, turn = source is self._first, source is self._later, self._round
                batch = [source.popleft() for _ in range(min(self.BATCH, len(source)))]
                folder, generation, size = self._job
            made, gone = [], []
            for appid in batch:
                body = self._archive(appid) if appid not in self.damaged else None
                image = read_picture(body, size) if body is not None else QImage()
                if body is not None and image.isNull():
                    self.damaged.add(appid)
                if image.isNull():                   # a single file from before v2.1.4, not taken over yet?
                    file = folder / f"{appid}.jpg"
                    before = self._state(file)
                    if before is not None:
                        image = read_picture(file, size)
                        if image.isNull():
                            self._drop_damaged(file, before)
                if image.isNull():
                    gone.append(appid)
                else:
                    made.append((appid, image))
            if made:
                self._deliver(generation, made)
            if urgent:
                # Told once for the whole screen: a new list of wishes replaces the one before.
                gone = self._all_lost(gone, turn)
            if gone and (urgent or ahead):
                self._missing(gone, urgent)
            if ahead:
                time.sleep(0.002)                    # reading ahead never gets in the way of the window


class Pictures(QObject):
    changed = Signal()                               # new pictures can be painted
    _ready = Signal(int, list)                       # generation, [(game, picture)] (from the reader's thread)
    _gone = Signal(list, bool)                       # games without a file, are they on the screen?
    FILL_AFTER_MS = 15_000                           # missing pictures of the whole library: not right at the start

    def __init__(self, settings, log: Callable[[str], None], parent=None, opener=None,
                 archive: Any = None) -> None:
        """``archive``: :class:`steam_idle.store_pictures.StorePictures`, whose database keeps the pictures."""
        super().__init__(parent)
        if archive is None:
            alone = sp.Archive(Path(cfg.CACHE_DIR) / sp.FILE_NAME)
            self._store = gp.Store(lambda: alone, Path(cfg.CACHE_DIR) / gp.FOLDER)
            read = alone.read
        else:
            self._store, read = archive.lists(), archive.read
        self.settings, self._log, self._opener = settings, log, opener
        self._made: OrderedDict[int, QPixmap] = OrderedDict()
        self._size, self._ratio = QSize(56, 26), 1.0
        self._generation = 0                         # rises with the size: late pictures of the old size are dropped
        self._finder: Optional[gp.Finder] = None
        self._reader = Reader(self._deliver, self._tell_gone, read, self._store.damaged)
        self._library: tuple[int, ...] = ()
        self._gaps: dict[int, None] = {}             # games of the library without a file
        self._ready.connect(self._keep, Qt.ConnectionType.QueuedConnection)
        self._gone.connect(self._search, Qt.ConnectionType.QueuedConnection)
        self._fill_timer = QTimer(self, singleShot=True, interval=self.FILL_AFTER_MS)
        self._fill_timer.timeout.connect(self._fill)
        self._load_timer = QTimer(self, singleShot=True, interval=300)
        self._load_timer.timeout.connect(self._preload)

    @property
    def on(self) -> bool:
        return bool(self.settings.pic_library)

    @property
    def on_in_store(self) -> bool:
        """In the lists of the Store search and Free Packages."""
        return bool(self.settings.pic_store_lists)

    @property
    def store(self) -> gp.Store:
        return self._store

    @property
    def finder(self) -> gp.Finder:
        """Made at first use."""
        if self._finder is None:
            extra = {"opener": self._opener} if self._opener else {}
            self._finder = gp.Finder(self._store, gp.options_from(self.settings), self.settings.sgdb_key,
                                     self._reader.one_more, log=self._log, **extra)
        return self._finder

    def _job(self) -> tuple:
        self._store.old_folder = Path(cfg.CACHE_DIR) / gp.FOLDER     # the caches can move while the app runs
        return self._store.old_folder, self._generation, self._size * self._ratio

    def configure(self) -> None:
        """The settings changed."""
        if self._finder is not None:
            self._finder.configure(gp.options_from(self.settings), self.settings.sgdb_key)
            if not self.settings.qt_pic_prefetch or not self.on:
                self._finder.fill_up(())
        self._load_timer.start()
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
        self._load_timer.start()

    @property
    def room(self) -> int:
        """How many pictures of the present size fit into the memory set aside for them."""
        one = max(1, round(self._size.width() * self._size.height() * self._ratio * self._ratio * 4))
        return max(200, max(16, min(8192, int(self.settings.qt_pic_memory_mb))) * 1024 * 1024 // one)

    def get(self, appid: int) -> Optional[QPixmap]:
        pix = self._made.get(appid)
        if pix is not None:
            self._made.move_to_end(appid)
        return pix

    def want(self, appids: Iterable[int], look: bool = True) -> None:
        """These games are on the screen. ``look``: search for those that are not on the disk."""
        if self.on or self.on_in_store:
            self._reader.show([a for a in appids if a not in self._made and 0 < a < FIRST_DEMO_APPID], self._job(), look)

    def library(self, appids: Iterable[int]) -> None:
        """All games of the list, in its order: read ahead so that scrolling finds its pictures ready."""
        new = tuple(a for a in appids if 0 < a < FIRST_DEMO_APPID)
        if not set(new) <= set(self._library):       # the two views show parts of the same library
            self._library = new
            self._load_timer.start()

    def _preload(self) -> None:
        if not self.on or not self._library:
            return
        self._gaps.clear()
        if self.settings.qt_pic_preload:
            self._reader.rest([a for a in self._library if a not in self._made][:self.room], self._job())
        if self.settings.qt_pic_prefetch:
            self._fill_timer.start()

    def _fill(self) -> None:
        if self.on and self.settings.qt_pic_prefetch:
            # without reading ahead nobody has looked for the files yet: the finder does it itself
            unread = self._library[self.room:] if self.settings.qt_pic_preload else self._library
            self.finder.fill_up((*self._gaps, *unread))

    def _deliver(self, generation: int, made: list) -> None:
        """Called in the reader's thread."""
        try:
            self._ready.emit(generation, made)
        except RuntimeError:                         # the window is already gone
            pass

    def _tell_gone(self, appids: list[int], visible: bool) -> None:
        try:
            self._gone.emit(appids, visible)
        except RuntimeError:
            pass

    def _search(self, appids: list[int], visible: bool) -> None:
        if not (self.on or visible and self.on_in_store):
            return
        if visible:
            self.finder.want(appids)
        else:
            self._gaps.update(dict.fromkeys(appids))
            if self.settings.qt_pic_prefetch:
                self._fill_timer.start()             # again from the start: a slow disk is not finished yet

    def _keep(self, generation: int, made: list) -> None:
        if generation != self._generation:
            return
        for appid, image in made:
            pix = QPixmap.fromImage(image)
            pix.setDevicePixelRatio(self._ratio)
            self._made[appid] = pix
        room = self.room
        while len(self._made) > room:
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
        self._load_timer.start()
        self.changed.emit()

    def deleted(self) -> None:
        """All pictures were deleted: show none that is only left in memory."""
        self._store.damaged.clear()
        self._forget()
        self.changed.emit()

    def stop(self) -> None:
        self._fill_timer.stop()
        self._load_timer.stop()
        self._reader.close()
        if self._finder is not None:
            self._finder.close()


class VisibleRows(QObject):
    """Tells :class:`Pictures` which games a table shows. The internet is only asked once it stands still."""

    def __init__(self, table, pictures: Pictures, appid_of: Callable[[int], Optional[int]],
                 scrolling: Callable[[], bool]) -> None:
        super().__init__(table)
        self.mates: tuple["VisibleRows", ...] = ()      # other tables on the same page: a wish replaces the one before
        self.table, self.pictures, self._appid_of, self._scrolling = table, pictures, appid_of, scrolling
        self._timer = QTimer(self, singleShot=True, interval=15)       # from the disk
        self._timer.timeout.connect(lambda: self._tell(False))
        self._rest = QTimer(self, singleShot=True, interval=120)       # from the internet
        self._rest.timeout.connect(lambda: self._tell(True))
        pictures.changed.connect(table.viewport().update)

    def painted_without(self) -> None:
        """A row was painted that has no picture yet."""
        if not self._timer.isActive() and not self._rest.isActive():
            self._timer.start()
            self._rest.start()

    def _tell(self, look: bool) -> None:
        if not self.table.isVisible():
            return
        if look and self._scrolling():
            self._rest.start()
            look = False
        wanted = [a for table in (self, *self.mates) for a in table.on_screen()]
        if wanted:
            self.pictures.want(wanted, look)

    def on_screen(self) -> list[int]:
        """The games of the rows that can be seen."""
        if not self.table.isVisible():
            return []
        top, bottom = self.table.rowAt(0), self.table.rowAt(self.table.viewport().height() - 1)
        count = self.table.model().rowCount()
        if top < 0 or not count:
            return []
        rows = range(top, (bottom if bottom >= 0 else count - 1) + 1)
        return [a for a in map(self._appid_of, rows) if a]
