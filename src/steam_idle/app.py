"""Tkinter user interface. Start with start.bat or ``python -m steam_idle.app``."""

from __future__ import annotations

import os
import queue
import subprocess
import sys
import threading
import time
import tkinter as tk
import webbrowser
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
from .freepackages import (CLAIM_AUTH_ERROR, CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_ERROR, CLAIM_OK,
                           CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_SKIPPED, DEFAULT_BATCH_SIZE,
                           DEFAULT_COOLDOWN_MINUTES, DEFAULT_COOLDOWN_PROBE_SECONDS, DEFAULT_REQUEST_DELAY,
                           SORT_MOST_ACHIEVEMENTS, STEAM_FREE_HOURLY_LIMIT, BatchClaimStats, ClaimedHistory,
                           FreeItem, FreePackagesError, FreeSearchFilter, SteamWebSession, claim_free_batch,
                           collect_store_candidates, load_claimed, parse_subid_import, preset_filter,
                           probe_cooldown_ready, save_claimed, search_free_store_page, verify_session)
from .i18n import LANGUAGE_NAMES, Translator
from .library import (Game, LibraryError, apply_achievement_progress, fetch_achievement_progress,
                      fetch_library, find_steam_folder, read_owned_package_ids, read_packageinfo)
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
    style.configure("MiniCardTitle.TLabel", background=CARD, foreground=MUTED, font=(family, 8))
    style.configure("MiniCardValue.TLabel", background=CARD, foreground=TEXT, font=(family, 13, "bold"))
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
    style.configure("Compact.TButton", background=CARD, foreground=TEXT, padding=(9, 5), borderwidth=0)
    style.map("Compact.TButton", background=[("disabled", PANEL), ("pressed", FIELD), ("active", FIELD)],
              foreground=[("disabled", MUTED)])
    style.configure("Accent.TButton", background=ACCENT, foreground=BG, font=(family, 10, "bold"))
    style.map("Accent.TButton", background=[("disabled", PANEL), ("pressed", "#4aa3d6"), ("active", "#8ed0f8")],
              foreground=[("disabled", MUTED)])
    style.configure("CompactAccent.TButton", background=ACCENT, foreground=BG, padding=(9, 5),
                    font=(family, 10, "bold"), borderwidth=0)
    style.map("CompactAccent.TButton", background=[("disabled", PANEL), ("pressed", "#4aa3d6"), ("active", "#8ed0f8")],
              foreground=[("disabled", MUTED)])
    style.configure("Danger.TButton", background=RED, foreground="white", font=(family, 10, "bold"))
    style.map("Danger.TButton", background=[("disabled", PANEL), ("pressed", "#b33f3b"), ("active", "#e46f6b")],
              foreground=[("disabled", MUTED)])
    style.configure("CompactDanger.TButton", background=RED, foreground="white", padding=(9, 5),
                    font=(family, 10, "bold"), borderwidth=0)
    style.map("CompactDanger.TButton", background=[("disabled", PANEL), ("pressed", "#b33f3b"), ("active", "#e46f6b")],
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
        self.view_mode = "playtime"  # "playtime" | "achievements" | "free"
        self.loading = False
        self.ach_loading = False
        self._library_gen = 0
        self.pipeline_active = False
        self.pipeline_stop = threading.Event()
        self._pipeline_thread: Optional[threading.Thread] = None
        self._free_imported_subids: list[int] = []
        self._free_master_pool: list[FreeItem] = []
        self._free_ranked_queue: list[FreeItem] = []
        self._free_ranked_sig: Optional[tuple] = None
        self._free_table_rows: dict[str, str] = {}
        self._free_store_offset = 0
        self._free_pool_exhausted = False
        self._free_total_matches = 0
        self._free_session_claimed = 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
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
        top_bar = ttk.Frame(tab)
        top_bar.pack(fill="x")

        # Mode switcher pinned at top-right of Overview (Playtime | Achievements | Free Packages)
        view_toggle = ttk.Frame(top_bar)
        view_toggle.pack(side="right")
        self.btn_view: dict[str, ttk.Button] = {}
        for mode, key in (("playtime", "view_playtime"), ("achievements", "view_achievements"), ("free", "view_free")):
            b = ttk.Button(
                view_toggle, text=t(key), command=lambda m=mode: self._set_view_mode(m),
                style="CompactAccent.TButton" if mode == self.view_mode else "Compact.TButton",
            )
            b.pack(side="left", padx=(5, 0))
            self.btn_view[mode] = b

        # Left action bar for Playtime / Achievements
        self.lib_actions = ttk.Frame(top_bar)
        self.btn: dict[str, ttk.Button] = {}
        for key, command, style in (("start", self.on_start, "CompactAccent.TButton"),
                                    ("stop", self.on_stop, "CompactDanger.TButton"),
                                    ("show", self.on_show, "Compact.TButton"),
                                    ("test", self.on_test, "Compact.TButton")):
            self.btn[key] = ttk.Button(self.lib_actions, text=t(key), command=command, style=style)
            self.btn[key].pack(side="left", padx=(0, 6))
        self.btn["stop"].state(["disabled"])
        self.lib_actions.pack(side="left")

        # Left action bar for Free Packages sub-view
        self.free_actions = ttk.Frame(top_bar)
        self.btn_free_start = ttk.Button(self.free_actions, text=t("free_start"), style="CompactAccent.TButton",
                                         command=self.on_start_pipeline)
        self.btn_free_start.pack(side="left", padx=(0, 6))
        self.btn_free_stop = ttk.Button(self.free_actions, text=t("free_stop"), style="CompactDanger.TButton",
                                        command=self.on_stop)
        self.btn_free_stop.pack(side="left", padx=(0, 6))
        self.btn_free_stop.state(["disabled"])
        self.btn_free_preview = ttk.Button(self.free_actions, text=t("free_preview_btn"), style="Compact.TButton",
                                           command=self.on_free_preview)
        self.btn_free_preview.pack(side="left", padx=(0, 6))
        self.btn_free_import = ttk.Button(self.free_actions, text=t("free_import_btn"), style="Compact.TButton",
                                          command=self.on_free_import_dialog)
        self.btn_free_import.pack(side="left")

        # Body panel 1: Playtime / Achievements
        self.library_panel = ttk.Frame(tab)
        self.library_panel.pack(fill="both", expand=True)
        lib = self.library_panel

        self.start_hint_var = tk.StringVar(value="💡 " + t("start_hint"))
        ttk.Label(lib, textvariable=self.start_hint_var, style="Hint.TLabel").pack(fill="x", pady=(8, 10))

        cards = ttk.Frame(lib)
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

        overall = ttk.Frame(lib)
        overall.pack(fill="x", pady=(14, 6))
        self.overall_title = tk.StringVar(value=t("overall"))
        ttk.Label(overall, textvariable=self.overall_title, style="Section.TLabel").pack(side="left")
        self.overall_text = tk.StringVar(value="0 %")
        ttk.Label(overall, textvariable=self.overall_text, style="Muted.TLabel").pack(side="right")
        self.overall_bar = ttk.Progressbar(lib, style="Green.Horizontal.TProgressbar", maximum=1000)
        self.overall_bar.pack(fill="x")

        # filters: what belongs to the run (saved in the settings)
        filters = ttk.Frame(lib)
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
        table_frame = ttk.Frame(lib)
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
        ttk.Label(lib, text=t("steam_installed_hint"), style="Muted.TLabel",
                  wraplength=960, justify="left").pack(fill="x", pady=(8, 0))
        self._rows_cache: dict[str, tuple] = {}
        self._order_cache: list[str] = []

        # Body panel 2: Free Packages (compact overview + search/filter + live table)
        self.free_panel = ttk.Frame(tab)
        self._build_free_packages(self.free_panel)
        self._render(None)

    def _build_free_packages(self, panel: ttk.Frame) -> None:
        t, s = self.t, self.settings
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(4, weight=1)
        self._free_inner = panel

        # Compact 4 KPI cards
        cards = ttk.Frame(panel)
        cards.grid(row=0, column=0, sticky="we", pady=(8, 6))
        self.free_card_vars: dict[str, tk.StringVar] = {}
        for i, (key, default) in enumerate((
            ("free_card_matches", "–"),
            ("free_card_claimed", "0"),
            ("free_card_skipped", "0"),
            ("free_card_phase", t("free_phase_idle")),
        )):
            cards.columnconfigure(i, weight=1, uniform="freecard")
            card = ttk.Frame(cards, style="Card.TFrame", padding=(10, 5))
            card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))
            ttk.Label(card, text=t(key).upper(), style="MiniCardTitle.TLabel").pack(anchor="w")
            self.free_card_vars[key] = tk.StringVar(value=default)
            ttk.Label(card, textvariable=self.free_card_vars[key], style="MiniCardValue.TLabel").pack(anchor="w")

        # Compact progress header + session badge + Reset history & Settings shortcuts
        prog_hdr = ttk.Frame(panel)
        prog_hdr.grid(row=1, column=0, sticky="we", pady=(0, 3))
        ttk.Label(prog_hdr, text=t("free_overview_title"), style="Section.TLabel").pack(side="left")
        ttk.Button(prog_hdr, text=t("free_open_settings_btn"), style="Compact.TButton",
                   command=self._open_free_settings).pack(side="right", padx=(6, 0))
        self.btn_free_clear = ttk.Button(prog_hdr, text=t("free_clear_history_btn"), style="Compact.TButton",
                                         command=self.on_free_clear_history)
        self.btn_free_clear.pack(side="right", padx=(6, 0))
        self.free_session_badge = tk.StringVar(value="")
        ttk.Label(prog_hdr, textvariable=self.free_session_badge, style="Hint.TLabel").pack(side="right", padx=(8, 0))
        self.free_progress_var = tk.StringVar(value="")
        ttk.Label(prog_hdr, textvariable=self.free_progress_var, style="Muted.TLabel").pack(side="right")

        prog_box = ttk.Frame(panel)
        prog_box.grid(row=2, column=0, sticky="we", pady=(0, 6))
        self.free_bar = ttk.Progressbar(prog_box, style="Green.Horizontal.TProgressbar", maximum=1000)
        self.free_bar.pack(fill="x", pady=(0, 4))
        self.free_status_var = tk.StringVar(value=t("free_pipeline_hint"))
        self.free_status_lbl = ttk.Label(prog_box, textvariable=self.free_status_var, style="Hint.TLabel",
                                         wraplength=940, justify="left")
        self.free_status_lbl.pack(anchor="w")

        # Compact Search & Filter options (Session + Pipeline settings live in Settings tab)
        flt_grp = ttk.Labelframe(panel, text=t("free_group_filter"), padding=(8, 4))
        flt_grp.grid(row=3, column=0, sticky="we", pady=(0, 6))
        flt_grp.columnconfigure(1, weight=1)

        preset_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_presets")).grid(row=0, column=0, sticky="w", padx=(0, 8), pady=1)
        for preset_key, label_key in (
            ("all", "free_preset_all"),
            ("no_demos", "free_preset_no_demos"),
            ("no_demos_ach", "free_preset_no_demos_ach"),
            ("games_ach", "free_preset_games_ach"),
        ):
            ttk.Button(preset_row, text=t(label_key), style="Compact.TButton",
                       command=lambda p=preset_key: self._apply_free_preset(p)).pack(side="left", padx=(0, 5))
        preset_row.grid(row=0, column=1, sticky="w", pady=1)

        types_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_types")).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=1)
        for attr, label_key in (
            ("free_include_games", "free_type_games"),
            ("free_include_demos", "free_type_demos"),
            ("free_include_dlc", "free_type_dlc"),
            ("free_include_software", "free_type_software"),
            ("free_include_soundtracks", "free_type_soundtracks"),
            ("free_include_mods", "free_type_mods"),
        ):
            self.vars[attr] = tk.BooleanVar(value=getattr(s, attr))
            ttk.Checkbutton(types_row, text=t(label_key), variable=self.vars[attr],
                            command=self._update_free_filter_summary).pack(side="left", padx=(0, 8))
        types_row.grid(row=1, column=1, sticky="w", pady=1)

        feat_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_features")).grid(row=2, column=0, sticky="w", padx=(0, 8), pady=1)
        for attr, label_key in (
            ("free_only_achievements", "free_only_achievements"),
            ("free_only_trading_cards", "free_only_trading_cards"),
            ("free_skip_owned", "free_skip_owned"),
        ):
            self.vars[attr] = tk.BooleanVar(value=getattr(s, attr))
            ttk.Checkbutton(feat_row, text=t(label_key), variable=self.vars[attr],
                            command=self._update_free_filter_summary).pack(side="left", padx=(0, 10))
        self.vars["free_use_store_search"] = tk.BooleanVar(value=True)
        ttk.Checkbutton(feat_row, text=t("free_use_store_search"), variable=self.vars["free_use_store_search"],
                        command=self._update_free_filter_summary).pack(side="left")
        feat_row.grid(row=2, column=1, sticky="w", pady=1)

        search_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_search_term")).grid(row=3, column=0, sticky="w", padx=(0, 8), pady=1)
        self.vars["free_search_term"] = tk.StringVar(value=s.free_search_term)
        ttk.Entry(search_row, textvariable=self.vars["free_search_term"], width=20).pack(side="left", padx=(0, 10))
        ttk.Label(search_row, text=t("free_sort_by")).pack(side="left", padx=(0, 5))
        self._free_sort_map = {
            SORT_MOST_ACHIEVEMENTS: t("free_sort_achievements"),
            "": t("free_sort_relevance"),
            "Released_DESC": t("free_sort_newest"),
            "Reviews_DESC": t("free_sort_reviews"),
        }
        self.vars["free_sort_by"] = tk.StringVar(
            value=self._free_sort_map.get(s.free_sort_by, t("free_sort_achievements"))
        )
        sort_combo = ttk.Combobox(search_row, textvariable=self.vars["free_sort_by"],
                                  values=list(self._free_sort_map.values()), width=25, state="readonly")
        sort_combo.pack(side="left")
        sort_combo.bind("<<ComboboxSelected>>", lambda *_: self._invalidate_free_queue())
        search_row.grid(row=3, column=1, sticky="w", pady=1)

        self.vars["free_filter_summary"] = tk.StringVar(value="")
        ttk.Label(flt_grp, textvariable=self.vars["free_filter_summary"], style="Muted.TLabel",
                  wraplength=880, justify="left").grid(row=4, column=0, columnspan=2, sticky="w", pady=(1, 0))
        self._update_free_filter_summary()

        # Detailed 6-column live overview table (expands to fill all remaining space)
        tbl_frame = ttk.Frame(panel)
        tbl_frame.grid(row=4, column=0, sticky="nsew")
        self.free_table = ttk.Treeview(
            tbl_frame, columns=("name", "id", "ach", "source", "status", "detail"),
            show="headings", height=10, selectmode="none",
        )
        for col, width, anchor in (
            ("name", 260, "w"),
            ("id", 145, "w"),
            ("ach", 95, "e"),
            ("source", 88, "w"),
            ("status", 120, "w"),
            ("detail", 190, "w"),
        ):
            self.free_table.heading(col, text=t("free_col_" + col), anchor=anchor)
            self.free_table.column(col, width=width, anchor=anchor, stretch=(col in ("name", "detail")))
        self.free_table.tag_configure("running", foreground=GREEN)
        self.free_table.tag_configure("done", foreground=ACCENT)
        self.free_table.tag_configure("warn", foreground=RED)
        self.free_table.tag_configure("muted", foreground=MUTED)
        fscroll = ttk.Scrollbar(tbl_frame, orient="vertical", command=self.free_table.yview)
        self.free_table.configure(yscrollcommand=fscroll.set)
        self.free_table.pack(side="left", fill="both", expand=True)
        fscroll.pack(side="right", fill="y")

    def _build_settings(self, tab: ttk.Frame) -> None:
        t, s = self.t, self.settings
        # Scrollable container so Save/Reset stay reachable even on small screens or high Windows DPI
        canvas = tk.Canvas(tab, bg=PANEL, highlightthickness=0, bd=0)
        self._settings_canvas = canvas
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

        # Group 4: Free Packages – Steam web session (moved from Overview into Settings)
        sess_grp = group(4, "free_group_session")
        self.vars["free_sessionid"] = tk.StringVar(value=s.free_sessionid)
        sess_row = ttk.Frame(sess_grp)
        self.free_sess_entry = ttk.Entry(sess_row, textvariable=self.vars["free_sessionid"], show="•", width=28)
        self.free_sess_entry.pack(side="left", fill="x", expand=True)
        self.vars["free_show_cookies"] = tk.BooleanVar(value=False)
        ttk.Checkbutton(sess_row, text=t("show_key"), variable=self.vars["free_show_cookies"],
                        command=self._toggle_cookie_mask).pack(side="left", padx=(8, 6))
        self.btn_free_verify = ttk.Button(sess_row, text=t("free_verify_btn"), command=self.on_verify_session)
        self.btn_free_verify.pack(side="left", padx=(0, 6))
        ttk.Button(sess_row, text=t("free_cookie_help_btn"), command=self.on_cookie_help).pack(side="left")
        ttk.Label(sess_grp, text=t("free_sessionid")).grid(row=0, column=0, sticky="w", padx=(0, 12), pady=2)
        sess_row.grid(row=0, column=1, columnspan=2, sticky="we", pady=2)

        self.vars["free_steam_login_secure"] = tk.StringVar(value=s.free_steam_login_secure)
        self.free_login_entry = ttk.Entry(sess_grp, textvariable=self.vars["free_steam_login_secure"], show="•")
        ttk.Label(sess_grp, text=t("free_steam_login_secure")).grid(row=1, column=0, sticky="w", padx=(0, 12), pady=2)
        self.free_login_entry.grid(row=1, column=1, columnspan=2, sticky="we", pady=2)

        save_sess_row = ttk.Frame(sess_grp)
        self.vars["free_save_cookies"] = tk.BooleanVar(value=s.free_save_cookies)
        ttk.Checkbutton(save_sess_row, text=t("free_save_cookies"), variable=self.vars["free_save_cookies"]
                        ).pack(side="left")
        self.free_session_status = tk.StringVar(value="")
        ttk.Label(save_sess_row, textvariable=self.free_session_status, style="Hint.TLabel"
                  ).pack(side="right", padx=(10, 0))
        save_sess_row.grid(row=2, column=0, columnspan=3, sticky="we", pady=(3, 0))
        ttk.Label(sess_grp, text=t("free_cookie_note"), style="Muted.TLabel"
                  ).grid(row=3, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self.vars["free_sessionid"].trace_add("write", lambda *_: self._refresh_free_session_badge())
        self.vars["free_steam_login_secure"].trace_add("write", lambda *_: self._refresh_free_session_badge())
        self._refresh_free_session_badge()

        # Group 5: Free Packages – Auto-Pipeline & Cooldown Auto-Probe
        pipe_grp = group(5, "free_group_pipeline")
        p_row1 = ttk.Frame(pipe_grp)
        self.vars["pipeline_claim"] = tk.BooleanVar(value=s.pipeline_claim)
        ttk.Checkbutton(p_row1, text=t("free_step_claim"), variable=self.vars["pipeline_claim"]
                        ).pack(side="left", padx=(0, 14))
        ttk.Label(p_row1, text=t("free_batch_size")).pack(side="left")
        self.vars["free_batch_size"] = tk.StringVar(value=str(s.free_batch_size))
        ttk.Spinbox(p_row1, from_=1, to=STEAM_FREE_HOURLY_LIMIT, increment=5, width=4,
                    textvariable=self.vars["free_batch_size"]).pack(side="left", padx=(4, 12))
        ttk.Label(p_row1, text=t("free_cooldown_minutes")).pack(side="left")
        self.vars["free_cooldown_minutes"] = tk.StringVar(value=str(s.free_cooldown_minutes))
        ttk.Spinbox(p_row1, from_=1, to=1440, increment=5, width=5,
                    textvariable=self.vars["free_cooldown_minutes"]).pack(side="left", padx=(4, 12))
        ttk.Label(p_row1, text=t("free_request_delay")).pack(side="left")
        self.vars["free_request_delay"] = tk.StringVar(value=f"{s.free_request_delay:g}")
        ttk.Spinbox(p_row1, from_=0.5, to=60, increment=0.5, width=4,
                    textvariable=self.vars["free_request_delay"]).pack(side="left", padx=(4, 0))
        p_row1.grid(row=0, column=0, columnspan=3, sticky="w", pady=2)

        probe_row = ttk.Frame(pipe_grp)
        self.vars["free_cooldown_probe_enabled"] = tk.BooleanVar(value=s.free_cooldown_probe_enabled)
        ttk.Checkbutton(probe_row, text=t("free_cooldown_probe_enabled"),
                        variable=self.vars["free_cooldown_probe_enabled"]).pack(side="left", padx=(0, 12))
        ttk.Label(probe_row, text=t("free_cooldown_probe_seconds")).pack(side="left")
        self.vars["free_cooldown_probe_seconds"] = tk.StringVar(value=str(s.free_cooldown_probe_seconds))
        ttk.Spinbox(probe_row, from_=15, to=3600, increment=15, width=5,
                    textvariable=self.vars["free_cooldown_probe_seconds"]).pack(side="left", padx=(4, 0))
        probe_row.grid(row=1, column=0, columnspan=3, sticky="w", pady=(3, 1))
        ttk.Label(pipe_grp, text=t("free_cooldown_probe_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=2, column=0, columnspan=3, sticky="w", pady=(0, 3))

        p_row2 = ttk.Frame(pipe_grp)
        for attr, label_key in (
            ("pipeline_reload", "free_step_reload"),
            ("pipeline_achievements", "free_step_achievements"),
            ("pipeline_playtime", "free_step_playtime"),
        ):
            self.vars[attr] = tk.BooleanVar(value=getattr(s, attr))
            ttk.Checkbutton(p_row2, text=t(label_key), variable=self.vars[attr]).pack(side="left", padx=(0, 14))
        p_row2.grid(row=3, column=0, columnspan=3, sticky="w", pady=(2, 1))
        self.vars["pipeline_loop"] = tk.BooleanVar(value=s.pipeline_loop)
        ttk.Checkbutton(pipe_grp, text=t("free_step_loop"), variable=self.vars["pipeline_loop"]
                        ).grid(row=4, column=0, columnspan=3, sticky="w", pady=(1, 2))

        actions = ttk.Frame(inner)
        actions.grid(row=6, column=0, sticky="w", pady=(2, 6))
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
        if mode not in ("playtime", "achievements", "free"):
            return
        self.view_mode = mode
        t = self.t
        for key, button in self.btn_view.items():
            button.configure(style="CompactAccent.TButton" if key == mode else "Compact.TButton")
        if mode == "free":
            self.lib_actions.pack_forget()
            self.library_panel.pack_forget()
            self.free_actions.pack(side="left")
            self.free_panel.pack(fill="both", expand=True)
            return
        self.free_actions.pack_forget()
        self.free_panel.pack_forget()
        self.lib_actions.pack(side="left")
        self.library_panel.pack(fill="both", expand=True)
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

    def _open_free_settings(self) -> None:
        self.tabs.select(self.settings_tab)
        self.root.update_idletasks()
        self._settings_canvas.yview_moveto(1.0)

    def _refresh_free_session_badge(self, verified_text: Optional[str] = None) -> None:
        if not hasattr(self, "free_session_badge"):
            return
        if verified_text:
            self.free_session_badge.set(verified_text)
            return
        sid = self.vars["free_sessionid"].get().strip() if "free_sessionid" in self.vars else ""
        sec = self.vars["free_steam_login_secure"].get().strip() if "free_steam_login_secure" in self.vars else ""
        if sid and sec:
            self.free_session_badge.set(self.t("free_session_ready_badge"))
        else:
            self.free_session_badge.set(self.t("free_session_missing_badge"))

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
        if not self.pipeline_active and self.scheduler is not None and not self.scheduler.is_alive() and not self.scheduler.jobs:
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
        self._sync_free_vars_to_settings()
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
                       self.btn_reset, self.btn_cleanup, self.btn_restart_steam,
                       self.btn_free_start, self.btn_free_clear):
            button.state(["disabled"] if running else ["!disabled"])
        self.btn["stop"].state(["!disabled"] if running else ["disabled"])
        self.btn_free_stop.state(["!disabled"] if running else ["disabled"])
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
            if self.scheduler is None and not self.pipeline_active:
                self.games = None  # account, extra AppIDs or Steam folder may have changed
                self._load_library(lambda games: None)

    def on_reload(self) -> None:
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is None and not self.pipeline_active:
            return
        self._append(self.t("stopping"))
        self.status.set(self.t("stopping"))
        self.btn["stop"].state(["disabled"])
        self.btn_free_stop.state(["disabled"])
        self.pipeline_stop.set()
        scheduler = self.scheduler
        if scheduler is not None:
            threading.Thread(target=scheduler.stop, daemon=True).start()

    # -- Free Packages & Auto-Pipeline ---------------------------------------
    def _sync_free_vars_to_settings(self) -> None:
        s = self.settings
        for attr in (
            "free_include_games", "free_include_demos", "free_include_dlc",
            "free_include_software", "free_include_soundtracks", "free_include_mods",
            "free_only_achievements", "free_only_trading_cards", "free_skip_owned",
            "free_save_cookies", "free_cooldown_probe_enabled", "pipeline_claim",
            "pipeline_reload", "pipeline_achievements", "pipeline_playtime", "pipeline_loop",
        ):
            if attr in self.vars:
                setattr(s, attr, bool(self.vars[attr].get()))
        if "free_search_term" in self.vars:
            s.free_search_term = self.vars["free_search_term"].get().strip()
        if "free_sort_by" in self.vars:
            chosen = self.vars["free_sort_by"].get()
            s.free_sort_by = next((k for k, v in self._free_sort_map.items() if v == chosen), "")
        if "free_sessionid" in self.vars:
            s.free_sessionid = self.vars["free_sessionid"].get().strip()
        if "free_steam_login_secure" in self.vars:
            s.free_steam_login_secure = self.vars["free_steam_login_secure"].get().strip()
        try:
            s.free_batch_size = max(1, min(int(str(self.vars["free_batch_size"].get()).strip()), STEAM_FREE_HOURLY_LIMIT))
        except (KeyError, ValueError):
            pass
        try:
            s.free_cooldown_minutes = max(1, min(int(str(self.vars["free_cooldown_minutes"].get()).strip()), 1440))
        except (KeyError, ValueError):
            pass
        try:
            s.free_cooldown_probe_seconds = max(
                15, min(int(str(self.vars["free_cooldown_probe_seconds"].get()).strip()), 3600)
            )
        except (KeyError, ValueError):
            pass
        try:
            s.free_request_delay = max(0.5, float(str(self.vars["free_request_delay"].get()).replace(",", ".").strip()))
        except (KeyError, ValueError):
            pass

    def _current_free_filter(self) -> FreeSearchFilter:
        self._sync_free_vars_to_settings()
        s = self.settings
        return FreeSearchFilter(
            include_games=s.free_include_games,
            include_demos=s.free_include_demos,
            include_dlc=s.free_include_dlc,
            include_software=s.free_include_software,
            include_soundtracks=s.free_include_soundtracks,
            include_mods=s.free_include_mods,
            only_achievements=s.free_only_achievements,
            only_trading_cards=s.free_only_trading_cards,
            term=s.free_search_term,
            sort_by=s.free_sort_by,
            skip_owned=s.free_skip_owned,
        )

    def _free_filter_signature(self, flt: FreeSearchFilter) -> tuple:
        return (
            flt.include_games, flt.include_demos, flt.include_dlc,
            flt.include_software, flt.include_soundtracks, flt.include_mods,
            flt.only_achievements, flt.only_trading_cards,
            flt.term.strip().lower(), flt.sort_by, flt.skip_owned,
        )

    def _invalidate_free_queue(self) -> None:
        self._free_master_pool = []
        self._free_ranked_queue = []
        self._free_ranked_sig = None
        self._free_store_offset = 0
        self._free_pool_exhausted = False

    def _apply_free_preset(self, preset_name: str) -> None:
        flt = preset_filter(preset_name)
        self.vars["free_include_games"].set(flt.include_games)
        self.vars["free_include_demos"].set(flt.include_demos)
        self.vars["free_include_dlc"].set(flt.include_dlc)
        self.vars["free_include_software"].set(flt.include_software)
        self.vars["free_include_soundtracks"].set(flt.include_soundtracks)
        self.vars["free_include_mods"].set(flt.include_mods)
        self.vars["free_only_achievements"].set(flt.only_achievements)
        self.vars["free_only_trading_cards"].set(flt.only_trading_cards)
        self.vars["free_sort_by"].set(self._free_sort_map.get(flt.sort_by, self.t("free_sort_relevance")))
        self._invalidate_free_queue()
        self._update_free_filter_summary()

    def _update_free_filter_summary(self) -> None:
        self._invalidate_free_queue()
        t = self.t
        parts = []
        type_map = (
            ("free_include_games", "free_type_games"),
            ("free_include_demos", "free_type_demos"),
            ("free_include_dlc", "free_type_dlc"),
            ("free_include_software", "free_type_software"),
            ("free_include_soundtracks", "free_type_soundtracks"),
            ("free_include_mods", "free_type_mods"),
        )
        enabled = [t(lbl) for attr, lbl in type_map if self.vars[attr].get()]
        if len(enabled) == len(type_map):
            parts.append(t("free_preset_all"))
        elif enabled:
            parts.append(", ".join(enabled))
        else:
            parts.append("–")
        if self.vars["free_only_achievements"].get():
            parts.append("🏆 " + t("free_only_achievements"))
        if self.vars["free_only_trading_cards"].get():
            parts.append(t("free_only_trading_cards"))
        self.vars["free_filter_summary"].set(
            t("free_filter_summary", summary=" · ".join(parts), imported=len(self._free_imported_subids))
        )
        self._update_free_matches_card()

    def _update_free_matches_card(self) -> None:
        imp = len(self._free_imported_subids)
        tot = self._free_total_matches
        if tot and imp:
            self.free_card_vars["free_card_matches"].set(f"{tot:,} + {imp}")
        elif tot:
            self.free_card_vars["free_card_matches"].set(f"{tot:,}")
        elif imp:
            self.free_card_vars["free_card_matches"].set(f"{imp} Import")
        else:
            self.free_card_vars["free_card_matches"].set("–")

    def _toggle_cookie_mask(self) -> None:
        ch = "" if self.vars["free_show_cookies"].get() else "•"
        self.free_sess_entry.config(show=ch)
        self.free_login_entry.config(show=ch)

    def on_cookie_help(self) -> None:
        win = tk.Toplevel(self.root)
        win.title(self.t("free_cookie_help_title"))
        win.geometry("680x400")
        win.configure(bg=PANEL)
        box = scrolledtext.ScrolledText(win, wrap="word", bg=CARD, fg=TEXT, bd=0,
                                        highlightthickness=0, padx=14, pady=12)
        box.insert("1.0", self.t("free_cookie_help_body"))
        box.config(state="disabled")
        box.pack(fill="both", expand=True, padx=12, pady=12)

    def on_free_import_dialog(self) -> None:
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("free_import_title"))
        win.geometry("680x460")
        win.configure(bg=PANEL)
        ttk.Label(win, text=t("free_import_desc"), wraplength=640, justify="left", padding=(12, 10, 12, 6)).pack(fill="x")
        box = scrolledtext.ScrolledText(win, wrap="word", bg=CARD, fg=TEXT, insertbackground=TEXT,
                                        bd=0, highlightthickness=0, padx=10, pady=8)
        if self._free_imported_subids:
            box.insert("1.0", ", ".join(str(x) for x in self._free_imported_subids))
        box.pack(fill="both", expand=True, padx=12, pady=(0, 8))
        info_var = tk.StringVar(value="")
        ttk.Label(win, textvariable=info_var, style="Hint.TLabel", padding=(12, 0, 12, 6)).pack(anchor="w")

        steam = find_steam_folder(self.settings.steam_path)
        owned_subs = read_owned_package_ids(steam)

        def update_count(*_):
            subs = parse_subid_import(box.get("1.0", "end"))
            owned = sum(1 for x in subs if x in owned_subs)
            info_var.set(t("free_import_status", total=len(subs), new=len(subs) - owned, owned=owned))

        box.bind("<KeyRelease>", update_count)
        update_count()

        btns = ttk.Frame(win, padding=(12, 0, 12, 12))
        btns.pack(fill="x")

        def apply_list():
            self._free_imported_subids = parse_subid_import(box.get("1.0", "end"))
            self._update_free_filter_summary()
            win.destroy()

        def clear_list():
            self._free_imported_subids = []
            self._update_free_filter_summary()
            win.destroy()

        ttk.Button(btns, text=t("free_import_apply"), style="Accent.TButton", command=apply_list).pack(side="left")
        ttk.Button(btns, text=t("free_import_clear"), command=clear_list).pack(side="left", padx=(8, 0))
        ttk.Button(btns, text=t("free_import_open_steamdb"),
                   command=lambda: webbrowser.open("https://steamdb.info/freepackages/")).pack(side="right")

    def on_verify_session(self) -> None:
        self._sync_free_vars_to_settings()
        sess = SteamWebSession(self.settings.free_sessionid, self.settings.free_steam_login_secure)
        if not sess.is_configured:
            messagebox.showwarning(self.t("title"), self.t("free_need_cookies"))
            return
        self.btn_free_verify.state(["disabled"])
        self.free_session_status.set(self.t("free_verify_checking"))

        def work():
            ok, info = verify_session(sess)

            def done():
                self.btn_free_verify.state(["!disabled"])
                if ok:
                    if sess.sessionid and sess.sessionid != self.settings.free_sessionid:
                        self.settings.free_sessionid = sess.sessionid
                        self.vars["free_sessionid"].set(sess.sessionid)
                    msg = self.t("free_verify_ok", user=info)
                else:
                    msg = self.t("free_verify_fail", reason=info)
                self.free_session_status.set(msg)
                self._refresh_free_session_badge(msg)
                self._append(f"Free Packages: {msg}")

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def _free_row_style(self, status_code: str) -> tuple[str, tuple[str, ...]]:
        t = self.t
        mapping = {
            "waiting": (t("free_row_waiting"), ()),
            CLAIM_CHECKING: (t("free_row_checking"), ("running",)),
            CLAIM_CLAIMING: (t("free_row_claiming"), ("running",)),
            CLAIM_OK: (t("free_row_claimed"), ("done",)),
            CLAIM_OWNED: (t("free_row_owned"), ("muted",)),
            CLAIM_RATE_LIMITED: (t("free_row_cooldown"), ("warn",)),
            CLAIM_AUTH_ERROR: (t("free_row_error"), ("warn",)),
            CLAIM_SKIPPED: (t("free_row_skipped"), ("muted",)),
            CLAIM_ERROR: (t("free_row_error"), ("warn",)),
        }
        return mapping.get(status_code, (status_code, ()))

    def _clear_free_table(self) -> None:
        for child in self.free_table.get_children():
            self.free_table.delete(child)
        self._free_table_rows.clear()

    def _upsert_free_row(self, item: FreeItem, status_code: str, detail: str = "",
                         at_top: bool = False, scroll_into_view: bool = False) -> None:
        if item.appid and item.subid:
            id_str = f"App {item.appid} · Sub {item.subid}"
        elif item.appid:
            id_str = f"App {item.appid}"
        else:
            id_str = f"Sub {item.subid}"
        ach_str = f"🏆 {item.achievements:,}" if item.achievements is not None else "–"
        src_str = "SteamDB" if item.source == "import" else "Steam Store"
        st_label, tags = self._free_row_style(status_code)
        vals = (item.display_name, id_str, ach_str, src_str, st_label, detail)
        key = item.key
        existing = self._free_table_rows.get(key)
        if existing and self.free_table.exists(existing):
            self.free_table.item(existing, values=vals, tags=tags)
            iid = existing
        else:
            iid = self.free_table.insert("", 0 if at_top else "end", values=vals, tags=tags)
            self._free_table_rows[key] = iid
        if scroll_into_view:
            self.free_table.see(iid)

    def _update_free_progress_bar(self, claimed: int, limit: int, queue_len: int,
                                  skipped: int, errors: int) -> None:
        frac = 0.0 if limit <= 0 else min(1.0, claimed / limit)
        self.free_bar["value"] = int(round(frac * 1000))
        self.free_progress_var.set(self.t(
            "free_progress_text", claimed=claimed, limit=limit,
            percent=int(round(frac * 100)), queue=queue_len, skipped=skipped, errors=errors,
        ))

    def on_free_preview(self) -> None:
        flt = self._current_free_filter()
        if not flt.selected_category1() and not flt.all_types_selected():
            messagebox.showinfo(self.t("title"), self.t("free_need_source"))
            return
        self.btn_free_preview.state(["disabled"])
        sort_by_ach = flt.sort_by == SORT_MOST_ACHIEVEMENTS
        self.free_status_var.set(self.t("free_searching_ach") if sort_by_ach else self.t("free_searching"))
        s = self.settings
        api_key, steam_id = s.api_key, s.steam_id
        pool_size = 250 if sort_by_ach else 60

        def work():
            steam = find_steam_folder(s.steam_path)
            owned_apps = {g.appid for g in (self.games or [])} | set(read_packageinfo(steam).keys())
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            try:
                total, items, next_off, _exh = collect_store_candidates(
                    flt,
                    start_offset=0,
                    pool_size=pool_size,
                    owned_appids=owned_apps if flt.skip_owned else set(),
                    history_appids=hist.appids if flt.skip_owned else set(),
                    api_key=api_key,
                    steam_id=steam_id,
                    fetch_achievements=True,
                )
            except FreePackagesError as exc:
                err = str(exc)

                def fail():
                    self.btn_free_preview.state(["!disabled"])
                    self.free_status_var.set(err)
                    messagebox.showerror(self.t("title"), err)

                self.events.put(("call", fail))
                return

            sig = self._free_filter_signature(flt)
            sort_label = self._free_sort_map.get(flt.sort_by, self.t("free_sort_relevance"))

            def apply():
                self.btn_free_preview.state(["!disabled"])
                self._free_total_matches = total
                self._free_master_pool = list(items)
                self._free_ranked_queue = list(items)
                self._free_ranked_sig = sig
                self._free_store_offset = next_off
                self._free_pool_exhausted = _exh
                self._update_free_matches_card()
                self._clear_free_table()
                for item in items:
                    already = ((item.appid is not None and (item.appid in owned_apps or item.appid in hist.appids))
                               or (item.subid is not None and item.subid in hist.subids))
                    self._upsert_free_row(item, CLAIM_OWNED if already else "waiting",
                                          "already in library" if already else "")
                self._update_free_progress_bar(0, s.free_batch_size, len(items), 0, 0)
                msg = self.t("free_search_done", total=f"{total:,}", shown=len(items), sort=sort_label)
                self.free_status_var.set(msg)
                self._append(msg)

            self.events.put(("call", apply))

        threading.Thread(target=work, daemon=True).start()

    def on_free_clear_history(self) -> None:
        if self.pipeline_active or self.scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if not messagebox.askyesno(self.t("title"), self.t("free_confirm_clear_history")):
            return
        save_claimed(ClaimedHistory(), cfg.CLAIMED_FREE_FILE)
        self._invalidate_free_queue()
        self._free_session_claimed = 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
        self.free_card_vars["free_card_claimed"].set("0")
        self.free_card_vars["free_card_skipped"].set("0")
        self.free_bar["value"] = 0
        self.free_progress_var.set("")
        self._clear_free_table()
        msg = self.t("free_history_cleared")
        self.free_status_var.set(msg)
        self._append(msg)

    def on_start_pipeline(self) -> None:
        if self.scheduler is not None or self.pipeline_active:
            messagebox.showinfo(self.t("title"), self.t("busy"))
            return
        if self._read_form() is None:
            return
        s = self.settings
        if not (s.pipeline_claim or s.pipeline_reload or s.pipeline_achievements or s.pipeline_playtime):
            messagebox.showwarning(self.t("title"), self.t("free_need_step"))
            return
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        flt = self._current_free_filter()
        use_store = bool(self.vars["free_use_store_search"].get())
        imported = list(self._free_imported_subids)
        if s.pipeline_claim:
            if not session.is_configured:
                messagebox.showwarning(self.t("title"), self.t("free_need_cookies"))
                self._open_free_settings()
                return
            if not imported and (not use_store or (not flt.selected_category1() and not flt.all_types_selected())):
                messagebox.showwarning(self.t("title"), self.t("free_need_source"))
                return
        dll: Optional[str] = None
        if s.pipeline_achievements or s.pipeline_playtime:
            dll = self._dll()
            if dll is None:
                return

        steps = []
        if s.pipeline_claim:
            steps.append("Claim")
        if s.pipeline_reload:
            steps.append("Reload")
        if s.pipeline_achievements:
            steps.append("Achievements")
        if s.pipeline_playtime:
            steps.append("Playtime")
        self._append(self.t("free_pipeline_started", steps=" → ".join(steps)))

        self.pipeline_active = True
        self.pipeline_stop.clear()
        self._free_session_claimed = 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
        self.free_card_vars["free_card_claimed"].set("0")
        self.free_card_vars["free_card_skipped"].set("0")
        self._set_running(True)

        self._pipeline_thread = threading.Thread(
            target=self._pipeline_worker,
            args=(flt, session, imported, use_store, dll),
            daemon=True,
        )
        self._pipeline_thread.start()

    def _pipeline_worker(self, flt: FreeSearchFilter, session: SteamWebSession,
                         imported_subids: list[int], use_store: bool, dll: Optional[str]) -> None:
        stop = self.pipeline_stop
        s = self.settings
        t = self.t

        def ui(fn) -> None:
            self.events.put(("call", fn))

        def set_phase(text: str, status_line: Optional[str] = None) -> None:
            def _apply():
                self.free_card_vars["free_card_phase"].set(text)
                if status_line is not None:
                    self.free_status_var.set(status_line)
                    self.status.set(status_line)
            ui(_apply)

        def run_scheduler_stage(sched: Scheduler, view_mode: str) -> None:
            def _attach():
                self.scheduler = sched
                self._set_view_mode(view_mode)
                sched.start()
                self.last_snapshot = sched.snapshot()
                self._render(self.last_snapshot)
            ui(_attach)
            for _ in range(50):
                if sched.is_alive() or stop.is_set():
                    break
                time.sleep(0.05)
            while sched.is_alive():
                if stop.is_set():
                    sched.stop()
                    break
                time.sleep(0.3)

            snap = sched.snapshot()

            def _detach():
                if sched.mode == MODE_ACHIEVEMENTS:
                    self._append(t("ach_summary", count=sched.unlocked))
                self.last_snapshot = snap
                for aid, secs in snap.completed.items():
                    self.session_seconds[aid] = self.session_seconds.get(aid, 0.0) + secs
                for aid, cnt in snap.completed_unlocked.items():
                    self.session_unlocked[aid] = self.session_unlocked.get(aid, 0) + cnt
                for aid, tot in snap.known_totals.items():
                    self.session_ach_totals[aid] = tot
                self.scheduler = None
                self._render(self.last_snapshot)
            ui(_detach)

        def build_pending_store_queue(owned_apps: set[int], owned_subs: set[int],
                                      history: ClaimedHistory) -> list[FreeItem]:
            """Rebuild the pending store queue from index 0 of ``_free_master_pool``.

            Any game rejected during cooldown (not saved to history) automatically
            reappears right at the very front in descending achievement order!
            """
            if not flt.skip_owned:
                return list(self._free_master_pool)
            pending: list[FreeItem] = []
            for it in self._free_master_pool:
                if it.appid is not None and (it.appid in owned_apps or it.appid in history.appids):
                    continue
                if it.subid is not None and (it.subid in owned_subs or it.subid in history.subids):
                    continue
                pending.append(it)
            return pending

        try:
            # Verify web session once upfront so expired cookies fail cleanly right away
            if s.pipeline_claim:
                set_phase(t("free_verify_checking"), t("free_verify_checking"))
                ok_sess, sess_info = verify_session(session)
                if not ok_sess:
                    msg = t("free_verify_fail", reason=sess_info)
                    self.log(f"Free Packages: {msg}")
                    ui(lambda m=msg: (
                        self.free_session_status.set(m),
                        self._refresh_free_session_badge(m),
                        messagebox.showwarning(t("title"), t("free_auth_failed") + f"\n\n({sess_info})"),
                    ))
                    return
                ok_msg = t("free_verify_ok", user=sess_info)
                self.log(f"Free Packages: {ok_msg}")
                ui(lambda m=ok_msg: (
                    self.free_session_status.set(m),
                    self._refresh_free_session_badge(m),
                ))

            flt_sig = self._free_filter_signature(flt)
            if self._free_ranked_sig != flt_sig:
                self._free_master_pool = []
                self._free_ranked_queue = []
                self._free_ranked_sig = flt_sig
                self._free_store_offset = 0
                self._free_pool_exhausted = False

            loop_idx = 0
            restarted_after_cooldown = False
            probe_pre_claimed = 0

            while not stop.is_set():
                next_claim_at = 0.0
                cooldown_reason = ""
                exhausted = False
                batch_claimed = probe_pre_claimed
                hit_rate_limit = False
                last_rejected: list[FreeItem] = []

                def on_item(item: FreeItem, st_code: str, detail: str) -> None:
                    ui(lambda it=item, sc=st_code, dt=detail: self._upsert_free_row(
                        it, sc, dt, scroll_into_view=(sc in (CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_OK, CLAIM_RATE_LIMITED))
                    ))

                # Stage 1: Claim free packages (always starting from the front of all pending/rejected items!)
                if s.pipeline_claim:
                    steam = find_steam_folder(s.steam_path)
                    owned_apps = {g.appid for g in (self.games or [])} | set(read_packageinfo(steam).keys())
                    owned_subs = read_owned_package_ids(steam)
                    history = load_claimed(cfg.CLAIMED_FREE_FILE)

                    # Always rebuild from index 0 of _free_master_pool so cooldown-rejected games are never left behind
                    if use_store and (flt.selected_category1() or flt.all_types_selected()):
                        self._free_ranked_queue = build_pending_store_queue(owned_apps, owned_subs, history)
                        if not self._free_ranked_queue and not self._free_pool_exhausted:
                            sort_ach = flt.sort_by == SORT_MOST_ACHIEVEMENTS
                            set_phase(t("free_searching"), t("free_searching_ach") if sort_ach else t("free_searching"))
                            try:
                                total_m, batch_pool, next_off, pool_exh = collect_store_candidates(
                                    flt,
                                    start_offset=self._free_store_offset,
                                    pool_size=300 if sort_ach else 100,
                                    owned_appids=owned_apps if flt.skip_owned else set(),
                                    history_appids=history.appids if flt.skip_owned else set(),
                                    api_key=s.api_key,
                                    steam_id=s.steam_id,
                                    fetch_achievements=True,
                                    stop_event=stop,
                                )
                                self._free_store_offset = next_off
                                self._free_pool_exhausted = pool_exh
                                seen_keys = {it.key for it in self._free_master_pool}
                                for it in batch_pool:
                                    if it.key not in seen_keys:
                                        self._free_master_pool.append(it)
                                        seen_keys.add(it.key)
                                self._free_ranked_queue = build_pending_store_queue(owned_apps, owned_subs, history)
                                exhausted = pool_exh and not self._free_ranked_queue

                                def _load_overview(tot=total_m, items=list(self._free_ranked_queue)):
                                    self._free_total_matches = tot
                                    self._update_free_matches_card()
                                    self._clear_free_table()
                                    for imp_sid in imported_subids:
                                        if flt.skip_owned and (imp_sid in owned_subs or imp_sid in history.subids):
                                            continue
                                        self._upsert_free_row(FreeItem(subid=imp_sid, source="import"), "waiting")
                                    for it in items:
                                        self._upsert_free_row(it, "waiting")
                                    self._update_free_progress_bar(0, s.free_batch_size, len(items) + len(imported_subids), 0, 0)
                                ui(_load_overview)
                            except FreePackagesError as exc:
                                self.log(f"Free Packages: {exc}")
                                break
                        elif not self._free_ranked_queue and self._free_pool_exhausted:
                            exhausted = True

                    if imported_subids and not self._free_table_rows:
                        def _load_imp():
                            self._clear_free_table()
                            for imp_sid in imported_subids:
                                if flt.skip_owned and (imp_sid in owned_subs or imp_sid in history.subids):
                                    continue
                                self._upsert_free_row(FreeItem(subid=imp_sid, source="import"), "waiting")
                        ui(_load_imp)

                    if restarted_after_cooldown:
                        self.log(t("free_restarting_from_front"))
                        def _reset_retry_rows(items=list(self._free_ranked_queue),
                                              imps=[sid for sid in imported_subids
                                                    if not (flt.skip_owned and (sid in owned_subs or sid in history.subids))]):
                            for sid in imps:
                                self._upsert_free_row(FreeItem(subid=sid, source="import"), "waiting", "")
                            for it in items:
                                self._upsert_free_row(it, "waiting", "")
                        ui(_reset_retry_rows)
                        restarted_after_cooldown = False

                    if stop.is_set():
                        break

                    base_claimed_in_batch = probe_pre_claimed
                    probe_pre_claimed = 0
                    effective_limit = max(0, s.free_batch_size - base_claimed_in_batch)
                    set_phase(t("free_phase_claim", done=base_claimed_in_batch, limit=s.free_batch_size))

                    def on_prog(st: BatchClaimStats, current: str) -> None:
                        tot_c = self._free_session_claimed + st.claimed
                        tot_s = self._free_session_skipped + st.already_owned + st.skipped
                        tot_e = self._free_session_errors + st.errors
                        q_left = len(self._free_ranked_queue)
                        in_batch = base_claimed_in_batch + st.claimed

                        def _u():
                            self.free_card_vars["free_card_claimed"].set(str(tot_c))
                            self.free_card_vars["free_card_skipped"].set(str(tot_s))
                            self.free_card_vars["free_card_phase"].set(
                                t("free_phase_claim", done=in_batch, limit=s.free_batch_size)
                            )
                            self.free_status_var.set(current)
                            self._update_free_progress_bar(in_batch, s.free_batch_size, q_left, tot_s, tot_e)
                        ui(_u)

                    if effective_limit > 0:
                        stats = claim_free_batch(
                            flt, session, owned_apps, owned_subs, history,
                            imported_subids=imported_subids or None,
                            preloaded_items=self._free_ranked_queue if use_store else None,
                            use_store_search=False,
                            batch_size=effective_limit,
                            request_delay=s.free_request_delay,
                            start_offset=self._free_store_offset,
                            stop_event=stop,
                            log=self.log,
                            on_progress=on_prog,
                            on_item_event=on_item,
                            save_history=lambda h: save_claimed(h, cfg.CLAIMED_FREE_FILE),
                        )
                    else:
                        stats = BatchClaimStats()
                    self._free_session_claimed += stats.claimed
                    self._free_session_skipped += stats.already_owned + stats.skipped
                    self._free_session_errors += stats.errors
                    batch_claimed += stats.claimed
                    hit_rate_limit = stats.rate_limited
                    cooldown_reason = stats.rate_limit_reason
                    last_rejected = list(stats.rejected_items)
                    if not use_store:
                        exhausted = stats.exhausted and not last_rejected
                    else:
                        exhausted = self._free_pool_exhausted and not self._free_ranked_queue and not last_rejected
                    next_claim_at = time.monotonic() + s.free_cooldown_minutes * 60.0
                    ui(lambda c=self._free_session_claimed, sk=self._free_session_skipped,
                       er=self._free_session_errors, bc=batch_claimed, q=len(self._free_ranked_queue): (
                        self.free_card_vars["free_card_claimed"].set(str(c)),
                        self.free_card_vars["free_card_skipped"].set(str(sk)),
                        self._update_free_progress_bar(bc, s.free_batch_size, q, sk, er),
                    ))
                    if stats.auth_error:
                        ui(lambda: messagebox.showwarning(t("title"), t("free_auth_failed")))
                        break
                    if stop.is_set():
                        break

                # Stage 2-4: Reload → Achievements → Playtime (skip redundant cycles when 0 claimed during cooldown retries)
                run_downstream = (not s.pipeline_claim) or (batch_claimed > 0) or (loop_idx == 0)
                games = self.games
                if run_downstream and (s.pipeline_reload or games is None):
                    set_phase(t("free_phase_reload"), t("loading"))
                    try:
                        loaded = fetch_library(s.api_key, s.steam_id, s.steam_path, s.extra_appids, log=self.log)
                        appids_stats = [g.appid for g in loaded if g.has_stats]
                        if appids_stats:
                            prog = fetch_achievement_progress(s.api_key, s.steam_id, appids_stats,
                                                              steam_path=s.steam_path, log=self.log)
                            if prog:
                                loaded = apply_achievement_progress(loaded, prog)
                        games = loaded

                        def _set_games(glist=loaded):
                            self._library_gen += 1
                            self.games = glist
                            self.session_seconds = {}
                            self.session_unlocked = {}
                            self.session_ach_totals = {}
                            self._render(self.last_snapshot)
                        ui(_set_games)
                        self.log(t("loaded", count=len(loaded)))
                    except LibraryError as exc:
                        self.log(f"Pipeline reload error: {exc}")
                    if stop.is_set():
                        break

                if run_downstream and s.pipeline_achievements and games and dll and not stop.is_set():
                    sel = select_achievement_games(games, self.ach_done, s)
                    if sel.todo:
                        set_phase(t("free_phase_achievements"),
                                  t("ach_started", todo=len(sel.todo), parallel=s.achievements_max_parallel,
                                    no_stats=len(sel.skipped[SKIP_NO_STATS]), done=len(sel.skipped[SKIP_DONE])))
                        self.log(t("ach_started", todo=len(sel.todo), parallel=s.achievements_max_parallel,
                                   no_stats=len(sel.skipped[SKIP_NO_STATS]), done=len(sel.skipped[SKIP_DONE])))
                        sched = Scheduler(
                            sel.todo, s, self.ach_done, log=self.log,
                            on_change=lambda r, d, n: self.events.put(("status", r, d, n)),
                            dll=dll, done_file=cfg.ACHIEVEMENTS_DONE_FILE, mode=MODE_ACHIEVEMENTS,
                            on_cleanup=self._cleanup_callback(),
                        )
                        run_scheduler_stage(sched, "achievements")
                    if stop.is_set():
                        break

                if run_downstream and s.pipeline_playtime and games and dll and not stop.is_set():
                    sel = select_games(games, self.done, s)
                    if sel.todo:
                        set_phase(t("free_phase_playtime"))
                        if s.skip_above_hours > 0:
                            self.log(t("started_target", todo=len(sel.todo), parallel=s.max_parallel,
                                       target=f"{s.skip_above_hours:g}"))
                        else:
                            self.log(t("started", todo=len(sel.todo), parallel=s.max_parallel,
                                       hours=f"{s.hours_per_game:g}"))
                        sched = self._new_scheduler(sel.todo, dll)
                        run_scheduler_stage(sched, "playtime")
                    if stop.is_set():
                        break

                loop_idx += 1

                # Decide whether to wait out cooldown & loop again
                if not s.pipeline_loop or not s.pipeline_claim or exhausted:
                    break
                if batch_claimed == 0 and not hit_rate_limit and not last_rejected and not self._free_ranked_queue:
                    break

                # Build ordered probe list starting with the first cooldown-rejected item!
                steam = find_steam_folder(s.steam_path)
                owned_apps = {g.appid for g in (self.games or [])} | set(read_packageinfo(steam).keys())
                owned_subs = read_owned_package_ids(steam)
                history = load_claimed(cfg.CLAIMED_FREE_FILE)

                probe_candidates: list[FreeItem] = []
                probe_keys: set[str] = set()
                for it in last_rejected:
                    if it.key not in probe_keys:
                        probe_candidates.append(it)
                        probe_keys.add(it.key)
                for sid in imported_subids:
                    imp_item = FreeItem(subid=sid, source="import")
                    if imp_item.key not in probe_keys:
                        probe_candidates.append(imp_item)
                        probe_keys.add(imp_item.key)
                for it in build_pending_store_queue(owned_apps, owned_subs, history):
                    if it.key not in probe_keys:
                        probe_candidates.append(it)
                        probe_keys.add(it.key)

                # Switch back to Free Packages sub-view so cooldown/probes are visible
                ui(lambda: self._set_view_mode("free"))

                probe_interval = max(15, int(s.free_cooldown_probe_seconds))
                next_probe_at = time.monotonic() + probe_interval
                probe_attempt = 0
                auth_failed_in_probe = False

                # Wait out cooldown in background, optionally probing every N seconds for early unlock!
                while not stop.is_set():
                    now = time.monotonic()
                    left = next_claim_at - now
                    if left <= 0:
                        break
                    probe_enabled = bool(s.free_cooldown_probe_enabled)
                    probe_interval = max(15, int(s.free_cooldown_probe_seconds))

                    if probe_enabled and probe_candidates and now >= next_probe_at:
                        probe_attempt += 1
                        set_phase(
                            t("free_phase_cooldown", clock=format_clock(left)),
                            t("free_cooldown_probing", attempt=probe_attempt),
                        )
                        outcome, p_item, p_detail = probe_cooldown_ready(
                            probe_candidates, session, owned_apps, owned_subs, history,
                            skip_owned=flt.skip_owned,
                            log=self.log,
                            on_item_event=on_item,
                            save_history=lambda h: save_claimed(h, cfg.CLAIMED_FREE_FILE),
                        )
                        if outcome == "ready_claimed":
                            self._free_session_claimed += 1
                            probe_pre_claimed = 1
                            msg = t("free_cooldown_early_ok", name=p_item.display_name if p_item else "Package")
                            ui(lambda c=self._free_session_claimed, m=msg: (
                                self.free_card_vars["free_card_claimed"].set(str(c)),
                                self.free_status_var.set(m),
                            ))
                            break
                        if outcome == "ready_retry":
                            break
                        if outcome == "auth_error":
                            auth_failed_in_probe = True
                            ui(lambda: messagebox.showwarning(t("title"), t("free_auth_failed")))
                            break
                        if outcome == "exhausted":
                            exhausted = True
                            break
                        # Still in cooldown -> wait another probe_interval seconds
                        cooldown_reason = p_detail or cooldown_reason
                        next_probe_at = time.monotonic() + probe_interval

                    now = time.monotonic()
                    left = max(0.0, next_claim_at - now)
                    clock = format_clock(left)
                    if probe_enabled and probe_candidates:
                        p_clock = format_clock(max(0.0, next_probe_at - now))
                        banner = t("free_cooldown_probe_banner",
                                   reason=cooldown_reason or "50/h",
                                   probe_clock=p_clock, attempt=probe_attempt + 1, clock=clock)
                    else:
                        banner = (t("free_cooldown_banner", reason=cooldown_reason, clock=clock)
                                  if cooldown_reason else t("free_phase_cooldown", clock=clock))
                    set_phase(t("free_phase_cooldown", clock=clock), banner)
                    time.sleep(min(1.0, max(0.2, left)))

                if auth_failed_in_probe or exhausted:
                    break
                restarted_after_cooldown = True
        finally:
            stopped = stop.is_set()

            def _finish():
                self.pipeline_active = False
                self._set_running(False)
                phase = t("free_phase_stopped") if stopped else t("free_phase_done")
                msg = (t("free_pipeline_stopped", claimed=self._free_session_claimed, skipped=self._free_session_skipped)
                       if stopped else t("free_pipeline_finished", claimed=self._free_session_claimed, skipped=self._free_session_skipped))
                self.free_card_vars["free_card_phase"].set(phase)
                self.free_status_var.set(msg)
                self._append(msg)
                self._append(t("steam_installed_log_hint"))
                self.status.set(msg)
            ui(_finish)

    def on_cleanup_steam(self) -> None:
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is not None or self.pipeline_active:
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
        if self.scheduler is not None or self.pipeline_active:
            if not messagebox.askyesno(self.t("title"), self.t("confirm_quit")):
                return
            self.status.set(self.t("stopping"))
            self.root.update_idletasks()
            self.pipeline_stop.set()
            if self.scheduler is not None:
                self.scheduler.stop()
            if self._pipeline_thread is not None and self._pipeline_thread.is_alive():
                self._pipeline_thread.join(timeout=5)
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
        self._sync_free_vars_to_settings()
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
