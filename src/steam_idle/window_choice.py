"""Opens the window (Qt), and starts the program again.

Until v4.6.9 there was a second, classic window (Tk). Whoever had chosen it lands in this one: ``ui_window`` in an
old ``config.json`` and the flag ``--classic`` of an old shortcut are simply no longer looked at.
"""
from __future__ import annotations

import contextlib
import ctypes
import importlib
import io
import os
import sys

from . import autostart, config as cfg
from .debug_log import dlog_error

INSTALL = "pip install -r requirements-qt.txt"


def problem() -> str:
    """Why the window cannot open here, ``""`` = it can."""
    try:
        importlib.import_module("PySide6.QtWidgets")
        with contextlib.redirect_stdout(io.StringIO()):     # it prints an advertisement
            importlib.import_module("qfluentwidgets")
    except (ImportError, OSError) as exc:
        return str(exc) or type(exc).__name__
    if sys.platform.startswith("linux") and not cfg.is_frozen() and os.environ.get("DISPLAY") \
            and not os.environ.get("WAYLAND_DISPLAY") and "QT_QPA_PLATFORM" not in os.environ:
        try:    # without it Qt does not report an error, it ends the whole program
            ctypes.CDLL("libxcb-cursor.so.0")
        except OSError as exc:
            return f"{exc} (sudo apt install libxcb-cursor0)"
    return ""


def say_problem(why: str) -> None:
    """There is no window to say it in, and a program started by double click has no console either."""
    from .i18n import Translator
    t = Translator(cfg.load_settings().language)
    text = t("qt_missing", why=why, cmd=INSTALL)
    dlog_error("app", text)
    if sys.stderr is not None:
        print(text, file=sys.stderr, flush=True)
    if sys.platform == "win32":
        ctypes.windll.user32.MessageBoxW(None, text, t("title"), 0x10)      # MB_ICONERROR


def end_process(code: int) -> None:
    """End at once, after ``main`` has saved and closed everything.

    Python would first take itself apart while threads (a price lookup, a scan) may still hand
    their answer to a Qt object that is just being deleted; now and then that crashes the program.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except (AttributeError, OSError, ValueError):    # a windowed .exe has no console
            pass
    if sys.platform == "win32":
        # os._exit lets every library tidy up first, and Qt's then touch what is already gone (access violation).
        kernel32 = ctypes.WinDLL("kernel32")
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        kernel32.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        kernel32.TerminateProcess(kernel32.GetCurrentProcess(), code & 0xFFFFFFFF)
    os._exit(code)


def open_window() -> int:
    """Open the window and end the program when it is closed. Comes back only if it cannot open (1)."""
    from . import welcome
    if not welcome.show_first(sys.argv[1:]):
        return 0                        # closed there: no program wanted
    why = problem()
    if why:
        say_problem(why)
        return 1
    from .qt_ui.main import main
    end_process(main())
    return 0


def restart_command() -> list[str]:
    """Start this program again; the new one waits for this one and takes over its games."""
    return [a for a in autostart.command() if a != autostart.FLAG] + ["--after-update", str(os.getpid())]
