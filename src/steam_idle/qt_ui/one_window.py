"""One program per data folder (v3.7.7): a second start only brings the window of the first one to the front.

Two of them would both write the same settings and both start the same games. Analogy: whoever rings at a shop that is already
open is let in at the counter, instead of a second shop being built around the same till.

The lock says who is first (it goes away with its process, however that ends), the socket is the door bell.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Callable, Optional

from PySide6.QtCore import QLockFile, QObject, Signal
from PySide6.QtNetwork import QLocalServer, QLocalSocket

from .. import __version__, autostart, config as cfg, self_update
from ..debug_log import dlog_info, dlog_warn

CONNECT_MS = 1000
ANSWER_SECONDS = 25.0       # a window that is just being built, or stands still for a moment, answers late
CLOSING_SECONDS = 90.0      # the first one is closing its games: wait for it, then start as usual
MAX_BYTES = 2000
SHOWN, CLOSING = "shown", "closing"


def name_for(folder: Path) -> str:
    real = os.path.normcase(os.path.realpath(folder))
    return "SteamIdleAutomation-" + hashlib.sha256(real.encode("utf-8", "surrogatepass")).hexdigest()[:20]


class OneWindow(QObject):
    """Held by the first program. ``rang`` = somebody started a second one: (its version, by the system at sign-in)."""
    rang = Signal(str, bool)

    def __init__(self, folder: Path) -> None:
        super().__init__()
        self.name = name_for(folder)
        self.lock = QLockFile(str(Path(tempfile.gettempdir()) / f"{self.name}.lock"))
        self.lock.setStaleLockTime(0)       # only the end of the process counts, never its age
        self.server: Optional[QLocalServer] = None
        self.closing: Callable[[], bool] = lambda: False

    def take(self, wait_ms: int = 0) -> bool:
        if not self.lock.tryLock(wait_ms):
            return False
        self.listen()
        return True

    def listen(self) -> None:
        QLocalServer.removeServer(self.name)        # left behind by a crash (Linux, macOS)
        self.server = QLocalServer(self)
        self.server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)
        self.server.newConnection.connect(self._come_in)
        if not self.server.listen(self.name):
            dlog_warn("app", f"a second start will not be noticed: {self.server.errorString()}")

    def _come_in(self) -> None:
        while self.server is not None and (guest := self.server.nextPendingConnection()) is not None:
            guest.disconnected.connect(guest.deleteLater)
            guest.readyRead.connect(lambda g=guest: self._hear(g))
            if guest.bytesAvailable():
                self._hear(guest)

    def _hear(self, guest: QLocalSocket) -> None:
        if not guest.canReadLine():
            if guest.bytesAvailable() > MAX_BYTES:
                guest.abort()
            return
        try:
            said = json.loads(bytes(guest.readLine(MAX_BYTES).data()))
            version, quiet, pid = str(said["version"])[:20], bool(said["quiet"]), int(said["pid"])
        except (ValueError, KeyError, TypeError):
            guest.abort()
            return
        leaving = self.closing()
        guest.write((CLOSING if leaving else SHOWN).encode("ascii") + b"\n")
        guest.flush()
        dlog_info("app", f"a second start (process {pid}, v{version}{', at sign-in' if quiet else ''}): "
                         + ("it waits until this program has closed" if leaving else "it leaves the field to this window"))
        if not leaving:
            self.rang.emit(version, quiet)

    def shut_door(self) -> None:
        """Nobody answers from now on; the lock stays until the games are closed."""
        server, self.server = self.server, None
        if server is not None:
            server.close()

    def let_go(self) -> None:
        self.shut_door()
        self.lock.unlock()

    # -- the second program --------------------------------------------------------------
    def ring(self, quiet: bool) -> str:
        """What the first one says; "" = nobody opens, "?" = it is there but does not answer."""
        s = QLocalSocket()
        s.connectToServer(self.name)
        if not s.waitForConnected(CONNECT_MS):
            return ""
        if sys.platform == "win32":     # we were started by a click and may hand on the right to come to the front
            import ctypes
            ctypes.windll.user32.AllowSetForegroundWindow(-1)
        s.write(json.dumps({"version": __version__, "quiet": quiet, "pid": os.getpid()}).encode("ascii") + b"\n")
        s.flush()
        end = time.monotonic() + ANSWER_SECONDS
        while not s.canReadLine():
            left = int((end - time.monotonic()) * 1000)
            if left <= 0:
                return "?"
            if not s.waitForReadyRead(left) and s.state() != QLocalSocket.LocalSocketState.ConnectedState:
                return ""
        return bytes(s.readLine().data()).decode("ascii", "replace").strip()


def claim(argv: list[str], folder: Optional[Path] = None) -> Optional[OneWindow]:
    """The place of the first program, or None: another one runs and has come to the front, so end here."""
    me = OneWindow(cfg.DATA_DIR if folder is None else folder)
    after_update = self_update.parse_after_update(argv)[0] is not None
    if me.take(3000 if after_update else 0):
        return me
    if after_update:            # it takes over the games of the old one, so it must never step back
        dlog_warn("app", "the old program has not let go yet, starting anyway")
        me.listen()
        return me
    quiet, end = autostart.started_by_autostart(argv), time.monotonic() + CLOSING_SECONDS
    while time.monotonic() < end:
        answer = me.ring(quiet)
        if answer == SHOWN:
            return None
        if answer == "?":
            break
        if me.take(1000):
            return me
    dlog_warn("app", "another program holds this data folder but does not answer, starting anyway")
    me.listen()
    return me
