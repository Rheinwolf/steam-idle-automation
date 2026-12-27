"""Messenger in the settings: what is protected, the button that destroys everything. The same settings everywhere have a page of their own."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, SwitchButton

from PySide6.QtWidgets import QGridLayout, QWidget

from ..chat_sync import IN, LEFT, WAITS
from .chat_page import WHERE, MoreAsk, SafeDialog, SyncAsk, pure
from .common import ask
from .part_base import Part


class ChatPart(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.chat
        self.state = self.note()
        self.wipe = self.button("ch_wipe", self._wipe, FIF.DELETE)
        self.row(self.button("ch_title", lambda: self.win.open_page("chat"), FIF.CHAT, primary=True),
                 self.button("ch_safe", lambda: SafeDialog(self.win).exec(), FIF.CERTIFICATE), self.wipe)
        self.row(self.button("ch_sync", lambda: self.win.open_settings("same"), FIF.UPDATE))

    def sync(self) -> None:
        problem = self.desk.problem()
        text = "" if problem == "off" else WHERE[problem][0] if problem else "" if self.s.remote_enabled else "ch_need_remote"
        self.say(self.state, self.t(text) if text else "")
        self.wipe.setEnabled(not problem)

    def _wipe(self) -> None:
        if ask(self.win, self.t("ch_wipe_ask"), self.t("ch_wipe")):
            self.desk.do(lambda c: c.wipe())


class ChatSyncPart(Part):
    """The switch for the same settings on every device, and who takes part (v2.9.5)."""

    def build(self) -> None:
        self.desk = self.win.live.engine.chat
        self.switch = SwitchButton(self)
        self.switch.setOnText("")
        self.switch.setOffText("")
        self.switch.setAccessibleName(self.t("ch_sync"))
        self.switch.checkedChanged.connect(self._turn)
        self.row(self.switch, title=self.t("ch_sync"))
        self.state = self.note()
        self.note(self.t("ch_sync_hint"))
        self.ask = SyncAsk(self.win, lambda: self.desk, self)
        self.lay.addWidget(self.ask)
        self.more = MoreAsk(self.win, lambda: self.desk, self, always=True)
        self.lay.addWidget(self.more)
        self.place = QWidget(self)
        self.grid = QGridLayout(self.place)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setHorizontalSpacing(10)
        self.grid.setColumnStretch(0, 1)
        self.lay.addWidget(self.place)
        self._shown: list = []

    def tick(self) -> None:
        on, rows = False, []
        problem = self.desk.problem()
        ready = not problem
        self.say(self.state, self.t(WHERE[problem][0]) if problem else "")
        if ready:
            with self.desk.lock:
                circle = self.desk.client.circle
                on, rows = circle.on, circle.rows() if circle.on else []
        self.switch.setEnabled(ready)
        self.switch.blockSignals(True)
        self.switch.setChecked(on)
        self.switch.blockSignals(False)
        self.ask.show_()
        self.more.show_()
        if rows != self._shown:
            self._shown = rows
            self._draw(rows)
        self.place.setVisible(bool(rows))

    sync = tick

    def _draw(self, rows: list[tuple[str, str, int]]) -> None:
        while self.grid.count():
            w = self.grid.takeAt(0).widget()
            if w is not None:
                w.hide()
                w.deleteLater()
        for i, (who, name, state) in enumerate(rows):
            self.grid.addWidget(pure(BodyLabel(name, self.place)), i, 0)
            self.grid.addWidget(CaptionLabel(self.t({IN: "ch_sync_in", WAITS: "ch_sync_wait", LEFT: "ch_sync_out"}[state]), self.place), i, 1)
            if state != IN:
                self.grid.addWidget(self.button("ch_sync_invite", lambda w=who: self._invite(w), FIF.SEND), i, 2)

    def _turn(self, on: bool) -> None:
        self.desk.do(lambda c: c.circle.start() if on else c.circle.stop())
        self.tick()

    def _invite(self, who: str) -> None:
        self.desk.do(lambda c: c.circle.invite(who))
        self.tick()
