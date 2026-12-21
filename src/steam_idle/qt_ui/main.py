"""Start the Qt preview window: ``python -m steam_idle.qt_ui`` or ``SteamIdleAutomation.exe --qt-preview``."""
from __future__ import annotations

import os
import sys


def main(argv: list[str] | None = None) -> int:
    # Qt Widgets must paint in software (raster): never let a leftover environment
    # variable switch them to Direct3D/OpenGL – that would wake up GPU overlays.
    for var in ("QT_WIDGETS_RHI", "QT_WIDGETS_RHI_BACKEND", "QT_QUICK_BACKEND"):
        os.environ.pop(var, None)
    os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "1")

    from PySide6.QtCore import Qt
    from PySide6.QtGui import QColor, QIcon
    from PySide6.QtWidgets import QApplication

    from .. import config as cfg, update_tools
    from ..config import load_settings
    from ..i18n import Translator
    from . import designs
    from .window import THEMES, MainWindow, apply_font_scale, setTheme, setThemeColor

    update_tools.wait_for_old_version(sys.argv[1:])
    cfg.ensure_data_dir()
    settings = load_settings()
    try:
        cfg.set_cache_dir(settings.cache_dir)
    except Exception:  # noqa: BLE001 – the preview only reads
        pass
    tr = Translator(settings.language)
    _start_log(settings)

    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication.instance() or QApplication(sys.argv if argv is None else argv)
    app.setApplicationName("Steam Idle Automation (Qt preview)")
    if tr.language == "ar":
        app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)   # Qt can do RTL, Tk could not
    icon = _find_icon()
    if icon:
        app.setWindowIcon(QIcon(icon))
    setTheme(THEMES.get(designs.mode(settings), THEMES["auto"]))
    setThemeColor(QColor(settings.qt_accent or "#66c0f4"))
    apply_font_scale(app, settings.qt_font_scale)
    win = MainWindow(settings, tr)
    app.setQuitOnLastWindowClosed(False)    # hidden next to the clock, the program goes on
    win.left.connect(app.quit)
    win.start(sys.argv[1:])
    if "--qt-smoke-test" in sys.argv:
        from PySide6.QtCore import QTimer
        from . import gpu_guard

        def report() -> None:
            gpu = gpu_guard.gpu_render_modules()
            print("QT-SMOKE gpu=" + (",".join(gpu) or "none") + " system="
                  + (",".join(gpu_guard.system_graphics_modules()) or "none"), flush=True)
            app.exit(1 if gpu else 0)

        QTimer.singleShot(4000, report)
    code = app.exec()
    win.live.stop(wait=40)   # closes the running games cleanly and ends the log session
    win.updates.finish()     # the new version or its Setup, if that is why we end
    return code


def _start_log(settings) -> None:
    """Same log file, level and limits as the classic window."""
    from .. import __version__
    from .. import config as cfg
    from ..debug_log import LOG_ALL, format_settings_summary, get_logger

    logger = get_logger()
    logger.set_secrets((settings.api_key, settings.free_sessionid, settings.free_steam_login_secure,
                        settings.remote_token, settings.remote_pair_secret, settings.itad_key,
                        settings.igdb_client_secret, settings.ai_key))
    logger.install_exception_hooks()
    level = settings.debug_log_level
    logger.configure(path=cfg.LOG_FILE, level=level, start_session=True, app_version=__version__,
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
