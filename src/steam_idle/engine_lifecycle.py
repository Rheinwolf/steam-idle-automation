"""Start and end of the engine behind a window: autostart, change of version, command line.

Mixin for :class:`steam_idle.qt_ui.live.QtEngine`; everything runs on the engine's thread.

Changing the version while games run works like a relay race: :meth:`hand_over` lets go of the
running workers without stopping them, the new version picks the baton up in :meth:`take_over`.
"""
from __future__ import annotations

import os
import time
from pathlib import Path
from typing import Iterable, Optional

from . import autostart, control, handoff, stop_all
from .cleanup import steam_is_running
from .debug_log import LVL_WARN, dlog_info, dlog_warn
from .remote_server import UiThreadBridge
from .scheduler import MODE_ACHIEVEMENTS, MODE_IDLE

STEAM_CHECK_SECONDS = 5.0
MODES = ("playtime", "achievements")
RUNNER_MODES = {"playtime": MODE_IDLE, "achievements": MODE_ACHIEVEMENTS}


class LifecycleMixin:
    def _lifecycle_init(self) -> None:
        self.hold = stop_all.Hold()         # after "Stop everything", see engine_stop
        self._resume: list[str] = []        # modes to carry on with once Steam is there
        self._resume_since = 0.0
        self._resume_next = 0.0
        self._resume_steam: Optional[float] = None
        self._baton: Optional[handoff.Handoff] = None
        self._kept: dict[str, int] = {}     # its games that run on while the library is still being read
        self.free_left: Optional[dict] = None   # Free Packages was running when the games were handed over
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
        self._handing_over = True
        self.free_left = self.free.baton()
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
        if self._baton is not None:     # not picked up yet: the library of this version is still being read
            for job in self._baton.jobs:
                try:
                    handoff.write_worker_handoff(job.stop_file, time.time() + handoff.WORKER_GRACE_SECONDS)
                    jobs.append(job)
                except OSError as exc:
                    dlog_warn("update", f"[{job.appid}] could not hand the worker over: {exc}")
            modes += [m for m in self._baton.modes if m not in modes and self._kept.get(m)]
        self._other_prober.memory.add(j.appid for j in jobs)
        self._other_prober.memory.save()     # Steam still shows them when the next program looks
        self.request_stop()
        return jobs, modes

    def take_over(self, baton: handoff.Handoff) -> None:
        """The previous version left games running: keep them alive until the runs are back."""
        me = os.getpid()
        kept = [j for j in baton.jobs if handoff.same_process(j.pid, j.created)
                and handoff.claim_worker(j.stop_file, me)]
        self._baton = baton
        handoff.hold_places(self.slot_pool, kept)
        self._other_prober.memory.add(j.appid for j in baton.jobs)
        self._kept = {m: sum(1 for j in kept if j.mode == RUNNER_MODES[m]) for m in MODES}
        dlog_info("update", f"after update: {len(kept)}/{len(baton.jobs)} worker(s) claimed, modes={baton.modes}")
        if kept:
            self.log(self.t("update_games_kept", count=len(kept)))
        self.hold.restore(baton.extra.get("stop_hold"), time.monotonic())     # what was stopped stays stopped
        self.resume(baton.modes)
        note = handoff.read_free_note(baton.extra)
        if note is not None:
            why = self.free.carry_on(note)
            if why in ("login", "source"):
                self.log(self.t("free_need_cookies" if why == "login" else "free_need_source"))

    def _own_appids(self) -> set[int]:
        """Games that still wait for their run belong to this program as well."""
        return super()._own_appids() | ({j.appid for j in self._baton.jobs} if self._baton is not None else set())

    def _handed_over(self, mode: str) -> int:
        """Games of the previous version that already run although their run has not begun here."""
        return self._kept.get(mode, 0)

    def _stop_mode(self, mode: str, forget: bool = True) -> None:
        """Stopped before the run began: the games kept so far must not run on without anybody watching."""
        if self._baton is not None:
            for job in self._baton.jobs_for(RUNNER_MODES.get(mode, "")):
                try:
                    Path(handoff.safe_stop_file(job.stop_file)).write_text("stop", encoding="utf-8")
                except OSError as exc:
                    dlog_warn("update", f"[{job.appid}] could not be stopped: {exc}")
            self._baton.jobs = [j for j in self._baton.jobs if j.mode != RUNNER_MODES.get(mode)]
        self._kept.pop(mode, None)
        super()._stop_mode(mode, forget)

    def _run(self, mode: str, runner) -> None:
        if self._baton is not None and runner.fixed_seconds is None:
            self._kept.pop(mode, None)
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
                                           allow_achievements=lambda: self.settings.cli_achievements, phones=self.phones,
                                           relay=self.phone_relay)
            try:
                server.start()
                self.control = server
            except OSError as exc:
                self.log(f"{self.t('cli_group')}: {exc}", LVL_WARN)

    def _control_stop(self) -> None:
        server, self.control = self.control, None
        if server is not None:
            server.stop()
