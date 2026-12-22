"""Steam events in the settings: what is open, the dates and the buttons."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from .. import event_helper as eh
from .common import ask, plain, tell
from .part_base import Part


class SteamEvents(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.steam_events
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.check = self.button("ev_check", lambda: self._start(False), FIF.UPDATE, primary=True)
        self.run = self.button("ev_run", self._run, FIF.PLAY)
        self.halt = self.button("ev_stop", self.desk.stop, FIF.CLOSE)
        self.row(self.check, self.run, self.halt)
        self.awards = self.button("ev_open_awards", self._open_awards)
        self.row(self.button("ev_open_queue", lambda: webbrowser.open(eh.QUEUE_PAGE), FIF.LINK),
                 self.button("ev_open_items", lambda: webbrowser.open(eh.ITEMS_PAGE)), self.awards)
        self.dates = self.note()
        self.win.live.events.connect(lambda _none: self.sync())

    def sync(self) -> None:
        desk = self.desk
        self.say(self.state, "\n".join(desk.lines()))
        self.say(self.dates, "\n".join([plain(self.t("ev_dates")) + ":", *desk.dates()]))
        self.check.setEnabled(not desk.running)
        self.run.setEnabled(not desk.running)
        self.halt.setEnabled(desk.running)
        self.awards.setVisible(self._award() is not None)

    def _award(self):
        now = time.time()
        return next((e for e in self.desk.view().events if e.kind == eh.AWARDS and e.running(now)), None)

    def _open_awards(self) -> None:
        award = self._award()
        if award is not None:
            webbrowser.open(eh.awards_page(award))

    def _start(self, run: bool) -> None:
        self.win.live.post(lambda: self.desk.start(run))

    def _run(self) -> None:
        if not self.desk.signed_in:
            tell(self.win, self.t("ev_err_login"), error=True)
        elif ask(self.win, self.t("ev_run_ask")):
            self._start(True)
