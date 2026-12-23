"""Remember where the main window was: monitor, position, size and normal/maximized/fullscreen.

Like a bookmark in a book: when the app closes it notes the page (monitor + spot + size),
and the next start opens at the same page. If that monitor is gone (laptop undocked,
second screen unplugged), the window lands safely on a monitor that does exist instead
of opening somewhere off-screen where nobody can grab it.

The geometry logic is pure (testable everywhere); only :func:`list_monitors` talks to
Windows. On other systems it reports one monitor the size of the Tk screen.
"""
from __future__ import annotations

import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Optional

from . import safe_store

STATES = ("normal", "zoomed", "fullscreen")
# how much of the window's title bar must be visible on some monitor to keep the spot
MIN_VISIBLE_W = 120
MIN_VISIBLE_H = 40
TITLE_BAR_H = 32


@dataclass
class Monitor:
    """One screen. ``work`` excludes the taskbar; all values in physical pixels."""
    x: int
    y: int
    w: int
    h: int
    work: tuple[int, int, int, int] = (0, 0, 0, 0)  # x, y, w, h
    primary: bool = False
    name: str = ""

    def __post_init__(self) -> None:
        if not self.work or self.work[2] <= 0 or self.work[3] <= 0:
            self.work = (self.x, self.y, self.w, self.h)


@dataclass
class WindowState:
    x: int = 0
    y: int = 0
    w: int = 0
    h: int = 0
    state: str = "normal"          # normal | zoomed (maximized) | fullscreen
    monitor: str = ""              # Windows device name, e.g. \\.\DISPLAY2
    monitor_rect: list[int] = field(default_factory=list)  # x, y, w, h of that monitor when saved

    @property
    def valid(self) -> bool:
        return self.w >= 200 and self.h >= 150 and self.state in STATES

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Any) -> Optional["WindowState"]:
        if not isinstance(data, dict):
            return None
        try:
            st = cls(
                x=int(data.get("x", 0)), y=int(data.get("y", 0)),
                w=int(data.get("w", 0)), h=int(data.get("h", 0)),
                state=str(data.get("state", "normal")),
                monitor=str(data.get("monitor", "") or ""),
                monitor_rect=[int(v) for v in (data.get("monitor_rect") or [])][:4],
            )
        except (TypeError, ValueError):
            return None
        if st.state not in STATES:
            st.state = "normal"
        return st if st.valid else None


# -- geometry ---------------------------------------------------------------
_GEOMETRY = re.compile(r"^\s*(\d+)x(\d+)([+-])(-?\d+)([+-])(-?\d+)\s*$")


def parse_geometry(text: str) -> Optional[tuple[int, int, int, int]]:
    """``"1200x800+-1900+40"`` -> (x, y, w, h). Tk writes ``+-`` for negative positions."""
    m = _GEOMETRY.match(str(text or ""))
    if not m:
        return None
    w, h = int(m.group(1)), int(m.group(2))
    x = int(m.group(4)) * (-1 if m.group(3) == "-" else 1)
    y = int(m.group(6)) * (-1 if m.group(5) == "-" else 1)
    return x, y, w, h


def format_geometry(x: int, y: int, w: int, h: int) -> str:
    """Tk geometry string; ``+-1900`` puts the window on a monitor left of the primary one."""
    return f"{int(w)}x{int(h)}+{int(x)}+{int(y)}"


def _overlap(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int]:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    ow = min(ax + aw, bx + bw) - max(ax, bx)
    oh = min(ay + ah, by + bh) - max(ay, by)
    return max(0, ow), max(0, oh)


def monitor_of(x: int, y: int, w: int, h: int, monitors: list[Monitor]) -> Optional[Monitor]:
    """The monitor that holds most of the rectangle (None when it is on no monitor at all)."""
    best, best_area = None, 0
    for m in monitors:
        ow, oh = _overlap((x, y, w, h), (m.x, m.y, m.w, m.h))
        if ow * oh > best_area:
            best, best_area = m, ow * oh
    return best


def primary_of(monitors: list[Monitor]) -> Monitor:
    for m in monitors:
        if m.primary:
            return m
    return monitors[0]


def _title_visible(x: int, y: int, w: int, monitors: list[Monitor]) -> bool:
    """Can the user still grab the title bar? (enough of it lies inside some work area)"""
    bar = (x, y, w, TITLE_BAR_H)
    for m in monitors:
        ow, oh = _overlap(bar, m.work)
        if ow >= min(MIN_VISIBLE_W, w) and oh >= min(MIN_VISIBLE_H, TITLE_BAR_H) - 12:
            return True
    return False


def _fit_into(x: int, y: int, w: int, h: int, area: tuple[int, int, int, int],
              min_w: int, min_h: int) -> tuple[int, int, int, int]:
    """Shrink to the area if needed and push the window inside it."""
    ax, ay, aw, ah = area
    w = max(min(w, aw), min(min_w, aw))
    h = max(min(h, ah), min(min_h, ah))
    x = min(max(x, ax), ax + aw - w)
    y = min(max(y, ay), ay + ah - h)
    return x, y, w, h


def _centered(w: int, h: int, m: Monitor, min_w: int, min_h: int) -> tuple[int, int, int, int]:
    ax, ay, aw, ah = m.work
    w = max(min(w, aw), min(min_w, aw))
    h = max(min(h, ah), min(min_h, ah))
    return ax + (aw - w) // 2, ay + (ah - h) // 3, w, h


def follow_monitor(normal: tuple[int, int, int, int], now: tuple[int, int, int, int],
                   monitors: list[Monitor]) -> tuple[int, int, int, int]:
    """The normal rectangle to remember for a maximized or fullscreen window (v4.2.9).

    The window may have been moved to another monitor while it was maximized
    (Win+Shift+arrow): the rectangle goes along, or it would open on the old one.
    """
    source, target = monitor_of(*normal, monitors), monitor_of(*now, monitors)
    if target is None or target is source:
        return normal
    ox, oy = (normal[0] - source.x, normal[1] - source.y) if source is not None else (40, 40)
    return _fit_into(target.x + ox, target.y + oy, normal[2], normal[3], target.work, 0, 0)


def restore_rect(saved: WindowState, monitors: list[Monitor], min_w: int = 640,
                 min_h: int = 480) -> tuple[tuple[int, int, int, int], Monitor, str]:
    """Where to put the window now. Returns ((x, y, w, h), monitor, how).

    ``how`` explains the decision (for the debug log): ``same`` (spot still visible),
    ``moved`` (the same monitor now sits elsewhere, e.g. rearranged in Windows display
    settings), ``fallback`` (monitor gone -> centred on the primary monitor).
    """
    if not monitors:
        monitors = [Monitor(0, 0, max(saved.w, 1024), max(saved.h, 768), primary=True)]
    x, y, w, h = saved.x, saved.y, saved.w, saved.h
    named = next((m for m in monitors if saved.monitor and m.name == saved.monitor), None)
    if _title_visible(x, y, w, monitors):
        target = monitor_of(x, y, w, h, monitors) or named or primary_of(monitors)
        rect = _fit_into(x, y, w, h, target.work, min_w, min_h)
        return rect, target, "same"
    if named is not None and len(saved.monitor_rect) == 4:
        ox, oy = x - saved.monitor_rect[0], y - saved.monitor_rect[1]
        rect = _fit_into(named.x + ox, named.y + oy, w, h, named.work, min_w, min_h)
        return rect, named, "moved"
    target = primary_of(monitors)
    return _centered(w, h, target, min_w, min_h), target, "fallback"


def last_place(saved: Optional[WindowState], monitors: list[Monitor]) -> tuple[int, int, int, int]:
    """v4.5.6: what a pop-up is centred over while the window itself is not on the screen.

    Where the window was: the whole monitor when it was maximized. Never saved, or its monitor is gone:
    the main monitor.
    """
    if saved is None:
        return primary_of(monitors).work
    rect, monitor, how = restore_rect(saved, monitors)
    return rect if saved.state == "normal" and how != "fallback" else monitor.work


def keep_inside(x: int, y: int, w: int, h: int, over: tuple[int, int, int, int],
                monitors: list[Monitor]) -> tuple[int, int]:
    """Push a pop-up back onto the monitor that holds ``over``; a too big one starts at its top left."""
    monitor = monitor_of(*over, monitors)
    if monitor is None:
        return x, y
    ax, ay, aw, ah = monitor.work
    return max(ax, min(x, ax + aw - w)), max(ay, min(y, ay + ah - h))


# -- monitors ----------------------------------------------------------------
def list_monitors(screen_w: int = 1920, screen_h: int = 1080) -> list[Monitor]:
    """All monitors (Windows: real list via EnumDisplayMonitors; elsewhere: one Tk screen)."""
    if sys.platform == "win32":
        try:
            found = _win_monitors()
            if found:
                return found
        except Exception:  # noqa: BLE001 - a missing API must never stop the app from starting
            pass
    return [Monitor(0, 0, int(screen_w), int(screen_h), primary=True, name="screen")]


def _win_monitors() -> list[Monitor]:  # pragma: no cover - Windows only
    import ctypes
    from ctypes import wintypes

    class MONITORINFOEXW(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT),
                    ("rcWork", wintypes.RECT), ("dwFlags", wintypes.DWORD),
                    ("szDevice", wintypes.WCHAR * 32)]

    user32 = ctypes.windll.user32
    result: list[Monitor] = []
    proc_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HMONITOR, wintypes.HDC,
                                   ctypes.POINTER(wintypes.RECT), wintypes.LPARAM)
    user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.c_void_p]
    user32.GetMonitorInfoW.restype = wintypes.BOOL

    def callback(hmon, _hdc, _rect, _data):
        info = MONITORINFOEXW()
        info.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(info)):
            r, wk = info.rcMonitor, info.rcWork
            result.append(Monitor(r.left, r.top, r.right - r.left, r.bottom - r.top,
                                  work=(wk.left, wk.top, wk.right - wk.left, wk.bottom - wk.top),
                                  primary=bool(info.dwFlags & 1), name=info.szDevice))
        return True

    user32.EnumDisplayMonitors.argtypes = [wintypes.HDC, ctypes.c_void_p, proc_type, wintypes.LPARAM]
    user32.EnumDisplayMonitors(None, None, proc_type(callback), 0)
    return result


def on_other_monitor(root: Any, rect: tuple[int, int, int, int]) -> bool:
    """Windows: is the window of ``root`` on another monitor than most of ``rect``?"""
    if sys.platform != "win32":
        return False
    try:  # pragma: no cover - Windows only
        import ctypes
        from ctypes import wintypes

        user32 = ctypes.windll.user32
        user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
        user32.MonitorFromWindow.restype = wintypes.HMONITOR
        user32.MonitorFromRect.argtypes = [ctypes.POINTER(wintypes.RECT), wintypes.DWORD]
        user32.MonitorFromRect.restype = wintypes.HMONITOR
        x, y, w, h = rect
        want = user32.MonitorFromRect(ctypes.byref(wintypes.RECT(x, y, x + w, y + h)), 2)
        have = user32.MonitorFromWindow(int(root.wm_frame(), 16), 2)
        return bool(want and have and want != have)
    except Exception:  # noqa: BLE001 - only a check, the window stays usable
        return False


def minimized_from_maximized(root: Any) -> Optional[bool]:
    """Windows: will the minimized window of ``root`` come back maximized? None = cannot tell."""
    if sys.platform != "win32":
        return None
    try:  # pragma: no cover - Windows only
        import ctypes
        from ctypes import wintypes

        class WINDOWPLACEMENT(ctypes.Structure):
            _fields_ = [("length", wintypes.UINT), ("flags", wintypes.UINT), ("showCmd", wintypes.UINT),
                        ("ptMinPosition", wintypes.POINT), ("ptMaxPosition", wintypes.POINT),
                        ("rcNormalPosition", wintypes.RECT)]

        get = ctypes.WinDLL("user32").GetWindowPlacement
        get.argtypes = [wintypes.HWND, ctypes.POINTER(WINDOWPLACEMENT)]
        get.restype = wintypes.BOOL
        place = WINDOWPLACEMENT(length=ctypes.sizeof(WINDOWPLACEMENT))
        if not get(int(root.wm_frame(), 16), ctypes.byref(place)) or place.showCmd != 2:  # SW_SHOWMINIMIZED
            return None
        return bool(place.flags & 2)    # WPF_RESTORETOMAXIMIZED
    except Exception:  # noqa: BLE001 - then the last state we saw counts
        return None


# -- file --------------------------------------------------------------------
def load(path: Path) -> Optional[WindowState]:
    try:
        return WindowState.from_dict(safe_store.read_json(path, None, expect=dict))
    except OSError:
        return None


def save(path: Path, state: WindowState) -> bool:
    if not state.valid:
        return False
    try:
        safe_store.atomic_write_json(path, state.to_dict())
        return True
    except OSError:
        return False
