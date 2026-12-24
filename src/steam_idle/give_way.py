"""The window goes first (no Qt needed).

Python lets only one thread run at a time. The window needs that place hundreds of times for one new page, because
every call into Qt hands it back for a moment, and each time a busy thread may snatch it away. On Windows the usual
remedy, a very short switch interval, backfires: less than a millisecond means "do not sleep at all" there, so
waiting threads spin. Three busy threads then got 4 % of their work done (measured: 592 instead of 15,148 rounds a
second) and one step of the window took 45 ms instead of 1.

So there are two states. While the window works, the interval is short and background loops wait at their next
:func:`breathe`. While it rests, which is nearly always, the interval is long and the background runs at full speed.
"""
from __future__ import annotations

import sys
import threading
import time

WORKING_S = 0.0001      # the window gets its turn at once
RESTING_S = 0.005 if sys.platform == "win32" else WORKING_S      # elsewhere short intervals really are short
PATIENCE_S = 0.5       # nobody waits longer than that: it might hold something the window needs

_free = threading.Event()
_free.set()
_working = False
_impatient = False      # somebody waited too long; until the window rests again nobody waits any more
_window = 0
_since = 0.0            # when the window began what it is doing now
gave_up = 0             # how often somebody waited too long (for measurements)


def window_works() -> None:
    """Called in the window's thread when it wakes up."""
    global _working, _impatient, _window, _since
    if not _working:
        _since = time.monotonic()
        sys.setswitchinterval(WORKING_S)
        _window = threading.get_ident()
        _impatient = False
        _free.clear()
        _working = True


def window_rests() -> None:
    global _working
    if _working:
        _working = False
        _free.set()
        sys.setswitchinterval(RESTING_S)


def busy() -> tuple[float, int, float]:
    """(when the window began, its thread, for how many seconds it has been at it); 0 seconds: it rests."""
    return _since, _window, time.monotonic() - _since if _working else 0.0


def breathe() -> None:
    """For loops on background threads: let the window go first. Costs next to nothing while it rests."""
    global _impatient, gave_up
    if _working and not _impatient and threading.get_ident() != _window and not _free.wait(PATIENCE_S):
        _impatient = True
        gave_up += 1
