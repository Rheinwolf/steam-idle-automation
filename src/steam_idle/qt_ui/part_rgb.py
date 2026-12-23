"""PC lighting in the settings: what was found, which devices take part, and "search again"."""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CheckBox, FluentIcon as FIF

from ..rgb_sync import REPORT_URL
from .common import mnemonic_safe
from .part_base import Part


class RgbDevices(Part):
    def build(self) -> None:
        self.rgb = self.win.live.engine.rgb
        self.note(self.t("rgb_experimental"))
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.head = self.note(self.t("rgb_devices"))
        self.boxes: dict[str, CheckBox] = {}
        self.search = self.button("rgb_search", self._search, FIF.SYNC)
        self.row(self.search, self.button("rgb_report", lambda: QDesktopServices.openUrl(QUrl(REPORT_URL)), FIF.GITHUB))
        self.win.live.rgb.connect(lambda _n: self.sync())

    def _search(self) -> None:
        self.win.live.post(self.rgb.options_changed)

    def sync(self) -> None:
        self.say(self.state, "\n".join(self.rgb.lines()))
        self.search.setEnabled(self.s.rgb_sync)
        devices = self.rgb.status.devices
        names = list(dict.fromkeys(d[0] for d in devices))
        self.head.setVisible(bool(names))
        if list(self.boxes) != names:
            for box in self.boxes.values():
                self.lay.removeWidget(box)
                box.deleteLater()
            self.boxes = {}
            for name in names:
                box = CheckBox(mnemonic_safe(name), self)
                box.clicked.connect(lambda _c=False: self._save())
                self.lay.insertWidget(self.lay.count() - 1, box)
                self.boxes[name] = box
        for name, box in self.boxes.items():
            box.setChecked(name not in self.s.rgb_skip)

    def _save(self) -> None:
        # a device that is unplugged at the moment keeps its answer
        skip = {n for n in self.s.rgb_skip if n not in self.boxes}
        skip |= {n for n, box in self.boxes.items() if not box.isChecked()}
        self.win.set_option("rgb_skip", sorted(skip))
