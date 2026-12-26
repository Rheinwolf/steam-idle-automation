"""The countdown before the PC goes to sleep (v5.1.7): a window of its own in front of everything.

It does not hang on the main window, which often sits in the tray at night. The rules live in
:mod:`steam_idle.pc_power`; the countdown there only begins when this window reports that it is on the screen.
"""
from __future__ import annotations

import contextlib
import io
import time
from typing import Optional

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication, QDialog, QHBoxLayout, QLabel, QVBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, PrimaryPushButton, PushButton, StrongBodyLabel, SubtitleLabel, isDarkTheme

from ..pc_power import COUNT, WHY_GAME, View, clock
from .common import mnemonic_safe, plain


class PowerDialog(QDialog):
    def __init__(self, win) -> None:
        super().__init__(None, Qt.WindowType.Dialog | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.WindowTitleHint
                         | Qt.WindowType.WindowCloseButtonHint)
        self.win, self.t, self.desk = win, win.t, win.live.engine.power
        self.view, self._told = View(), 0
        if QApplication.activeModalWidget() is not None:    # otherwise an open dialog of the program locks this one
            self.setModal(True)
        self.setWindowTitle(win.t("title"))
        self.setWindowIcon(QGuiApplication.windowIcon())
        self.setMinimumWidth(480)
        dark = isDarkTheme()
        self.setStyleSheet("PowerDialog{background:%s}" % ("#202020" if dark else "#f7f7f7"))
        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 22, 28, 22)
        lay.setSpacing(10)
        self.head, self.next, self.why = SubtitleLabel("", self), StrongBodyLabel("", self), BodyLabel("", self)
        self.big = QLabel("", self)
        self.big.setStyleSheet("font-size:72px;font-weight:700;color:%s" % ("#ffb74d" if dark else "#b45309"))
        self.tip = CaptionLabel("", self)
        for label in (self.head, self.next, self.big, self.why, self.tip):
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(label is not self.big)
            lay.addWidget(label)
        row = QHBoxLayout()
        row.setSpacing(8)
        self.stay, self.later, self.go = PrimaryPushButton(self), PushButton(self), PushButton(self)
        for btn, fn in ((self.stay, self.desk.cancel), (self.later, self.desk.snooze), (self.go, self.desk.now)):
            btn.setAutoDefault(btn is self.stay)
            btn.clicked.connect(lambda _c=False, f=fn: self._press(f))
            row.addWidget(btn, 2 if btn is self.stay else 1)
        lay.addSpacing(6)
        lay.addLayout(row)
        self.stay.setDefault(True)          # Enter and Escape keep the PC on
        self.stay.setFocus()
        self._timer = QTimer(self, interval=250)
        self._timer.timeout.connect(self.refresh)

    def _press(self, fn) -> None:
        self.win.live.post(fn)
        self.hide()

    def reject(self) -> None:               # Escape, or the cross of the window
        self._press(self.desk.cancel)

    def hideEvent(self, e) -> None:  # noqa: N802
        self._timer.stop()
        super().hideEvent(e)

    def take(self, view: View) -> None:
        """Something changed; the texts are looked up each time, the language can change as well."""
        t, counting = self.t, view.phase == COUNT
        self.view = view
        name = t("after_action_" + view.action)
        self.head.setText(t("pw_done"))
        self.next.setText(t("pw_next" if counting else "pw_next_wait", action=name))
        self.why.setText("" if counting else t("pw_why_" + view.why) if view.why else "")
        self.why.setVisible(bool(self.why.text()))
        self.tip.setText(t("pw_tip"))
        self.tip.setVisible(counting and self.win.settings.after_idle_minutes > 0)
        for btn, text in ((self.stay, t("pw_cancel")), (self.later, t("pw_later", n=self.win.settings.after_snooze)),
                          (self.go, t("pw_go"))):
            btn.setText(mnemonic_safe(plain(text)))
        self.refresh()
        self.setAccessibleDescription(f"{self.next.text()} {self.big.text()}")

    def refresh(self) -> None:
        view = self.view
        left = view.until - time.monotonic() if view.until else (
            float(self.win.settings.after_countdown) if view.phase == COUNT else None)
        self.big.setText("" if left is None else clock(left))
        self.big.setVisible(left is not None)
        if view.phase == COUNT and self._told != view.started and self.isVisible() and not self.isMinimized():
            self._told = view.started
            self.win.live.post(self.desk.seen)

    def front(self) -> None:
        self._timer.start()
        self.adjustSize()
        screen = self.win.screen() or QGuiApplication.primaryScreen()
        if screen is not None:
            room = self.frameGeometry()
            room.moveCenter(screen.availableGeometry().center())
            self.move(room.topLeft())
        self.showNormal()
        self.raise_()
        self.activateWindow()


class PowerWatch(QObject):
    """Opens and closes the countdown. The window comes up once per countdown, never again by itself."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.dialog: Optional[PowerDialog] = None
        self._started = 0
        self._action = win.settings.after_action
        win.live.engine.power.window = True
        win.live.power.connect(self.take)
        win.destroyed.connect(self.close)

    def take(self, view: View) -> None:
        if view.action != self._action:         # it happened once and switched itself off
            self._action = view.action
            settings = self.win.pages.made("settings")
            if settings is not None:
                settings.sync()
        if not view.phase or view.why == WHY_GAME:      # never in front of a game
            if self.dialog is not None:
                self.dialog.hide()
            return
        if view.phase == COUNT and view.started != self._started:
            self._started = view.started
            if self.dialog is None:
                self.dialog = PowerDialog(self.win)
            self.dialog.take(view)
            self.dialog.front()
            self.dialog.refresh()
        elif self.dialog is not None and self.dialog.isVisible():
            self.dialog.take(view)

    def close(self, *_args) -> None:
        dialog, self.dialog = self.dialog, None
        if dialog is not None:
            dialog.hide()
            dialog.deleteLater()
