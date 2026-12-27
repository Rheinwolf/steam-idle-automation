"""Self-destruct mode (v2.6.6) in the Qt window: the fire-red warning with the timer and the bar above the page.

The rules live in :mod:`steam_idle.engine_boom`. "Start" only becomes clickable when the engine's own timer
is over, and the engine checks it once more: a window that is wrong about the time starts nothing.
"""
from __future__ import annotations

from typing import Any, Optional

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget
from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, ProgressBar, PushButton, StrongBodyLabel

from .common import mnemonic_safe, plain, show_path, tell
from .tool_dialogs import ToolDialog, show

FIRE = "#d50000"
DARK_FIRE = "#7f0000"
MENU = "@boom"                  # the entry in "What runs"; never saved, it only opens the warning
RED_BUTTON = ("PushButton{background:%s;color:white;border:1px solid %s;border-radius:5px;font-weight:600;padding:5px 14px}"
              "PushButton:hover{background:#ff1744;color:white}PushButton:disabled{background:#6b3434;color:#d8bcbc;border-color:#6b3434}"
              % (FIRE, DARK_FIRE))


def gb(mb: Any) -> str:
    return f"{mb / 1024:.1f}" if isinstance(mb, (int, float)) and mb >= 0 else "–"


def clock(seconds: float) -> str:
    n = max(0, int(seconds))
    return f"{n // 3600}:{n // 60 % 60:02d}:{n % 60:02d}" if n >= 3600 else f"{n // 60}:{n % 60:02d}"


def live_text(t, status: dict) -> str:
    phase = status["phase"]
    if phase == "clearing":
        return t("boom_clearing")
    if phase == "stopping":
        return t("boom_stopping")
    return t("boom_live", running=status["running"], total=status["count"], failed=status["failed"], ram=gb(status["ram_free_mb"]))


def red_button(text: str, parent: QWidget) -> PushButton:
    btn = PushButton(mnemonic_safe(plain(text)), parent)
    btn.setStyleSheet(RED_BUTTON)
    return btn


class BoomDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "boom_name", width=820, height=600)
        t = self.t
        self.engine, self.token, self.wait = win.live.engine, "", 0
        self._asking = False
        self.warning = QLabel(self.engine.boom_warning({**self.engine.boom_status(), "count": "…"}), self)
        self.warning.setWordWrap(True)
        self.warning.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.warning.setTextFormat(Qt.TextFormat.PlainText)
        self.warning.setStyleSheet(f"background:{FIRE};color:white;border:3px solid #ff5252;border-radius:10px;"
                                   "padding:18px;font-size:21px;font-weight:800")
        self.viewLayout.addWidget(self.warning)
        self.text = BodyLabel(t("boom_text"), self)
        self.ram = StrongBodyLabel("", self)
        self.real = StrongBodyLabel(t("boom_real_note"), self)
        self.note = CaptionLabel(t("boom_unproven"), self)
        self.last = CaptionLabel("", self)
        self.state = StrongBodyLabel("", self)
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        for w in (self.text, self.real, self.ram, self.note, self.state, self.bar, self.last):
            if w is not self.bar:
                w.setWordWrap(True)
            self.viewLayout.addWidget(w)
        self.big = QLabel("", self)
        self.big.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.big.setStyleSheet("color:#ff1744;font-size:88px;font-weight:800")
        self.viewLayout.addWidget(self.big, 1)
        self.viewLayout.addWidget(self.status)
        self.go = red_button(t("boom_go"), self.buttonGroup)
        self.go.clicked.connect(lambda _c=False: self.start())
        self.end = red_button(t("boom_stop"), self.buttonGroup)
        self.end.clicked.connect(lambda _c=False: self.engine.boom_stop())
        for btn in (self.go, self.end):
            self.buttonLayout.insertWidget(self.buttonLayout.indexOf(self.cancelButton), btn, 1)
        self.log_btn = self.button("boom_log_btn", lambda: show_path(win, self.engine.boom_last.path))
        self.go.setEnabled(False)
        self.cancelButton.setFocus()        # Enter must never be the red button
        self._timer = QTimer(self, interval=200)
        self._timer.timeout.connect(self.refresh)
        self._timer.start()
        self.refresh()

    def done(self, code: int) -> None:
        """The key goes at once, not only when the window has faded away: on a busy PC that takes a while."""
        self.closed = True
        self.on_close()
        self.go.setEnabled(False)
        super().done(code)

    def on_close(self) -> None:
        self._timer.stop()
        if self.token:
            self.engine.boom_gate.cancel(self.token)
            self.token = ""

    # -- the timer --------------------------------------------------------------------------------------
    def arm(self) -> None:
        self._asking = True
        self.win.live.call(self.engine.boom_arm, self, self._armed)

    def _armed(self, answer: Any) -> None:
        self._asking = False
        if isinstance(answer, Exception) or not answer.get("ok"):
            self.status.setText(str(answer) if isinstance(answer, Exception) else answer["error"])
            self._timer.setInterval(2000)       # library still loading: ask again, but calmly
            return
        if self.closed:
            self.engine.boom_gate.cancel(answer["token"])
            return
        self._timer.setInterval(200)
        self.status.setText("")
        self.token, self.wait = answer["token"], answer["seconds"]
        self.warning.setText(self.engine.boom_warning(answer))
        self.ram.setText(self.t("boom_ram", need=gb(answer["need_mb"]), free=gb(answer["ram_free_mb"]), total=gb(answer["ram_total_mb"])))
        self.refresh()

    def refresh(self) -> None:
        t, status = self.t, self.engine.boom_status()
        on = bool(status["phase"])
        self.go.setVisible(not on)
        self.end.setVisible(on)
        self.end.setEnabled(status["phase"] != "stopping")
        self.text.setVisible(not on)
        self.real.setVisible(status["what"] != "idle")
        self.ram.setVisible(not on and bool(self.token))
        last = self.engine.boom_last
        self.log_btn.setVisible(last is not None and not on)
        self.last.setVisible(last is not None and not on)
        if last is not None and not on:
            self.last.setText(self.engine.boom_report_text(last))
        if on:
            self.token = ""
            self.big.setText(str(status.get("running", "")))
            self.warning.setText(self.engine.boom_warning(status))
            self.state.setText(live_text(t, status) + (f"\n{clock(status['seconds'])} · {status['last']}" if status.get("last") else ""))
            self.bar.setValue(int(1000 * status.get("running", 0) / max(1, status["count"])))
            return
        left = self.engine.boom_gate.left(self.token) if self.token else None
        if left is None:
            self.token = ""
            self.go.setEnabled(False)
            self.state.setText("")
            self.big.setText("")
            self.bar.setValue(0)
            if not self._asking:
                self.arm()
            return
        self.go.setEnabled(left <= 0)
        self.state.setText(t("boom_open") if left <= 0 else t("boom_wait", time=clock(left + 0.999)))
        self.big.setText(clock(left + 0.999))
        self.bar.setValue(int(1000 * (1 - left / max(1, self.wait))))

    def start(self) -> None:
        token, self.token, self._asking = self.token, "", True
        self.go.setEnabled(False)
        self.win.flush()
        self.win.live.call(lambda: self.engine.boom_start(token), self, self._started)

    def _started(self, answer: Any) -> None:
        self._asking = False
        if isinstance(answer, Exception) or not answer.get("ok"):
            tell(self.win, str(answer) if isinstance(answer, Exception) else answer["error"], error=True)
        self.refresh()


class BoomBar(QObject):
    """One red line above the page while the mode is on, or after it took the PC with it.

    v3.0.2: also the whole warning, with a way to say no, while a phone holds a key."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.engine = win.live.engine
        self.dialog: Optional[BoomDialog] = None
        self._told = ""                 # the key the system notification was about
        self.holder = QWidget(win)
        lay = QHBoxLayout(self.holder)
        lay.setContentsMargins(28, 8, 28, 0)
        self.card = QWidget(self.holder)
        self.card.setObjectName("boomBar")
        self.card.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        self.card.setStyleSheet(f"#boomBar{{background:{FIRE};border-radius:6px}}")
        lay.addWidget(self.card)
        row = QHBoxLayout(self.card)
        row.setContentsMargins(14, 8, 10, 8)
        self.text = QLabel("", self.card)
        self.text.setWordWrap(True)
        self.text.setTextFormat(Qt.TextFormat.PlainText)
        row.addWidget(self.text, 1)
        self.buttons: dict[str, PushButton] = {}
        for key, icon, fn in (("boom_defuse", FIF.CLOSE, lambda: win.live.post(self.engine.boom_defuse)),
                              ("boom_log_btn", FIF.DOCUMENT, lambda: show_path(win, self.engine.boom_last.path)),
                              ("boom_seen", FIF.ACCEPT, lambda: win.live.post(self.engine.boom_seen)),
                              ("boom_stop", FIF.CLOSE, lambda: self.engine.boom_stop())):
            btn = self.buttons[key] = PushButton(icon, mnemonic_safe(plain(self.t(key))), self.card)
            btn.clicked.connect(lambda _c=False, f=fn: f())
            row.addWidget(btn)
        self.holder.hide()
        win.stopper.column.insertWidget(0, self.holder)
        self._timer = QTimer(self, interval=1000)
        self._timer.timeout.connect(self.refresh)
        win.live.boom.connect(lambda _phase: self.refresh())

    def refresh(self) -> None:
        phase, last = self.engine.boom_phase, self.engine.boom_last
        crashed = not phase and last is not None and last.crashed and not last.noted
        waits = None if phase else self.engine.boom_phone_waits()
        self.text.setStyleSheet("color:white;font-weight:%s" % ("800;font-size:17px" if waits else "600"))
        if waits is not None:
            self._phone(*waits)
        elif phase:
            self.text.setText("💥 " + live_text(self.t, self.engine.boom_status()))
        elif crashed:
            self.text.setText("💥 " + self.engine.boom_report_text(last))
        self.buttons["boom_stop"].setVisible(bool(phase))
        self.buttons["boom_stop"].setEnabled(phase != "stopping")
        self.buttons["boom_defuse"].setVisible(waits is not None)
        for key in ("boom_log_btn", "boom_seen"):
            self.buttons[key].setVisible(crashed and waits is None)
        self.holder.setVisible(bool(phase) or crashed or waits is not None)
        live = bool(phase) or waits is not None
        if live != self._timer.isActive():
            self._timer.start() if live else self._timer.stop()

    def _phone(self, name: str, left: float, token: str) -> None:
        t, warning = self.t, self.engine.boom_warning(self.engine.boom_status())
        armed = t("boom_phone_armed", name=name)
        self.text.setText(f"💥 {warning}\n{armed} " + (t("boom_phone_open") if left <= 0 else t("boom_phone_left", time=clock(left + 0.999))))
        if token != self._told:
            self._told = token          # the window may be hidden: say it once where it is seen
            self.win.background.system_note("💥 " + t("boom_name"), f"{armed}\n{warning}", instead=False)

    def open(self) -> BoomDialog:
        if self.dialog is None or self.dialog.closed:
            self.dialog = BoomDialog(self.win)
            show(self.dialog)
        return self.dialog

