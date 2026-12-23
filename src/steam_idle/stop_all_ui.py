"""The two buttons "Stop everything" / "Stop everything and quit" (v4.4.0) of the classic window.

A mixin like the shared places, so ``app.py`` only builds the bar, asks :meth:`_stop_holds` before anything
starts by itself and calls :meth:`_stop_tick`. The rules live in :mod:`stop_all`.
"""
from __future__ import annotations

import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk
from typing import Callable, Optional

from . import autostart, control, handoff, stop_all as sa
from .debug_log import dlog_info, dlog_warn
from .scheduler import MODE_ACHIEVEMENTS, MODE_IDLE

POLL_MS = 200
GRACE_SECONDS = 8.0         # after the workers' own time: killing, saving, reaping
WORKERS = {"playtime": MODE_IDLE, "achievements": MODE_ACHIEVEMENTS}
CHOICES = {
    "stop_all_buttons": ("stopall_buttons", "stopall_buttons_", sa.BUTTONS),
    "stop_all_ask": ("stopall_ask_label", "stopall_when_", sa.ASKS),
    "stop_quit_ask": ("stopall_quit_ask_label", "stopall_when_", sa.ASKS),
    "stop_all_hold": ("stopall_hold", "stopall_hold_", sa.HOLDS),
}
NUMBERS = {"stop_all_hold_minutes": ("stopall_hold_time", 5), "stop_quit_wait_seconds": ("stopall_wait", 5)}
SWITCHES = {"stop_quit_resume": "stopall_quit_resume", "stop_quit_server": "stopall_quit_server"}
BASIC = ("stop_all_buttons", "stop_all_hold")
ADVANCED = ("stop_all_hold_minutes", "stop_all_ask", "stop_quit_ask", "stop_quit_wait_seconds", "stop_quit_resume",
            "stop_quit_server")


class StopAllMixin:
    # class-level defaults: light-weight test doubles never run _stop_init
    _stop_hold: Optional[sa.Hold] = None
    _stop_marks: dict = {}
    _stop_tools: dict = {}
    _stop_fresh: set = set()            # what "stopping …" is about: neither unticked parts nor new starts
    _stop_orphans: list = []
    _stop_until: float = 0.0            # "stopping …" is shown while something is left, at most until then
    _stop_quitting = False
    _stop_bar: Optional[ttk.Frame] = None
    _stop_row_at = ""
    _stop_bar_at = "gone"

    def _stop_init(self) -> None:
        self._stop_hold = sa.Hold()
        self._stop_marks = {}
        self._stop_tools = {}
        self._stop_orphans = []

    # -- the buttons at the top -------------------------------------------------------------------
    def _build_stop_buttons(self, header: ttk.Frame) -> None:
        t = self.t
        row = self._stop_row = ttk.Frame(self.root, style="Root.TFrame")
        self._stop_buttons = {
            "quit": ttk.Button(row, text="⏻ " + t("stopall_quit_btn"), style="CompactDanger.TButton",
                               command=self._stop_all_quit),
            "stop": ttk.Button(row, text="⏹ " + t("stopall_btn"), style="CompactDanger.TButton",
                               command=self._stop_all),
        }
        self._stop_header = header
        self._stop_show_buttons()
        header.bind("<Configure>", lambda _e: self.root.after_idle(self._stop_place_row), add="+")
        self._stop_bar = ttk.Frame(self.root, style="Card.TFrame", padding=(8, 2))
        self._stop_bar_text = tk.StringVar(value="")
        self._stop_bar_label = ttk.Label(self._stop_bar, textvariable=self._stop_bar_text, style="MiniCardSub.TLabel")
        self._stop_bar_label.pack(side="left")
        self._stop_bar_btn = ttk.Button(self._stop_bar, text="▶ " + t("stopall_resume"), style="Compact.TButton",
                                        command=self._stop_resume)

    def _stop_show_buttons(self) -> None:
        shown = sa.options_from(self.settings)["stop_all_buttons"]
        for name, button in getattr(self, "_stop_buttons", {}).items():
            button.pack_forget()
            if shown in ("both", name):
                button.pack(side="right", padx=(8, 0))
        if hasattr(self, "_stop_row"):
            self._stop_place_row()

    def _stop_place_row(self) -> None:
        """Beside the title; in a narrow window or a long language on a line of their own."""
        try:
            row, header = self._stop_row, self._stop_header
            if not any(b.winfo_manager() for b in self._stop_buttons.values()):
                row.pack_forget()
                self._stop_row_at = ""
                return
            need = 48 + sum(w.winfo_reqwidth() + 8 for w in header.pack_slaves() if w is not row)
            need += sum(b.winfo_reqwidth() + 8 for b in self._stop_buttons.values() if b.winfo_manager())
            at = "header" if need <= header.winfo_width() else "below"
            if at == self._stop_row_at:
                return
            self._stop_row_at = at
            row.pack_forget()
            if at == "header":
                row.pack(in_=header, side="right", padx=(0, 8))
                row.lift()
            else:
                row.pack(fill="x", padx=16, pady=(0, 6), after=header)
            self._stop_bar_refresh()
        except tk.TclError:
            pass        # the window is closing

    def _stop_bar_refresh(self) -> None:
        """One line under the title while something is still stopping or automatic starts rest."""
        bar, hold = self._stop_bar, self._stop_hold
        if bar is None or hold is None:
            return
        left = self._stop_left() if time.monotonic() < self._stop_until else 0
        if left:
            text = "⏹ " + self.t("stopall_running", n=left)
        elif hold.active:
            when = "" if hold.until == float("inf") else time.strftime(
                "%H:%M", time.localtime(time.time() + hold.until - time.monotonic()))
            text = "⏸ " + self.t("stopall_done") + " " + (self.t("stopall_held_until", time=when) if when
                                                          else self.t("stopall_held"))
        else:
            text = ""
        if self._stop_bar_text.get() != text:
            self._stop_bar_text.set(text)
        at = self._stop_row_at if text else "gone"
        if at != self._stop_bar_at:
            self._stop_bar_at = at
            bar.pack_forget()
            if at == "below":       # no room for a third line: share the one of the buttons
                self._stop_bar_label.configure(wraplength=330)
                bar.pack(in_=self._stop_row, side="left", fill="x", expand=True)
                bar.lift()
            elif text:
                self._stop_bar_label.configure(wraplength=0)
                bar.pack(fill="x", padx=16, pady=(4, 2), before=self.tabs)
        if hold.active and not left:
            if not self._stop_bar_btn.winfo_manager():
                self._stop_bar_btn.pack(side="right")
        else:
            self._stop_bar_btn.pack_forget()

    # -- what is running ----------------------------------------------------------------------------
    def _stop_counts(self) -> dict[str, int]:
        """Part -> how many things of it are still running (games count one by one)."""
        def games(sched, mode: str) -> int:
            waiting = self._takeover_count(mode)
            left = sum(1 for j in self._stop_orphans if j.mode == WORKERS[mode] and handoff.same_process(j.pid, j.created))
            return waiting + left + (max(1, len(sched.jobs)) if sched is not None else 0)

        desk, pictures = self._event_desk, getattr(self, "store_pictures", None)
        worker, packages = getattr(pictures, "_worker", None), getattr(self, "packages", None)
        farmer = getattr(self, "card_farmer", None)
        return {
            "playtime": games(self.playtime_scheduler, "playtime"),
            "achievements": games(self.ach_scheduler, "achievements"),
            "free": int(bool(self.pipeline_active)) + int(bool(self._free_watch_busy)),
            "cards": max(1, len(farmer.running_appids())) if farmer is not None else 0,
            "tools": sum(1 for _stop, running in list(self._stop_tools.values()) if running()),
            "events": int(desk is not None and bool(desk.running)),
            "pictures": int(worker is not None and worker.is_alive()),
            "scans": sum(map(bool, (self._free_scan_active, self._catalog_running, self._profile_scan_running,
                                    getattr(self, "_catalog_prices_running", False),
                                    getattr(self, "_wishlist_busy", False),
                                    packages is not None and packages.running))),
        }

    def _stop_left(self) -> int:
        try:
            return sum(n for part, n in self._stop_counts().items() if part in self._stop_fresh)
        except tk.TclError:
            return 0

    def _stop_names(self) -> str:
        names = [self.t("stopall_part_" + part) for part, n in self._stop_counts().items() if n]
        return ", ".join(names) or self.t("stopall_nothing")

    # -- rest for automatic starts, starts that were already on their way -----------------------------
    def _stop_holds(self, part: str) -> bool:
        """Nothing of ``part`` may start by itself right now."""
        return self._stop_quitting or (self._stop_hold is not None and self._stop_hold.blocks(part))

    def _stop_by_hand(self, part: str) -> None:
        """The user starts ``part``: automatic starts are allowed again."""
        self._stop_fresh = self._stop_fresh - {part}
        if self._stop_hold is not None and self._stop_hold.by_hand(part):
            self._stop_released(scans=False)

    def _stop_resume(self) -> None:
        if self._stop_hold is not None and self._stop_hold.release():
            self._stop_released()

    def _stop_released(self, scans: bool = True) -> None:
        self._append(self.t("stopall_resumed"))
        # the schedule looks again as if the program had just started
        self._schedule_watcher.reset()
        self._schedule_first = True
        self._schedule_next_check = 0.0
        if scans and not self._closing:
            self._maybe_start_catalog()
            self._start_profile_scan()
            self._maybe_start_catalog_prices()
        self._stop_bar_refresh()

    def _unless_stopped(self, part: str, fn: Callable) -> Callable:
        """``fn``, or nothing at all if ``part`` was stopped after this moment (a library that is still loading)."""
        mark = self._stop_marks.get(part, 0)

        def run(*args, **kwargs):
            if self._stop_marks.get(part, 0) != mark or self._stop_quitting:
                if part in WORKERS:
                    self._end_takeover(part)
                return None
            return fn(*args, **kwargs)
        return run

    def _stop_tick(self, now: float) -> None:
        if self._stop_hold is None:
            return
        if self._stop_hold.over(now):
            self._stop_released()
        self._stop_bar_refresh()

    # -- stopping -------------------------------------------------------------------------------------
    def _stop_worker_games(self, mode: str, wait: float) -> None:
        sched = self.playtime_scheduler if mode == "playtime" else self.ach_scheduler
        if sched is not None:
            threading.Thread(target=sched.stop, args=(wait,), daemon=True).start()
        # games of the previous version that wait for the library to be taken over
        for job in self._take_handoff(WORKERS[mode]):
            try:
                Path(handoff.safe_stop_file(job.stop_file)).write_text("stop")
                self._stop_orphans.append(job)
            except (OSError, ValueError) as exc:
                dlog_warn("stop", f"worker {job.pid}: {exc}")
        self._end_takeover(mode)

    def _stop_parts(self, parts, wait: float, *, forget: bool = True) -> None:
        """Ask every one of ``parts`` to stop. Returns at once; :meth:`_stop_counts` tells what is left.

        ``forget``: the next automatic start does not carry on with it.
        """
        self._stop_fresh = set(parts)
        for part in parts:
            self._stop_marks[part] = self._stop_marks.get(part, 0) + 1
        for mode in WORKERS:
            if mode in parts:
                self._start_wishes.pop(mode, None)      # a start that still waits for the library
                if mode == "playtime":
                    self._start_after_prices, self._start_waits_for_prices, self._pl_waiting = None, False, None
                if forget:
                    autostart.mark_stopped(mode)
                self._stop_worker_games(mode, wait)
        if "free" in parts and self.pipeline_active:
            self.pipeline_stop.set()
        if "cards" in parts and getattr(self, "card_farmer", None) is not None:
            self.card_farmer.stop()
        if "tools" in parts:
            for stop, _running in list(self._stop_tools.values()):
                stop()
        if "events" in parts and self._event_desk is not None:
            self._event_desk.stop()
        if "scans" in parts:
            self._free_scan_stop.set()
            self._catalog_stop = self._profile_scan_stop = self._catalog_prices_stop = True
            self._profile_scan_again = False
            if getattr(self, "packages", None) is not None:
                self.packages.halt()

    def _stop_all(self, ask: bool = True) -> bool:
        """„Alles stoppen“: all work ends, the window stays."""
        if self._closing or self._stop_quitting:
            return False
        opts = sa.options_from(self.settings)
        parts = opts["stop_all_parts"]
        busy = any(self._stop_counts()[p] for p in parts)
        if ask and sa.must_ask(opts["stop_all_ask"], busy) and not messagebox.askyesno(
                self.t("title"), self.t("stopall_ask", parts=self._stop_names()), parent=self.root):
            return False
        dlog_info("stop", f"stop everything: {', '.join(parts)}; now {self._stop_counts()}")
        self._stop_hold.begin(parts, opts, time.monotonic())
        self._stop_parts(parts, 15.0)
        if "pictures" in parts:
            self._spic_tick(time.monotonic() + 2.0)
        self._stop_until = time.monotonic() + 45.0
        self._append("⏹ " + self.t("stopall_btn"))
        self._stop_wait()
        self._update_controls()
        return True

    def _stop_wait(self) -> None:
        if self._closing or self._stop_quitting:
            return
        left = self._stop_left()
        if left and time.monotonic() < self._stop_until:
            self.status.set(self.t("stopall_running", n=left))
            self._stop_bar_refresh()
            self.root.after(POLL_MS, self._stop_wait)
            return
        self._stop_until = 0.0
        self._stop_orphans = []
        self.status.set(self.t("stopall_done") if not left else self.t("stopall_running", n=left))
        self._append(self.status.get())
        self._stop_bar_refresh()

    # -- stopping and quitting --------------------------------------------------------------------------
    def _stop_all_quit(self) -> None:
        """„Alles stoppen und beenden“: everything ends, is saved, and no process of ours is left."""
        if self._closing or self._stop_quitting:
            return
        opts = sa.options_from(self.settings)
        busy = any(self._stop_counts().values())
        if sa.must_ask(opts["stop_quit_ask"], busy):
            if self._in_tray:
                self._show_from_tray()
            if not messagebox.askyesno(self.t("title"), self.t("stopall_quit_ask", parts=self._stop_names()),
                                       parent=self.root):
                return
        dlog_info("stop", f"stop everything and quit; now {self._stop_counts()}")
        self._stop_quitting = True
        wait = float(opts["stop_quit_wait_seconds"])
        self._stop_parts(sa.PARTS, wait, forget=not opts["stop_quit_resume"])
        self._spic_close()
        self._login_stop.set()
        self._stop_server = opts["stop_quit_server"]
        if self._stop_server:
            threading.Thread(target=self._stop_end_server, name="stop-server", daemon=True).start()
        self._stop_deadline = time.monotonic() + wait + GRACE_SECONDS
        self._stop_dialog = None if self._in_tray else self._build_stop_dialog()
        self.status.set(self.t("stopall_quit_title"))
        self._stop_quit_wait()

    def _stop_end_server(self) -> None:
        try:
            client = control.find_running()
            if client is not None and client.kind == control.KIND_SERVER:
                client.call("quit")
                while control.find_running() is not None and time.monotonic() < self._stop_deadline:
                    time.sleep(0.5)
        except (control.NotRunning, OSError, ValueError) as exc:
            dlog_warn("stop", f"server mode: {exc}")
        finally:
            self._stop_server = False

    def _stop_quit_wait(self) -> None:
        if self._closing:
            return
        left = self._stop_left() + int(self._stop_server)
        if left and time.monotonic() < self._stop_deadline:
            if self._stop_dialog is not None:
                self._stop_dialog_text.set(self.t("stopall_running", n=left))
            self.root.after(POLL_MS, self._stop_quit_wait)
            return
        self._stop_finish()

    def _stop_finish(self) -> None:
        """Whatever did not listen is ended the hard way, then the normal way out (saves everything)."""
        if self._closing:
            return
        for sched in (self.playtime_scheduler, self.ach_scheduler):
            for job in list(sched.jobs) if sched is not None else []:
                job.kill()
        for job in self._stop_orphans:
            if handoff.same_process(job.pid, job.created):
                handoff.kill_pid(job.pid)
        self.on_close(ask=False)

    def _build_stop_dialog(self) -> tk.Toplevel:
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("stopall_quit_title"))
        win.transient(self.root)
        win.resizable(False, False)
        win.protocol("WM_DELETE_WINDOW", lambda: None)
        box = ttk.Frame(win, padding=18)
        box.pack(fill="both", expand=True)
        ttk.Label(box, text="⏻ " + t("stopall_quit_title"), style="Section.TLabel").pack(anchor="w")
        self._stop_dialog_text = tk.StringVar(value="")
        ttk.Label(box, textvariable=self._stop_dialog_text).pack(anchor="w", pady=(10, 4))
        bar = ttk.Progressbar(box, mode="indeterminate", length=420)
        bar.pack(fill="x")
        bar.start(12)
        ttk.Label(box, text=t("stopall_quit_note"), style="Muted.TLabel", wraplength=420, justify="left"
                  ).pack(anchor="w", pady=(8, 10))
        ttk.Button(box, text=t("stopall_quit_now"), command=self._stop_finish).pack(anchor="e")
        try:
            win.grab_set()
        except tk.TclError:
            pass
        return win

    # -- settings -------------------------------------------------------------------------------------------
    def _build_stop_group(self, inner: ttk.Frame) -> None:
        t = self.t
        opts = sa.options_from(self.settings)
        grp = ttk.Labelframe(inner, text="⏹ " + t("stopall_btn"), padding=(10, 6))
        self._settings_groups["stop_group"] = grp
        self._stop_labels = {key: {c: t(prefix + c) for c in values} for key, (_x, prefix, values) in CHOICES.items()}
        for key in (*BASIC, *ADVANCED):
            self.vars[key] = tk.BooleanVar() if key in SWITCHES else tk.StringVar()
        for part in sa.PARTS:
            self.vars["stop_part_" + part] = tk.BooleanVar(value=part in opts["stop_all_parts"])
        self._stop_reload()

        def row(parent: ttk.Frame, key: str) -> None:
            if key in SWITCHES:
                ttk.Checkbutton(parent, text=t(SWITCHES[key]), variable=self.vars[key]).pack(anchor="w", pady=1)
                return
            line = ttk.Frame(parent)
            line.pack(anchor="w", pady=1)
            if key in CHOICES:
                ttk.Label(line, text=t(CHOICES[key][0])).pack(side="left")
                ttk.Combobox(line, values=list(self._stop_labels[key].values()), width=46, state="readonly",
                             textvariable=self.vars[key]).pack(side="left", padx=(6, 0))
                return
            text, step = NUMBERS[key]
            low, high = sa.LIMITS[key]
            ttk.Spinbox(line, from_=low, to=high, increment=step, width=8, textvariable=self.vars[key]).pack(side="left")
            ttk.Label(line, text=t("pace_rec", label=t(text), value=sa.DEFAULTS[key])).pack(side="left", padx=(6, 0))

        ttk.Label(grp, text=t("stopall_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        for key in BASIC:
            row(grp, key)
        toggle_button = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        toggle_button.pack(anchor="w", pady=(4, 0))
        advanced = ttk.Frame(grp)
        for key in ADVANCED:
            row(advanced, key)
        ttk.Label(advanced, text=t("stopall_parts")).pack(anchor="w", pady=(6, 0))
        for part in sa.PARTS:
            ttk.Checkbutton(advanced, text=t("stopall_part_" + part), variable=self.vars["stop_part_" + part]
                            ).pack(anchor="w", padx=(14, 0))

        def toggle() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w", pady=(2, 0))
            toggle_button.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        toggle_button.configure(command=toggle)

    def _stop_reload(self) -> None:
        """Settings -> form (another account was loaded)."""
        if "stop_all_hold" not in self.vars:
            return
        opts = sa.options_from(self.settings)
        for key in (*BASIC, *ADVANCED):
            labels = self._stop_labels.get(key)
            self.vars[key].set(labels[opts[key]] if labels else opts[key] if key in SWITCHES else str(opts[key]))
        for part in sa.PARTS:
            self.vars["stop_part_" + part].set(part in opts["stop_all_parts"])

    def _stop_apply(self) -> None:
        """Form -> settings; an unreadable number keeps the saved value."""
        if "stop_all_hold" not in self.vars:
            return
        values = sa.options_from(self.settings)
        for key, labels in self._stop_labels.items():
            chosen = self.vars[key].get()
            values[key] = next((c for c, label in labels.items() if label == chosen), values[key])
        for key in NUMBERS:
            try:
                values[key] = float(str(self.vars[key].get()).strip().replace(",", "."))
            except ValueError:
                pass
        for key in SWITCHES:
            values[key] = bool(self.vars[key].get())
        values["stop_all_parts"] = [p for p in sa.PARTS if self.vars["stop_part_" + p].get()]
        for key, value in sa.normalize_options(values).items():
            setattr(self.settings, key, value)
        self._stop_show_buttons()
