"""The year in review in a window of its own, for the classic window (``--review``, see review_open.py)."""
from __future__ import annotations

import contextlib
import io
import os
import sys
from pathlib import Path
from types import SimpleNamespace

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QIcon
from PySide6.QtWidgets import QApplication, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import isDarkTheme, setTheme, setThemeColor

from .. import ach_extras, cache_manager, cache_store, config as cfg, idle_review, review_open
from ..i18n import Translator
from .common import plain

SIZE = (1240, 940)


class ReviewWindow(QWidget):
    """Gives the dialog what it needs from the main window; the dialog fills it completely."""

    def __init__(self, settings, tr, games) -> None:
        super().__init__()
        self.settings, self.t = settings, tr
        self._games = list(games)
        self.runner = ach_extras.Runner(lambda: cfg.CACHE_DIR / ach_extras.CACHE_FILE)
        self.live = SimpleNamespace(engine=SimpleNamespace(extras=self.runner))
        self.setWindowTitle(plain(tr("rv_button")))
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        self.setStyleSheet(f"ReviewWindow {{ background: {'#202020' if isDarkTheme() else '#f3f3f3'}; }}")
        room = self.screen().availableGeometry()
        self.resize(min(SIZE[0], room.width() - 40), min(SIZE[1], room.height() - 60))
        self.move(room.center() - self.rect().center())
        self.dialog = None

    def games(self) -> list:
        return self._games

    def open(self) -> None:
        import datetime
        from .review_dialog import ReviewDialog
        self.show()
        self.dialog = ReviewDialog(self, idle_review.season(datetime.date.today()))
        self.dialog.finished.connect(lambda _code: self.close())
        self.dialog.layout().setContentsMargins(0, 0, 0, 0)
        self.dialog.windowMask.hide()
        self._fill()
        self.dialog.show()
        self.raise_()
        self.activateWindow()

    def _fill(self) -> None:
        if self.dialog is not None and not self.dialog.closed:
            self.dialog.setGeometry(0, 0, self.width(), self.height())
            self.dialog.widget.setFixedSize(self.size())

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._fill()

    def closeEvent(self, e) -> None:  # noqa: N802
        self.runner.stop()
        self.runner.save()
        super().closeEvent(e)


def main(argv: list[str]) -> int:
    from . import designs
    from .main import _find_icon, set_window_zoom, software_only
    from .window import THEMES, apply_font_scale
    software_only()
    games = review_open.read_games(Path(argv[0])) if argv else []
    settings = cfg.load_settings()
    cfg.set_cache_dir(settings.cache_dir)
    cache_store.set_memory_only(settings.cache_storage == cache_manager.STORAGE_MEMORY)
    tr = Translator(settings.language)
    set_window_zoom(settings.qt_ui_zoom)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication.instance() or QApplication(sys.argv[:1])
    app.setApplicationName("Steam Idle Automation")
    if tr.language == "ar":
        app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    icon = _find_icon()
    if icon:
        app.setWindowIcon(QIcon(icon))
    setTheme(THEMES.get(designs.mode(settings), THEMES["auto"]))
    setThemeColor(QColor(settings.qt_accent or "#66c0f4"))
    apply_font_scale(app, settings.qt_font_scale)
    window = ReviewWindow(settings, tr, games)
    window.open()
    if os.environ.get("SIA_REVIEW_TEST"):        # opens, says so, closes
        QTimer.singleShot(1500, window.close)
    code = app.exec()
    cache_store.close_all()
    return code
