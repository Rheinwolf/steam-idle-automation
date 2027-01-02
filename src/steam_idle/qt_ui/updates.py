"""Look for a new version, load it, and change to it while the games keep running."""
from __future__ import annotations

import contextlib
import io
import sys
import webbrowser
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication, QDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, FluentIcon as FIF, InfoBar, InfoBarIcon, NavigationItemPosition, PushButton,
                                isDarkTheme)

from .. import __version__, changelog, config as cfg, self_update, setup_live, update_auto, update_tools as tools, \
    update_watch, updater
from ..debug_log import dlog_error, dlog_info, dlog_warn
from .changelog_view import ChangelogView
from .common import ask, in_background, plain, tell
from .notices import Notices
from .tool_dialogs import ToolDialog
from .update_card import RESTART, UPDATE, OldCard
from .version_back import VersionBack

FIRST_LOOK_MS = 4000
SWEEP_MS = 10 * 60 * 1000
AUTO_MS = 1000              # how often it looks for a good moment
ROUTE = "update"
NEWS, COUNT, DONE = "news", "count", "done"     # the notices: a version is there, it starts in a moment, it is in


class UpdateDialog(ToolDialog):
    """``info`` = the version to change to, ``building`` = a newer one without files yet; none of both: only the change log."""

    def __init__(self, win, info: Optional[updater.ReleaseInfo] = None,
                 building: Optional[updater.ReleaseInfo] = None, releases: Iterable[updater.ReleaseInfo] = ()) -> None:
        super().__init__(win, "update_title" if info or building else "upd_log_btn", width=1180, height=860)
        t, self.info = self.t, info
        lines = []
        if info is not None:
            lines.append(t("update_available", version=info.version, current=__version__, edition=t("app_desktop")))
            if building is not None:
                lines.append(t("upd_building_offer", newer=building.version, version=info.version))
        elif building is not None:
            auto = update_auto.looks(win.settings)
            lines.append(t("upd_building", version=building.version) + " "
                         + (t("upd_building_auto", minutes=win.settings.update_pending_minutes) if auto
                            else t("upd_building_manual")))
        else:
            lines.append(t("update_current", version=__version__, edition=t("app_desktop")))
        text = BodyLabel("\n".join(lines), self)
        text.setWordWrap(True)
        self.viewLayout.addWidget(text)
        self.log = ChangelogView(win, (info or building).version if info or building else __version__, releases, self,
                                 fetch=updater.fetch_releases, go_back=win.updates.go_back)
        self.viewLayout.addWidget(self.log, 1)
        self.viewLayout.addWidget(self.status)
        self.now_btn: Optional[PushButton] = None
        if info is None:
            return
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


class Updates(VersionBack, QObject):
    """States: nothing new -> found -> loading -> ready -> applying. ``changed`` after every step."""
    changed = Signal()
    progress = Signal(int, int)         # from the loading thread

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.found: Optional[updater.ReleaseInfo] = None
        self.seen = updater.Look()              # the last answer of GitHub
        self.ready: Optional[Path] = None       # the loaded file for ``found``
        self.checking = self.busy = False
        self.text = ""                          # what is happening right now
        self.after_exit: Optional[Callable[[], None]] = None    # the very last step of this program
        self.percent: Optional[int] = None      # while loading
        self.count: Optional[int] = None        # seconds until it starts by itself
        self.notices = Notices(win, tools.icon_file())
        self.card: Optional[OldCard] = None     # stands in for the window until the new version is up
        self.watch = update_watch.Watch(cfg.DATA_DIR)   # when to look again
        self.auto = update_auto.Auto(cfg.DATA_DIR)
        self.alone: Optional[bool] = None       # can this copy install by itself? None = not asked yet
        self.quiet = False                      # the change that is running was started by nobody
        self._auto_timer = QTimer(self)
        self._auto_timer.timeout.connect(self._auto_tick)
        self.setup = setup_live.SetupLive()     # a Setup may ask to swap the files under the running games
        self.swapping = False
        self._setup_timer = QTimer(self)
        self._setup_timer.timeout.connect(self._look_for_setup)
        self.progress.connect(self._show_progress)
        self.changed.connect(self._show_entry)

    @property
    def bar(self) -> Optional[InfoBar]:
        return self.notices.bars.get(NEWS)

    @property
    def count_bar(self) -> Optional[InfoBar]:
        return self.notices.bars.get(COUNT)

    def begin(self) -> None:
        self.sweep()
        self._setup_timer.start(setup_live.POLL_MS)
        QTimer.singleShot(FIRST_LOOK_MS, lambda: self._auto_timer.start(AUTO_MS))

    def _look_again(self) -> None:
        opts, looking = tools.options(self.win.settings), update_auto.looks(self.win.settings)
        self.watch.listen(opts, looking)
        if looking and not self.busy and not self.checking and self.watch.due(opts):
            self.check()

    def sweep(self) -> None:
        if tools.sweep_old_portables():
            QTimer.singleShot(SWEEP_MS, self.sweep)

    # -- look -------------------------------------------------------------------------------
    def check(self, manual: bool = False) -> None:
        if self.checking:
            return
        self.checking = True
        self.changed.emit()
        sign = not manual and self.watch.sign_is_enough(tools.options(self.win.settings))
        in_background(self, lambda: tools.look(self.win.settings, self.seen, sign),
                      lambda seen: self._checked(seen, manual))

    def _checked(self, seen: Any, manual: bool) -> None:
        self.checking = False
        self.changed.emit()
        failed = isinstance(seen, Exception)
        self.watch.looked(tools.options(self.win.settings), failed=failed,
                          building=not failed and seen.building is not None, full=seen is not self.seen)
        if failed:
            dlog_info("update", f"update check failed: {seen}")
            if manual:
                tell(self.win, self.t("update_failed", error=str(seen)), error=True, title=self.t("update_title"))
            return
        self.win.live.engine.version_news.found(seen.releases)
        newest = seen.offer or seen.building
        changelog.keep_in_background(self.win.settings, newest.version if newest else __version__,
                                     self.t.language, cfg.CACHE_DIR)
        if seen is self.seen and not manual:        # the door sign says: nothing new
            return
        self.seen, info = seen, seen.offer
        if seen.building is not None:
            dlog_info("update", f"v{seen.building.version} is out, its files are not there yet - "
                                f"offering {info.version if info else 'nothing'}, looking again soon")
            if info is None:
                if manual:
                    UpdateDialog(self.win, None, seen.building, seen.releases).exec()
                return
        if info is None:
            dlog_info("update", f"up to date (v{__version__})")
            if manual:
                tell(self.win, self.t("update_none", version=__version__, edition=self.t("app_desktop")),
                     title=self.t("update_title"))
            return
        if self.found is not None and self.found.version == info.version and (self.ready or self.busy):
            if manual:
                self.open()
            return
        known = self.found is not None and self.found.version == info.version
        self.found, self.ready = info, None
        if not known:
            self._log(self.t("update_available_log", version=info.version, edition=self.t("app_desktop")))
        self.changed.emit()
        if manual:
            self.open()
        elif self.win.settings.update_mode != update_auto.OFF and tools.swap_file(info):
            self.load(info)
        elif not known:
            self._announce(self.t("update_available_log", version=info.version, edition=self.t("app_desktop")))

    def open(self) -> None:
        if self.found is not None:
            UpdateDialog(self.win, self.found, self.seen.building, self.seen.releases).exec()

    def go(self, ask_first: bool = False) -> None:
        """The box in the title bar: change now, or show first what is new."""
        info = self.found
        if info is None or self.busy:
            return
        if not ask_first and self.count is not None:
            self._install_quietly()
        elif not ask_first and (tools.swap_file(info) or tools.setup_file(info)):
            self.now(info)
        else:                       # nothing this copy could do by itself: the window has the download page
            self.open()

    def show_log(self) -> None:
        """The change log without an update; versions that are out already are in it."""
        UpdateDialog(self.win, self.seen.offer, self.seen.building, self.seen.releases).exec()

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
            self._loaded(info)

        in_background(self, lambda: updater.download(url, name, self.progress.emit,
                                                     sha256=info.digests.get(name, "")), done)

    def _loaded(self, info: updater.ReleaseInfo) -> None:
        """The file is here: tell, or wait for a good moment."""
        if self.win.settings.update_mode != update_auto.AUTO:
            text = self.t("update_ready_log", version=info.version)
            self._log(text)
            self._announce(text)
            return
        self.ask_alone(lambda: self._log(self.t("upd_auto_wait", version=info.version)) if self.alone
                       else self._announce(self.t("upd_auto_locked", version=info.version)))

    # -- by itself (v1.7.7) ---------------------------------------------------------------------
    def ask_alone(self, then: Optional[Callable[[], None]] = None) -> None:
        """Would Windows ask before a change? Also called when the permission was given or taken back."""
        def answer(alone: Any) -> None:
            self.alone = alone is True
            if then is not None:
                then()

        in_background(self, tools.installs_alone, answer)

    def _dialog_open(self) -> bool:
        return QApplication.activeModalWidget() is not None or QApplication.activePopupWidget() is not None \
            or any(d.isVisible() for d in self.win.findChildren(QDialog))

    def _tied_up(self) -> bool:
        live = self.win.live
        return self.auto.free_blocks(live.free_state()) or live.tied_up()

    def _auto_tick(self) -> None:
        front = QApplication.applicationState() == Qt.ApplicationState.ApplicationActive
        self.auto.see(front)
        self._look_again()
        s, info = self.win.settings, self.found
        if s.update_mode != update_auto.AUTO or info is None or self.ready is None or self.busy or self.swapping \
                or self.after_exit is not None:
            self._show_count(None)
            return
        if self.alone is None:
            self.alone = False      # asked once; the answer comes in a moment
            self.ask_alone()
        if not self.alone:
            self._show_count(None)
            return
        opts = tools.options(s)
        facts = self.auto.facts(info.version, info.published, front=front, away_minutes=update_auto.away_minutes(),
                                games=self.win.live.playing(), dialog=self._dialog_open(), work=self._tied_up())
        step = self.auto.tick(opts, facts)
        self._show_count(info if step == "count" else None)
        if step == update_auto.GO:
            self._install_quietly()

    def _install_quietly(self) -> None:
        info, path = self.found, self.ready
        if info is None or path is None or not path.is_file():     # somebody tidied the temp folder up
            self.ready = None
            if info is not None:
                self.load(info)
            return
        self.auto.remember(info.version)
        self._log(self.t("update_applying", version=info.version))
        self._swap(info, path, quietly=True)

    def _show_count(self, info: Optional[updater.ReleaseInfo]) -> None:
        """The notice before it starts, with a way out."""
        count = None if info is None else self.auto.left
        if count == self.count:
            return
        first, self.count = self.count is None, count
        self.changed.emit()             # the box in the title bar counts as well
        if info is None:
            self.notices.close(COUNT)
            return
        t, whole = self.t, max(1, self.win.settings.update_countdown_seconds)
        text, left = t("upd_auto_count", version=info.version, seconds=count), t("un_left", seconds=count)
        fraction = 1 - count / whole
        if not first:
            self.notices.count(COUNT, fraction, left, text)
            return
        self.notices.show(COUNT, t("un_count_title", version=info.version), t("uc_text"), (
            ("now", plain(t("upd_auto_now")), self._count_now), ("later", plain(t("upd_auto_later")), self.later)),
            status=t("un_count_status"), fraction=fraction, left=left, closable=False, bar_text=text)

    def _count_now(self) -> None:
        if self.found is not None and self.ready is not None and not self.busy and not self.swapping:
            self._install_quietly()

    def later(self) -> None:
        self.auto.later(tools.options(self.win.settings))
        self._show_count(None)

    def tell_installed(self, old: str) -> None:
        """First thing after an automatic update: what happened while nobody was looking."""
        self.notices.show(DONE, plain(self.t("update_title")), self.t("upd_auto_done", version=__version__, old=old),
                          (("log", plain(self.t("un_whats_new")), lambda: self._in_front(self.show_log)),),
                          icon=InfoBarIcon.SUCCESS, duration=20_000)

    def _in_front(self, step: Callable[[], None]) -> None:
        """For answers to a notification: the window may be hidden or behind others."""
        self.win.background.show_window()
        step()

    def _show_progress(self, done: int, total: int) -> None:
        if self.busy and total and self.found is not None:
            self.percent = done * 100 // total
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
        if self.win.live.busy() and not ask(self.win, self.win.live.quit_question()):
            return
        self.after_exit = lambda: tools.start_setup(path)
        self.win.leave(ask_first=False)

    def _swap(self, info: updater.ReleaseInfo, path: Path, quietly: bool = False) -> None:
        self.swapping, self.quiet = True, quietly
        self._show_count(None)
        self._state(True, self.t("update_applying", version=info.version))
        in_background(self, lambda: tools.install(path, info, quietly), lambda exe: self._swapped(info, exe))

    def _swapped(self, info: updater.ReleaseInfo, exe: Any) -> None:
        t = self.t
        if isinstance(exe, Exception):
            self.swapping = False
            self._state(False)
            if isinstance(exe, self_update.ElevationDeclined):
                dlog_info("update", "the Windows question was declined, nothing changed")
                tell(self.win, t("update_admin_declined"), title=t("update_title"))
                return
            dlog_error("update", f"update could not be applied: {exe}")
            if self.quiet:
                text = t("upd_auto_failed", version=info.version, error=str(exe))
                self._log(text)
                self._announce(text)
                return
            tell(self.win, t("update_apply_failed", error=str(exe)), error=True, title=t("update_title"))
            return
        if self.quiet and (self._dialog_open() or self._tied_up()):
            QTimer.singleShot(AUTO_MS, lambda: self._swapped(info, exe))    # somebody came back: let them finish
            return
        dlog_info("update", f"v{info.version} is in place, handing over and restarting")
        self.restart(tools.restart_command(exe), info.version)

    def restart(self, cmd: list[str], version: str = "", card: bool = True) -> None:
        """End this program and start ``cmd``, which carries on with the running games.

        ``version``: the one that is started, else it is this one again. ``card``: say so while the window is away.
        """
        if card:
            self.card = OldCard(self.win, version or __version__, UPDATE if version else RESTART, isDarkTheme())
        self.win.live.call(self.win.live.engine.hand_over, self,
                           lambda baton: self._handed_over(baton, lambda: self_update.launch(cmd)))

    def _look_for_setup(self) -> None:
        """Somebody started the Setup by hand: hand the games over, wait outside and come back."""
        if self.after_exit is not None or self.win.stopper.quitting or self.setup.tick(self.win.settings.setup_live_update) is None:
            return
        if self.swapping:
            self.setup.refuse()
            return
        self.swapping = True
        self._setup_timer.stop()
        self._log(self.t("setup_live_log"))
        self.win.live.call(self.win.live.engine.hand_over, self,
                           lambda baton: self._handed_over(baton, self._wait_for_setup))

    def _wait_for_setup(self) -> None:
        self.setup.stand_by(tools.baton_file(), self.win.settings.setup_live_wait_minutes)
        self.setup.start_again()

    def _handed_over(self, baton: Any, last_step: Callable[[], None]) -> None:
        if isinstance(baton, Exception):
            dlog_error("update", f"hand-over failed: {baton}")
            baton = ([], [])
        tools.save_baton(*baton, tools.window_extra(self.win.background.state(), self.win.page_key(), self.quiet,
                                                    self.win.live.engine.free_left, self.win.live.engine.stop_note()))
        self.after_exit = last_step
        self.win.leave(ask_first=False)

    def finish(self) -> None:
        """Called by ``main`` when the engine has stopped: start the new version or its Setup."""
        self.notices.close_all()        # nobody would answer their buttons any more
        step, self.after_exit = self.after_exit, None
        if step is None:
            return
        card, self.card = self.card, None
        try:
            if card is not None:
                card.pass_on(step)
            else:
                step()
        except OSError as exc:
            from PySide6.QtWidgets import QMessageBox
            dlog_error("update", f"could not start the new version: {exc}")
            QMessageBox.warning(self.win, plain(self.t("update_title")),
                                self.t("update_restart_failed", path=sys.executable, error=str(exc)))

    # -- what the window shows ----------------------------------------------------------------------
    def _state(self, busy: bool, text: str = "") -> None:
        self.busy, self.text = busy, text if busy else ""
        if not busy or "%" not in text:
            self.percent = None
        self.changed.emit()

    def _log(self, text: str) -> None:
        live = self.win.live
        live.post(lambda: live.engine.log(text))

    def _announce(self, text: str) -> None:
        """A notice that stays until it is read."""
        look = lambda: self._in_front(self.open)  # noqa: E731
        self.notices.show(NEWS, plain(self.t("update_title")), text, (("open", plain(self.t("un_look")), look),), click=look)

    def _show_entry(self) -> None:
        """An entry in the navigation as long as a new version waits; not needed with the box in the title bar."""
        nav = self.win.navigationInterface
        if ROUTE in nav.panel.items:
            nav.widget(ROUTE).setVisible(not self.win.settings.qt_title_update)
        if self.found is None or self.win.settings.qt_title_update:
            return
        text = self.text or plain(self.t("update_btn_ready", version=self.found.version))
        if ROUTE not in nav.panel.items:
            nav.insertItem(0, ROUTE, FIF.UPDATE, text, self.open, selectable=False,
                           position=NavigationItemPosition.BOTTOM, tooltip=text)
        nav.widget(ROUTE).setText(text)
        nav.widget(ROUTE).setToolTip(text)
