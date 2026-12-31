"""Free Packages waits for a new Steam sign-in; everything else keeps running (v2.0.0).

Steam's web login lasts about a day. When it has run out and cannot be renewed quietly, the claimer
stays in this wait instead of ending behind a message box. It goes on as soon as a new login is there,
no matter where it came from: the sign-in window, the settings or a later quiet renewal.
"""
from __future__ import annotations

import threading
import time
from typing import Callable, Optional

from . import community_login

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


EARLY_SECONDS = 3 * 60 * 60.0       # Steam's web login lasts about a day; this long before its end it is renewed
EARLY_RETRY_SECONDS = 30 * 60.0
LATE_RETRY_SECONDS = 6 * 60 * 60.0  # it ran out and there is no saved sign-in: ask rarely


def seconds_left(secure: str, now: Optional[float] = None) -> Optional[float]:
    """How long this ``steamLoginSecure`` still counts; ``None`` when it does not say."""
    ends = community_login.claims(community_login.split(secure)[1]).get("exp")
    return ends - (time.time() if now is None else now) if isinstance(ends, (int, float)) else None


class EarlyRenewal:
    """Says when to renew quietly, so that in the normal case nothing ever has to pause."""

    def __init__(self) -> None:
        self._tried, self._at = "", 0.0

    def due(self, secure: str, now: Optional[float] = None) -> bool:
        now = time.time() if now is None else now
        left = seconds_left(secure, now)
        if left is None or left > EARLY_SECONDS:
            return False
        pause = EARLY_RETRY_SECONDS if left > 0 else LATE_RETRY_SECONDS
        if secure == self._tried and 0 <= now - self._at < pause:
            return False
        self._tried, self._at = secure, now
        return True


LOOK_AFTER_SECONDS = 10 * 60.0      # after the start; by then the program has settled


def ends_for_good(secure: str, renewable: Optional[bool], now: Optional[float] = None) -> int:
    """When the login of today ends without a new one (a time stamp); 0 = it renews itself, or nobody knows."""
    left = seconds_left(secure, now) if secure and renewable is False else None
    return int((time.time() if now is None else now) + left) if left is not None and left > 0 else 0


class EndWarning:
    """v3.7.3: a login that cannot renew itself is told about while it still works, once for each.

    After a new Windows the login of the day came along in the transfer file, the saved sign-in did not:
    it is bound to the old Windows. Everything went on for a day and then stood still.
    """

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock, self._since = clock, clock()
        self._told, self._looked = "", False

    def due(self, secure: str, renewable: Optional[bool], now: Optional[float] = None) -> int:
        """Hours that are left when it is time to say so, else 0."""
        now = time.time() if now is None else now
        ends = ends_for_good(secure, renewable, now)
        if not ends or secure == self._told:
            return 0
        self._told = secure
        return max(1, round((ends - now) / 3600))

    def look(self, secure: str, renewable: Optional[bool]) -> bool:
        """True once: nobody has found out yet whether the saved sign-in still works."""
        if self._looked or not secure or renewable is not None or self._clock() - self._since < LOOK_AFTER_SECONDS:
            return False
        self._looked = True
        return True
