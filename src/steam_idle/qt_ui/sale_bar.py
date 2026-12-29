"""The speed of a sale (v3.2.5): the row where it is chosen, and the bar of a sale that runs."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable, Optional

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, ProgressBar, PushButton

from .. import inventory as inv, market_desk as md, sale_pace as sp
from .common import DecimalBox, flow_row, mnemonic_safe, plain

KEY = "market_sell_pause"


class PaceRow(QWidget):
    """Seconds between two listings: a number and one button for each usual speed."""
    changed = Signal()

    def __init__(self, parent: QWidget, t: Callable[..., str], value: Callable[[str], Any],
                 change: Callable[[str, Any], None]) -> None:
        super().__init__(parent)
        self._value, self._change = value, change
        self.row = flow_row()
        label = BodyLabel(plain(t("mk_opt_sell_pause")), self)
        self.row.addWidget(label)
        self.box = DecimalBox(self)
        self.box.setRange(*inv.option_range(KEY))
        self.box.setFixedWidth(140)
        self.box.setAccessibleName(label.text())
        self.box.valueChanged.connect(lambda v: self.put(round(float(v), 2)))
        self.row.addWidget(self.box)
        self.quick: dict[int, PushButton] = {}
        for n in sp.PRESETS:
            btn = self.quick[n] = PushButton(f"{n} s", self)
            btn.setAccessibleName(plain(t("sp_every", n=n)))
            btn.setToolTip(btn.accessibleName())
            btn.clicked.connect(lambda _c=False, n=n: self.put(float(n)))
            self.row.addWidget(btn)
        self.setLayout(self.row)
        self.show_value()

    def put(self, seconds: float) -> None:
        if seconds != self._value(KEY):
            self._change(KEY, seconds)
        self.show_value()
        self.changed.emit()

    def show_value(self) -> None:
        self.box.blockSignals(True)
        if self.box.value() != self._value(KEY):       # do not touch what is being typed
            self.box.setValue(float(self._value(KEY)))
        self.box.blockSignals(False)


class SaleBar(QWidget):
    """Only there while a sale runs: how far it is, when the next piece goes out, Pause and the speed."""

    def __init__(self, parent: QWidget, win, desk: Callable[[], Optional[md.MarketDesk]],
                 change: Callable[[str, Any], None]) -> None:
        super().__init__(parent)
        self.t, self.desk = win.t, desk
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.line = CaptionLabel("", self)
        self.line.setWordWrap(True)
        lay.addWidget(self.line)
        self.bar = ProgressBar(self)
        lay.addWidget(self.bar)
        self.pace = PaceRow(self, self.t, lambda key: getattr(win.settings, key), change)
        self.hold_btn = PushButton(FIF.PAUSE, "", self)
        self.hold_btn.clicked.connect(lambda _c=False: self.toggle())
        self.pace.row.addWidget(self.hold_btn)
        lay.addWidget(self.pace)
        self.hide()
        # the seconds are counted here: filling the whole list again every second would make big inventories stutter
        self._timer = QTimer(self, interval=500)
        self._timer.timeout.connect(self.refresh)

    def toggle(self) -> None:
        desk = self.desk()
        if desk is not None:
            desk.hold(not desk.pace.held)
        self.refresh()

    def refresh(self) -> None:
        desk = self.desk()
        state = desk.sale_state() if desk is not None else None
        self.setVisible(state is not None)
        if state is None:
            self._timer.stop()
            return
        if not self._timer.isActive():
            self._timer.start()
        self.line.setText(sp.words(self.t, state))
        self.bar.setRange(0, state["total"])
        self.bar.setValue(state["done"])
        self.hold_btn.setIcon(FIF.PLAY if state["held"] else FIF.PAUSE)
        self.hold_btn.setText(mnemonic_safe(plain(self.t("sp_go_on" if state["held"] else "sp_hold"))))
        self.pace.show_value()
