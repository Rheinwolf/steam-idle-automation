"""Settings block "Price history of the whole market" (v4.8.2): what it would cost, start, pause, progress, delete."""
from __future__ import annotations

import contextlib
import io
from typing import Any

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, ProgressBar

from .. import engine_market_history as emh, market_history as mh
from .common import ask, plain
from .part_base import Part


class MarketHistoryPart(Part):
    def build(self) -> None:
        self.start_btn = self.button("mh_start", self.start, FIF.DOWNLOAD, primary=True)
        self.go_on_btn = self.button("mc_go_on", self._go, FIF.PLAY, primary=True)
        self.pause_btn = self.button("pk_pause", self._pause, FIF.PAUSE)
        self.delete_btn = self.button("mh_delete", self.delete, FIF.DELETE)
        self.row(self.start_btn, self.go_on_btn, self.pause_btn, self.delete_btn)
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.lay.addWidget(self.bar)
        self.state = self.note()
        self.stock = self.note()
        self.counting = False
        self.win.live.market_history.connect(lambda _status: self.tick())
        self.tick()

    @property
    def loader(self) -> mh.MarketHistory:
        return self.win.live.engine.market_history

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        st, busy = self.loader.status, emh.busy(self.loader.status)
        fresh = not self.s.mh_on and not st.kept
        complete = bool(st.total) and st.done >= st.total and self.s.mh_on
        self.start_btn.setVisible(not busy and fresh)
        self.start_btn.setEnabled(not self.counting)
        self.go_on_btn.setVisible(not busy and not fresh and not complete)
        self.pause_btn.setVisible(busy)
        self.delete_btn.setVisible(bool(st.kept))
        self.bar.setVisible(busy)
        self.bar.setValue(emh.share(st))
        self.say(self.state, self.t("mh_measuring") if self.counting else emh.state_text(self.t, st))
        self.say(self.stock, emh.stock_text(self.t, st))

    def start(self) -> None:
        """Also the switch: first what it takes, then the question."""
        if self.counting:
            return
        self.counting = True
        self.tick()
        self.win.live.call(self.loader.estimate, self, self._known)

    def _known(self, found: Any) -> None:
        self.counting = False
        e = found if isinstance(found, mh.Estimate) else mh.Estimate(guess=True)
        if ask(self.win, self.t("mh_ask", estimate=emh.estimate_text(self.t, e)), plain(self.t("mh_title"))):
            self._go()
        else:
            self.page.sync()
            self.tick()

    def _go(self) -> None:
        self.win.set_option("mh_on", True)
        self.win.set_option("mh_paused", False)
        self.win.flush()
        engine = self.win.live.engine
        engine.post(engine.start_market_history)
        self.page.sync()
        self.tick()

    def _pause(self) -> None:
        self.win.set_option("mh_paused", True)
        self.win.flush()
        self.loader.pause()
        self.tick()

    def delete(self) -> None:
        """Also the "Delete" of the cache table."""
        if ask(self.win, self.t("mh_delete_ask"), plain(self.t("mh_title"))):
            self.win.set_option("mh_on", False)
            self.win.flush()
            self.win.live.call(self.loader.delete, self, lambda _n: self.page.sync())
