"""The two buttons "Stop everything" / "Stop everything and quit" (v4.4.0) in the menu of the Qt window."""
from __future__ import annotations

import time
from typing import Optional

from PySide6.QtCore import QObject, QRectF, Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget
from qfluentwidgets import (BodyLabel, CaptionLabel, FluentIcon as FIF, FluentIconBase, IndeterminateProgressBar, MessageBoxBase,
                            NavigationItemPosition, PushButton, SimpleCardWidget, SubtitleLabel, Theme, isDarkTheme)

from .. import control, stop_all as sa
from ..debug_log import dlog_warn
from .common import ask, in_background, mnemonic_safe, plain

POLL_MS = 200
GRACE_SECONDS = 10.0        # after the games' own time: saving, closing connections
SERVER_SECONDS = 45.0
RED, LIGHT_RED = "#c42b1c", "#ff8a80"       # on a light and on a dark window


class StopIcon(FluentIconBase):
    """The square of a stop key; the icons of QFluentWidgets have none."""

    def icon(self, theme=Theme.AUTO, color=None) -> QIcon:
        pix = QPixmap(64, 64)
        pix.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pix)
        self.render(painter, pix.rect())
        painter.end()
        return QIcon(pix)

    def render(self, painter, rect, theme=Theme.AUTO, indexes=None, **attributes) -> None:
        box = QRectF(rect)
        edge = box.width() * 0.14
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(LIGHT_RED if isDarkTheme() else RED))
        painter.drawRoundedRect(box.adjusted(edge, edge, -edge, -edge), 2, 2)
        painter.restore()


def end_server(client, seconds: float = SERVER_SECONDS) -> None:
    """Ask a running server mode to end and wait until it is gone."""
    try:
        client.call("quit")
        until = time.monotonic() + seconds
        while control.find_running() is not None and time.monotonic() < until:
            time.sleep(0.5)
    except control.NotRunning:
        pass


class QuitDialog(MessageBoxBase):
    """Everything is shutting down; the only button left is "right now"."""

    def __init__(self, win, now) -> None:
        super().__init__(win)
        t = win.t
        self.text = BodyLabel("", self)
        note = CaptionLabel(t("stopall_quit_note"), self)
        note.setWordWrap(True)
        note.setMinimumWidth(420)
        for w in (SubtitleLabel(plain(t("stopall_quit_title")), self), self.text, IndeterminateProgressBar(self), note):
            self.viewLayout.addWidget(w)
        self.cancelButton.hide()
        self.yesButton.setText(mnemonic_safe(plain(t("stopall_quit_now"))))
        self.yesButton.clicked.disconnect()
        self.yesButton.clicked.connect(lambda _c=False: now())

    def reject(self) -> None:
        """Esc must not hide what is going on."""


class StopBar(SimpleCardWidget):
    """One line above the page while something is still stopping or automatic starts rest."""

    def __init__(self, win, resume) -> None:
        super().__init__(win)
        row = QHBoxLayout(self)
        row.setContentsMargins(14, 6, 10, 6)
        self.text = BodyLabel("", self)
        self.text.setWordWrap(True)
        self.button = PushButton(FIF.PLAY, mnemonic_safe(plain(win.t("stopall_resume"))), self)
        self.button.clicked.connect(lambda _c=False: resume())
        row.addWidget(self.text, 1)
        row.addWidget(self.button)


class StopButtons(QObject):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.quitting = False
        self.exit_wait = 40.0           # how long main() waits for the engine after the window has closed
        self._deadline = 0.0
        self._server = False
        self._dialog: Optional[QuitDialog] = None
        nav = win.navigationInterface
        self.items = {}
        for name, key, icon, fn in (("stop", "stopall_btn", StopIcon(), self.stop),
                                    ("quit", "stopall_quit_btn", FIF.POWER_BUTTON.colored(RED, LIGHT_RED), self.quit)):
            text = plain(self.t(key))
            self.items[name] = nav.addItem("stop_all_" + name, icon, text, lambda *_a, f=fn: f(), selectable=False,
                                           position=NavigationItemPosition.BOTTOM, tooltip=text)
        self.bar = StopBar(win, self.resume)
        self.bar.hide()
        holder = QWidget(win)
        lay = QHBoxLayout(holder)
        lay.setContentsMargins(28, 8, 28, 0)
        lay.addWidget(self.bar)
        self.holder = holder
        holder.hide()
        self.column = column = QVBoxLayout()        # everything above the page and the page itself
        column.setSpacing(0)
        win.widgetLayout.removeWidget(win.stackedWidget)
        column.addWidget(holder)
        column.addWidget(win.stackedWidget, 1)
        win.widgetLayout.addLayout(column, 1)
        win.live.stop_state.connect(self.show_state)
        self._timer = QTimer(self, interval=POLL_MS)
        self._timer.timeout.connect(self._poll)
        self.sync()

    def sync(self) -> None:
        shown = sa.options_from(self.win.settings)["stop_all_buttons"]
        for name, item in self.items.items():
            item.setVisible(shown in ("both", name))

    def names(self) -> str:
        counts = self.win.live.engine.stop_counts()
        return ", ".join(self.t("stopall_part_" + p) for p, n in counts.items() if n) or self.t("stopall_nothing")

    def _agreed(self, option: str, key: str, title: str, parts) -> bool:
        """The question before it, if the options want one."""
        when = sa.options_from(self.win.settings)[option]
        counts = self.win.live.engine.stop_counts()
        if not sa.must_ask(when, any(counts[p] for p in parts)):
            return True
        if self.win.background.hidden:
            self.win.background.show_window()       # the question needs a window behind it
        return ask(self.win, self.t(key, parts=self.names()), self.t(title))

    # -- stop everything ----------------------------------------------------------------------------------
    def stop(self) -> None:
        opts = sa.options_from(self.win.settings)
        if not self.quitting and self._agreed("stop_all_ask", "stopall_ask", "stopall_btn", opts["stop_all_parts"]):
            self.win.flush()
            self.win.live.post(self.win.live.engine.stop_all)

    def resume(self) -> None:
        self.win.live.post(self.win.live.engine.stop_resume)

    def show_state(self, state) -> None:
        if state.left:
            text = self.t("stopall_running", n=state.left)
        elif state.held:
            text = self.t("stopall_done") + " " + (self.t("stopall_held_until", time=state.until) if state.until
                                                   else self.t("stopall_held"))
        else:
            text = ""
        self.bar.text.setText(text)
        self.bar.button.setVisible(state.held and not state.left)
        for w in (self.bar, self.holder):
            w.setVisible(bool(text))

    # -- stop everything and quit ------------------------------------------------------------------------------
    def quit(self) -> None:
        """Everything ends, is saved, and no process of ours is left; then the window closes by itself."""
        win = self.win
        if self.quitting or not self._agreed("stop_quit_ask", "stopall_quit_ask", "stopall_quit_btn", sa.PARTS):
            return
        self.quitting = True
        win.flush()
        opts = sa.options_from(win.settings)
        self._deadline = time.monotonic() + opts["stop_quit_wait_seconds"] + GRACE_SECONDS
        win.steam_login.stop()
        if opts["stop_quit_server"]:
            self._server = True
            in_background(self, lambda: self._end_server(opts["stop_quit_wait_seconds"]), self._server_ended)
        win.live.engine.begin_quit(opts)
        if not win.background.hidden:
            self._dialog = QuitDialog(win, self.finish)
            self._dialog.open()
        self._timer.start()
        self._poll()

    @staticmethod
    def _end_server(seconds: float) -> None:
        client = control.find_running()
        if client is not None and client.kind == control.KIND_SERVER:
            end_server(client, seconds)

    def _server_ended(self, res) -> None:
        self._server = False
        if isinstance(res, Exception):
            dlog_warn("stop", f"server mode: {res}")

    def _poll(self) -> None:
        live = self.win.live
        if (live.running or self._server) and time.monotonic() < self._deadline:
            if self._dialog is not None:
                left = sum(live.engine.stop_counts().values()) + int(self._server)
                self._dialog.text.setText(self.t("stopall_running", n=max(1, left)))
            return
        self.finish()

    def finish(self) -> None:
        """Close now; whatever did not listen is ended the hard way."""
        self._timer.stop()
        live = self.win.live
        if live.running:
            live.engine.kill_left()
            self.exit_wait = GRACE_SECONDS
        if self._dialog is not None:
            self._dialog.done(0)
            self._dialog = None
        self.win.leave(ask_first=False)
