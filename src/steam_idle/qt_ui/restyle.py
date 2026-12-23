"""Change theme and accent colour without freezing the window.

qfluentwidgets restyles every widget that exists, one after the other and also those on pages nobody looks at,
and it does so once for the theme and once more for the accent colour. With all pages opened that are about
6,000 style sheets for one click on a design. Here both changes are collected into one round:

* only widgets whose style sheet really becomes another one are touched,
* what is on screen is changed at once,
* everything else follows in short slices while the window stays usable. A page that is opened before its turn
  is changed while it is painted (qfluentwidgets does that for widgets with the property "dirty-qss").
"""
from __future__ import annotations

import time
import weakref

from PySide6.QtCore import QObject, QTimer
from PySide6.QtGui import QColor
from qfluentwidgets import Theme, qconfig
from qfluentwidgets.common.style_sheet import FluentStyleSheet, StyleSheetCompose, renderQss, styleSheetManager

SLICE_S = 0.006     # how long one background slice may keep the window busy
PAUSE_MS = 10       # and how long the window has for itself afterwards

_files: dict[str, str] = {}      # style sheet files never change while the program runs


class _Texts:
    """Finished style sheets for the current theme and colour. Most widgets share the same few."""

    def __init__(self):
        self._done: dict[str, str] = {}

    def of(self, source) -> str:
        if isinstance(source, StyleSheetCompose):
            return "\n".join([self.of(s) for s in source.sources])
        if isinstance(source, FluentStyleSheet):
            path = source.path()
            raw = _files.get(path)
            if raw is None:
                raw = _files[path] = source.content()
        else:
            raw = source.content()
        text = self._done.get(raw)
        if text is None:
            text = self._done[raw] = renderQss(raw)
        return text


class Restyler(QObject):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._texts = _Texts()
        self._queue: list = []
        self._theme_changed = False
        self._first = QTimer(self, singleShot=True, interval=0)
        self._first.timeout.connect(self.run)
        self._rest = QTimer(self, singleShot=True, interval=PAUSE_MS)
        self._rest.timeout.connect(self._slice)

    @property
    def waiting(self) -> int:
        return len(self._queue)

    def set(self, theme: Theme | None = None, color=None) -> None:
        """Take over a theme and/or an accent colour. The widgets follow in the next turn of the event loop, so
        several calls in a row cost one round."""
        if theme is not None:
            qconfig.set(qconfig.themeMode, theme, False)
            self._theme_changed = True
        if color is not None:
            qconfig.set(qconfig.themeColor, QColor(color), save=False)
        self._first.start()

    def run(self) -> None:
        self._first.stop()
        self._rest.stop()
        self._texts = _Texts()
        self._queue = []
        for widget, source in list(styleSheetManager.items()):
            try:
                if self._texts.of(source).rstrip() == widget.styleSheet().rstrip():
                    if widget.property("dirty-qss"):     # changed back before its turn came
                        widget.setProperty("dirty-qss", False)
                elif widget.isVisible() and not widget.visibleRegion().isEmpty():
                    self._apply(widget)
                else:
                    widget.setProperty("dirty-qss", True)
                    self._queue.append(weakref.ref(widget))
            except RuntimeError:        # deleted on the Qt side
                styleSheetManager.deregister(widget)
        if self._theme_changed:
            self._theme_changed = False
            qconfig.themeChangedFinished.emit()
        if self._queue:
            self._rest.start()

    def _apply(self, widget) -> None:
        if widget.property("dirty-qss"):
            widget.setProperty("dirty-qss", False)
        text = self._texts.of(styleSheetManager.source(widget))
        if text.rstrip() != widget.styleSheet().rstrip():
            widget.setStyleSheet(text)

    def _slice(self) -> None:
        end = time.perf_counter() + SLICE_S
        while self._queue and time.perf_counter() < end:
            widget = self._queue.pop()()
            if widget is None or widget not in styleSheetManager.widgets:
                continue
            try:
                if widget.property("dirty-qss"):         # otherwise it was painted, and changed, in the meantime
                    self._apply(widget)
            except RuntimeError:
                styleSheetManager.deregister(widget)
        if self._queue:
            self._rest.start()
