"""Tkinter user interface. Start with start.bat or ``python -m steam_idle.app``."""

from __future__ import annotations

import collections
import ctypes
import gc
import os
import queue
import random
import re
import ssl
import sqlite3
import subprocess
import tempfile
import sys
import threading
import time
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog, font as tkfont
from tkinter import messagebox, scrolledtext, simpledialog, ttk
from typing import Callable, Iterable, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "steam_idle"  # noqa: A001

from . import __version__, cache_manager, cache_store, config as cfg, safe_store
from .achievement_view import (RESULTS_OK, apply_percentages, fetch_global_percentages, format_unlock_time,
                               plan_changes, run_worker, summary)
from .cleanup import cleanup_steam_leftovers, restart_steam, steam_is_running
from .config import (ACH_ORDER_MODES, ACH_ORDER_PROGRESS, ACH_ORDER_RANDOM, FREE_WINDOW_LIMIT_MAX, PT_ORDER_LEAST_LEFT,
                     PT_ORDER_MODES,
                     PT_ORDER_RANDOM, ROOT, STEAM_PARALLEL_LIMIT, normalize_playtime_order,
                     STORAGE_APPDATA, STORAGE_CUSTOM, STORAGE_DOCUMENTS, STORAGE_LOCAL, STORAGE_MODES,
                     Settings, load_done, load_settings, normalize_achievements_order, parse_excluded,
                     save_done, save_settings)
from .debug_log import (LOG_ALL, LOG_IMPORTANT, LOG_LEVELS, LOG_OFF, LVL_DEBUG, LVL_ERROR, LVL_INFO, LVL_WARN,
                        LOG_ROTATE_KEEP_MAX, LOG_ROTATE_MB_MAX, clamp_rotate_keep, clamp_rotate_mb,
                        dlog_debug, dlog_error, dlog_info, dlog_warn, format_file_size, format_settings_summary,
                        get_logger, normalize_log_level)
from .store_userdata import (PRE_BASE_GAME, PRE_UNAVAILABLE, AppDetailsCache, UserData,
                             USERDATA_TTL_SECONDS, base_appid_from_reason, base_game_is_free,
                             cost_filter_reason, paid_reason, fetch_appdetails, fetch_store_parent,
                             fetch_userdata, list_filter_reason, precheck_reason)
from .eta import (CONF_EXACT, CONF_LEARNING, CONF_PRECISE, CONF_ROUGH, EtaEstimate, EtaStats, FreeInflow,
                  achievements_load, estimate_total_eta, free_load, playtime_load,
                  estimate_achievements_eta, estimate_free_eta,
                  estimate_playtime_eta, estimate_scan_eta, format_eta_duration, format_eta_finish,
                  load_eta_stats, save_eta_stats)
from .freepackages import (CLAIM_AUTH_ERROR, CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_ERROR, CLAIM_OFFLINE,
                           CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_SKIPPED, DEFAULT_BATCH_SIZE,
                           DEFAULT_COOLDOWN_MINUTES, DEFAULT_COOLDOWN_PROBE_SECONDS, DEFAULT_MAX_ITEM_REJECTIONS,
                           DEFAULT_REQUEST_DELAY, SKIP_CAT_BASE_GAME, SKIP_CAT_MANUAL, SKIP_CAT_NO_FREE_SUB,
                           SKIP_CAT_OTHER, SKIP_CAT_OWNED, SKIP_CAT_PAID, SKIP_CAT_REJECTED, SORT_MOST_ACHIEVEMENTS,
                           RETRY_ALL_CATEGORIES,
                           STATUS_TAB_ALL, STATUS_TAB_CLAIMED, STATUS_TAB_OPEN, STATUS_TAB_SKIPPED,
                           STATUS_TABS, VIEW_SORTS, count_status_tabs, filter_status_tab,
                           normalize_store_sort, normalize_view_sort, scan_sort_for, sort_view_entries, sort_view_items,
                           STEAM_FREE_HOURLY_LIMIT, BatchClaimStats, ClaimedHistory, FreeItem, FreePackageCache,
                           FreePackagesError, FreeSearchFilter, SkippedEntry, SteamWebSession,
                           achievement_potential, apply_cached_achievements, base_not_added_reason, claim_free_batch, claim_free_license, join_playtest,
                           PLAYTEST_GRANTED, PLAYTEST_GRANTED_TEXT, PLAYTEST_REQUESTED_TEXT,
                           collect_store_candidates, load_claimed, load_free_cache,
                           parse_subid_import, preset_filter, probe_cooldown_ready, resolve_free_subid, no_free_sub_detail, store_page_reason,
                           save_claimed, save_free_cache, search_free_store_page, sort_free_items,
                           stream_all_kinds, cached_kinds_view, rewalk_free_searches, verify_session, internet_available,
                           wait_for_internet)
from .i18n import AUTO_LANGUAGE_LABEL, LANGUAGE_NAMES, TEXTS, Translator, decimal_comma, steam_language
from .library import (KIND_FAMILY, KIND_FREE, Game, LibraryError, apply_achievement_progress, fetch_achievement_progress,
                      fetch_library, find_steam_folder, own_appids, read_owned_package_ids, read_packageinfo)
from .progress import (ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_OPEN, ACH_TABS, achievement_tab_of, checked_appids,
                       count_achievement_tabs, filter_achievement_tab, without_protected,
                       ROW_CHECKED, ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS, ROW_OPEN,
                       ROW_RUNNING, ROW_WAITING, build_achievement_view, build_view)
from .scheduler import (MODE_ACHIEVEMENTS, MODE_IDLE, SKIP_DONE, SKIP_EXCLUDED, SKIP_NO_STATS, SKIP_PLAYTIME,
                        Job, Scheduler, Snapshot, SteamSlotPool, is_endless_mode, run_seconds,
                        select_achievement_games, select_games)
from .steam_login import LoginCaptureResult, capture_steam_login, clear_login_profile, refresh_steam_cookies_headless
from .steamworks import SteamworksError, find_dll
from .virtual_table import VirtualTable
from .accounts_ui import AccountsMixin
from .events_ui import EventsMixin
from .collections_window import CollectionsWindowMixin
from .free_filter_tab import FreeFilterMixin
from .store_search_tab import StoreSearchTabMixin
from .server_mode_ui import ServerModeMixin
from .changelog_ui import ChangelogFrame, UpdateOptionsMixin
from .slot_share_ui import SlotShareMixin
from .family_ui import FamilyMixin
from .unlock_pacing_ui import UnlockPacingMixin
from .beat_times_ui import BeatTimesMixin
from . import handoff, self_update, update_tools
from . import account_switch, ach_extras, ai_connect, ai_server, autostart, beat_times, catalog, ludusavi, save_browser, save_editor, slot_share, stats_editor, unlock_pacing, tray, tray_panel, window_memory, card_farming, cheat_window, game_cheats, profile_features, collections_tidy, dialog_place, free_watch, other_device, play_detect, key_redeem, license_cleanup, market, market_window, mcp_core, mcp_setup, price_target, purchase_result, qr, refund_guard, remote_server, remote_tls, savegames, schedule, stats_dashboard, storage, updater, wheel_scope, window_choice, wishlist

# Emergency brake for silent session renewals inside the Free Packages pipeline
RENEW_BRAKE_MAX = 3
RENEW_BRAKE_WINDOW = 600.0  # seconds

# Colours inspired by the Steam client
BG = "#171a21"
PANEL = "#1b2838"
CARD = "#22344a"
FIELD = "#32465e"
ACCENT = "#66c0f4"
GREEN = "#a4d007"
AMBER = "#f0b429"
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


def _hex_to_colorref(color: str) -> int:
    """Convert ``#RRGGBB`` to a Windows GDI ``COLORREF`` (``0x00BBGGRR``)."""
    raw = color.strip().lstrip("#")
    r = int(raw[0:2], 16)
    g = int(raw[2:4], 16)
    b = int(raw[4:6], 16)
    return (b << 16) | (g << 8) | r


def enable_windows_dpi_awareness() -> bool:
    """Enable Per-Monitor V2 DPI awareness on Windows before creating ``tk.Tk()``.

    Prevents blurry DWM bitmap scaling on 4K/HiDPI displays and eliminates the
    Windows 10/11 mixed-DPI maximized top-right corner hit-test bug where
    clicking the close (X) button can click through to a maximized window behind.
    """
    if sys.platform != "win32":
        return False
    try:
        user32 = ctypes.windll.user32  # type: ignore[attr-defined]
        # DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2 = (DPI_AWARENESS_CONTEXT)-4
        user32.SetProcessDpiAwarenessContext.argtypes = [ctypes.c_void_p]
        user32.SetProcessDpiAwarenessContext.restype = ctypes.c_bool
        if user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4)):
            return True
    except Exception:
        pass
    try:
        # PROCESS_PER_MONITOR_DPI_AWARE = 2 (Windows 8.1+)
        if ctypes.windll.shcore.SetProcessDpiAwareness(2) == 0:  # type: ignore[attr-defined]
            return True
    except Exception:
        pass
    try:
        return bool(ctypes.windll.user32.SetProcessDPIAware())  # type: ignore[attr-defined]
    except Exception:
        return False


def get_ui_scale(win: tk.Misc) -> float:
    """Return the Windows DPI scale factor (e.g. 1.25 at 125 % DPI), or 1.0 elsewhere."""
    if sys.platform != "win32":
        return 1.0
    try:
        win.update_idletasks()
        wid = win.winfo_id()
        hwnd = ctypes.windll.user32.GetParent(wid) or wid  # type: ignore[attr-defined]
        dpi = int(ctypes.windll.user32.GetDpiForWindow(hwnd))  # type: ignore[attr-defined]
        if dpi >= 96:
            return max(1.0, min(3.0, dpi / 96.0))
    except Exception:
        pass
    return 1.0


def apply_dark_titlebar(win: tk.Misc) -> bool:
    """Force a dark Windows 10/11 titlebar that stays dark even when the window loses focus."""
    if sys.platform != "win32":
        return False
    try:
        win.update_idletasks()
        wid = win.winfo_id()
        hwnd = ctypes.windll.user32.GetParent(wid) or wid  # type: ignore[attr-defined]
        if not hwnd:
            return False
        dwmapi = ctypes.windll.dwmapi  # type: ignore[attr-defined]
        dark = ctypes.c_int(1)
        # DWMWA_USE_IMMERSIVE_DARK_MODE (20 on Win10 20H1+/Win11, 19 on older Win10)
        for attr in (20, 19):
            dwmapi.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(dark), ctypes.sizeof(dark))
        # Win11 explicit caption/text/border colours keep the top bar dark even when unfocused!
        caption = ctypes.c_int(_hex_to_colorref(BG))
        text_col = ctypes.c_int(_hex_to_colorref(TEXT))
        border_col = ctypes.c_int(_hex_to_colorref(CARD))
        dwmapi.DwmSetWindowAttribute(hwnd, 35, ctypes.byref(caption), ctypes.sizeof(caption))     # DWMWA_CAPTION_COLOR
        dwmapi.DwmSetWindowAttribute(hwnd, 36, ctypes.byref(text_col), ctypes.sizeof(text_col))   # DWMWA_TEXT_COLOR
        dwmapi.DwmSetWindowAttribute(hwnd, 34, ctypes.byref(border_col), ctypes.sizeof(border_col))  # DWMWA_BORDER_COLOR
        return True
    except Exception:
        return False


def apply_theme(root: tk.Tk) -> ttk.Style:
    style = ttk.Style(root)
    try:
        style.theme_use("clam")  # the only built-in theme that accepts custom colours everywhere
    except tk.TclError:
        pass
    root.configure(bg=BG)
    if sys.platform == "win32":
        base = ("Segoe UI", 10)
    elif sys.platform == "darwin":
        base = ("Helvetica Neue", 11)
    else:
        base = ("DejaVu Sans", 10)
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
    style.configure("Warn.TLabel", background=PANEL, foreground="#ffb84d", font=(family, 9, "bold"))
    style.configure("Danger.TLabel", background=PANEL, foreground=RED, font=(family, 9, "bold"))
    style.configure("Header.TLabel", background=BG, foreground=TEXT, font=(family, 16, "bold"))
    style.configure("HeaderMuted.TLabel", background=BG, foreground=MUTED)
    style.configure("Section.TLabel", background=PANEL, foreground=TEXT, font=(family, 11, "bold"))
    style.configure("CardTitle.TLabel", background=CARD, foreground=MUTED, font=(family, 9))
    style.configure("CardValue.TLabel", background=CARD, foreground=TEXT, font=(family, 18, "bold"))
    style.configure("CardSub.TLabel", background=CARD, foreground=ACCENT, font=(family, 8))
    style.configure("MiniCardTitle.TLabel", background=CARD, foreground=MUTED, font=(family, 8))
    style.configure("MiniCardValue.TLabel", background=CARD, foreground=TEXT, font=(family, 13, "bold"))
    style.configure("MiniCardSub.TLabel", background=CARD, foreground=ACCENT, font=(family, 8))
    style.configure("MiniCardLink.TLabel", background=CARD, foreground=ACCENT, font=(family, 8, "underline"))
    style.configure("MiniCardLinkHover.TLabel", background=CARD, foreground="#9ad9ff", font=(family, 8, "underline"))
    style.configure("Pill.TLabel", background=CARD, foreground=TEXT, padding=(12, 4), font=(family, 10, "bold"))
    style.configure("PillRun.TLabel", background=GREEN, foreground=BG, padding=(12, 4), font=(family, 10, "bold"))
    style.configure("PillStandby.TLabel", background="#e0a82e", foreground=BG, padding=(12, 4), font=(family, 10, "bold"))
    style.configure("PillWarn.TLabel", background=RED, foreground="white", padding=(12, 4), font=(family, 10, "bold"))
    style.configure("Status.TLabel", background=BG, foreground=MUTED, padding=(12, 4))
    style.configure("TLabelframe", background=PANEL, bordercolor=CARD)
    style.configure("TLabelframe.Label", background=PANEL, foreground=ACCENT, font=(family, 10, "bold"))
    style.configure("TCheckbutton", background=PANEL, foreground=TEXT)
    style.map("TCheckbutton", background=[("active", PANEL)], indicatorcolor=[("selected", ACCENT), ("!selected", FIELD)])
    # v3.7.7: clam draws the chosen radio button as a dark ring and the others as white discs, so
    # "in einer Datei" looked unchosen. Chosen = accent disc with a dark dot, the rest = dark disc.
    style.configure("TRadiobutton", background=PANEL, foreground=TEXT, indicatorbackground=FIELD,
                    indicatorforeground=FIELD, upperbordercolor=MUTED, lowerbordercolor=MUTED)
    style.map("TRadiobutton", background=[("active", PANEL)],
              indicatorbackground=[("selected", ACCENT), ("!selected", FIELD)],
              indicatorforeground=[("selected", BG), ("!selected", FIELD)],
              upperbordercolor=[("selected", ACCENT)], lowerbordercolor=[("selected", ACCENT)])
    style.configure("TEntry", fieldbackground=FIELD, foreground=TEXT, insertcolor=TEXT, bordercolor=CARD)
    # Search box above each table column (VirtualTable column filters)
    style.configure("ColumnFilter.TEntry", fieldbackground=CARD, foreground=TEXT, insertcolor=TEXT,
                    bordercolor=PANEL, padding=(4, 1))
    style.configure("ColumnFilterHint.TEntry", fieldbackground=CARD, foreground=MUTED, insertcolor=TEXT,
                    bordercolor=PANEL, padding=(4, 1))
    style.configure("ColumnFilterActive.TEntry", fieldbackground="#1f3a55", foreground="#ffffff",
                    insertcolor=TEXT, bordercolor=ACCENT, padding=(4, 1))
    style.configure("TSpinbox", fieldbackground=FIELD, foreground=TEXT, insertcolor=TEXT, arrowcolor=TEXT,
                    background=CARD, bordercolor=CARD)
    style.configure("TCombobox", fieldbackground=FIELD, foreground=TEXT, arrowcolor=TEXT,
                    background=CARD, selectbackground=FIELD, selectforeground=TEXT)
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", FIELD), ("focus", FIELD)],
        foreground=[("readonly", TEXT), ("focus", TEXT)],
        selectbackground=[("readonly", FIELD), ("focus", FIELD), ("!focus", FIELD)],
        selectforeground=[("readonly", TEXT), ("focus", TEXT), ("!focus", TEXT)],
    )

    def _clear_combo_selection(event: tk.Event) -> None:
        w = event.widget
        try:
            w.selection_clear()
        except tk.TclError:
            pass

        def _finish_clear(widget=w) -> None:
            try:
                widget.selection_clear()
                if widget.master is not None:
                    widget.master.focus_set()
            except tk.TclError:
                pass

        try:
            w.after_idle(_finish_clear)
        except tk.TclError:
            pass

    root.bind_class("TCombobox", "<<ComboboxSelected>>", _clear_combo_selection, add="+")
    root.bind_class("TCombobox", "<FocusOut>", lambda e: e.widget.selection_clear(), add="+")
    if sys.platform == "win32":
        def _on_toplevel_map(event: tk.Event) -> None:
            w = event.widget
            if isinstance(w, (tk.Tk, tk.Toplevel)) and not getattr(w, "_dwm_dark_applied", False):
                w._dwm_dark_applied = True  # type: ignore[attr-defined]
                apply_dark_titlebar(w)

        root.bind_class("Tk", "<Map>", _on_toplevel_map, add="+")
        root.bind_class("Toplevel", "<Map>", _on_toplevel_map, add="+")
        apply_dark_titlebar(root)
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
    scale = get_ui_scale(root)
    style.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT,
                    rowheight=max(24, int(round(26 * scale))), borderwidth=0)
    style.map("Treeview", background=[("selected", "#2e5c8a")], foreground=[("selected", "#ffffff")])
    style.configure("Treeview.Heading", background=PANEL, foreground=MUTED, relief="flat", font=(family, 9, "bold"))
    style.map("Treeview.Heading", background=[("active", PANEL)])
    style.configure("Green.Horizontal.TProgressbar", background=GREEN, troughcolor=CARD, bordercolor=CARD,
                    lightcolor=GREEN, darkcolor=GREEN, thickness=14)
    # Permanent, wide (~19 px), high-contrast scrollbar that never auto-hides or blends into the panel
    style.configure(
        "Vertical.TScrollbar",
        background="#5a84ab",
        troughcolor="#12161d",
        arrowcolor=TEXT,
        bordercolor=PANEL,
        darkcolor="#476c8f",
        lightcolor="#74a3cc",
        gripcount=3,
        arrowsize=18,
        relief="flat",
    )
    style.map(
        "Vertical.TScrollbar",
        background=[("pressed", ACCENT), ("active", "#7cc7f4")],
        arrowcolor=[("pressed", BG), ("active", "#ffffff")],
    )
    return style


# v3.4.8: which settings group goes into which column, for 1, 2 and 3 columns.
# Fixed on purpose: a group never jumps to another column when something opens or closes.
SETTINGS_COLUMNS = {
    1: [["group_account", "accounts_group", "security_group", "group_run", "other_device_group", "schedule_group", "events_group", "group_library", "group_extras", "pace_group", "share_group", "family_group", "editor_group",
         "cache_group", "remote_group", "ai_group", "cli_group", "free_group_session", "free_group_pipeline"]],
    2: [["group_account", "accounts_group", "security_group", "group_run", "other_device_group", "schedule_group", "events_group", "group_library", "remote_group", "ai_group", "cli_group"],
        ["group_extras", "pace_group", "share_group", "family_group", "editor_group", "cache_group", "free_group_session", "free_group_pipeline"]],
    3: [["group_account", "accounts_group", "security_group", "group_run", "other_device_group", "schedule_group", "events_group"],
        ["group_library", "group_extras", "pace_group", "share_group", "family_group", "editor_group"],
        ["cache_group", "remote_group", "ai_group", "cli_group", "free_group_session", "free_group_pipeline"]],
}


def settings_columns_for(width: float) -> int:
    """Columns for the Settings tab at ``width`` pixels (measured at 96 dpi)."""
    if width >= 2100:
        return 3
    if width >= 1300:
        return 2
    return 1


class _QuietMessages:
    """Stands in for ``tkinter.messagebox`` while a phone command runs: nothing
    waits for a click on the PC, questions are answered "no" and the texts go
    back to the phone."""

    def __init__(self) -> None:
        self.messages: list[str] = []

    def _note(self, _title=None, message=None, **_kw) -> str:
        if message:
            self.messages.append(str(message).split("\n\n")[0].strip())
        return "ok"

    showinfo = showwarning = showerror = _note

    def _no(self, _title=None, message=None, **_kw) -> bool:
        self._note(_title, message)
        return False

    askyesno = askokcancel = askquestion = askretrycancel = _no

    def askyesnocancel(self, _title=None, message=None, **_kw):
        self._note(_title, message)
        return None




