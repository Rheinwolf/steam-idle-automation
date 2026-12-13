"""Tkinter user interface. Start with start.bat or ``python -m steam_idle.app``."""

from __future__ import annotations

import os
import queue
import subprocess
import sys
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, font as tkfont
from tkinter import messagebox, scrolledtext, ttk
from typing import Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "steam_idle"  # noqa: A001

from . import __version__, config as cfg
from .cleanup import cleanup_steam_leftovers, restart_steam
from .config import (ROOT, STEAM_PARALLEL_LIMIT, STORAGE_APPDATA, STORAGE_CUSTOM, STORAGE_DOCUMENTS,
                     STORAGE_LOCAL, STORAGE_MODES, Settings, load_done, load_settings, parse_excluded,
                     save_done, save_settings)
from .i18n import LANGUAGE_NAMES, Translator
from .library import (Game, LibraryError, apply_achievement_progress, fetch_achievement_progress,
                      fetch_library, find_steam_folder)
from .progress import (ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS, ROW_OPEN,
                       ROW_RUNNING, ROW_WAITING, build_achievement_view, build_view)
from .scheduler import (MODE_ACHIEVEMENTS, SKIP_DONE, SKIP_EXCLUDED, SKIP_NO_STATS, SKIP_PLAYTIME, Scheduler, Snapshot,
                        run_seconds, select_achievement_games, select_games)
from .steamworks import SteamworksError, find_dll

# Colours inspired by the Steam client
BG = "#171a21"
PANEL = "#1b2838"
CARD = "#22344a"
FIELD = "#32465e"
ACCENT = "#66c0f4"
GREEN = "#a4d007"
RED = "#d9534f"
TEXT = "#e3eaf0"
MUTED = "#8f98a0"

REFRESH_MS = 1000


def format_duration(t: Translator, hours: float) -> str:
    total = int(round(hours))
    return t("duration", days=total // 24, hours=total % 24)


def format_clock(seconds: float) -> str:
    """11:42:05 – used for the time of a single game."""
    seconds = int(round(max(0.0, seconds)))
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


def format_long(t: Translator, seconds: float) -> str:
    """'1 d 4 h' or '4 h 12 min' – used for the whole queue."""
    minutes = int(round(max(0.0, seconds) / 60))
    days, rest = divmod(minutes, 24 * 60)
    hours, minutes = divmod(rest, 60)
    if days:
        return t("duration", days=days, hours=hours)
    return t("duration_short", hours=hours, minutes=minutes)


def progress_bar(fraction: float, width: int = 12) -> str:
    """A text progress bar for table cells, e.g. ``███████░░░░░  58 %``."""
    fraction = min(1.0, max(0.0, fraction))
    full = int(round(fraction * width))
    return "█" * full + "░" * (width - full) + f"  {int(fraction * 100):3d} %"


def apply_theme(root: tk.Tk) -> ttk.Style:
    style = ttk.Style(root)
    try:
        style.theme_use("clam")  # the only built-in theme that accepts custom colours everywhere
    except tk.TclError:
        pass
    root.configure(bg=BG)
    base = ("Segoe UI", 10) if sys.platform == "win32" else ("DejaVu Sans", 10)
    family = base[0]
    for name in ("TkDefaultFont", "TkTextFont", "TkHeadingFont", "TkMenuFont"):
        try:  # change the named fonts instead of the option database, which would override ttk styles
            tkfont.nametofont(name).configure(family=family, size=base[1])
        except tk.TclError:
            pass
    root.option_add("*TCombobox*Listbox.background", FIELD)
    root.option_add("*TCombobox*Listbox.foreground", TEXT)
    style.configure(".", background=PANEL, foreground=TEXT, fieldbackground=FIELD, bordercolor=CARD,
                    lightcolor=PANEL, darkcolor=PANEL, troughcolor=BG, focuscolor=ACCENT, font=base)
    style.configure("Root.TFrame", background=BG)
    style.configure("TFrame", background=PANEL)
    style.configure("Card.TFrame", background=CARD)
    style.configure("TLabel", background=PANEL, foreground=TEXT)
    style.configure("Muted.TLabel", background=PANEL, foreground=MUTED)
    style.configure("Hint.TLabel", background=PANEL, foreground=ACCENT)
    style.configure("Header.TLabel", background=BG, foreground=TEXT, font=(family, 16, "bold"))
    style.configure("HeaderMuted.TLabel", background=BG, foreground=MUTED)
    style.configure("Section.TLabel", background=PANEL, foreground=TEXT, font=(family, 11, "bold"))
    style.configure("CardTitle.TLabel", background=CARD, foreground=MUTED, font=(family, 9))
    style.configure("CardValue.TLabel", background=CARD, foreground=TEXT, font=(family, 18, "bold"))
    style.configure("Pill.TLabel", background=CARD, foreground=TEXT, padding=(12, 4), font=(family, 10, "bold"))
    style.configure("PillRun.TLabel", background=GREEN, foreground=BG, padding=(12, 4), font=(family, 10, "bold"))
    style.configure("Status.TLabel", background=BG, foreground=MUTED, padding=(12, 4))
    style.configure("TLabelframe", background=PANEL, bordercolor=CARD)
    style.configure("TLabelframe.Label", background=PANEL, foreground=ACCENT, font=(family, 10, "bold"))
    style.configure("TCheckbutton", background=PANEL, foreground=TEXT)
    style.map("TCheckbutton", background=[("active", PANEL)], indicatorcolor=[("selected", ACCENT), ("!selected", FIELD)])
    style.configure("TEntry", fieldbackground=FIELD, foreground=TEXT, insertcolor=TEXT, bordercolor=CARD)
    style.configure("TSpinbox", fieldbackground=FIELD, foreground=TEXT, insertcolor=TEXT, arrowcolor=TEXT,
                    background=CARD, bordercolor=CARD)
    style.configure("TCombobox", fieldbackground=FIELD, foreground=TEXT, arrowcolor=TEXT, background=CARD)
    style.map("TCombobox", fieldbackground=[("readonly", FIELD)], foreground=[("readonly", TEXT)])
    style.configure("TButton", background=CARD, foreground=TEXT, padding=(14, 7), borderwidth=0)
    style.map("TButton", background=[("disabled", PANEL), ("pressed", FIELD), ("active", FIELD)],
              foreground=[("disabled", MUTED)])
    style.configure("Accent.TButton", background=ACCENT, foreground=BG, font=(family, 10, "bold"))
    style.map("Accent.TButton", background=[("disabled", PANEL), ("pressed", "#4aa3d6"), ("active", "#8ed0f8")],
              foreground=[("disabled", MUTED)])
    style.configure("Danger.TButton", background=RED, foreground="white", font=(family, 10, "bold"))
    style.map("Danger.TButton", background=[("disabled", PANEL), ("pressed", "#b33f3b"), ("active", "#e46f6b")],
              foreground=[("disabled", MUTED)])
    style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=(10, 6, 10, 0))
    style.configure("TNotebook.Tab", background=BG, foreground=MUTED, padding=(16, 7), borderwidth=0)
    style.map("TNotebook.Tab", background=[("selected", PANEL)], foreground=[("selected", TEXT)])
    style.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT, rowheight=26, borderwidth=0)
    style.map("Treeview", background=[("selected", FIELD)], foreground=[("selected", TEXT)])
    style.configure("Treeview.Heading", background=PANEL, foreground=MUTED, relief="flat", font=(family, 9, "bold"))
    style.map("Treeview.Heading", background=[("active", PANEL)])
    style.configure("Green.Horizontal.TProgressbar", background=GREEN, troughcolor=CARD, bordercolor=CARD,
                    lightcolor=GREEN, darkcolor=GREEN, thickness=14)
    style.configure("Vertical.TScrollbar", background=CARD, troughcolor=PANEL, arrowcolor=MUTED, bordercolor=PANEL)
    return style


class App:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        migrated = cfg.ensure_data_dir()
        self.storage_mode, self.custom_data_dir = cfg.load_storage_choice()
        self.settings = load_settings()
        self.t = Translator(self.settings.language)
        self.done = load_done()
        self.ach_done = load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        self.games: Optional[list[Game]] = None
        self.scheduler: Optional[Scheduler] = None
        self.last_snapshot: Optional[Snapshot] = None
        self.session_seconds: dict[int, float] = {}  # idled in this window since the library was loaded
        self.session_unlocked: dict[int, int] = {}   # achievements unlocked in this window since load
        self.session_ach_totals: dict[int, int] = {}
        self.view_mode = "playtime"  # "playtime" | "achievements"
        self.loading = False
        self.ach_loading = False
        self._library_gen = 0
        self.events: "queue.Queue[tuple]" = queue.Queue()
        self.vars: dict[str, tk.Variable] = {}
        self._build()
        if migrated:
            self._append(self.t("storage_migrated", path=str(cfg.DATA_DIR), files=", ".join(migrated)))
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        if not self.settings.validate():
            self._load_library(lambda games: None)  # works both with API key and in local Steam mode
        else:
            self.tabs.select(self.settings_tab)
        self.root.after(200, self._poll)
        self.root.after(REFRESH_MS, self._tick)

    # -- layout --------------------------------------------------------------
    def _build(self) -> None:
        t = self.t
        self.root.title(f"{t('title')} v{__version__}")
        self.root.geometry("1040x750")
        self.root.minsize(960, 620)

        header = ttk.Frame(self.root, style="Root.TFrame", padding=(16, 12, 16, 4))
        header.pack(fill="x")
        ttk.Label(header, text="🎮  " + t("title"), style="Header.TLabel").pack(side="left")
        ttk.Label(header, text=f"  v{__version__}", style="HeaderMuted.TLabel").pack(side="left", pady=(6, 0))
        self.pill = ttk.Label(header, text=t("pill_idle"), style="Pill.TLabel")
        self.pill.pack(side="right")

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True)
        self.dashboard_tab = ttk.Frame(self.tabs, padding=14)
        self.settings_tab = ttk.Frame(self.tabs, padding=14)
        self.log_tab = ttk.Frame(self.tabs, padding=14)
        self.tabs.add(self.dashboard_tab, text=t("tab_dashboard"))
        self.tabs.add(self.settings_tab, text=t("tab_settings"))
        self.tabs.add(self.log_tab, text=t("tab_log"))
        self._build_dashboard(self.dashboard_tab)
        self._build_settings(self.settings_tab)
        self._build_log(self.log_tab)

        self.status = tk.StringVar(value=t("idle"))
        ttk.Label(self.root, textvariable=self.status, style="Status.TLabel", anchor="w").pack(fill="x")

    def _build_dashboard(self, tab: ttk.Frame) -> None:
        t = self.t
        buttons = ttk.Frame(tab)
        buttons.pack(fill="x")
        self.btn: dict[str, ttk.Button] = {}
        for key, command, style in (("start", self.on_start, "Accent.TButton"), ("stop", self.on_stop, "Danger.TButton"),
                                    ("show", self.on_show, "TButton"), ("test", self.on_test, "TButton")):
            self.btn[key] = ttk.Button(buttons, text=t(key), command=command, style=style)
            self.btn[key].pack(side="left", padx=(0, 8))
        self.btn["stop"].state(["disabled"])
        view_toggle = ttk.Frame(buttons)
        view_toggle.pack(side="right")
        self.btn_view: dict[str, ttk.Button] = {}
        for mode, key in (("playtime", "view_playtime"), ("achievements", "view_achievements")):
            b = ttk.Button(view_toggle, text=t(key), command=lambda m=mode: self._set_view_mode(m),
                           style="Accent.TButton" if mode == self.view_mode else "TButton")
            b.pack(side="left", padx=(6, 0))
            self.btn_view[mode] = b
        self.start_hint_var = tk.StringVar(value="💡 " + t("start_hint"))
        ttk.Label(tab, textvariable=self.start_hint_var, style="Hint.TLabel").pack(fill="x", pady=(8, 10))

        cards = ttk.Frame(tab)
        cards.pack(fill="x")
        self.card_vars: dict[str, tk.StringVar] = {}
        self.card_done_title = tk.StringVar(value=t("card_done").upper())
        for i, key in enumerate(("card_running", "card_queue", "card_done", "card_remaining")):
            cards.columnconfigure(i, weight=1, uniform="cards")
            card = ttk.Frame(cards, style="Card.TFrame", padding=(14, 10))
            card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 8, 0))
            if key == "card_done":
                ttk.Label(card, textvariable=self.card_done_title, style="CardTitle.TLabel").pack(anchor="w")
            else:
                ttk.Label(card, text=t(key).upper(), style="CardTitle.TLabel").pack(anchor="w")
            self.card_vars[key] = tk.StringVar(value="–")
            ttk.Label(card, textvariable=self.card_vars[key], style="CardValue.TLabel").pack(anchor="w")

        overall = ttk.Frame(tab)
        overall.pack(fill="x", pady=(14, 6))
        self.overall_title = tk.StringVar(value=t("overall"))
        ttk.Label(overall, textvariable=self.overall_title, style="Section.TLabel").pack(side="left")
        self.overall_text = tk.StringVar(value="0 %")
        ttk.Label(overall, textvariable=self.overall_text, style="Muted.TLabel").pack(side="right")
        self.overall_bar = ttk.Progressbar(tab, style="Green.Horizontal.TProgressbar", maximum=1000)
        self.overall_bar.pack(fill="x")

        # filters: what belongs to the run (saved in the settings)
        filters = ttk.Frame(tab)
        filters.pack(fill="x", pady=(14, 6))
        ttk.Label(filters, text=t("library"), style="Section.TLabel").pack(side="left")
        ttk.Label(filters, text="   " + t("filter_label"), style="Muted.TLabel").pack(side="left")
        for key in ("include_games", "include_free", "include_apps", "include_extra"):
            self.vars[key] = tk.BooleanVar(value=getattr(self.settings, key))
            ttk.Checkbutton(filters, text=t(key), variable=self.vars[key], command=self._filters_changed
                            ).pack(side="left", padx=(8, 0))
        self.vars["name_filter"] = tk.StringVar(value=self.settings.name_filter)
        search = ttk.Entry(filters, textvariable=self.vars["name_filter"], width=18)
        search.pack(side="right")
        ttk.Label(filters, text="🔍", style="Muted.TLabel").pack(side="right", padx=(0, 4))
        self.vars["name_filter"].trace_add("write", lambda *_: self._filters_changed())
        self.btn["reload"] = ttk.Button(filters, text=t("reload"), command=self.on_reload)
        self.btn["reload"].pack(side="right", padx=(0, 10))

        columns = ("name", "kind", "played", "progress", "state")
        table_frame = ttk.Frame(tab)
        table_frame.pack(fill="both", expand=True)
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=10, selectmode="none")
        for col, width, anchor in (("name", 320, "w"), ("kind", 110, "w"), ("played", 110, "e"),
                                   ("progress", 200, "w"), ("state", 150, "w")):
            self.table.heading(col, text=t("col_" + col), anchor=anchor)
            self.table.column(col, width=width, anchor=anchor, stretch=(col == "name"))
        self.table.tag_configure("muted", foreground=MUTED)
        self.table.tag_configure("running", foreground=GREEN)
        self.table.tag_configure("done", foreground=ACCENT)
        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        ttk.Label(tab, text=t("steam_installed_hint"), style="Muted.TLabel",
                  wraplength=960, justify="left").pack(fill="x", pady=(8, 0))
        self._rows_cache: dict[str, tuple] = {}
        self._order_cache: list[str] = []
        self._render(None)

    def _build_settings(self, tab: ttk.Frame) -> None:
        t, s = self.t, self.settings
        # Scrollable container so Save/Reset stay reachable even on small screens or high Windows DPI
        canvas = tk.Canvas(tab, bg=PANEL, highlightthickness=0, bd=0)
        vscroll = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        inner = ttk.Frame(canvas)
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=vscroll.set)
        inner.bind("<Configure>", lambda *_: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(win_id, width=e.width))
        canvas.pack(side="left", fill="both", expand=True)
        vscroll.pack(side="right", fill="y")

        def _on_wheel(event):
            if self.tabs.select() == str(tab):
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _on_wheel, add="+")
        inner.columnconfigure(0, weight=1)
        self._settings_inner = inner

        def group(row: int, key: str) -> ttk.Labelframe:
            frame = ttk.Labelframe(inner, text=t(key), padding=(10, 6))
            frame.grid(row=row, column=0, sticky="we", pady=(0, 7))
            frame.columnconfigure(1, weight=1)
            return frame

        def field(frame: ttk.Labelframe, r: int, key: str, widget: tk.Widget, hint: str = "") -> None:
            ttk.Label(frame, text=t(key)).grid(row=r, column=0, sticky="w", pady=2, padx=(0, 12))
            widget.grid(row=r, column=1, sticky="we", pady=2)
            if hint:
                ttk.Label(frame, text=hint, style="Muted.TLabel").grid(row=r, column=2, sticky="w", padx=(10, 0))

        account = group(0, "group_account")
        self.vars["api_key"] = tk.StringVar(value=s.api_key)
        key_frame = ttk.Frame(account)
        self.key_entry = ttk.Entry(key_frame, textvariable=self.vars["api_key"], show="•")
        self.key_entry.pack(side="left", fill="x", expand=True)
        self.vars["show_key"] = tk.BooleanVar(value=False)
        ttk.Checkbutton(key_frame, text=t("show_key"), variable=self.vars["show_key"],
                        command=lambda: self.key_entry.config(show="" if self.vars["show_key"].get() else "•")
                        ).pack(side="left", padx=(8, 0))
        field(account, 0, "api_key", key_frame, t("hint_api_key"))
        self.vars["steam_id"] = tk.StringVar(value=s.steam_id)
        field(account, 1, "steam_id", ttk.Entry(account, textvariable=self.vars["steam_id"]), t("hint_steam_id"))
        mode_row = ttk.Frame(account)
        self.vars["api_mode_status"] = tk.StringVar(value="")
        ttk.Label(mode_row, textvariable=self.vars["api_mode_status"], style="Hint.TLabel").pack(side="left")
        ttk.Button(mode_row, text=t("compare_modes_btn"), command=self.on_compare_modes).pack(side="right", padx=(10, 0))
        ttk.Label(account, text=t("api_mode_label")).grid(row=2, column=0, sticky="w", pady=(4, 2), padx=(0, 12))
        mode_row.grid(row=2, column=1, columnspan=2, sticky="we", pady=(4, 2))
        self.vars["api_key"].trace_add("write", lambda *_: self._update_api_mode_status())
        self._update_api_mode_status()

        run = group(1, "group_run")
        self.vars["hours_per_game"] = tk.StringVar(value=f"{s.hours_per_game:g}")
        field(run, 0, "hours_per_game", ttk.Spinbox(run, from_=0.1, to=1000, increment=1, width=8,
                                                     textvariable=self.vars["hours_per_game"]), t("hint_hours_per_game"))
        self.vars["max_parallel"] = tk.StringVar(value=str(s.max_parallel))
        field(run, 1, "max_parallel", ttk.Spinbox(run, from_=1, to=STEAM_PARALLEL_LIMIT, increment=1, width=8,
                                                   textvariable=self.vars["max_parallel"]))
        self.vars["skip_above_hours"] = tk.StringVar(value=f"{s.skip_above_hours:g}")
        field(run, 2, "skip_above_hours", ttk.Spinbox(run, from_=0, to=100000, increment=1, width=8,
                                                       textvariable=self.vars["skip_above_hours"]), t("hint_target"))
        self.vars["excluded"] = tk.StringVar(value=", ".join(str(x) for x in s.excluded))
        field(run, 3, "excluded", ttk.Entry(run, textvariable=self.vars["excluded"]), t("hint_excluded"))

        source = group(2, "group_library")
        self.vars["extra_appids"] = tk.StringVar(value=", ".join(str(x) for x in s.extra_appids))
        field(source, 0, "extra_appids", ttk.Entry(source, textvariable=self.vars["extra_appids"]), t("hint_extra_appids"))
        self.vars["steam_path"] = tk.StringVar(value=s.steam_path)
        field(source, 1, "steam_path", ttk.Entry(source, textvariable=self.vars["steam_path"]), t("hint_steam_path"))

        self._storage_labels = {mode: t("storage_" + mode) for mode in STORAGE_MODES}
        storage_row = ttk.Frame(source)
        self.vars["storage_mode"] = tk.StringVar(value=self._storage_labels.get(self.storage_mode, self._storage_labels[STORAGE_DOCUMENTS]))
        storage_combo = ttk.Combobox(storage_row, values=list(self._storage_labels.values()), width=28,
                                     textvariable=self.vars["storage_mode"], state="readonly")
        storage_combo.pack(side="left")
        storage_combo.bind("<<ComboboxSelected>>", lambda *_: self._update_storage_preview())
        self.btn_browse = ttk.Button(storage_row, text=t("storage_browse"), command=self.on_browse_data_dir)
        self.btn_browse.pack(side="left", padx=(6, 0))
        ttk.Button(storage_row, text=t("storage_open"), command=self.on_open_data_dir).pack(side="left", padx=(6, 0))
        self.vars["storage_preview"] = tk.StringVar(value=str(cfg.DATA_DIR))
        field(source, 2, "storage_mode", storage_row)
        ttk.Label(source, textvariable=self.vars["storage_preview"], style="Muted.TLabel"
                  ).grid(row=3, column=1, columnspan=2, sticky="w", pady=(0, 2))
        self._update_storage_preview()

        extras = group(3, "group_extras")
        self.vars["achievements"] = tk.BooleanVar(value=s.unlock_achievements)
        ttk.Checkbutton(extras, text=t("achievements"), variable=self.vars["achievements"]
                        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=3)
        pacing_row = ttk.Frame(extras)
        ttk.Label(pacing_row, text=t("achievements_max_parallel") + ":").pack(side="left")
        self.vars["achievements_max_parallel"] = tk.StringVar(value=str(s.achievements_max_parallel))
        ttk.Spinbox(pacing_row, from_=1, to=STEAM_PARALLEL_LIMIT, increment=1, width=4,
                    textvariable=self.vars["achievements_max_parallel"]).pack(side="left", padx=(6, 12))
        ttk.Label(pacing_row, text=t("achievements_max") + ":").pack(side="left")
        self.vars["achievements_max"] = tk.StringVar(value=str(s.achievements_max))
        ttk.Spinbox(pacing_row, from_=0, to=10000, increment=1, width=5,
                    textvariable=self.vars["achievements_max"]).pack(side="left", padx=(6, 12))
        ttk.Label(pacing_row, text=t("achievements_delay_seconds") + ":").pack(side="left")
        self.vars["achievements_delay_seconds"] = tk.StringVar(value=f"{s.achievements_delay_seconds:g}")
        ttk.Spinbox(pacing_row, from_=0, to=86400, increment=5, width=5,
                    textvariable=self.vars["achievements_delay_seconds"]).pack(side="left", padx=(6, 0))
        ttk.Label(extras, text=t("achievements_pacing")).grid(row=1, column=0, sticky="w", pady=2, padx=(0, 12))
        pacing_row.grid(row=1, column=1, columnspan=2, sticky="w", pady=2)
        self.vars["pacing_preview"] = tk.StringVar(value="")
        ttk.Label(extras, textvariable=self.vars["pacing_preview"], style="Hint.TLabel"
                  ).grid(row=2, column=1, columnspan=2, sticky="w", pady=(0, 3))
        self.vars["achievements_max_parallel"].trace_add("write", lambda *_: self._update_pacing_preview())
        self.vars["achievements_max"].trace_add("write", lambda *_: self._update_pacing_preview())
        self.vars["achievements_delay_seconds"].trace_add("write", lambda *_: self._update_pacing_preview())
        self._update_pacing_preview()
        self.vars["test_appid"] = tk.StringVar(value=str(s.test_appid))
        field(extras, 3, "test_appid", ttk.Entry(extras, textvariable=self.vars["test_appid"], width=10),
              t("hint_test_appid"))
        self.vars["language"] = tk.StringVar(value=LANGUAGE_NAMES[self.t.language])
        field(extras, 4, "language", ttk.Combobox(extras, values=list(LANGUAGE_NAMES.values()), width=12,
                                                  textvariable=self.vars["language"], state="readonly"),
              t("hint_language"))
        self.vars["cleanup_steam_leftovers"] = tk.BooleanVar(value=s.cleanup_steam_leftovers)
        ttk.Checkbutton(extras, text=t("cleanup_steam_leftovers"), variable=self.vars["cleanup_steam_leftovers"]
                        ).grid(row=5, column=0, columnspan=3, sticky="w", pady=(6, 2))
        cleanup_row = ttk.Frame(extras)
        self.btn_cleanup = ttk.Button(cleanup_row, text=t("cleanup_now_btn"), command=self.on_cleanup_steam)
        self.btn_cleanup.pack(side="left")
        self.btn_restart_steam = ttk.Button(cleanup_row, text=t("restart_steam_btn"), command=self.on_restart_steam)
        self.btn_restart_steam.pack(side="left", padx=(8, 0))
        cleanup_row.grid(row=6, column=0, columnspan=3, sticky="w", pady=(2, 4))
        ttk.Label(extras, text=t("steam_installed_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=7, column=0, columnspan=3, sticky="w", pady=(0, 2))

        actions = ttk.Frame(inner)
        actions.grid(row=4, column=0, sticky="w", pady=(2, 4))
        ttk.Button(actions, text=t("save_button"), style="Accent.TButton", command=self.on_save).pack(side="left")
        self.btn_reset = ttk.Button(actions, text=t("reset"), command=self.on_reset)
        self.btn_reset.pack(side="left", padx=(8, 0))

    def _build_log(self, tab: ttk.Frame) -> None:
        self.log_box = scrolledtext.ScrolledText(tab, state="disabled", wrap="word", bg=CARD, fg=TEXT,
                                                 insertbackground=TEXT, bd=0, highlightthickness=0, padx=8, pady=6)
        self.log_box.pack(fill="both", expand=True)

    # -- live view -----------------------------------------------------------
    STATE_KEYS = {"starting": "state_starting", "achievements": "state_achievements", "running": "state_running",
                  "finished": "state_finished", "stopped": "state_stopped", "error": "state_error",
                  "saving": "state_saving"}

    ROW_KEYS = {ROW_RUNNING: "row_running", ROW_WAITING: "row_waiting", ROW_OPEN: "row_open",
                ROW_DONE: "row_done", ROW_NO_ACHIEVEMENTS: "row_no_achievements",
                ROW_EXCLUDED: "row_excluded", ROW_FILTERED: "row_filtered"}

    def _set_view_mode(self, mode: str) -> None:
        if mode not in ("playtime", "achievements"):
            return
        self.view_mode = mode
        t = self.t
        for key, button in self.btn_view.items():
            button.configure(style="Accent.TButton" if key == mode else "TButton")
        if mode == "achievements":
            self.btn["start"].configure(text=t("start_ach"))
            self.start_hint_var.set("💡 " + t("start_hint_ach"))
            self.card_done_title.set(t("card_done_ach").upper())
            self.overall_title.set(t("overall_ach"))
            self.table.heading("played", text=t("col_achievements"), anchor="e")
        else:
            self.btn["start"].configure(text=t("start"))
            self.start_hint_var.set("💡 " + t("start_hint"))
            self.card_done_title.set(t("card_done").upper())
            self.overall_title.set(t("overall"))
            self.table.heading("played", text=t("col_played"), anchor="e")
        self._render(self.last_snapshot)

    def _render(self, snap: Optional[Snapshot]) -> None:
        t = self.t
        active = self.scheduler is not None
        running = snap.running if snap and active else []
        limit = (self.scheduler.parallel_limit if active
                 else (self.settings.achievements_max_parallel if self.view_mode == "achievements"
                       else self.settings.max_parallel))
        self.card_vars["card_running"].set(f"{len(running)} / {limit}")
        self.card_vars["card_queue"].set(str(len(snap.pending)) if snap and active else "–")
        self.card_vars["card_remaining"].set(format_long(t, snap.remaining_seconds) if snap and active else "–")

        if self.games is None:
            self.card_vars["card_done"].set("–")
            self.overall_bar["value"] = 0
            self.overall_text.set(t("library_loading") if self.loading else t("library_missing"))
            self._show_rows([("_empty", (t("library_loading") if self.loading else t("library_missing"), "", "", "", ""),
                              ("muted",))])
            return

        if self.view_mode == "achievements":
            active_ach = active and (self.scheduler.mode == MODE_ACHIEVEMENTS or self.settings.unlock_achievements)
            view = build_achievement_view(
                self.games, self.settings, self.ach_done, snap if active_ach else None,
                self.session_unlocked, active_ach, self.session_ach_totals,
            )
            self.card_vars["card_done"].set(f"{view.done} / {view.counted}")
            self.overall_bar["value"] = int(view.fraction * 1000)
            if view.achievements_total > 0:
                summary = t("overall_ach_text", percent=f"{view.fraction * 100:.1f}", done=view.done,
                            total=view.counted, unlocked=view.unlocked_total,
                            ach_total=view.achievements_total, all=len(view.rows))
            else:
                summary = t("overall_text", percent=f"{view.fraction * 100:.1f}", done=view.done,
                            total=view.counted, all=len(view.rows))
            if self.ach_loading:
                summary += "  ·  " + t("ach_progress_loading")
            self.overall_text.set(summary)
            rows = []
            for row in view.rows:
                state = t(self.ROW_KEYS[row.state])
                if row.state == ROW_RUNNING and row.detail:
                    state = t(self.STATE_KEYS.get(row.detail, "state_achievements"))
                if row.state == ROW_NO_ACHIEVEMENTS:
                    metric, bar = "–", "–"
                elif row.total_achievements is not None and row.total_achievements > 0:
                    metric = f"{row.unlocked} / {row.total_achievements}"
                    bar = progress_bar(row.fraction)
                else:
                    metric = "…" if self.ach_loading else "?"
                    bar = progress_bar(row.fraction)
                tag = {ROW_RUNNING: "running", ROW_DONE: "done", ROW_NO_ACHIEVEMENTS: "muted",
                       ROW_EXCLUDED: "muted", ROW_FILTERED: "muted"}.get(row.state, "")
                rows.append((str(row.appid), (row.name, t("kind_" + row.kind), metric, bar, state),
                             (tag,) if tag else ()))
            self._show_rows(rows)
            return

        active_playtime = active and self.scheduler.mode != MODE_ACHIEVEMENTS
        view = build_view(self.games, self.settings, self.done, snap if active_playtime else None,
                          self.session_seconds, active_playtime)
        self.card_vars["card_done"].set(f"{view.done} / {view.counted}")
        self.overall_bar["value"] = int(view.fraction * 1000)
        self.overall_text.set(t("overall_text", percent=f"{view.fraction * 100:.1f}", done=view.done,
                                total=view.counted, all=len(view.rows)))
        target = self.settings.skip_above_hours
        rows = []
        for row in view.rows:
            state = t(self.ROW_KEYS[row.state])
            if row.state == ROW_RUNNING and row.detail:
                state = t(self.STATE_KEYS.get(row.detail, "state_running"))
            played = f"{row.played_hours:.1f}" + (f" / {target:g}" if target > 0 else "")
            tag = {ROW_RUNNING: "running", ROW_DONE: "done", ROW_EXCLUDED: "muted", ROW_FILTERED: "muted"}.get(row.state, "")
            rows.append((str(row.appid), (row.name, t("kind_" + row.kind), played, progress_bar(row.fraction), state),
                         (tag,) if tag else ()))
        self._show_rows(rows)

    def _show_rows(self, rows: list[tuple[str, tuple, tuple]]) -> None:
        """Update the table in place: only changed rows are touched, so thousands of titles stay smooth."""
        wanted = {iid for iid, _, _ in rows}
        for iid in list(self._rows_cache):
            if iid not in wanted:
                self.table.delete(iid)
                del self._rows_cache[iid]
        for iid, values, tags in rows:
            cached = self._rows_cache.get(iid)
            if cached is None:
                self.table.insert("", "end", iid=iid, values=values, tags=tags)
            elif cached != (values, tags):
                self.table.item(iid, values=values, tags=tags)
            self._rows_cache[iid] = (values, tags)
        order = [iid for iid, _, _ in rows]
        if order != self._order_cache:
            for index, iid in enumerate(order):
                self.table.move(iid, "", index)
            self._order_cache = order

    def _filters_changed(self) -> None:
        s = self.settings
        for key in ("include_games", "include_free", "include_apps", "include_extra"):
            setattr(s, key, bool(self.vars[key].get()))
        s.name_filter = self.vars["name_filter"].get()
        save_settings(s)
        self._render(self.last_snapshot)

    def _tick(self) -> None:
        if self.scheduler is not None:
            self.last_snapshot = self.scheduler.snapshot()
        self._render(self.last_snapshot)
        self.root.after(REFRESH_MS, self._tick)

    # -- helpers -------------------------------------------------------------
    def log(self, message: str) -> None:
        """Thread-safe: worker threads put messages on the queue."""
        self.events.put(("log", message))

    def _append(self, message: str) -> None:
        stamp = time.strftime("%H:%M:%S")
        try:  # keep a copy on disk so nothing is lost when the window closes
            cfg.LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
            with open(cfg.LOG_FILE, "a", encoding="utf-8") as fh:
                fh.write(time.strftime("%Y-%m-%d ") + stamp + " " + message + "\n")
        except OSError:
            pass
        self.log_box.config(state="normal")
        self.log_box.insert("end", f"{stamp}  {message}\n")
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
            if self.scheduler.mode == MODE_ACHIEVEMENTS:
                self._append(self.t("ach_summary", count=self.scheduler.unlocked))
            self.last_snapshot = self.scheduler.snapshot()
            for appid, seconds in self.last_snapshot.completed.items():
                self.session_seconds[appid] = self.session_seconds.get(appid, 0.0) + seconds
            for appid, count in self.last_snapshot.completed_unlocked.items():
                self.session_unlocked[appid] = self.session_unlocked.get(appid, 0) + count
            for appid, total in self.last_snapshot.known_totals.items():
                self.session_ach_totals[appid] = total
            self.scheduler = None
            self._set_running(False)
            message = self.t("finished") if finished_all else self.t("stopped")
            self._append(message)
            self._append(self.t("steam_installed_log_hint"))
            self.status.set(message)
            self._render(self.last_snapshot)
        self.root.after(200, self._poll)

    def _update_api_mode_status(self) -> None:
        key = self.vars["api_key"].get().strip()
        if not key:
            self.vars["api_mode_status"].set(self.t("api_mode_local"))
        elif len(key) == 32:
            self.vars["api_mode_status"].set(self.t("api_mode_hybrid"))
        else:
            self.vars["api_mode_status"].set(self.t("api_mode_invalid"))

    def on_compare_modes(self) -> None:
        win = tk.Toplevel(self.root)
        win.title(self.t("compare_modes_title"))
        win.geometry("680x470")
        win.configure(bg=PANEL)
        box = scrolledtext.ScrolledText(win, wrap="word", bg=CARD, fg=TEXT, bd=0,
                                        highlightthickness=0, padx=14, pady=12)
        box.insert("1.0", self.t("compare_modes_body"))
        box.config(state="disabled")
        box.pack(fill="both", expand=True, padx=12, pady=12)

    def _par_text(self, n: int) -> str:
        return self.t("par_one") if n == 1 else self.t("par_many", n=n)

    def _update_pacing_preview(self) -> None:
        try:
            par = int(str(self.vars["achievements_max_parallel"].get()).strip())
            max_cnt = int(str(self.vars["achievements_max"].get()).strip())
            delay = float(str(self.vars["achievements_delay_seconds"].get()).replace(",", ".").strip())
        except ValueError:
            self.vars["pacing_preview"].set("")
            return
        if not 1 <= par <= STEAM_PARALLEL_LIMIT or max_cnt < 0 or delay < 0:
            self.vars["pacing_preview"].set("")
            return
        par_label = self._par_text(par)
        if max_cnt == 0 and delay == 0:
            text = self.t("pacing_preview_all_instant", par=par_label)
        elif max_cnt == 0:
            text = self.t("pacing_preview_all_delay", par=par_label, sec=f"{delay:g}")
        elif delay == 0:
            text = self.t("pacing_preview_cap_instant", par=par_label, max=max_cnt)
        else:
            text = self.t("pacing_preview_cap_delay", par=par_label, max=max_cnt, sec=f"{delay:g}")
        self.vars["pacing_preview"].set(text)

    def _selected_storage_mode(self) -> str:
        chosen = self.vars["storage_mode"].get()
        return next((m for m, label in self._storage_labels.items() if label == chosen), STORAGE_DOCUMENTS)

    def _update_storage_preview(self) -> None:
        mode = self._selected_storage_mode()
        preview = cfg.resolve_data_dir(mode=mode, custom_dir=self.custom_data_dir)
        self.vars["storage_preview"].set(str(preview))

    def on_browse_data_dir(self) -> None:
        initial = self.custom_data_dir or str(cfg.DATA_DIR)
        chosen = filedialog.askdirectory(parent=self.root, initialdir=initial, title=self.t("storage_mode"))
        if chosen:
            self.custom_data_dir = chosen
            self.vars["storage_mode"].set(self._storage_labels[STORAGE_CUSTOM])
            self._update_storage_preview()

    def on_open_data_dir(self) -> None:
        target = cfg.resolve_data_dir(mode=self._selected_storage_mode(), custom_dir=self.custom_data_dir)
        target.mkdir(parents=True, exist_ok=True)
        try:
            if sys.platform == "win32":
                os.startfile(str(target))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(target)])
            else:
                subprocess.Popen(["xdg-open", str(target)])
        except OSError:
            pass

    def _apply_storage_choice(self) -> None:
        new_mode = self._selected_storage_mode()
        new_custom = self.custom_data_dir if new_mode == STORAGE_CUSTOM else ""
        if new_mode == STORAGE_CUSTOM and not new_custom:
            new_mode = STORAGE_DOCUMENTS
            self.vars["storage_mode"].set(self._storage_labels[STORAGE_DOCUMENTS])
        new_dir = cfg.resolve_data_dir(mode=new_mode, custom_dir=new_custom)
        old_dir = cfg.DATA_DIR
        changed = (new_mode != self.storage_mode or new_custom != self.custom_data_dir or new_dir != old_dir)
        if not changed:
            return
        cfg.migrate_data_files(new_dir, [old_dir], overwrite=False)
        cfg.save_storage_choice(new_mode, new_custom)
        cfg.set_data_dir(new_dir)
        self.storage_mode, self.custom_data_dir = new_mode, new_custom
        self.done = load_done()
        self.ach_done = load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        self._update_storage_preview()
        self._append(self.t("storage_changed", path=str(new_dir)))

    def _read_form(self) -> Optional[Settings]:
        s = self.settings
        problems = []

        def number(key, cast):
            try:
                return cast(str(self.vars[key].get()).replace(",", "."))
            except ValueError:
                problems.append(key)
                return getattr(s, key)

        self._apply_storage_choice()
        s.api_key = self.vars["api_key"].get().strip()
        s.steam_id = self.vars["steam_id"].get().strip()
        s.hours_per_game = number("hours_per_game", float)
        s.max_parallel = number("max_parallel", int)
        s.skip_above_hours = number("skip_above_hours", float)
        s.achievements_max_parallel = number("achievements_max_parallel", int)
        s.achievements_max = number("achievements_max", int)
        s.achievements_delay_seconds = number("achievements_delay_seconds", float)
        s.test_appid = number("test_appid", int)
        s.excluded = parse_excluded(self.vars["excluded"].get())
        s.extra_appids = parse_excluded(self.vars["extra_appids"].get())
        s.steam_path = self.vars["steam_path"].get().strip()
        s.unlock_achievements = bool(self.vars["achievements"].get())
        s.cleanup_steam_leftovers = bool(self.vars["cleanup_steam_leftovers"].get())
        chosen = self.vars["language"].get()
        s.language = next((code for code, name in LANGUAGE_NAMES.items() if name == chosen), "")
        problems += s.validate()
        save_settings(s)
        if problems:
            self.tabs.select(self.settings_tab)
            messagebox.showwarning(self.t("title"), self.t("invalid", fields=", ".join(self.t(p) for p in dict.fromkeys(problems))))
            return None
        return s

    def _dll(self) -> Optional[str]:
        try:
            return str(find_dll(steam_path=self.settings.steam_path))
        except SteamworksError:
            messagebox.showerror(self.t("title"), self.t("dll_missing"))
            return None

    def _set_running(self, running: bool) -> None:
        for button in (self.btn["test"], self.btn["start"], self.btn["reload"],
                       self.btn_reset, self.btn_cleanup, self.btn_restart_steam):
            button.state(["disabled"] if running else ["!disabled"])
        self.btn["stop"].state(["!disabled"] if running else ["disabled"])
        self.pill.configure(text=self.t("pill_running") if running else self.t("pill_idle"),
                            style="PillRun.TLabel" if running else "Pill.TLabel")

    def _load_library(self, then) -> None:
        """Fetch the library in a background thread, then call ``then(games)`` in the UI thread."""
        if self.games is not None:
            then(self.games)
            return
        if self.loading:
            return
        self.loading = True
        self._append(self.t("loading"))
        self.status.set(self.t("loading"))
        self._render(self.last_snapshot)
        settings = self.settings

        def work():
            try:
                games = fetch_library(settings.api_key, settings.steam_id, settings.steam_path,
                                      settings.extra_appids, log=self.log)
            except LibraryError as exc:
                message = str(exc)  # "exc" is deleted when the except block ends
                self.loading = False
                self.log(message)
                self.events.put(("call", lambda: messagebox.showerror(self.t("title"), message)))
                self.events.put(("call", lambda: self._render(self.last_snapshot)))
                return

            def done():
                self.loading = False
                self._library_gen += 1
                gen = self._library_gen
                self.games = games
                self.session_seconds = {}  # the new playtimes from Steam already contain it
                self.session_unlocked = {}
                self.session_ach_totals = {}
                counts = {kind: sum(1 for g in games if g.kind == kind) for kind in ("game", "free", "app", "extra")}
                self._append(self.t("loaded_detail", count=len(games), **counts))
                self.status.set(self.t("loaded", count=len(games)))
                self._render(self.last_snapshot)
                self._load_achievement_progress(games, gen)
                then(games)

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def _load_achievement_progress(self, games: list[Game], gen: int) -> None:
        """Fetch real (unlocked, total) achievement counts in the background for the overview."""
        appids = [g.appid for g in games if g.has_stats]
        if not appids:
            self.ach_loading = False
            return
        self.ach_loading = True
        api_key, steam_id, steam_path = self.settings.api_key, self.settings.steam_id, self.settings.steam_path

        def work():
            progress = fetch_achievement_progress(api_key, steam_id, appids, steam_path=steam_path, log=self.log)

            def apply():
                if gen != self._library_gen or self.games is None:
                    return
                self.ach_loading = False
                if progress:
                    self.games = apply_achievement_progress(self.games, progress)
                    done_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u >= tot)
                    open_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u < tot)
                    self._append(self.t("ach_progress_loaded", done=done_cnt, open=open_cnt,
                                        total=done_cnt + open_cnt))
                self._render(self.last_snapshot)

            self.events.put(("call", apply))

        threading.Thread(target=work, daemon=True).start()

    # -- buttons -------------------------------------------------------------
    def on_save(self) -> None:
        if self._read_form() is not None:
            self.status.set(self.t("save"))
            if self.scheduler is None:
                self.games = None  # account, extra AppIDs or Steam folder may have changed
                self._load_library(lambda games: None)

    def on_reload(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if self._read_form() is None:
            return
        self.games = None
        self._load_library(lambda games: None)

    def on_show(self) -> None:
        if self._read_form() is None:
            return
        if self.view_mode == "achievements":
            self._load_library(self._show_achievement_list)
        else:
            self._load_library(self._show_list)

    def _show_achievement_list(self, games: list[Game]) -> None:
        sel = select_achievement_games(games, self.ach_done, self.settings)
        win = tk.Toplevel(self.root)
        win.title(self.t("ach_list_title"))
        win.geometry("700x520")
        win.configure(bg=PANEL)
        summary = self.t("ach_list_summary", todo=len(sel.todo), done=len(sel.skipped[SKIP_DONE]),
                         excluded=len(sel.skipped[SKIP_EXCLUDED]), no_stats=len(sel.skipped[SKIP_NO_STATS]))
        ttk.Label(win, text=summary, padding=12, justify="left").pack(fill="x")
        frame = ttk.Frame(win)
        frame.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        tree = ttk.Treeview(frame, columns=("appid", "name", "achievements", "open"), show="headings")
        for col, width, anchor in (("appid", 80, "w"), ("name", 360, "w"), ("achievements", 120, "e"), ("open", 90, "e")):
            tree.heading(col, text=self.t("col_" + col), anchor=anchor)
            tree.column(col, width=width, anchor=anchor)
        for game in sel.todo:
            if game.achievements_total is not None and game.achievements_total > 0:
                ach_col = f"{game.achievements_unlocked} / {game.achievements_total}"
                open_col = str(max(0, game.achievements_total - game.achievements_unlocked))
            else:
                ach_col, open_col = "?", "?"
            tree.insert("", "end", values=(game.appid, game.name, ach_col, open_col))
        scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def _show_list(self, games: list[Game]) -> None:
        sel = select_games(games, self.done, self.settings)
        win = tk.Toplevel(self.root)
        win.title(self.t("list_title"))
        win.geometry("700x520")
        win.configure(bg=PANEL)
        summary = self.t("list_summary", todo=len(sel.todo),
                         duration=format_duration(self.t, sel.estimated_hours(self.settings)),
                         done=len(sel.skipped[SKIP_DONE]), excluded=len(sel.skipped[SKIP_EXCLUDED]),
                         playtime=len(sel.skipped[SKIP_PLAYTIME]))
        ttk.Label(win, text=summary, padding=12, justify="left").pack(fill="x")
        frame = ttk.Frame(win)
        frame.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        tree = ttk.Treeview(frame, columns=("appid", "name", "hours", "runs"), show="headings")
        for col, width, anchor in (("appid", 80, "w"), ("name", 360, "w"), ("hours", 110, "e"), ("runs", 110, "e")):
            tree.heading(col, text=self.t("col_" + col), anchor=anchor)
            tree.column(col, width=width, anchor=anchor)
        for game in sel.todo:  # already sorted: closest to the target first
            tree.insert("", "end", values=(game.appid, game.name, f"{game.playtime_hours:.1f}",
                                           format_clock(run_seconds(game, self.settings))))
        scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def on_start(self) -> None:
        if self.view_mode == "achievements":
            self.on_achievements()
            return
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

    def _cleanup_callback(self):
        if not self.settings.cleanup_steam_leftovers:
            return None
        steam_path = self.settings.steam_path

        def clean(appids: set[int]) -> None:
            steam = find_steam_folder(steam_path)
            if steam is None:
                return
            res = cleanup_steam_leftovers(steam, appids=appids)
            if res.total > 0:
                self.log(self.t("cleanup_auto_log", shader=res.shadercache_removed, reg=res.registry_removed))

        return clean

    def _new_scheduler(self, games: list[Game], dll: str, **extra) -> Scheduler:
        extra.setdefault("on_cleanup", self._cleanup_callback())
        return Scheduler(games, self.settings, self.done, log=self.log,
                         on_change=lambda r, d, n: self.events.put(("status", r, d, n)), dll=dll, **extra)

    def _pacing_summary(self) -> str:
        s = self.settings
        par_label = self._par_text(s.achievements_max_parallel)
        if s.achievements_max <= 0 and s.achievements_delay_seconds <= 0:
            return self.t("pacing_summary_all_instant", par=par_label)
        max_text = str(s.achievements_max) if s.achievements_max > 0 else self.t("pacing_all")
        delay_text = (self.t("pacing_every", sec=f"{s.achievements_delay_seconds:g}")
                      if s.achievements_delay_seconds > 0 else self.t("pacing_instant"))
        return self.t("pacing_summary_custom", par=par_label, max=max_text, delay=delay_text)

    def on_achievements(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        if not messagebox.askyesno(self.t("title"), self.t("confirm_ach_only", pacing=self._pacing_summary())):
            return
        self._load_library(lambda games: self._start_achievements(games, dll))

    def _start_achievements(self, games: list[Game], dll: str) -> None:
        sel = select_achievement_games(games, self.ach_done, self.settings)
        if not sel.todo:
            self._append(self.t("ach_nothing"))
            self.status.set(self.t("ach_nothing"))
            return
        self._set_view_mode("achievements")
        self._append(self.t("ach_started", todo=len(sel.todo), parallel=self.settings.achievements_max_parallel,
                            no_stats=len(sel.skipped[SKIP_NO_STATS]), done=len(sel.skipped[SKIP_DONE])))
        self._run(Scheduler(sel.todo, self.settings, self.ach_done, log=self.log,
                            on_change=lambda r, d, n: self.events.put(("status", r, d, n)), dll=dll,
                            done_file=cfg.ACHIEVEMENTS_DONE_FILE, mode=MODE_ACHIEVEMENTS,
                            on_cleanup=self._cleanup_callback()))

    def _start_run(self, games: list[Game], dll: str) -> None:
        sel = select_games(games, self.done, self.settings)
        if not sel.todo:
            self._append(self.t("nothing"))
            self.status.set(self.t("nothing"))
            return
        self._set_view_mode("playtime")
        if self.settings.skip_above_hours > 0:
            self._append(self.t("started_target", todo=len(sel.todo), parallel=self.settings.max_parallel,
                                target=f"{self.settings.skip_above_hours:g}"))
        else:
            self._append(self.t("started", todo=len(sel.todo), parallel=self.settings.max_parallel,
                                hours=f"{self.settings.hours_per_game:g}"))
        self._run(self._new_scheduler(sel.todo, dll))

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
        name = next((g.name for g in self.games or [] if g.appid == appid),
                    "Spacewar" if appid == 480 else f"App {appid}")
        self._append(self.t("test_started", appid=appid))
        self._run(self._new_scheduler([Game(appid, name)], dll, seconds=120, remember=False))

    def _run(self, scheduler: Scheduler) -> None:
        self.scheduler = scheduler
        self._set_running(True)
        self.tabs.select(self.dashboard_tab)
        scheduler.start()
        self.last_snapshot = scheduler.snapshot()
        self._render(self.last_snapshot)

    def on_stop(self) -> None:
        if self.scheduler is None:
            return
        self._append(self.t("stopping"))
        self.status.set(self.t("stopping"))
        self.btn["stop"].state(["disabled"])
        scheduler = self.scheduler
        threading.Thread(target=scheduler.stop, daemon=True).start()

    def on_cleanup_steam(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        steam = find_steam_folder(self.vars["steam_path"].get().strip())
        if steam is None:
            messagebox.showwarning(self.t("title"), self.t("steam_not_found"))
            return
        self.btn_cleanup.state(["disabled"])

        def work():
            res = cleanup_steam_leftovers(steam)

            def done():
                if self.scheduler is None:
                    self.btn_cleanup.state(["!disabled"])
                msg = (self.t("cleanup_done", shader=res.shadercache_removed, reg=res.registry_removed)
                       if res.total > 0 else self.t("cleanup_nothing"))
                self._append(msg)
                self.status.set(msg)
                messagebox.showinfo(self.t("title"), msg)

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def on_restart_steam(self) -> None:
        if self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        steam = find_steam_folder(self.vars["steam_path"].get().strip())
        if steam is None:
            messagebox.showwarning(self.t("title"), self.t("steam_not_found"))
            return
        if not messagebox.askyesno(self.t("title"), self.t("confirm_restart_steam")):
            return
        self.btn_restart_steam.state(["disabled"])
        self._append(self.t("restarting_steam"))
        self.status.set(self.t("restarting_steam"))

        def work():
            ok, code = restart_steam(steam)

            def done():
                if self.scheduler is None:
                    self.btn_restart_steam.state(["!disabled"])
                key = {
                    "restarted": "restart_steam_ok",
                    "shutdown_timeout": "restart_steam_timeout",
                    "unsupported": "restart_steam_unsupported",
                    "steam_not_found": "steam_not_found",
                }.get(code, "restart_steam_error")
                msg = self.t(key)
                self._append(msg)
                self.status.set(msg)
                if not ok:
                    messagebox.showwarning(self.t("title"), msg)

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def on_reset(self) -> None:
        if messagebox.askyesno(self.t("title"), self.t("confirm_reset")):
            self.done.clear()
            save_done(self.done)
            self.ach_done.clear()
            save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
            self._append(self.t("reset_done"))
            self.status.set(self.t("reset_done"))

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
        s.cleanup_steam_leftovers = bool(self.vars["cleanup_steam_leftovers"].get())
        try:
            s.achievements_max_parallel = max(1, min(int(str(self.vars["achievements_max_parallel"].get()).strip()), STEAM_PARALLEL_LIMIT))
        except ValueError:
            pass
        try:
            s.achievements_max = max(0, int(str(self.vars["achievements_max"].get()).strip()))
        except ValueError:
            pass
        try:
            s.achievements_delay_seconds = max(0.0, float(str(self.vars["achievements_delay_seconds"].get()).replace(",", ".")))
        except ValueError:
            pass
        save_settings(s)


def _find_icon() -> Optional[Path]:
    bases = [Path(getattr(sys, "_MEIPASS", ROOT)), ROOT]
    for base in bases:
        candidate = base / "assets" / "icon.ico"
        if candidate.is_file():
            return candidate
    return None


def main() -> None:
    root = tk.Tk()
    icon = _find_icon()
    if icon is not None and sys.platform == "win32":
        try:
            root.iconbitmap(default=str(icon))
        except tk.TclError:
            pass
    apply_theme(root)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
