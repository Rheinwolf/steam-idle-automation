"""Start the Qt window: ``python -m steam_idle.qt_ui`` or ``SteamIdleAutomation.exe`` (see window_choice.py)."""
from __future__ import annotations

import os
import sys


SMOKE_TEST = "--qt-smoke-test"
ZOOM_MARK = "SIA_WINDOW_ZOOM"


def software_only() -> None:
    # Qt Widgets must paint in software (raster): never let a leftover environment
    # variable switch them to Direct3D/OpenGL – that would wake up GPU overlays.
    for var in ("QT_WIDGETS_RHI", "QT_WIDGETS_RHI_BACKEND", "QT_QUICK_BACKEND"):
        os.environ.pop(var, None)
    os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "1")


def main(argv: list[str] | None = None) -> int:
    software_only()

    from PySide6.QtCore import Qt
    from PySide6.QtGui import QColor, QIcon
    from PySide6.QtWidgets import QApplication

    from .. import cache_manager, cache_store, config as cfg, folder_move, purchase_result, update_tools
    from ..config import load_settings
    from ..i18n import Translator
    from . import designs
    from .window import THEMES, MainWindow, apply_font_scale
    from qfluentwidgets import setTheme, setThemeColor       # after .window, which keeps its advert quiet

    if SMOKE_TEST in sys.argv:
        _report_crashes()
    update_tools.wait_for_old_version(sys.argv[1:])
    if folder_move.pending():
        from .part_folders import finish_move
        set_window_zoom(load_settings().qt_ui_zoom)      # Qt reads it only once
        QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
        moved_folders = finish_move(QApplication.instance() or QApplication(sys.argv if argv is None else argv))
    else:
        moved_folders = None
    imported = cfg.ensure_data_dir()
    settings = load_settings()
    cfg.set_cache_dir(settings.cache_dir)
    cfg.set_log_dir(settings.log_dir)
    moved = cfg.move_cache_files(cfg.CACHE_DIR, [cfg.DATA_DIR, cfg.default_cache_dir()])
    cache_store.set_memory_only(settings.cache_storage == cache_manager.STORAGE_MEMORY)
    tr = Translator(settings.language)
    purchase_result.set_message_language(tr.language)
    _start_log(settings)

    set_window_zoom(settings.qt_ui_zoom)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication.instance() or QApplication(sys.argv if argv is None else argv)
    app.setApplicationName("Steam Idle Automation")
    if tr.language == "ar":
        app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)   # Qt can do RTL, Tk could not
    icon = _find_icon()
    if icon:
        app.setWindowIcon(QIcon(icon))
    setTheme(THEMES.get(designs.mode(settings), THEMES["auto"]))
    setThemeColor(QColor(settings.qt_accent or "#66c0f4"))
    apply_font_scale(app, settings.qt_font_scale)
    win = MainWindow(settings, tr)
    for key, folder, files in (("storage_migrated", cfg.DATA_DIR, imported), ("cache_dir_moved", cfg.CACHE_DIR, moved)):
        if files:
            win.live.engine.log(tr(key, path=str(folder), files=", ".join(files)))
    if moved_folders is not None:
        win.tell_moved(moved_folders)
    app.setQuitOnLastWindowClosed(False)    # hidden next to the clock, the program goes on
    win.left.connect(app.quit)
    win.start(sys.argv[1:])
    if SMOKE_TEST in sys.argv:
        from PySide6.QtCore import QTimer
        from . import gpu_guard

        def report() -> None:
            gpu = gpu_guard.gpu_render_modules()
            print("QT-SMOKE gpu=" + (",".join(gpu) or "none") + " system="
                  + (",".join(gpu_guard.system_graphics_modules()) or "none"), flush=True)
            app.exit(1 if gpu else 0)

        QTimer.singleShot(4000, report)
    code = app.exec()
    win.live.stop(wait=win.stopper.exit_wait)   # closes the running games cleanly and ends the log session
    cache_store.close_all()
    win.updates.finish()     # the new version or its Setup, if that is why we end
    if SMOKE_TEST in sys.argv:
        print("QT-SMOKE closed", flush=True)
    return code


def set_window_zoom(percent, env=None) -> None:
    """Zoom of the whole window. Qt only looks at it once, before the first window.

    A restart inherits the variable of the old window, so ``ZOOM_MARK`` tells our own value from one the
    user has set in the system; that one stays as long as the program's own zoom is at 100 %.
    """
    from .common import clamp
    env = os.environ if env is None else env
    percent = clamp(percent, 80, 200, 100)
    if env.pop(ZOOM_MARK, None) is not None:
        env.pop("QT_SCALE_FACTOR", None)
    if percent != 100:
        env["QT_SCALE_FACTOR"], env[ZOOM_MARK] = f"{percent / 100:g}", "1"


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
        import ctypes
        kernel32 = ctypes.WinDLL("kernel32")
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        kernel32.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint]
        kernel32.TerminateProcess(kernel32.GetCurrentProcess(), code & 0xFFFFFFFF)
    os._exit(code)


def _report_crashes() -> None:
    """Smoke test: say where a crash happened, also what Qt says just before it gives up."""
    import faulthandler

    from PySide6.QtCore import qInstallMessageHandler

    if sys.stderr is not None:
        faulthandler.enable()
        qInstallMessageHandler(lambda _kind, _where, text: print(f"Qt: {text}", file=sys.stderr, flush=True))


def _start_log(settings) -> None:
    """Same log file, level and limits as the classic window."""
    from .. import __version__
    from .. import config as cfg
    from ..debug_log import LOG_ALL, format_settings_summary, get_logger

    logger = get_logger()
    logger.set_secrets((settings.api_key, settings.free_sessionid, settings.free_steam_login_secure,
                        settings.remote_token, settings.remote_pair_secret, settings.itad_key,
                        settings.igdb_client_secret, settings.ai_key, settings.sgdb_key,
                        settings.push_topic, settings.push_token, settings.ladder_key))
    logger.install_exception_hooks()
    level = settings.debug_log_level
    logger.configure(path=cfg.LOG_FILE, level=level, start_session=True, app_version=__version__,
                     storage_mode=cfg.load_storage_choice()[0],
                     header_lines=[f"Settings: {format_settings_summary(settings)}"] if level == LOG_ALL else [])
    logger.set_rotation(settings.log_rotate_mb, settings.log_keep_files)


def _find_icon() -> str:
    from pathlib import Path
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[3]))
    for cand in (base / "assets" / "icon.ico", base / "assets" / "icon.png", base / "icon.ico"):
        if cand.exists():
            return str(cand)
    return ""


if __name__ == "__main__":
    sys.exit(main())
