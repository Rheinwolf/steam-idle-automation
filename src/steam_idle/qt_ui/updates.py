"""Look for a new version, load it, and change to it while the games keep running."""
from __future__ import annotations

import contextlib
import io
import sys
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtGui import QPalette

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, FluentIcon as FIF, InfoBar, InfoBarPosition, NavigationItemPosition,
                                PushButton, TextBrowser, themeColor)

from .. import __version__, self_update, update_tools as tools, updater
from ..debug_log import dlog_error, dlog_info, dlog_warn
from .common import ask, in_background, plain, tell
from .tool_dialogs import ToolDialog

FIRST_LOOK_MS = 4000
SWEEP_MS = 10 * 60 * 1000
ROUTE = "update"


class UpdateDialog(ToolDialog):
    def __init__(self, win, info: updater.ReleaseInfo) -> None:
        super().__init__(win, "update_title", width=760, height=560)
        t, self.info = self.t, info
        text = BodyLabel(t("update_available", version=info.version, current=__version__, edition=updater.EDITION), self)
        text.setWordWrap(True)
        self.viewLayout.addWidget(text)
        self.notes = TextBrowser(self)
        self.notes.setOpenExternalLinks(True)
        colors = self.notes.palette()
        colors.setColor(QPalette.ColorRole.Link, themeColor())      # plain blue is unreadable on dark
        self.notes.setPalette(colors)
        self.notes.setMarkdown(info.notes or t("update_no_notes"))
        self.viewLayout.addWidget(self.notes, 1)
        self.viewLayout.addWidget(self.status)
        self.now_btn: Optional[PushButton] = None
        self.swap, self.setup = tools.swap_file(info), tools.setup_file(info)
        self.cancelButton.setText(plain(t("update_later_btn")))
        self.button("update_open_page_btn", lambda: webbrowser.open(info.page_url))
        if self.swap or self.setup:
            self.now_btn = self.button("update_now_btn" if self.swap else "update_install_btn",
                                       lambda: win.updates.now(info), primary=True)
        if self.swap:
            self._hint(0)
            win.live.call(win.live.engine.running_games, self, lambda n: self._hint(n if isinstance(n, int) else 0))
        elif not self.setup and not updater.is_installed_copy():
            self.status.setText(t("update_portable_hint"))
        win.updates.changed.connect(self.show_state)
        self.show_state()

    def _hint(self, games: int) -> None:
        t, copy = self.t, self_update.detect_copy()
        lines = [t("update_self_hint_games", count=games) if games else t("update_self_hint")]
        if copy.kind == self_update.KIND_ONEFILE and copy.folder is not None:
            lines.append(t("update_onefile_hint", folder=str(copy.folder)))
        if self_update.needs_elevation(copy):
            lines.append(t("update_admin_hint"))
        self.hint = "\n".join(lines)
        self.show_state()

    hint = ""

    def show_state(self) -> None:
        updates = self.win.updates
        if self.now_btn is not None:
            self.now_btn.setEnabled(not updates.busy)
            self.status.setText(updates.text or self.hint)


class Updates(QObject):
    """States: nothing new -> found -> loading -> ready -> applying. ``changed`` after every step."""
    changed = Signal()
    progress = Signal(int, int)         # from the loading thread

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.found: Optional[updater.ReleaseInfo] = None
        self.ready: Optional[Path] = None       # the loaded file for ``found``
        self.checking = self.busy = False
        self.text = ""                          # what is happening right now
        self.after_exit: Optional[Callable[[], None]] = None    # the very last step of this program
        self.bar: Optional[InfoBar] = None
        self._again = QTimer(self, singleShot=True)
        self._again.timeout.connect(lambda: self.check() if self.win.settings.check_updates and not self.busy else None)
        self.progress.connect(self._show_progress)
        self.changed.connect(self._show_entry)

    def begin(self) -> None:
        self.sweep()
        self._again.start(FIRST_LOOK_MS)

    def sweep(self) -> None:
        if tools.sweep_old_portables():
            QTimer.singleShot(SWEEP_MS, self.sweep)

    # -- look -------------------------------------------------------------------------------
    def check(self, manual: bool = False) -> None:
        if self.checking:
            return
        self.checking = True
        in_background(self, updater.check_for_update, lambda info: self._checked(info, manual))

    def _checked(self, info: Any, manual: bool) -> None:
        self.checking = False
        self._again.start(tools.CHECK_EVERY * 1000)
        if isinstance(info, Exception):
            dlog_info("update", f"update check failed: {info}")
            if manual:
                tell(self.win, self.t("update_failed", error=str(info)), error=True, title=self.t("update_title"))
            return
        if info is None:
            dlog_info("update", f"up to date (v{__version__})")
            if manual:
                tell(self.win, self.t("update_none", version=__version__, edition=updater.EDITION),
                     title=self.t("update_title"))
            return
        if self.found is not None and self.found.version == info.version and (self.ready or self.busy):
            if manual:
                self.open()
            return
        if not manual and tools.still_uploading(info):
            dlog_info("update", f"v{info.version} is out, its update file is not there yet - looking again later")
            self._again.start(tools.CHECK_PENDING * 1000)
            return
        known = self.found is not None and self.found.version == info.version
        self.found, self.ready = info, None
        if not known:
            self._log(self.t("update_available_log", version=info.version, edition=updater.EDITION))
        self.changed.emit()
        if manual:
            self.open()
        elif self.win.settings.update_auto_download and tools.swap_file(info):
            self.load(info)
        elif not known:
            self._announce(self.t("update_available_log", version=info.version, edition=updater.EDITION))

    def open(self) -> None:
        if self.found is not None:
            UpdateDialog(self.win, self.found).exec()

    # -- load -----------------------------------------------------------------------------------
    def load(self, info: updater.ReleaseInfo, then: Optional[Callable[[], None]] = None) -> None:
        """Get the file for this copy; ``then`` runs as soon as it is here."""
        swap = tools.swap_file(info)
        file = swap or tools.setup_file(info)
        if file is None or self.busy:
            return
        name, url = file
        self._state(True, self.t("update_downloading_zip" if swap else "update_downloading"))

        def done(path: Any) -> None:
            self._state(False)
            if isinstance(path, Exception):
                dlog_warn("update", f"download failed: {path}")
                text = self.t("update_failed", error=str(path))
                tell(self.win, text, error=True, title=self.t("update_title")) if then else self._log(text)
                return
            self.ready = path
            self.changed.emit()
            if then is not None:
                then()
                return
            text = self.t("update_ready_log", version=info.version)
            self._log(text)
            self._announce(text)

        in_background(self, lambda: updater.download(url, name, self.progress.emit,
                                                     sha256=info.digests.get(name, "")), done)

    def _show_progress(self, done: int, total: int) -> None:
        if self.busy and total and self.found is not None:
            text = f"{self.text.split('  ')[0]}  {done * 100 // total} %"
            if text != self.text:
                self._state(True, text)

    # -- change -----------------------------------------------------------------------------------
    def now(self, info: updater.ReleaseInfo) -> None:
        """The "Update now" button: load first if needed, then change."""
        if self.busy:
            return
        if self.ready is None or not self.ready.is_file():
            self.load(info, lambda: self.now(info) if self.ready is not None else None)
        elif tools.swap_file(info):
            self._swap(info, self.ready)
        else:
            self._run_setup(self.ready)

    def _run_setup(self, path: Path) -> None:
        if self.win.live.busy() and not ask(self.win, self.t("confirm_quit")):
            return
        self.after_exit = lambda: tools.start_setup(path)
        self.win.leave(ask_first=False)

    def _swap(self, info: updater.ReleaseInfo, path: Path) -> None:
        self._state(True, self.t("update_applying", version=info.version))
        in_background(self, lambda: tools.install(path, info), lambda exe: self._swapped(info, exe))

    def _swapped(self, info: updater.ReleaseInfo, exe: Any) -> None:
        t = self.t
        if isinstance(exe, Exception):
            self._state(False)
            if isinstance(exe, self_update.ElevationDeclined):
                dlog_info("update", "the Windows question was declined, nothing changed")
                tell(self.win, t("update_admin_declined"), title=t("update_title"))
                return
            dlog_error("update", f"update could not be applied: {exe}")
            tell(self.win, t("update_apply_failed", error=str(exe)), error=True, title=t("update_title"))
            return
        dlog_info("update", f"v{info.version} is in place, handing over and restarting")
        self.restart(tools.restart_command(exe))

    def restart(self, cmd: list[str]) -> None:
        """End this program and start ``cmd``, which carries on with the running games."""
        self.win.live.call(self.win.live.engine.hand_over, self, lambda baton: self._handed_over(baton, cmd))

    def _handed_over(self, baton: Any, cmd: list[str]) -> None:
        if isinstance(baton, Exception):
            dlog_error("update", f"hand-over failed: {baton}")
            baton = ([], [])
        tools.save_baton(*baton)
        self.after_exit = lambda: self_update.launch(cmd)
        self.win.leave(ask_first=False)

    def finish(self) -> None:
        """Called by ``main`` when the engine has stopped: start the new version or its Setup."""
        step, self.after_exit = self.after_exit, None
        if step is None:
            return
        try:
            step()
        except OSError as exc:
            from PySide6.QtWidgets import QMessageBox
            dlog_error("update", f"could not start the new version: {exc}")
            QMessageBox.warning(None, plain(self.t("update_title")),
                                self.t("update_restart_failed", path=sys.executable, error=str(exc)))

    # -- what the window shows ----------------------------------------------------------------------
    def _state(self, busy: bool, text: str = "") -> None:
        self.busy, self.text = busy, text if busy else ""
        self.changed.emit()

    def _log(self, text: str) -> None:
        live = self.win.live
        live.post(lambda: live.engine.log(text))

    def _announce(self, text: str) -> None:
        """A notice that stays until it is read; next to the clock if the window is hidden."""
        if self.bar is not None:
            self.bar.close()
        bar = InfoBar.info(plain(self.t("update_title")), text, orient=Qt.Orientation.Vertical, duration=-1,
                           position=InfoBarPosition.BOTTOM_RIGHT, parent=self.win)
        btn = PushButton(FIF.UPDATE, plain(self.t("update_now_btn")), bar)
        btn.clicked.connect(lambda: (bar.close(), self.open()))
        bar.addWidget(btn)
        bar.closedSignal.connect(lambda: setattr(self, "bar", None))
        self.bar = bar
        self.win.background.notify(plain(self.t("update_title")), text)

    def _show_entry(self) -> None:
        """An entry in the navigation as long as a new version waits."""
        nav = self.win.navigationInterface
        if self.found is None:
            return
        text = self.text or plain(self.t("update_btn_ready", version=self.found.version))
        if ROUTE not in nav.panel.items:
            nav.insertItem(0, ROUTE, FIF.UPDATE, text, self.open, selectable=False,
                           position=NavigationItemPosition.BOTTOM, tooltip=text)
        nav.widget(ROUTE).setText(text)
        nav.widget(ROUTE).setToolTip(text)
