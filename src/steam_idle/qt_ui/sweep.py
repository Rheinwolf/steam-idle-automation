"""Python's clean-up of reference circles, only in the window's thread (v4.7.0).

By itself Python cleans up in whichever thread happens to create the next object. If that was the engine's thread
while the window was just building something, it could take a half-made Qt object apart: Qt objects belong to
the window's thread, and now and then the program crashed right after the start (segmentation fault).

So ``main()`` switches the automatic clean-up off before the first window, and a timer in the window's thread does it
instead: the new objects often (a millisecond or so), everything only while nobody is using the window. It stays off
until the process has ended (v5.0.0): while the program closes, other threads are still at work next to dead windows.

Analogy: the cleaner no longer walks in whenever somebody drops a sheet of paper, but comes round between two scenes.
"""
from __future__ import annotations

import gc
import threading
import time
from typing import Callable, Optional

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtGui import QGuiApplication

from ..update_auto import away_minutes

EVERY_MS = 500
YOUNG = 2_000           # so many new objects are worth a look
MIDDLE = 20             # after so many quick rounds the middle-aged ones too
FULL_S = 60.0           # everything at most this often ...
FULL_LATEST_S = 900.0   # ... and at the latest after this time, even if somebody is at the window
FULL_SHARE = 200        # a full round may take 1/200 of the time at most
QUIET_S = 3.0


def quiet() -> bool:
    """Would nobody notice a short stop? The window is not in front, or keys and mouse rest."""
    return QGuiApplication.applicationState() != Qt.ApplicationState.ApplicationActive or away_minutes() * 60 >= QUIET_S


class Sweeper(QObject):
    def __init__(self, parent: Optional[QObject] = None, is_quiet: Callable[[], bool] = quiet) -> None:
        super().__init__(parent)
        self._quiet = is_quiet
        self._timer = QTimer(self)
        self._timer.setInterval(EVERY_MS)
        self._timer.timeout.connect(self.sweep)
        self._rounds = 0
        self._full_at, self._full_took = time.monotonic(), 0.0
        self._was_on = False

    @property
    def running(self) -> bool:
        return self._timer.isActive()

    def start(self) -> None:
        if not self.running:
            self._was_on = gc.isenabled()
            gc.disable()
            self._timer.start()

    def stop(self) -> None:
        if self.running:
            self._timer.stop()
            if self._was_on:
                gc.enable()

    def sweep(self) -> int:
        """One round; returns the generation that was cleaned, -1 = nothing to do."""
        assert threading.current_thread() is threading.main_thread()
        since = time.monotonic() - self._full_at
        if since >= FULL_LATEST_S or (since >= max(FULL_S, self._full_took * FULL_SHARE) and self._quiet()):
            began = time.perf_counter()
            gc.collect()
            self._full_at, self._full_took, self._rounds = time.monotonic(), time.perf_counter() - began, 0
            return 2
        if gc.get_count()[0] < YOUNG:
            return -1
        self._rounds += 1
        generation = 1 if self._rounds % MIDDLE == 0 else 0
        gc.collect(generation)
        return generation
