"""The QR code of a Steam sign-in a phone has started, large on this PC (v3.7.3).

Steam's app takes a code only through its camera, so the phone sends its user here. The window is one of its own in
front of everything: the program often sits in the tray while somebody stands before the PC with the phone.
"""
from __future__ import annotations

import contextlib
import io
from typing import Optional

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QVBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, PushButton, StrongBodyLabel, SubtitleLabel, isDarkTheme

from .. import phone_login, qr, qr_login
from ..pc_power import clock
from .common import mnemonic_safe, plain, qr_pixmap

STATES = {phone_login.STARTING: "pl_scan_ask", qr_login.PHASE_OFFLINE: "pl_scan_off", qr_login.PHASE_SCANNED: "pl_scan_ok",
          qr_login.PHASE_FINISHING: "pl_scan_end"}


class CodeDialog(QDialog):
    SIZE = 340

    def __init__(self, win) -> None:
        super().__init__(None, Qt.WindowType.Dialog | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.WindowTitleHint
                         | Qt.WindowType.WindowCloseButtonHint)
        self.win, self.t = win, win.t
        self._drawn = ""
        if QApplication.activeModalWidget() is not None:    # otherwise an open dialog of the program locks this one
            self.setModal(True)
        self.setWindowTitle(plain(win.t("title")))
        self.setWindowIcon(QGuiApplication.windowIcon())
        self.setFixedWidth(480)
        self.setStyleSheet("CodeDialog{background:%s}" % ("#202020" if isDarkTheme() else "#f7f7f7"))
        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 22, 28, 22)
        lay.setSpacing(10)
        self.head, self.steps = SubtitleLabel(win.t("pl_scan_head"), self), BodyLabel(win.t("pl_scan_steps"), self)
        self.code, self.state = QLabel(self), StrongBodyLabel("", self)
        self.code.setFixedHeight(self.SIZE)
        self.device, self.left = CaptionLabel("", self), CaptionLabel("", self)
        for label in (self.head, self.steps, self.code, self.state, self.device, self.left):
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(True)
            lay.addWidget(label)
        self.code.setAccessibleName(win.t("pl_scan_head"))
        self.stop = PushButton(mnemonic_safe(plain(win.t("schedule_cancel"))), self)
        self.stop.clicked.connect(self.reject)
        lay.addWidget(self.stop)
        self._timer = QTimer(self, interval=500)
        self._timer.timeout.connect(self.refresh)

    def reject(self) -> None:               # the button, Escape, or the cross of the window
        self.hide()
        if self.stop.isEnabled():           # approved already: only the window goes
            self.win.live.post(self.win.live.engine.phone_login.stop)

    def hideEvent(self, e) -> None:  # noqa: N802
        self._timer.stop()
        self.code.clear()
        self._drawn = ""
        super().hideEvent(e)

    def refresh(self) -> None:
        view = self.win.live.engine.phone_login.view()
        if view is None:
            self.hide()
            return
        waits = view.phase == qr_login.PHASE_CODE and bool(view.url)
        self._draw(view.url if waits else "")
        self.state.setText("" if waits else self.t(STATES.get(view.phase, "pl_scan_ask")))
        self.state.setVisible(not waits)
        self.device.setText(self.t("pl_scan_device", name=view.device))
        self.left.setText(clock(view.left))
        self.stop.setEnabled(view.phase != qr_login.PHASE_FINISHING)
        self._fit()

    def _fit(self) -> None:
        self.layout().activate()                # adjustSize() stops at two thirds of the screen and would squeeze the code
        self.setFixedHeight(self.layout().totalHeightForWidth(self.width()))

    def _draw(self, url: str) -> None:
        if url == self._drawn:
            return
        self._drawn = url
        if not url:
            self.code.clear()
            return
        pix = qr_pixmap(url, self.SIZE, self.devicePixelRatioF())
        if pix is None:
            self.code.setText(self.t("qr_missing", package=qr.PACKAGE))
        else:
            self.code.setPixmap(pix)

    def front(self) -> None:
        self.refresh()
        self._timer.start()
        self._fit()
        screen = self.win.screen() or QGuiApplication.primaryScreen()
        if screen is not None:
            room = self.frameGeometry()
            room.moveCenter(screen.availableGeometry().center())
            self.move(room.topLeft())
        self.showNormal()
        self.raise_()
        self.activateWindow()


class CodeWatch(QObject):
    """Opens the window when a phone asks for a sign-in and closes it when that is over."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.dialog: Optional[CodeDialog] = None
        win.live.login_code.connect(self.take)
        win.destroyed.connect(self.close)

    def take(self, wanted: bool) -> None:
        if not wanted or self.dialog is not None and not self.dialog.isVisible():
            self.close()
        if wanted and self.dialog is None and self.win.live.engine.phone_login.view() is not None:
            self.dialog = CodeDialog(self.win)
            self.dialog.front()

    def close(self, *_args) -> None:
        dialog, self.dialog = self.dialog, None
        if dialog is not None:
            dialog.hide()
            dialog.deleteLater()
