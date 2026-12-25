"""One target of the news in the settings (Discord, Telegram, Home Assistant, own address): the steps and a test."""
from __future__ import annotations

import contextlib
import io
import threading
from typing import Optional

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from .. import outlets
from .part_base import Part


class OutletPart(Part):
    target = ""

    def build(self) -> None:
        self.desk = self.win.live.engine.outlets
        self.steps = BodyLabel(self.t(f"out_{self.target}_steps"), self)
        self.steps.setWordWrap(True)
        self.lay.addWidget(self.steps)
        self.test_button = self.button("pp_test", self._test, FIF.SEND, primary=True)
        self.find_button = self.button("out_telegram_find", self._find, FIF.SEARCH)
        self.find_button.setVisible(self.target == outlets.TELEGRAM)
        self.row(self.find_button, self.test_button)
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self._found: list[str] = []         # what the search for the chat brought, from its own thread
        self._chat: list[str] = []
        self._search: Optional[threading.Thread] = None

    def _test(self) -> None:
        self._found.clear()
        self.win.live.post(lambda: self.desk.test(self.target))

    def _find(self) -> None:
        token = outlets.clean_bot(self.s.out_telegram_token)
        if not token or self._search is not None:
            return
        t = self.t

        def look() -> None:
            try:
                found = outlets.find_chat(token, opener=self.desk.opener)
            except outlets.OutletError as exc:
                self._found[:] = [t("out_err_" + exc.code, error=exc.detail)]
                return
            if found is None:
                self._found[:] = [t("out_telegram_none")]
            else:
                self._found[:] = [t("out_telegram_found", name=found[1] or found[0])]
                self._chat.append(found[0])

        self._found[:] = [t("pp_state_sending")]
        self._search = threading.Thread(target=look, name="outlet-find", daemon=True)
        self._search.start()
        self.tick()

    def sync(self) -> None:
        o = outlets.options_from(self.s)
        self.test_button.setEnabled(outlets.ready(self.target, o))
        self.find_button.setEnabled(bool(o["out_telegram_token"]) and self._search is None)
        self._say()

    def _say(self) -> None:
        line = self._found[0] if self._found else self.desk.of[self.target].line()
        if self.target == outlets.HOME and self.s.out_home_way == "webhook" and self.desk.of[self.target].state()["last"]:
            line += "\n" + self.t("out_home_blind")
        self.say(self.state, line)

    def tick(self) -> None:
        if self._search is not None and not self._search.is_alive():
            self._search = None
            if self._chat:
                self.win.set_option("out_telegram_chat", self._chat.pop())
                self._chat.clear()
                self.page.sync()        # the field shows it as well
        self.sync()


OUTLET_PARTS: dict[str, type[Part]] = {
    f"out_{target}": type(target.title() + "Part", (OutletPart,), {"target": target}) for target in outlets.TARGETS}
