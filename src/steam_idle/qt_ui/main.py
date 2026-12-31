"""Start the Qt window: ``python -m steam_idle.qt_ui`` or ``SteamIdleAutomation.exe`` (see window_choice.py)."""
from __future__ import annotations

import gc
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
    gc.disable()        # for good: from the first window to the end of the process only sweep.py cleans up (v2.6.2)
    software_only()

    from PySide6.QtCore import Qt
    from PySide6.QtGui import QColor, QIcon
    from PySide6.QtWidgets import QApplication

    from .. import cache_manager, cache_store, catalog_part, config as cfg, folder_move, font_shuffle, plans, purchase_result, \
        update_tools, version_back
    from ..config import load_settings
    from ..debug_log import dlog_warn
    from ..i18n import Translator, right_to_left
    from . import designs, font_use, one_window, update_card
    from .window import THEMES, MainWindow, apply_font_scale
    from qfluentwidgets import setTheme, setThemeColor       # after .window, which keeps its advert quiet

    if SMOKE_TEST in sys.argv:
        _report_crashes()
    try:
        card = _card_of_the_old_program(folder_move.pending())
    except Exception as exc:  # noqa: BLE001 - only a nicety, the program has to start in any case
        dlog_warn("update", f"no card: {exc}")
        card = None
    update_tools.wait_for_old_version(sys.argv[1:])
    first = None
    if SMOKE_TEST not in sys.argv and not folder_move.pending():
        first = one_window.claim(sys.argv[1:])
        if first is None:
            return 0
    version_back.come_back()
    if folder_move.pending():
        from .part_folders import finish_move
        set_window_zoom(load_settings().qt_ui_zoom)      # Qt reads it only once
        QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
        moved_folders = finish_move(QApplication.instance() or QApplication(sys.argv if argv is None else argv))
    else:
        moved_folders = None
    imported = cfg.ensure_data_dir()
    if first is None and SMOKE_TEST not in sys.argv:    # the folders have just moved, only now the place is known
        first = one_window.claim(sys.argv[1:])
        if first is None:
            return 0
    settings = load_settings()
    cfg.set_cache_dir(settings.cache_dir)
    cfg.set_log_dir(settings.log_dir)
    moved = cfg.move_cache_files(cfg.CACHE_DIR, [cfg.DATA_DIR, cfg.default_cache_dir()])
    cache_store.set_memory_only(settings.cache_storage == cache_manager.STORAGE_MEMORY)
    catalog_part.configure(settings)
    tr = Translator(settings.language)
    purchase_result.set_message_language(tr.language)
    _start_log(settings)
    plans.take_over(settings)               # v3.1.7: the Playtime settings of before become blocks

    set_window_zoom(settings.qt_ui_zoom)
    if QApplication.instance() is None:         # else the card or the window of the folder move came first
        QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication.instance() or QApplication(sys.argv if argv is None else argv)
    app.setApplicationName("Steam Idle Automation")
    if right_to_left(tr.language):
        from . import rtl
        rtl.mirror(app)
    icon = _find_icon()
    if icon:
        app.setWindowIcon(QIcon(icon))
    setTheme(THEMES.get(designs.mode(settings), THEMES["auto"]))
    setThemeColor(QColor(settings.qt_accent or "#66c0f4"))
    apply_font_scale(app, settings.qt_font_scale)
    font_use.shuffled(font_shuffle.current(settings, tr.language))
    font_use.apply(settings, tr.language, dlog_warn)
    if card is not None:
        card.go_on(update_card.STEPS)
    win = MainWindow(settings, tr)
    for key, folder, files in (("storage_migrated", cfg.DATA_DIR, imported), ("cache_dir_moved", cfg.CACHE_DIR, moved)):
        if files:
            win.live.engine.log(tr(key, path=str(folder), files=", ".join(files)))
    if moved_folders is not None:
        win.tell_moved(moved_folders)
    app.setQuitOnLastWindowClosed(False)    # hidden next to the clock, the program goes on
    win.left.connect(app.quit)
    if first is not None:
        first.closing = lambda: win.closing_down
        first.rang.connect(lambda version, by_system: win.background.second_start(version, by_system))
    win.start(sys.argv[1:])
    if SMOKE_TEST not in sys.argv:
        from . import guide_dialog
        guide_dialog.begin(win, sys.argv[1:])
    if card is not None:
        from PySide6.QtCore import QTimer
        QTimer.singleShot(400, lambda: update_card.put_away(card))      # the window is painted by then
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
    if first is not None:
        first.shut_door()
    win.live.stop(wait=win.stopper.exit_wait)   # closes the running games cleanly and ends the log session
    cache_store.close_all()
    if first is not None:
        first.let_go()
    win.updates.finish()     # the new version or its Setup, if that is why we end
    if SMOKE_TEST in sys.argv:
        print("QT-SMOKE closed", flush=True)
    return code


def _card_of_the_old_program(moving: bool):
    """The very first thing after an update: lay our card on that of the old program, so that it can go."""
    from . import designs, update_card
    note = update_card.left_behind()
    if note is None:
        return None
    card = None
    if not moving:          # moving the folders shows a window of its own
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QIcon
        from PySide6.QtWidgets import QApplication

        from ..config import load_settings
        from ..i18n import Translator, right_to_left
        settings = load_settings()
        t = Translator(settings.language)
        set_window_zoom(settings.qt_ui_zoom)
        QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
        app = QApplication.instance() or QApplication(sys.argv)
        if right_to_left(t.language):
            from . import rtl
            rtl.mirror(app)
        icon = _find_icon()
        if icon:
            app.setWindowIcon(QIcon(icon))
        mode = designs.mode(settings)
        dark = mode == "dark" or (mode == "auto" and app.styleHints().colorScheme() == Qt.ColorScheme.Dark)
        card = update_card.take_over(note, t, dark, settings.qt_accent or "#66c0f4")
    update_card.say_up()
    return card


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


def _report_crashes() -> None:
    """Smoke test: say where a crash happened, also what Qt says just before it gives up."""
    import faulthandler

    from PySide6.QtCore import qInstallMessageHandler

    if sys.stderr is not None:
        faulthandler.enable()
        qInstallMessageHandler(lambda _kind, _where, text: print(f"Qt: {text}", file=sys.stderr, flush=True))


def _start_log(settings) -> None:
    """Log file, level and limits from the settings."""
    from .. import __version__
    from .. import config as cfg, phones, secret_box
    from ..debug_log import LOG_ALL, format_settings_summary, get_logger

    logger = get_logger()
    logger.set_secrets([*secret_box.values_of(settings), *phones.secrets_in(settings.remote_phones)])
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
