"""Which window opens: the new one (Qt) or the classic one (Tk). ``config.json``: ``ui_window``.

``--qt`` and ``--classic`` choose for one start only. If the chosen window cannot open on this
computer (PySide6 or Tk is not installed), the other one is used instead.
"""
from __future__ import annotations

import contextlib
import ctypes
import importlib
import io
import os
import sys

from . import autostart, cache_store, config as cfg, safe_store
from .debug_log import dlog_warn

QT, CLASSIC = "qt", "classic"
KINDS = (QT, CLASSIC)
FLAGS = {"--qt": QT, "--qt-preview": QT, "--qt-smoke-test": QT, "--classic": CLASSIC}


def problem(kind: str) -> str:
    """Why this window cannot open here, ``""`` = it can."""
    try:
        if kind == CLASSIC:
            importlib.import_module("tkinter")
            return ""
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


def saved() -> str:
    data = safe_store.read_json(cfg.CONFIG_FILE, default=None, expect=dict) or {}
    return CLASSIC if data.get("ui_window") == CLASSIC else QT


def choose(argv: list[str]) -> tuple[str, str]:
    """The window to open, and why it is not the wanted one (``""`` = it is)."""
    want = next((FLAGS[a] for a in argv if a in FLAGS), None) or saved()
    why = problem(want)
    if not why:
        return want, ""
    other = CLASSIC if want == QT else QT
    return (want, why) if problem(other) else (other, why)


def end_process(code: int) -> None:
    """End at once, after ``main`` has saved and closed everything.

    Python would first take itself apart while threads (a price lookup, a scan) may still hand
    their answer to a Qt object that is just being deleted; now and then that crashes the program.
    On one PC a closed classic window also stayed behind for hours, invisible, with 2 GB still reserved.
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
    """Open the window; returns when it is closed."""
    kind, why = choose(sys.argv[1:])
    if why:
        dlog_warn("app", f"the wanted window cannot open here, using '{kind}': {why}")
    if kind == QT:
        from .qt_ui.main import main as qt_main
        end_process(qt_main())
    sys.argv[1:] = [a for a in sys.argv[1:] if a not in FLAGS]
    from .app import main as app_main
    app_main()
    cache_store.close_all()
    end_process(0)
    return 0


def restart_command() -> list[str]:
    """Start this program again; the new one waits for this one and takes over its games."""
    return [a for a in autostart.command() if a != autostart.FLAG] + ["--after-update", str(os.getpid())]
