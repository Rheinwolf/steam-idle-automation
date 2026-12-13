"""Tkinter user interface. Start with start.bat or ``python -m steam_idle.app``."""

from __future__ import annotations

import queue
import sys
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, scrolledtext, ttk
from typing import Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "steam_idle"  # noqa: A001

from . import __version__
from .config import ROOT, STEAM_PARALLEL_LIMIT, Settings, load_done, load_settings, parse_excluded, save_done, save_settings
from .i18n import LANGUAGE_NAMES, Translator
from .library import Game, LibraryError, fetch_owned_games
from .scheduler import SKIP_DONE, SKIP_EXCLUDED, SKIP_PLAYTIME, Scheduler, select_games
from .steamworks import SteamworksError, find_dll


def format_duration(t: Translator, hours: float) -> str:
    total = int(round(hours))
    return t("duration", days=total // 24, hours=total % 24)


class App:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.settings = load_settings()
        self.t = Translator(self.settings.language)
        self.done = load_done()
        self.games: Optional[list[Game]] = None
        self.scheduler: Optional[Scheduler] = None
        self.events: "queue.Queue[tuple]" = queue.Queue()
        self.vars: dict[str, tk.Variable] = {}
        self._build()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.after(200, self._poll)

    # -- layout --------------------------------------------------------------
    def _build(self) -> None:
        t, s = self.t, self.settings
        self.root.title(f"{t('title')} v{__version__}")
        self.root.minsize(760, 560)
        form = ttk.Frame(self.root, padding=10)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)

        def row(r: int, key: str, widget: tk.Widget) -> None:
            ttk.Label(form, text=t(key)).grid(row=r, column=0, sticky="w", pady=2, padx=(0, 8))
            widget.grid(row=r, column=1, sticky="we", pady=2)

        self.vars["api_key"] = tk.StringVar(value=s.api_key)
        key_frame = ttk.Frame(form)
        self.key_entry = ttk.Entry(key_frame, textvariable=self.vars["api_key"], show="•")
        self.key_entry.pack(side="left", fill="x", expand=True)
        self.vars["show_key"] = tk.BooleanVar(value=False)
        ttk.Checkbutton(key_frame, text=t("show_key"), variable=self.vars["show_key"],
                        command=lambda: self.key_entry.config(show="" if self.vars["show_key"].get() else "•")
                        ).pack(side="left", padx=(6, 0))
        row(0, "api_key", key_frame)

        self.vars["steam_id"] = tk.StringVar(value=s.steam_id)
        row(1, "steam_id", ttk.Entry(form, textvariable=self.vars["steam_id"]))
        self.vars["hours_per_game"] = tk.StringVar(value=f"{s.hours_per_game:g}")
        row(2, "hours_per_game", ttk.Spinbox(form, from_=0.1, to=1000, increment=1, textvariable=self.vars["hours_per_game"]))
        self.vars["max_parallel"] = tk.StringVar(value=str(s.max_parallel))
        row(3, "max_parallel", ttk.Spinbox(form, from_=1, to=STEAM_PARALLEL_LIMIT, increment=1, textvariable=self.vars["max_parallel"]))
        self.vars["skip_above_hours"] = tk.StringVar(value=f"{s.skip_above_hours:g}")
        row(4, "skip_above_hours", ttk.Spinbox(form, from_=0, to=100000, increment=10, textvariable=self.vars["skip_above_hours"]))
        self.vars["excluded"] = tk.StringVar(value=", ".join(str(x) for x in s.excluded))
        row(5, "excluded", ttk.Entry(form, textvariable=self.vars["excluded"]))
        self.vars["test_appid"] = tk.StringVar(value=str(s.test_appid))
        row(6, "test_appid", ttk.Entry(form, textvariable=self.vars["test_appid"], width=12))
        self.vars["achievements"] = tk.BooleanVar(value=s.unlock_achievements)
        ttk.Checkbutton(form, text=t("achievements"), variable=self.vars["achievements"]).grid(row=7, column=1, sticky="w", pady=2)
        names = list(LANGUAGE_NAMES.values())
        self.vars["language"] = tk.StringVar(value=LANGUAGE_NAMES[self.t.language])
        row(8, "language", ttk.Combobox(form, values=names, textvariable=self.vars["language"], state="readonly", width=12))

        buttons = ttk.Frame(self.root, padding=(10, 0))
        buttons.pack(fill="x")
        self.btn = {}
        for key, command in (("test", self.on_test), ("show", self.on_show), ("start", self.on_start),
                             ("stop", self.on_stop), ("reset", self.on_reset)):
            self.btn[key] = ttk.Button(buttons, text=t(key), command=command)
            self.btn[key].pack(side="left", padx=(0, 6), pady=6)
        self.btn["stop"].state(["disabled"])

        self.log_box = scrolledtext.ScrolledText(self.root, height=16, state="disabled", wrap="word")
        self.log_box.pack(fill="both", expand=True, padx=10)
        self.status = tk.StringVar(value=t("idle"))
        ttk.Label(self.root, textvariable=self.status, anchor="w", padding=(10, 4)).pack(fill="x")

    # -- helpers -------------------------------------------------------------
    def log(self, message: str) -> None:
        """Thread-safe: worker threads put messages on the queue."""
        self.events.put(("log", message))

    def _append(self, message: str) -> None:
        try:  # keep a copy on disk so nothing is lost when the window closes
            with open(ROOT / "steam_idle.log", "a", encoding="utf-8") as fh:
                fh.write(time.strftime("%Y-%m-%d %H:%M:%S ") + message + "\n")
        except OSError:
            pass
        self.log_box.config(state="normal")
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def _poll(self) -> None:
        try:
            while True:
                kind, *data = self.events.get_nowait()
                if kind == "log":
                    self._append(data[0])
                elif kind == "status":
                    running, done, total = data
                    self.status.set(self.t("status", running=running, done=done, total=total))
                elif kind == "call":
                    data[0]()
        except queue.Empty:
            pass
        if self.scheduler is not None and not self.scheduler.is_alive() and not self.scheduler.jobs:
            finished_all = not self.scheduler._stop.is_set()
            self.scheduler = None
            self._set_running(False)
            self._append(self.t("finished") if finished_all else self.t("stopped"))
        self.root.after(200, self._poll)

    def _read_form(self) -> Optional[Settings]:
        s = self.settings
        problems = []

        def number(key, cast):
            try:
                return cast(str(self.vars[key].get()).replace(",", "."))
            except ValueError:
                problems.append(key)
                return getattr(s, key)

        s.api_key = self.vars["api_key"].get().strip()
        s.steam_id = self.vars["steam_id"].get().strip()
        s.hours_per_game = number("hours_per_game", float)
        s.max_parallel = number("max_parallel", int)
        s.skip_above_hours = number("skip_above_hours", float)
        s.test_appid = number("test_appid", int)
        s.excluded = parse_excluded(self.vars["excluded"].get())
        s.unlock_achievements = bool(self.vars["achievements"].get())
        chosen = self.vars["language"].get()
        s.language = next((code for code, name in LANGUAGE_NAMES.items() if name == chosen), "")
        problems += s.validate()
        save_settings(s)
        if problems:
            messagebox.showwarning(self.t("title"), self.t("invalid", fields=", ".join(self.t(p) for p in dict.fromkeys(problems))))
            return None
        return s

    def _dll(self) -> Optional[str]:
        try:
            return str(find_dll())
        except SteamworksError:
            messagebox.showerror(self.t("title"), self.t("dll_missing"))
            return None

    def _set_running(self, running: bool) -> None:
        for key in ("test", "start", "reset"):
            self.btn[key].state(["disabled"] if running else ["!disabled"])
        self.btn["stop"].state(["!disabled"] if running else ["disabled"])

    def _load_library(self, then) -> None:
        """Fetch the library in a background thread, then call ``then(games)`` in the UI thread."""
        if self.games is not None:
            then(self.games)
            return
        self._append(self.t("loading"))
        settings = self.settings

        def work():
            try:
                games = fetch_owned_games(settings.api_key, settings.steam_id)
            except LibraryError as exc:
                self.events.put(("call", lambda: messagebox.showerror(self.t("title"), str(exc))))
                return
            self.games = games
            self.log(self.t("loaded", count=len(games)))
            self.events.put(("call", lambda: then(games)))

        threading.Thread(target=work, daemon=True).start()

    # -- buttons -------------------------------------------------------------
    def on_show(self) -> None:
        if self._read_form() is None:
            return
        self._load_library(self._show_list)

    def _show_list(self, games: list[Game]) -> None:
        sel = select_games(games, self.done, self.settings)
        win = tk.Toplevel(self.root)
        win.title(self.t("list_title"))
        win.geometry("640x480")
        summary = self.t("list_summary", todo=len(sel.todo),
                         duration=format_duration(self.t, sel.estimated_hours(self.settings)),
                         done=len(sel.skipped[SKIP_DONE]), excluded=len(sel.skipped[SKIP_EXCLUDED]),
                         playtime=len(sel.skipped[SKIP_PLAYTIME]))
        ttk.Label(win, text=summary, padding=8, justify="left").pack(fill="x")
        tree = ttk.Treeview(win, columns=("appid", "name", "hours"), show="headings")
        for col, width in (("appid", 90), ("name", 400), ("hours", 90)):
            tree.heading(col, text={"appid": "AppID", "name": "Name", "hours": "h"}[col])
            tree.column(col, width=width, anchor="w")
        for game in sel.todo:
            tree.insert("", "end", values=(game.appid, game.name, f"{game.playtime_hours:.1f}"))
        tree.pack(fill="both", expand=True, padx=8, pady=(0, 8))

    def on_start(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        if self.settings.unlock_achievements and not messagebox.askyesno(self.t("title"), self.t("confirm_achievements")):
            return
        self._load_library(lambda games: self._start_run(games, dll))

    def _start_run(self, games: list[Game], dll: str) -> None:
        sel = select_games(games, self.done, self.settings)
        if not sel.todo:
            self._append(self.t("nothing"))
            return
        self._append(self.t("started", todo=len(sel.todo), parallel=self.settings.max_parallel,
                            hours=f"{self.settings.hours_per_game:g}"))
        self._run(Scheduler(sel.todo, self.settings, self.done, log=self.log,
                            on_change=lambda r, d, n: self.events.put(("status", r, d, n)), dll=dll))

    def on_test(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if self._read_form() is None and self.settings.test_appid <= 0:
            return
        dll = self._dll()
        if dll is None:
            return
        appid = self.settings.test_appid
        name = next((g.name for g in self.games or [] if g.appid == appid), f"App {appid}")
        self._append(self.t("test_started", appid=appid))
        self._run(Scheduler([Game(appid, name)], self.settings, self.done, log=self.log,
                            on_change=lambda r, d, n: self.events.put(("status", r, d, n)),
                            dll=dll, seconds=120, remember=False))

    def _run(self, scheduler: Scheduler) -> None:
        self.scheduler = scheduler
        self._set_running(True)
        scheduler.start()

    def on_stop(self) -> None:
        if self.scheduler is None:
            return
        self._append(self.t("stopping"))
        self.btn["stop"].state(["disabled"])
        scheduler = self.scheduler
        threading.Thread(target=scheduler.stop, daemon=True).start()

    def on_reset(self) -> None:
        if messagebox.askyesno(self.t("title"), self.t("confirm_reset")):
            self.done.clear()
            save_done(self.done)
            self._append(self.t("reset_done"))

    def on_close(self) -> None:
        if self.scheduler is not None:
            if not messagebox.askyesno(self.t("title"), self.t("confirm_quit")):
                return
            self.status.set(self.t("stopping"))
            self.root.update_idletasks()
            self.scheduler.stop()
        try:
            self._read_form_silently()
        finally:
            self.root.destroy()

    def _read_form_silently(self) -> None:
        """Save what is in the form without nagging about invalid fields."""
        s = self.settings
        s.api_key = self.vars["api_key"].get().strip()
        s.steam_id = self.vars["steam_id"].get().strip()
        s.excluded = parse_excluded(self.vars["excluded"].get())
        s.unlock_achievements = bool(self.vars["achievements"].get())
        save_settings(s)


def main() -> None:
    root = tk.Tk()
    try:
        ttk.Style(root).theme_use("vista" if sys.platform == "win32" else "clam")
    except tk.TclError:
        pass
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
