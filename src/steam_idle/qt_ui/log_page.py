"""Log page: live lines, search, log level, splitting and the file itself."""
from __future__ import annotations

import collections
import contextlib
import io
import time

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QColor, QTextCharFormat, QTextCursor
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, InfoBar, MessageBox,
                                PlainTextEdit, PrimaryPushButton, PushButton, SearchLineEdit, SpinBox, TitleLabel,
                                getFont, isDarkTheme, qconfig)

from .. import config as cfg
from ..debug_log import (LOG_ALL, LOG_LEVELS, LOG_ROTATE_KEEP_MAX, LOG_ROTATE_MB_MAX, clamp_rotate_keep,
                         clamp_rotate_mb, dlog_info, format_file_size, format_settings_summary, get_logger,
                         normalize_log_level)
from .common import flow_row, open_path, plain, show_path

MAX_LINES = 4000
SEVERITY_COLORS = {"WARN": ("#e0b341", "#8a6100"), "ERROR": ("#ff7b72", "#c0362c"),
                   "DEBUG": ("#8f98a0", "#6b7177")}   # dark, light


class LogPage(QWidget):
    entry = Signal(str, str, str, str)   # stamp, severity, component, message (from any thread)

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("log")
        self.win = win
        self.logger = get_logger()
        t, s = win.t, win.settings
        self.lines: collections.deque[tuple[str, str, str, str]] = collections.deque(maxlen=MAX_LINES)

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 20, 28, 16)
        root.setSpacing(10)
        top = QHBoxLayout()
        top.addWidget(TitleLabel(plain(t("tab_log")), self))
        top.addStretch(1)
        open_file = PrimaryPushButton(FIF.DOCUMENT, plain(t("log_open_file")), self)
        open_file.clicked.connect(self._open_file)
        open_dir = PushButton(FIF.FOLDER, plain(t("log_open_folder")), self)
        open_dir.clicked.connect(lambda: show_path(win, cfg.DATA_DIR))
        top.addWidget(open_file)
        top.addWidget(open_dir)
        root.addLayout(top)

        line = QHBoxLayout()
        row = flow_row()
        row.addWidget(BodyLabel(t("debug_log_level"), self))
        self.level = ComboBox(self)
        self.level.addItems([t("debug_level_" + lvl) for lvl in LOG_LEVELS])
        self.level.setCurrentIndex(list(LOG_LEVELS).index(normalize_log_level(s.debug_log_level)))
        self.level.currentIndexChanged.connect(self._level_changed)
        row.addWidget(self.level)
        self.show_debug = CheckBox(t("log_show_debug"), self)
        self.show_debug.stateChanged.connect(lambda _v: self.render_lines())
        row.addWidget(self.show_debug)
        line.addLayout(row, 1)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_log_search"))
        self.search.setFixedWidth(260)
        self._search_timer = QTimer(self, singleShot=True, interval=150)
        self._search_timer.timeout.connect(self.render_lines)
        self.search.textChanged.connect(lambda _t: self._search_timer.start())
        line.addWidget(self.search, 0, Qt.AlignmentFlag.AlignTop)
        root.addLayout(line)

        row = flow_row()
        self.split_on = CheckBox(t("log_split_on"), self)
        self.split_on.setChecked(s.log_rotate_mb > 0)
        self.split_mb = SpinBox(self)
        self.split_mb.setRange(1, LOG_ROTATE_MB_MAX)
        self.split_mb.setValue(s.log_rotate_mb or 10)
        self.split_mb.setSuffix(" MB")
        self.keep = SpinBox(self)
        self.keep.setRange(0, LOG_ROTATE_KEEP_MAX)
        self.keep.setValue(clamp_rotate_keep(s.log_keep_files))
        for piece in (self.split_on, self.split_mb, BodyLabel(t("log_keep_files"), self), self.keep,
                      CaptionLabel(t("log_keep_files_unit"), self)):
            row.addWidget(piece)
        root.addLayout(row)
        self.split_on.stateChanged.connect(lambda _v: self._limits_changed())
        self.split_mb.valueChanged.connect(lambda _v: self._limits_changed())
        self.keep.valueChanged.connect(lambda _v: self._limits_changed())
        self.limits_hint = CaptionLabel("", self)
        self.limits_hint.setWordWrap(True)
        root.addWidget(self.limits_hint)

        self.box = PlainTextEdit(self)
        self.box.setReadOnly(True)
        self.box.setFont(getFont(13))
        self.box.setMaximumBlockCount(MAX_LINES)
        root.addWidget(self.box, 1)

        bottom = QHBoxLayout()
        self.file_info = CaptionLabel("", self)
        self.file_info.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        bottom.addWidget(self.file_info, 1)
        clear_view = PushButton(plain(t("log_clear_view")), self)
        clear_view.clicked.connect(self.clear_view)
        clear_file = PushButton(plain(t("log_clear_file")), self)
        clear_file.clicked.connect(self._clear_file)
        bottom.addWidget(clear_view)
        bottom.addWidget(clear_file)
        root.addLayout(bottom)

        self.entry.connect(self._on_entry)
        listener = self.entry.emit
        self.logger.add_listener(listener)
        self.destroyed.connect(lambda _o=None, lg=self.logger, cb=listener: lg.remove_listener(cb))
        self._old_colors = False      # lines still carry the colours of the theme before
        qconfig.themeChanged.connect(self._theme_changed)
        self._refresh_limits()

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        if self._old_colors:
            self.render_lines()
        self.refresh_file_info()

    def _theme_changed(self, _theme=None) -> None:
        """Up to 4,000 lines get new colours: only while somebody looks at them."""
        self._old_colors = True
        if self.isVisible():
            self.render_lines()

    # -- lines ------------------------------------------------------------------
    def _wanted(self, line: tuple[str, str, str, str]) -> bool:
        if line[1] == "DEBUG" and not self.show_debug.isChecked():
            return False
        needle = self.search.text().strip().casefold()
        return not needle or needle in " ".join(line).casefold()

    def _on_entry(self, stamp: str, severity: str, component: str, message: str) -> None:
        line = (stamp, severity, component, self.logger.redact(message))
        self.lines.append(line)
        if self._wanted(line):
            self._write([line])

    def ui_line(self, message: str) -> None:
        """A line for the window. With the file log on it already arrived through the logger."""
        if self.logger.is_off():
            self.entry.emit(time.strftime("%H:%M:%S"), "INFO", "app", message)

    def _write(self, lines) -> None:
        bar = self.box.verticalScrollBar()
        follow = bar.value() >= bar.maximum() - 4   # keep the place while the user reads older lines
        cursor = QTextCursor(self.box.document())
        cursor.beginEditBlock()
        for stamp, severity, component, message in lines:
            cursor.movePosition(QTextCursor.MoveOperation.End)
            if not self.box.document().isEmpty():
                cursor.insertBlock()
            fmt = QTextCharFormat()
            colors = SEVERITY_COLORS.get(severity)
            fmt.setForeground(QColor(colors[0 if isDarkTheme() else 1]) if colors
                              else QColor("#ffffff" if isDarkTheme() else "#000000"))
            prefix = f"[{severity}/{component}] " if severity != "INFO" else ""
            cursor.insertText(f"{stamp}  {prefix}{message}", fmt)
        cursor.endEditBlock()
        if follow:
            bar.setValue(bar.maximum())

    def render_lines(self) -> None:
        self._old_colors = False
        self.box.clear()
        self._write([line for line in self.lines if self._wanted(line)])
        self.box.verticalScrollBar().setValue(self.box.verticalScrollBar().maximum())

    def clear_view(self) -> None:
        self.lines.clear()
        self.box.clear()

    # -- file -------------------------------------------------------------------
    def refresh_file_info(self) -> None:
        t, path = self.win.t, str(cfg.LOG_FILE)
        if self.logger.is_off():
            self.file_info.setText(t("log_file_info_off", path=path))
            return
        size = format_file_size(self.logger.file_size())
        parts = self.logger.part_paths()
        if parts:
            size += " · " + t("log_file_parts", count=len(parts), total=format_file_size(self.logger.total_size()))
        self.file_info.setText(t("log_file_info", path=path, size=size))

    def _missing(self) -> None:
        InfoBar.info(plain(self.win.t("tab_log")), self.win.t("log_file_missing", path=str(cfg.LOG_FILE)),
                     duration=5000, parent=self.win)

    def _open_file(self) -> None:
        if not self.logger.file_size():
            self._missing()
            return
        try:
            open_path(cfg.LOG_FILE)
        except OSError as exc:
            InfoBar.error(plain(self.win.t("tab_log")), str(exc), duration=6000, parent=self.win)

    def _clear_file(self) -> None:
        if not self.logger.file_size() and not self.logger.part_paths():
            self._missing()
            return
        box = MessageBox(plain(self.win.t("log_clear_file")),
                         self.win.t("log_clear_file_confirm", path=str(cfg.LOG_FILE)), self.win)
        if box.exec():
            self.logger.clear_file()
            self.refresh_file_info()

    # -- options ----------------------------------------------------------------
    def _level_changed(self, i: int) -> None:
        level = list(LOG_LEVELS)[i]
        self.win.set_option("debug_log_level", level)
        header = [f"Settings: {format_settings_summary(self.win.settings)}"] if level == LOG_ALL else []
        if self.logger.set_level(level, header_lines=header):
            self.logger.info("log", self.win.t("log_level_changed", level=self.win.t("debug_level_" + level)))
        self.refresh_file_info()

    def _limits(self) -> tuple[int, int]:
        return (clamp_rotate_mb(self.split_mb.value()) if self.split_on.isChecked() else 0,
                clamp_rotate_keep(self.keep.value()))

    def _limits_changed(self) -> None:
        mb, keep = self._limits()
        s = self.win.settings
        if (mb, keep) != (s.log_rotate_mb, s.log_keep_files):
            self.win.set_option("log_rotate_mb", mb)
            self.win.set_option("log_keep_files", keep)
            self.logger.set_rotation(mb, keep)
            dlog_info("log", f"Log limits changed: split at {mb} MB (0 = never), keep {keep} old parts (0 = all)")
        self._refresh_limits()
        self.refresh_file_info()

    def _refresh_limits(self) -> None:
        mb, keep = self._limits()
        self.split_mb.setEnabled(mb > 0)
        self.keep.setEnabled(mb > 0)
        t = self.win.t
        self.limits_hint.setText(t("log_limits_hint_never") if mb <= 0
                                 else t("log_limits_hint_keep_all", mb=mb) if keep == 0
                                 else t("log_limits_hint", mb=mb, keep=keep, total=mb * (keep + 1)))
