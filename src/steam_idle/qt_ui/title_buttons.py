"""The boxes in the title bar: look for an update and the change log (v2.3.5), and the way out of full screen (v3.7.7).

The one for updates always says how things stand: look -> looking -> "Update to vX" -> loading -> the countdown.
"""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import QObject, Qt

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, PrimaryPushButton, PushButton

from .common import mnemonic_safe, plain

HEIGHT = 30
SPARE = 40          # stays free between the boxes and the buttons of the window, to hold and move it
NOW, WINDOW = CLICKS = ("now", "window")


class TitleButtons(QObject):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t, self.updates = win, win.t, win.updates
        bar = win.titleBar
        self.look = PushButton(FIF.SYNC, "", bar)
        self.update = PrimaryPushButton(FIF.UPDATE, "", bar)      # the same box as soon as there is a version
        self.log = PushButton(FIF.HISTORY, "", bar)
        self.leave = PrimaryPushButton(FIF.BACK_TO_WINDOW, "", bar)
        self.leave.hide()
        self.texts = {self.log: plain(self.t("tb_log")), self.leave: plain(self.t("full_leave"))}
        self.leave.clicked.connect(lambda: win.background.full.leave("the button"))
        self.look.clicked.connect(lambda: self.updates.check(manual=True))
        self.update.clicked.connect(self._go)
        self.log.clicked.connect(lambda: self.updates.show_log())
        at = bar.hBoxLayout.indexOf(bar.titleLabel) + 1
        bar.hBoxLayout.insertSpacing(at, 16)
        for n, button in enumerate((self.leave, self.look, self.update, self.log)):
            button.setFixedHeight(HEIGHT)
            button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
            bar.hBoxLayout.insertWidget(at + 1 + 2 * n, button, 0, Qt.AlignmentFlag.AlignVCenter)
            bar.hBoxLayout.insertSpacing(at + 2 + 2 * n, 4)
        self.updates.changed.connect(self.sync)
        self.sync()

    def _go(self) -> None:
        self.updates.go(ask_first=self.win.settings.qt_title_click == WINDOW)

    def sync(self) -> None:
        u, t, s = self.updates, self.t, self.win.settings
        version = u.found.version if u.found is not None else ""
        if u.count is not None:
            text = t("tb_count", version=version, seconds=u.count)
        elif u.busy and version:
            text = t("tb_loading", version=version, percent=u.percent) if u.percent is not None else u.text
        elif version:
            text = t("tb_update", version=version)
        else:
            text = t("tb_looking" if u.checking else "tb_look")
        text = plain(text)
        self.texts[self.look] = self.texts[self.update] = text
        self.look.setVisible(s.qt_title_update and not version)
        self.look.setEnabled(not u.checking and not u.busy)
        self.update.setVisible(bool(s.qt_title_update and version))
        self.update.setEnabled(not u.busy)
        self.log.setVisible(s.qt_title_log)
        self.leave.setVisible(self.win.isFullScreen())
        self.fit()

    def fit(self) -> None:
        """Without room for the words only the icons stay; the words are in the hint then."""
        bar = self.win.titleBar
        shown = [b for b in (self.leave, self.look, self.update, self.log) if not b.isHidden()]
        for button in shown:
            text = self.texts[button]
            if button.text() != mnemonic_safe(text):
                button.setText(mnemonic_safe(text))
            button.setToolTip(plain(self.t("full_leave_hint")) if button is self.leave else text)
            button.setMinimumWidth(0)
            button.setMaximumWidth(16777215)
        window = sum(b.width() for b in (bar.minBtn, bar.maxBtn, bar.closeBtn))
        room = bar.width() - window - SPARE - bar.titleLabel.sizeHint().width() - 60
        for button in reversed(shown):          # the change log gives way first
            if sum(b.sizeHint().width() for b in shown) <= room:
                break
            button.setText("")
            button.setFixedWidth(HEIGHT + 8)
