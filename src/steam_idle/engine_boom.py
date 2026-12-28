"""Self-destruct mode (v2.6.6) for the engine; what it is made of lives in :mod:`self_destruct`.

Mixin for :class:`steam_idle.headless.Engine`, so the window, the program without a window and the phone
share it. Everything runs on the engine's thread except :meth:`boom_stop` and the gate, which any thread
may use: "stop" must work even while the engine is out of breath.

From the click to the bang: the key is checked, running games end, Steam is asked whether it is there,
settings and databases are copied, the black box is opened, and only then the first wave starts. While
the mode is on, the engine does little else. It never comes back by itself: nothing about it is saved.
"""
from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from . import autostart, config as cfg, real_games, self_destruct as sd, steam_state
from .cleanup import steam_is_running
from .debug_log import LVL_WARN, dlog_info, dlog_warn
from .library import Game, find_steam_folder
from .scheduler import STEAM_PARALLEL_LIMIT
from .worker import parent_alive

PLAYTIME, ACHIEVEMENTS = "playtime", "achievements"
CLEAR_SECONDS = 90.0            # the running games must be gone and Steam must have answered by then
STEAM_SECONDS = 10.0
STEAM_MISSES = 3
INSTALLED_SECONDS = 60.0        # so long the list of installed games is good enough for showing a number
RELOAD_SECONDS = 45.0           # Steam needs a moment until it tells the new playtime
BACK = ("button", "time", "memory", "steam", "empty")      # these ends let the runs from before carry on


@dataclass
class _Plan:
    """The mode is going to start: what ran before, and until when it may take."""
    modes: list[str]
    until: float
    saving: bool = False
    called_off: str = ""        # why


@dataclass
class _Watch:
    next: float = 0.0
    misses: int = 0
    busy: bool = field(default=False)


class BoomMixin:
    settings: Any
    t: Callable[..., str]
    runners: dict
    games: Any
    slot_pool: Any

    def _boom_init(self) -> None:
        self.boom: Optional[sd.SelfDestructRun] = None
        self.boom_gate = sd.Gate()
        self.boom_last: Optional[sd.Report] = None      # how the run before ended
        self.boom_steam_alive: Callable[[], bool] = steam_is_running
        self._boom_plan: Optional[_Plan] = None
        self._boom_before: list[str] = []
        self._boom_watch = _Watch()
        self._boom_reload = 0.0
        self._boom_phones: dict[str, str] = {}      # v3.0.2: keys that phones have made -> name of the phone
        self._boom_found: tuple[float, str, dict[int, Path]] = (0.0, "", {})

    # -- questions ----------------------------------------------------------------------------------------
    @property
    def boom_phase(self) -> str:
        """"" = off, ``clearing`` = getting ready, ``running`` or ``stopping``."""
        run = self.boom
        if run is not None:
            return "stopping" if run._stop.is_set() else "running"
        return "clearing" if self._boom_plan is not None else ""

    def boom_folder(self) -> Path:
        return Path(cfg.LOG_FILE).parent

    def _boom_installed(self, fresh: bool = False) -> dict[int, Path]:
        """The games that could really start, asked anew at most once a minute."""
        now, configured = time.monotonic(), self.settings.steam_path
        until, asked_for, found = self._boom_found
        if fresh or now >= until or asked_for != configured:
            found = real_games.installed(find_steam_folder(configured))
            self._boom_found = (now + INSTALLED_SECONDS, configured, found)
        return found

    def boom_games(self, fresh: bool = False) -> tuple[list[Game], list[Game]]:
        """(what would idle, what would really start)."""
        return sd.split(self.games or [], self.settings, lambda: self._boom_installed(fresh))

    def boom_count(self) -> int:
        return sum(map(len, self.boom_games()))

    def boom_warning(self, status: dict) -> str:
        """The red sentence, for what is set right now."""
        key = {"real": "boom_warning_real", "both": "boom_warning_both"}.get(status["what"], "boom_warning")
        return self.t(key, count=status["count"], real=status["real"])

    def boom_phone_waits(self) -> Optional[tuple[str, float, str]]:
        """A phone has armed the mode: (its name, seconds until it may start, key). The window warns about it."""
        for token, name in reversed(list(self._boom_phones.items())):
            left = self.boom_gate.left(token)
            if left is not None:
                return name, left, token
            self._boom_phones.pop(token, None)
        return None

    def boom_defuse(self) -> None:
        """The person at the PC says no: every key a phone holds is worthless now."""
        for token in list(self._boom_phones):
            self.boom_gate.cancel(token)
        self._boom_phones.clear()
        self.log(self.t("boom_msg_cancelled"))
        self._emit("boom", self.boom_phase)

    def boom_status(self) -> dict[str, Any]:
        """For the window and the phone; numbers only, the words are theirs."""
        run, opts = self.boom, sd.options_from(self.settings)
        idle, real = (run.total - len(run.real_ids), len(run.real_ids)) if run is not None else map(len, self.boom_games())
        count = idle + real
        vitals = dict(run.vitals) if run is not None else sd.memory()
        out: dict[str, Any] = {"phase": self.boom_phase, "count": count, "ready": self.games is not None,
                               "timer": opts["boom_timer_seconds"], "need_mb": idle * sd.WORKER_MB + real * real_games.REAL_MB,
                               "what": opts["boom_what"] if run is None else run.opts["boom_what"], "real": real, "phone": opts["boom_phone"],
                               "ram_free_mb": vitals.get("ram_free", -1), "ram_total_mb": vitals.get("ram_total", -1),
                               "cpu": vitals.get("cpu", -1)}
        if run is not None:
            running, starting = run.count()
            out.update(running=running, starting=starting, failed=run.failed, waiting=run.waiting,
                       peak=max(run.peak, running), last=run.last, seconds=int(time.monotonic() - run.began),
                       log=run.box.path.name)
        last = self.boom_last
        if last is not None:
            out["before"] = {"crashed": last.crashed, "rebooted": last.rebooted, "noted": last.noted, "began": last.began,
                             "seconds": int(last.seconds), "peak": last.peak, "launched": last.launched,
                             "total": last.total, "last": last.last, "ram_free_mb": last.ram_free,
                             "end": last.end, "log": last.path.name}
        return out

    def boom_blocked(self) -> str:
        """Why the mode cannot be armed right now, as a text; "" = it can."""
        t = self.t
        if getattr(self, "account_busy", False):
            return t("acc_busy")
        if self.boom_phase:
            return t("boom_busy")
        if self.games is None:
            return t("library_missing")
        return "" if self.boom_count() else t("boom_err_none")

    # -- arming and starting --------------------------------------------------------------------------------
    def boom_arm(self) -> dict[str, Any]:
        """The first key: from now on the timer runs, here on the PC."""
        self.boom_games(fresh=True)
        blocked = self.boom_blocked()
        if blocked:
            return {"ok": False, "error": blocked}
        seconds, status = sd.options_from(self.settings)["boom_timer_seconds"], self.boom_status()
        token = self.boom_gate.arm(seconds, status["what"])
        self.log(self.t("boom_log_armed", seconds=seconds))
        return {"ok": True, "token": token, "seconds": seconds, "open": sd.OPEN_SECONDS,
                **{k: status[k] for k in ("count", "need_mb", "ram_free_mb", "ram_total_mb", "what", "real")}}

    def boom_start(self, token: Any) -> dict[str, Any]:
        """The second key. Refused before the timer is over, whoever asks."""
        t, blocked = self.t, self.boom_blocked()
        if blocked:
            return {"ok": False, "error": blocked}
        if not self.boom_gate.fits(token, sd.options_from(self.settings)["boom_what"]):
            self.boom_gate.cancel(token)        # somebody has changed the setting since the warning
        why = self.boom_gate.use(token)
        if why == "wait":
            return {"ok": False, "error": t("boom_err_wait", n=int(self.boom_gate.left(token) or 0) + 1)}
        if why:
            return {"ok": False, "error": t("boom_err_old")}
        self.boom_gate.clear()
        self._boom_phones.clear()
        self.by_hand(PLAYTIME)
        waiting = [*self._want, *getattr(self, "_resume", [])]
        self._want = []
        if hasattr(self, "_resume"):
            self._resume = []
        modes = [m for m in (PLAYTIME, ACHIEVEMENTS) if m in waiting or m in self.runners and self.runners[m].fixed_seconds is None
                 or self._handed_over(m)]
        dlog_info("boom", f"self-destruct mode confirmed; before it: {modes}")
        self.log("💥 " + t("boom_log_clearing"))
        for mode in (PLAYTIME, ACHIEVEMENTS):       # resume.json keeps them: after a crash the normal runs come back, never this one
            if mode in self.runners or self._handed_over(mode):
                self._stop_mode(mode, forget=False)
        self._boom_plan = _Plan(modes, time.monotonic() + CLEAR_SECONDS)
        self.steam, self._next_probe = steam_state.UNKNOWN, 0.0
        self._emit("boom", self.boom_phase)
        return {"ok": True, "message": t("boom_msg_started")}

    def boom_stop(self, reason: str = "button") -> bool:
        """Any thread, returns at once. ``button`` and the limits lead back to the runs from before, a normal
        "stop" does not. Was there anything to stop?"""
        plan, run = self._boom_plan, self.boom
        if plan is not None:
            plan.called_off = plan.called_off or reason
        if run is not None:
            run.end(reason)
        return plan is not None or run is not None

    def boom_seen(self) -> None:
        """The person knows how it ended."""
        last = self.boom_last
        if last is not None and not last.noted:
            sd.mark_noted(last)
            self.boom_last = sd.read_report(last.path, sd.booted())
            self._emit("boom", self.boom_phase)

    def boom_action(self, action: str, body: dict) -> Optional[dict]:
        """Orders from the phone; None = not about this mode. ``phone`` in the body is what the server calls it."""
        if action in ("boom_arm", "boom_start") and not sd.options_from(self.settings)["boom_phone"]:
            # v3.0.2: no matter who asks. The new apps show a green page instead, older ones show this text.
            return {"ok": False, "error": f"{self.t('boom_safe_title')} {self.t('boom_safe_text')}", "denied": "boom_phone"}
        if action == "boom_arm":
            answer = self.boom_arm()
            if answer["ok"]:
                name = str(body.get("phone") or "") or self.t("ph_shared")
                self._boom_phones[answer["token"]] = name
                self.log("💥 " + self.t("boom_phone_armed", name=name), LVL_WARN)
                self._emit("boom", self.boom_phase)
            return answer
        if action == "boom_start":
            return self.boom_start(body.get("token"))
        if action == "boom_cancel":
            self.boom_gate.cancel(body.get("token") or "")
            self._boom_phones.pop(str(body.get("token") or ""), None)
            self._emit("boom", self.boom_phase)
            return {"ok": True, "message": self.t("boom_msg_cancelled")}
        if action == "boom_stop":
            self.boom_stop()
            return {"ok": True, "message": self.t("boom_msg_stopping")}
        if action == "boom_seen":
            self.boom_seen()
            return {"ok": True}
        if self.boom_phase and action in ("playtime_start", "achievements_start", "game_toggle"):
            return {"ok": False, "error": self.t("boom_busy")}
        return None

    # -- every second while it is on ---------------------------------------------------------------------------
    def _boom_tick(self, now: float) -> None:
        self._reap()
        plan = self._boom_plan
        if plan is not None:
            self._check_steam(now)
            if plan.called_off:
                self._boom_before = plan.modes
                self._boom_return(plan.called_off)
                self._boom_plan = None
                self.log(self.t("boom_log_off"))
                self._emit("boom", "")
            elif now >= plan.until:
                self._boom_failed(self.t("boom_err_steam"))
            elif not plan.saving and self._ready() and not any(m in self.runners for m in (PLAYTIME, ACHIEVEMENTS)):
                plan.saving = True
                self._boom_save(plan)
        elif self.boom is not None:
            self._boom_steam(now)

    def _boom_save(self, plan: _Plan) -> None:
        wanted, folder = sd.options_from(self.settings)["boom_backup"], cfg.DATA_DIR

        def work() -> None:
            error = ""
            if wanted:
                try:
                    dlog_info("boom", f"backup: {sd.backup(folder).name}")
                except OSError as exc:
                    error = str(exc)
            self.post(lambda: self._boom_go(plan, error))

        threading.Thread(target=work, name="boom-backup", daemon=True).start()

    def _boom_failed(self, text: str) -> None:
        self._boom_before = self._boom_plan.modes if self._boom_plan is not None else []
        self._boom_plan = None
        self.log("⚠ " + text, LVL_WARN)
        self._emit("answer", text)
        self._boom_return("empty")
        self._emit("boom", "")

    def _boom_go(self, plan: _Plan, error: str) -> None:
        if plan is not self._boom_plan or plan.called_off:
            return
        t = self.t
        if error:
            self._boom_failed(t("boom_err_backup", error=error))
            return
        idle, real = self.boom_games(fresh=True)
        games, library = [*idle, *real], self._library_file()
        if not games or idle and library is None:
            self._boom_failed(t("dll_missing") if games else t("boom_err_none"))
            return
        try:
            box = sd.BlackBox(self.boom_folder(), sd.options_from(self.settings)["boom_keep_logs"])
        except OSError as exc:              # without the recorder nobody would know what happened
            self._boom_failed(t("boom_err_log", error=exc))
            return
        self.slot_pool.max_slots = len(games) + STEAM_PARALLEL_LIMIT
        run = sd.SelfDestructRun(idle, self.settings, box, dll=library, slot_pool=self.slot_pool, on_cleanup=self._cleanup(),
                                 real=real, folders=self._boom_installed(), steam=find_steam_folder(self.settings.steam_path),
                                 on_low=lambda: self.log("⚠ " + self.t("boom_log_memory"), LVL_WARN),
                                 on_time=lambda: self.log(self.t("boom_log_time")))
        self._boom_before, self._boom_plan, self._boom_watch = plan.modes, None, _Watch(time.monotonic() + STEAM_SECONDS)
        self.boom = self.runners[PLAYTIME] = run
        run.hold = lambda: self.invisible.hold(PLAYTIME)
        self._seen_history[PLAYTIME] = 0
        self._failed_games.clear()
        self.log("💥 " + t("boom_log_started", count=len(games), file=box.path.name))
        run.start()
        self._emit("run", (PLAYTIME, "started"))
        self._emit("boom", self.boom_phase)

    def _boom_steam(self, now: float) -> None:
        """Without Steam nothing counts any more. Asking may fail on a PC that is out of memory: that is no answer."""
        watch = self._boom_watch
        if watch.busy or now < watch.next:
            return
        watch.busy, watch.next = True, now + STEAM_SECONDS

        def work() -> None:
            try:
                alive = self.boom_steam_alive()
            except Exception as exc:  # noqa: BLE001 - see above
                dlog_warn("boom", f"Steam check: {exc.__class__.__name__}")
                alive = True
            watch.misses = 0 if alive else watch.misses + 1
            watch.busy = False
            if watch.misses >= STEAM_MISSES and watch is self._boom_watch:
                self.boom_stop("steam")

        threading.Thread(target=work, name="boom-steam", daemon=True).start()

    # -- the end ---------------------------------------------------------------------------------------------------
    def _boom_over(self, run: sd.SelfDestructRun) -> None:
        """Every worker is gone: write the last line, give the places back, carry on as before."""
        run.close()
        self.slot_pool.max_slots = STEAM_PARALLEL_LIMIT
        self.boom_last = sd.read_report(run.box.path)
        self._failed_games.clear()
        self.log(self.t("boom_log_over", peak=run.peak, total=run.total, failed=run.failed, file=run.box.path.name))
        self._boom_return(run.reason or "empty")
        self.boom = None                    # last: from here on others may start again
        self._boom_reload = time.monotonic() + RELOAD_SECONDS
        self._emit("boom", "")

    def _boom_return(self, reason: str) -> None:
        modes, self._boom_before = self._boom_before, []
        if self.stop_event.is_set():
            return                          # the program closes: the next autostart carries on
        if reason in BACK and self.settings.boom_resume:
            self._want += [m for m in modes if m not in self._want and not self._holds(m)]
        else:
            for mode in modes:
                autostart.mark_stopped(mode)

    def _boom_close(self) -> None:
        """The program ends. The workers are already gone."""
        run = self.boom
        if run is not None:
            run.close()
            self.boom = None

    # -- after a crash ------------------------------------------------------------------------------------------------
    def _boom_look_back(self) -> None:
        """First thing after the start: did the last run end, or did it take the PC with it?"""
        last = sd.last_report(self.boom_folder())
        if last is not None and last.crashed and not last.rebooted and last.pid not in (0, os.getpid()) and parent_alive(last.pid):
            return                          # another program of ours is in the middle of it
        self.boom_last = last
        self._emit("boom", "")
        if last is not None and last.crashed and not last.noted:
            self.log("💥 " + self.boom_report_text(last), LVL_WARN)

    def boom_report_text(self, last: sd.Report) -> str:
        t, seconds = self.t, int(last.seconds)
        ram = f"{last.ram_free:,} MB" if last.ram_free >= 0 else "–"
        return " ".join((t("boom_last_ok" if not last.crashed else "boom_crash_pc" if last.rebooted else "boom_crash_app"),
                         t("boom_crash_facts", began=last.began, time=f"{seconds // 60}:{seconds % 60:02d}", peak=last.peak,
                           total=last.total, ram=ram, last=last.last or "–")))
