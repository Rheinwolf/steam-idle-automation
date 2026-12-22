"""Settings block "Pictures of the whole Steam store": start with a measured estimate, progress, folder, delete."""
from __future__ import annotations

import contextlib
import io
from typing import Any

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, ProgressBar

from .. import config as cfg, store_pictures as sp
from ..cache_manager import describe_bytes
from ..engine_catalog import num
from ..engine_pictures import disk_text, estimate_text, state_text
from .common import ask, in_background, plain, show_path, tell
from .part_base import Part


class StorePicturesPart(Part):
    def build(self) -> None:
        self.start = self.button("spic_start", self._measure, FIF.DOWNLOAD, primary=True)
        self.pause = self.button("spic_pause", lambda: self._set(spic_paused=True), FIF.PAUSE)
        self.go_on = self.button("spic_resume", lambda: self._set(spic_paused=False), FIF.PLAY)
        self.off = self.button("spic_stop", lambda: self._set(spic_on=False, spic_paused=False), FIF.CLOSE)
        self.remove = self.button("spic_delete", self._delete, FIF.DELETE)
        self.row(self.start, self.pause, self.go_on, self.off, self.remove)
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.lay.addWidget(self.bar)
        self.state = self.note()
        self.disk = self.note()
        self.row(self.button("storage_browse", self._browse, FIF.FOLDER_ADD),
                 self.button("cache_dir_default_btn", lambda: self._move("")),
                 self.button("storage_open", self._open, FIF.FOLDER), title=plain(self.t("spic_folder")))
        self.path = self.note()
        self._busy = False
        in_background(self, self.archive.count, lambda _r: self.tick())
        self.tick()

    @property
    def archive(self) -> sp.StorePictures:
        return self.win.live.engine.store_pictures

    def _set(self, **values: Any) -> None:
        for key, value in values.items():
            self.win.set_option(key, value)
        self.win.flush()
        self.tick()

    def sync(self) -> None:
        self.say(self.path, str(sp.folder_for(self.archive.options)))
        self.tick()

    def tick(self) -> None:
        s, st = self.s, self.archive.status
        self.start.setVisible(not s.spic_on)
        self.start.setEnabled(not self._busy)
        self.pause.setVisible(s.spic_on and not s.spic_paused)
        self.go_on.setVisible(s.spic_on and s.spic_paused)
        self.off.setVisible(s.spic_on)
        self.remove.setVisible(st.files > 0)
        self.remove.setEnabled(not self._busy)
        self.bar.setVisible(s.spic_on and st.total > 0)
        self.bar.setValue(round(1000 * st.done / max(1, st.total)))
        if not self._busy:
            self.say(self.state, state_text(self.t, st) if s.spic_on else "")
        self.say(self.disk, disk_text(self.t, st))

    # -- start ------------------------------------------------------------------------------
    def _measure(self) -> None:
        self.win.flush()
        self._busy = True
        self.say(self.state, self.t("spic_measuring"))
        self.tick()
        in_background(self, self.win.live.engine.store_pictures_estimate, self._measured)

    def _measured(self, res: Any) -> None:
        self._busy = False
        self.tick()
        if isinstance(res, Exception):
            tell(self.win, str(res), error=True)
            return
        text, question = estimate_text(self.t, res, self.s)
        if not question:
            tell(self.win, text, error=bool(res.error))
            if not res.error:
                self._set(spic_on=True, spic_paused=False)       # new store pages are still added later
        elif ask(self.win, text, plain(self.t("spic_title"))):
            if res.error == sp.W_CATALOG_OFF:
                self.win.live.call(self.win.live.engine.update_catalog, self, self._catalog_on)
            else:
                self._set(spic_on=True, spic_paused=False)

    def _catalog_on(self, problem: Any) -> None:
        if problem:                                  # e.g. no Web API key yet
            tell(self.win, str(problem), error=True)
            return
        self._set(catalog_cache=True, spic_on=True, spic_paused=False)
        self.page.sync()

    # -- folder and delete ------------------------------------------------------------------
    def _open(self) -> None:
        if cfg.check_cache_dir(str(self.archive.archive.path.parent)) is not None:
            show_path(self.win, self.archive.archive.path.parent)

    def _browse(self) -> None:
        folder = self.pick_folder("spic_folder", str(self.archive.archive.path.parent))
        if folder:
            self._move(folder)

    def _move(self, folder: str) -> None:
        if folder and cfg.check_cache_dir(folder) is None:
            tell(self.win, self.t("cache_dir_refused", path=folder), error=True)
            return
        self._set(spic_folder=folder)
        self.sync()

    def _delete(self) -> None:
        st = self.archive.status
        if not ask(self.win, self.t("spic_delete_ask", files=num(self.t, st.files), size=describe_bytes(st.size)),
                   plain(self.t("spic_title"))):
            return
        self._set(spic_on=False, spic_paused=False)
        self._busy = True

        def done(res: Any) -> None:
            self._busy = False
            self.tick()
            if isinstance(res, Exception):
                tell(self.win, str(res), error=True)
            else:
                self.done(self.t("spic_deleted"))

        in_background(self, self.archive.delete, done)
