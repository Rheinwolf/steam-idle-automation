"""Start and end of the engine behind a window: autostart, change of version, command line.

Mixin for :class:`steam_idle.qt_ui.live.QtEngine`; everything runs on the engine's thread.

Changing the version while games run works like a relay race: :meth:`hand_over` lets go of the
running workers without stopping them, the new version picks the baton up in :meth:`take_over`.
"""
from __future__ import annotations

import os
import time
from typing import Iterable, Optional

from . import autostart, control, handoff
from .cleanup import steam_is_running
from .debug_log import LVL_WARN, dlog_info, dlog_warn
from .remote_server import UiThreadBridge

STEAM_CHECK_SECONDS = 5.0
MODES = ("playtime", "achievements")


class LifecycleMixin:
    def _lifecycle_init(self) -> None:
        self._resume: list[str] = []        # modes to carry on with once Steam is there
        self._resume_since = 0.0
        self._resume_next = 0.0
        self._resume_steam: Optional[float] = None
        self._baton: Optional[handoff.Handoff] = None
        self._control_allowed = False       # first look for a server mode that is already running

    def _lifecycle_tick(self, now: float) -> None:
        if not self._resume or now < self._resume_next:
            return
        self._resume_next = now + STEAM_CHECK_SECONDS
        if self._resume_steam is None and steam_is_running():
            self._resume_steam = now
        step = autostart.resume_ready(now, self._resume_since, self._resume_steam, self.settings.autostart_delay)
        if step == "wait":
            return
        modes, self._resume = self._resume, []
        if step == "go":
            self.resume(modes)
        else:
            self.log(self.t("autostart_no_steam"))

    # -- autostart -----------------------------------------------------------------
    def resume_after_sign_in(self) -> None:
        """Started by the system: wait for Steam, then carry on with what ran before."""
        modes = [m for m in autostart.resume_modes() if m in MODES] if self.settings.autostart_resume else []
        if modes:
            self._resume, self._resume_since, self._resume_steam = modes, time.monotonic(), None
            self.log(self.t("autostart_waiting", delay=self.settings.autostart_delay))

    def resume(self, modes: Iterable[str]) -> None:
        wanted = [m for m in modes if m in MODES and m not in self.runners and m not in self._want]
        if wanted:
            self._want = [*self._want, *wanted]
            self.log(self.t("autostart_resumed", modes=", ".join(self.t("autostart_mode_" + m) for m in wanted)))

    # -- change of version ------------------------------------------------------------
    def running_games(self) -> int:
        """Games that would move on to the new version (test runs would not)."""
        return sum(len(r.snapshot().running) for r in self.runners.values() if r.fixed_seconds is None)

    def hand_over(self) -> tuple[list[handoff.HandoffJob], list[str]]:
        """Let go of the running games without stopping them, then end this engine."""
        jobs: list[handoff.HandoffJob] = []
        modes = [m for m in (*self._want, *self._resume) if m in MODES]
        self._want, self._resume = [], []
        for mode, runner in list(self.runners.items()):
            if runner.fixed_seconds is not None:
                continue
            try:
                jobs += runner.detach_for_handoff()
            except Exception as exc:  # noqa: BLE001 - then this run just stops like on any close
                dlog_warn("update", f"{mode}: hand-over failed: {exc}")
                continue
            modes.append(mode)
            del self.runners[mode]
        self.request_stop()
        return jobs, modes

    def take_over(self, baton: handoff.Handoff) -> None:
        """The previous version left games running: keep them alive until the runs are back."""
        me = os.getpid()
        kept = [j for j in baton.jobs if handoff.same_process(j.pid, j.created)
                and handoff.claim_worker(j.stop_file, me)]
        self._baton = baton
        dlog_info("update", f"after update: {len(kept)}/{len(baton.jobs)} worker(s) claimed, modes={baton.modes}")
        if kept:
            self.log(self.t("update_games_kept", count=len(kept)))
        self.resume(baton.modes)

    def _run(self, mode: str, runner) -> None:
        if self._baton is not None and runner.fixed_seconds is None:
            jobs = self._baton.jobs_for(runner.mode)
            self._baton.jobs = [j for j in self._baton.jobs if j.mode != runner.mode]
            games = runner.adopt(jobs) if jobs else []
            if games:
                names = ", ".join(g.name for g in games[:6]) + (" …" if len(games) > 6 else "")
                self.log(self.t("update_adopted", count=len(games), games=names))
        super()._run(mode, runner)

    # -- "steam-idle status / start / stop" ----------------------------------------------
    def allow_control(self) -> None:
        """No other program of ours answers the command line: this one may."""
        self._control_allowed = True
        self._control_sync()

    def _control_sync(self) -> None:
        if not self.settings.cli_enabled or not self._control_allowed:
            self._control_stop()
        elif self.control is None:
            server = control.ControlServer(UiThreadBridge(self, self.post), kind=control.KIND_WINDOW,
                                           allow_achievements=lambda: self.settings.cli_achievements)
            try:
                server.start()
                self.control = server
            except OSError as exc:
                self.log(f"{self.t('cli_group')}: {exc}", LVL_WARN)

    def _control_stop(self) -> None:
        server, self.control = self.control, None
        if server is not None:
            server.stop()
