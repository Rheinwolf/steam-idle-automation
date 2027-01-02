""""Stop everything" (v1.9.7) for the engine behind a window; the rules live in :mod:`stop_all`.

Mixin for :class:`steam_idle.qt_ui.live.QtEngine`. Everything runs on the engine's thread except
:meth:`stop_counts`, :meth:`begin_quit` and :meth:`kill_left`, which the window calls directly.
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass
from typing import Any, Callable, Optional

from . import autostart, handoff, stop_all as sa
from .debug_log import dlog_info
from .engine_lifecycle import RUNNER_MODES

GAMES = ("playtime", "achievements")
STOP_SECONDS = 45.0         # "stopping …" is shown at most that long


@dataclass(frozen=True)
class StopState:
    left: int = 0               # still stopping
    held: bool = False          # automatic starts rest …
    until: str = ""             # … until then ("" = until something is started by hand)


class StopMixin:
    settings: Any
    runners: dict
    free: Any

    def _stop_init(self) -> None:
        self.stops = 0                      # how often "stop everything" was pressed
        self.stop_quitting = False
        self.stop_tools: dict[str, tuple[Callable[[], Any], Callable[[], bool]]] = {}   # open windows: stop, busy?
        self._stop_until = 0.0
        self._stop_fresh: set[str] = set()  # what "stopping …" is about: neither unticked parts nor new starts
        self._stop_orphans: list[handoff.HandoffJob] = []
        self._stop_shown = StopState()
        self.free.rests = lambda: self._holds("free")

    # -- what is running ------------------------------------------------------------------------------
    def stop_counts(self) -> dict[str, int]:
        """Part -> how many things of it are still running (games count one by one)."""
        runners = dict(self.runners)

        def games(mode: str) -> int:
            run = runners.get(mode)
            old = sum(1 for j in list(self._stop_orphans) if j.mode == RUNNER_MODES[mode]
                      and handoff.same_process(j.pid, j.created))
            least = 0 if self.stop_quitting else 1
            return old + (max(least, len(run.jobs)) if run is not None else self._handed_over(mode)
                          or int(mode in self._want))

        cards = runners.get("cards")
        worker = self.store_pictures._worker
        return {
            **{mode: games(mode) for mode in GAMES},
            "free": int(bool(self.free.claiming)) + int(bool(self.free.status.watching)),
            "cards": max(1, len(cards.farmer.running_appids())) if cards is not None and cards.is_alive() else 0,
            "tools": sum(1 for _stop, busy in list(self.stop_tools.values()) if busy()),
            "events": int(self.steam_events.running) + int(self.giveaways.running) + int(self.releases.running) + int(self.news.running)
                      + int(self.perfect.running) + int(self.paid.running),
            "pictures": int(worker is not None and worker.is_alive()),
            "scans": sum(map(bool, (self.free.scanning, self._cat_running, self._prof_running, self._prices_running,
                                    self.wishes.running, self.level.running, self.trophies.running, self.gone.running, self.addons.running, self.players.running, self.cloud.running, self.mods.running, self.shops.running, self.steam_check.running, self.save_guard.by_hand, self.shot_guard.by_hand, self.room.running, self.packages.running, self.market.running,
                                    self.market_history.running, self.market_watch.running, self.card_buy.reading))),
        }

    # -- rest for automatic starts ----------------------------------------------------------------------
    def _holds(self, part: str) -> bool:
        return self.stop_quitting or self.hold.blocks(part)

    def by_hand(self, part: str) -> None:
        """The user starts ``part``: automatic starts are allowed again."""
        self._stop_fresh.discard(part)
        if self.hold.by_hand(part):
            self._stop_released(scans=False)

    def stop_resume(self) -> None:
        if self.hold.release():
            self._stop_released()

    def _stop_released(self, scans: bool = True) -> None:
        self.log(self.t("stopall_resumed"))
        self._watcher.reset()               # the schedule looks again as if the program had just started
        self._schedule_first, self._next_schedule = True, 0.0
        if scans and self.games is not None:
            self._catalog_library()
        self._stop_show()

    def _stop_tick(self, now: float) -> None:
        if self.hold.over(now):
            self._stop_released()
        if self._stop_until and (now >= self._stop_until or not self._stop_left()):
            self._stop_until, self._stop_orphans = 0.0, []
            self.log(self.t("stopall_done"))
        self._stop_show()

    def _stop_left(self) -> int:
        return sum(n for part, n in self.stop_counts().items() if part in self._stop_fresh)

    def _stop_show(self) -> None:
        """Tell the window when the line under its title changes."""
        until = "" if not self.hold.active or math.isinf(self.hold.until) else time.strftime(
            "%H:%M", time.localtime(time.time() + self.hold.until - time.monotonic()))
        state = StopState(self._stop_left() if self._stop_until else 0, self.hold.active, until)
        if state != self._stop_shown:
            self._stop_shown = state
            self._emit("stop", state)

    # -- stopping -----------------------------------------------------------------------------------------
    def _stop_games(self, mode: str) -> None:
        """Games of the previous version that wait for the library count as well, see LifecycleMixin."""
        if self._baton is not None:
            self._stop_orphans += self._baton.jobs_for(RUNNER_MODES[mode])
        self._stop_mode(mode)

    def stop_all(self) -> None:
        """All chosen work ends, the program stays."""
        opts = sa.options_from(self.settings)
        parts = opts["stop_all_parts"]
        dlog_info("stop", f"stop everything: {', '.join(parts)}; now {self.stop_counts()}")
        self.log("⏹ " + self.t("stopall_btn"))
        self.stops += 1
        self.hold.begin(parts, opts, time.monotonic())
        self._resume = [m for m in self._resume if m not in parts]
        self.power.cancel()             # neither sleep nor shutdown: somebody is there
        self.boom_stop("stopped")       # whatever is ticked: this button must always end the self-destruct mode
        for mode in GAMES:
            if mode in parts:
                self._stop_games(mode)
        if "free" in parts:
            self.free.stop_claiming()
            self.free.stop_watching()
        if "cards" in parts:            # with a rest for automatic starts the watch waits anyway; without one it would begin again at once
            self.stop_cards() if self.hold.blocks("cards") else self.stop_cards_by_hand()
        if "tools" in parts:
            for stop, _busy in list(self.stop_tools.values()):
                stop()
        if "events" in parts:
            self.steam_events.stop()
            self.giveaways.stop()
            self.releases.stop()
            self.news.stop()
            self.perfect.stop()
            self.paid.stop()
        if "pictures" in parts:
            self.store_pictures.held = True
            self.store_pictures.tick()
        if "scans" in parts:
            self._stop_scans()
        self._stop_until, self._stop_fresh = time.monotonic() + STOP_SECONDS, set(parts)
        self._stop_show()

    def _stop_scans(self) -> None:
        self.free._scan_stop.set()
        self._cat_stop = self._prof_stop = self._prices_stop = True
        self._prof_again = False
        self.packages.halt()
        self.market.halt()
        self.market_history.halt()
        self.market_watch.halt()
        self.wishes.stop()
        self.level.stop()
        self.card_buy.stop_round()
        self.trophies.stop()
        self.gone.stop()
        self.addons.stop()
        self.players.stop()
        self.cloud.stop()
        self.mods.stop()
        self.shops.stop()
        self.steam_check.stop()
        self.save_guard.stop()
        self.shot_guard.stop()
        self.room.stop()

    # -- stopping and quitting -----------------------------------------------------------------------------
    def begin_quit(self, opts: dict[str, Any]) -> None:
        """Any thread: end the engine; :meth:`_stop_first` does the work on its own thread."""
        dlog_info("stop", f"stop everything and quit; now {self.stop_counts()}")
        self.stop_quitting, self.stop_wait = True, float(opts["stop_quit_wait_seconds"])
        self._stop_forget = not opts["stop_quit_resume"]
        self.request_stop()

    def _stop_first(self) -> None:
        """First thing of the shutdown: ask everybody at once, so that nobody waits for the others."""
        if not self.stop_quitting:
            return
        if self._baton is not None:
            before = autostart.resume_modes()
            for mode in GAMES:
                self._stop_games(mode)
            for mode in before:             # an interrupted run is still one to carry on with
                autostart.mark_running(mode)
        if self._stop_forget:
            for mode in GAMES:
                autostart.mark_stopped(mode)
        for run in self.runners.values():
            run.ask_stop()
        for stop, _busy in list(self.stop_tools.values()):
            stop()
        self.free.stop_claiming()
        self.free.stop_watching()
        self.steam_events.stop()
        self.giveaways.stop()
        self.releases.stop()
        self.news.stop()
        self.perfect.stop()
        self.paid.stop()
        self._stop_scans()

    def kill_left(self) -> int:
        """Whatever did not listen is ended the hard way."""
        killed = 0
        for run in list(self.runners.values()):
            for job in [j for j in list(run.jobs) if j is not None] or list(getattr(run, "card_jobs", lambda: [])()):
                killed += bool(job.running())
                job.kill()
        for old in list(self._stop_orphans):
            if handoff.same_process(old.pid, old.created):
                handoff.kill_pid(old.pid)
                killed += 1
        return killed

    # -- a change of version ---------------------------------------------------------------------------------
    def stop_note(self) -> Optional[dict[str, Any]]:
        return self.hold.note(time.monotonic())
