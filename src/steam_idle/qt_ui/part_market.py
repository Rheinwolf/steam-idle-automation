"""Settings block "The whole Steam market" among the cache options (v4.7.6): start, pause, progress, delete."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, ProgressBar

from .. import engine_market as em, market_catalog as mc
from .common import ask, plain
from .part_base import Part


def start(win) -> None:
    """Also the button of the Inventory page."""
    win.set_option("mkt_on", True)
    win.set_option("mkt_paused", False)
    win.flush()
    engine = win.live.engine
    engine.post(engine.start_market)


def pause(win) -> None:
    win.set_option("mkt_paused", True)
    win.flush()
    win.live.engine.market.pause()


class MarketPart(Part):
    def build(self) -> None:
        self.buttons = {
            "start": self.button("mc_start", self._start, FIF.DOWNLOAD, primary=True),
            "go_on": self.button("mc_go_on", self._start, FIF.PLAY, primary=True),
            "update": self.button("mc_update", self._start, FIF.SYNC),
            "pause": self.button("pk_pause", self._pause, FIF.PAUSE),
            "delete": self.button("mc_delete", self.delete, FIF.DELETE)}
        self.row(*self.buttons.values())
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.lay.addWidget(self.bar)
        self.state = self.note()
        self.stock = self.note()
        self.win.live.market.connect(lambda _status: self.tick())
        self.tick()

    @property
    def catalog(self) -> mc.MarketCatalog:
        return self.win.live.engine.market

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        st = self.catalog.status
        for name, on in em.buttons(st, self.s).items():
            self.buttons[name].setVisible(on)
        self.bar.setVisible(em.busy(st))
        self.bar.setValue(em.share(st))
        self.say(self.state, em.state_text(self.t, st))
        self.say(self.stock, em.stock_text(self.t, st))

    def _start(self) -> None:
        start(self.win)
        self.page.sync()
        self.tick()

    def _pause(self) -> None:
        pause(self.win)
        self.tick()

    def delete(self) -> None:
        """Also the "Delete" of the cache table."""
        if ask(self.win, self.t("mc_delete_ask"), plain(self.t("mc_title"))):
            engine = self.win.live.engine
            self.win.live.call(lambda: engine.delete_caches([mc.DOC]), self, lambda _n: self.page.sync())
