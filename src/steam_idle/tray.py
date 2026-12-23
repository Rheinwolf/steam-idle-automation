"""Icon in the notification area of the Windows taskbar (the little icons next to the clock).

No extra packages: it talks to Windows directly through ``ctypes`` (Shell_NotifyIconW),
the same way the app already talks to Steam's DLL. Think of it as a doorbell next to
the clock: the app keeps working behind the closed door, a left click opens the small
overview, a right click shows the menu (open, start/stop, quit).

All Windows calls run on one background thread that owns a hidden window and its
message loop. The Tk side never touches that thread directly:

* menu entries are a plain list the app swaps in (:meth:`TrayIcon.set_menu`),
* clicks are reported through callbacks that the app forwards into its own event queue.

On macOS and Linux :func:`is_supported` is False and the app falls back to minimizing.
"""
from __future__ import annotations

import ctypes
import itertools
import os
import sys
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

# -- Win32 constants -----------------------------------------------------------
WM_NULL = 0x0000
WM_DESTROY = 0x0002
WM_CLOSE = 0x0010
WM_COMMAND = 0x0111
WM_USER = 0x0400
WM_LBUTTONUP = 0x0202
WM_LBUTTONDBLCLK = 0x0203
WM_RBUTTONUP = 0x0205
WM_CONTEXTMENU = 0x007B
WM_TRAY = WM_USER + 20            # our own "something happened at the icon" message
WM_CHECK = WM_USER + 21           # "is the icon still there?", see TrayIcon.check
NIN_BALLOONUSERCLICK = WM_USER + 5

NIM_ADD, NIM_MODIFY, NIM_DELETE = 0, 1, 2
NIF_MESSAGE, NIF_ICON, NIF_TIP, NIF_INFO, NIF_SHOWTIP = 0x01, 0x02, 0x04, 0x10, 0x80
NIIF_INFO, NIIF_NOSOUND = 0x01, 0x10

MF_STRING, MF_GRAYED, MF_DISABLED, MF_CHECKED, MF_SEPARATOR = 0x0, 0x1, 0x2, 0x8, 0x800
TPM_RIGHTBUTTON, TPM_RETURNCMD, TPM_NONOTIFY, TPM_BOTTOMALIGN = 0x2, 0x100, 0x80, 0x20
IMAGE_ICON, LR_LOADFROMFILE, LR_DEFAULTSIZE = 1, 0x10, 0x40
IDI_APPLICATION = 32512

TIP_MAX = 127                     # szTip holds 128 WCHARs including the terminator
INFO_MAX = 255
TITLE_MAX = 63
TASKBAR_SETTINGS = "ms-settings:taskbar"     # documented address of that page in the Windows settings


def is_supported() -> bool:
    return sys.platform == "win32"


def clip(text: str, limit: int) -> str:
    """Windows cuts long texts hard; cut them nicely with an ellipsis instead."""
    text = str(text or "").replace("\x00", "")
    return text if len(text) <= limit else text[: max(0, limit - 1)].rstrip() + "…"


@dataclass
class MenuItem:
    """One line of the right-click menu. ``action`` "" + ``enabled`` False = info line."""
    text: str = ""
    action: str = ""
    enabled: bool = True
    checked: bool = False
    default: bool = False         # shown in bold; Windows' "double click does this" entry
    separator: bool = False

    @classmethod
    def sep(cls) -> "MenuItem":
        return cls(separator=True)

    @classmethod
    def info(cls, text: str) -> "MenuItem":
        return cls(text=text, enabled=False)


# -- ctypes structures (defined on every system so tests can check their layout) ---
class GUID(ctypes.Structure):
    _fields_ = [("Data1", ctypes.c_uint32), ("Data2", ctypes.c_uint16),
                ("Data3", ctypes.c_uint16), ("Data4", ctypes.c_ubyte * 8)]


class NOTIFYICONDATAW(ctypes.Structure):
    _fields_ = [
        ("cbSize", ctypes.c_uint32),
        ("hWnd", ctypes.c_void_p),
        ("uID", ctypes.c_uint32),
        ("uFlags", ctypes.c_uint32),
        ("uCallbackMessage", ctypes.c_uint32),
        ("hIcon", ctypes.c_void_p),
        ("szTip", ctypes.c_wchar * 128),
        ("dwState", ctypes.c_uint32),
        ("dwStateMask", ctypes.c_uint32),
        ("szInfo", ctypes.c_wchar * 256),
        ("uVersion", ctypes.c_uint32),       # union with uTimeout
        ("szInfoTitle", ctypes.c_wchar * 64),
        ("dwInfoFlags", ctypes.c_uint32),
        ("guidItem", GUID),
        ("hBalloonIcon", ctypes.c_void_p),
    ]


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


class MSG(ctypes.Structure):
    _fields_ = [("hwnd", ctypes.c_void_p), ("message", ctypes.c_uint), ("wParam", ctypes.c_size_t),
                ("lParam", ctypes.c_ssize_t), ("time", ctypes.c_uint32), ("pt", POINT),
                ("lPrivate", ctypes.c_uint32)]


LRESULT = ctypes.c_ssize_t
WNDPROC = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)(
    LRESULT, ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t)


class WNDCLASSEXW(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("style", ctypes.c_uint), ("lpfnWndProc", WNDPROC),
                ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int), ("hInstance", ctypes.c_void_p),
                ("hIcon", ctypes.c_void_p), ("hCursor", ctypes.c_void_p), ("hbrBackground", ctypes.c_void_p),
                ("lpszMenuName", ctypes.c_wchar_p), ("lpszClassName", ctypes.c_wchar_p),
                ("hIconSm", ctypes.c_void_p)]


def _api():  # pragma: no cover - Windows only
    """Declare the handful of Windows functions with exact 64-bit-safe signatures."""
    from ctypes import wintypes
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    shell32 = ctypes.WinDLL("shell32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    vp, u, i = ctypes.c_void_p, ctypes.c_uint, ctypes.c_int
    sig = {
        (user32, "RegisterClassExW"): ([ctypes.POINTER(WNDCLASSEXW)], wintypes.ATOM),
        (user32, "UnregisterClassW"): ([ctypes.c_wchar_p, vp], wintypes.BOOL),
        (user32, "CreateWindowExW"): ([wintypes.DWORD, ctypes.c_wchar_p, ctypes.c_wchar_p, wintypes.DWORD,
                                       i, i, i, i, vp, vp, vp, vp], vp),
        (user32, "DefWindowProcW"): ([vp, u, ctypes.c_size_t, ctypes.c_ssize_t], LRESULT),
        (user32, "DestroyWindow"): ([vp], wintypes.BOOL),
        (user32, "PostMessageW"): ([vp, u, ctypes.c_size_t, ctypes.c_ssize_t], wintypes.BOOL),
        (user32, "GetMessageW"): ([ctypes.POINTER(MSG), vp, u, u], wintypes.BOOL),
        (user32, "TranslateMessage"): ([ctypes.POINTER(MSG)], wintypes.BOOL),
        (user32, "DispatchMessageW"): ([ctypes.POINTER(MSG)], LRESULT),
        (user32, "PostQuitMessage"): ([i], None),
        (user32, "RegisterWindowMessageW"): ([ctypes.c_wchar_p], u),
        (user32, "LoadImageW"): ([vp, ctypes.c_wchar_p, u, i, i, u], vp),
        (user32, "LoadIconW"): ([vp, vp], vp),
        (user32, "DestroyIcon"): ([vp], wintypes.BOOL),
        (user32, "CreatePopupMenu"): ([], vp),
        (user32, "AppendMenuW"): ([vp, u, ctypes.c_size_t, ctypes.c_wchar_p], wintypes.BOOL),
        (user32, "SetMenuDefaultItem"): ([vp, u, u], wintypes.BOOL),
        (user32, "TrackPopupMenu"): ([vp, u, i, i, i, vp, vp], ctypes.c_int),
        (user32, "DestroyMenu"): ([vp], wintypes.BOOL),
        (user32, "GetCursorPos"): ([ctypes.POINTER(POINT)], wintypes.BOOL),
        (user32, "SetForegroundWindow"): ([vp], wintypes.BOOL),
        (shell32, "Shell_NotifyIconW"): ([wintypes.DWORD, ctypes.POINTER(NOTIFYICONDATAW)], wintypes.BOOL),
        (kernel32, "GetModuleHandleW"): ([ctypes.c_wchar_p], vp),
    }
    for (dll, name), (args, res) in sig.items():
        fn = getattr(dll, name)
        fn.argtypes = args
        fn.restype = res
    return user32, shell32, kernel32


def open_taskbar_settings() -> None:
    """Only the user can bring an icon out from behind the ^ arrow; this opens the page for it."""
    os.startfile(TASKBAR_SETTINGS)  # type: ignore[attr-defined]


def refresh_pause(cost: float, hidden: bool) -> float:
    """Seconds until menu and tooltip are refreshed again. ``cost``: how long that held up the program.

    A big library costs a tenth of a second, which would be felt in an open window. That window
    shows the numbers itself, so there the icon has time.
    """
    return min(30.0, max(3.0, cost * 100)) if hidden else 30.0


class TrayIcon:
    """The notification-area icon. Create, :meth:`start`, then :meth:`stop` on exit.

    ``on_click(kind, x, y)`` is called from the tray thread with kind ``"left"``,
    ``"double"`` or ``"balloon"`` and the mouse position; ``on_action(action)`` when a
    menu entry is picked. Both must only hand the work over to the GUI thread.
    """

    _numbers = itertools.count(1)

    def __init__(self, tooltip: str, icon_path: Optional[Path],
                 on_click: Callable[[str, int, int], None],
                 on_action: Callable[[str], None]) -> None:
        self._tooltip = clip(tooltip, TIP_MAX)
        self._icon_path = icon_path
        self._on_click = on_click
        self._on_action = on_action
        self._menu: list[MenuItem] = []
        self._lock = threading.Lock()
        # One window class per icon: a shared one would send the messages of a second icon to the first.
        self._CLASS = f"SteamIdleAutomationTray{next(self._numbers)}"
        self._thread: Optional[threading.Thread] = None
        self._ready = threading.Event()
        self._hwnd = None
        self._hicon = None
        self._owns_icon = False
        self._added = False
        self._wndproc = None          # keep the callback alive while Windows may call it
        self._taskbar_created = 0
        self.error = ""

    # -- public, any thread ------------------------------------------------------
    @property
    def running(self) -> bool:
        return self._thread is not None and self._thread.is_alive() and self._added

    def start(self, timeout: float = 3.0) -> bool:
        if not is_supported():
            self.error = "notification area icons need Windows"
            return False
        if self._thread is not None and self._thread.is_alive():
            return self._added
        self._ready.clear()
        self._thread = threading.Thread(target=self._run, name="tray-icon", daemon=True)
        self._thread.start()
        self._ready.wait(timeout)
        return self._added

    def stop(self, timeout: float = 2.0) -> None:
        thread = self._thread
        if thread is None:
            return
        if self._hwnd and is_supported():
            try:
                self._user32.PostMessageW(self._hwnd, WM_CLOSE, 0, 0)
            except Exception:  # noqa: BLE001
                pass
        thread.join(timeout)
        self._thread = None

    def set_menu(self, items: list[MenuItem]) -> None:
        with self._lock:
            self._menu = list(items)

    def set_tooltip(self, text: str) -> None:
        text = clip(text, TIP_MAX)
        if text == self._tooltip:
            return
        self._tooltip = text
        if self._added:
            nid = self._nid(NIF_TIP | NIF_SHOWTIP)
            self._shell32.Shell_NotifyIconW(NIM_MODIFY, ctypes.byref(nid))

    def check(self) -> None:
        """Puts the icon back if Windows lost it. The tray thread does it: a busy Explorer must not hold up the window."""
        if self._hwnd:
            self._user32.PostMessageW(self._hwnd, WM_CHECK, 0, 0)

    def notify(self, title: str, text: str) -> bool:
        """Small speech bubble / toast next to the clock (no sound)."""
        if not self._added:
            return False
        nid = self._nid(NIF_INFO)
        nid.szInfoTitle = clip(title, TITLE_MAX)
        nid.szInfo = clip(text, INFO_MAX)
        nid.dwInfoFlags = NIIF_INFO | NIIF_NOSOUND
        return bool(self._shell32.Shell_NotifyIconW(NIM_MODIFY, ctypes.byref(nid)))

    # -- tray thread ---------------------------------------------------------------
    def _nid(self, flags: int) -> NOTIFYICONDATAW:
        nid = NOTIFYICONDATAW()
        nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
        nid.hWnd = self._hwnd
        nid.uID = 1
        nid.uFlags = flags
        nid.uCallbackMessage = WM_TRAY
        nid.hIcon = self._hicon
        nid.szTip = self._tooltip
        return nid

    def _add_icon(self) -> bool:
        """Updates the icon, or adds it when Windows does not know it (any more)."""
        nid = self._nid(NIF_MESSAGE | NIF_ICON | NIF_TIP | NIF_SHOWTIP)
        self._added = any(self._shell32.Shell_NotifyIconW(how, ctypes.byref(nid)) for how in (NIM_MODIFY, NIM_ADD))
        if not self._added:
            self.error = f"Shell_NotifyIconW failed ({ctypes.get_last_error()})"
        return self._added

    def _run(self) -> None:  # pragma: no cover - Windows only
        try:
            self._user32, self._shell32, kernel32 = _api()
            hinst = kernel32.GetModuleHandleW(None)
            self._wndproc = WNDPROC(self._proc)
            wc = WNDCLASSEXW()
            wc.cbSize = ctypes.sizeof(WNDCLASSEXW)
            wc.lpfnWndProc = self._wndproc
            wc.hInstance = hinst
            wc.lpszClassName = self._CLASS
            self._user32.RegisterClassExW(ctypes.byref(wc))  # 0 if already registered: fine
            self._hwnd = self._user32.CreateWindowExW(0, self._CLASS, self._CLASS, 0, 0, 0, 0, 0,
                                                      None, None, hinst, None)
            if not self._hwnd:
                self.error = f"CreateWindowExW failed ({ctypes.get_last_error()})"
                return
            self._taskbar_created = self._user32.RegisterWindowMessageW("TaskbarCreated")
            if self._icon_path is not None and Path(self._icon_path).is_file():
                self._hicon = self._user32.LoadImageW(None, str(self._icon_path), IMAGE_ICON, 0, 0,
                                                      LR_LOADFROMFILE | LR_DEFAULTSIZE)
                self._owns_icon = bool(self._hicon)
            if not self._hicon:
                self._hicon = self._user32.LoadIconW(None, ctypes.c_void_p(IDI_APPLICATION))
            self._add_icon()
        except Exception as exc:  # noqa: BLE001
            self.error = str(exc)
            return
        finally:
            self._ready.set()
        msg = MSG()
        while self._user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            self._user32.TranslateMessage(ctypes.byref(msg))
            self._user32.DispatchMessageW(ctypes.byref(msg))
        self._added = False
        if self._owns_icon and self._hicon:
            self._user32.DestroyIcon(self._hicon)
        self._user32.UnregisterClassW(self._CLASS, None)

    def _cursor(self) -> tuple[int, int]:  # pragma: no cover - Windows only
        pt = POINT()
        self._user32.GetCursorPos(ctypes.byref(pt))
        return pt.x, pt.y

    def _proc(self, hwnd, msg, wparam, lparam):  # pragma: no cover - Windows only
        try:
            if msg == WM_TRAY:
                event = lparam & 0xFFFF
                if event == WM_LBUTTONUP:
                    self._on_click("left", *self._cursor())
                elif event == WM_LBUTTONDBLCLK:
                    self._on_click("double", *self._cursor())
                elif event in (WM_RBUTTONUP, WM_CONTEXTMENU):
                    self._show_menu(hwnd)
                elif event == NIN_BALLOONUSERCLICK:
                    self._on_click("balloon", *self._cursor())
                return 0
            if msg == WM_CHECK or (msg == self._taskbar_created and self._taskbar_created):
                self._add_icon()          # Explorer restarted: put the icon back
                return 0
            if msg == WM_CLOSE:
                self._user32.DestroyWindow(hwnd)
                return 0
            if msg == WM_DESTROY:
                nid = self._nid(0)
                self._shell32.Shell_NotifyIconW(NIM_DELETE, ctypes.byref(nid))
                self._added = False
                self._user32.PostQuitMessage(0)
                return 0
        except Exception:  # noqa: BLE001 - never let an exception cross into Windows
            return 0
        return self._user32.DefWindowProcW(hwnd, msg, wparam, lparam)

    def _show_menu(self, hwnd) -> None:  # pragma: no cover - Windows only
        with self._lock:
            items = list(self._menu)
        if not items:
            return
        menu = self._user32.CreatePopupMenu()
        actions: dict[int, str] = {}
        try:
            for n, item in enumerate(items, start=1):
                if item.separator:
                    self._user32.AppendMenuW(menu, MF_SEPARATOR, 0, None)
                    continue
                flags = MF_STRING
                if not item.enabled or not item.action:
                    flags |= MF_GRAYED
                if item.checked:
                    flags |= MF_CHECKED
                self._user32.AppendMenuW(menu, flags, n, item.text.replace("&", "&&"))
                if item.action:
                    actions[n] = item.action
                if item.default:
                    self._user32.SetMenuDefaultItem(menu, n, 0)
            x, y = self._cursor()
            # without this the menu would not close when clicking elsewhere (documented quirk)
            self._user32.SetForegroundWindow(hwnd)
            cmd = self._user32.TrackPopupMenu(menu, TPM_RIGHTBUTTON | TPM_RETURNCMD | TPM_NONOTIFY | TPM_BOTTOMALIGN,
                                              x, y, 0, hwnd, None)
            self._user32.PostMessageW(hwnd, WM_NULL, 0, 0)
        finally:
            self._user32.DestroyMenu(menu)
        if cmd and cmd in actions:
            self._on_action(actions[cmd])
