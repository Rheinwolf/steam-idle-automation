"""Settings block "Price alarm" (v4.9.9): what it is doing, how long a look at the whole list takes, a test message."""
from __future__ import annotations

import contextlib
import io
import time

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .. import engine_market_watch as emw, market_watch as mw
from .part_base import Part


class MarketWatchPart(Part):
    def build(self) -> None:
        engine = self.win.live.engine
        self.look_btn = self.button("mw_look", lambda: engine.post(engine.look_at_prices), FIF.SYNC, primary=True)
        self.open_btn = self.button("mw_open_list", self.open_list, FIF.TAG)
        self.test_btn = self.button("mw_test", lambda: engine.post(engine.watch_test), FIF.MESSAGE)
        self.row(self.look_btn, self.open_btn, self.test_btn)
        self.state = self.note()
        self.pace = self.note()
        self.win.live.market_watch.connect(lambda _status: self.tick())
        self.tick()

    @property
    def watch(self) -> mw.Watch:
        return self.win.live.engine.market_watch

    def sync(self) -> None:
        self.tick()

    def tick(self) -> None:
        st = self.watch.status
        self.look_btn.setEnabled(bool(st.armed) and st.state != mw.RUNNING and not (st.state == mw.RESTING and st.until > time.time()))
        self.say(self.state, emw.state_text(self.t, st))
        self.say(self.pace, emw.pace_text(self.t, self.s, st.armed) if st.armed else "")

    def open_list(self) -> None:
        self.win.switchTo(self.win.inventory)
        self.win.inventory.set_view("watch")
