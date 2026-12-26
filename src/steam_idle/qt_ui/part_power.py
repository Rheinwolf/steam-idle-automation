"""The PC's sleep in the settings: is it being kept awake, and what happens when everything is finished."""
from __future__ import annotations

import contextlib
import io
import os
import time

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF

from ..pc_power import COUNT, HIBERNATE, NONE, clock
from .part_base import Part


class PowerState(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.power
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.stay = self.button("pw_cancel", lambda: self.win.live.post(self.desk.cancel), FIF.CLOSE, primary=True)
        self.row(self.stay)
        self.win.live.power.connect(lambda _view: self.sync())

    def sync(self) -> None:
        t, view, action = self.t, self.desk.view, self.s.after_action
        lines = [t("pw_battery" if view.battery else "pw_awake" if view.awake else "pw_free")]
        if action != NONE and view.can is not None and action not in view.can:
            lines.append(t("pw_cannot", action=t("after_action_" + action)))
            if action == HIBERNATE and os.name == "nt":
                lines.append(t("pw_hiber_tip"))
        if view.phase:
            left = clock(view.until - time.monotonic()) if view.until else ""
            lines.append(f"{t('pw_next', action=t('after_action_' + view.action))} {left}".strip() if view.phase == COUNT
                         else " ".join(filter(None, (t("pw_why_" + view.why) if view.why else "", left))))
        self.say(self.state, "\n".join(lines))
        self.stay.setVisible(bool(view.phase))

    def tick(self) -> None:
        if self.desk.view.phase:
            self.sync()
