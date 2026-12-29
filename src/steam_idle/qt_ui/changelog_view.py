"""The change log in a window (v1.7.1): versions on the left, their text on the right."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import QHBoxLayout, QListWidgetItem, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, ListWidget, PushButton, SearchLineEdit, TextBrowser, themeColor

from .. import changelog, config as cfg, updater, version_back
from .common import Reply, in_background, mnemonic_safe, plain

LIST_WIDTH = 250
LOOK_MS = 3 * 60 * 1000         # how often an open window looks whether a version is finished


class ChangelogView(QWidget):
    """``upto`` = the version that is offered; everything above the installed one counts as new.

    v2.2.0: ``fetch`` asks GitHub which versions are finished, ``go_back(version, view)`` changes to an older one.
    """

    def __init__(self, win, upto: str, releases: Iterable[updater.ReleaseInfo] = (), parent=None,
                 fetch: Optional[Callable[[], list[updater.ReleaseInfo]]] = None,
                 go_back: Optional[Callable[[str, "ChangelogView"], None]] = None) -> None:
        super().__init__(parent)
        self.win, self.t, self.releases = win, win.t, list(releases)
        self.upto = changelog.newest(self.releases, upto)
        self.fetch, self.go_back, self.picked = fetch, go_back, ""
        self.entries: list[changelog.Entry] = []
        self.offline = False
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(self.t("upd_log_search"))
        self.search.textChanged.connect(lambda _text: self.fill())
        self.list = ListWidget(self)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list.currentItemChanged.connect(lambda item, _old: self.show_item(item))
        self.text = TextBrowser(self)
        self.text.setOpenExternalLinks(True)
        colors = self.text.palette()
        colors.setColor(QPalette.ColorRole.Link, themeColor())      # plain blue is unreadable on dark
        self.text.setPalette(colors)
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        self.note.hide()
        side = QVBoxLayout()
        side.addWidget(self.search)
        side.addWidget(self.list, 1)
        self.again = PushButton(self.t("upd_log_rebuild"), self)        # v3.2.7
        self.again.setToolTip(self.t("upd_log_rebuild_tip"))
        self.again.clicked.connect(lambda _c=False: self.rebuild())
        side.addWidget(self.again)
        for part in (self.search, self.list, self.again):
            part.setFixedWidth(LIST_WIDTH)
        right = QVBoxLayout()
        right.addWidget(self.text, 1)
        self.back = PushButton("", self)        # what can be done with the version that is shown
        self.back.clicked.connect(lambda _c=False: self.go_back(self.picked, self))
        self.back.hide()
        self.said = CaptionLabel("", self)
        self.said.setWordWrap(True)
        below = QHBoxLayout()
        below.addWidget(self.back)
        below.addWidget(self.said, 1)
        right.addLayout(below)
        right.addWidget(self.note)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(10)
        lay.addLayout(side)
        lay.addLayout(right, 1)
        self.text.setPlainText(self.t("upd_log_loading"))
        self._load()
        self._look()

    def _load(self) -> None:
        """What the cache holds comes first, what is new a moment later. v2.3.9: neither is read in the
        window's own thread: it had to wait there whenever a big list was being saved."""
        settings, language, upto, releases = self.win.settings, self.t.language, self.upto, self.releases

        first = Reply(self, self.loaded)

        def work() -> changelog.Log:
            try:
                kept = changelog.stored(settings, upto, language, cfg.CACHE_DIR, releases)
            except Exception:  # noqa: BLE001 - then it is loaded
                kept = None
            if kept is not None:
                first.result.emit(kept)
            return changelog.read(settings, upto, language, cfg.CACHE_DIR, releases)

        in_background(self, work, self.loaded)

    # -- v3.2.7: throw the kept texts away and build them again ------------------------------------
    def rebuild(self) -> None:
        """Only the texts of the change log. The old ones go when the new ones are there, so nothing is lost offline."""
        settings, language, upto, releases = self.win.settings, self.t.language, self.upto, self.releases
        self.again.setEnabled(False)
        self.again.setText(mnemonic_safe(plain(self.t("upd_log_loading"))))
        in_background(self, lambda: changelog.read(settings, upto, language, cfg.CACHE_DIR, releases, fresh=True), self.rebuilt)

    def rebuilt(self, log: Any) -> None:
        self.again.setEnabled(True)
        self.again.setText(self.t("upd_log_rebuild"))
        good = isinstance(log, changelog.Log) and not log.offline
        if good or not self.entries:
            self.loaded(log)
        self.note.setText(self.t("upd_log_rebuilt" if good else "upd_log_rebuild_failed"))
        self.note.show()

    # -- v2.2.0: finished yet? -------------------------------------------------------------
    def _look(self) -> None:
        if self.fetch is not None:
            in_background(self, self.fetch, self.looked)

    def looked(self, releases: Any) -> None:
        """New answer of GitHub: marks change by themselves, a version that just came is added."""
        if isinstance(releases, list) and releases:
            self.releases, before = releases, self.upto
            self.upto = changelog.newest(releases, before)
            if self.upto != before or not self.entries:
                self._load()
            else:
                self._fill_again()
        if any(r.unfinished for r in self.releases):
            QTimer.singleShot(LOOK_MS, self, self._look)

    def loaded(self, log: Any) -> None:
        if isinstance(log, Exception):
            log = changelog.Log(changelog.with_releases([], self.releases, self.upto), True, True)
        same, self.entries = self.entries == log.entries, log.entries
        self.offline = log.offline
        if not same or not log.entries:
            self._fill_again()
        self._remark()

    def _remark(self) -> None:
        """v3.2.7: "in English" only where English is what one is looking at, not because of some other version."""
        item = self.list.currentItem()
        shown = set(item.data(Qt.ItemDataRole.UserRole)) if item is not None else set()
        note = "upd_log_offline" if self.offline else \
            "upd_log_english" if any(e.english for e in self.entries if e.version in shown) else ""
        self.note.setText(self.t(note) if note else "")
        self.note.setVisible(bool(note))

    def _fill_again(self) -> None:
        """New rows, but whoever is reading stays where they are."""
        item = self.list.currentItem() if self.list.currentRow() > 0 else None
        before = item.data(Qt.ItemDataRole.UserRole) if item is not None else None
        top = self.text.verticalScrollBar().value()
        self.fill()
        for row in range(self.list.count()):
            if before is not None and self.list.item(row).data(Qt.ItemDataRole.UserRole) == before:
                self.list.setCurrentRow(row)
        self.text.verticalScrollBar().setValue(top)

    def fill(self) -> None:
        """The versions that fit the search; "all new versions" on top when there are several."""
        if not self.entries:
            self.text.setPlainText(self.t("update_no_notes"))
            return
        words = self.search.text()
        found = [e for e in self.entries if changelog.matches(e, words)]
        new = [e for e in found if updater.is_newer(e.version)]
        self.list.blockSignals(True)
        self.list.clear()
        if len(new) > 1:
            self._add(self.t("upd_log_new", count=len(new)), new)
        for entry in found:
            self._add(f"v{entry.version}" + changelog.mark(entry.version, self.releases, self.t), [entry])
        self.list.blockSignals(False)
        if found:
            self.list.setCurrentRow(0)
            self.show_item(self.list.item(0))
        else:
            self.text.setPlainText(self.t("upd_log_empty"))
            self._offer("")
            self._remark()

    def _add(self, text: str, entries: list[changelog.Entry]) -> None:
        item = QListWidgetItem(text)
        item.setData(Qt.ItemDataRole.UserRole, [e.version for e in entries])
        item.setToolTip(entries[0].date if len(entries) == 1 else text)
        self.list.addItem(item)

    def show_item(self, item) -> None:
        if item is None:
            return
        wanted = set(item.data(Qt.ItemDataRole.UserRole))
        self.text.setMarkdown(changelog.markdown((e for e in self.entries if e.version in wanted),
                                                 self.t("upd_log_nothing"), self.t))
        self.text.verticalScrollBar().setValue(0)
        self._remark()
        self._offer(next(iter(wanted)) if len(wanted) == 1 else "")

    # -- v2.2.0: what can be done with this version -------------------------------------------
    def _offer(self, version: str) -> None:
        waits = [r.version for r in self.releases if r.unfinished]
        self.picked = version if self.go_back is not None and version_back.possible(version, unfinished=waits) else ""
        self.back.setVisible(bool(self.picked))
        self.said.setVisible(bool(self.picked))
        if self.picked:
            self.back.setText(mnemonic_safe(plain(self.t("vb_btn", version=version))))

    def say(self, text: str) -> None:
        self.said.setText(text)
        self.back.setEnabled(not text)
