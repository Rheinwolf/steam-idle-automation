"""News about updates (v4.7.3): as a notification of Windows, in the window, or both.

Windows can keep notifications to itself (switched off, focus session). Then the notice appears in the
window as well, so that nothing gets lost.
"""
from __future__ import annotations

import contextlib
import io
from typing import Callable, Optional

from PySide6.QtCore import QObject, Qt, Signal

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import InfoBar, InfoBarIcon, InfoBarPosition, PushButton

from ..win_toast import Toasts, bar_values
from .common import plain

SYSTEM, WINDOW, BOTH = WHERE = ("system", "window", "both")
Button = tuple[str, str, Callable[[], None]]        # answer, text, what it does


class Notices(QObject):
    answered = Signal(str, str)         # from a thread of Windows

    def __init__(self, win, icon: str = "") -> None:
        super().__init__(win)
        self.win = win
        self.toasts = Toasts(plain(win.t("title")), icon, self.answered.emit)
        self.bars: dict[str, InfoBar] = {}
        self._todo: dict[str, dict[str, Callable[[], None]]] = {}
        self.answered.connect(self._answer)

    def show(self, tag: str, title: str, text: str, buttons: tuple[Button, ...] = (), *,
             click: Optional[Callable[[], None]] = None, status: Optional[str] = None, fraction: float = 0.0,
             left: str = "", icon: InfoBarIcon = InfoBarIcon.INFORMATION, duration: int = -1, closable: bool = True,
             bar_text: str = "") -> None:
        """``click`` = a click on the notification itself, else the window comes to the front.

        ``status`` = with a bar that is moved with :meth:`count`.
        """
        self.close(tag)
        where = self.win.settings.qt_update_note
        self._todo[tag] = {"open": click or self.win.background.show_window, **{key: fn for key, _text, fn in buttons}}
        told = where != WINDOW and self.toasts.show(tag, title, text, [(key, label) for key, label, _fn in buttons], status,
                                                    bar_values(fraction, left) if status is not None else None)
        if not told:
            self.win.background.notify(title, bar_text or text)       # next to the clock, if the window is hidden
        if where != SYSTEM or not told or not self.toasts.heard():
            self._bar(tag, title, bar_text or text, buttons, icon, duration, closable)

    def _bar(self, tag: str, title: str, text: str, buttons, icon, duration: int, closable: bool) -> None:
        bar = InfoBar(icon, title, text, orient=Qt.Orientation.Vertical, duration=duration, isClosable=closable,
                      position=InfoBarPosition.BOTTOM_RIGHT, parent=self.win)
        for key, label, _fn in buttons:
            btn = PushButton(label, bar)
            btn.clicked.connect(lambda _c=False, k=key: self._answer(tag, k))
            bar.addWidget(btn)
        bar.closedSignal.connect(lambda: self.bars.pop(tag, None) if self.bars.get(tag) is bar else None)
        self.bars[tag] = bar
        bar.show()          # only now: its place depends on its height, and the buttons belong to it

    def count(self, tag: str, fraction: float, left: str, text: str) -> None:
        self.toasts.update(tag, bar_values(fraction, left))
        if tag in self.bars:
            self.bars[tag].contentLabel.setText(text)

    def _answer(self, tag: str, button: str) -> None:
        todo = self._todo.get(tag, {})
        step = todo.get(button) or todo.get("open")
        self.close(tag)
        if step is not None:
            step()

    def close(self, tag: str) -> None:
        self._todo.pop(tag, None)
        self.toasts.hide(tag)
        bar = self.bars.pop(tag, None)
        if bar is not None:
            bar.close()

    def close_all(self) -> None:
        for tag in list(self._todo):
            self.close(tag)

    def __contains__(self, tag: str) -> bool:
        return tag in self._todo
