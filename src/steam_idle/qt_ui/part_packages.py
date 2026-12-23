"""Settings block "Package catalog" among the cache options (v4.6.2): start, pause, progress, stock, delete."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, ProgressBar

from .. import engine_packages as ep, steam_packages as sp
from .common import ask, plain
from .part_base import Part


class PackagesPart(Part):
    def build(self) -> None:
        self.buttons = {
            "start": self.button("pk_start", self._start, FIF.DOWNLOAD, primary=True),
            "go_on": self.button("pk_go_on", self._start, FIF.PLAY, primary=True),
            "update": self.button("pk_update", self._start, FIF.SYNC),
            "pause": self.button("pk_pause", self._pause, FIF.PAUSE),
            "full": self.button("pk_full", self._full, FIF.ROTATE),
            "delete": self.button("pk_delete", self.delete, FIF.DELETE)}
        self.row(*self.buttons.values())
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.lay.addWidget(self.bar)
        self.state = self.note()
        self.stock = self.note()
        self.win.live.packages.connect(lambda _status: self.tick())
        self.tick()

    @property
    def catalog(self) -> sp.PackageCatalog:
        return self.win.live.engine.packages

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        st = self.catalog.status
        for name, on in ep.buttons(st, self.s).items():
            self.buttons[name].setVisible(on)
        self.bar.setVisible(st.state == sp.RUNNING)
        self.bar.setValue(ep.share(st))
        self.say(self.state, ep.state_text(self.t, st))
        self.say(self.stock, ep.stock_text(self.t, st))

    def _start(self, full: bool = False) -> None:
        self.win.set_option("pkgs_on", True)
        self.win.set_option("pkgs_paused", False)
        self.win.flush()
        self.page.sync()
        engine = self.win.live.engine
        engine.post(lambda: engine.start_packages(full))
        self.tick()

    def _full(self) -> None:
        if ask(self.win, self.t("pk_full_ask"), plain(self.t("pk_title"))):
            self._start(full=True)

    def _pause(self) -> None:
        self.win.set_option("pkgs_paused", True)
        self.win.flush()
        self.catalog.pause()
        self.tick()

    def delete(self) -> None:
        """Also the "Delete" of the cache table."""
        if ask(self.win, self.t("pk_delete_ask"), plain(self.t("pk_title"))):
            engine = self.win.live.engine
            self.win.live.call(lambda: engine.delete_caches([sp.DOC]), self, lambda _n: self.page.sync())
