"""Free Packages waits for a new Steam sign-in; everything else keeps running (v4.4.3).

Steam's web login lasts about a day. When it has run out and cannot be renewed quietly, the claimer
stays in this wait instead of ending behind a message box. It goes on as soon as a new login is there,
no matter where it came from: the sign-in window, the settings or a later quiet renewal.
"""
from __future__ import annotations

import threading
import time
from typing import Callable

LOOK_SECONDS = 2.0
RENEW_SECONDS = 60 * 60.0       # how often the quiet way is tried again meanwhile


def wait_for_login(stop: threading.Event, dead: str, *, current: Callable[[], tuple[str, str]],
                   accept: Callable[[str, str], bool], renew: Callable[[], bool], online: Callable[[], bool],
                   show: Callable[[], None]) -> bool:
    """``True``: signed in again, go on. ``False``: stopped.

    ``dead`` is the cookie that does not work any more, ``current`` what the settings hold now,
    ``accept`` tries that one and takes it over, ``renew`` is the quiet way through the saved sign-in.
    """
    next_renewal = time.monotonic() + RENEW_SECONDS
    while not stop.is_set():
        show()
        sessionid, secure = current()
        if sessionid and secure and secure != dead:
            if accept(sessionid, secure):
                return True
            if online():
                dead = secure       # Steam refused this one too; without internet it is asked again
        if time.monotonic() >= next_renewal:
            next_renewal = time.monotonic() + RENEW_SECONDS
            if online() and renew():
                return True
        stop.wait(LOOK_SECONDS)
    return False
