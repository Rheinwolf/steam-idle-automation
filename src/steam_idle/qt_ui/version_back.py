"""Going back to an older version in the Qt window (v4.6.3); the rules are in :mod:`steam_idle.version_back`."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Callable

from PySide6.QtCore import QTimer

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, MessageBoxBase, StrongBodyLabel, SubtitleLabel

from .. import __version__, self_update, update_tools as tools, updater, version_back as back
from ..debug_log import dlog_error, dlog_info
from .common import in_background, plain, tell


class Warning10(MessageBoxBase):
    """"Continue" can only be pressed after :data:`version_back.WAIT_SECONDS` seconds."""

    def __init__(self, win, version: str, lines: list[str]) -> None:
        super().__init__(win)
        self.t, self.left = win.t, back.WAIT_SECONDS
        self.viewLayout.addWidget(SubtitleLabel(plain(self.t("vb_title")), self))
        for label in (StrongBodyLabel(self.t("vb_head", version=version, current=__version__), self),
                      *(BodyLabel(line, self) for line in lines)):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.widget.setFixedWidth(min(620, win.width() - 60))
        self.cancelButton.setText(plain(self.t("close_ask_cancel")))
        self.cancelButton.setFocus()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000)
        self._show()

    def tick(self) -> None:
        self.left -= 1
        self._show()

    def _show(self) -> None:
        ready = self.left <= 0
        if ready:
            self.timer.stop()
        self.yesButton.setText(plain(self.t("vb_next")) + ("" if ready else f" ({self.left})"))
        self.yesButton.setEnabled(ready)

    def validate(self) -> bool:         # also for the Enter key
        return self.left <= 0


class VersionBack:
    """The part of ``Updates`` that carries it out."""

    def go_back(self, version: str, view: Any) -> None:
        """The button under an older version. ``view.say`` shows one line there; ``""`` = finished, press again."""
        if self.busy or self.swapping:
            return
        view.say(self.t("vb_looking", version=version))
        # the change log may be closed meanwhile: then nobody wants it any more
        in_background(view, lambda: back.find(version), lambda info: self._go_back_found(version, info, view.say))

    def _go_back_found(self, version: str, info: Any, say: Callable[[str], None]) -> None:
        t, win = self.t, self.win
        say("")
        if isinstance(info, Exception):
            dlog_info("update", f"v{version} not found: {info}")
            tell(win, t("vb_missing", version=version) if isinstance(info, back.VersionMissing)
                 else t("update_failed", error=str(info)), error=True, title=t("vb_title"))
            return
        file = tools.swap_file(info)
        if not Warning10(win, version, back.told(win.settings, version, file is not None, t)).exec():
            return
        if self.busy or self.swapping:
            return                      # an automatic update was faster
        self.swapping, self.quiet = True, False
        self._show_count(None)
        self._state(True, t("update_applying", version=version))
        say(t("update_applying", version=version))
        settings = win.settings
        in_background(self, lambda: back.carry_out(settings, info, file) if file else back.save_first(settings),
                      lambda exe: self._went_back(info, exe, say))

    def _went_back(self, info: updater.ReleaseInfo, exe: Any, say: Callable[[str], None]) -> None:
        t = self.t
        if exe is None or isinstance(exe, Exception):
            self.swapping = False
            self._state(False)
            with contextlib.suppress(RuntimeError):     # the change log was closed
                say("")
        if exe is None:                 # by hand: only the copy was made
            webbrowser.open(info.page_url)
        elif isinstance(exe, self_update.ElevationDeclined):
            tell(self.win, t("update_admin_declined"), title=t("vb_title"))
        elif isinstance(exe, Exception):
            dlog_error("update", f"going back did not work: {exe}")
            key = "vb_backup_failed" if isinstance(exe, back.BackupFailed) else "update_apply_failed"
            tell(self.win, t(key, error=str(exe)), error=True, title=t("vb_title"))
        else:
            settings = self.win.settings
            try:
                back.hold(settings, info.version, updater.options_from(settings)["update_back_updates"], self._keep)
            except Exception as exc:  # noqa: BLE001 - the files are the old ones already: go on
                dlog_error("update", f"automatic updates not switched off: {exc}")
            dlog_info("update", f"v{info.version} is in place, handing over and restarting")
            self.restart(tools.restart_command(exe), info.version)

    @staticmethod
    def _keep(settings: Any) -> None:
        back.cfg.save_settings(settings)
