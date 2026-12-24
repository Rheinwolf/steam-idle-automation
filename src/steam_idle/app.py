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

from . import __version__, cache_manager, cache_store, config as cfg, problems, safe_store
from .achievement_view import (RESULTS_OK, apply_percentages, fetch_global_percentages, format_unlock_time,
                               plan_changes, run_worker, summary as achievement_summary)
from .cleanup import cleanup_steam_leftovers, restart_steam, steam_is_running
from .config import (ACH_ORDER_MODES, ACH_ORDER_PROGRESS, ACH_ORDER_RANDOM, FREE_WINDOW_LIMIT_MAX, PT_ORDER_LEAST_LEFT,
                     PT_ORDER_MODES,
                     PT_ORDER_RANDOM, ROOT, STEAM_PARALLEL_LIMIT, normalize_playtime_order,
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
                      fetch_library, find_steam_folder, own_appids, read_owned_package_ids, read_packageinfo,
                      with_achievement_count)
from .progress import (ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_OPEN, ACH_TABS, PT_TABS, achievement_tab_of, checked_appids,
                       count_achievement_tabs, filter_achievement_tab, without_protected,
                       ROW_CHECKED, ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS, ROW_OPEN,
                       ROW_RUNNING, ROW_WAITING, build_achievement_view, build_view)
from .scheduler import (MODE_ACHIEVEMENTS, MODE_IDLE, SKIP_DONE, SKIP_EXCLUDED, SKIP_NO_STATS, SKIP_PLAYTIME,
                        Job, Scheduler, Snapshot, SteamSlotPool, is_endless_mode, note_hours, run_seconds,
                        select_achievement_games, select_games)
from .steam_login import LoginCaptureResult, capture_steam_login, clear_login_profile, refresh_steam_cookies_headless
from .steamworks import SteamworksError, find_dll
from .virtual_table import NOTE_TAG, VirtualTable
from .accounts_ui import AccountsMixin
from .ach_reach_ui import ReachMixin
from .events_ui import EventsMixin
from .phone_login_ui import PhoneLoginMixin
from .push_ui import PushMixin
from .relay_ui import RelayMixin
from .tripwire_ui import TripwireMixin
from .rank_ui import RankUiMixin
from .morning_ui import MorningMixin
from .rgb_ui import RgbMixin
from .collections_window import CollectionsWindowMixin
from .free_filter_tab import FreeFilterMixin
from .free_live import finds_first
from .free_live_tab import FreeLiveMixin
from .catalog_memory_ui import CatalogMemoryMixin
from .bundles_tab import BundlesTabMixin
from .start_order_ui import StartOrderMixin
from .store_search_tab import StoreSearchTabMixin
from .server_mode_ui import ServerModeMixin
from .changelog_ui import ChangelogFrame, UpdateOptionsMixin
from .version_back_ui import VersionBackMixin
from .update_auto_ui import AutoUpdateMixin
from .playlists_ui import PlaylistsMixin
from .slot_share_ui import SlotShareMixin
from .limit_watch_ui import LimitWatchMixin
from .stop_all_ui import StopAllMixin
from .family_ui import FamilyMixin
from .steam_packages_ui import SteamPackagesMixin
from .store_pictures_ui import StorePicturesMixin
from .folders_ui import FoldersMixin, finish_move
from .unlock_pacing_ui import UnlockPacingMixin
from .beat_times_ui import BeatTimesMixin
from . import claim_reason, handoff, login_pause, self_update, setup_live, update_auto, update_tools
from . import give_way
from . import account_switch, ach_extras, ai_connect, bundles, kept, ai_server, autostart, beat_times, button_rows, catalog, catalog_part, changelog, ludusavi, save_browser, save_editor, slot_share, stats_editor, unlock_pacing, tray, tray_panel, window_memory, card_farming, cheat_window, game_cheats, profile_features, collections_tidy, dialog_place, free_watch, inventory_tab, other_device, play_detect, playlists, key_redeem, license_cleanup, market, market_window, mcp_core, mcp_setup, price_target, purchase_result, qr, refund_guard, remote_details, remote_server, remote_tls, savegames, schedule, stats_dashboard, storage, updater, version_back, wheel_scope, window_choice, wishlist, licence, idle_review, play_history, review_open

POLL_SPARE_MS = 1500            # when a dialog holds the event pump, a second one starts after this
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
    style.configure("CardRow.TLabel", background=CARD, foreground=TEXT, font=(family, 9))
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
    1: [["group_account", "accounts_group", "security_group", "group_run", "stop_group", "other_device_group", "schedule_group", "events_group", "tripwire_group", "morning_group", "rgb_group", "rank_group", "group_library", "group_extras", "pace_group", "share_group", "family_group", "editor_group",
         "folders_group", "cache_group", "store_pictures_group", "remote_group", "push_group", "phone_login_group", "ai_group", "cli_group", "free_group_session", "free_group_pipeline"]],
    2: [["group_account", "accounts_group", "security_group", "group_run", "stop_group", "other_device_group", "schedule_group", "events_group", "tripwire_group", "morning_group", "rgb_group", "rank_group", "group_library", "remote_group", "push_group", "phone_login_group", "ai_group", "cli_group"],
        ["group_extras", "pace_group", "share_group", "family_group", "editor_group", "folders_group", "cache_group", "store_pictures_group", "free_group_session", "free_group_pipeline"]],
    3: [["group_account", "accounts_group", "security_group", "group_run", "stop_group", "other_device_group", "schedule_group", "events_group", "tripwire_group", "morning_group", "rgb_group", "rank_group"],
        ["group_library", "group_extras", "pace_group", "share_group", "family_group", "editor_group"],
        ["folders_group", "cache_group", "store_pictures_group", "remote_group", "push_group", "phone_login_group", "ai_group", "cli_group", "free_group_session", "free_group_pipeline"]],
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


class App(ReachMixin, UpdateOptionsMixin, AutoUpdateMixin, VersionBackMixin, AccountsMixin, EventsMixin, TripwireMixin, MorningMixin, RgbMixin, RankUiMixin, PushMixin, RelayMixin, PhoneLoginMixin, StoreSearchTabMixin, BundlesTabMixin, FreeFilterMixin, FreeLiveMixin, CollectionsWindowMixin, UnlockPacingMixin, BeatTimesMixin, FamilyMixin, StopAllMixin, StorePicturesMixin, SteamPackagesMixin, FoldersMixin, SlotShareMixin, LimitWatchMixin, PlaylistsMixin, ServerModeMixin, CatalogMemoryMixin, StartOrderMixin):
    _pt_random_seed: Optional[int] = None
    kept = kept.Library()       # v4.5.7: the list of the last time, only shown until Steam has answered
    _ach_protected_retry: frozenset[int] = frozenset()  # titles the user sent back via "Retry protected"

    @property
    def games(self) -> Optional[list[Game]]:
        return self.__dict__.get("_games_list")

    @games.setter
    def games(self, value: Optional[list[Game]]) -> None:
        # Every fresh library load re-reads the protected counts; keep the user's retry in force.
        self.__dict__["_games_list"] = without_protected(value, self._ach_protected_retry)
    _ach_status_tab: str = ACH_TAB_ALL  # set in __init__; class default keeps light-weight test doubles working
    _pt_status_tab: str = ACH_TAB_ALL

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        # Extra windows and message boxes open over the main window, on its monitor.
        dialog_place.install(root)
        migrated = cfg.ensure_data_dir()
        self.storage_mode = cfg.load_storage_choice()[0]
        try:    # v4.0.2: finish an account switch that a crash interrupted
            account_switch.ProfileStore(cfg.DATA_DIR).recover()
        except (OSError, ValueError) as exc:
            dlog_error("accounts", f"interrupted account switch could not be finished: {exc}")
        self.settings = load_settings()
        # v3.6.2: caches in a folder of their own; old ones in the data folder move there once
        cfg.set_log_dir(self.settings.log_dir)
        cfg.set_cache_dir(self.settings.cache_dir)
        moved_caches = cfg.move_cache_files(cfg.CACHE_DIR, [cfg.DATA_DIR, cfg.default_cache_dir()])
        # v3.7.4: all caches in steam_cache.db – or only in RAM ("nothing on the disk")
        cache_store.set_memory_only(self.settings.cache_storage == cache_manager.STORAGE_MEMORY)
        catalog_part.configure(self.settings)
        self._dlog = get_logger()
        self._show_debug_in_window_flag = False
        self._sync_log_secrets()
        self._dlog.install_exception_hooks(self.root)
        header_extra = (
            [f"Settings: {format_settings_summary(self.settings)}"]
            if self.settings.debug_log_level == LOG_ALL else []
        )
        self._dlog.configure(
            path=cfg.LOG_FILE,
            level=self.settings.debug_log_level,
            start_session=True,
            header_lines=header_extra,
            app_version=__version__,
            storage_mode=self.storage_mode,
        )
        self._dlog.set_rotation(self.settings.log_rotate_mb, self.settings.log_keep_files)
        play_history.start_for(self.settings)
        self.t = Translator(self.settings.language)
        purchase_result.set_message_language(self.t.language)
        self.done = load_done()
        self.ach_done = load_done(cfg.ACHIEVEMENTS_DONE_FILE)
        self.games: Optional[list[Game]] = None
        self.ach_rates = ach_extras.Runner(lambda: cfg.CACHE_DIR / ach_extras.CACHE_FILE)
        # Shared 32-slot Steam process pool across independent Playtime & Achievements runners
        self.slot_pool = SteamSlotPool(STEAM_PARALLEL_LIMIT)
        self.card_farmer: Optional[card_farming.CardFarmer] = None
        self._card_win: Optional[tk.Toplevel] = None
        self._card_ui_hook = None
        self._play_detector = play_detect.PlayDetector()
        self._limit_init()
        self._play_next_check = 0.0
        self._ff_init()   # v3.9.4: Free Packages fine filter + pause while playing
        self._fl_init()   # v4.2.7: new free packages from Steam's list of changes
        self._events_init()
        self._push_init()
        self._relay_init()
        self._phone_login_init()
        self._tripwire_init()
        self._morning_init()
        self._rgb_init()
        self._stop_init()
        self._spic_init()
        self._pkgs_init()
        self._folders_init()
        self._other_watch = other_device.Watcher()
        self._other_prober = other_device.Prober(
            community=self._community_opener,
            memory=other_device.OwnMemory(path=lambda: cfg.DATA_DIR / other_device.OWN_FILE_NAME))
        self._other_next_check = 0.0
        self._other_busy = False
        self._other_blind = ""          # last "cannot detect" reason written into the log
        self._other_renew_at = 0.0
        # v3.8.1: idle schedules
        self._schedule_watcher = schedule.ScheduleWatcher()
        self._schedule_paused: set[str] = set()
        self._schedule_next_check = time.monotonic() + 20.0  # let an autostart resume first
        self._schedule_first = True
        self.playtime_scheduler: Optional[Scheduler] = None
        self.playtime_snapshot: Optional[Snapshot] = None
        self._rank_init()
        self.ach_scheduler: Optional[Scheduler] = None
        self.ach_snapshot: Optional[Snapshot] = None
        self._pipeline_owns_playtime = False
        self._pipeline_owns_ach = False
        self._run_status: dict[str, tuple[int, int, int]] = {}  # run -> (running, done, total), for the status line
        self.session_hours: dict[int, float] = {}  # hours reached by runs that ended since the library was loaded
        self.session_unlocked: dict[int, int] = {}   # achievements reached by ended runs, never added up
        self.session_ach_totals: dict[int, int] = {}
        self.view_mode = "playtime"  # "playtime" | "achievements" | "free"
        self._ach_random_seed = random.randrange(1, 2**31)
        self._pt_random_seed = random.randrange(1, 2**31)
        self.loading = False
        self.ach_loading = False
        # v3.5.2: which games count on the Steam profile (cache + background scan)
        self._profile_cache: Optional[profile_features.ProfileFeaturesCache] = None
        self._profile_statuses: dict[int, str] = {}
        self._reach_init()
        self._profile_scan: Optional[profile_features.ScanProgress] = None
        self._profile_scan_running = False
        self._profile_scan_stop = False
        self._profile_scan_gen = 0             # v3.5.6: bumped by "start over", old scans are ignored
        self._profile_status_var: Optional[tk.StringVar] = None
        self._profile_scan_again = False       # v3.6.2: the catalog grew while a scan ran
        self._catalog: Optional[catalog.SteamCatalog] = None   # v3.6.2: whole Steam catalog
        self._coll_store: dict[int, catalog.CatalogApp] = {}   # v3.9.6: store facts for the collection rules
        self._catalog_prog: Optional[catalog.CatalogProgress] = None
        self._catalog_loader: Optional[tuple[threading.Thread, Path, dict]] = None   # v3.9.9: reading it right now
        self._catalog_waiters: list = []
        self._catalog_running = False
        self._catalog_stop = False
        self._catalog_gen = 0
        self._catalog_status_var: Optional[tk.StringVar] = None
        self._library_gen = 0
        self._library_at = 0.0             # v4.4.7: when the library was read last
        self._start_wishes: dict[str, bool] = {}   # modes whose start still waits for the library
        self._ach_waiters: list = []
        self._takeover_running: dict[str, int] = {}
        self._pending_load_callbacks: list[tuple] = []
        self._next_auto_refresh_at = 0.0
        self._free_claim_refresh_at = 0.0
        self._free_watch_busy = False
        self._free_watch_state = free_watch.load_watch_state(cfg.FREE_WATCH_FILE)
        self._realtime_claimed_games: dict[int, Game] = {}
        self._realtime_feed_after_id: Optional[str] = None
        self._closing = False
        self._playtime_was_standby = False
        self._ach_was_standby = False
        self.pipeline_active = False
        self._free_rest: Optional[dict] = None     # the running wait for Steam's limit, see handoff.free_note
        self.pipeline_stop = threading.Event()
        self._pipeline_thread: Optional[threading.Thread] = None
        self._login_active = False
        self._login_stop = threading.Event()
        self._login_thread: Optional[threading.Thread] = None
        self._free_lock = threading.Lock()
        self._claimed_lock = threading.Lock()
        self._manual_skip_overlay: dict[str, Optional[SkippedEntry]] = {}
        self._single_claim_keys: set[str] = set()
        self._eta_lock = threading.Lock()
        self.eta_stats: EtaStats = load_eta_stats(cfg.ETA_STATS_FILE)
        self._free_eta_last_tick: Optional[float] = None
        self._free_login_wait = False     # v4.4.3: Free Packages waits for a new Steam sign-in
        self._free_run_session: Optional[SteamWebSession] = None     # what the running claimer signs in with
        self._early_renewal = login_pause.EarlyRenewal()
        self._free_eta_last_save = time.monotonic()
        self._free_scan_started_at = 0.0
        self._free_last_open_count = 0
        self._free_open_ach_share = 1.0
        self._free_open_avg_ach = 12.0
        self._free_last_eta: Optional[EtaEstimate] = None
        self._activity_last_tick: Optional[float] = None
        self._eta_tip_texts: dict[str, str] = {"main": "", "free": ""}
        self._free_cache: FreePackageCache = load_free_cache(cfg.FREE_CACHE_FILE)
        self._free_imported_subids: list[int] = []
        self._free_catalog_items: list[FreeItem] = []
        self._free_item_states: dict[str, tuple[str, str]] = {}
        self._steam_owned_cache: Optional[tuple[float, set[int], set[int]]] = None
        self._store_userdata: Optional[UserData] = None
        self._appdetails_cache: Optional[AppDetailsCache] = None
        self._claimed_hist_cache: Optional[tuple[float, ClaimedHistory]] = None
        self._free_scan_active = False
        self._free_scan_stop = threading.Event()
        self._free_scan_thread: Optional[threading.Thread] = None
        self._free_scan_complete = False
        self._free_render_pending = False
        self._free_last_render = 0.0
        self._free_total_matches = 0
        self._free_session_claimed = 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
        self.events: "queue.Queue[tuple]" = queue.Queue()
        self._remote_log_lines: "collections.deque[str]" = collections.deque(maxlen=1000)
        self._remote_server: Optional[remote_server.RemoteServer] = None
        self._remote_error = ""
        self._free_all_entries: list[tuple] = []
        self.vars: dict[str, tk.Variable] = {}
        self._build()
        self._dlog.add_listener(self._on_dlog_entry)
        if migrated:
            self._append(self.t("storage_migrated", path=str(cfg.DATA_DIR), files=", ".join(migrated)))
        if moved_caches:
            self._append(self.t("cache_dir_moved", path=str(cfg.CACHE_DIR), files=", ".join(moved_caches)))
        self._so_init()     # v4.4.7: sign-in, catalog and profile check come after the overview
        self.root.after(cache_manager.TICK_SECONDS * 1000, self._cache_tick)   # v3.7.4: cache rules
        self.root.protocol("WM_DELETE_WINDOW", self.on_window_close)
        self._window_init()
        self._tray_sync()
        if not self.settings.validate():
            self._load_library(lambda games: None)  # works both with API key and in local Steam mode
        else:
            self.tabs.select(self.settings_tab)
        self.root.after(200, self._poll)
        self.root.after(REFRESH_MS, self._tick)
        self.root.after(800, self._report_storage_recovery)
        self._self_update_init()
        if self.settings.remote_enabled:
            self.root.after(300, self._remote_start)
        if self.settings.ai_enabled:
            self.root.after(400, self._ai_start)
        self.root.after(600, self._control_begin)   # v3.9.8: command line
        self._autostart_begin()

    # -- layout --------------------------------------------------------------
    def _build(self) -> None:
        t = self.t
        self._ui_scale = get_ui_scale(self.root)
        px = lambda n: max(1, int(round(n * self._ui_scale)))
        self.root.title(f"{t('title')} v{__version__} ({updater.EDITION})")
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        w = min(px(1040), max(960, sw - 80))
        h = min(px(750), max(620, sh - 100))
        self.root.geometry(f"{w}x{h}")
        self.root.minsize(min(px(960), w), min(px(620), h))

        header = ttk.Frame(self.root, style="Root.TFrame", padding=(16, 12, 16, 4))
        header.pack(fill="x")
        ttk.Label(header, text="🎮  " + t("title"), style="Header.TLabel").pack(side="left")
        ttk.Label(header, text=f"  v{__version__} ({updater.EDITION})", style="HeaderMuted.TLabel").pack(side="left", pady=(6, 0))
        self.pill = ttk.Label(header, text=t("pill_idle"), style="Pill.TLabel")
        self.pill.pack(side="right")
        self._build_stop_buttons(header)
        # v3.6.8: appears once a new version is downloaded and can be switched to with one click
        self.btn_update_ready = ttk.Button(header, text="", style="Accent.TButton",
                                           command=self._on_update_ready_click)

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True)
        self.dashboard_tab = ttk.Frame(self.tabs, padding=14)
        self.settings_tab = ttk.Frame(self.tabs, padding=14)
        self.log_tab = ttk.Frame(self.tabs, padding=14)
        self.stats_tab = ttk.Frame(self.tabs, padding=14)
        self.savetab_tab = ttk.Frame(self.tabs, padding=14)
        self.store_search_tab = ttk.Frame(self.tabs, padding=14)   # v3.9.2
        self.tabs.add(self.dashboard_tab, text=t("tab_dashboard"))
        self.tabs.add(self.stats_tab, text=t("tab_stats"))
        self.tabs.add(self.savetab_tab, text=t("svt_tab"))
        self.tabs.add(self.store_search_tab, text=t("ss_tab"))
        self.inventory_frame = ttk.Frame(self.tabs, padding=14)     # v4.3.6
        self.tabs.add(self.inventory_frame, text=t("mk_tab_items"))
        self.tabs.add(self.settings_tab, text=t("tab_settings"))
        self.tabs.add(self.log_tab, text=t("tab_log"))
        self._build_dashboard(self.dashboard_tab)
        self._build_stats(self.stats_tab)
        self._build_savetab(self.savetab_tab)
        self._build_store_search(self.store_search_tab)
        self.inventory_page = inventory_tab.InventoryTab(self, self.inventory_frame)
        self._build_settings(self.settings_tab)
        self._build_log(self.log_tab)
        self.tabs.bind("<<NotebookTabChanged>>", lambda _e: self._on_tab_changed(), add="+")

        self.status = tk.StringVar(value=t("idle"))
        ttk.Label(self.root, textvariable=self.status, style="Status.TLabel", anchor="w").pack(
            side="bottom", fill="x", before=self.tabs)     # before: tall pages pushed the line out of the window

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
                                    ("test", self.on_test, "Compact.TButton"),
                                    ("cards_open", self._open_card_farming, "Compact.TButton"),
                                    ("mk_open", lambda: market_window.open_market(self), "Compact.TButton")):
            self.btn[key] = ttk.Button(self.lib_actions, text=t(key), command=command, style=style)
            self.btn[key].pack(side="left", padx=(0, 6))
        self.btn["stop"].state(["disabled"])
        self.lib_actions.pack(side="left", fill="x", expand=True)
        button_rows.wrap(self.lib_actions)

        # Left action bar for Free Packages sub-view (independent Start / Stop + Live ALL Streamer)
        self.free_actions = ttk.Frame(top_bar)
        self.btn_free_start = ttk.Button(self.free_actions, text=t("free_start"), style="CompactAccent.TButton",
                                         command=self.on_start_pipeline)
        self.btn_free_start.pack(side="left", padx=(0, 6))
        self.btn_free_stop = ttk.Button(self.free_actions, text=t("free_stop"), style="CompactDanger.TButton",
                                        command=self.on_stop_free)
        self.btn_free_stop.pack(side="left", padx=(0, 6))
        self.btn_free_stop.state(["disabled"])
        self.btn_free_preview = ttk.Button(self.free_actions, text=t("free_preview_btn"), style="Compact.TButton",
                                           command=self.on_free_preview)
        self.btn_free_preview.pack(side="left", padx=(0, 6))
        self.btn_free_rescan = ttk.Button(self.free_actions, text=t("free_rescan_btn"), style="Compact.TButton",
                                          command=self.on_free_rescan)
        self.btn_free_rescan.pack(side="left", padx=(0, 6))
        self.btn_free_import = ttk.Button(self.free_actions, text=t("free_import_btn"), style="Compact.TButton",
                                          command=self.on_free_import_dialog)
        self.btn_free_import.pack(side="left")
        button_rows.wrap(self.free_actions)

        # v3.5.0: one total ETA for all three modes together (visible in every view)
        total = ttk.Frame(tab, style="Card.TFrame", padding=(12, 5))
        total.pack(fill="x", pady=(8, 0))
        self.total_eta_var = tk.StringVar(value="–")
        self.total_eta_sub = tk.StringVar(value="")
        total_widgets = [
            ttk.Label(total, text="🧮 " + t("total_eta_title").upper(), style="MiniCardTitle.TLabel"),
            ttk.Label(total, textvariable=self.total_eta_var, style="MiniCardValue.TLabel"),
            ttk.Label(total, textvariable=self.total_eta_sub, style="MiniCardSub.TLabel"),
        ]
        for i, w in enumerate(total_widgets):
            w.pack(side="left", padx=(0 if i == 0 else 12, 0))
        self.total_eta_frame = total
        self._attach_eta_tip([total, *total_widgets], "total")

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
        self.card_eta_sub = tk.StringVar(value="")
        for i, key in enumerate(("card_running", "card_queue", "card_done", "card_remaining")):
            cards.columnconfigure(i, weight=1, uniform="cards")
            card = ttk.Frame(cards, style="Card.TFrame", padding=(14, 8))
            card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 8, 0))
            if key == "card_done":
                ttk.Label(card, textvariable=self.card_done_title, style="CardTitle.TLabel").pack(anchor="w")
            else:
                ttk.Label(card, text=t(key).upper(), style="CardTitle.TLabel").pack(anchor="w")
            self.card_vars[key] = tk.StringVar(value="–")
            ttk.Label(card, textvariable=self.card_vars[key], style="CardValue.TLabel").pack(anchor="w")
            if key == "card_remaining":
                sub_lbl = ttk.Label(card, textvariable=self.card_eta_sub, style="CardSub.TLabel")
                sub_lbl.pack(anchor="w")
                self._attach_eta_tip([card, sub_lbl, *card.winfo_children()], "main")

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
        for key in ("include_games", "include_free", "include_apps", "include_family", "include_extra"):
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
        button_rows.wrap(filters)

        # Achievements-only ordering bar (shown directly above table in 🏆 Achievements view)
        self._ach_order_labels = {code: t("ach_order_" + code) for code in ACH_ORDER_MODES}
        cur_order = normalize_achievements_order(self.settings.achievements_order)
        self.vars["achievements_order"] = tk.StringVar(
            value=self._ach_order_labels.get(cur_order, self._ach_order_labels[ACH_ORDER_PROGRESS])
        )
        self.ach_order_bar = ttk.Frame(lib)
        # Status tabs (All / Open / Done / Checked (protected) / Skipped) like the Free Packages tabs.
        # They replace the separate "Show list" window of the Achievements mode.
        self._ach_tab_buttons: dict[str, ttk.Button] = {}
        for ach_tab in ACH_TABS:
            btn = ttk.Button(self.ach_order_bar, text=t(f"ach_tab_{ach_tab}", n="0"), style="Compact.TButton",
                             command=lambda tb=ach_tab: self._set_ach_status_tab(tb))
            btn.pack(side="left", padx=(0, 5))
            self._ach_tab_buttons[ach_tab] = btn
        # Like "Retry skipped ▾" in Free Packages, set apart from the tabs and without a count:
        # a menu that sends "Checked" titles back to Open. Shown only on that tab.
        self.btn_ach_retry_protected = ttk.Button(self.ach_order_bar, text=t("ach_retry_protected_btn"),
                                                  style="Compact.TButton", command=self._open_ach_retry_menu)
        # v3.6.3: achievements possible with every free package redeemed
        self.btn_ach_potential = ttk.Button(self.ach_order_bar, text=t("ach_pot_btn"), style="Compact.TButton",
                                            command=self.on_ach_potential)
        self.btn_ach_potential.pack(side="right")
        self._build_reach_button(self.ach_order_bar)
        self.ach_order_label = ttk.Label(self.ach_order_bar, text=t("achievements_order") + ":",
                                         style="Muted.TLabel")
        self.ach_order_label.pack(side="left", padx=(10, 0))
        self.ach_order_combo = ttk.Combobox(
            self.ach_order_bar,
            values=list(self._ach_order_labels.values()),
            width=40,
            textvariable=self.vars["achievements_order"],
            state="readonly",
        )
        self.ach_order_combo.pack(side="left", padx=(6, 8))
        self.ach_order_combo.bind("<<ComboboxSelected>>", lambda *_: self._on_ach_order_changed())
        self.btn_ach_reshuffle = ttk.Button(
            self.ach_order_bar,
            text=t("ach_order_reshuffle"),
            style="Compact.TButton",
            command=self.on_reshuffle_achievements,
        )
        self.ach_order_hint_lbl = ttk.Label(self.ach_order_bar, text=t("hint_ach_order"), style="Muted.TLabel")
        self._update_ach_order_controls()

        # Playtime ordering bar (shown directly above the table in ⏱ Playtime view)
        self._pt_order_labels = {code: t("pt_order_" + code) for code in PT_ORDER_MODES}
        cur_pt_order = normalize_playtime_order(self.settings.playtime_order)
        self.vars["playtime_order"] = tk.StringVar(
            value=self._pt_order_labels.get(cur_pt_order, self._pt_order_labels[PT_ORDER_LEAST_LEFT])
        )
        self.pt_order_bar = ttk.Frame(lib)
        # v4.5.3: the same status tabs as in the Achievements view
        self._pt_tab_buttons: dict[str, ttk.Button] = {}
        for pt_tab in PT_TABS:
            btn = ttk.Button(self.pt_order_bar, text=t(f"ach_tab_{pt_tab}", n="0"), style="Compact.TButton",
                             command=lambda tb=pt_tab: self._set_pt_status_tab(tb))
            btn.pack(side="left", padx=(0, 5))
            self._pt_tab_buttons[pt_tab] = btn
        # v4.5.1: whole library, paid games or a playlist
        self._build_playlist_bar(self.pt_order_bar).pack(side="left", padx=(10, 18))
        order_part = ttk.Frame(self.pt_order_bar)
        order_part.pack(side="left")
        button_rows.wrap(self.pt_order_bar)
        ttk.Label(order_part, text=t("playtime_order") + ":", style="Muted.TLabel").pack(side="left")
        self.pt_order_combo = ttk.Combobox(
            order_part,
            values=list(self._pt_order_labels.values()),
            width=36,
            textvariable=self.vars["playtime_order"],
            state="readonly",
        )
        self.pt_order_combo.pack(side="left", padx=(6, 8))
        self.pt_order_combo.bind("<<ComboboxSelected>>", lambda *_: self._on_pt_order_changed())
        self.btn_pt_reshuffle = ttk.Button(
            order_part,
            text=t("ach_order_reshuffle"),
            style="Compact.TButton",
            command=self.on_reshuffle_playtime,
        )
        self._update_pt_order_controls()

        self.lib_vtable: VirtualTable = VirtualTable(
            lib,
            columns=(
                ("name", t("col_name"), 310, "w", True),
                ("kind", t("col_kind"), 110, "w", False),
                ("played", t("col_played"), 110, "e", False),
                ("beat", t("col_beat"), 130, "e", False),
                ("progress", t("col_progress"), 195, "w", False),
                ("state", t("col_state"), 175, "w", False),
            ),
            height=10,
            row_height=max(24, int(round(26 * getattr(self, "_ui_scale", 1.0)))),
            selectmode="browse",
            on_activate=self._on_lib_row_activate,
            on_context_menu=self._on_lib_row_context_menu,
            column_filters=True,
            counter="place",
            filter_placeholder=self.t("col_filter_placeholder"),
        )
        self.lib_vtable.tag_configure("muted", foreground=MUTED)
        self.lib_vtable.tag_configure("running", foreground=GREEN)
        self.lib_vtable.tag_configure("checked", foreground="#7ea8cc")
        self.lib_vtable.tag_configure("done", foreground=ACCENT)
        self.lib_vtable.frame.pack(fill="both", expand=True)
        self.table = self.lib_vtable.tree
        self._beat_columns()
        if self.view_mode == "playtime":
            self.pt_order_bar.pack(fill="x", pady=(0, 6), before=self.lib_vtable.frame)
        # Before the table in the packing order: a low window shortens the table, not these lines.
        for key, gap in (("steam_installed_hint", 8), ("col_filter_hint", 6)):
            ttk.Label(lib, text=t(key), style="Muted.TLabel", wraplength=960, justify="left").pack(
                side="bottom", fill="x", pady=(gap, 0), before=self.lib_vtable.frame)

        # Body panel 2: Free Packages (compact overview + search/filter + live table)
        self.free_panel = ttk.Frame(tab)
        self._build_free_packages(self.free_panel)
        self._render()

    def _build_free_packages(self, panel: ttk.Frame) -> None:
        t, s = self.t, self.settings
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(5, weight=1)
        self._free_inner = panel
        self._free_status_tab = STATUS_TAB_ALL
        self._free_random_seed = int(time.time())

        # Compact 4 KPI cards with live sublines (Matches | Added/Skipped | Phase | Adaptive ETA)
        cards = ttk.Frame(panel)
        cards.grid(row=0, column=0, sticky="we", pady=(8, 6))
        self.free_card_vars: dict[str, tk.StringVar] = {}
        self.free_card_subs: dict[str, tk.StringVar] = {}
        for i, (key, default) in enumerate((
            ("free_card_matches", "–"),
            ("free_card_claimed", "0"),
            ("free_card_phase", t("free_phase_idle")),
            ("free_card_eta", "–"),
        )):
            cards.columnconfigure(i, weight=1, uniform="freecard")
            card = ttk.Frame(cards, style="Card.TFrame", padding=(10, 5))
            card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))
            title_lbl = ttk.Label(card, text=t(key).upper(), style="MiniCardTitle.TLabel")
            title_lbl.pack(anchor="w")
            self.free_card_vars[key] = tk.StringVar(value=default)
            value_lbl = ttk.Label(card, textvariable=self.free_card_vars[key], style="MiniCardValue.TLabel")
            value_lbl.pack(anchor="w")
            # Clickable numbers (like the Flutter app): Loaded → all, Added → added, ETA → open.
            tab_for_card = {"free_card_matches": STATUS_TAB_ALL, "free_card_claimed": STATUS_TAB_CLAIMED,
                            "free_card_eta": STATUS_TAB_OPEN}.get(key)
            if tab_for_card is not None:
                for w in (card, title_lbl, value_lbl):
                    w.configure(cursor="hand2")
                    w.bind("<Button-1>", lambda _e, tab=tab_for_card: self._set_free_status_tab(tab))
            self.free_card_subs[key] = tk.StringVar(value="")
            if key == "free_card_claimed":
                lbl_sub = ttk.Label(card, textvariable=self.free_card_subs[key],
                                    style="MiniCardLink.TLabel", cursor="hand2")
                lbl_sub.pack(anchor="w")
                lbl_sub.bind("<Button-1>", lambda _e: self._set_free_status_tab(STATUS_TAB_SKIPPED))
                lbl_sub.bind("<Enter>", lambda _e, w=lbl_sub: w.configure(style="MiniCardLinkHover.TLabel"))
                lbl_sub.bind("<Leave>", lambda _e, w=lbl_sub: w.configure(style="MiniCardLink.TLabel"))
                self.free_skipped_link_lbl = lbl_sub
            else:
                ttk.Label(card, textvariable=self.free_card_subs[key], style="MiniCardSub.TLabel").pack(anchor="w")
            if key == "free_card_eta":
                self._attach_eta_tip([card, *card.winfo_children()], "free")
        # Keep alias so existing updates to skipped count display cleanly under the Added card
        self.free_card_vars["free_card_skipped"] = self.free_card_subs["free_card_claimed"]
        self._refresh_skipped_card_count()

        # Compact progress header + session badge + Reset history & Settings shortcuts
        prog_hdr = ttk.Frame(panel)
        prog_hdr.grid(row=1, column=0, sticky="we", pady=(0, 2))
        ttk.Label(prog_hdr, text=t("free_overview_title"), style="Section.TLabel").pack(side="left")
        self.free_session_badge = tk.StringVar(value="")
        ttk.Label(prog_hdr, textvariable=self.free_session_badge, style="Hint.TLabel").pack(side="left", padx=(12, 0))
        ttk.Button(prog_hdr, text=t("free_open_settings_btn"), style="Compact.TButton",
                   command=self._open_free_settings).pack(side="right", padx=(6, 0))
        self.btn_free_clear = ttk.Button(prog_hdr, text=t("free_clear_history_btn"), style="Compact.TButton",
                                         command=self.on_free_clear_history)
        self.btn_free_clear.pack(side="right", padx=(6, 0))
        self.btn_free_login_top = ttk.Button(prog_hdr, text=t("free_mini_login_btn"), style="CompactAccent.TButton",
                                             command=self.on_steam_mini_login)
        self.btn_free_login_top.pack(side="right", padx=(6, 0))
        button_rows.wrap(prog_hdr)

        prog_box = ttk.Frame(panel)
        prog_box.grid(row=2, column=0, sticky="we", pady=(0, 6))
        prog_info_row = ttk.Frame(prog_box)
        prog_info_row.pack(fill="x", pady=(0, 2))
        self.free_range_var = tk.StringVar(value="")
        ttk.Label(prog_info_row, textvariable=self.free_range_var, style="Muted.TLabel").pack(side="left")
        self.free_progress_var = tk.StringVar(value="")
        ttk.Label(prog_info_row, textvariable=self.free_progress_var, style="Muted.TLabel").pack(side="right")
        self.free_bar = ttk.Progressbar(prog_box, style="Green.Horizontal.TProgressbar", maximum=1000)
        self.free_bar.pack(fill="x", pady=(0, 3))
        self.free_status_var = tk.StringVar(value=t("free_pipeline_hint"))
        self.free_status_lbl = ttk.Label(prog_box, textvariable=self.free_status_var, style="Hint.TLabel",
                                         wraplength=920, justify="left")
        self.free_status_lbl.pack(anchor="w")

        # Compact Search & Filter options (Session + Pipeline settings live in Settings tab)
        flt_grp = ttk.Labelframe(panel, text=t("free_group_filter"), padding=(8, 4))
        self._free_filter_box = flt_grp
        self._free_filter_hidden: Optional[list] = None    # the rows folded away, None = open
        self._free_filter_by_hand = False
        fold = ttk.Label(flt_grp, text="▾ " + t("free_group_filter"), style="Section.TLabel", cursor="hand2")
        fold.bind("<Button-1>", lambda _e: self._fold_free_filter(self._free_filter_hidden is None, by_hand=True))
        flt_grp.configure(labelwidget=fold)
        self._free_filter_title = fold
        # In a low window the filter would leave no room for the list: it folds up to one line there.
        panel.bind("<Configure>", lambda e: self._auto_fold_free_filter(e.height) if e.widget is panel else None, add="+")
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
            ("free_include_playtests", "free_type_playtests"),
        ):
            self.vars[attr] = tk.BooleanVar(value=getattr(s, attr))
            ttk.Checkbutton(types_row, text=t(label_key), variable=self.vars[attr],
                            command=self._update_free_filter_summary).pack(side="left", padx=(0, 8))
        types_row.grid(row=1, column=1, sticky="we", pady=1)
        button_rows.wrap(types_row)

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
        feat_row.grid(row=2, column=1, sticky="we", pady=1)
        button_rows.wrap(feat_row)

        search_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_search_term")).grid(row=3, column=0, sticky="w", padx=(0, 8), pady=1)
        self.vars["free_search_term"] = tk.StringVar(value=s.free_search_term)
        ttk.Entry(search_row, textvariable=self.vars["free_search_term"], width=20).pack(side="left", padx=(0, 10))
        ttk.Label(search_row, text=t("free_store_sort_by")).pack(side="left", padx=(0, 5))
        self._free_store_sort_map = {
            "": t("free_sort_relevance"),
            "Released_DESC": t("free_sort_newest"),
            "Reviews_DESC": t("free_sort_reviews"),
        }
        self.vars["free_store_sort_by"] = tk.StringVar(
            value=self._free_store_sort_map.get(normalize_store_sort(s.free_store_sort_by), t("free_sort_relevance"))
        )
        sort_combo = ttk.Combobox(search_row, textvariable=self.vars["free_store_sort_by"],
                                  values=list(self._free_store_sort_map.values()), width=20, state="readonly")
        sort_combo.pack(side="left")
        sort_combo.bind("<<ComboboxSelected>>", lambda *_: self._invalidate_free_queue())
        search_row.grid(row=3, column=1, sticky="we", pady=1)
        button_rows.wrap(search_row)

        check_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_checks")).grid(row=5, column=0, sticky="w", padx=(0, 8), pady=1)
        for attr, label_key in (
            ("free_owned_from_steam", "free_owned_from_steam"),
            ("free_precheck", "free_precheck"),
            ("free_skip_ignored", "free_skip_ignored"),
            ("free_only_wishlist", "free_only_wishlist"),
            ("free_only_promos", "free_only_promos"),
        ):
            self.vars[attr] = tk.BooleanVar(value=getattr(s, attr))
            ttk.Checkbutton(check_row, text=t(label_key), variable=self.vars[attr],
                            command=self._on_free_checks_changed).pack(side="left", padx=(0, 10))
        check_row.grid(row=5, column=1, sticky="we", pady=1)
        button_rows.wrap(check_row)

        # Watcher mode (#13): look for new limited-time giveaways every few hours
        watch_row = ttk.Frame(flt_grp)
        ttk.Label(flt_grp, text=t("free_watch")).grid(row=6, column=0, sticky="w", padx=(0, 8), pady=1)
        ttk.Label(watch_row, text=t("free_watch_every")).pack(side="left", padx=(0, 4))
        self.vars["free_watch_hours"] = tk.StringVar(value=str(s.free_watch_hours))
        watch_spin = ttk.Spinbox(watch_row, from_=0, to=free_watch.WATCH_HOURS_MAX, increment=1, width=5,
                                 textvariable=self.vars["free_watch_hours"], command=self._on_free_watch_changed)
        watch_spin.pack(side="left")
        watch_spin.bind("<FocusOut>", lambda *_: self._on_free_watch_changed())
        ttk.Label(watch_row, text=t("free_watch_hours_off")).pack(side="left", padx=(4, 10))
        self.vars["free_watch_claim"] = tk.BooleanVar(value=s.free_watch_claim)
        ttk.Checkbutton(watch_row, text=t("free_watch_claim"), variable=self.vars["free_watch_claim"],
                        command=self._on_free_watch_changed).pack(side="left", padx=(0, 10))
        ttk.Button(watch_row, text=t("free_watch_now"), style="Compact.TButton",
                   command=lambda: self._run_free_watch(manual=True)).pack(side="left", padx=(0, 10))
        self.vars["free_watch_status"] = tk.StringVar(value="")
        ttk.Label(watch_row, textvariable=self.vars["free_watch_status"], style="Muted.TLabel").pack(side="left")
        watch_row.grid(row=6, column=1, sticky="we", pady=1)
        button_rows.wrap(watch_row)
        self._update_free_watch_status()
        self._fl_build(flt_grp, 7)   # v4.2.7: live from Steam (rows 7 and 8)
        self._ff_build(flt_grp, 9)   # v3.9.4: rating, tags, languages, playtests, pause while playing

        self.vars["free_filter_summary"] = tk.StringVar(value="")
        self._free_filter_line = ttk.Label(flt_grp, textvariable=self.vars["free_filter_summary"],
                                           style="Muted.TLabel", wraplength=880, justify="left")
        self._free_filter_line.grid(row=4, column=0, columnspan=2, sticky="w", pady=(1, 0))
        self._update_free_filter_summary()

        # Status tabs (All / Open / Added / Skipped) + list order – same choices as the Flutter app
        view_row = ttk.Frame(panel)
        view_row.grid(row=4, column=0, sticky="we", pady=(0, 4))
        self._free_tab_buttons: dict[str, ttk.Button] = {}
        for tab in STATUS_TABS:
            btn = ttk.Button(view_row, text=t(f"free_tab_{tab}", n="0"), style="Compact.TButton",
                             command=lambda tb=tab: self._set_free_status_tab(tb))
            btn.pack(side="left", padx=(0, 5))
            self._free_tab_buttons[tab] = btn
        self._free_retry_btn = ttk.Button(view_row, text=t("free_skipped_retry_all"), style="Compact.TButton",
                                          command=self._open_free_retry_menu)
        self._free_retry_btn.pack(side="left", padx=(10, 0))
        ttk.Button(view_row, text=t("lic_open"), style="Compact.TButton",
                   command=self._open_license_cleanup).pack(side="left", padx=(6, 0))
        ttk.Button(view_row, text=t("keys_open"), style="Compact.TButton",
                   command=self._open_key_redeem).pack(side="left", padx=(6, 0))
        ttk.Button(view_row, text=t("wish_open"), style="Compact.TButton",
                   command=self._open_wishlist).pack(side="left", padx=(6, 0))
        self._free_view_sort_map = {key: t(f"free_view_sort_{key}") for key in VIEW_SORTS}
        self.vars["free_sort_by"] = tk.StringVar(
            value=self._free_view_sort_map[normalize_view_sort(s.free_sort_by)]
        )
        view_combo = ttk.Combobox(view_row, textvariable=self.vars["free_sort_by"],
                                  values=list(self._free_view_sort_map.values()), width=26, state="readonly")
        view_combo.pack(side="right")
        view_combo.bind("<<ComboboxSelected>>", lambda *_: self._on_free_view_sort_changed())
        ttk.Label(view_row, text=t("free_view_sort_label")).pack(side="right", padx=(0, 5))
        button_rows.wrap(view_row)
        self._update_free_tab_buttons({tab: 0 for tab in STATUS_TABS})

        # Detailed 7-column virtualized live overview table (renders ALL loaded packages at 60 FPS)
        self.free_vtable: VirtualTable = VirtualTable(
            panel,
            columns=(
                ("name", t("free_col_name"), 238, "w", True),
                ("id", t("free_col_id"), 134, "w", False),
                ("ach", t("free_col_ach"), 92, "e", False),
                ("source", t("free_col_source"), 80, "w", False),
                ("status", t("free_col_status"), 114, "w", False),
                ("detail", t("free_col_detail"), 172, "w", True),
            ),
            height=10,
            row_height=max(24, int(round(26 * getattr(self, "_ui_scale", 1.0)))),
            selectmode="browse",
            on_viewport_change=self._on_free_viewport_change,
            on_activate=self._on_free_row_activate,
            on_context_menu=self._on_free_row_context_menu,
            column_filters=True,
            counter="place",
            filter_placeholder=self.t("col_filter_placeholder"),
        )
        self.free_vtable.tag_configure("running", foreground=AMBER)
        self.free_vtable.tag_configure("done", foreground=GREEN)
        self.free_vtable.tag_configure("warn", foreground=RED)
        self.free_vtable.tag_configure("muted", foreground=MUTED)
        self.free_vtable.frame.grid(row=5, column=0, sticky="nsew")
        self.free_table = self.free_vtable.tree
        self._show_row_numbers()

    def _show_row_numbers(self) -> None:
        """v4.1.9: the counter left of the titles in all three lists, or none."""
        self._beat_columns()
        self.free_vtable.set_hidden(() if self.settings.row_numbers else ("place",))

    def _fold_free_filter(self, fold: bool, by_hand: bool = False) -> None:
        """Fold the filter of the Free Packages view up to its summary line, or open it again."""
        self._free_filter_by_hand = self._free_filter_by_hand or by_hand
        if fold == (self._free_filter_hidden is not None):
            return
        if fold:
            self._free_filter_hidden = [w for w in self._free_filter_box.grid_slaves() if w is not self._free_filter_line]
            for w in self._free_filter_hidden:
                w.grid_remove()
        else:
            for w in self._free_filter_hidden or []:
                w.grid()
            self._free_filter_hidden = None
        self._free_filter_title.configure(text=("▸ " if fold else "▾ ") + self.t("free_group_filter"))

    def _auto_fold_free_filter(self, height: int) -> None:
        """Folded in a low window, open in a tall one – until the user clicks the title."""
        if self._free_filter_by_hand or height < 50:
            return
        limit = 640 * max(1.0, float(getattr(self, "_ui_scale", 1.0)))
        fold = height < limit
        if fold != (self._free_filter_hidden is not None):
            self.root.after_idle(lambda: self._fold_free_filter(fold))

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
        def _on_canvas_configure(e):
            canvas.itemconfigure(win_id, width=e.width)
            self._schedule_settings_layout(e.width)

        canvas.bind("<Configure>", _on_canvas_configure)
        vscroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        # v3.9.1: bind_all sees every wheel event of the program, so only scroll when the
        # mouse is over the settings page itself (not over a dialog, another window or an
        # inner list/text box that scrolls by itself) - see wheel_scope.
        wheel_scope.bind_page(canvas, lambda: self.tabs.select() == str(tab))
        self._settings_inner = inner
        # v3.4.8: the groups sit in 1, 2 or 3 columns, depending on how wide the window is.
        # The column frames are created before the groups so that they stay below them.
        self._settings_cols = [ttk.Frame(inner) for _ in range(3)]
        self._settings_groups: dict[str, ttk.Labelframe] = {}
        self._settings_ncols = 0
        self._settings_layout_job = None

        def group(row: int, key: str) -> ttk.Labelframe:
            frame = ttk.Labelframe(inner, text=t(key), padding=(10, 6))
            frame.columnconfigure(1, weight=1)
            self._settings_groups[key] = frame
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
        field(run, 0, "hours_per_game", ttk.Spinbox(run, from_=0, to=1000, increment=1, width=8,
                                                     textvariable=self.vars["hours_per_game"]), t("hint_hours_per_game"))
        self.vars["max_parallel"] = tk.StringVar(value=str(s.max_parallel))
        field(run, 1, "max_parallel", ttk.Spinbox(run, from_=1, to=STEAM_PARALLEL_LIMIT, increment=1, width=8,
                                                   textvariable=self.vars["max_parallel"]))
        self.vars["skip_above_hours"] = tk.StringVar(value=f"{s.skip_above_hours:g}")
        field(run, 2, "skip_above_hours", ttk.Spinbox(run, from_=0, to=100000, increment=1, width=8,
                                                       textvariable=self.vars["skip_above_hours"]), t("hint_target"))
        self.vars["playtime_mode_preview"] = tk.StringVar(value="")
        self.playtime_mode_lbl = ttk.Label(run, textvariable=self.vars["playtime_mode_preview"],
                                           style="Hint.TLabel", wraplength=780, justify="left")
        self.playtime_mode_lbl.grid(row=3, column=0, columnspan=3, sticky="w", pady=(2, 2))
        self.vars["slot_pool_preview"] = tk.StringVar(value="")
        self.slot_pool_lbl = ttk.Label(run, textvariable=self.vars["slot_pool_preview"],
                                       style="Hint.TLabel", wraplength=780, justify="left")
        self.slot_pool_lbl.grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 3))
        self.vars["excluded"] = tk.StringVar(value=", ".join(str(x) for x in s.excluded))
        field(run, 5, "excluded", ttk.Entry(run, textvariable=self.vars["excluded"]), t("hint_excluded"))
        self.vars["auto_refresh_minutes"] = tk.StringVar(value=str(s.auto_refresh_minutes))
        field(run, 6, "auto_refresh_minutes",
              ttk.Spinbox(run, from_=0, to=1440, increment=1, width=8, textvariable=self.vars["auto_refresh_minutes"]),
              t("hint_auto_refresh"))
        self.vars["watch_for_new_games"] = tk.BooleanVar(value=s.watch_for_new_games)
        ttk.Checkbutton(run, text=t("watch_for_new_games"), variable=self.vars["watch_for_new_games"]
                        ).grid(row=7, column=0, columnspan=3, sticky="w", pady=(3, 2))
        self.vars["pause_when_playing"] = tk.BooleanVar(value=s.pause_when_playing)
        ttk.Checkbutton(run, text=t("pause_when_playing"), variable=self.vars["pause_when_playing"]
                        ).grid(row=8, column=0, columnspan=3, sticky="w", pady=(3, 2))
        self.vars["pause_ignore"] = tk.StringVar(value=", ".join(str(x) for x in s.pause_ignore))
        field(run, 9, "pause_ignore", ttk.Entry(run, textvariable=self.vars["pause_ignore"]), t("hint_pause_ignore"))
        self._build_price_box(run, 10)
        self._build_beat_box(run, 11)
        self._build_limit_box(run, 12)
        self.vars["hours_per_game"].trace_add("write", lambda *_: self._update_playtime_mode_preview())
        self.vars["skip_above_hours"].trace_add("write", lambda *_: self._update_playtime_mode_preview())
        self.vars["max_parallel"].trace_add("write", lambda *_: self._update_slot_pool_preview())
        self._update_playtime_mode_preview()

        source = group(2, "group_library")
        self.vars["extra_appids"] = tk.StringVar(value=", ".join(str(x) for x in s.extra_appids))
        field(source, 0, "extra_appids", ttk.Entry(source, textvariable=self.vars["extra_appids"]), t("hint_extra_appids"))
        self.vars["steam_path"] = tk.StringVar(value=s.steam_path)
        field(source, 1, "steam_path", ttk.Entry(source, textvariable=self.vars["steam_path"]), t("hint_steam_path"))

        storage_row = ttk.Frame(source)        # v4.2.6: moving is done in the group "Folders"
        ttk.Button(storage_row, text=t("fold_manage"), command=self._folders_show).pack(side="left")
        ttk.Button(storage_row, text=t("storage_open"), command=lambda: self._fold_open("data")).pack(side="left", padx=(6, 0))
        field(source, 2, "storage_mode", storage_row)
        storage_row.grid_configure(columnspan=2)    # no hint beside it: the buttons may use that room
        ttk.Label(source, text=str(cfg.DATA_DIR), style="Muted.TLabel"
                  ).grid(row=3, column=1, columnspan=2, sticky="w", pady=(0, 2))
        # v3.8.9: the cache folder moved to the group "Cache & Steam catalog"
        self._steam_library_labels = {mode: t("steam_library_" + mode) for mode in ("steamclient", "game")}
        self.vars["steam_library"] = tk.StringVar(
            value=self._steam_library_labels.get(s.steam_library, self._steam_library_labels["steamclient"]))
        field(source, 4, "steam_library",
              ttk.Combobox(source, values=list(self._steam_library_labels.values()), width=40,
                           textvariable=self.vars["steam_library"], state="readonly"),
              t("hint_steam_library"))

        extras = group(3, "group_extras")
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
        ttk.Label(pacing_row, text=t("achievements_delay_max_seconds")).pack(side="left", padx=(8, 0))
        self.vars["achievements_delay_max_seconds"] = tk.StringVar(value=f"{s.achievements_delay_max_seconds:g}")
        ttk.Spinbox(pacing_row, from_=0, to=86400, increment=5, width=5,
                    textvariable=self.vars["achievements_delay_max_seconds"]).pack(side="left", padx=(6, 0))
        ttk.Label(extras, text=t("achievements_pacing")).grid(row=0, column=0, sticky="w", pady=2, padx=(0, 12))
        pacing_row.grid(row=0, column=1, columnspan=2, sticky="w", pady=2)
        self.vars["pacing_preview"] = tk.StringVar(value="")
        ttk.Label(extras, textvariable=self.vars["pacing_preview"], style="Hint.TLabel"
                  ).grid(row=1, column=1, columnspan=2, sticky="w", pady=(0, 3))
        self.vars["achievements_max_parallel"].trace_add("write", lambda *_: (
            self._update_pacing_preview(), self._update_slot_pool_preview()
        ))
        self.vars["achievements_max"].trace_add("write", lambda *_: self._update_pacing_preview())
        self.vars["achievements_delay_seconds"].trace_add("write", lambda *_: self._update_pacing_preview())
        self.vars["achievements_delay_max_seconds"].trace_add("write", lambda *_: self._update_pacing_preview())
        self.vars["achievements_natural"] = tk.BooleanVar(value=s.achievements_natural)
        ttk.Checkbutton(extras, text=t("achievements_natural"), variable=self.vars["achievements_natural"],
                        command=self._update_pacing_preview
                        ).grid(row=5, column=0, columnspan=3, sticky="w", pady=(4, 2))
        self._update_pacing_preview()
        self._update_slot_pool_preview()
        ach_order_settings_combo = ttk.Combobox(
            extras,
            values=list(self._ach_order_labels.values()),
            width=38,
            textvariable=self.vars["achievements_order"],
            state="readonly",
        )
        ach_order_settings_combo.bind("<<ComboboxSelected>>", lambda *_: self._on_ach_order_changed())
        field(extras, 2, "achievements_order", ach_order_settings_combo, t("hint_ach_order"))
        self.vars["test_appid"] = tk.StringVar(value=str(s.test_appid))
        field(extras, 3, "test_appid", ttk.Entry(extras, textvariable=self.vars["test_appid"], width=10),
              t("hint_test_appid"))
        self.vars["language"] = tk.StringVar(value=LANGUAGE_NAMES.get(s.language, AUTO_LANGUAGE_LABEL))
        field(extras, 4, "language", ttk.Combobox(extras, values=[AUTO_LANGUAGE_LABEL, *LANGUAGE_NAMES.values()],
                                                  width=20,
                                                  textvariable=self.vars["language"], state="readonly"),
              t("hint_language"))
        self._debug_labels = {lvl: t("debug_level_" + lvl) for lvl in LOG_LEVELS}
        self.vars["debug_log_level"] = tk.StringVar(
            value=self._debug_labels.get(s.debug_log_level, self._debug_labels[LOG_IMPORTANT])
        )
        # The log level and the size limits live in the Log tab since v3.0.3.
        self.vars["cleanup_steam_leftovers"] = tk.BooleanVar(value=s.cleanup_steam_leftovers)
        ttk.Checkbutton(extras, text=t("cleanup_steam_leftovers"), variable=self.vars["cleanup_steam_leftovers"]
                        ).grid(row=6, column=0, columnspan=3, sticky="w", pady=(6, 2))
        cleanup_row = ttk.Frame(extras)
        self.btn_cleanup = ttk.Button(cleanup_row, text=t("cleanup_now_btn"), command=self.on_cleanup_steam)
        self.btn_cleanup.pack(side="left")
        self.btn_restart_steam = ttk.Button(cleanup_row, text=t("restart_steam_btn"), command=self.on_restart_steam)
        self.btn_restart_steam.pack(side="left", padx=(8, 0))
        ttk.Button(cleanup_row, text=t("storage_win_open"), command=self._open_storage).pack(side="left", padx=(8, 0))
        ttk.Button(cleanup_row, text=t("save_open"), command=self._open_savegames).pack(side="left", padx=(8, 0))
        ttk.Button(cleanup_row, text=t("coll_open"), command=self._open_collections).pack(side="left", padx=(8, 0))
        cleanup_row.grid(row=7, column=0, columnspan=3, sticky="w", pady=(2, 4))
        ttk.Label(extras, text=t("steam_installed_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=8, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self.vars["check_updates"] = tk.BooleanVar(value=s.check_updates)
        update_checks = ttk.Frame(extras)
        self._build_update_options(update_checks)
        self.vars["setup_live_update"] = tk.BooleanVar(value=s.setup_live_update)
        ttk.Checkbutton(update_checks, text=t("setup_live_update"), variable=self.vars["setup_live_update"]
                        ).pack(anchor="w", pady=(6, 0))
        ttk.Label(update_checks, text=t("setup_live_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).pack(anchor="w", padx=(22, 0))
        setup_wait = ttk.Frame(update_checks)
        ttk.Label(setup_wait, text=t("setup_live_wait_minutes")).pack(side="left", padx=(22, 6))
        self.vars["setup_live_wait_minutes"] = tk.StringVar(value=str(setup_live.clamp_wait(s.setup_live_wait_minutes)))
        ttk.Spinbox(setup_wait, from_=setup_live.WAIT_RANGE[0], to=setup_live.WAIT_RANGE[1], width=6,
                    textvariable=self.vars["setup_live_wait_minutes"]).pack(side="left")
        setup_wait.pack(anchor="w", pady=(2, 0))
        update_checks.grid(row=9, column=0, columnspan=3, sticky="w", pady=(6, 2))
        update_row = ttk.Frame(extras)
        self.btn_check_updates = ttk.Button(update_row, text=t("check_updates_now_btn"),
                                            command=lambda: self.on_check_updates(manual=True))
        self.btn_check_updates.pack(side="left")
        ttk.Button(update_row, text=t("upd_log_btn"), command=self._show_changelog).pack(side="left", padx=(8, 0))
        ttk.Label(update_row, text=t("update_current", version=__version__, edition=updater.EDITION),
                  style="Muted.TLabel").pack(side="left", padx=(10, 0))
        update_row.grid(row=10, column=0, columnspan=3, sticky="w", pady=(2, 4))
        refund_row = ttk.Frame(extras)
        self.vars["refund_guard"] = tk.BooleanVar(value=s.refund_guard)
        ttk.Checkbutton(refund_row, text=t("refund_guard"), variable=self.vars["refund_guard"]).pack(side="left")
        self.vars["refund_guard_days"] = tk.StringVar(value=str(s.refund_guard_days))
        ttk.Spinbox(refund_row, from_=1, to=60, width=4, textvariable=self.vars["refund_guard_days"]
                    ).pack(side="left", padx=(8, 2))
        ttk.Label(refund_row, text=t("refund_guard_days")).pack(side="left")
        self.vars["refund_guard_hours"] = tk.StringVar(value=f"{s.refund_guard_hours:g}")
        ttk.Spinbox(refund_row, from_=0.5, to=24, increment=0.5, width=5,
                    textvariable=self.vars["refund_guard_hours"]).pack(side="left", padx=(8, 2))
        ttk.Label(refund_row, text=t("refund_guard_hours")).pack(side="left")
        refund_row.grid(row=11, column=0, columnspan=3, sticky="w", pady=(8, 2))
        guard_more = ttk.Frame(extras)
        ttk.Label(guard_more, text=t("refund_guard_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").pack(anchor="w")
        # v4.1.8: games Steam does not start because there is no licence
        licence_row = ttk.Frame(guard_more)
        self.vars["licence_check"] = tk.BooleanVar(value=s.licence_check)
        ttk.Checkbutton(licence_row, text=t("licence_check"), variable=self.vars["licence_check"]).pack(side="left")
        self.vars["licence_retry_days"] = tk.StringVar(value=str(s.licence_retry_days))
        low, high = licence.LIMITS["licence_retry_days"]
        ttk.Label(licence_row, text=t("licence_retry_days")).pack(side="left", padx=(12, 2))
        ttk.Spinbox(licence_row, from_=low, to=high, width=5, textvariable=self.vars["licence_retry_days"]
                    ).pack(side="left")
        licence_row.pack(anchor="w", pady=(8, 2))
        ttk.Label(guard_more, text=t("licence_check_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").pack(anchor="w")
        guard_more.grid(row=12, column=0, columnspan=3, sticky="w", pady=(0, 2))
        # L: start with Windows/macOS/Linux and carry on idling after a restart
        auto_row = ttk.Frame(extras)
        self.vars["autostart"] = tk.BooleanVar(value=autostart.is_enabled())
        ttk.Checkbutton(auto_row, text=t("autostart"), variable=self.vars["autostart"]).pack(side="left")
        self.vars["autostart_resume"] = tk.BooleanVar(value=s.autostart_resume)
        ttk.Checkbutton(auto_row, text=t("autostart_resume"), variable=self.vars["autostart_resume"]
                        ).pack(side="left", padx=(12, 0))
        self.vars["autostart_minimized"] = tk.BooleanVar(value=s.autostart_minimized)
        ttk.Checkbutton(auto_row, text=t("autostart_minimized"), variable=self.vars["autostart_minimized"]
                        ).pack(side="left", padx=(12, 0))
        self.vars["autostart_delay"] = tk.StringVar(value=str(s.autostart_delay))
        ttk.Spinbox(auto_row, from_=0, to=900, increment=15, width=5, textvariable=self.vars["autostart_delay"]
                    ).pack(side="left", padx=(12, 2))
        ttk.Label(auto_row, text=t("autostart_delay")).pack(side="left")
        auto_row.grid(row=13, column=0, columnspan=3, sticky="w", pady=(8, 2))
        ttk.Label(extras, text=t("autostart_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=14, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self._so_box = self._so_build(guard_more)
        self._so_box.pack(anchor="w", pady=(8, 2))
        # v3.5.5: what the window's X does + notification area + window memory
        close_row = ttk.Frame(extras)
        ttk.Label(close_row, text=t("close_action_label")).pack(side="left")
        self.vars["close_action"] = tk.StringVar(value=t("close_action_" + s.close_action))
        close_box = ttk.Combobox(close_row, textvariable=self.vars["close_action"], state="readonly", width=30,
                                 values=[t("close_action_" + k) for k in cfg.CLOSE_ACTIONS])
        close_box.pack(side="left", padx=(8, 0))
        close_box.bind("<<ComboboxSelected>>", lambda _e: self._on_window_setting_changed(), add="+")
        self.vars["minimize_to_tray"] = tk.BooleanVar(value=s.minimize_to_tray)
        ttk.Checkbutton(close_row, text=t("minimize_to_tray"), variable=self.vars["minimize_to_tray"],
                        command=self._on_window_setting_changed).pack(side="left", padx=(12, 0))
        if tray.is_supported():
            self.vars["tray_always"] = tk.BooleanVar(value=s.tray_always)
            ttk.Checkbutton(close_row, text=t("tray_always"), variable=self.vars["tray_always"],
                            command=self._on_window_setting_changed).pack(side="left", padx=(12, 0))
            ttk.Button(close_row, text=t("tray_taskbar_btn"), command=self._open_taskbar_settings
                       ).pack(side="left", padx=(8, 0))
        self.vars["remember_window"] = tk.BooleanVar(value=s.remember_window)
        ttk.Checkbutton(close_row, text=t("remember_window"), variable=self.vars["remember_window"],
                        command=self._on_window_setting_changed).pack(side="left", padx=(12, 0))
        self.vars["row_numbers"] = tk.BooleanVar(value=s.row_numbers)
        ttk.Checkbutton(close_row, text=t("row_numbers"), variable=self.vars["row_numbers"],
                        command=self._on_window_setting_changed).pack(side="left", padx=(12, 0))
        ttk.Button(close_row, text=t("qt_btn_open_new"), command=self._open_qt_window).pack(side="left", padx=(12, 0))
        button_rows.wrap(close_row)
        close_row.grid(row=15, column=0, columnspan=3, sticky="w", pady=(8, 2))
        ttk.Label(extras, text=f"{t('close_action_hint')}\n{t('tray_always_hint')}" if tray.is_supported()
                  else t("close_action_hint_notray"),
                  style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=16, column=0, columnspan=3, sticky="w", pady=(0, 2))
        # v3.5.2: two ways to count achievements, each can be shown or hidden
        count_row = ttk.Frame(extras)
        ttk.Label(count_row, text=t("ach_count_label")).pack(side="left")
        self.vars["ach_count_library"] = tk.BooleanVar(value=s.ach_count_library)
        ttk.Checkbutton(count_row, text=t("ach_count_library"), variable=self.vars["ach_count_library"]
                        ).pack(side="left", padx=(10, 0))
        self.vars["ach_count_steam"] = tk.BooleanVar(value=s.ach_count_steam)
        ttk.Checkbutton(count_row, text=t("ach_count_steam"), variable=self.vars["ach_count_steam"]
                        ).pack(side="left", padx=(12, 0))
        ttk.Button(count_row, text=t("ach_count_explain_btn"), command=self._explain_ach_counts
                   ).pack(side="left", padx=(12, 0))
        count_row.grid(row=17, column=0, columnspan=3, sticky="w", pady=(8, 2))
        ttk.Label(extras, text=t("ach_count_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=18, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self._build_reach_options(extras).grid(row=19, column=0, columnspan=3, sticky="w", pady=(8, 2))
        # v3.8.9: profile check + catalog moved to the group "Cache & Steam catalog"

        # Group 4: Free Packages – Steam web session (Mini-Browser one-click login + optional manual fields)
        sess_grp = group(4, "free_group_session")
        login_bar = ttk.Frame(sess_grp)
        self.btn_free_login_settings = ttk.Button(
            login_bar, text=t("free_mini_login_long_btn"), style="Accent.TButton", command=self.on_steam_mini_login
        )
        self.btn_free_login_settings.pack(side="left")
        self.btn_free_clear_profile = ttk.Button(
            login_bar, text=t("free_clear_profile_btn"), command=self.on_clear_login_profile
        )
        self.btn_free_clear_profile.pack(side="left", padx=(8, 0))
        login_bar.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 2))
        ttk.Label(sess_grp, text=t("free_mini_login_hint"), style="Hint.TLabel",
                  wraplength=820, justify="left").grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 5))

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
        ttk.Label(sess_grp, text=t("free_sessionid")).grid(row=2, column=0, sticky="w", padx=(0, 12), pady=2)
        sess_row.grid(row=2, column=1, columnspan=2, sticky="we", pady=2)

        self.vars["free_steam_login_secure"] = tk.StringVar(value=s.free_steam_login_secure)
        self.free_login_entry = ttk.Entry(sess_grp, textvariable=self.vars["free_steam_login_secure"], show="•")
        ttk.Label(sess_grp, text=t("free_steam_login_secure")).grid(row=3, column=0, sticky="w", padx=(0, 12), pady=2)
        self.free_login_entry.grid(row=3, column=1, columnspan=2, sticky="we", pady=2)

        save_sess_row = ttk.Frame(sess_grp)
        self.vars["free_save_cookies"] = tk.BooleanVar(value=s.free_save_cookies)
        ttk.Checkbutton(save_sess_row, text=t("free_save_cookies"), variable=self.vars["free_save_cookies"]
                        ).pack(side="left")
        self.free_session_status = tk.StringVar(value="")
        ttk.Label(save_sess_row, textvariable=self.free_session_status, style="Hint.TLabel"
                  ).pack(side="right", padx=(10, 0))
        save_sess_row.grid(row=4, column=0, columnspan=3, sticky="we", pady=(3, 0))
        ttk.Label(sess_grp, text=t("free_cookie_note"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=5, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self.vars["free_sessionid"].trace_add("write", lambda *_: self._refresh_free_session_badge())
        self.vars["free_steam_login_secure"].trace_add("write", lambda *_: self._refresh_free_session_badge())
        self._refresh_free_session_badge()

        # Group 5: Free Packages – Auto-Pipeline & Cooldown Auto-Probe
        pipe_grp = group(5, "free_group_pipeline")
        p_row1 = ttk.Frame(pipe_grp)
        ttk.Label(p_row1, text=t("free_batch_size")).pack(side="left")
        self.vars["free_batch_size"] = tk.StringVar(value=str(s.free_batch_size))
        ttk.Spinbox(p_row1, from_=0, to=STEAM_FREE_HOURLY_LIMIT, increment=5, width=4,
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
                    textvariable=self.vars["free_cooldown_probe_seconds"]).pack(side="left", padx=(4, 14))
        ttk.Label(probe_row, text=t("free_max_item_rejections")).pack(side="left")
        self.vars["free_max_item_rejections"] = tk.StringVar(value=str(s.free_max_item_rejections))
        ttk.Spinbox(probe_row, from_=0, to=20, increment=1, width=4,
                    textvariable=self.vars["free_max_item_rejections"]).pack(side="left", padx=(4, 0))
        probe_row.grid(row=1, column=0, columnspan=3, sticky="w", pady=(3, 1))
        ttk.Label(pipe_grp, text=t("free_cooldown_probe_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=2, column=0, columnspan=3, sticky="w", pady=(0, 3))

        # Since 3.4.8 Free Packages only claims: Achievements and Playtime are started on their own tabs.
        self.vars["pipeline_loop"] = tk.BooleanVar(value=s.pipeline_loop)
        ttk.Checkbutton(pipe_grp, text=t("free_step_loop"), variable=self.vars["pipeline_loop"]
                        ).grid(row=4, column=0, columnspan=3, sticky="w", pady=(1, 2))

        win_row = ttk.Frame(pipe_grp)
        ttk.Label(win_row, text=t("free_window_limit")).pack(side="left")
        self.vars["free_window_limit"] = tk.StringVar(value=str(s.free_window_limit))
        ttk.Spinbox(win_row, from_=0, to=FREE_WINDOW_LIMIT_MAX, increment=1, width=4,
                    textvariable=self.vars["free_window_limit"]).pack(side="left", padx=(4, 6))
        ttk.Label(win_row, text=t("free_window_minutes")).pack(side="left")
        self.vars["free_window_minutes"] = tk.StringVar(value=str(s.free_window_minutes))
        ttk.Spinbox(win_row, from_=1, to=1440, increment=5, width=5,
                    textvariable=self.vars["free_window_minutes"]).pack(side="left", padx=(4, 0))
        win_row.grid(row=5, column=0, columnspan=3, sticky="w", pady=(4, 0))
        ttk.Label(pipe_grp, text=t("free_window_hint"), style="Muted.TLabel",
                  wraplength=820, justify="left").grid(row=6, column=0, columnspan=3, sticky="w", pady=(0, 3))

        self._build_remote_group(inner, 6)
        self._build_ai_group(inner)
        self._build_cli_group(inner)
        self._build_editor_group(inner)
        self._build_pace_group(inner)
        self._build_share_group(inner)
        self._build_stop_group(inner)
        self._build_family_group(inner)
        self._build_folders_group(inner)
        self._build_cache_group(inner)
        self._build_store_pictures_group(inner)
        self._build_security_group(inner)
        self._build_other_device_group(inner)
        self._build_accounts_group(inner)
        self._build_events_group(inner)
        self._build_push_group(inner)
        self._build_phone_login_group(inner)
        self._build_tripwire_group(inner)
        self._build_rank_group(inner)
        self._build_morning_group(inner)
        self._build_rgb_group(inner)
        self._build_schedule_group(inner)

        actions = ttk.Frame(inner)
        actions.grid(row=1, column=0, columnspan=3, sticky="w", pady=(2, 6))
        ttk.Button(actions, text=t("save_button"), style="Accent.TButton", command=self.on_save).pack(side="left")
        self.btn_reset = ttk.Button(actions, text=t("reset"), command=self.on_reset)
        self.btn_reset.pack(side="left", padx=(8, 0))

        # Remember the wrap width every long text was written for, so narrower columns can shrink it.
        self._settings_wraps: list[tuple[ttk.Label, int]] = []
        stack = list(inner.winfo_children())
        while stack:
            w = stack.pop()
            stack.extend(w.winfo_children())
            if isinstance(w, ttk.Label):
                try:
                    wrap = int(float(str(w.cget("wraplength")) or 0))
                except (tk.TclError, ValueError):
                    wrap = 0
                if wrap > 0:
                    self._settings_wraps.append((w, wrap))
        self._layout_settings(max(inner.winfo_width(), self.root.winfo_width(), 1))

    def _schedule_settings_layout(self, width: int) -> None:
        if not getattr(self, "_settings_groups", None):
            return
        if self._settings_layout_job is not None:
            try:
                self.root.after_cancel(self._settings_layout_job)
            except tk.TclError:
                pass
        self._settings_layout_job = self.root.after(60, lambda: self._layout_settings(width))

    def _settings_columns_for(self, width: int) -> int:
        """How many columns of settings groups fit into ``width`` pixels."""
        try:
            scale = max(1.0, self.root.winfo_fpixels("1i") / 96.0)
        except tk.TclError:
            scale = 1.0
        return settings_columns_for(width / scale)

    def _layout_settings(self, width: int) -> None:
        self._settings_layout_job = None
        groups = getattr(self, "_settings_groups", None)
        if not groups:
            return
        if not self._settings_tab_open():
            # v4.4.7: a thousand hidden widgets were laid out at every start and froze the window
            self._settings_width = width
            return
        self._settings_width = 0
        n = self._settings_columns_for(width)
        col_width = max(300, int(width / n) - 16)
        for label, wrap in getattr(self, "_settings_wraps", []):
            try:
                label.configure(wraplength=max(200, min(wrap, int((col_width - 50) * wrap / 820))))
            except tk.TclError:
                pass
        if n != self._settings_ncols:
            self._settings_ncols = n
            self._place_settings_groups(n)
        # Wait until Tk has given the groups their new width, then wrap the rows that no longer fit.
        self.root.after(80, self._reflow_settings_rows)

    def _place_settings_groups(self, n: int) -> None:
        groups = self._settings_groups
        inner = self._settings_inner
        for i, col in enumerate(self._settings_cols):
            if i < n:
                col.grid(row=0, column=i, sticky="nwe", padx=(0 if i == 0 else 7, 0))
                inner.columnconfigure(i, weight=1, uniform="settings_col")
            else:
                col.grid_remove()
                inner.columnconfigure(i, weight=0, uniform="")
        for frame in groups.values():
            frame.pack_forget()
        for i, keys in enumerate(SETTINGS_COLUMNS[n]):
            for key in keys:
                frame = groups.get(key)
                if frame is not None:
                    frame.pack(in_=self._settings_cols[i], fill="x", pady=(0, 7))
                    frame.lift()

    def _settings_flow_rows(self) -> list:
        """Rows of buttons/fields laid out side by side that may wrap onto a second line."""
        rows = getattr(self, "_settings_flow", None)
        if rows is not None:
            return rows
        rows = []
        stack = list(self._settings_groups.values())
        while stack:
            w = stack.pop()
            stack.extend(w.winfo_children())
            if not isinstance(w, ttk.Frame) or isinstance(w, ttk.Labelframe):
                continue
            slaves = w.pack_slaves()
            if len(slaves) < 2:
                continue
            infos = [sl.pack_info() for sl in slaves]
            if any(i.get("side") != "left" or str(i.get("expand")) in ("1", "true", "True") for i in infos):
                continue
            items = []
            for sl, info in zip(slaves, infos):
                padx = info.get("padx", 0)
                if not isinstance(padx, (tuple, list)):
                    padx = (padx, padx)
                left, right = (int(float(str(v or 0))) for v in (list(padx) + [0])[:2])
                items.append((sl, left, right))
            rows.append((w, items))
        self._settings_flow = rows
        self._settings_flow_lines = {}
        return rows

    def _reflow_settings_rows(self) -> None:
        """Wrap side-by-side rows that no longer fit into their (narrower) column."""
        try:
            self.root.update_idletasks()
            rows = self._settings_flow_rows()
        except tk.TclError:
            return
        for frame, items in rows:
            try:
                parent = frame.master
                avail = parent.winfo_width() - frame.winfo_x() - 16
                if avail < 50:
                    continue
                lines = self._settings_flow_lines.setdefault(str(frame), [])
                r = c = x = 0
                plan = []
                for idx, (widget, left, right) in enumerate(items):
                    need = left + widget.winfo_reqwidth()
                    # A label stays on the same line as the field it names ("Delay (s): [1.5]").
                    if isinstance(widget, ttk.Label) and idx + 1 < len(items):
                        nxt = items[idx + 1][0]
                        if not isinstance(nxt, ttk.Label):
                            need += right + items[idx + 1][1] + nxt.winfo_reqwidth()
                    if c > 0 and x + need > avail:
                        r, c, x = r + 1, 0, 0
                    pad = (left if c > 0 else 0, right)
                    plan.append((widget, r, pad))
                    x += pad[0] + widget.winfo_reqwidth() + right
                    c += 1
                while len(lines) <= r:
                    lines.append(ttk.Frame(frame))
                for widget, _r, _pad in plan:
                    widget.pack_forget()
                for i, line in enumerate(lines):
                    line.pack_forget()
                    if i <= r:
                        line.pack(side="top", anchor="w", pady=(0 if i == 0 else 3, 0))
                for widget, line_no, pad in plan:
                    widget.pack(in_=lines[line_no], side="left", padx=pad)
                    widget.lift()
            except tk.TclError:
                continue

    def _build_log(self, tab: ttk.Frame) -> None:
        t = self.t
        bar1 = ttk.Frame(tab)
        bar1.pack(fill="x", pady=(0, 4))
        ttk.Label(bar1, text=t("debug_log_level") + ":").pack(side="left", padx=(0, 6))
        log_level_combo = ttk.Combobox(
            bar1, values=list(self._debug_labels.values()), width=34,
            textvariable=self.vars["debug_log_level"], state="readonly",
        )
        log_level_combo.pack(side="left")
        log_level_combo.bind("<<ComboboxSelected>>", lambda *_: self._on_debug_level_changed())

        self.vars["log_show_debug"] = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            bar1, text=t("log_show_debug"), variable=self.vars["log_show_debug"],
            command=self._on_toggle_show_debug,
        ).pack(side="left", padx=(10, 0))

        ttk.Button(bar1, text=t("log_open_folder"), style="Compact.TButton",
                   command=lambda: self._fold_open("logs")).pack(side="right", padx=(5, 0))
        ttk.Button(bar1, text=t("log_open_file"), style="CompactAccent.TButton",
                   command=self.on_open_log_file).pack(side="right")
        button_rows.wrap(bar1)

        bar2 = ttk.Frame(tab)
        bar2.pack(fill="x", pady=(0, 6))
        self.log_file_info_var = tk.StringVar(value="")
        ttk.Label(bar2, textvariable=self.log_file_info_var, style="Muted.TLabel", anchor="w").pack(side="left", fill="x", expand=True)
        ttk.Button(bar2, text=t("log_clear_file"), style="Compact.TButton",
                   command=self.on_clear_log_file).pack(side="right", padx=(5, 0))
        ttk.Button(bar2, text=t("log_clear_view"), style="Compact.TButton",
                   command=self.on_clear_log_view).pack(side="right")

        bar3 = ttk.Frame(tab)
        bar3.pack(fill="x", pady=(0, 2))
        self.vars["log_split_on"] = tk.BooleanVar(value=self.settings.log_rotate_mb > 0)
        ttk.Checkbutton(bar3, text=t("log_split_on"), variable=self.vars["log_split_on"],
                        command=self._on_log_limits_changed).pack(side="left")
        self.vars["log_rotate_mb"] = tk.StringVar(value=str(self.settings.log_rotate_mb or 10))
        self.log_mb_spin = ttk.Spinbox(bar3, from_=1, to=LOG_ROTATE_MB_MAX, width=6,
                                       textvariable=self.vars["log_rotate_mb"],
                                       command=self._on_log_limits_changed)
        self.log_mb_spin.pack(side="left", padx=(6, 2))
        self.log_mb_spin.bind("<FocusOut>", lambda *_: self._on_log_limits_changed())
        self.log_mb_spin.bind("<Return>", lambda *_: self._on_log_limits_changed())
        ttk.Label(bar3, text="MB").pack(side="left")
        ttk.Label(bar3, text=t("log_keep_files") + ":").pack(side="left", padx=(16, 6))
        self.vars["log_keep_files"] = tk.StringVar(value=str(self.settings.log_keep_files))
        self.log_keep_spin = ttk.Spinbox(bar3, from_=0, to=LOG_ROTATE_KEEP_MAX, width=5,
                                         textvariable=self.vars["log_keep_files"],
                                         command=self._on_log_limits_changed)
        self.log_keep_spin.pack(side="left")
        self.log_keep_spin.bind("<FocusOut>", lambda *_: self._on_log_limits_changed())
        self.log_keep_spin.bind("<Return>", lambda *_: self._on_log_limits_changed())
        ttk.Label(bar3, text=t("log_keep_files_unit"), style="Muted.TLabel").pack(side="left", padx=(6, 0))
        self.log_limits_hint_var = tk.StringVar(value="")
        ttk.Label(tab, textvariable=self.log_limits_hint_var, style="Muted.TLabel", anchor="w",
                  wraplength=900, justify="left").pack(fill="x", pady=(0, 6))
        self._refresh_log_limits_ui()
        self._update_log_file_info()

        log_frame = ttk.Frame(tab)
        log_frame.pack(fill="both", expand=True)
        log_scroll = ttk.Scrollbar(log_frame, orient="vertical")
        log_scroll.pack(side="right", fill="y")
        self.log_box = tk.Text(
            log_frame, state="disabled", wrap="word", bg=CARD, fg=TEXT,
            insertbackground=TEXT, bd=0, highlightthickness=0, padx=8, pady=6,
            yscrollcommand=log_scroll.set,
        )
        log_scroll.configure(command=self.log_box.yview)
        self.log_box.tag_configure("debug", foreground=MUTED)
        self.log_box.pack(side="left", fill="both", expand=True)

    # -- live view -----------------------------------------------------------
    STATE_KEYS = {"starting": "state_starting", "achievements": "state_achievements", "running": "state_running",
                  "finished": "state_finished", "stopped": "state_stopped", "error": "state_error",
                  "saving": "state_saving"}

    ROW_KEYS = {ROW_RUNNING: "row_running", ROW_WAITING: "row_waiting", ROW_OPEN: "row_open",
                ROW_CHECKED: "row_checked", ROW_DONE: "row_done", ROW_NO_ACHIEVEMENTS: "row_no_achievements",
                ROW_EXCLUDED: "row_excluded", ROW_FILTERED: "row_filtered"}

    def _set_view_mode(self, mode: str) -> None:
        if mode not in ("playtime", "achievements", "free"):
            return
        if mode != self.view_mode:
            dlog_debug("ui", f"Switched Overview mode: {self.view_mode} -> {mode}")
        changed, self.view_mode = mode != self.view_mode, mode
        if changed:
            self._show_run_status()
        t = self.t
        for key, button in self.btn_view.items():
            button.configure(style="CompactAccent.TButton" if key == mode else "Compact.TButton")
        if mode == "free":
            self.lib_actions.pack_forget()
            self.library_panel.pack_forget()
            self.free_actions.pack(side="left", fill="x", expand=True)
            self.free_panel.pack(fill="both", expand=True)
            self._update_controls()
            self._refresh_skipped_card_count()
            if not self._free_catalog_items and not self._free_scan_active:
                self._load_free_cache_for_current_filter()
            return
        self.free_actions.pack_forget()
        self.free_panel.pack_forget()
        self.lib_actions.pack(side="left", fill="x", expand=True)
        self.library_panel.pack(fill="both", expand=True)
        if mode == "achievements":
            self.btn["start"].configure(text=t("start_ach"))
            self.start_hint_var.set("💡 " + t("start_hint_ach"))
            self.card_done_title.set(t("card_done_ach").upper())
            self.overall_title.set(t("overall_ach"))
            self.table.heading("played", text=t("col_achievements"), anchor="e")
            if self.pt_order_bar.winfo_manager():
                self.pt_order_bar.pack_forget()
            if not self.ach_order_bar.winfo_manager():
                self.ach_order_bar.pack(fill="x", pady=(0, 6), before=self.lib_vtable.frame)
            self._update_ach_order_controls()
        else:
            self.btn["start"].configure(text=t("start"))
            self.start_hint_var.set("💡 " + t("start_hint"))
            self.card_done_title.set(t("card_done").upper())
            self.overall_title.set(t("overall"))
            self.table.heading("played", text=t("col_played"), anchor="e")
            if self.ach_order_bar.winfo_manager():
                self.ach_order_bar.pack_forget()
            if not self.pt_order_bar.winfo_manager():
                self.pt_order_bar.pack(fill="x", pady=(0, 6), before=self.lib_vtable.frame)
            self._update_pt_order_controls()
        self._update_controls()
        self.lib_vtable.scroll_to(0)
        self._render()

    def _selected_ach_order(self) -> str:
        chosen = self.vars["achievements_order"].get() if "achievements_order" in self.vars else ""
        for code, label in getattr(self, "_ach_order_labels", {}).items():
            if label == chosen:
                return code
        return normalize_achievements_order(self.settings.achievements_order)

    def _update_ach_order_controls(self) -> None:
        if not hasattr(self, "btn_ach_reshuffle"):
            return
        is_random = self._selected_ach_order() == ACH_ORDER_RANDOM
        self.btn_ach_reshuffle.pack_forget()
        self.ach_order_hint_lbl.pack_forget()
        if is_random:
            self.btn_ach_reshuffle.pack(side="left", padx=(0, 8))
        self.ach_order_hint_lbl.pack(side="left", padx=(4, 0))

    def _apply_live_ach_order(self) -> None:
        if self.ach_scheduler is not None:
            games_map = {g.appid: g for g in (self.games or [])}
            self.ach_scheduler.reorder_pending(
                self.settings.achievements_order,
                random_seed=self._ach_random_seed,
                games_by_id=games_map,
            )
            self.ach_snapshot = self.ach_scheduler.snapshot()
        if self.view_mode == "achievements":
            self.lib_vtable.scroll_to(0)
        self._render()

    def _on_ach_order_changed(self) -> None:
        order = self._selected_ach_order()
        self.settings.achievements_order = order
        if order == ACH_ORDER_RANDOM:
            self._ach_random_seed = random.randrange(1, 2**31)
        self._save_settings(self.settings)
        self._update_ach_order_controls()
        dlog_info("ui", f"Achievements order changed -> {order}")
        self._apply_live_ach_order()
        self.status.set(self.t("ach_order_changed", order=self._ach_order_labels.get(order, order)))

    def _selected_pt_order(self) -> str:
        chosen = self.vars["playtime_order"].get() if "playtime_order" in self.vars else ""
        for code, label in getattr(self, "_pt_order_labels", {}).items():
            if label == chosen:
                return code
        return normalize_playtime_order(self.settings.playtime_order)

    def _update_pt_order_controls(self) -> None:
        if not hasattr(self, "btn_pt_reshuffle"):
            return
        self.btn_pt_reshuffle.pack_forget()
        if self._selected_pt_order() == PT_ORDER_RANDOM:
            self.btn_pt_reshuffle.pack(side="left", padx=(0, 8))

    def _apply_live_pt_order(self) -> None:
        if self.playtime_scheduler is not None:
            self.playtime_scheduler.refresh_playtime_queue(
                {g.appid: g for g in (self.games or [])},
                order=self.settings.playtime_order,
                random_seed=self._pt_random_seed,
            )
            self.playtime_snapshot = self.playtime_scheduler.snapshot()
        if self.view_mode == "playtime":
            self.lib_vtable.scroll_to(0)
        self._render()

    def _on_pt_order_changed(self) -> None:
        order = self._selected_pt_order()
        self.settings.playtime_order = order
        if order == PT_ORDER_RANDOM:
            self._pt_random_seed = random.randrange(1, 2**31)
        self._save_settings(self.settings)
        self._update_pt_order_controls()
        dlog_info("ui", f"Playtime order changed -> {order}")
        self._apply_live_pt_order()
        self.status.set(self.t("pt_order_changed", order=self._pt_order_labels.get(order, order)))

    def on_reshuffle_playtime(self) -> None:
        self._pt_random_seed = random.randrange(1, 2**31)
        dlog_info("ui", f"Playtime random order reshuffled (seed={self._pt_random_seed})")
        self._apply_live_pt_order()
        self.status.set(self.t("pt_order_reshuffled"))

    def on_reshuffle_achievements(self) -> None:
        self._ach_random_seed = random.randrange(1, 2**31)
        dlog_info("ui", f"Achievements random order reshuffled (seed={self._ach_random_seed})")
        self._apply_live_ach_order()
        self.status.set(self.t("ach_order_reshuffled"))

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

    def _format_eta_card(self, est: EtaEstimate) -> tuple[str, str]:
        t = self.t
        if est.endless:
            return t("endless_label"), t("eta_endless_sub")
        if est.done:
            return t("eta_done"), ""
        if est.finish_ts is None:
            return "–", ""
        prefix = "" if est.confidence == CONF_EXACT else "~"
        val = prefix + format_eta_duration(t, est.remaining_seconds)
        when = format_eta_finish(t, est.finish_ts)
        if est.rate_per_hour is not None and est.rate_per_hour > 0:
            rate_str = f"{est.rate_per_hour:.0f}" if est.rate_per_hour >= 10 else f"{est.rate_per_hour:.1f}"
            sub = t("eta_finish_rate", when=when, rate=rate_str, conf=t("eta_conf_" + est.confidence))
        else:
            sub = t("eta_finish_at", when=when)
        return val, sub

    def _on_job_done(self, _appid: int, mode: str, planned_sec: float, actual_sec: float, unlocked: int) -> None:
        with self._eta_lock:
            if mode == MODE_ACHIEVEMENTS:
                if unlock_pacing.is_active(unlock_pacing.options_from(self.settings)):
                    return  # wanted pauses are no measurement for the manual mode
                self.eta_stats.record_achievement_game(actual_sec, unlocked, self.settings.achievements_delay_seconds)
            else:
                self.eta_stats.record_playtime_sample(planned_sec, actual_sec)
            try:
                save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
            except OSError:
                pass

    def _update_free_eta_card(self) -> None:
        if not hasattr(self, "free_card_vars") or "free_card_eta" not in self.free_card_vars:
            return
        remaining_open = self._free_last_open_count
        with self._free_lock:
            has_catalog = bool(self._free_catalog_items) or self._free_total_matches > 0
        if not has_catalog and not self._free_imported_subids:
            self.free_card_vars["free_card_eta"].set("–")
            self.free_card_subs["free_card_eta"].set("")
            return
        with self._eta_lock:
            est = estimate_free_eta(remaining_open, self.settings, self.eta_stats,
                                    running_now=self.pipeline_active)
        self._free_last_eta = est
        val, sub = self._format_eta_card(est)
        self.free_card_vars["free_card_eta"].set(val)
        self.free_card_subs["free_card_eta"].set(sub)
        self._eta_tip_texts["free"] = self._free_eta_explain(est)

    def _total_eta_inputs(self):
        """Which modes the total ETA counts, and their remaining work."""
        s = self.settings
        pt_active = self.playtime_scheduler is not None
        ach_active = self.ach_scheduler is not None
        free_active = self.pipeline_active
        running = pt_active or ach_active or free_active
        if running:
            use_free = free_active and s.pipeline_claim
            use_ach = ach_active or (free_active and s.pipeline_achievements)
            use_pt = pt_active or (free_active and s.pipeline_playtime)
        else:
            use_free, use_ach, use_pt = s.pipeline_claim, s.pipeline_achievements, s.pipeline_playtime
        _, per_owner = self.slot_pool.counts()
        others = sum(v for k, v in per_owner.items() if k not in (MODE_IDLE, MODE_ACHIEVEMENTS))
        pool = max(1, slot_share.pool_size(s) - others)
        free = None
        free_conf = None
        if use_free:
            with self._free_lock:
                has_catalog = bool(self._free_catalog_items) or self._free_total_matches > 0
            if has_catalog or self._free_imported_subids:
                est = estimate_free_eta(self._free_last_open_count, s, self.eta_stats, running_now=free_active)
                free = free_load(est)
                free_conf = est.confidence
        inflow = None
        if free is not None:
            inflow = FreeInflow(count=free.claims, rate_per_hour=max(0.1, free.rate_per_hour),
                                ach_share=self._free_open_ach_share, avg_achievements=self._free_open_avg_ach)
        ach = pt = None
        ach_conf = None
        if use_ach and (self.games is not None or ach_active):
            snap = self.ach_snapshot if ach_active else None
            slots = self.ach_scheduler.parallel_limit if ach_active else s.achievements_max_parallel
            ach = achievements_load(self.games, self.ach_done, s, snap, ach_active and snap is not None,
                                    self.eta_stats, slots=slots, inflow=inflow)
            done_obs = self.eta_stats.ach_games_done
            ach_conf = CONF_PRECISE if done_obs >= 8 else (CONF_LEARNING if done_obs >= 2 else CONF_ROUGH)
        if use_pt and (self.games is not None or pt_active):
            snap = self.playtime_snapshot if pt_active else None
            slots = self.playtime_scheduler.parallel_limit if pt_active and not s.slot_share \
                else slot_share.playtime_slots(playlists.view(s))
            pt = playtime_load(self.games, self.done, playlists.view(s), snap, pt_active and snap is not None,
                               self.eta_stats, slots=slots)
        return free, ach, pt, pool, running, free_conf, ach_conf

    def _update_total_eta(self, force: bool = False) -> None:
        """Refresh the total ETA strip (simulation runs at most every 10 s)."""
        if not hasattr(self, "total_eta_var"):
            return
        now = time.monotonic()
        if not force and now - getattr(self, "_total_eta_last", 0.0) < 10.0:
            return
        self._total_eta_last = now
        t = self.t
        try:
            with self._eta_lock:
                free, ach, pt, pool, running, free_conf, ach_conf = self._total_eta_inputs()
                est = estimate_total_eta(free, ach, pt, self.eta_stats, pool=pool, running_now=running,
                                         free_confidence=free_conf, ach_confidence=ach_conf)
        except Exception as exc:  # noqa: BLE001 - a display helper must never break the UI loop
            dlog_info("eta", f"total ETA failed: {exc}")
            return
        self._total_eta_last_est = est
        mode_name = lambda m: t("total_mode_" + m)
        if not est.modes:
            self.total_eta_var.set("–")
            self.total_eta_sub.set(t("total_eta_none_sub"))
        elif est.endless:
            self.total_eta_var.set(t("endless_label"))
            rest = max(est.stage_end.values()) if est.stage_end else 0.0
            self.total_eta_sub.set(t("total_eta_endless_sub", dur=format_eta_duration(t, rest)))
        elif est.done:
            self.total_eta_var.set(t("eta_done"))
            self.total_eta_sub.set("")
        else:
            prefix = "" if est.confidence == CONF_EXACT else "~"
            self.total_eta_var.set(prefix + format_eta_duration(t, est.remaining_seconds))
            self.total_eta_sub.set(t("total_eta_sub", when=format_eta_finish(t, est.finish_ts),
                                     mode=mode_name(est.bottleneck or est.modes[-1])))
        self._eta_tip_texts["total"] = self._total_eta_explain(est, free, ach, pt, running)

    def _total_eta_explain(self, est, free, ach, pt, running: bool) -> str:
        t = self.t
        if not est.modes:
            return ""
        names = ", ".join(t("total_mode_" + m) for m in est.modes)
        lines = [t("total_tip_title"), t("total_tip_running" if running else "total_tip_preview", modes=names)]
        ends = est.stage_end
        jobs = est.stage_jobs
        if free is not None and "free" in ends:
            lines.append(t("total_tip_free", claims=f"{int(round(free.claims)):,}",
                           rate=f"{free.rate_per_hour:.1f}", dur=format_eta_duration(t, ends["free"])))
        if ach is not None and "achievements" in ends:
            now_n, new_n = jobs.get("achievements", (0, 0))
            lines.append(t("total_tip_ach", now=f"{now_n:,}", new=f"{int(round(new_n)):,}", slots=ach.slots,
                           dur=format_eta_duration(t, ends["achievements"])))
        if pt is not None:
            if pt.endless:
                lines.append(t("total_tip_pt_endless"))
            elif "playtime" in ends:
                now_n, new_n = jobs.get("playtime", (0, 0))
                lines.append(t("total_tip_pt", now=f"{now_n:,}", new=f"{int(round(new_n)):,}",
                               hours=f"{pt.per_new / 3600.0:.1f}", slots=pt.slots,
                               dur=format_eta_duration(t, ends["playtime"])))
        if ach is not None and pt is not None:
            lines.append(t("total_tip_pool", pool=est.pool))
        if est.bottleneck and len(ends) > 1:
            lines.append(t("total_tip_bottleneck", mode=t("total_mode_" + est.bottleneck)))
        if est.done or est.endless:
            return "\n".join(lines)
        lines.append(t("total_tip_work", dur=format_eta_duration(t, est.work_seconds)))
        if est.uptime is not None:
            lines.append(t("total_tip_rhythm", pct=f"{est.uptime * 100:.0f}",
                           dur=format_eta_duration(t, est.remaining_seconds)))
        else:
            lines.append(t("total_tip_no_rhythm"))
        if (est.low_seconds is not None and est.high_seconds is not None
                and est.high_seconds - est.low_seconds > max(60.0, 0.01 * est.remaining_seconds)):
            lines.append(t("total_tip_range", low=format_eta_duration(t, est.low_seconds),
                           high=format_eta_duration(t, est.high_seconds)))
        return "\n".join(lines)

    def _free_inflow(self) -> Optional[FreeInflow]:
        """Games the running Free Packages pipeline will still hand to Playtime/Achievements."""
        est = self._free_last_eta
        if not self.pipeline_active or est is None or est.done or not est.stages:
            return None
        claims = float(est.stages.get("claims", 0.0))
        rate = float(est.rate_per_hour or 0.0)
        if claims < 1 or rate <= 0:
            return None
        return FreeInflow(count=claims, rate_per_hour=rate, ach_share=self._free_open_ach_share,
                          avg_achievements=self._free_open_avg_ach)

    def _free_eta_explain(self, est: EtaEstimate) -> str:
        """Plain-language breakdown of every stage, shown when hovering the ETA card."""
        t = self.t
        if est.done or not est.stages:
            return ""
        st = est.stages
        lines = [t("eta_tip_title"),
                 t("eta_tip_open", open=f"{int(st['open']):,}"),
                 t("eta_tip_mix", claims=f"{int(round(st['claims'])):,}", skips=f"{int(round(st['skips'])):,}",
                   pct=f"{st['skip_share'] * 100:.1f}"),
                 t("eta_tip_rate", steam=f"{st['steam_rate']:.0f}", rate=f"{st['claim_rate']:.1f}",
                   hours=f"{st['obs_hours']:.0f}"),
                 t("eta_tip_skip", sec=f"{st['skip_sec']:.1f}")]
        if est.work_seconds is not None:
            lines.append(t("eta_tip_work", dur=format_eta_duration(t, est.work_seconds)))
        lines.extend(self._eta_tip_common(est))
        return "\n".join(lines)

    def _eta_tip_common(self, est: EtaEstimate) -> list[str]:
        t = self.t
        lines = []
        if est.uptime is not None:
            lines.append(t("eta_tip_rhythm", pct=f"{est.uptime * 100:.0f}",
                           dur=format_eta_duration(t, est.remaining_seconds)))
        else:
            lines.append(t("eta_tip_no_rhythm"))
        if est.low_seconds is not None and est.high_seconds is not None:
            lines.append(t("eta_tip_range", low=format_eta_duration(t, est.low_seconds),
                           high=format_eta_duration(t, est.high_seconds)))
        if est.inflow_seconds is not None:
            lines.append(t("eta_tip_inflow", dur=format_eta_duration(t, est.inflow_seconds)))
        return lines

    def _attach_eta_tip(self, widgets, which: str) -> None:
        """Hover a card -> small dark popup that explains how its ETA is calculated."""
        state = {"win": None}

        def show(event) -> None:
            text = self._eta_tip_texts.get(which) or ""
            if not text or state["win"] is not None:
                return
            win = tk.Toplevel(self.root)
            win.wm_overrideredirect(True)
            win.configure(bg="#3d4450")
            tk.Label(win, text=text, justify="left", bg="#1b2838", fg="#c7d5e0",
                     font=("Segoe UI", 9), padx=10, pady=8).pack(padx=1, pady=1)
            win.wm_geometry(f"+{event.x_root + 14}+{event.y_root + 14}")
            state["win"] = win

        def hide(_event=None) -> None:
            if state["win"] is not None:
                state["win"].destroy()
                state["win"] = None

        for w in widgets:
            w.bind("<Enter>", show, add="+")
            w.bind("<Leave>", hide, add="+")

    def _render(self, snap: Optional[Snapshot] = None) -> None:
        t = self.t
        is_ach_view = self.view_mode == "achievements"
        sched = self.ach_scheduler if is_ach_view else self.playtime_scheduler
        if snap is None:
            snap = self.ach_snapshot if is_ach_view else self.playtime_snapshot
        active = sched is not None
        takeover = 0 if active else self._takeover_count("achievements" if is_ach_view else "playtime")
        running = snap.running if snap and active else []
        waiting_standby = bool(active and snap and snap.waiting_for_games)
        limit = (sched.parallel_limit if active
                 else (self.settings.achievements_max_parallel if is_ach_view else slot_share.playtime_slots(playlists.view(self.settings))))
        if waiting_standby:
            self.card_vars["card_running"].set(t("standby_card_value"))
            self.card_vars["card_queue"].set("0")
        elif takeover:
            self.card_vars["card_running"].set(f"{takeover} / {limit}")
            self.card_vars["card_queue"].set("…")
        else:
            self.card_vars["card_running"].set(f"{len(running)} / {limit}")
            self.card_vars["card_queue"].set(str(len(snap.pending)) if snap and active else "–")

        # Shared 32-slot pool aware effective parallelism for accurate live ETA
        _, per_owner = self.slot_pool.counts()
        other_slots = per_owner.get(MODE_IDLE if is_ach_view else MODE_ACHIEVEMENTS, 0)
        eff_parallel = min(limit, max(1, STEAM_PARALLEL_LIMIT - other_slots))
        if waiting_standby:
            eta_val = t("standby_eta_value")
            if self.loading:
                eta_sub = t("standby_checking_now")
            elif self.settings.auto_refresh_minutes > 0 and self._next_auto_refresh_at > 0:
                left = max(0.0, self._next_auto_refresh_at - time.monotonic())
                eta_sub = t("standby_next_check", clock=format_clock(left))
            else:
                eta_sub = t("standby_manual_hint")
        else:
            with self._eta_lock:
                inflow = self._free_inflow()
                if is_ach_view:
                    eta = estimate_achievements_eta(
                        self.games, self.ach_done, self.settings, snap if active else None,
                        active, self.eta_stats, effective_parallel=eff_parallel, inflow=inflow,
                    )
                else:
                    eta = estimate_playtime_eta(
                        self.games, self.done, playlists.view(self.settings), snap if active else None,
                        active, self.eta_stats, effective_parallel=eff_parallel, inflow=inflow,
                    )
            eta_val, eta_sub = self._format_eta_card(eta)
            if eta.inflow_seconds is not None:
                eta_sub += "\n" + t("eta_sub_inflow", dur=format_eta_duration(t, eta.inflow_seconds))
            tip = [t("eta_tip_title_ach" if is_ach_view else "eta_tip_title_pt")]
            if eta.stages:
                if is_ach_view:
                    tip.append(t("eta_tip_ach_model", per_game=f"{eta.stages['per_game']:.1f}",
                                 per_ach=f"{eta.stages['per_ach']:.2f}"))
                tip.append(t("eta_tip_slots", games=f"{eta.stages['games']:,}", slots=eta.stages["slots"]))
            if eta.work_seconds is not None:
                tip.append(t("eta_tip_work", dur=format_eta_duration(t, eta.work_seconds)))
            if not eta.done and not eta.endless:
                tip.extend(self._eta_tip_common(eta))
            self._eta_tip_texts["main"] = "\n".join(tip) if len(tip) > 1 else ""
        self.card_vars["card_remaining"].set(eta_val)
        self.card_eta_sub.set(eta_sub)

        games, kept_note = self.games, ""
        if games is None and self.kept.games:       # v4.5.7: the last list until Steam has answered
            games = self.kept.games
            kept_note = "  ·  " + t("kept_from", age=cache_manager.age_text(self.kept.fetched)) + "  ·  " + (
                t("takeover_row", count=takeover) if takeover else
                t("library_loading") if self.loading else t("library_missing"))
        if games is None:
            self.card_vars["card_done"].set("–")
            self.overall_bar["value"] = 0
            if takeover:
                text = t("takeover_row", count=takeover)
            else:
                text = t("library_loading") if self.loading else t("library_missing")
            self.overall_text.set(text)
            self._show_reach(None)
            self._show_rows([("_empty", (text, "", "", "", "", "", ""),
                              ("muted", NOTE_TAG))])
            return

        if is_ach_view:
            view = build_achievement_view(
                games, self.settings, self.ach_done, snap if active else None,
                self.session_unlocked, active, self.session_ach_totals,
                random_seed=self._ach_random_seed,
                other=self.playtime_snapshot if self.playtime_scheduler is not None else None,
            )
            self.card_vars["card_done"].set(f"{view.done} / {view.counted}")
            self.overall_bar["value"] = int(view.fraction * 1000)
            if view.achievements_total > 0:
                summary = self._ach_summary_text(view)
            else:
                summary = t("overall_text", percent=f"{view.fraction * 100:.1f}", done=view.done,
                            total=view.counted, all=len(view.rows))
            if self.ach_loading:
                summary += "  ·  " + t("ach_progress_loading")
            self.overall_text.set(summary + kept_note)
            self._show_reach(view.rows if view.achievements_total > 0 else None)
            self._update_ach_tab_buttons(count_achievement_tabs(view.rows))
            rows = []
            for row in filter_achievement_tab(view.rows, self._ach_status_tab):
                state = self._row_state(row)
                if row.state == ROW_RUNNING and row.detail:
                    state = t(self.STATE_KEYS.get(row.detail, "state_achievements"))
                if row.state == ROW_NO_ACHIEVEMENTS:
                    metric, bar = "–", "–"
                elif row.total_achievements is not None and row.total_achievements > 0:
                    metric = f"{row.unlocked} / {row.total_achievements}"
                    if row.protected and row.unlocked < row.total_achievements:
                        metric += f"  (🔒 {row.protected})"
                    bar = progress_bar(row.fraction)
                else:
                    metric = "…" if self.ach_loading else "?"
                    bar = progress_bar(row.fraction)
                tag = {ROW_RUNNING: "running", ROW_CHECKED: "checked", ROW_DONE: "done",
                       ROW_NO_ACHIEVEMENTS: "muted", ROW_EXCLUDED: "muted", ROW_FILTERED: "muted"}.get(row.state, "")
                rows.append((str(row.appid), (row.name, self._kind_label(row), metric,
                                              beat_times.text(beat_times.shown(row.appid)), bar, state),
                             (tag,) if tag else ()))
            self._show_rows(rows)
            return

        self._show_reach(None)
        view = build_view(games, self.settings, self.done, snap if active else None,
                          self.session_hours, active, random_seed=self._pt_random_seed,
                          other=self.ach_snapshot if self.ach_scheduler is not None else None)
        self.card_vars["card_done"].set(f"{view.done} / {view.counted}")
        self.overall_bar["value"] = int(view.fraction * 1000)
        self.overall_text.set(t("overall_text", percent=f"{view.fraction * 100:.1f}", done=view.done,
                                total=view.counted, all=len(view.rows)))
        self._update_pt_tab_buttons(count_achievement_tabs(view.rows))
        rows = []
        for row in filter_achievement_tab(view.rows, self._pt_status_tab):
            state = self._row_state(row)
            if row.state == ROW_RUNNING and row.detail:
                state = t(self.STATE_KEYS.get(row.detail, "state_running"))
            target = row.target
            played = f"{row.played_hours:.1f}" + (f" / {target:.1f}".rstrip("0").rstrip(".") if target > 0 else "")
            bar = t("endless_label") if (row.state == ROW_RUNNING and snap and snap.endless) else progress_bar(row.fraction)
            tag = {ROW_RUNNING: "running", ROW_DONE: "done", ROW_EXCLUDED: "muted", ROW_FILTERED: "muted"}.get(row.state, "")
            rows.append((str(row.appid), (row.name, self._kind_label(row), played,
                                          beat_times.text(beat_times.shown(row.appid)), bar, state),
                         (tag,) if tag else ()))
        self._show_rows(rows)

    def _on_lib_row_activate(self, _index: int, row: tuple[str, tuple, tuple]) -> None:
        appid_str = row[0]
        if not appid_str.isdigit():
            return
        name = str(row[1][0]) if row[1] else f"App {appid_str}"
        url = f"https://store.steampowered.com/app/{appid_str}/"
        webbrowser.open(url)
        self.status.set(self.t("open_steam_page", name=name))

    def _requeue_achievement_game(self, appid: int, name: str) -> None:
        licence.retry([appid])
        self.ach_done.discard(appid)
        self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
        dlog_info("ui", f"Re-queued achievement game appid={appid} ({name})")
        if self.ach_scheduler is not None and not self._pipeline_owns_ach and self.games is not None:
            game = next((g for g in self.games if g.appid == appid), None)
            if game is not None:
                self.ach_scheduler.enqueue_games(
                    [game],
                    sort_order=self.settings.achievements_order,
                    random_seed=self._ach_random_seed,
                    force_requeue=True,
                )
                self._ach_was_standby = False
                self.ach_snapshot = self.ach_scheduler.snapshot()
        self._update_controls()
        self._render()
        msg = self.t("lib_ctx_requeued_ach", name=name)
        self.status.set(msg)
        self._append(msg)

    def _start_single_playtime(self, appid: int, name: str) -> None:
        if self._account_blocked():
            return
        self._stop_by_hand("playtime")
        licence.retry([appid])      # started by hand: Steam is asked again, whatever it said before
        game = next((g for g in (self.games or []) if g.appid == appid), None) or Game(appid, name)
        if self.playtime_scheduler is not None:
            snap = self.playtime_scheduler.snapshot()
            if any(j.appid == appid for j in snap.running):
                msg = self.t("single_already_running", name=game.name)
                self.status.set(msg)
                return
            if appid in self.done:
                self.done.discard(appid)
                self._save_done(self.done)
            self.playtime_scheduler.enqueue_games([game], force_requeue=True, front=True)
            self._playtime_was_standby = False
            self.playtime_snapshot = self.playtime_scheduler.snapshot()
            self._update_controls()
            self._render()
            msg = self.t("single_playtime_queued_front", name=game.name)
            self._append(msg)
            self.status.set(msg)
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        if appid in self.done:
            self.done.discard(appid)
            self._save_done(self.done)
        self._set_view_mode("playtime")
        self._playtime_was_standby = False
        msg = self.t("single_playtime_started", name=game.name)
        self._append(msg)
        self.status.set(msg)
        self._run_playtime(self._new_scheduler([game], dll, watch_mode=False))

    def _start_single_achievements(self, appid: int, name: str) -> None:
        if self._account_blocked():
            return
        self._stop_by_hand("achievements")
        licence.retry([appid])      # started by hand: Steam is asked again, whatever it said before
        game = next((g for g in (self.games or []) if g.appid == appid), None) or Game(appid, name)
        if self.ach_scheduler is not None:
            snap = self.ach_scheduler.snapshot()
            if any(j.appid == appid for j in snap.running):
                msg = self.t("single_already_running", name=game.name)
                self.status.set(msg)
                return
            if appid in self.ach_done:
                self.ach_done.discard(appid)
                self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
            self.ach_scheduler.enqueue_games([game], force_requeue=True, front=True)
            self._ach_was_standby = False
            self.ach_snapshot = self.ach_scheduler.snapshot()
            self._update_controls()
            self._render()
            msg = self.t("single_ach_queued_front", name=game.name)
            self._append(msg)
            self.status.set(msg)
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        if appid in self.ach_done:
            self.ach_done.discard(appid)
            self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
        self._set_view_mode("achievements")
        self._ach_was_standby = False
        msg = self.t("single_ach_started", name=game.name)
        self._append(msg)
        self.status.set(msg)
        self._run_ach(Scheduler(
            [game], self.settings, self.ach_done, log=self._log_ui_only,
            on_change=self._status_of(MODE_ACHIEVEMENTS), dll=dll,
            done_file=cfg.ACHIEVEMENTS_DONE_FILE, mode=MODE_ACHIEVEMENTS,
            on_cleanup=self._cleanup_callback(), slot_pool=self.slot_pool,
            on_job_done=self._on_job_done, watch_mode=False,
        ))

    def _claim_single_free_item(self, item: FreeItem) -> None:
        if self._account_blocked():
            return
        sid = self.vars["free_sessionid"].get().strip() if "free_sessionid" in self.vars else ""
        sec = self.vars["free_steam_login_secure"].get().strip() if "free_steam_login_secure" in self.vars else ""
        if not sid or not sec:
            messagebox.showwarning(self.t("title"), self.t("free_need_cookies"))
            return
        with self._free_lock:
            if item.key in self._single_claim_keys:
                self.status.set(self.t("free_single_already_busy", name=item.display_name))
                return
            self._single_claim_keys.add(item.key)

        session = SteamWebSession(sid, sec)
        name = item.display_name
        start_msg = self.t("free_single_claiming", name=name)
        self.status.set(start_msg)
        self._append(start_msg)
        self._upsert_free_row(item, CLAIM_CLAIMING, "AddFreeLicense …", at_top=True, scroll_into_view=True)

        def work() -> None:
            def ui(fn) -> None:
                self.events.put(("call", fn))

            def skip_for_base_game(when: str, steam_detail: str = "") -> object:
                """Missing base game (DLC / soundtrack / mod): save as skipped instead of claiming.

                A free base game is added first: then the answer is False (go on and claim)
                or ``"retry"`` after Steam already refused the DLC once.
                """
                try:
                    owned_now = self._owned_sets_fast()[0]
                    verdict = self._base_game_verdict(session, item, owned_now, when=when)
                except Exception as exc:  # noqa: BLE001 – never break a manual claim
                    dlog_debug("free", f"single base-game check failed for {name}: {exc}")
                    return False
                if verdict is None or (when == "after" and verdict[0] != SKIP_CAT_BASE_GAME):
                    return False
                category, reason = verdict[0], verdict[1]
                if len(verdict) > 3:
                    base = verdict[3]
                    ui(lambda b=base: self._upsert_free_row(
                        item, CLAIM_CHECKING, f"adding the free base game {b.display_name} first …", at_top=True))
                    got = self._claim_base_inline(session, base)
                    if got == "owned":
                        ui(lambda b=base: self._append(f"🧩 {b.display_name} ✔ – {name}"))
                        return "retry" if when == "after" else False
                    reason = base_not_added_reason(reason, got)
                with self._claimed_lock:
                    hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                    hist.record_skipped(item, reason, category=category)
                    save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                    self._manual_skip_overlay[item.key] = None
                shown = f"{reason} (Steam: {steam_detail})" if steam_detail else reason
                msg = self.t("free_single_failed", name=name, detail=shown)
                ui(lambda r=reason, m=msg: (
                    self._upsert_free_row(item, CLAIM_SKIPPED, r),
                    self._invalidate_owned_cache(include_steam=False),
                    self._refresh_skipped_card_count(),
                    self._render_free_table(force=True),
                    self._append(m),
                    self.status.set(m),
                ))
                return True

            try:
                if item.playtest_of is not None:
                    self._join_single_playtest(item, session, ui)
                    return
                if self.settings.free_precheck and skip_for_base_game("before"):
                    return
                subid = item.subid
                if subid is None and item.appid is not None:
                    ui(lambda: self._upsert_free_row(item, CLAIM_CHECKING, "Resolving SubID …", at_top=True))
                    resolved, rstatus = resolve_free_subid(item.appid, session)
                    if rstatus == CLAIM_AUTH_ERROR:
                        ui(lambda: (
                            self._upsert_free_row(item, CLAIM_AUTH_ERROR, "session expired / invalid"),
                            self.free_session_status.set(self.t("free_session_expired_badge")),
                            self._refresh_free_session_badge(self.t("free_session_expired_badge")),
                            self._append(self.t("free_auth_failed")),
                            self.status.set(self.t("free_auth_failed")),
                        ))
                        return
                    if rstatus == CLAIM_OWNED:
                        with self._claimed_lock:
                            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                            hist.record_skipped(item, "already in Steam library", category=SKIP_CAT_OWNED)
                            save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                            self._manual_skip_overlay[item.key] = None
                        msg = self.t("free_single_owned", name=name)
                        ui(lambda m=msg: (
                            self._upsert_free_row(item, CLAIM_OWNED, "already in Steam library"),
                            self._invalidate_owned_cache(include_steam=False),
                            self._render_free_table(force=True),
                            self._append(m),
                            self.status.set(m),
                        ))
                        return
                    if resolved is None:
                        detail = no_free_sub_detail(item.appid)[1] if rstatus == CLAIM_SKIPPED else rstatus
                        msg = self.t("free_single_failed", name=name, detail=detail)
                        ui(lambda d=detail, m=msg: (
                            self._upsert_free_row(item, CLAIM_SKIPPED, d),
                            self._append(m),
                            self.status.set(m),
                        ))
                        return
                    subid = resolved
                    item.subid = subid

                if subid is None:
                    msg = self.t("free_single_failed", name=name, detail="missing SubID")
                    ui(lambda m=msg: (self._upsert_free_row(item, CLAIM_ERROR, "missing SubID"), self._append(m), self.status.set(m)))
                    return

                ui(lambda s_id=subid: self._upsert_free_row(item, CLAIM_CLAIMING, f"AddFreeLicense({s_id}) …", at_top=True))
                status, detail = claim_free_license(subid, session)
                if status == CLAIM_ERROR:
                    post = skip_for_base_game("after", detail)
                    if post == "retry":
                        status, detail = claim_free_license(subid, session)
                        post = False
                    if post is True:
                        return

                if status == CLAIM_OK:
                    with self._claimed_lock:
                        hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                        hist.record_success(item)
                        save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                        self._manual_skip_overlay[item.key] = None
                    self._free_session_claimed += 1
                    msg = self.t("free_single_ok", name=name)
                    ui(lambda c=self._free_session_claimed, s_id=subid, m=msg, it=item: (
                        self.free_card_vars["free_card_claimed"].set(str(c)),
                        self._refresh_skipped_card_count(),
                        self._upsert_free_row(it, CLAIM_OK, f"SubID {s_id} added"),
                        self._invalidate_owned_cache(include_steam=False),
                        self._render_free_table(force=True),
                        self._append(m),
                        self.status.set(m),
                        self._on_free_item_claimed_realtime(it),
                    ))
                elif status == CLAIM_OWNED:
                    with self._claimed_lock:
                        hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                        hist.record_skipped(item, detail, category=SKIP_CAT_OWNED)
                        save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                        self._manual_skip_overlay[item.key] = None
                    msg = self.t("free_single_owned", name=name)
                    ui(lambda d=detail, m=msg: (
                        self._upsert_free_row(item, CLAIM_OWNED, d),
                        self._invalidate_owned_cache(include_steam=False),
                        self._render_free_table(force=True),
                        self._append(m),
                        self.status.set(m),
                    ))
                elif status == CLAIM_RATE_LIMITED:
                    msg = self.t("free_single_cooldown", name=name, detail=claim_reason.shown(detail, self.t))
                    ui(lambda d=detail, m=msg: (
                        self._upsert_free_row(item, CLAIM_RATE_LIMITED, d),
                        self._append(m),
                        self.status.set(m),
                    ))
                elif status == CLAIM_AUTH_ERROR:
                    ui(lambda d=detail: (
                        self._upsert_free_row(item, CLAIM_AUTH_ERROR, d),
                        self.free_session_status.set(self.t("free_session_expired_badge")),
                        self._refresh_free_session_badge(self.t("free_session_expired_badge")),
                        self._append(self.t("free_auth_failed")),
                        self.status.set(self.t("free_auth_failed")),
                    ))
                else:
                    msg = self.t("free_single_failed", name=name, detail=detail)
                    ui(lambda sc=status, d=detail, m=msg: (
                        self._upsert_free_row(item, sc, d),
                        self._append(m),
                        self.status.set(m),
                    ))
            finally:
                with self._free_lock:
                    self._single_claim_keys.discard(item.key)

        threading.Thread(target=work, daemon=True).start()

    def _on_lib_row_context_menu(self, _index: int, row: tuple[str, tuple, tuple], event: tk.Event) -> None:
        appid_str = row[0]
        if not appid_str.isdigit():
            return
        appid = int(appid_str)
        name = str(row[1][0]) if row[1] else f"App {appid}"
        t = self.t
        menu = tk.Menu(
            self.root, tearoff=0, bg=CARD, fg=TEXT,
            activebackground="#2e5c8a", activeforeground="#ffffff",
            relief="flat", bd=1,
        )
        missing = licence.tip(t, appid)
        if missing:
            menu.add_command(label=missing, state="disabled")
            menu.add_separator()
        if self.view_mode == "achievements":
            menu.add_command(
                label=t("lib_ctx_start_ach"),
                command=lambda aid=appid, nm=name: self._start_single_achievements(aid, nm),
            )
            if appid in self.ach_done:
                menu.add_command(
                    label=t("lib_ctx_requeue_ach"),
                    command=lambda aid=appid, nm=name: self._requeue_achievement_game(aid, nm),
                )
            if self._ach_status_tab == ACH_TAB_CHECKED:
                menu.add_command(
                    label=t("lic_retry" if missing else "lib_ctx_retry_protected"),
                    command=lambda aid=appid: self.on_ach_retry_protected(only=(aid,)),
                )
            menu.add_separator()
        else:
            menu.add_command(
                label=t("lib_ctx_start_playtime"),
                command=lambda aid=appid, nm=name: self._start_single_playtime(aid, nm),
            )
            menu.add_command(
                label=t("price_ctx_own"),
                command=lambda aid=appid, nm=name: self._ask_own_price(aid, nm),
            )
            menu.add_command(label=t("beat_ctx_own"), command=lambda aid=appid, nm=name: self._ask_own_time(aid, nm))
            menu.add_command(label=t("beat_ctx_lookup"), command=lambda nm=name: self._beat_lookup(nm))
            self._playlist_menu(menu, appid)
            menu.add_separator()
        menu.add_command(
            label=t("lib_ctx_ach_view"),
            command=lambda aid=appid, nm=name: self._open_achievement_view(aid, nm),
        )
        menu.add_command(label=t("free_ctx_open_steam"), command=lambda r=row: self._on_lib_row_activate(0, r))
        # v3.9.0: savegame editor straight from the game list
        menu.add_command(label=t("sed_open_btn"),
                         command=lambda aid=appid: self._open_savegames(focus_appid=aid, edit=True))
        if game_cheats.Definitions.load().game(int(appid)) is not None:
            menu.add_command(label=game_cheats.menu_label(t.language), command=lambda aid=int(appid): self._open_cheats(aid))
        menu.add_command(label=t("save_open"),
                         command=lambda aid=appid: self._open_savegames(focus_appid=aid))

        def _copy_appid(val: str = appid_str) -> None:
            try:
                self.root.clipboard_clear()
                self.root.clipboard_append(val)
                self.status.set(t("free_copied_id", id_label=f"App {val}"))
            except tk.TclError:
                pass

        menu.add_command(label=t("lib_ctx_copy_appid", appid=appid), command=_copy_appid)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _join_single_playtest(self, item: FreeItem, session: SteamWebSession, ui) -> None:
        """Right-click → claim on a playtest: you chose it yourself, so a closed one is requested."""
        name = item.display_name
        status, detail, state = join_playtest(int(item.playtest_of or 0), session, request_access=True)
        ok = status in (CLAIM_OK, CLAIM_OWNED)
        if ok or status == CLAIM_SKIPPED:
            with self._claimed_lock:
                hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                if ok:
                    hist.record_playtest(item, state)
                else:
                    hist.record_skipped(item, detail, category=SKIP_CAT_NO_FREE_SUB)
                save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                self._manual_skip_overlay[item.key] = None
        msg = f"🧪 {name}: {detail}" if ok else self.t("free_single_failed", name=name, detail=detail)

        def show() -> None:
            self._upsert_free_row(item, status, detail)
            self._invalidate_owned_cache(include_steam=False)
            self._refresh_skipped_card_count()
            self._render_free_table(force=True)
            self._append(msg)
            self.status.set(msg)
        ui(show)

    def _on_free_row_activate(self, _index: int, entry: tuple[FreeItem, str, str]) -> None:
        item = entry[0]
        if item.appid:
            url = f"https://store.steampowered.com/app/{item.appid}/"
        elif item.subid:
            url = f"https://store.steampowered.com/sub/{item.subid}/"
        elif item.playtest_of:
            url = f"https://store.steampowered.com/app/{item.playtest_of}/"
        else:
            return
        dlog_debug("ui", f"Opening Free Package Steam URL: {url}")
        webbrowser.open(url)
        self.status.set(self.t("open_steam_page", name=item.display_name))

    def _apply_manual_skip_overlay(self, hist: ClaimedHistory) -> None:
        """Merge live UI manual skip / unskip actions into an active ``ClaimedHistory`` instance."""
        with self._claimed_lock:
            overlay = dict(self._manual_skip_overlay)
        for key, entry in overlay.items():
            if entry is None:
                hist.unskip(key)
            else:
                if entry.subid is not None:
                    hist.subids.add(entry.subid)
                if entry.appid is not None:
                    hist.appids.add(entry.appid)
                hist.fail_counts.pop(key, None)
                hist.skipped[key] = entry

    def _save_claimed_safe(self, hist: ClaimedHistory) -> None:
        """Thread-safe save that preserves any concurrent manual skip/unskip actions."""
        with self._claimed_lock:
            for key, entry in self._manual_skip_overlay.items():
                if entry is None:
                    hist.unskip(key)
                else:
                    if entry.subid is not None:
                        hist.subids.add(entry.subid)
                    if entry.appid is not None:
                        hist.appids.add(entry.appid)
                    hist.fail_counts.pop(key, None)
                    hist.skipped[key] = entry
            save_claimed(hist, cfg.CLAIMED_FREE_FILE)

    def _manual_skip_free_item(self, item: FreeItem) -> SkippedEntry:
        """Manually skip a Free Package right away (even while pipeline/cooldown is running)."""
        reason = self.t("free_manual_skip_reason")
        with self._claimed_lock:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            entry = hist.record_skipped(item, reason, category=SKIP_CAT_MANUAL, attempts=1)
            self._manual_skip_overlay[item.key] = entry
            save_claimed(hist, cfg.CLAIMED_FREE_FILE)
        with self._free_lock:
            self._free_item_states[item.key] = (CLAIM_SKIPPED, reason)
        self._invalidate_owned_cache()
        self._refresh_skipped_card_count()
        self._render_free_table(force=True)
        id_parts = []
        if item.appid is not None:
            id_parts.append(f"App {item.appid}")
        if item.subid is not None:
            id_parts.append(f"Sub {item.subid}")
        id_label = " / ".join(id_parts) or item.key
        msg = self.t("free_manual_skipped_log", name=item.display_name, id_label=id_label)
        self.status.set(msg)
        self._append(msg)
        return entry

    def _unskip_free_item(self, key: str) -> Optional[SkippedEntry]:
        """Remove a package from skipped history so it will be attempted again."""
        with self._claimed_lock:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            removed = hist.unskip(key)
            self._manual_skip_overlay[key] = None
            if removed is not None:
                save_claimed(hist, cfg.CLAIMED_FREE_FILE)
        if removed is None:
            return None
        with self._free_lock:
            self._free_item_states.pop(key, None)
        self._invalidate_owned_cache()
        self._free_session_skipped = max(0, self._free_session_skipped - 1)
        self._refresh_skipped_card_count()
        self._render_free_table(force=True)
        msg = self.t("free_skipped_retried_one", name=removed.display_name)
        self.status.set(msg)
        self._append(msg)
        return removed

    def _on_free_row_context_menu(self, _index: int, entry: tuple[FreeItem, str, str], event: tk.Event) -> None:
        item = entry[0]
        t = self.t
        with self._claimed_lock:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            already_skipped = item.key in hist.skipped
            skip_entry = hist.skipped.get(item.key)
        # Free-to-play games without a web licence (Simutrans …) can only be added by the Steam
        # client – for the game itself (no free SubID) or for a DLC's free base game.
        client_appid: Optional[int] = None
        if skip_entry is not None:
            if skip_entry.category == SKIP_CAT_BASE_GAME and "Steam client" in (skip_entry.reason or ""):
                client_appid = base_appid_from_reason(skip_entry.reason)
            elif skip_entry.category == SKIP_CAT_NO_FREE_SUB and item.appid:
                client_appid = item.appid
        menu = tk.Menu(
            self.root, tearoff=0, bg=CARD, fg=TEXT,
            activebackground="#2e5c8a", activeforeground="#ffffff",
            relief="flat", bd=1,
        )
        menu.add_command(label=t("free_ctx_claim_now"), command=lambda it=item: self._claim_single_free_item(it))
        if client_appid:
            label = t("free_ctx_add_base_client") if client_appid != item.appid else t("free_ctx_add_in_client")
            menu.add_command(label=label, command=lambda a=client_appid: self._add_in_steam_client(a))
        menu.add_separator()
        if already_skipped:
            menu.add_command(label=t("free_ctx_unskip"), command=lambda k=item.key: self._unskip_free_item(k))
        else:
            menu.add_command(label=t("free_ctx_skip"), command=lambda it=item: self._manual_skip_free_item(it))
        menu.add_separator()
        if item.filter_appid or item.subid:
            menu.add_command(label=t("free_ctx_open_steam"), command=lambda e=entry: self._on_free_row_activate(0, e))
            id_text = str(item.filter_appid or item.subid)
            id_label = f"App {item.filter_appid}" if item.filter_appid else f"Sub {item.subid}"

            def _copy_id(val: str = id_text, lbl: str = id_label) -> None:
                try:
                    self.root.clipboard_clear()
                    self.root.clipboard_append(val)
                    self.status.set(t("free_copied_id", id_label=lbl))
                except tk.TclError:
                    pass

            menu.add_command(label=t("free_ctx_copy_id"), command=_copy_id)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _add_in_steam_client(self, appid: int) -> None:
        """Hand a free-to-play game to the Steam client (``steam://install``).

        Steam adds such games only through the client (the web has no licence for them). The
        client shows its install window; closing it is fine – the game is in the library then.
        DLCs that waited for this base game come back by themselves on the next run.
        """
        try:
            webbrowser.open(f"steam://install/{int(appid)}")
        except Exception as exc:  # noqa: BLE001
            self._append(f"steam://install/{appid}: {exc}")
            return
        msg = self.t("free_client_add_started", appid=appid)
        self.status.set(msg)
        self._append(msg)
        self._invalidate_owned_cache()

    def _show_rows(self, rows: list[tuple[str, tuple, tuple]]) -> None:
        """Update the virtualized overview table in O(1) — stays smooth even with 20,000+ titles."""
        self.lib_vtable.set_data(rows, lambda _idx, r: (r[1], r[2]), key_fn=lambda r: r[0])

    def _filters_changed(self) -> None:
        s = self.settings
        for key in ("include_games", "include_free", "include_apps", "include_family", "include_extra"):
            setattr(s, key, bool(self.vars[key].get()))
        s.name_filter = self.vars["name_filter"].get()
        self._save_settings(s)
        self.lib_vtable.scroll_to(0)
        self._render()

    def _tick(self) -> None:
        """Once a second. Background work steps aside until the result is drawn, like in :meth:`_poll`:
        with three busy threads one round took half a second to a second, now under 0.1 (v4.6.1)."""
        give_way.window_works()
        try:
            self._tick_now()
        finally:
            try:
                self.root.after_idle(give_way.window_rests)
            except tk.TclError:     # the window is gone
                give_way.window_rests()

    def _overview_open(self) -> bool:
        """Is the overview the open tab of a window that can be seen?"""
        try:
            return self.tabs.select() == str(self.dashboard_tab) and self.root.state() not in ("iconic", "withdrawn")
        except tk.TclError:
            return False

    def _tick_now(self) -> None:
        now = time.monotonic()
        if self.playtime_scheduler is not None:
            self.playtime_snapshot = self.playtime_scheduler.snapshot()
            if self.playtime_snapshot.waiting_for_games:
                if not self._playtime_was_standby:
                    self._playtime_was_standby = True
                    self._append(self.t("standby_entered_playtime"))
                    self._append(self.t("steam_installed_log_hint"))
            else:
                self._playtime_was_standby = False
        else:
            self._playtime_was_standby = False

        if self.ach_scheduler is not None:
            self.ach_snapshot = self.ach_scheduler.snapshot()
            if self.ach_snapshot.waiting_for_games:
                if not self._ach_was_standby:
                    self._ach_was_standby = True
                    self._append(self.t("standby_entered_ach"))
                    self._append(self.t("steam_installed_log_hint"))
            else:
                self._ach_was_standby = False
        else:
            self._ach_was_standby = False

        # Live auto-refresh while Playtime or Achievements is active (running or Standby),
        # plus debounced background reconciliation for SubID-only or metadata-incomplete claims.
        any_watched = (
            (self.playtime_scheduler is not None and not self._pipeline_owns_playtime
             and self.playtime_scheduler.fixed_seconds is None)
            or (self.ach_scheduler is not None and not self._pipeline_owns_ach)
        )
        due_claim = (
            self._free_claim_refresh_at > 0.0
            and now >= self._free_claim_refresh_at
            and (any_watched or self.games is not None)
        )
        due_periodic = False
        if any_watched:
            interval_sec = max(0, int(self.settings.auto_refresh_minutes)) * 60.0
            if interval_sec > 0 and self._next_auto_refresh_at <= 0.0:
                self._next_auto_refresh_at = now + interval_sec
            due_periodic = interval_sec > 0 and self._next_auto_refresh_at > 0.0 and now >= self._next_auto_refresh_at
        else:
            self._next_auto_refresh_at = 0.0
            if self.games is None:
                self._free_claim_refresh_at = 0.0
        if (due_claim or due_periodic) and not self.loading:
            self._free_claim_refresh_at = 0.0
            self._load_library(
                lambda _games: None,
                force=True,
                include_achievements=(self.ach_scheduler is not None or self.view_mode == "achievements"),
                silent=True,
            )

        self._so_tick()
        self._stop_tick(now)
        self._maybe_run_free_watch()
        self._fl_tick()
        self._maybe_run_wishlist_check()
        self._renew_login_early()

        # Learn when the app is actually working (any mode) -> daily rhythm for wall-clock ETAs
        any_active = (self.playtime_scheduler is not None or self.ach_scheduler is not None
                      or self.pipeline_active or self.card_farmer is not None)
        if any_active:
            if self._activity_last_tick is not None:
                with self._eta_lock:
                    self.eta_stats.record_activity(max(0.0, min(10.0, now - self._activity_last_tick)))
            self._activity_last_tick = now
        else:
            self._activity_last_tick = None

        # Accumulate real wall-clock Free Packages runtime (including cooldown & pipeline) for rhythm ETA
        if self.pipeline_active and not self._free_login_wait:
            if self._free_eta_last_tick is not None:
                dt = max(0.0, min(10.0, now - self._free_eta_last_tick))
                with self._eta_lock:
                    self.eta_stats.record_free_progress(active_sec=dt)
                    if now - self._free_eta_last_save >= 30.0:
                        self._free_eta_last_save = now
                        try:
                            save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
                        except OSError:
                            pass
            self._free_eta_last_tick = now
        else:
            self._free_eta_last_tick = None
        self._limit_tick(now)
        self._check_own_play(now)
        self._check_other_device(now)
        if not self._account_busy:
            self._ff_check_play(now)
            self._check_schedule(now)
        self._check_accounts(now)
        self._spic_tick(now)
        self._pkgs_tick(now)
        if self._account_busy:
            self._event_desk.stop()
        else:
            if not self._stop_holds("events"):
                self._event_desk.tick(now)
            self._push_tick(now)
            self._relay_tick(now)
            self._morning.tick(now)
        self._tripwire.tick(now)
        self._rgb_tick()
        self._rank_tick(now)
        self._tray_tick(now)
        self._update_controls()
        self._update_total_eta()
        if self.view_mode == "free":
            self._update_free_eta_card()
        elif self._overview_open():     # nobody sees it otherwise; opening the tab draws it
            self._render()
        if hasattr(self, "log_tab") and self.tabs.select() == str(self.log_tab):
            self._update_log_file_info()
        self.root.after(REFRESH_MS, self._tick)

    # -- phone remote --------------------------------------------------------
    def _build_remote_group(self, inner: ttk.Frame, row: int) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("remote_group"), padding=(10, 6))
        self._settings_groups["remote_group"] = grp
        grp.columnconfigure(1, weight=1)
        ttk.Label(grp, text=t("rl_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 4))
        top = ttk.Frame(grp)
        top.grid(row=1, column=0, columnspan=3, sticky="w")
        self.vars["remote_enabled"] = tk.BooleanVar(value=bool(s.remote_enabled))
        ttk.Checkbutton(top, text=t("remote_enable"), variable=self.vars["remote_enabled"],
                        command=self._remote_toggle).pack(side="left")
        ttk.Label(top, text=t("remote_port") + ":").pack(side="left", padx=(16, 4))
        self.vars["remote_port"] = tk.StringVar(value=str(s.remote_port))
        port_box = ttk.Spinbox(top, from_=1024, to=65535, increment=1, width=7, textvariable=self.vars["remote_port"])
        port_box.pack(side="left")
        port_box.bind("<FocusOut>", lambda _e: self._remote_apply_port())
        port_box.bind("<Return>", lambda _e: self._remote_apply_port())
        self.remote_state_var = tk.StringVar(value="")
        ttk.Label(top, textvariable=self.remote_state_var, style="Hint.TLabel").pack(side="left", padx=(14, 0))

        self._remote_now = tk.StringVar(value=self.phone_relay.way_line())
        self._remote_now_label = ttk.Label(grp, textvariable=self._remote_now, font=("Segoe UI", 11, "bold"),
                                           foreground=ACCENT, wraplength=820, justify="left")
        self._remote_now_label.grid(row=2, column=0, columnspan=3, sticky="w", pady=(6, 2))

        tls_row = ttk.Frame(grp)
        tls_row.grid(row=3, column=0, columnspan=3, sticky="w", pady=(4, 0))
        self.vars["remote_tls"] = tk.BooleanVar(value=bool(s.remote_tls))
        ttk.Checkbutton(tls_row, text="🔒 " + t("remote_tls"), variable=self.vars["remote_tls"],
                        command=self._remote_apply_tls).pack(side="left")
        ttk.Label(tls_row, text=t("remote_renew")).pack(side="left", padx=(16, 4))
        self._renew_labels = {"never": t("remote_renew_never"), "start": t("remote_renew_start"),
                              "interval": t("remote_renew_interval")}
        self.vars["remote_cert_renew"] = tk.StringVar(value=self._renew_labels[s.remote_cert_renew])
        renew_box = ttk.Combobox(tls_row, state="readonly", width=22, textvariable=self.vars["remote_cert_renew"],
                                 values=list(self._renew_labels.values()))
        renew_box.pack(side="left")
        renew_box.bind("<<ComboboxSelected>>", lambda _e: self._remote_apply_tls())
        self.vars["remote_cert_every"] = tk.StringVar(value=str(s.remote_cert_every))
        every_box = ttk.Spinbox(tls_row, from_=1, to=999, increment=1, width=5,
                                textvariable=self.vars["remote_cert_every"], command=self._remote_apply_tls)
        every_box.pack(side="left", padx=(6, 4))
        every_box.bind("<FocusOut>", lambda _e: self._remote_apply_tls())
        every_box.bind("<Return>", lambda _e: self._remote_apply_tls())
        self._unit_labels = {"days": t("remote_unit_days"), "weeks": t("remote_unit_weeks")}
        self.vars["remote_cert_unit"] = tk.StringVar(value=self._unit_labels[s.remote_cert_unit])
        unit_box = ttk.Combobox(tls_row, state="readonly", width=8, textvariable=self.vars["remote_cert_unit"],
                                values=list(self._unit_labels.values()))
        unit_box.pack(side="left")
        unit_box.bind("<<ComboboxSelected>>", lambda _e: self._remote_apply_tls())
        self._remote_interval_widgets = (every_box, unit_box)

        body = ttk.Frame(grp)
        body.grid(row=4, column=0, columnspan=3, sticky="w", pady=(6, 2))
        self.remote_body = body
        self.remote_qr = tk.Canvas(body, width=184, height=184, bg="white", highlightthickness=0, bd=0)
        self.remote_qr.grid(row=1, column=0, rowspan=7, sticky="nw", padx=(0, 16))
        ttk.Label(body, text=t("rl_part_home"), font=("Segoe UI", 10, "bold")
                  ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))
        ttk.Label(body, text=t("rl_home_steps"), wraplength=560, justify="left").grid(row=1, column=1, sticky="w")
        code_row = ttk.Frame(body)
        code_row.grid(row=2, column=1, sticky="w", pady=(8, 4))
        ttk.Label(code_row, text=t("remote_code") + ":").pack(side="left")
        self.remote_code_var = tk.StringVar(value="")
        ttk.Label(code_row, textvariable=self.remote_code_var, font=("Segoe UI", 16, "bold"),
                  foreground=ACCENT).pack(side="left", padx=(6, 12))
        ttk.Button(code_row, text=t("remote_new_code"), command=self._remote_new_token).pack(side="left")
        ttk.Button(code_row, text="🔑 " + t("remote_otp_password"), command=self._remote_secret_dialog
                   ).pack(side="left", padx=(8, 0))
        ttk.Label(body, text=t("rl_addr_title"), style="Muted.TLabel").grid(row=3, column=1, sticky="w")
        self.remote_addr_frame = ttk.Frame(body)
        self.remote_addr_frame.grid(row=4, column=1, sticky="w")
        ttk.Label(body, text=t("rl_pick_hint"), style="Hint.TLabel", wraplength=560, justify="left"
                  ).grid(row=5, column=1, sticky="w", pady=(4, 0))
        self.remote_fp_var = tk.StringVar(value="")
        ttk.Label(body, textvariable=self.remote_fp_var, style="Muted.TLabel").grid(row=6, column=1, sticky="w",
                                                                                    pady=(6, 0))
        self.remote_tls_hint = ttk.Label(body, text=t("remote_tls_hint"), style="Hint.TLabel", wraplength=560,
                                         justify="left")
        self.remote_tls_hint.grid(row=7, column=1, sticky="w")
        self._remote_addrs: list[tuple[str, str]] = []
        self._remote_pick = tk.IntVar(value=-1)
        self._build_relay_group(grp).grid(row=5, column=0, columnspan=3, sticky="we", pady=(10, 0))
        self._remote_refresh_ui()

    def _remote_refresh_ui(self) -> None:
        if not hasattr(self, "remote_state_var"):
            return
        t, s = self.t, self.settings
        server = getattr(self, "_remote_server", None)
        running = bool(server and server.running)
        err = getattr(self, "_remote_error", "")
        if err:
            self.remote_state_var.set(err)
        elif s.remote_enabled:
            self.remote_state_var.set(t("remote_active") if running else t("remote_off"))
        else:
            self.remote_state_var.set("")
        if not (s.remote_enabled and running):
            self.remote_body.grid_remove()
            self._remote_now_label.grid_remove()
            return
        self.remote_body.grid()
        self._remote_now_label.grid()
        self.remote_code_var.set(remote_server.pretty_token(s.remote_token))
        for w in self._remote_interval_widgets:
            w.configure(state=("normal" if s.remote_cert_renew == "interval" else "disabled")
                        if w.winfo_class() == "TSpinbox" else
                        ("readonly" if s.remote_cert_renew == "interval" else "disabled"))
        tls = server.tls if server is not None and server.encrypted else None
        if tls is not None:
            self.remote_fp_var.set(f"🔒 {t('remote_fp')}: {remote_tls.pretty_fingerprint(tls.fingerprint)}")
            self.remote_tls_hint.grid()
        else:
            self.remote_fp_var.set("")
            self.remote_tls_hint.grid_remove()
        scheme = "https" if tls is not None else "http"
        for w in self.remote_addr_frame.winfo_children():
            w.destroy()
        kinds = {"home": t("remote_kind_home"), "tailscale": t("remote_kind_tailscale"), "other": t("remote_kind_other")}
        if not self._remote_addrs:
            ttk.Label(self.remote_addr_frame, text=t("remote_no_address"), style="Hint.TLabel").pack(anchor="w")
        self._remote_pick.set(remote_server.used_address(self._remote_addrs, s.remote_address))
        for i, (ip, kind) in enumerate(self._remote_addrs):
            ttk.Radiobutton(self.remote_addr_frame, text=f"{scheme}://{ip}:{s.remote_port}   ({kinds[kind]})",
                            value=i, variable=self._remote_pick, command=self._remote_choose).pack(anchor="w")
        self._remote_draw_qr()

    def _remote_choose(self) -> None:
        """The address in the QR code stays until another one is confirmed."""
        used = remote_server.used_address(self._remote_addrs, self.settings.remote_address)
        new = self._remote_pick.get()
        if new == used:
            return
        old_ip, new_ip = self._remote_addrs[used][0], self._remote_addrs[new][0]
        if messagebox.askyesno(self.t("remote_group"), self.t("rl_addr_ask", old=old_ip, new=new_ip)):
            self.settings.remote_address = new_ip
            self._save_settings(self.settings)
        self._remote_refresh_ui()

    def _remote_draw_qr(self) -> None:
        canvas = self.remote_qr
        canvas.delete("all")
        if not self._remote_addrs:
            return
        idx = remote_server.used_address(self._remote_addrs, self.settings.remote_address)
        ip = self._remote_addrs[idx][0]
        server = getattr(self, "_remote_server", None)
        tls = server.tls if server is not None and server.encrypted else None
        url = remote_server.remote_url(ip, self.settings.remote_port, self.settings.remote_token,
                                       tls.fingerprint if tls else "", self.settings.remote_pair_secret)
        size = int(canvas.cget("width"))
        rows = qr.matrix(url)
        if rows is None:
            canvas.create_text(size / 2, size / 2, text=self.t("qr_missing", package=qr.PACKAGE), width=size - 20,
                               fill="black")
            return
        n = len(rows)
        border = 10
        cell = (size - 2 * border) / n
        for y in range(n):
            for x in range(n):
                if rows[y][x]:
                    x0, y0 = border + x * cell, border + y * cell
                    canvas.create_rectangle(x0, y0, x0 + cell + 0.5, y0 + cell + 0.5, fill="black", width=0)

    def _remote_start(self) -> None:
        s = self.settings
        if not s.remote_token:
            s.remote_token = remote_server.generate_token()
            self._save_settings(s)
        if getattr(self, "_remote_server", None) is None:
            bridge = remote_server.UiThreadBridge(self, lambda fn: self.events.put(("call", fn)))
            self._remote_server = remote_server.RemoteServer(bridge, version=__version__, app_kind="python")
        tls = self._remote_cert()
        try:
            try:
                self._remote_server.start(int(s.remote_port), s.remote_token, tls=tls,
                                          pair_secret=s.remote_pair_secret)
            except (ssl.SSLError, ValueError) as exc:
                self._append(self.t("remote_tls_failed", error=exc), level=LVL_WARN, component="remote")
                self._remote_server.start(int(s.remote_port), s.remote_token)
            self._remote_error = ""
            if tls is not None and not getattr(self, "_remote_cert_timer", None):
                self._remote_cert_timer = self.root.after(600_000, self._remote_cert_tick)
            self._remote_addrs = remote_server.local_addresses()
            self._append(self.t("remote_log_started", port=s.remote_port,
                                ips=", ".join(ip for ip, _ in self._remote_addrs) or "–"))
        except OSError as exc:
            self._remote_error = self.t("remote_port_busy", port=s.remote_port)
            self._append(f"{self._remote_error} ({exc})", level=LVL_WARN, component="remote")
        self._remote_refresh_ui()

    def _remote_cert(self, starting: Optional[bool] = None) -> Optional[remote_tls.CertInfo]:
        """The certificate to use (made or renewed as the settings say), None without encryption."""
        s = self.settings
        if not s.remote_tls:
            return None
        if not s.remote_pair_secret:
            s.remote_pair_secret = remote_tls.new_pair_secret()
            self._save_settings(s)
        if starting is None:
            starting = not getattr(self, "_remote_cert_checked", False)
        self._remote_cert_checked = True
        try:
            info = remote_tls.CertStore(cfg.DATA_DIR).ensure(s.remote_cert_renew, s.remote_cert_every,
                                                            s.remote_cert_unit, starting=starting)
        except (OSError, RuntimeError) as exc:  # RuntimeError: 'cryptography' is not installed
            self._append(self.t("remote_tls_failed", error=exc), level=LVL_WARN, component="remote")
            return None
        if info.renewed:
            self._append(self.t("remote_log_cert_new", fp=remote_tls.pretty_fingerprint(info.fingerprint, 4)),
                         component="remote")
        return info

    def _remote_cert_tick(self) -> None:
        """Renews the certificate while the program runs ("every X days/weeks")."""
        self._remote_cert_timer = self.root.after(600_000, self._remote_cert_tick)
        server = getattr(self, "_remote_server", None)
        if server is None or not server.running or not server.encrypted:
            return
        if self.settings.remote_cert_renew != "interval" or server.tls is None:
            return
        if not remote_tls.renew_due("interval", server.tls.created, self.settings.remote_cert_every,
                                    self.settings.remote_cert_unit, starting=False):
            return
        info = self._remote_cert(starting=False)
        if info is not None:
            try:
                server.reload_tls(info)
            except (ssl.SSLError, OSError) as exc:
                self._append(self.t("remote_tls_failed", error=exc), level=LVL_WARN, component="remote")
            self._remote_refresh_ui()

    def _remote_apply_tls(self) -> None:
        s = self.settings
        tls_on = bool(self.vars["remote_tls"].get())
        renew = next((k for k, v in self._renew_labels.items() if v == self.vars["remote_cert_renew"].get()),
                     s.remote_cert_renew)
        unit = next((k for k, v in self._unit_labels.items() if v == self.vars["remote_cert_unit"].get()),
                    s.remote_cert_unit)
        try:
            every = max(1, min(int(str(self.vars["remote_cert_every"].get()).strip()), 999))
        except ValueError:
            every = s.remote_cert_every
        self.vars["remote_cert_every"].set(str(every))
        restart = tls_on != s.remote_tls
        if (tls_on, renew, every, unit) == (s.remote_tls, s.remote_cert_renew, s.remote_cert_every,
                                            s.remote_cert_unit):
            return
        s.remote_tls, s.remote_cert_renew, s.remote_cert_every, s.remote_cert_unit = tls_on, renew, every, unit
        self._save_settings(s)
        if restart and s.remote_enabled:
            self._remote_start()
        else:
            self._remote_refresh_ui()

    def _remote_stop(self) -> None:
        server = getattr(self, "_remote_server", None)
        if server is not None:
            server.stop()

    def _remote_toggle(self) -> None:
        s = self.settings
        s.remote_enabled = bool(self.vars["remote_enabled"].get())
        self._save_settings(s)
        if s.remote_enabled:
            self._remote_start()
        else:
            self._remote_stop()
            self._remote_error = ""
            self._append(self.t("remote_log_stopped"))
            self._remote_refresh_ui()

    def _remote_apply_port(self) -> None:
        try:
            port = int(str(self.vars["remote_port"].get()).strip())
        except ValueError:
            port = self.settings.remote_port
        port = max(1024, min(port, 65535))
        self.vars["remote_port"].set(str(port))
        if port == self.settings.remote_port:
            return
        self.settings.remote_port = port
        self._save_settings(self.settings)
        if self.settings.remote_enabled:
            self._remote_start()

    def _remote_new_token(self) -> None:
        if not messagebox.askyesno(self.t("title"), self.t("remote_new_code_confirm")):
            return
        self.settings.remote_token = remote_server.generate_token()
        # A new secret too: phones paired before cannot take over later certificates any more.
        self.settings.remote_pair_secret = remote_tls.new_pair_secret()
        self._save_settings(self.settings)
        if self.settings.remote_enabled:
            self._remote_start()

    def _remote_secret_dialog(self) -> None:
        """v3.6.5: the password the one-time codes are made from – generated (128 characters)
        or typed (16 to 128). Paired phones have to scan the QR code again afterwards."""
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("remote_otp_password"))
        win.configure(bg=PANEL)
        win.transient(self.root)
        frm = ttk.Frame(win, padding=12)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text=t("remote_otp_intro"), wraplength=560, justify="left").pack(anchor="w")
        current = self.settings.remote_pair_secret
        ttk.Label(frm, text=t("remote_otp_current", n=len(current)), style="Muted.TLabel").pack(anchor="w", pady=(6, 2))
        value = tk.StringVar(value="")
        entry = ttk.Entry(frm, textvariable=value, show="•", width=72, font=("Consolas", 10))
        entry.pack(anchor="w", fill="x", pady=(4, 2))
        show = tk.BooleanVar(value=False)
        ttk.Checkbutton(frm, text=t("remote_otp_show"), variable=show,
                        command=lambda: entry.configure(show="" if show.get() else "•")).pack(anchor="w")
        info = tk.StringVar(value=t("remote_otp_length", n=0))
        ttk.Label(frm, textvariable=info, style="Hint.TLabel").pack(anchor="w", pady=(2, 6))

        def update(*_a: object) -> None:
            text = value.get()
            problem = remote_tls.secret_problem(text) if text else "short"
            info.set(t("remote_otp_length", n=len(text)) + ("" if not problem else " · " + t("remote_otp_bad_" + problem)))
            use_btn.configure(state="normal" if not problem else "disabled")

        def generate() -> None:
            value.set(remote_tls.generate_password())

        def use() -> None:
            text = value.get()
            if remote_tls.secret_problem(text):
                return
            if not messagebox.askyesno(t("title"), t("remote_otp_confirm"), parent=win):
                return
            self.settings.remote_pair_secret = text
            self._save_settings(self.settings)
            self._sync_log_secrets()
            win.destroy()
            if self.settings.remote_enabled:
                self._remote_start()
            else:
                self._remote_refresh_ui()

        btns = ttk.Frame(frm)
        btns.pack(anchor="w", pady=(4, 0))
        ttk.Button(btns, text="🎲 " + t("remote_otp_generate"), command=generate).pack(side="left")
        use_btn = ttk.Button(btns, text=t("remote_otp_use"), style="Accent.TButton", command=use, state="disabled")
        use_btn.pack(side="left", padx=(8, 0))
        ttk.Button(btns, text=t("close_ask_cancel"), command=win.destroy).pack(side="left", padx=(8, 0))
        value.trace_add("write", update)
        entry.focus_set()

    # -- AI assistants (MCP, v3.5.3) ------------------------------------------
    # v3.8.0 stats & achievement editor (B): every option of the editor window, defaults = recommended
    _EDITOR_BOOLS = ("stats_editor_enabled", "stats_show_protected", "stats_show_avgrate", "stats_respect_limits",
                     "stats_respect_increment_only", "stats_respect_max_change", "stats_edit_protected",
                     "stats_backup", "stats_reset_enabled", "stats_reset_achievements_too", "achv_confirm",
                     "achv_fetch_percent", "achv_allow_protected")
    _EDITOR_NUMBERS = ("stats_float_decimals", "stats_warn_percent", "stats_warn_absolute", "stats_backup_keep",
                       "stats_save_wait_seconds")

    def _build_editor_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text="📊 " + t("editor_group"), padding=(10, 6))
        self._settings_groups["editor_group"] = grp
        ttk.Label(grp, text=t("editor_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        for key in self._EDITOR_BOOLS:
            self.vars[key] = tk.BooleanVar(value=bool(getattr(s, key)))
        for key in self._EDITOR_NUMBERS:
            self.vars[key] = tk.StringVar(value=f"{getattr(s, key):g}" if isinstance(getattr(s, key), float)
                                          else str(getattr(s, key)))

        def section(key: str) -> None:
            ttk.Label(grp, text=t(key), style="Hint.TLabel").pack(anchor="w", pady=(6, 1))

        def check(key: str) -> None:
            ttk.Checkbutton(grp, text=t(key), variable=self.vars[key]).pack(anchor="w")

        def number(key: str, lo: float, hi: float, step: float, width: int = 8) -> None:
            row = ttk.Frame(grp)
            row.pack(anchor="w", pady=1)
            ttk.Label(row, text=t(key)).pack(side="left")
            ttk.Spinbox(row, from_=lo, to=hi, increment=step, width=width,
                        textvariable=self.vars[key]).pack(side="left", padx=(6, 0))

        section("editor_section_stats")
        check("stats_editor_enabled")
        check("stats_show_protected")
        check("stats_show_avgrate")
        number("stats_float_decimals", 0, 6, 1, 4)
        section("editor_section_safety")
        check("stats_respect_limits")
        check("stats_respect_increment_only")
        check("stats_respect_max_change")
        check("stats_edit_protected")
        section("editor_section_warn")
        self._stats_confirm_labels = {m: t("stats_confirm_" + m) for m in stats_editor.CONFIRM_MODES}
        self.vars["stats_confirm"] = tk.StringVar(value=self._stats_confirm_labels.get(
            s.stats_confirm, self._stats_confirm_labels["always"]))
        row = ttk.Frame(grp)
        row.pack(anchor="w", pady=1)
        ttk.Label(row, text=t("stats_confirm_label")).pack(side="left")
        ttk.Combobox(row, values=list(self._stats_confirm_labels.values()), width=30, state="readonly",
                     textvariable=self.vars["stats_confirm"]).pack(side="left", padx=(6, 0))
        number("stats_warn_percent", 0, 1_000_000, 100, 10)
        number("stats_warn_absolute", 0, 2_000_000_000, 1000, 12)
        ttk.Label(grp, text=t("stats_warn_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w")
        section("editor_section_backup")
        check("stats_backup")
        number("stats_backup_keep", 0, 1000, 1, 6)
        number("stats_save_wait_seconds", 1, 120, 1, 5)
        check("stats_reset_enabled")
        check("stats_reset_achievements_too")
        section("editor_section_ach")
        check("achv_confirm")
        check("achv_fetch_percent")
        check("achv_allow_protected")
        self._achv_filter_labels = {m: t("achv_show_" + m) for m in stats_editor.ACHV_FILTERS}
        self.vars["achv_default_filter"] = tk.StringVar(value=self._achv_filter_labels.get(
            s.achv_default_filter, self._achv_filter_labels["all"]))
        row = ttk.Frame(grp)
        row.pack(anchor="w", pady=1)
        ttk.Label(row, text=t("achv_default_filter")).pack(side="left")
        ttk.Combobox(row, values=list(self._achv_filter_labels.values()), width=18, state="readonly",
                     textvariable=self.vars["achv_default_filter"]).pack(side="left", padx=(6, 0))

    def _editor_apply(self) -> None:
        """Copy the editor options from the form into the settings (invalid numbers keep the old value)."""
        if "stats_editor_enabled" not in self.vars:
            return
        s = self.settings
        values: dict = {k: getattr(s, k) for k in stats_editor.DEFAULTS}
        for key in self._EDITOR_BOOLS:
            values[key] = bool(self.vars[key].get())
        for key in self._EDITOR_NUMBERS:
            text = str(self.vars[key].get()).strip().replace(",", ".")
            try:
                float(text)
                values[key] = text
            except ValueError:
                pass
        chosen = self.vars["stats_confirm"].get()
        values["stats_confirm"] = next((m for m, lbl in self._stats_confirm_labels.items() if lbl == chosen),
                                       s.stats_confirm)
        chosen = self.vars["achv_default_filter"].get()
        values["achv_default_filter"] = next((m for m, lbl in self._achv_filter_labels.items() if lbl == chosen),
                                             s.achv_default_filter)
        for key, value in stats_editor.normalize_options(values).items():
            setattr(s, key, value)
    # ---- v3.7.9: encryption (AES-256-GCM, master key in the system vault) + transfer package ----

    def _build_security_group(self, inner: ttk.Frame) -> None:
        t = self.t
        grp = ttk.Labelframe(inner, text=t("security_group"), padding=(10, 6))
        self._settings_groups["security_group"] = grp
        ttk.Label(grp, text=t("security_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        self.security_state_var = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self.security_state_var, style="Hint.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        row = ttk.Frame(grp)
        row.pack(anchor="w")
        ttk.Button(row, text="📦 " + t("transfer_export"), command=self._transfer_export).pack(side="left")
        ttk.Button(row, text="📥 " + t("transfer_import"), command=self._transfer_import).pack(side="left", padx=(8, 0))
        ttk.Label(grp, text=t("transfer_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(4, 0))
        self._security_refresh()

    def _security_refresh(self) -> None:
        from . import key_vault
        key = key_vault.master_key()
        vault = key_vault.vault_name()
        if key is None:
            text = self.t("security_state_locked", vault=self.t("vault_" + (vault or "file").replace("-", "_")),
                          error=key_vault.last_error() or "?")
        else:
            text = self.t("security_state_ok", vault=self.t("vault_" + vault.replace("-", "_")))
            if vault == "file":
                text += " " + self.t("vault_file_warning", path=str(key_vault.key_file()))
        if getattr(self, "security_state_var", None) is not None:
            self.security_state_var.set(text)

    def _ask_transfer_password(self, confirm: bool) -> Optional[str]:
        """Small modal dialog: password (twice when ``confirm``). None = cancelled."""
        from . import transfer_pack
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("transfer_password_title"))
        win.transient(self.root)
        win.resizable(False, False)
        frame = ttk.Frame(win, padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("transfer_password_export" if confirm else "transfer_password_import",
                                n=transfer_pack.MIN_PASSWORD), wraplength=420, justify="left"
                  ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
        first, second = tk.StringVar(), tk.StringVar()
        ttk.Label(frame, text=t("transfer_password")).grid(row=1, column=0, sticky="w")
        entry = ttk.Entry(frame, textvariable=first, show="•", width=36)
        entry.grid(row=1, column=1, sticky="we", padx=(8, 0))
        if confirm:
            ttk.Label(frame, text=t("transfer_password_again")).grid(row=2, column=0, sticky="w", pady=(4, 0))
            ttk.Entry(frame, textvariable=second, show="•", width=36).grid(row=2, column=1, sticky="we",
                                                                         padx=(8, 0), pady=(4, 0))
        problem = tk.StringVar(value="")
        ttk.Label(frame, textvariable=problem, foreground="#c0392b").grid(row=3, column=0, columnspan=2, sticky="w")
        result: list[Optional[str]] = [None]

        def ok(*_a) -> None:
            pw = first.get()
            if confirm and len(pw) < transfer_pack.MIN_PASSWORD:
                problem.set(t("transfer_password_short", n=transfer_pack.MIN_PASSWORD))
                return
            if confirm and pw != second.get():
                problem.set(t("transfer_password_mismatch"))
                return
            if not pw:
                return
            result[0] = pw
            win.destroy()

        buttons = ttk.Frame(frame)
        buttons.grid(row=4, column=0, columnspan=2, sticky="e", pady=(10, 0))
        ttk.Button(buttons, text="OK", style="Accent.TButton", command=ok).pack(side="left")
        ttk.Button(buttons, text=t("transfer_cancel"),
                   command=win.destroy).pack(side="left", padx=(8, 0))
        win.bind("<Return>", ok)
        win.bind("<Escape>", lambda _e: win.destroy())
        entry.focus_set()
        try:
            win.grab_set()
        except tk.TclError:
            pass
        self.root.wait_window(win)
        return result[0]

    def _transfer_secrets(self) -> dict:
        """The secrets as they are now (form fields win over the stored settings)."""
        from . import secret_box
        s = self.settings
        values = {k: str(getattr(s, k, "") or "") for k in secret_box.SECRET_KEYS}
        for k in ("api_key", "itad_key", "igdb_client_secret", "free_sessionid", "free_steam_login_secure"):
            if k in self.vars:
                values[k] = str(self.vars[k].get() or "")
        return values

    def _transfer_export(self) -> None:
        from . import transfer_pack
        t = self.t
        secrets_now = transfer_pack.build_content(self._transfer_secrets(), cfg.DATA_DIR, f"python {__version__}")
        if not secrets_now["secrets"]:
            messagebox.showinfo(t("security_group"), t("transfer_nothing"), parent=self.root)
            return
        password = self._ask_transfer_password(confirm=True)
        if not password:
            return
        target = filedialog.asksaveasfilename(parent=self.root, title=t("transfer_export"),
                                              initialfile=transfer_pack.default_name(),
                                              defaultextension=transfer_pack.SUFFIX,
                                              filetypes=[(t("transfer_filetype"), "*" + transfer_pack.SUFFIX)])
        if not target:
            return
        try:
            transfer_pack.write_file(Path(target), secrets_now, password)
        except (OSError, safe_store.StoreError, transfer_pack.TransferError) as exc:
            messagebox.showerror(t("security_group"), str(exc), parent=self.root)
            return
        self._append(t("transfer_exported", file=Path(target).name, n=len(secrets_now["secrets"])), component="security")
        messagebox.showinfo(t("security_group"), t("transfer_exported", file=Path(target).name,
                                                    n=len(secrets_now["secrets"])), parent=self.root)

    def _transfer_import(self) -> None:
        from . import transfer_pack
        t = self.t
        source = filedialog.askopenfilename(parent=self.root, title=t("transfer_import"),
                                            filetypes=[(t("transfer_filetype"), "*" + transfer_pack.SUFFIX),
                                                       ("*", "*")])
        if not source:
            return
        password = self._ask_transfer_password(confirm=False)
        if not password:
            return
        try:
            content = transfer_pack.read_file(Path(source), password)
        except transfer_pack.TransferError as exc:
            key = "transfer_wrong_password" if exc.code == "password" else "transfer_bad_file"
            messagebox.showerror(t("security_group"), t(key), parent=self.root)
            return
        secrets_in = transfer_pack.secrets_of(content)
        s = self.settings
        for k, v in secrets_in.items():
            setattr(s, k, v)
            if k in self.vars:
                self.vars[k].set(v)
        if secrets_in.get("free_sessionid") or secrets_in.get("free_steam_login_secure"):
            s.free_save_cookies = True
            if "free_save_cookies" in self.vars:
                self.vars["free_save_cookies"].set(True)
        files = transfer_pack.restore_files(content, cfg.DATA_DIR)
        ok = self._save_settings()
        msg = t("transfer_imported", n=len(secrets_in))
        if files:
            msg += " " + t("transfer_imported_remote")
        self._append(msg, component="security")
        if ok:
            messagebox.showinfo(t("security_group"), msg, parent=self.root)

    def _build_ai_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("ai_group"), padding=(10, 6))
        self._settings_groups["ai_group"] = grp
        grp.columnconfigure(1, weight=1)
        ttk.Label(grp, text=t("ai_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 4))
        top = ttk.Frame(grp)
        top.grid(row=1, column=0, columnspan=3, sticky="w")
        self.vars["ai_enabled"] = tk.BooleanVar(value=bool(s.ai_enabled))
        ttk.Checkbutton(top, text="🤖 " + t("ai_enable"), variable=self.vars["ai_enabled"],
                        command=self._ai_toggle).pack(side="left")
        ttk.Label(top, text=t("remote_port") + ":").pack(side="left", padx=(16, 4))
        self.vars["ai_port"] = tk.StringVar(value=str(s.ai_port))
        port_box = ttk.Spinbox(top, from_=1024, to=65535, increment=1, width=7, textvariable=self.vars["ai_port"])
        port_box.pack(side="left")
        port_box.bind("<FocusOut>", lambda _e: self._ai_apply_port())
        port_box.bind("<Return>", lambda _e: self._ai_apply_port())
        self.ai_state_var = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self.ai_state_var, style="Hint.TLabel").grid(row=2, column=0, columnspan=3,
                                                                                sticky="w", pady=(1, 0))

        ctl = ttk.Frame(grp)
        ctl.grid(row=3, column=0, columnspan=3, sticky="w", pady=(2, 0))
        self.vars["ai_control"] = tk.BooleanVar(value=bool(s.ai_control))
        self.ai_control_box = ttk.Checkbutton(ctl, text="🎮 " + t("ai_control"), variable=self.vars["ai_control"],
                                              command=self._ai_apply_control)
        self.ai_control_box.pack(side="left")
        ttk.Label(grp, text=t("ai_control_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 2))

        body = ttk.Frame(grp)
        body.grid(row=5, column=0, columnspan=3, sticky="w", pady=(4, 2))
        self.ai_body = body
        steps = ttk.Frame(body)
        steps.pack(anchor="w", fill="x")
        ttk.Button(steps, text="⚡ " + t("ai_wiz_title"), style="Accent.TButton",
                   command=lambda: ai_connect.open_window(self, PANEL)).pack(side="left")
        ttk.Button(steps, text="🧩 " + t("ai_other_apps"), command=self._ai_setup_dialog).pack(side="left", padx=(8, 0))
        ttk.Label(body, text=t("ai_connect_hint"), style="Hint.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(2, 6))
        addr = ttk.Frame(body)
        addr.pack(anchor="w", fill="x", pady=(0, 2))
        ttk.Label(addr, text=t("ai_address") + ":").pack(side="left")
        self.ai_url_var = tk.StringVar(value="")
        ttk.Label(addr, textvariable=self.ai_url_var, style="Hint.TLabel").pack(side="left", padx=(6, 8))
        ttk.Button(addr, text="📋 " + t("ai_copy"), style="Compact.TButton",
                   command=lambda: self._ai_copy(ai_server.endpoint_url(self.settings.ai_port))).pack(side="left")
        keyrow = ttk.Frame(body)
        keyrow.pack(anchor="w", fill="x", pady=(0, 2))
        ttk.Label(keyrow, text=t("ai_key") + ":").pack(side="left")
        self.ai_key_var = tk.StringVar(value="")
        ttk.Label(keyrow, textvariable=self.ai_key_var, font=("Consolas", 10)).pack(side="left", padx=(6, 8))
        self._ai_key_visible = False
        self.ai_show_btn = ttk.Button(keyrow, text="👁 " + t("ai_show"), style="Compact.TButton",
                                      command=self._ai_toggle_key)
        self.ai_show_btn.pack(side="left")
        ttk.Button(keyrow, text="📋 " + t("ai_copy"), style="Compact.TButton",
                   command=lambda: self._ai_copy(self.settings.ai_key)).pack(side="left", padx=(6, 0))
        ttk.Button(keyrow, text="🔄 " + t("ai_new_key"), style="Compact.TButton",
                   command=self._ai_new_key).pack(side="left", padx=(6, 0))
        self.ai_client_var = tk.StringVar(value="")
        ttk.Label(body, textvariable=self.ai_client_var, style="Muted.TLabel").pack(anchor="w", pady=(2, 0))
        ttk.Label(body, text=t("ai_safety"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(4, 0))
        self._build_ai_advanced(body)
        self._ai_refresh_ui()

    def _build_ai_advanced(self, body: ttk.Frame) -> None:
        """v3.9.9, folded: which tools an AI may use, limits, the plugin's file, test, the old way to connect."""
        t, s = self.t, self.settings
        btn = ttk.Button(body, text=t("ai_advanced") + " ▸", style="Compact.TButton")
        btn.pack(anchor="w", pady=(6, 0))
        adv = ttk.Frame(body)
        ttk.Label(adv, text=t("ai_tools_title")).pack(anchor="w", pady=(4, 0))
        ttk.Label(adv, text=t("ai_tools_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).pack(anchor="w", pady=(0, 2))
        grid = ttk.Frame(adv)
        grid.pack(anchor="w")
        self._ai_tool_vars: dict[str, tk.BooleanVar] = {}
        for i, name in enumerate(mcp_core.tool_names()):
            var = self._ai_tool_vars[name] = tk.BooleanVar(value=name not in s.ai_blocked_tools)
            mark = "🎮 " if name in mcp_core.CONTROL_TOOLS else "👁 "
            ttk.Checkbutton(grid, text=mark + t("ai_tool_" + name), variable=var, command=self._ai_apply_advanced
                            ).grid(row=i // 2, column=i % 2, sticky="w", padx=(0, 18), pady=1)
        for key, low, high, best in cfg.AI_LIMITS:
            row = ttk.Frame(adv)
            row.pack(anchor="w", pady=(4, 0))
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            box = ttk.Spinbox(row, from_=low, to=high, increment=1, width=6, textvariable=self.vars[key],
                              command=self._ai_apply_advanced)
            box.pack(side="left")
            box.bind("<FocusOut>", lambda _e: self._ai_apply_advanced())
            box.bind("<Return>", lambda _e: self._ai_apply_advanced())
            ttk.Label(row, text=t(key, n=best)).pack(side="left", padx=(6, 0))
        self.vars["ai_plugin_link"] = tk.BooleanVar(value=s.ai_plugin_link)
        link = ttk.Frame(adv)
        link.pack(anchor="w", pady=(6, 0))
        ttk.Checkbutton(link, variable=self.vars["ai_plugin_link"],
                        command=lambda: self.ai_link_plugin(bool(self.vars["ai_plugin_link"].get()))
                        ).pack(side="left", anchor="n")
        ttk.Label(link, text=t("ai_plugin_link"), wraplength=600, justify="left").pack(side="left")
        row = ttk.Frame(adv)
        row.pack(anchor="w", pady=(6, 0))
        ttk.Button(row, text="🩺 " + t("ai_test"), style="Compact.TButton", command=self._ai_test).pack(side="left")
        ttk.Button(row, text=t("ai_direct"), style="Compact.TButton", command=self._ai_connect_claude
                   ).pack(side="left", padx=(8, 0))
        self.ai_test_var = tk.StringVar(value="")
        ttk.Label(adv, textvariable=self.ai_test_var, style="Hint.TLabel").pack(anchor="w", pady=(2, 0))

        def toggle() -> None:
            if adv.winfo_manager():
                adv.pack_forget()
                btn.configure(text=t("ai_advanced") + " ▸")
            else:
                adv.pack(anchor="w", fill="x")
                btn.configure(text=t("ai_advanced") + " ▾")

        btn.configure(command=toggle)
        self._ai_adv_toggle = toggle

    def _ai_apply_advanced(self) -> None:
        s = self.settings
        blocked = sorted(name for name, var in self._ai_tool_vars.items() if not var.get())
        changed = blocked != s.ai_blocked_tools
        s.ai_blocked_tools = blocked
        for key, low, high, _best in cfg.AI_LIMITS:
            try:
                value = max(low, min(int(str(self.vars[key].get()).strip()), high))
            except ValueError:
                value = getattr(s, key)
            self.vars[key].set(str(value))
            changed = changed or value != getattr(s, key)
            setattr(s, key, value)
        self._ai_push_limits()
        if changed:
            self._save_settings(s)

    def _ai_push_limits(self) -> None:
        server = getattr(self, "_ai_server", None)
        if server is not None:
            server.max_failures = self.settings.ai_lock_tries
            server.lockout_seconds = float(self.settings.ai_lock_seconds)

    def ai_link_plugin(self, on: bool) -> None:
        """Writes/removes the file in which the Claude plugin/extension finds port and key. Raises OSError."""
        s = self.settings
        if s.ai_plugin_link != on:
            s.ai_plugin_link = on
            self._save_settings(s)
        if "ai_plugin_link" in self.vars:
            self.vars["ai_plugin_link"].set(on)
        self._ai_sync_link()

    def _ai_sync_link(self) -> None:
        s = self.settings
        if s.ai_enabled and s.ai_plugin_link and s.ai_key:
            mcp_setup.write_connection(s.ai_port, s.ai_key)
        else:
            mcp_setup.remove_connection()

    def _ai_test(self) -> None:
        port, key = int(self.settings.ai_port), self.settings.ai_key
        self.ai_test_var.set("…")

        def show(result: tuple[bool, str]) -> None:
            ok, info = result
            self.ai_test_var.set("✔ " + self.t("ai_wiz_answers", n=info) if ok else
                                 "✖ " + self.t("ai_wiz_no_answer", error=info))

        def run() -> None:
            result = ai_server.self_test(port, key)
            self.events.put(("call", lambda: show(result)))

        threading.Thread(target=run, name="ai-self-test", daemon=True).start()

    def _ai_refresh_ui(self) -> None:
        if not hasattr(self, "ai_state_var"):
            return
        s, t = self.settings, self.t
        server = getattr(self, "_ai_server", None)
        running = bool(server and server.running)
        err = getattr(self, "_ai_error", "")
        if err:
            self.ai_state_var.set(err)
        elif s.ai_enabled:
            mode = t("ai_mode_control") if s.ai_control else t("ai_mode_read")
            state = (f"● {t('ai_active')} · {mode} · {ai_server.endpoint_url(s.ai_port)}") if running else t("remote_off")
            self.ai_state_var.set(state)
        else:
            self.ai_state_var.set("")
        self.ai_control_box.configure(state="normal" if s.ai_enabled else "disabled")
        if not (s.ai_enabled and running):
            self.ai_body.grid_remove()
            return
        self.ai_body.grid()
        self.ai_url_var.set(ai_server.endpoint_url(s.ai_port))
        self.ai_key_var.set(s.ai_key if self._ai_key_visible else ai_server.mask_key(s.ai_key))
        self.ai_show_btn.configure(text=("🙈 " + t("ai_hide")) if self._ai_key_visible else ("👁 " + t("ai_show")))
        if server is not None and server.last_client:
            when = time.strftime("%H:%M", time.localtime(server.last_seen)) if server.last_seen else "–"
            lamp = "✔ " if time.time() - server.last_seen < 600 else "○ "
            self.ai_client_var.set(lamp + t("ai_last_client", client=server.last_client, time=when))
        else:
            self.ai_client_var.set("○ " + t("ai_no_client"))

    def _ai_start(self) -> None:
        s = self.settings
        if not s.ai_key:
            s.ai_key = ai_server.generate_key()
            self._save_settings(s)
        if getattr(self, "_ai_server", None) is None:
            bridge = remote_server.UiThreadBridge(self, lambda fn: self.events.put(("call", fn)))
            self._ai_server = ai_server.AiServer(bridge, version=__version__,
                                                 control_allowed=lambda: bool(self.settings.ai_enabled
                                                                              and self.settings.ai_control),
                                                 blocked=lambda: self.settings.ai_blocked_tools,
                                                 max_page=lambda: self.settings.ai_max_page,
                                                 language=lambda: self.t.language)
        self._ai_push_limits()
        try:
            self._ai_server.start(int(s.ai_port), s.ai_key)
            self._ai_error = ""
            self._append(self.t("ai_log_started", url=ai_server.endpoint_url(s.ai_port)), component="remote")
            try:
                self._ai_sync_link()
            except (OSError, ValueError) as exc:
                self._append(self.t("ai_wiz_failed", error=exc), level=LVL_WARN, component="remote")
            if not getattr(self, "_ai_ui_timer", None):
                self._ai_ui_timer = self.root.after(10_000, self._ai_ui_tick)
        except OSError as exc:
            self._ai_error = self.t("remote_port_busy", port=s.ai_port)
            self._append(f"{self._ai_error} ({exc})", level=LVL_WARN, component="remote")
        self._ai_refresh_ui()

    def _ai_ui_tick(self) -> None:
        self._ai_ui_timer = None
        server = getattr(self, "_ai_server", None)
        if server is None or not server.running or self._closing:
            return
        self._ai_refresh_ui()
        self._ai_ui_timer = self.root.after(10_000, self._ai_ui_tick)

    def _ai_stop(self) -> None:
        server = getattr(self, "_ai_server", None)
        if server is not None:
            server.stop()

    def _ai_toggle(self) -> None:
        s = self.settings
        s.ai_enabled = bool(self.vars["ai_enabled"].get())
        self._save_settings(s)
        if s.ai_enabled:
            self._ai_start()
        else:
            self._ai_stop()
            mcp_setup.remove_connection()
            self._ai_error = ""
            self._append(self.t("ai_log_stopped"), component="remote")
            self._ai_refresh_ui()

    def _ai_apply_control(self) -> None:
        want = bool(self.vars["ai_control"].get())
        if want and not self.settings.ai_control:
            if not messagebox.askyesno(self.t("title"), self.t("ai_control_confirm")):
                self.vars["ai_control"].set(False)
                return
        self.settings.ai_control = want
        self._save_settings(self.settings)
        self._append(self.t("ai_log_control_on" if want else "ai_log_control_off"), component="remote")
        self._ai_refresh_ui()

    def _ai_apply_port(self) -> None:
        try:
            port = int(str(self.vars["ai_port"].get()).strip())
        except ValueError:
            port = self.settings.ai_port
        port = max(1024, min(port, 65535))
        self.vars["ai_port"].set(str(port))
        if port == self.settings.ai_port:
            return
        self.settings.ai_port = port
        self._save_settings(self.settings)
        if self.settings.ai_enabled:
            self._ai_start()

    def _ai_toggle_key(self) -> None:
        self._ai_key_visible = not self._ai_key_visible
        self._ai_refresh_ui()

    def _ai_copy(self, text: str) -> None:
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.status.set(self.t("ai_copied"))
        except tk.TclError:
            pass

    def _ai_new_key(self) -> None:
        if not messagebox.askyesno(self.t("title"), self.t("ai_new_key_confirm")):
            return
        self.settings.ai_key = ai_server.generate_key()
        self._save_settings(self.settings)
        if self.settings.ai_enabled:
            self._ai_start()

    def _ai_connect_claude(self) -> None:
        command, args, env = mcp_setup.stdio_command()
        try:
            files = mcp_setup.install_claude_desktop(command, args, env)
        except (mcp_setup.SetupError, OSError) as exc:
            messagebox.showerror(self.t("title"), self.t("ai_connect_failed", error=exc))
            return
        self._append(self.t("ai_log_connected", file=", ".join(str(f) for f in files)), component="remote")
        messagebox.showinfo(self.t("title"), self.t("ai_connect_done", file=str(files[0]) if files else "–"))

    def _ai_setup_dialog(self) -> None:
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("ai_other_apps"))
        win.geometry("760x520")
        win.configure(bg=PANEL)
        frm = ttk.Frame(win, padding=12)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text=t("ai_setup_intro"), wraplength=720, justify="left").pack(anchor="w")
        row = ttk.Frame(frm)
        row.pack(anchor="w", pady=(8, 4), fill="x")
        ttk.Label(row, text=t("ai_setup_app") + ":").pack(side="left")
        names = [mcp_setup.CLIENT_NAMES[c] for c in mcp_setup.CLIENTS]
        choice = tk.StringVar(value=names[0])
        box = ttk.Combobox(row, state="readonly", values=names, textvariable=choice, width=30)
        box.pack(side="left", padx=(6, 0))
        place_var = tk.StringVar(value="")
        ttk.Label(frm, textvariable=place_var, style="Hint.TLabel").pack(anchor="w", pady=(2, 2))
        text = scrolledtext.ScrolledText(win, wrap="none", bg=CARD, fg=TEXT, bd=0, height=12,
                                         highlightthickness=0, padx=10, pady=8, font=("Consolas", 10))
        text.pack(in_=frm, fill="both", expand=True, pady=(2, 6))
        hint_var = tk.StringVar(value="")
        ttk.Label(frm, textvariable=hint_var, style="Muted.TLabel", wraplength=720, justify="left"
                  ).pack(anchor="w")
        btns = ttk.Frame(frm)
        btns.pack(anchor="w", pady=(8, 0))

        def current() -> str:
            return mcp_setup.CLIENTS[names.index(choice.get())] if choice.get() in names else mcp_setup.CLIENTS[0]

        def show(_e=None) -> None:
            client = current()
            command, args, env = mcp_setup.stdio_command()
            snip = mcp_setup.snippet(client, command, args, env, ai_server.endpoint_url(self.settings.ai_port),
                                     self.settings.ai_key)
            text.configure(state="normal")
            text.delete("1.0", "end")
            text.insert("1.0", snip)
            text.configure(state="disabled")
            place_var.set("📄 " + mcp_setup.CLIENT_PLACES[client])
            hint_var.set(t("ai_setup_hint_" + ("http" if client == "http" else
                                               "cli" if client == "claude_code" else "file")))

        box.bind("<<ComboboxSelected>>", show)
        ttk.Button(btns, text="📋 " + t("ai_copy"), style="Accent.TButton",
                   command=lambda: self._ai_copy(text.get("1.0", "end").strip())).pack(side="left")
        ttk.Button(btns, text=t("coll_close"), command=win.destroy).pack(side="left", padx=(8, 0))
        show()

    # The bridge methods below run on the Tk thread (UiThreadBridge).
    @staticmethod
    def _remote_row_state(state: str) -> str:
        return {ROW_RUNNING: "running", ROW_WAITING: "queued", ROW_OPEN: "queued", ROW_DONE: "done",
                ROW_CHECKED: "done"}.get(state, "excluded")

    def _remote_views(self):
        """Current Playtime and Achievements views (like the tables, independent of the open sub-view)."""
        pt_active = self.playtime_scheduler is not None
        ach_active = self.ach_scheduler is not None
        pt_view = build_view(self.games or [], self.settings, self.done,
                             self.playtime_snapshot if pt_active else None, self.session_hours, pt_active,
                             random_seed=self._pt_random_seed, other=self.ach_snapshot if ach_active else None)
        ach_view = build_achievement_view(self.games or [], self.settings, self.ach_done,
                                          self.ach_snapshot if ach_active else None, self.session_unlocked,
                                          ach_active, self.session_ach_totals, random_seed=self._ach_random_seed,
                                          other=self.playtime_snapshot if pt_active else None)
        return pt_view, ach_view

    def _remote_game(self, row, target: float) -> dict:
        total = row.total_achievements
        return {
            "appid": row.appid, "name": row.name, "state": self._remote_row_state(row.state),
            "hours": row.played_hours, "target_hours": row.target or target, "progress": row.fraction,
            "ach_unlocked": row.unlocked, "ach_total": -1 if total is None else total,
            "ach_tab": achievement_tab_of(row.state),
        }

    def _remote_eta(self, ach: bool, snap, active: bool) -> tuple[str, str]:
        with self._eta_lock:
            if ach:
                est = estimate_achievements_eta(self.games, self.ach_done, self.settings, snap if active else None,
                                                active, self.eta_stats)
            else:
                est = estimate_playtime_eta(self.games, self.done, playlists.view(self.settings), snap if active else None,
                                            active, self.eta_stats)
        return self._format_eta_card(est)

    def remote_status(self) -> dict:
        s = self.settings
        pt_active = self.playtime_scheduler is not None
        ach_active = self.ach_scheduler is not None
        target = float(s.skip_above_hours or 0)
        active: list[dict] = []
        if self.games is not None:
            pt_view, ach_view = self._remote_views()
            pt_rows = [r for r in pt_view.rows if r.counts]
            ach_rows = [r for r in ach_view.rows if r.counts]
            pt_running = {j.appid for j in (self.playtime_snapshot.running if pt_active and self.playtime_snapshot else [])}
            ach_running = {j.appid for j in (self.ach_snapshot.running if ach_active and self.ach_snapshot else [])}
            for r in pt_view.rows:
                if r.appid in pt_running:
                    active.append({**self._remote_game(r, target), "state": "running", "mode": "playtime"})
            for r in ach_view.rows:
                if r.appid in ach_running:
                    active.append({**self._remote_game(r, target), "state": "running", "mode": "achievements"})
            pt_eta = self._remote_eta(False, self.playtime_snapshot, pt_active)
            ach_eta = self._remote_eta(True, self.ach_snapshot, ach_active)
            playtime = {
                "active": len(pt_running), "open": sum(1 for r in pt_rows if r.state in (ROW_RUNNING, ROW_WAITING, ROW_OPEN)),
                "done": pt_view.done, "total": pt_view.counted, "progress": pt_view.fraction,
                "eta": pt_eta[0], "eta_sub": pt_eta[1],
            }
            achievements = {
                "active": len(ach_running),
                "open_games": sum(1 for r in ach_rows if achievement_tab_of(r.state) == ACH_TAB_OPEN),
                "unlocked": ach_view.unlocked_total, "total": ach_view.achievements_total,
                "eta": ach_eta[0], "eta_sub": ach_eta[1],
            }
        else:
            playtime = {"active": 0, "open": 0, "done": 0, "total": 0, "progress": 0.0, "eta": "–", "eta_sub": ""}
            achievements = {"active": 0, "open_games": 0, "unlocked": 0, "total": 0, "eta": "–", "eta_sub": ""}
        if self.games is None:   # v3.9.9: right after an update the games already run
            playtime["active"] = 0 if pt_active else self._takeover_count("playtime")
            achievements["active"] = 0 if ach_active else self._takeover_count("achievements")
        playtime.update({"running": bool(pt_active or self._takeover_count("playtime")), "slots": slot_share.playtime_slots(playlists.view(s)),
                         "standby": bool(pt_active and self.playtime_snapshot and self.playtime_snapshot.waiting_for_games)})
        achievements.update({"running": bool(ach_active or self._takeover_count("achievements")), "slots": s.achievements_max_parallel,
                             "standby": bool(ach_active and self.ach_snapshot and self.ach_snapshot.waiting_for_games)})
        playtime["paused"] = self._pause_reason("playtime") if pt_active else ""
        achievements["paused"] = self._pause_reason("achievements") if ach_active else ""
        entries = getattr(self, "_free_all_entries", [])
        counts = {"waiting": 0, "claimed": 0, "skipped": 0}
        for _item, code, _detail in entries:
            st = self._remote_free_state(code)
            if st in ("waiting", "claiming", "cooldown"):
                counts["waiting"] += 1
            elif st == "claimed":
                counts["claimed"] += 1
            else:
                counts["skipped"] += 1
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        active.sort(key=lambda g: -g["progress"])
        return {
            "library": {"total": len(self.games or []), "loading": bool(self.loading),
                        "source": self.t("remote_source_api") if s.api_key else self.t("remote_source_local")},
            "playtime": playtime,
            "achievements": achievements,
            "free": {"running": bool(self.pipeline_active),
                     "available": bool(session.is_configured or cfg.LOGIN_PROFILE_DIR.is_dir()),
                     "waiting": counts["waiting"], "claimed": counts["claimed"], "skipped": counts["skipped"],
                     "total": len(entries), "claimed_session": self._free_session_claimed,
                     "pause_reason": self.t("free_login_paused") if self._free_login_wait else "",
                     "pause_until": None, "login": self.phone_login.state()},
            "steam_events": self._event_desk.status(),
            "tripwire": self._tripwire.status(),
            "active": active,
        }

    def remote_snapshot(self, appid: int = 0) -> remote_details.Snapshot:
        """v4.4.8: for the detail views of the phone, see ``remote_details``."""
        snap = remote_details.snapshot(self.settings, self.t.language, self._rank_games(), self.done, self._rank,
                                       tripwire=self._tripwire.status(), steam_events=self._event_desk.status())
        if appid and self.games is not None:
            pt_view, ach_view = self._remote_views()
            target = float(playlists.view(self.settings).skip_above_hours or 0)
            for mode, view, run in (("playtime", pt_view, self.playtime_snapshot if self.playtime_scheduler else None),
                                    ("achievements", ach_view, self.ach_snapshot if self.ach_scheduler else None)):
                row = next((r for r in view.rows if r.appid == appid), None)
                if row is not None:
                    snap.rows[mode] = remote_details.game_row(row, self._remote_game(row, target))
                    snap.runs[mode] = remote_details.run_of(run, appid)
        return snap

    @staticmethod
    def _remote_free_state(code: str) -> str:
        return {"waiting": "waiting", CLAIM_CHECKING: "claiming", CLAIM_CLAIMING: "claiming", CLAIM_OK: "claimed",
                CLAIM_OWNED: "claimed", CLAIM_RATE_LIMITED: "cooldown", CLAIM_OFFLINE: "waiting"}.get(code, "skipped")

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        q = (query or "").strip().lower()

        def hit(name: str, appid) -> bool:
            return not q or q in (name or "").lower() or q in str(appid or "")

        if list_name == "free":
            entries = sort_view_entries(list(getattr(self, "_free_all_entries", [])), self.settings.free_sort_by,
                                        self._free_random_seed)
            rows = []
            for item, code, detail in entries:
                st = self._remote_free_state(code)
                if flt == "waiting" and st not in ("waiting", "claiming"):
                    continue
                if flt in ("claimed", "cooldown", "skipped") and st != flt:
                    continue
                if not hit(item.display_name, item.appid if item.appid else item.subid):
                    continue
                rows.append({"appid": item.appid or 0, "subid": item.subid or 0, "name": item.display_name,
                             "state": st, "detail": claim_reason.shown(detail, self.t), "achievements": item.achievements or 0})
            return remote_server.page(rows, offset, limit)
        if self.games is None:
            return remote_server.page([], offset, limit)
        pt_view, ach_view = self._remote_views()
        target = float(playlists.view(self.settings).skip_above_hours or 0)
        if list_name == "achievements":
            rows = [self._remote_game(r, target) for r in ach_view.rows
                    if hit(r.name, r.appid) and (flt == "all" or achievement_tab_of(r.state) == flt)]
            return remote_server.page(rows, offset, limit)
        rows = []
        for r in pt_view.rows:
            st = self._remote_row_state(r.state)
            if flt == "running" and st != "running":
                continue
            if flt == "open" and st not in ("running", "queued"):
                continue
            if flt == "done" and st != "done":
                continue
            if hit(r.name, r.appid):
                rows.append(self._remote_game(r, target))
        return remote_server.page(rows, offset, limit)

    def remote_log(self, n: int) -> list[str]:
        lines = list(getattr(self, "_remote_log_lines", []))
        return list(reversed(lines[-n:]))

    def remote_action(self, action: str, body: dict) -> dict:
        """Runs a phone command. Dialogs that would wait for a click on the PC are
        answered "no" and their text is sent back to the phone instead."""
        if self._closing or self._stop_quitting:
            return {"ok": False, "error": "closing"}
        self._dlog.log(LVL_INFO, "remote", f"Remote action: {action}")
        quiet = _QuietMessages()
        global messagebox
        real_box, messagebox = messagebox, quiet
        try:
            result = self._remote_do(action, body)
        finally:
            messagebox = real_box
        if quiet.messages and result.get("ok", True):
            return {"ok": False, "error": " · ".join(quiet.messages)}
        return result

    def _remote_do(self, action: str, body: dict) -> dict:
        t, s = self.t, self.settings
        pushed = self.phone_push.action(action) if self.phone_push is not None else None
        if pushed is not None:
            return pushed
        signed = self.phone_login.action(action, body.get("encrypted") is True) if self.phone_login is not None else None
        if signed is not None:
            return signed
        if action == "playtime_start":
            if self.playtime_scheduler is None:
                dll = self._dll()
                if dll is None:
                    return {"ok": True}
                self._stop_by_hand("playtime")
                self._start_when_loaded("playtime", dll)
            return {"ok": True, "message": t("remote_msg_pt_started")}
        if action == "playtime_stop":
            sched = self.playtime_scheduler
            self._start_wishes.pop("playtime", None)
            autostart.mark_stopped("playtime")
            if sched is not None:
                self._append(t("stopping_playtime"))
                threading.Thread(target=sched.stop, daemon=True).start()
            return {"ok": True, "message": t("remote_msg_pt_stopped")}
        if action == "achievements_start":
            if body.get("confirm") is not True:
                return {"ok": False, "error": "confirm required"}
            if self.ach_scheduler is None:
                dll = self._dll()
                if dll is None:
                    return {"ok": True}
                self._stop_by_hand("achievements")
                self._start_when_loaded("achievements", dll)
            return {"ok": True, "message": t("remote_msg_ach_started")}
        if action == "achievements_stop":
            sched = self.ach_scheduler
            self._start_wishes.pop("achievements", None)
            autostart.mark_stopped("achievements")
            if sched is not None:
                self._append(t("stopping_ach"))
                threading.Thread(target=sched.stop, daemon=True).start()
            return {"ok": True, "message": t("remote_msg_ach_stopped")}
        if action == "free_start":
            if not self.pipeline_active:
                self.on_start_pipeline()
            return {"ok": True, "message": t("remote_msg_free_started")}
        if action == "free_stop":
            self.on_stop_free()
            return {"ok": True, "message": t("remote_msg_free_stopped")}
        if action == "stop_all":        # v4.4.0
            self._stop_all(ask=False)
            return {"ok": True, "message": t("stopall_btn")}
        if action == "library_reload":
            if self.loading:
                return {"ok": True, "message": t("remote_msg_loading")}
            self._load_library(lambda _games: None, force=True,
                               include_achievements=(self.view_mode == "achievements" or self.ach_scheduler is not None))
            return {"ok": True, "message": t("remote_msg_reload")}
        if action == "set_playtime_slots":
            try:
                value = max(1, min(int(body.get("value")), STEAM_PARALLEL_LIMIT))
            except (TypeError, ValueError):
                return {"ok": False, "error": "value"}
            key = slot_share.slots_key(s)
            setattr(s, key, value)
            if key in self.vars:
                self.vars[key].set(str(value))
            self._save_settings(s)
            return {"ok": True, "message": t("remote_msg_slots", n=value)}
        if action == "game_toggle":
            try:
                appid = int(body.get("appid"))
            except (TypeError, ValueError):
                return {"ok": False, "error": "appid"}
            game = next((g for g in (self.games or []) if g.appid == appid), None)
            if game is None:
                return {"ok": False, "error": "unknown game"}
            sched = self.playtime_scheduler
            if sched is not None:
                job = next((j for j in list(sched.jobs) if j.game.appid == appid), None)
                if job is not None:
                    job.request_stop()
                    return {"ok": True, "message": t("remote_msg_game_stopped", name=game.name)}
            self._start_single_playtime(appid, game.name)
            return {"ok": True, "message": t("remote_msg_game_started", name=game.name)}
        return {"ok": False, "error": "unknown action"}

    # -- helpers -------------------------------------------------------------
    def _sync_log_secrets(self) -> None:
        s = self.settings
        self._dlog.set_secrets((s.api_key, s.free_sessionid, s.free_steam_login_secure,
                                s.remote_token, s.remote_pair_secret, s.itad_key,
                                s.igdb_client_secret, s.sgdb_key, s.push_topic, s.push_token, s.ladder_key,
                                s.remote_relay_access, s.remote_relay_key))

    def _selected_debug_level(self) -> str:
        chosen = self.vars["debug_log_level"].get()
        return next((lvl for lvl, label in self._debug_labels.items() if label == chosen), LOG_IMPORTANT)

    def _on_toggle_show_debug(self) -> None:
        self._show_debug_in_window_flag = bool(self.vars["log_show_debug"].get())
        dlog_debug("ui", f"Show debug details in Log window = {self._show_debug_in_window_flag}")

    def _on_debug_level_changed(self) -> None:
        new_level = self._selected_debug_level()
        self.settings.debug_log_level = new_level
        header_extra = [f"Settings: {format_settings_summary(self.settings)}"] if new_level == LOG_ALL else []
        changed = self._dlog.set_level(new_level, header_lines=header_extra)
        try:
            self._save_settings(self.settings)
        except OSError:
            pass
        self._update_log_file_info()
        if changed:
            self._append_box_line(
                time.strftime("%H:%M:%S"),
                self.t("log_level_changed", level=self._debug_labels[new_level]),
            )

    def _read_log_limits(self) -> tuple[int, int]:
        split_on = bool(self.vars["log_split_on"].get())
        try:
            mb = clamp_rotate_mb(str(self.vars["log_rotate_mb"].get()).strip()) if split_on else 0
        except (KeyError, ValueError):
            mb = self.settings.log_rotate_mb
        if split_on and mb <= 0:
            mb = 1
        try:
            keep = clamp_rotate_keep(str(self.vars["log_keep_files"].get()).strip())
        except (KeyError, ValueError):
            keep = self.settings.log_keep_files
        return mb, keep

    def _refresh_log_limits_ui(self) -> None:
        if not hasattr(self, "log_limits_hint_var"):
            return
        mb, keep = self._read_log_limits()
        self.log_mb_spin.configure(state="normal" if mb > 0 else "disabled")
        self.log_keep_spin.configure(state="normal" if mb > 0 else "disabled")
        if mb <= 0:
            text = self.t("log_limits_hint_never")
        elif keep == 0:
            text = self.t("log_limits_hint_keep_all", mb=mb)
        else:
            text = self.t("log_limits_hint", mb=mb, keep=keep, total=mb * (keep + 1))
        self.log_limits_hint_var.set("💡 " + text)

    def _on_log_limits_changed(self) -> None:
        mb, keep = self._read_log_limits()
        s = self.settings
        if (mb, keep) != (s.log_rotate_mb, s.log_keep_files):
            s.log_rotate_mb, s.log_keep_files = mb, keep
            self._dlog.set_rotation(mb, keep)
            dlog_info("log", f"Log limits changed: split at {mb} MB (0 = never), keep {keep} old parts (0 = all)")
            try:
                self._save_settings(s)
            except OSError:
                pass
        self._refresh_log_limits_ui()
        self._update_log_file_info()

    def _update_log_file_info(self) -> None:
        if not hasattr(self, "log_file_info_var"):
            return
        path_str = str(cfg.LOG_FILE)
        if self._dlog.is_off():
            self.log_file_info_var.set(self.t("log_file_info_off", path=path_str))
        else:
            size_str = format_file_size(self._dlog.file_size())
            parts = self._dlog.part_paths()
            if parts:
                size_str += " · " + self.t("log_file_parts", count=len(parts),
                                           total=format_file_size(self._dlog.total_size()))
            self.log_file_info_var.set(self.t("log_file_info", path=path_str, size=size_str))

    def on_open_log_file(self) -> None:
        target = cfg.LOG_FILE
        if not target.is_file():
            messagebox.showinfo(self.t("title"), self.t("log_file_missing", path=str(target)))
            return
        dlog_debug("ui", f"Opening log file: {target}")
        try:
            if sys.platform == "win32":
                os.startfile(str(target))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(target)])
            else:
                subprocess.Popen(["xdg-open", str(target)])
        except OSError:
            pass

    def on_clear_log_view(self) -> None:
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.config(state="disabled")

    def on_clear_log_file(self) -> None:
        target = cfg.LOG_FILE
        if (not target.is_file() or self._dlog.file_size() == 0) and not self._dlog.part_paths():
            messagebox.showinfo(self.t("title"), self.t("log_file_missing", path=str(target)))
            return
        if not messagebox.askyesno(self.t("title"), self.t("log_clear_file_confirm", path=str(target))):
            return
        self._dlog.clear_file()
        self._update_log_file_info()

    def _on_dlog_entry(self, stamp: str, severity: str, component: str, message: str) -> None:
        if severity == LVL_DEBUG and self._show_debug_in_window_flag:
            self.events.put(("debug_ui", stamp, f"[DEBUG/{component}] {message}"))

    def log(self, message: str) -> None:
        """Thread-safe: worker threads put user-facing messages on the queue."""
        self.events.put(("log", message))

    def _log_ui_only(self, message: str) -> None:
        """Thread-safe UI-only log line (used when the caller already wrote to ``DebugLogger``)."""
        self.events.put(("ui_log", message))

    def _append_box_line(self, stamp: str, message: str, *, tag: str = "") -> None:
        clean = self._dlog.redact(message)
        lines = getattr(self, "_remote_log_lines", None)
        if lines is not None:
            lines.append(f"{stamp}  {clean}")
        self.log_box.config(state="normal")
        if tag:
            self.log_box.insert("end", f"{stamp}  {clean}\n", (tag,))
        else:
            self.log_box.insert("end", f"{stamp}  {clean}\n")
        try:
            total_lines = int(self.log_box.index("end-1c").split(".", 1)[0])
            if total_lines > 4000:
                self.log_box.delete("1.0", f"{total_lines - 3500}.0")
        except Exception:
            pass
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def _report_save_error(self, filename: str, exc: Exception) -> None:
        """A failed save is never shown as success: log it, show it in the status bar and once in a dialog."""
        msg = self.t("save_failed", file=filename, error=exc.__class__.__name__)
        dlog_error("store", f"{filename}: {exc}")

        def show() -> None:
            self._append(msg, level=LVL_ERROR, component="store")
            self.status.set(msg)
            now = time.monotonic()
            if now - getattr(self, "_save_error_shown", -1e9) > 60:  # no dialog storm while e.g. disk is full
                self._save_error_shown = now
                messagebox.showerror(self.t("title"), msg, parent=self.root)

        if threading.current_thread() is threading.main_thread():
            show()
        else:
            self.events.put(("call", show))

    def _report_storage_recovery(self) -> None:
        """Tell the user when a damaged data file was replaced by its last good backup on start."""
        for path in (cfg.CONFIG_FILE, cfg.DONE_FILE, cfg.ACHIEVEMENTS_DONE_FILE):
            status = safe_store.last_status(path)
            if status == safe_store.STATUS_RECOVERED:
                msg = self.t("store_recovered", file=path.name)
            elif status == safe_store.STATUS_CORRUPT:
                msg = self.t("store_corrupt", file=path.name)
            else:
                continue
            self._append(msg, level=LVL_WARN, component="store")
            self.status.set(msg)
        try:
            safe_store.cleanup_stray_temp_files(cfg.DATA_DIR)
        except OSError:
            pass  # leftovers of crashed saves are harmless; next start tries again

    def _save_settings(self, settings: Optional[Settings] = None) -> bool:
        try:
            save_settings(self.settings if settings is None else settings)
            return True
        except OSError as exc:
            self._report_save_error("config.json", exc)
            return False

    def _save_done(self, done: set[int], path: Optional[Path] = None) -> bool:
        try:
            save_done(done, path)
            return True
        except OSError as exc:
            self._report_save_error((path or cfg.DONE_FILE).name, exc)
            return False

    def _append(self, message: str, *, level: str = LVL_INFO, component: str = "app") -> None:
        stamp = time.strftime("%H:%M:%S")
        self._dlog.log(level, component, message)
        self._append_box_line(stamp, message)

    def _poll(self) -> None:
        # A message box or dialog opened by one of the calls below holds this method until it is
        # closed. The spare timer takes over meanwhile, otherwise the whole window waits (v4.4.3).
        spare = self.root.after(POLL_SPARE_MS, self._poll)
        give_way.window_works()     # until everything these calls changed is drawn (v4.4.7)
        try:
            self._handle_events()
        finally:
            self._next_poll(spare)
            try:
                self.root.after_idle(give_way.window_rests)
            except tk.TclError:     # the window is gone
                give_way.window_rests()

    def _next_poll(self, spare: str) -> None:
        """Exactly one timer goes on: if the spare one already ran, it has its own successor."""
        try:
            if spare in self.root.tk.splitlist(self.root.tk.call("after", "info")):
                self.root.after_cancel(spare)
                self.root.after(200, self._poll)
        except tk.TclError:
            pass        # one of the calls closed the window

    def _handle_events(self) -> None:
        try:
            while True:
                kind, *data = self.events.get_nowait()
                if kind == "log":
                    self._append(data[0])
                elif kind == "ui_log":
                    self._append_box_line(time.strftime("%H:%M:%S"), data[0])
                elif kind == "debug_ui":
                    self._append_box_line(data[0], data[1], tag="debug")
                elif kind == "status":
                    self._run_status[data[0]] = tuple(data[1:])
                    self._show_run_status()
                elif kind == "call":
                    data[0]()
        except queue.Empty:
            pass
        # Reap independently finished Playtime / Achievements runners
        if (not self._pipeline_owns_playtime and self.playtime_scheduler is not None
                and not self.playtime_scheduler.is_alive() and not self.playtime_scheduler.jobs):
            sched = self.playtime_scheduler
            finished_all = not sched._stop.is_set()
            snap = sched.snapshot()
            self.playtime_snapshot = snap
            note_hours(self.session_hours, snap.completed)
            note_hours(self.session_unlocked, snap.completed_unlocked)
            self.playtime_scheduler = None
            self._update_controls()
            message = self.t("finished_playtime") if finished_all else self.t("stopped_playtime")
            self._append(message)
            self._append(self.t("steam_installed_log_hint"))
            self.status.set(message)
            self._render()
        if (not self._pipeline_owns_ach and self.ach_scheduler is not None
                and not self.ach_scheduler.is_alive() and not self.ach_scheduler.jobs):
            sched = self.ach_scheduler
            finished_all = not sched._stop.is_set()
            self._append(self.t("ach_summary", count=sched.unlocked))
            snap = sched.snapshot()
            self.ach_snapshot = snap
            note_hours(self.session_unlocked, snap.completed_unlocked)
            note_hours(self.session_hours, snap.completed)
            for appid, total in snap.known_totals.items():
                self.session_ach_totals[appid] = total
            self.ach_scheduler = None
            self._update_controls()
            message = self.t("finished_ach") if finished_all else self.t("stopped_ach")
            self._append(message)
            self._append(self.t("steam_installed_log_hint"))
            self.status.set(message)
            self._render()

    def _update_playtime_mode_preview(self) -> None:
        if "playtime_mode_preview" not in self.vars:
            return
        try:
            max_h = float(str(self.vars["hours_per_game"].get()).replace(",", ".").strip())
            target_h = float(str(self.vars["skip_above_hours"].get()).replace(",", ".").strip())
        except ValueError:
            self.vars["playtime_mode_preview"].set("")
            return
        if max_h < 0 or target_h < 0:
            self.vars["playtime_mode_preview"].set("")
            return
        if "target_mode" in self.vars and self._price_mode_value() == price_target.TARGET_PRICE:
            self.vars["playtime_mode_preview"].set(self.t("playtime_mode_price"))
            self.playtime_mode_lbl.configure(style="Hint.TLabel")
            return
        if "target_mode" in self.vars and self._price_mode_value() == price_target.TARGET_COMBO:
            if target_h > 0:
                self.vars["playtime_mode_preview"].set(self.t("playtime_mode_combo", target=f"{target_h:g}"))
                self.playtime_mode_lbl.configure(style="Hint.TLabel")
            else:
                self.vars["playtime_mode_preview"].set(self.t("playtime_mode_combo_no_free"))
                self.playtime_mode_lbl.configure(style="Danger.TLabel")
            return
        if "target_mode" in self.vars and self._price_mode_value() == price_target.TARGET_BEAT:
            self.vars["playtime_mode_preview"].set(self.t("playtime_mode_beat"))
            self.playtime_mode_lbl.configure(style="Hint.TLabel")
            return
        if max_h == 0 and target_h == 0:
            self.vars["playtime_mode_preview"].set(self.t("playtime_mode_endless"))
            self.playtime_mode_lbl.configure(style="Danger.TLabel")
        elif max_h == 0:
            self.vars["playtime_mode_preview"].set(self.t("playtime_mode_target_only", target=f"{target_h:g}"))
            self.playtime_mode_lbl.configure(style="Hint.TLabel")
        elif target_h == 0:
            self.vars["playtime_mode_preview"].set(self.t("playtime_mode_pass_only", hours=f"{max_h:g}"))
            self.playtime_mode_lbl.configure(style="Hint.TLabel")
        else:
            self.vars["playtime_mode_preview"].set(
                self.t("playtime_mode_both", target=f"{target_h:g}", hours=f"{max_h:g}")
            )
            self.playtime_mode_lbl.configure(style="Hint.TLabel")

    def _update_slot_pool_preview(self) -> None:
        if "slot_pool_preview" not in self.vars or "achievements_max_parallel" not in self.vars:
            return
        try:
            idle_n = int(str(self.vars["max_parallel"].get()).strip())
            ach_n = int(str(self.vars["achievements_max_parallel"].get()).strip())
        except ValueError:
            self.vars["slot_pool_preview"].set("")
            return
        if "slot_share" in self.vars and self.vars["slot_share"].get():
            self.vars["slot_pool_preview"].set("⇄ " + self.t("share_on"))  # the group "Shared places" says more
            self.slot_pool_lbl.configure(style="Hint.TLabel")
            return
        total = idle_n + ach_n
        if total > STEAM_PARALLEL_LIMIT:
            self.vars["slot_pool_preview"].set(self.t("slot_pool_over", total=total))
            self.slot_pool_lbl.configure(style="Danger.TLabel")
        elif total == STEAM_PARALLEL_LIMIT:
            self.vars["slot_pool_preview"].set(self.t("slot_pool_full"))
            self.slot_pool_lbl.configure(style="Danger.TLabel")
        else:
            self.vars["slot_pool_preview"].set(
                self.t("slot_pool_ok", idle=idle_n, ach=ach_n, total=total, free=STEAM_PARALLEL_LIMIT - total)
            )
            self.slot_pool_lbl.configure(style="Hint.TLabel")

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
        try:
            delay_max = float(str(self.vars["achievements_delay_max_seconds"].get()).replace(",", ".").strip() or 0)
        except (KeyError, ValueError):
            delay_max = 0.0
        if delay > 0 and delay_max > delay:
            text += " " + self.t("pacing_preview_random", lo=f"{delay:g}", hi=f"{delay_max:g}")
        natural = self.vars.get("achievements_natural")
        if natural is not None and natural.get():
            text += " " + self.t("pacing_preview_natural")
        self.vars["pacing_preview"].set(text)

    _TARGET_KEYS = ("target_mode", "skip_above_hours", "hours_per_game", "price_goal", "price_source",
                    "price_max_hours", "price_country",
                    *(k for k in beat_times.DEFAULTS if k not in ("beat_column", "beat_cache_days")))

    def _target_signature(self) -> dict:
        return {k: getattr(self.settings, k) for k in self._TARGET_KEYS}

    def _target_summary(self, sig: dict) -> str:
        """One line that says what a target setting means, for the live-change question."""
        t = self.t
        mode = price_target.normalize_mode(sig["target_mode"])
        goal = f"{float(sig['price_goal']):.2f}"
        target = float(sig["skip_above_hours"] or 0)
        per_pass = float(sig["hours_per_game"] or 0)
        if mode == price_target.TARGET_PRICE:
            return t("retarget_sum_price", goal=goal)
        if mode == price_target.TARGET_COMBO:
            rest = f"{target:g} h" if target > 0 else t("retarget_rest_none")
            return t("retarget_sum_combo", goal=goal, rest=rest)
        if mode == price_target.TARGET_BEAT:
            return beat_times.summary(t, sig)
        if target <= 0 and per_pass <= 0:
            return t("retarget_sum_endless")
        if target <= 0:
            return t("retarget_sum_pass", hours=f"{per_pass:g}")
        limit = f"{per_pass:g} h" if per_pass > 0 else t("retarget_no_limit")
        return t("retarget_sum_hours", target=f"{target:g}", limit=limit)

    def _restore_target_form(self, sig: dict) -> None:
        """Put the old target back into settings and form after a declined live change."""
        for key, value in sig.items():
            setattr(self.settings, key, value)
        self.vars["skip_above_hours"].set(f"{sig['skip_above_hours']:g}")
        self.vars["hours_per_game"].set(f"{sig['hours_per_game']:g}")
        if "target_mode" in self.vars:
            self.vars["target_mode"].set(self._price_mode_labels[price_target.normalize_mode(sig["target_mode"])])
            self.vars["price_source"].set(
                self._price_source_labels[price_target.normalize_source(sig["price_source"])])
            self.vars["price_goal"].set(f"{sig['price_goal']:.2f}")
            self.vars["price_max_hours"].set(f"{sig['price_max_hours']:g}")
            self.vars["price_country"].set(sig["price_country"])
            self._beat_restore({k: sig[k] for k in beat_times.DEFAULTS if k in sig})

    def _live_target_run(self) -> bool:
        sched = self.playtime_scheduler
        return sched is not None and sched.fixed_seconds is None and sched.mode == MODE_IDLE

    def _confirm_live_target(self, before: dict) -> None:
        """Called after the form was read: ask before a running Playtime run gets a new target."""
        after = self._target_signature()
        if before == after or not self._live_target_run():
            return
        old_text, new_text = self._target_summary(before), self._target_summary(after)
        if old_text == new_text and before["target_mode"] == after["target_mode"]:
            # only a value that does not change the meaning (e.g. price source) – still a new target
            new_text = new_text + " *"
        if not messagebox.askyesno(self.t("title"), self.t("retarget_confirm", old=old_text, new=new_text)):
            self._restore_target_form(before)
            self._save_settings()
            self._update_playtime_mode_preview()
            self._append(self.t("retarget_cancelled"))
            return
        self._append(self.t("retarget_accepted", new=new_text))
        self._retarget_pending = True
        self._refresh_price_targets(self.games)

    def _apply_retarget(self) -> None:
        """Rebuild the running Playtime queue with the new target (after prices loaded)."""
        if not getattr(self, "_retarget_pending", False):
            return
        self._retarget_pending = False
        sched = self.playtime_scheduler
        if not self._live_target_run() or sched is None:
            return
        restarted, waiting = sched.retarget(self.games or [])
        self.playtime_snapshot = sched.snapshot()
        self._append(self.t("retarget_done", restarted=restarted, waiting=waiting))
        self._render()

    def _read_form(self) -> Optional[Settings]:
        s = self.settings
        problems = []
        target_before = self._target_signature()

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
        if "target_mode" in self.vars:
            s.target_mode = self._price_mode_value()
            s.price_source = self._price_source_value()
            s.price_goal = max(0.0, number("price_goal", float))
            s.price_max_hours = max(0.0, number("price_max_hours", float))
            country = self.vars["price_country"].get().strip().upper()
            s.price_country = country if len(country) == 2 and country.isalpha() else "DE"
            s.itad_key = self.vars["itad_key"].get().strip()
        self._beat_apply()
        s.achievements_max_parallel = number("achievements_max_parallel", int)
        s.achievements_max = number("achievements_max", int)
        s.achievements_delay_seconds = number("achievements_delay_seconds", float)
        s.achievements_delay_max_seconds = number("achievements_delay_max_seconds", float)
        s.achievements_natural = bool(self.vars["achievements_natural"].get())
        s.achievements_order = normalize_achievements_order(self._selected_ach_order())
        s.ach_count_library = bool(self.vars["ach_count_library"].get())
        s.ach_count_steam = bool(self.vars["ach_count_steam"].get())
        self._read_reach_options(s)
        s.catalog_cache = bool(self.vars["catalog_cache"].get())
        s.test_appid = number("test_appid", int)
        s.excluded = parse_excluded(self.vars["excluded"].get())
        s.auto_refresh_minutes = number("auto_refresh_minutes", int)
        s.watch_for_new_games = bool(self.vars["watch_for_new_games"].get())
        s.pause_when_playing = bool(self.vars["pause_when_playing"].get())
        s.pause_ignore = play_detect.parse_ignore_list(self.vars["pause_ignore"].get())
        self._other_device_apply()
        s.steam_library = self._steam_library_mode()
        self._editor_apply()
        self._pace_apply()
        self._share_apply()
        self._limit_apply()
        self._stop_apply()
        self._family_apply()
        self._spic_apply()
        self._pkgs_apply()
        self._accounts_apply()
        self._events_apply()
        self._push_apply()
        self._relay_apply()
        self._phone_login_apply()
        self._tripwire_apply()
        self._rank_apply()
        self._morning_apply()
        self._rgb_apply()
        self._cli_apply()
        s.extra_appids = parse_excluded(self.vars["extra_appids"].get())
        s.steam_path = self.vars["steam_path"].get().strip()
        s.unlock_achievements = False
        s.cleanup_steam_leftovers = bool(self.vars["cleanup_steam_leftovers"].get())
        s.check_updates = bool(self.vars["check_updates"].get())
        self._sync_update_options()
        s.setup_live_update = bool(self.vars["setup_live_update"].get())
        s.setup_live_wait_minutes = setup_live.clamp_wait(self.vars["setup_live_wait_minutes"].get())
        self._sync_autostart_vars_to_settings()
        self._sync_window_vars_to_settings()
        self._sync_refund_vars_to_settings()
        s.debug_log_level = normalize_log_level(self._selected_debug_level())
        self._sync_free_vars_to_settings()
        self._sync_log_secrets()
        chosen = self.vars["language"].get()
        language_before = s.language
        s.language = next((code for code, name in LANGUAGE_NAMES.items() if name == chosen), "")
        problems += s.validate()
        self._save_settings(s)
        self._confirm_live_target(target_before)
        header_extra = [f"Settings: {format_settings_summary(s)}"] if s.debug_log_level == LOG_ALL else []
        self._dlog.set_level(s.debug_log_level, header_lines=header_extra)
        self._update_log_file_info()
        dlog_debug("config", f"Settings saved: {format_settings_summary(s)}")
        if s.language != language_before and Translator(s.language).language != self.t.language:
            messagebox.showinfo(self.t("title"), Translator(s.language)("language_restart"))
        if problems:
            self.tabs.select(self.settings_tab)
            messagebox.showwarning(self.t("title"), self.t("invalid", fields=", ".join(self.t(p) for p in dict.fromkeys(problems))))
            return None
        return s

    def _steam_library_mode(self) -> str:
        chosen = self.vars["steam_library"].get() if "steam_library" in self.vars else ""
        for mode, label in getattr(self, "_steam_library_labels", {}).items():
            if label == chosen:
                return mode
        return getattr(self.settings, "steam_library", "steamclient")

    def _dll(self) -> Optional[str]:
        try:
            return str(find_dll(steam_path=self.settings.steam_path,
                                mode=getattr(self.settings, "steam_library", "steamclient")))
        except SteamworksError as exc:
            messagebox.showerror(self.t("title"), f"{self.t('dll_missing')}\n\n{exc}")
            return None

    def _update_controls(self) -> None:
        """Update per-mode Start/Stop buttons independently and refresh the shared 32-slot pill."""
        playtime_on = self.playtime_scheduler is not None
        ach_on = self.ach_scheduler is not None
        free_on = self.pipeline_active
        scan_on = self._free_scan_active
        pt_take = 0 if playtime_on else self._takeover_count("playtime")
        ach_take = 0 if ach_on else self._takeover_count("achievements")
        steam_busy = bool(playtime_on or ach_on or pt_take or ach_take)

        if self.view_mode == "achievements":
            self.btn["start"].state(["disabled"] if ach_on or ach_take else ["!disabled"])
            self.btn["stop"].state(["!disabled"] if ach_on else ["disabled"])
        else:
            self.btn["start"].state(["disabled"] if playtime_on or pt_take else ["!disabled"])
            self.btn["stop"].state(["!disabled"] if playtime_on else ["disabled"])
        self.btn["test"].state(["disabled"] if playtime_on or pt_take else ["!disabled"])
        self.btn["reload"].state(["disabled"] if self.loading else ["!disabled"])

        for b in (self.btn_reset, self.btn_cleanup, self.btn_restart_steam):
            b.state(["disabled"] if steam_busy else ["!disabled"])

        self.btn_free_start.state(["disabled"] if free_on else ["!disabled"])
        self.btn_free_stop.state(["!disabled"] if free_on else ["disabled"])
        self.btn_free_preview.configure(text=self.t("free_scan_stop_btn") if scan_on else self.t("free_preview_btn"))
        self.btn_free_rescan.state(["disabled"] if scan_on else ["!disabled"])
        self.btn_free_clear.state(["disabled"] if (free_on or scan_on) else ["!disabled"])
        if hasattr(self, "btn_free_login_top"):
            self.btn_free_login_top.configure(
                text=self.t("free_mini_login_cancel_btn") if self._login_active else self.t("free_mini_login_btn")
            )
        if hasattr(self, "btn_free_login_settings"):
            self.btn_free_login_settings.configure(
                text=self.t("free_mini_login_cancel_btn") if self._login_active else self.t("free_mini_login_long_btn")
            )
        if hasattr(self, "btn_free_clear_profile"):
            self.btn_free_clear_profile.state(["disabled"] if self._login_active else ["!disabled"])

        used, per_owner = self.slot_pool.counts()
        pt_standby = bool(playtime_on and self.playtime_scheduler is not None
                          and self.playtime_scheduler.is_waiting_for_games)
        ach_standby = bool(ach_on and self.ach_scheduler is not None
                           and self.ach_scheduler.is_waiting_for_games)
        parts: list[str] = []
        if playtime_on:
            parts.append("⏱⏸" if pt_standby else f"⏱{per_owner.get(MODE_IDLE, len(self.playtime_scheduler.jobs) if self.playtime_scheduler else 0)}")
        if ach_on:
            parts.append("🏆⏸" if ach_standby else f"🏆{per_owner.get(MODE_ACHIEVEMENTS, len(self.ach_scheduler.jobs) if self.ach_scheduler else 0)}")
        if free_on:
            parts.append("🎁")
        parts_str = " · ".join(parts)

        if pt_take or ach_take:
            self.pill.configure(text=self.t("pill_takeover", count=pt_take + ach_take), style="PillRun.TLabel")
        elif used >= STEAM_PARALLEL_LIMIT:
            self.pill.configure(text=self.t("pill_pool_full", parts=parts_str or "32"), style="PillWarn.TLabel")
        elif steam_busy and used == 0 and (pt_standby or ach_standby):
            self.pill.configure(text=self.t("pill_standby", parts=parts_str), style="PillStandby.TLabel")
        elif steam_busy:
            self.pill.configure(text=self.t("pill_pool", used=used, parts=parts_str), style="PillRun.TLabel")
        elif free_on:
            self.pill.configure(text=self.t("pill_free_only"), style="PillRun.TLabel")
        else:
            self.pill.configure(text=self.t("pill_idle"), style="Pill.TLabel")

    def _achievements_read(self, appid: int, unlocked: int, total: int) -> None:
        """Steam's client just told the exact numbers of one game (window "Achievements"). They count,
        even when they are lower: achievements can be locked again (v4.6.1)."""
        self.session_unlocked.pop(appid, None)
        for sched in (self.playtime_scheduler, self.ach_scheduler):
            if sched is not None:
                sched.forget_unlocked(appid)
        if self.playtime_scheduler is not None:
            self.playtime_snapshot = self.playtime_scheduler.snapshot()
        if self.ach_scheduler is not None:
            self.ach_snapshot = self.ach_scheduler.snapshot()
        if self.games is not None:
            self.games = with_achievement_count(self.games, appid, unlocked, total)
            if self.view_mode != "free":
                self._render()

    def _set_running(self, _running: bool) -> None:
        self._update_controls()

    def _merge_live_library(self, fresh_games: list[Game]) -> list[Game]:
        """Merge freshly fetched Steam library data safely while runners may be active.

        Takes the hours and achievements ended runs reached via ``max(...)`` and clears those maps
        so progress never double-counts and never flickers backwards if Steam Web API lags.
        """
        old_by_id = {g.appid: g for g in (self.games or [])}
        reached: dict[int, float] = dict(self.session_hours)
        reached_unl: dict[int, int] = dict(self.session_unlocked)
        known_tot: dict[int, int] = dict(self.session_ach_totals)

        for sched in (self.playtime_scheduler, self.ach_scheduler):
            if sched is not None:
                hours, unlocked = sched.flush_completed_deltas()
                note_hours(reached, hours)
                note_hours(reached_unl, unlocked)
        if self.ach_scheduler is not None:
            snap_a = self.ach_scheduler.snapshot()
            for aid, tot in snap_a.known_totals.items():
                known_tot[aid] = tot

        merged: list[Game] = []
        seen_ids: set[int] = set()
        for g in fresh_games:
            seen_ids.add(g.appid)
            rt = self._realtime_claimed_games.pop(g.appid, None)
            old = old_by_id.get(g.appid)
            play_min = g.playtime_minutes
            if old is not None:
                play_min = max(play_min, old.playtime_minutes, int(round(reached.get(g.appid, 0.0) * 60)))
            ach_tot = g.achievements_total
            ach_unl = g.achievements_unlocked
            if ach_tot is None:
                if g.appid in known_tot:
                    ach_tot = known_tot[g.appid]
                elif old is not None and old.achievements_total is not None:
                    ach_tot = old.achievements_total
                elif rt is not None and rt.achievements_total is not None:
                    ach_tot = rt.achievements_total
            if old is not None:
                ach_unl = max(ach_unl, old.achievements_unlocked, reached_unl.get(g.appid, 0))
            if ach_tot is not None and ach_tot >= 0:
                ach_unl = min(ach_unl, ach_tot)
            merged.append(Game(
                appid=g.appid,
                name=g.name,
                playtime_minutes=play_min,
                has_stats=g.has_stats or (ach_tot is not None and ach_tot > 0),
                kind=g.kind,
                achievements_unlocked=ach_unl,
                achievements_total=ach_tot,
                achievements_protected=g.achievements_protected or (old.achievements_protected if old else 0),
            ))

        # Keep freshly claimed real-time Free Packages visible even if Steam's Web API lags behind!
        added_rt = False
        for aid, rt in list(self._realtime_claimed_games.items()):
            if aid in seen_ids:
                continue
            old = old_by_id.get(aid)
            play_min = rt.playtime_minutes
            if old is not None:
                play_min = max(play_min, old.playtime_minutes, int(round(reached.get(aid, 0.0) * 60)))
            ach_tot = known_tot.get(aid, rt.achievements_total)
            if ach_tot is None and old is not None:
                ach_tot = old.achievements_total
            ach_unl = rt.achievements_unlocked
            if old is not None:
                ach_unl = max(ach_unl, old.achievements_unlocked, reached_unl.get(aid, 0))
            if ach_tot is not None and ach_tot >= 0:
                ach_unl = min(ach_unl, ach_tot)
            merged.append(Game(
                appid=rt.appid,
                name=rt.name,
                playtime_minutes=play_min,
                has_stats=rt.has_stats or (ach_tot is not None and ach_tot > 0),
                kind=rt.kind,
                achievements_unlocked=ach_unl,
                achievements_total=ach_tot,
            ))
            added_rt = True
        if added_rt:
            merged.sort(key=lambda g: g.name.lower())

        self.session_hours = {}
        self.session_unlocked = {}
        self.session_ach_totals = {}
        return merged

    def _flush_realtime_schedulers(self) -> None:
        """Feed any real-time claimed games into active/Standby Playtime & Achievements schedulers."""
        self._realtime_feed_after_id = None
        if self.games is not None:
            self._feed_active_schedulers(self.games)
            if self.view_mode != "free":
                self._render()

    def _on_free_item_claimed_realtime(self, item: FreeItem, *, feed_delay_ms: int = 2500) -> None:
        """Push a freshly claimed Free Package straight to Playtime & Achievements in real time.

        Updates ``self.games``, both overview lists, KPIs, and ETAs immediately (0 ms) without
        waiting for Steam's Web API cache, and feeds running/Standby schedulers right away
        (with a brief non-blocking settle delay when waking an idle Standby scheduler so the
        local Steam client receives the new license before ``SteamAPI_Init``).
        """
        appid = item.appid
        if appid is None or appid <= 0:
            # SubID-only import (e.g. SteamDB list): schedule background library reload to discover AppID
            if self._free_claim_refresh_at <= 0.0:
                self._free_claim_refresh_at = time.monotonic() + 12.0
            return

        ach_tot = item.achievements if item.achievements is not None else None
        has_stats = True if ach_tot is None else (ach_tot > 0)
        game = Game(
            appid=appid,
            name=item.display_name,
            playtime_minutes=0,
            has_stats=has_stats,
            kind=KIND_FREE,
            achievements_unlocked=0,
            achievements_total=ach_tot,
        )
        self._realtime_claimed_games[appid] = game
        self._invalidate_owned_cache(include_steam=True)

        inserted = False
        if self.games is not None:
            idx = next((i for i, g in enumerate(self.games) if g.appid == appid), None)
            if idx is None:
                self.games = sorted([*self.games, game], key=lambda g: g.name.lower())
                inserted = True
            else:
                existing = self.games[idx]
                if existing.achievements_total is None and ach_tot is not None:
                    self.games[idx] = Game(
                        appid=existing.appid,
                        name=existing.name,
                        playtime_minutes=existing.playtime_minutes,
                        has_stats=existing.has_stats or (ach_tot > 0),
                        kind=existing.kind,
                        achievements_unlocked=existing.achievements_unlocked,
                        achievements_total=ach_tot,
                    )
                    inserted = True

        dlog_info("free", f"realtime handoff appid={appid} name={game.name!r} ach_total={ach_tot} inserted={inserted}")
        if inserted:
            self._append(self.t("free_realtime_pushed", name=game.name, appid=appid))

        # Feed running / Standby Playtime & Achievements schedulers
        if self.games is not None:
            has_pt = (
                self.playtime_scheduler is not None
                and not self._pipeline_owns_playtime
                and self.playtime_scheduler.fixed_seconds is None
            )
            has_ach = self.ach_scheduler is not None and not self._pipeline_owns_ach
            if has_pt or has_ach:
                pt_snap = self.playtime_scheduler.snapshot() if (has_pt and self.playtime_scheduler is not None) else None
                ach_snap = self.ach_scheduler.snapshot() if (has_ach and self.ach_scheduler is not None) else None
                pt_standby = bool(pt_snap is not None and not pt_snap.running and not pt_snap.pending)
                ach_standby = bool(ach_snap is not None and not ach_snap.running and not ach_snap.pending)
                if (pt_standby or ach_standby) and feed_delay_ms > 0:
                    if self._realtime_feed_after_id is None:
                        self._realtime_feed_after_id = self.root.after(
                            feed_delay_ms, self._flush_realtime_schedulers
                        )
                else:
                    self._feed_active_schedulers(self.games)

        # Gentle background reconciliation only when achievement count is unknown
        if ach_tot is None and self._free_claim_refresh_at <= 0.0:
            self._free_claim_refresh_at = time.monotonic() + 20.0

        self._update_controls()
        if self.view_mode != "free":
            self._render()

    def _feed_active_schedulers(self, games: list[Game]) -> tuple[int, int]:
        """Push any newly discovered eligible games directly into running/Standby schedulers."""
        added_pt = 0
        added_ach = 0
        if (self.playtime_scheduler is not None and not self._pipeline_owns_playtime
                and self.playtime_scheduler.fixed_seconds is None):
            sel_p = select_games(games, self.done, playlists.view(self.settings), random_seed=self._pt_random_seed)
            new_p = self.playtime_scheduler.enqueue_games(sel_p.todo)
            added_pt = len(new_p)
            # Waiting games get their fresh playtime (so nothing runs past the target)
            # and stay in the chosen order.
            self.playtime_scheduler.refresh_playtime_queue({g.appid: g for g in games})
            self.playtime_snapshot = self.playtime_scheduler.snapshot()
            if added_pt:
                self._playtime_was_standby = False
                self._append(self.t("auto_refresh_enqueued_playtime", count=added_pt))
                self.playtime_snapshot = self.playtime_scheduler.snapshot()
        if self.ach_scheduler is not None and not self._pipeline_owns_ach:
            sel_a = select_achievement_games(games, self.ach_done, self.settings, random_seed=self._ach_random_seed)
            new_a = self.ach_scheduler.enqueue_games(
                sel_a.todo,
                sort_order=self.settings.achievements_order,
                random_seed=self._ach_random_seed,
            )
            added_ach = len(new_a)
            # Refresh pending game metadata (e.g. newly loaded achievement totals) & keep active order in sync
            self.ach_scheduler.reorder_pending(
                self.settings.achievements_order,
                random_seed=self._ach_random_seed,
                games_by_id={g.appid: g for g in games},
            )
            if added_ach:
                self._ach_was_standby = False
                self._append(self.t("auto_refresh_enqueued_ach", count=added_ach))
            self.ach_snapshot = self.ach_scheduler.snapshot()
        if added_pt or added_ach:
            self._update_controls()
        return added_pt, added_ach

    def _sync_refund_vars_to_settings(self) -> None:
        s = self.settings
        if "refund_guard" not in self.vars:
            return
        s.refund_guard = bool(self.vars["refund_guard"].get())
        try:
            s.refund_guard_days = max(1, min(int(float(str(self.vars["refund_guard_days"].get()).replace(",", "."))), 60))
        except ValueError:
            pass
        try:
            s.refund_guard_hours = max(0.5, min(float(str(self.vars["refund_guard_hours"].get()).replace(",", ".")), 24.0))
        except ValueError:
            pass
        if self.games:
            self._update_refund_guard(self.games)
        before = licence.options_from(s)
        for key, value in licence.options_from({
                "licence_check": bool(self.vars["licence_check"].get()),
                "licence_retry_days": str(self.vars["licence_retry_days"].get()).strip()
                or before["licence_retry_days"]}).items():
            setattr(s, key, value)
        if self.games and licence.options_from(s) != before:
            self._family_rules(self.games, True)
            self._feed_active_schedulers(self.games)
            self._render()

    def _update_refund_guard(self, games: list[Game], announce: bool = False) -> None:
        """Remember when each game first appeared and hold back games that may still be refunded."""
        path = cfg.DATA_DIR / refund_guard.FIRST_SEEN_FILE_NAME
        try:
            existing = refund_guard.load_first_seen(path)
            first_seen, changed = refund_guard.update_first_seen(existing, (g.appid for g in games))
            if changed:
                refund_guard.save_first_seen(path, first_seen)
        except OSError as exc:
            dlog_warn("refund", f"first_seen.json not usable: {exc}")
            first_seen = {}
        s = self.settings
        if not s.refund_guard:
            refund_guard.set_held({})
            return
        before = refund_guard.held_count()
        held = refund_guard.compute_held(games, first_seen, days=s.refund_guard_days, hours=s.refund_guard_hours)
        refund_guard.set_held(held)
        if held and (announce or len(held) != before):
            names = sorted(g.name for g in games if g.appid in held)
            preview = ", ".join(names[:5]) + (" …" if len(names) > 5 else "")
            self._append(self.t("refund_held", count=len(held), days=s.refund_guard_days,
                                hours=f"{s.refund_guard_hours:g}", names=preview))

    # -- price per hour target -------------------------------------------------
    def _build_price_box(self, parent, row: int) -> None:
        t = self.t
        s = self.settings
        box = ttk.Labelframe(parent, text=t("group_price"), padding=8)
        box.grid(row=row, column=0, columnspan=3, sticky="we", pady=(8, 2))
        box.columnconfigure(1, weight=1)

        def line(r: int, key: str, widget, hint: str = "") -> None:
            ttk.Label(box, text=t(key)).grid(row=r, column=0, sticky="w", pady=2, padx=(0, 12))
            widget.grid(row=r, column=1, sticky="w", pady=2)
            if hint:
                ttk.Label(box, text=hint, style="Muted.TLabel", wraplength=420,
                          justify="left").grid(row=r, column=2, sticky="w", padx=(10, 0))

        self._price_mode_labels = {m: t("target_mode_" + m) for m in price_target.TARGET_MODES}
        self.vars["target_mode"] = tk.StringVar(value=self._price_mode_labels[price_target.normalize_mode(s.target_mode)])
        mode_combo = ttk.Combobox(box, values=list(self._price_mode_labels.values()), width=34,
                                  textvariable=self.vars["target_mode"], state="readonly")
        line(0, "target_mode", mode_combo, t("hint_target_mode"))
        self._price_source_labels = {m: t("price_source_" + m) for m in price_target.SOURCES}
        self.vars["price_source"] = tk.StringVar(
            value=self._price_source_labels[price_target.normalize_source(s.price_source)])
        source_combo = ttk.Combobox(box, values=list(self._price_source_labels.values()), width=34,
                                    textvariable=self.vars["price_source"], state="readonly")
        line(1, "price_source", source_combo, t("hint_price_source"))
        self.vars["price_goal"] = tk.StringVar(value=f"{s.price_goal:.2f}")
        line(2, "price_goal", ttk.Spinbox(box, from_=0, to=10, increment=0.01, width=8, format="%.2f",
                                          textvariable=self.vars["price_goal"]), t("hint_price_goal"))
        self.vars["price_max_hours"] = tk.StringVar(value=f"{s.price_max_hours:g}")
        line(3, "price_max_hours", ttk.Spinbox(box, from_=0, to=100000, increment=10, width=8,
                                               textvariable=self.vars["price_max_hours"]), t("hint_price_max_hours"))
        self.vars["price_country"] = tk.StringVar(value=s.price_country)
        line(4, "price_country", ttk.Entry(box, textvariable=self.vars["price_country"], width=5),
             t("hint_price_country"))
        self.vars["itad_key"] = tk.StringVar(value=s.itad_key)
        key_row = ttk.Frame(box)
        # the button first: in a narrow window the field gives way, not the button
        ttk.Button(key_row, text=t("itad_get_key"),
                   command=lambda: webbrowser.open("https://isthereanydeal.com/apps/my/")).pack(side="right", padx=(8, 0))
        ttk.Entry(key_row, textvariable=self.vars["itad_key"], show="•", width=40).pack(
            side="left", fill="x", expand=True)
        line(5, "itad_key", key_row, t("hint_itad_key"))
        key_row.grid_configure(sticky="we")
        buttons = ttk.Frame(box)
        buttons.grid(row=6, column=0, columnspan=3, sticky="w", pady=(6, 2))
        ttk.Button(buttons, text=t("price_import_csv"), command=self._import_own_prices).pack(side="left")
        ttk.Button(buttons, text=t("price_reload"), command=lambda: self._refresh_price_targets(
            self.games, force=True)).pack(side="left", padx=(8, 0))
        self.vars["price_status"] = tk.StringVar(value="")
        ttk.Label(box, textvariable=self.vars["price_status"], style="Hint.TLabel", wraplength=780,
                  justify="left").grid(row=7, column=0, columnspan=3, sticky="w")
        for key in ("target_mode", "price_source"):
            self.vars[key].trace_add("write", lambda *_: self._update_playtime_mode_preview())

    def _price_mode_value(self) -> str:
        label = self.vars["target_mode"].get()
        for mode, text in self._price_mode_labels.items():
            if text == label:
                return mode
        return price_target.TARGET_HOURS

    def _price_source_value(self) -> str:
        label = self.vars["price_source"].get()
        for src, text in self._price_source_labels.items():
            if text == label:
                return src
        return price_target.SOURCE_REGULAR

    def _refresh_price_targets(self, games: Optional[list[Game]], force: bool = False) -> None:
        """Load prices in the background and compute each game's target (price mode only)."""
        s = self.settings
        self._target_gen = gen = getattr(self, "_target_gen", 0) + 1

        def ready(targets: dict, msg: str) -> None:
            if gen == self._target_gen:   # v4.1.3: else the target was changed meanwhile, a newer answer follows
                self._targets_ready(targets, msg)

        if games and beat_times.is_beat(s.target_mode):
            if "price_status" in self.vars:
                self.vars["price_status"].set("")
            self._beat_load(games, force=force, then=lambda r, msg: ready(r.targets, msg))
            return
        if games and s.beat_column:
            self._beat_load(games, force=force and not price_target.uses_prices(s.target_mode))
        else:
            beat_times.set_shown({})
            self._beat_columns()
        if not price_target.uses_prices(s.target_mode) or not games:
            price_target.clear()
            if "price_status" in self.vars:
                self.vars["price_status"].set("")
            self._apply_retarget()
            waiting, self._start_after_prices = getattr(self, "_start_after_prices", None), None
            if waiting is not None and self.playtime_scheduler is None:
                self._start_run(*waiting)   # the start waited for prices that are no longer needed
            return
        appids = [g.appid for g in games if g.kind not in (KIND_FREE, KIND_FAMILY)]
        free_ids = {g.appid for g in games if g.kind in (KIND_FREE, KIND_FAMILY)}
        source, country, key = s.price_source, s.price_country, s.itad_key
        goal, cap = s.price_goal, s.price_max_hours
        data_dir, cache_dir = cfg.DATA_DIR, cfg.CACHE_DIR
        if "price_status" in self.vars:
            self.vars["price_status"].set(self.t("price_loading", count=len(appids)))

        def work():
            own = price_target.load_own(data_dir / price_target.OWN_FILE_NAME)
            store = price_target.refresh_prices(appids, cache_dir, source=source, country=country, itad_key=key,
                                                log=self.log, max_age=0 if force else price_target.CACHE_MAX_AGE)
            targets = price_target.compute_targets(appids, store, own, source, goal, cap)
            for appid in free_ids:
                targets[appid] = None
            priced = sum(1 for v in targets.values() if v)
            no_low = (source == price_target.SOURCE_LOWEST and not key.strip())

            def apply():
                msg = self.t("price_loaded", priced=priced, total=len(targets), own=len(own))
                if no_low:
                    msg += " " + self.t("price_no_itad_key")
                if "price_status" in self.vars and gen == self._target_gen:
                    self.vars["price_status"].set(msg)
                ready(targets, msg)

            self.events.put(("call", apply))

        threading.Thread(target=work, daemon=True).start()

    def _targets_ready(self, targets: dict, msg: str) -> None:
        """Prices or playthrough times are there: every game has its target now."""
        price_target.set_targets(targets, active=True)
        self._append(msg)
        pending_start = getattr(self, "_start_after_prices", None)
        if pending_start is not None:
            self._start_after_prices = None
            if self.playtime_scheduler is None:
                self._start_run(*pending_start)
        if getattr(self, "_retarget_pending", False):
            self._apply_retarget()
        elif self.playtime_scheduler is not None:
            try:
                self.playtime_scheduler.refresh_playtime_queue()
            except Exception:  # noqa: BLE001 - never break the UI on a queue refresh
                pass
        self._render()
        self._render_stats_if_open()

    # -- statistics tab -------------------------------------------------------------

    def _build_stats(self, tab: ttk.Frame) -> None:
        t = self.t
        page = tab
        tab, self._stats_fit = wheel_scope.scroll_page(page, PANEL, lambda: self.tabs.select() == str(page))
        top = ttk.Frame(tab)
        top.pack(fill="x")
        ttk.Label(top, text=t("stats_title"), style="Section.TLabel").pack(side="left")
        ttk.Button(top, text=t("stats_load_prices"), style="Compact.TButton",
                   command=self._load_stats_prices).pack(side="right")
        ttk.Button(top, text=t("stats_refresh"), style="Compact.TButton",
                   command=self._render_stats).pack(side="right", padx=(0, 6))
        ttk.Button(top, text="⚙", width=3, style="Compact.TButton",
                   command=self._review_options).pack(side="right", padx=(0, 6))
        self.review_btn = ttk.Button(top, text="🗃 " + t("rv_button"), style="Compact.TButton",
                                     command=self._open_review)
        self.review_btn.pack(side="right", padx=(0, 2))
        button_rows.wrap(top)
        remind = idle_review.reminder_year(self.settings)
        if remind is not None:
            ttk.Label(tab, text="🗃 " + t("rv_remind_line", year=remind), style="Hint.TLabel", wraplength=960,
                      justify="left").pack(fill="x", pady=(6, 0))
        self.stats_status = tk.StringVar(value=t("stats_empty"))
        status = ttk.Label(tab, textvariable=self.stats_status, style="Hint.TLabel", wraplength=960, justify="left")
        status.pack(fill="x", pady=(6, 8))
        status.bind("<Configure>", lambda e: e.widget.configure(wraplength=max(200, e.width - 2)))

        cards = ttk.Frame(tab)
        cards.pack(fill="x")
        self._build_rank_panel(tab, cards)
        self.stats_cards: dict[str, tuple[tk.StringVar, tk.StringVar]] = {}
        layout = stats_dashboard.CARD_ROWS
        for r, row in enumerate(layout):
            for c, key in enumerate(row):
                cards.columnconfigure(c, weight=1, uniform="stats")
                card = ttk.Frame(cards, style="Card.TFrame", padding=(12, 6))
                card.grid(row=r, column=c, sticky="nsew", padx=(0 if c == 0 else 8, 0), pady=(0 if r == 0 else 8, 0))
                ttk.Label(card, text=t(key).upper(), style="CardTitle.TLabel").pack(anchor="w")
                value, sub = tk.StringVar(value="–"), tk.StringVar(value="")
                ttk.Label(card, textvariable=value, style="CardValue.TLabel").pack(anchor="w")
                sub_label = ttk.Label(card, textvariable=sub, style="CardSub.TLabel", wraplength=200)
                sub_label.pack(anchor="w", fill="x")
                sub_label.bind("<Configure>", lambda e: e.widget.configure(wraplength=max(80, e.width - 2)))
                self.stats_cards[key] = (value, sub)

        bottom = ttk.Frame(tab)
        bottom.pack(fill="both", expand=True, pady=(12, 0))
        for c in range(3):
            bottom.columnconfigure(c, weight=1, uniform="stbottom")
        bottom.rowconfigure(1, weight=1)
        ttk.Label(bottom, text=t("st_buckets"), style="Section.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(bottom, text=t("st_top_played"), style="Section.TLabel").grid(row=0, column=1, sticky="w", padx=(8, 0))
        self.stats_canvas = tk.Canvas(bottom, bg=PANEL, highlightthickness=0, bd=0, height=180)
        self.stats_canvas.grid(row=1, column=0, sticky="nsew")
        self.stats_canvas.bind("<Configure>", lambda _e: self._draw_stats_buckets())
        self._stats_last: Optional[stats_dashboard.Stats] = None

        def make_tree(parent: tk.Misc, cols: tuple[tuple[str, int, str], ...]) -> ttk.Treeview:
            frame = ttk.Frame(parent)
            tree = ttk.Treeview(frame, columns=[c for c, _, _ in cols], show="headings", height=8, selectmode="browse")
            for col, width, anchor in cols:
                tree.heading(col, text=t("st_col_" + col), anchor=anchor)
                tree.column(col, width=width, anchor=anchor, stretch=(col == "name"))
            scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
            tree.configure(yscrollcommand=scroll.set)
            scroll.pack(side="right", fill="y")
            tree.pack(side="left", fill="both", expand=True)
            tree._frame = frame  # type: ignore[attr-defined]
            return tree

        self.stats_top_tree = make_tree(bottom, (("name", 200, "w"), ("hours", 80, "e")))
        self.stats_top_tree._frame.grid(row=1, column=1, sticky="nsew", padx=(8, 0))  # type: ignore[attr-defined]
        nb = ttk.Notebook(bottom)
        nb.grid(row=0, column=2, rowspan=2, sticky="nsew", padx=(8, 0))
        value_cols = (("name", 160, "w"), ("price", 70, "e"), ("hours", 70, "e"), ("per_hour", 70, "e"))
        self.stats_worst_tree = make_tree(nb, value_cols)
        self.stats_close_tree = make_tree(nb, value_cols)
        nb.add(self.stats_worst_tree._frame, text=t("st_worst"))  # type: ignore[attr-defined]
        nb.add(self.stats_close_tree._frame, text=t("st_closest"))  # type: ignore[attr-defined]

    def _open_review(self) -> None:
        """v4.4.1: the personnel file is drawn with Qt, so it opens as a window of its own."""
        why = window_choice.problem(window_choice.QT)
        if not why:
            try:
                review_open.show(self.games or [])
                return
            except OSError as exc:
                why = str(exc)
        messagebox.showwarning(self.t("title"), why)

    def _review_options(self) -> None:
        t, s = self.t, self.settings
        menu = tk.Menu(self.root, tearoff=0, bg=CARD, fg=TEXT, activebackground="#2e5c8a",
                       activeforeground="#ffffff", selectcolor=TEXT, relief="flat", bd=1)
        now = idle_review.options_from(s)

        def put(key: str, value: object) -> None:
            setattr(s, key, value)
            self._save_settings(s)

        self._review_vars = []          # Tk forgets a variable that nobody holds
        for key, text in (("review_ach_runs", "ach"), ("review_names", "names"), ("review_humor", "humor"),
                          ("review_animate", "animate"), ("review_remind", "remind")):
            var = tk.BooleanVar(value=now[key])
            self._review_vars.append(var)
            menu.add_checkbutton(label=t("rv_set_" + text), variable=var,
                                 command=lambda k=key, v=var: put(k, bool(v.get())))
        count = tk.IntVar(value=now["review_top"])
        self._review_vars.append(count)
        more = tk.Menu(menu, tearoff=0, bg=CARD, fg=TEXT, activebackground="#2e5c8a",
                       activeforeground="#ffffff", selectcolor=TEXT)
        for n in range(idle_review.TOP_LIMITS[0], idle_review.TOP_LIMITS[1] + 1):
            more.add_radiobutton(label=str(n), value=n, variable=count, command=lambda v=n: put("review_top", v))
        menu.add_cascade(label=t("rv_set_top"), menu=more)
        try:
            menu.tk_popup(self.review_btn.winfo_rootx(), self.review_btn.winfo_rooty() + self.review_btn.winfo_height())
        finally:
            menu.grab_release()

    def _on_tab_changed(self) -> None:
        try:
            if self.tabs.select() == str(self.dashboard_tab):
                if self.view_mode != "free":
                    self._render()
            elif self.tabs.select() == str(self.stats_tab):
                self._render_stats()
            elif self.tabs.select() == str(self.savetab_tab):
                self._savetab_render()
                if self.settings.savetab_autoscan:
                    self._savetab_scan()
            elif self.tabs.select() == str(self.store_search_tab):
                self._ss_on_tab_shown()
            elif self.tabs.select() == str(self.inventory_frame):
                self.inventory_page.shown()
            elif self._settings_tab_open():
                if self._settings_width:
                    self._layout_settings(self._settings_width)
                self._refresh_profile_status()
                self._refresh_cache_overview(live=True)
        except tk.TclError:
            pass

    def _stats_prices(self) -> tuple[dict[int, price_target.StorePrice], dict[int, float]]:
        data_dir = cfg.DATA_DIR
        # v3.9.9: only the own games, the file holds a price for every app on Steam
        store = price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME,
                                        [g.appid for g in (self.games or [])])
        own = price_target.load_own(data_dir / price_target.OWN_FILE_NAME)
        return store, own

    def _render_stats_if_open(self) -> None:
        """New numbers: draw them only if somebody looks; opening the tab draws them anyway."""
        try:
            if self.tabs.select() == str(self.stats_tab):
                self._render_stats()
        except tk.TclError:
            pass

    def _render_stats(self) -> None:
        if not hasattr(self, "stats_cards"):
            return
        t = self.t
        games = self._rank_games()      # with the hours of right now, like the rank hunter above
        if not games:
            self.stats_status.set(t("stats_empty"))
            return
        de = decimal_comma(t.language)
        try:
            store, own = self._stats_prices()
        except Exception:  # noqa: BLE001 - a broken cache file must not break the tab
            store, own = {}, {}
        source = price_target.normalize_source(self.settings.price_source)
        st = stats_dashboard.compute(games, store, own, source)
        self._stats_last = st
        money = lambda v: stats_dashboard.money(v, st.currency, de)  # noqa: E731
        hrs = lambda v: stats_dashboard.hours_text(v, de)  # noqa: E731
        cards = stats_dashboard.card_texts(st, t, de)
        for key, (value, sub) in cards.items():
            self.stats_cards[key][0].set(value)
            self.stats_cards[key][1].set(sub)
        src_label = t("price_source_" + source)
        if store:
            status = t("stats_status", total=st.total, priced=st.priced, source=src_label)
            if source == price_target.SOURCE_LOWEST and not st.lowest_known:
                status += " " + t("price_no_itad_key")
        else:
            status = t("stats_no_prices")
        self.stats_status.set(status)
        self.stats_top_tree.delete(*self.stats_top_tree.get_children())
        for _appid, name, hours in st.top_played:
            self.stats_top_tree.insert("", "end", values=(name, hrs(hours)))
        for tree, rows in ((self.stats_worst_tree, st.worst_value), (self.stats_close_tree, st.closest)):
            tree.delete(*tree.get_children())
            for v in rows:
                tree.insert("", "end", values=(v.name, money(v.price), hrs(v.hours),
                                               money(v.per_hour or 0.0)))
        self._draw_stats_buckets()
        self._rank_refresh()
        self._stats_fit()

    def _draw_stats_buckets(self) -> None:
        canvas = getattr(self, "stats_canvas", None)
        st = getattr(self, "_stats_last", None)
        if canvas is None:
            return
        canvas.delete("all")
        if st is None or not st.buckets:
            return
        w, h = max(canvas.winfo_width(), 50), max(canvas.winfo_height(), 50)
        peak = max(n for _, n in st.buckets) or 1
        n = len(st.buckets)
        pad, label_h = 8, 34
        slot = (w - 2 * pad) / n
        for i, (key, count) in enumerate(st.buckets):
            x0 = pad + i * slot + slot * 0.15
            x1 = pad + (i + 1) * slot - slot * 0.15
            bar_h = (h - label_h - 22) * count / peak
            y1 = h - label_h
            color = MUTED if key == "never" else ACCENT
            canvas.create_rectangle(x0, y1 - bar_h, x1, y1, fill=color, width=0)
            canvas.create_text((x0 + x1) / 2, y1 - bar_h - 8, text=str(count), fill=TEXT, font=("Segoe UI", 9))
            canvas.create_text((x0 + x1) / 2, y1 + 14, text=self.t("st_bucket_" + key), fill=MUTED,
                               font=("Segoe UI", 8), width=slot)

    def _load_stats_prices(self) -> None:
        games = list(self.games or [])
        if not games:
            self.stats_status.set(self.t("stats_empty"))
            return
        s = self.settings
        appids = [g.appid for g in games if g.kind not in (KIND_FREE, KIND_FAMILY)]
        key, country = s.itad_key, s.price_country
        source = price_target.SOURCE_LOWEST if key.strip() else price_target.SOURCE_REGULAR
        self.stats_status.set(self.t("price_loading", count=len(appids)))

        def work():
            try:
                price_target.refresh_prices(appids, cfg.CACHE_DIR, source=source, country=country, itad_key=key,
                                            log=self.log)
            except Exception as exc:  # noqa: BLE001 - network errors end up in the log
                self.log(f"[stats] prices not loaded: {exc}")
            self.events.put(("call", self._render_stats))

        threading.Thread(target=work, daemon=True).start()

    def _ask_own_price(self, appid: int, name: str) -> None:
        path = cfg.DATA_DIR / price_target.OWN_FILE_NAME
        own = price_target.load_own(path)
        current = f"{own[appid]:.2f}" if appid in own else ""
        answer = simpledialog.askstring(self.t("price_own_title"), self.t("price_own_prompt", name=name),
                                        initialvalue=current, parent=self.root)
        if answer is None:
            return
        price = price_target.parse_price(answer)
        if price is None:
            own.pop(appid, None)
        else:
            own[appid] = price
        try:
            price_target.save_own(path, own)
        except OSError as exc:
            messagebox.showerror(self.t("title"), str(exc))
            return
        self._append(self.t("price_own_saved", name=name,
                            price=f"{price:.2f}" if price is not None else "–"))
        self._refresh_price_targets(self.games)

    def _import_own_prices(self) -> None:
        file = filedialog.askopenfilename(parent=self.root, title=self.t("price_import_csv"),
                                          filetypes=[("CSV", "*.csv *.txt"), ("*", "*")])
        if not file:
            return
        try:
            text = Path(file).read_text(encoding="utf-8-sig", errors="replace")
        except OSError as exc:
            messagebox.showerror(self.t("title"), str(exc))
            return
        names = {g.name: g.appid for g in (self.games or [])}
        found, bad = price_target.parse_csv(text, names)
        path = cfg.DATA_DIR / price_target.OWN_FILE_NAME
        own = price_target.load_own(path)
        own.update(found)
        try:
            price_target.save_own(path, own)
        except OSError as exc:
            messagebox.showerror(self.t("title"), str(exc))
            return
        msg = self.t("price_imported", count=len(found), bad=len(bad))
        self._append(msg)
        messagebox.showinfo(self.t("title"), msg)
        self._refresh_price_targets(self.games)

    def _load_library(self, then, *, force: bool = False, include_achievements: bool = False,
                      silent: bool = False) -> None:
        """Fetch the library in a background thread, then call ``then(games)`` in the UI thread."""
        if not force and self.games is not None:
            then(self.games)
            return
        if self.loading:
            self._pending_load_callbacks.append((then, include_achievements))
            return
        self.loading = True
        self._update_controls()
        if not silent:
            self._append(self.t("loading"))
            self.status.set(self.t("loading"))
        self._render()
        settings = self.settings
        borrowed = self._family_hook()
        if self.games is None and not self.kept.games:
            self._show_kept_library(settings)

        def work():
            try:
                games = fetch_library(settings.api_key, settings.steam_id, settings.steam_path,
                                      settings.extra_appids, log=self.log, family=borrowed)
            except LibraryError as exc:
                message = str(exc)  # "exc" is deleted when the except block ends
                problems.note(problems.LIBRARY)

                def fail():
                    self.loading = False
                    self._takeover_running = {}   # the start buttons work again and take the games over
                    self._pending_load_callbacks.clear()
                    self._start_wishes.clear()
                    self._ach_waiters.clear()
                    if self.settings.auto_refresh_minutes > 0:
                        self._next_auto_refresh_at = time.monotonic() + self.settings.auto_refresh_minutes * 60.0
                    self._update_controls()
                    self._append(message)
                    if not silent:
                        messagebox.showerror(self.t("title"), message)
                    self._render()

                self.events.put(("call", fail))
                return

            progress: dict[int, tuple[int, int]] = {}
            if include_achievements:
                appids = [g.appid for g in games if g.has_stats]
                if appids:
                    progress = fetch_achievement_progress(
                        settings.api_key, settings.steam_id, appids,
                        steam_path=settings.steam_path, log=self.log,
                    )
                    if progress:
                        games = apply_achievement_progress(games, progress)

            kept.save_library(settings, games)

            def done():
                self.loading = False
                self._library_gen += 1
                self._library_at = time.monotonic()
                gen = self._library_gen
                if self.settings.auto_refresh_minutes > 0:
                    self._next_auto_refresh_at = time.monotonic() + self.settings.auto_refresh_minutes * 60.0
                merged = self._merge_live_library(games)
                self.games = merged
                self._invalidate_owned_cache()
                self._update_refund_guard(merged, announce=not silent)
                self._family_rules(merged, announce=not silent)
                self._rank_next = 0.0       # new numbers: look at the total again
                self._refresh_price_targets(merged)
                self._playlist_loaded(merged)
                if not silent:
                    counts = {kind: sum(1 for g in merged if g.kind == kind) for kind in ("game", "free", "app", "extra")}
                    self._append(self.t("loaded_detail", count=len(merged), **counts))
                    self.status.set(self.t("loaded", count=len(merged)))
                    if include_achievements and progress:
                        done_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u >= tot)
                        open_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u < tot)
                        self._append(self.t("ach_progress_loaded", done=done_cnt, open=open_cnt,
                                            total=done_cnt + open_cnt))
                self._feed_active_schedulers(merged)
                self._update_controls()
                self._render()
                self._render_stats_if_open()
                pending_cbs = list(self._pending_load_callbacks)
                self._pending_load_callbacks.clear()
                ready_cbs = [cb for cb, need_ach in pending_cbs if include_achievements or not need_ach]
                ach_cbs = [cb for cb, need_ach in pending_cbs if need_ach and not include_achievements]
                if not include_achievements:
                    self._load_achievement_progress(merged, gen, silent=silent, then_list=ach_cbs)
                then(merged)
                for cb in ready_cbs:
                    cb(merged)
                if include_achievements:
                    self._flush_ach_waiters()

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def _show_kept_library(self, settings: Settings) -> None:
        """v4.5.7: the library of the last time stands in the lists until Steam has answered. Nothing runs from it."""
        account = self._account_active

        def show(found: kept.Library) -> None:
            if self.games is None and account == self._account_active:
                self.kept = found
                self._render()

        def work() -> None:
            found = kept.load_library(settings)
            if found.games:
                self.events.put(("call", lambda: show(found)))

        threading.Thread(target=work, name="kept-library", daemon=True).start()

    # -- v3.5.2: achievement counts, library and Steam profile -------------------------
    def _num(self, value: int) -> str:
        sep = "." if decimal_comma(self.t.language) else ","
        return f"{int(value):,}".replace(",", sep)

    def _ach_summary_text(self, view) -> str:
        """Overview line of the Achievements tab with the counts the user switched on."""
        t = self.t
        parts = [t("overall_ach_base", percent=f"{view.fraction * 100:.1f}", done=view.done, total=view.counted)]
        if self.settings.ach_count_library:
            parts.append(t("overall_ach_library", unlocked=self._num(view.unlocked_total),
                           ach_total=self._num(view.achievements_total)))
        if self.settings.ach_count_steam:
            counts = profile_features.steam_counts(
                ((r.appid, r.unlocked, r.total_achievements) for r in view.rows), self._profile_statuses)
            text = t("overall_ach_steam", unlocked=self._num(counts.unlocked), total=self._num(counts.total),
                     perfect=self._num(counts.perfect))
            lib = {r.appid: r.total_achievements for r in view.rows}
            summ = profile_features.summarize(lib, self._profile_statuses)
            if self._profile_scan_running and summ.open:
                text += " " + t("overall_ach_steam_scan", done=self._num(summ.checked), total=self._num(summ.total))
            elif counts.unchecked:
                text += " " + t("overall_ach_steam_approx")
            parts.append(text)
        if not self.settings.ach_table_on:       # the table says it as well
            pot = self._cached_achievement_potential(view.rows)
            if pot.free_achievements:
                parts.append(t("overall_ach_potential", total=self._num(pot.total),
                               free=self._num(pot.free_achievements)))
        parts.append(t("overall_ach_all", all=self._num(len(view.rows))))
        return "  ·  ".join(parts)

    def _start_profile_scan(self) -> None:
        """Find out in the background which games the Steam profile counts (cached, see profile_features)."""
        self._refresh_profile_status()
        if not self.settings.ach_count_steam or not self.games or self._profile_scan_running or self._stop_holds("scans"):
            return
        if self._start_order.holds("profile"):
            return
        if self._profile_cache is None:
            self._profile_cache = profile_features.ProfileFeaturesCache(
                cfg.CACHE_DIR / "profile_features_cache.json")
            self._profile_statuses = self._profile_cache.statuses()
        self._apply_cache_rules()   # v3.7.4: "refresh every N days" = the answers' age limit
        totals = {g.appid: g.achievements_total for g in self.games
                  if g.achievements_total is not None and g.achievements_total > 0}
        if not totals:
            return
        if (self.settings.catalog_cache and self._catalog is not None
                and self.settings.profile_scan_scope == "catalog"):   # v3.8.9: "library only" stops here
            # v3.6.2: the rest of Steam after the own games (dict order = library first)
            # v3.6.3: only apps that really have achievements (store details), no store-less ghosts twice
            for appid, count in self._catalog.profile_candidates().items():
                totals.setdefault(appid, count)
        self._profile_scan_again = False
        self._maybe_start_catalog()
        cache = self._profile_cache
        gen = self._profile_scan_gen
        self._profile_scan_running = True
        self._profile_scan_stop = False
        last = [0.0]

        def on_progress(prog: profile_features.ScanProgress) -> None:
            now = time.monotonic()
            if prog.running and now - last[0] < 3.0:
                return
            last[0] = now
            snap = profile_features.ScanProgress(prog.checked, prog.total, prog.running)
            statuses = cache.statuses()

            def apply() -> None:
                if gen != self._profile_scan_gen:
                    return
                self._profile_scan = snap
                self._profile_statuses = statuses
                self._refresh_profile_status()
                if self.view_mode == "achievements":
                    self._render()

            self.events.put(("call", apply))

        def work() -> None:
            try:
                todo, _ = profile_features.plan(totals, cache)
                if todo:
                    self.events.put(("call", lambda: self._append(
                        self.t("ach_count_scan_start", n=len(todo)), component="profile")))
                prog = profile_features.scan(totals, cache, on_progress=on_progress,
                                             page_delay=float(self.settings.profile_page_delay),
                                             should_stop=lambda: self._profile_scan_stop
                                             or gen != self._profile_scan_gen
                                             or not self.settings.ach_count_steam)
                statuses = cache.statuses()
                limited = sum(1 for a in totals if statuses.get(a) == profile_features.LIMITED)

                def done() -> None:
                    self._profile_scan_running = False
                    if gen != self._profile_scan_gen or self._profile_scan_again:
                        self._start_profile_scan()  # "start over" was pressed / the catalog grew
                        return
                    self._profile_scan = prog
                    self._profile_statuses = statuses
                    if todo:
                        self._append(self.t("ach_count_scan_done", limited=limited, total=len(totals)),
                                     component="profile")
                    self._refresh_profile_status()
                    if self.view_mode == "achievements":
                        self._render()

                self.events.put(("call", done))
            except Exception as exc:  # never let the counting break the app
                dlog_error("profile", f"profile scan failed: {exc}", exc_info=exc)
                self.events.put(("call", lambda: setattr(self, "_profile_scan_running", False)))

        threading.Thread(target=work, daemon=True).start()

    def _profile_status_text(self) -> str:
        """v3.5.6: one line for the settings – how far the Steam-profile check is."""
        t = self.t
        if not self.settings.ach_count_steam:
            return t("ach_scan_status_off")
        totals = {g.appid: g.achievements_total for g in (self.games or [])
                  if g.achievements_total is not None and g.achievements_total > 0}
        if not totals:
            return t("ach_scan_status_wait")
        summ = profile_features.summarize(totals, self._profile_statuses)
        if self._profile_scan_running and summ.open:
            done, total = summ.checked, summ.total   # v3.6.2: library only, the catalog has its own line
            minutes = max(1, round(profile_features.remaining_seconds(max(0, total - done), float(self.settings.profile_page_delay)) / 60))
            return t("ach_scan_status_running", done=self._num(done), total=self._num(total),
                     minutes=self._num(minutes))
        if summ.open:
            return t("ach_scan_status_partial", done=self._num(summ.checked), total=self._num(summ.total))
        return t("ach_scan_status_done", total=self._num(summ.total), full=self._num(summ.full),
                 limited=self._num(summ.limited), unknown=self._num(summ.unknown))

    def _profile_catalog_status_text(self) -> str:
        """v3.8.9: second line of the profile check – the rest of the Steam catalog (own games excluded)."""
        t = self.t
        if not self.settings.ach_count_steam:
            return ""
        if not self.settings.catalog_cache:
            return t("profile_catalog_off_catalog")
        if self.settings.profile_scan_scope != "catalog":
            return t("profile_catalog_off_scope")
        cat = self._catalog
        if cat is None or not cat.apps:
            return t("profile_catalog_wait")
        owned = own_appids(self.games or [])
        rest = {a: c for a, c in cat.profile_candidates().items() if a not in owned}
        summ = profile_features.summarize(rest, self._profile_statuses)
        if not summ.open:
            return t("profile_catalog_done", total=self._num(summ.total), limited=self._num(summ.limited))
        secs = profile_features.remaining_seconds(summ.open, float(self.settings.profile_page_delay))
        left = (t("catalog_left_h", n=self._num(round(secs / 3600))) if secs >= 5400
                else t("catalog_left_min", n=self._num(max(0, round(secs / 60)))))
        lib_open = profile_features.summarize(
            {g.appid: g.achievements_total for g in (self.games or [])
             if g.achievements_total is not None and g.achievements_total > 0}, self._profile_statuses).open
        key = "profile_catalog_waits_library" if lib_open else "profile_catalog_running"
        return t(key, done=self._num(summ.checked), total=self._num(summ.total),
                 limited=self._num(summ.limited), left=left)

    def _num_text(self, value: float) -> str:
        """2.0 -> "2", 2.5 -> "2.5" (or "2,5" where the language writes a decimal comma)."""
        text = f"{float(value):g}"
        return text.replace(".", ",") if decimal_comma(self.t.language) else text

    def _on_profile_scan_option(self) -> None:
        """v3.8.9: scope (library / library + catalog) and the pause between two store pages."""
        s = self.settings
        changed = False
        if "profile_scan_scope" in self.vars:
            label = self.vars["profile_scan_scope"].get()
            scope = next((k for k, v in getattr(self, "_profile_scope_labels", {}).items() if v == label),
                         s.profile_scan_scope)
            if scope != s.profile_scan_scope:
                s.profile_scan_scope = scope
                changed = True
                dlog_info("profile", f"scope: {scope}")
        if "profile_page_delay" in self.vars:
            try:
                delay = float(str(self.vars["profile_page_delay"].get()).replace(",", "."))
            except ValueError:
                delay = s.profile_page_delay
            delay = min(cfg.PROFILE_PAGE_DELAY_MAX, max(cfg.PROFILE_PAGE_DELAY_MIN, delay))
            if abs(delay - s.profile_page_delay) > 1e-9:
                s.profile_page_delay = delay
                changed = True
                dlog_info("profile", f"page delay: {delay}")
            self.vars["profile_page_delay"].set(self._num_text(s.profile_page_delay))
        if changed:
            self._save_settings(s)
            if self._profile_scan_running:      # stop after the current page, start again with the new options
                self._profile_scan_stop = True
                self._profile_scan_again = True
            else:
                self._start_profile_scan()
        self._refresh_profile_status()

    def _settings_tab_open(self) -> bool:
        try:
            return self.tabs.select() == str(self.settings_tab)
        except (tk.TclError, AttributeError):
            return False

    def _refresh_profile_status(self) -> None:
        var = self._profile_status_var
        if var is not None:
            try:
                var.set(self._profile_status_text())
            except tk.TclError:
                pass
        pvar = getattr(self, "_profile_catalog_var", None)
        # v3.9.9: this one counts the whole catalog, so only while somebody can read it
        if pvar is not None and self._settings_tab_open():
            try:
                pvar.set(self._profile_catalog_status_text())
            except tk.TclError:
                pass
        cvar = self._catalog_status_var
        if cvar is not None and self._settings_tab_open():
            try:
                cvar.set(self._catalog_status_text())
            except tk.TclError:
                pass

    # -- v3.6.2: whole Steam catalog ---------------------------------------------------------
    def _catalog_path(self) -> Path:
        return cfg.CACHE_DIR / catalog.FILE_NAME

    def _load_catalog_async(self, then=None) -> None:
        """v3.9.9: read the catalog in a thread, then call ``then()`` in the window thread.

        More than 300,000 apps take seconds; read in the window thread the program was "not
        responding" a few seconds after every start.
        """
        if self._catalog is not None:
            if then is not None:
                then()
            return
        if then is not None and then not in self._catalog_waiters:
            self._catalog_waiters.append(then)
        if self._catalog_loader is not None:
            return
        path, known, box = self._catalog_path(), self._free_cache.achievements, {}
        want_counts = self.settings.catalog_cache

        def work() -> None:
            started = time.monotonic()
            collecting = gc.isenabled()
            gc.disable()   # a million new objects: every full pass would stop all threads
            try:
                cat = catalog.SteamCatalog(path, gentle=True)
                if want_counts:
                    box["new"] = {a: c for a, c in cat.known_counts().items() if a not in known}
                box["cat"] = cat
                gc.freeze()   # they stay for the whole run: later passes need not look at them again
            except Exception as exc:  # noqa: BLE001 - then the next use reads it the old way
                dlog_warn("catalog", f"background load failed: {exc}")
            finally:
                if collecting:
                    gc.enable()
            dlog_debug("catalog", f"loaded in the background in {time.monotonic() - started:.1f}s")
            self.events.put(("call", lambda: self._catalog_loaded(loader)))

        thread = threading.Thread(target=work, name="catalog-load", daemon=True)
        loader = (thread, path, box)
        self._catalog_loader = loader
        thread.start()

    def _take_loaded_catalog(self, loader) -> None:
        if self._catalog_loader is not loader:
            return   # already taken over, or the catalog was deleted or moved meanwhile
        self._catalog_loader = None
        _thread, path, box = loader
        if self._catalog is None and path == self._catalog_path() and "cat" in box:
            self._catalog = box["cat"]
            if self.settings.catalog_cache:
                for appid, count in box.get("new", {}).items():
                    self._free_cache.achievements.setdefault(appid, count)

    def _catalog_loaded(self, loader) -> None:
        self._take_loaded_catalog(loader)
        waiters, self._catalog_waiters = self._catalog_waiters, []
        if self._catalog is None:
            if waiters and self.settings.catalog_cache:
                self._ensure_catalog()
            else:
                return
        for then in waiters:
            then()
        if self.settings.catalog_cache and self._profile_scan_running:
            self._restart_profile_scan_soft()   # it began with the library only
        self._refresh_profile_status()
        self._cmem_apply()      # the choice changed while it was read

    def _ensure_catalog(self) -> catalog.SteamCatalog:
        loader = self._catalog_loader
        if self._catalog is None and loader is not None:
            loader[0].join()   # a click needs it right now: wait for the rest instead of reading it twice
            self._take_loaded_catalog(loader)
        if self._catalog is None:
            self._catalog = catalog.SteamCatalog(self._catalog_path())
            self._merge_catalog_into_free_cache()
        return self._catalog

    def _merge_catalog_into_free_cache(self) -> None:
        """Free Packages: every achievement count the catalog knows need not be asked again."""
        if self._catalog is not None and self.settings.catalog_cache:
            catalog.merge_into_free_cache(self._catalog.known_counts(), self._free_cache.achievements)

    def _maybe_start_catalog(self) -> None:
        """On: load the catalog and update it once a day (or finish an interrupted run)."""
        if not self.settings.catalog_cache or self._catalog_running or self._stop_holds("scans"):
            return
        if self._catalog is None:
            self._load_catalog_async(self._maybe_start_catalog)
            return
        cat = self._catalog
        refresh_after = cache_manager.catalog_refresh_after(
            cache_manager.rule_for(self.settings.cache_refresh, "steam_catalog"))
        if cat.is_due(refresh_after=refresh_after) and self.settings.has_web_api and str(self.settings.steam_id).strip().isdigit():
            self._start_catalog_update()

    def _on_catalog_toggle(self) -> None:
        on = bool(self.vars["catalog_cache"].get())
        if self.settings.catalog_cache != on:
            self.settings.catalog_cache = on
            self._save_settings(self.settings)
        if on:
            self._ensure_catalog()
            self._merge_catalog_into_free_cache()
            self._maybe_start_catalog()
            self._restart_profile_scan_soft()
        else:
            self._catalog_stop = True
        self._refresh_profile_status()

    def _restart_profile_scan_soft(self) -> None:
        """Take new catalog apps into the profile check without forgetting anything."""
        if self._profile_scan_running:
            self._profile_scan_again = True
        else:
            self._start_profile_scan()

    # -- v3.7.4: every cache in one place (steam_cache.db) ----------------------------------
    def _build_cache_group(self, inner: ttk.Frame) -> None:
        """v3.8.9: ONE place for everything about caches – folder, storage, Steam catalog,
        Steam-profile check, catalog statistics and the table of every cache. Rules and the
        rarely needed buttons sit folded under "Advanced"."""
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("cache_group"), padding=(10, 6))
        grp.columnconfigure(1, weight=1)
        self._settings_groups["cache_group"] = grp
        rows = iter(range(1000))

        def put(widget, pady=(0, 2), sticky="we") -> None:
            widget.grid(row=next(rows), column=0, columnspan=3, sticky=sticky, pady=pady)

        def hint(text: str, pady=(0, 4)) -> None:
            put(ttk.Label(grp, text=text, style="Muted.TLabel", wraplength=820, justify="left"), pady)

        def section(key: str) -> None:
            put(ttk.Label(grp, text=t(key), style="Section.TLabel"), (10, 2))

        hint(t("cache_intro"))
        # ① where and how
        section("cache_sec_where")
        cache_row = ttk.Frame(grp)
        ttk.Label(cache_row, text=t("cache_dir")).pack(side="left")
        self.vars["cache_dir"] = tk.StringVar(value=str(cfg.CACHE_DIR))
        ttk.Entry(cache_row, textvariable=self.vars["cache_dir"], width=44, state="readonly").pack(side="left", padx=(8, 0))
        ttk.Button(cache_row, text=t("fold_manage"), command=self._folders_show).pack(side="left", padx=(6, 0))
        ttk.Button(cache_row, text=t("storage_open"), command=lambda: self._fold_open("cache")).pack(side="left", padx=(6, 0))
        put(cache_row)
        hint(t("cache_dir_hint"))
        st_row = ttk.Frame(grp)
        ttk.Label(st_row, text=t("cache_storage")).pack(side="left")
        self.vars["cache_storage"] = tk.StringVar(value=s.cache_storage)
        for value in cache_manager.STORAGES:
            ttk.Radiobutton(st_row, text=t("cache_storage_" + value), value=value, variable=self.vars["cache_storage"],
                            command=self._on_cache_storage).pack(side="left", padx=(10, 0))
        put(st_row)
        hint(t("cache_storage_hint"))
        # ② the whole Steam catalog
        section("cache_sec_catalog")
        cat_row = ttk.Frame(grp)
        self.vars["catalog_cache"] = tk.BooleanVar(value=s.catalog_cache)
        ttk.Checkbutton(cat_row, text=t("catalog_cache"), variable=self.vars["catalog_cache"],
                        command=self._on_catalog_toggle).pack(side="left")
        self.btn_catalog_update = ttk.Button(cat_row, text=t("catalog_update_btn"),
                                             command=lambda: self.on_catalog_update(rebuild=False))
        self.btn_catalog_update.pack(side="left", padx=(12, 0))
        self.btn_catalog_rebuild = ttk.Button(cat_row, text=t("catalog_rebuild_btn"),
                                              command=lambda: self.on_catalog_update(rebuild=True))
        self.btn_catalog_rebuild.pack(side="left", padx=(8, 0))
        put(cat_row, (2, 2))
        self._catalog_status_var = tk.StringVar(value=self._catalog_status_text())
        put(ttk.Label(grp, textvariable=self._catalog_status_var, wraplength=820, justify="left"))
        hint(t("catalog_hint", folder=str(cfg.CACHE_DIR)))
        self._cmem_build(grp, put, hint)
        self.vars["catalog_prices"] = tk.BooleanVar(value=s.catalog_prices)
        put(ttk.Checkbutton(grp, text=t("catalog_prices"), variable=self.vars["catalog_prices"],
                            command=self._on_catalog_prices_toggle))
        hint(t("catalog_prices_hint"))
        self._pkgs_build(grp, put, hint)             # v4.6.2: and every package
        # ③ the Steam-profile check (one run: own library first, then the rest of the catalog)
        section("cache_sec_profile")
        scope_row = ttk.Frame(grp)
        ttk.Label(scope_row, text=t("profile_scope_label")).pack(side="left")
        self._profile_scope_labels = {k: t("profile_scope_" + k) for k in cfg.PROFILE_SCAN_SCOPES}
        self.vars["profile_scan_scope"] = tk.StringVar(
            value=self._profile_scope_labels.get(s.profile_scan_scope, self._profile_scope_labels["catalog"]))
        scope_box = ttk.Combobox(scope_row, values=list(self._profile_scope_labels.values()), width=52,
                                 state="readonly", textvariable=self.vars["profile_scan_scope"])
        scope_box.pack(side="left", padx=(8, 0))
        scope_box.bind("<<ComboboxSelected>>", lambda _e: self._on_profile_scan_option())
        put(scope_row, (2, 2))
        self._profile_status_var = tk.StringVar(value=self._profile_status_text())
        put(ttk.Label(grp, textvariable=self._profile_status_var, wraplength=820, justify="left"))
        self._profile_catalog_var = tk.StringVar(value=self._profile_catalog_status_text())
        put(ttk.Label(grp, textvariable=self._profile_catalog_var, wraplength=820, justify="left"))
        scan_row = ttk.Frame(grp)
        self.btn_profile_rescan = ttk.Button(scan_row, text=t("ach_scan_restart_btn"),
                                             command=self.on_restart_profile_scan)
        self.btn_profile_rescan.pack(side="left")
        put(scan_row, (2, 2))
        hint(t("profile_scan_explain"))
        hint(t("ach_scan_hint"))
        # ④ catalog statistics, right here instead of an extra window
        stats_btn = ttk.Button(grp, text=t("cache_sec_stats") + " ▸", style="Compact.TButton")
        put(stats_btn, (10, 2), "w")
        stats = ttk.Frame(grp)
        stats_tree = ttk.Treeview(stats, columns=("what", "count"), show="headings", height=18)
        stats_tree.heading("what", text=t("catalog_stats_col_what"))
        stats_tree.heading("count", text=t("catalog_stats_col_count"))
        stats_tree.column("what", width=430, anchor="w")
        stats_tree.column("count", width=170, anchor="e")
        stats_tree.pack(fill="x")
        ttk.Label(stats, text=t("catalog_stats_hint"), style="Muted.TLabel", wraplength=780,
                  justify="left").pack(fill="x", pady=(2, 2))
        stats_bar = ttk.Frame(stats)
        stats_bar.pack(fill="x")
        self._catalog_stats_tree = stats_tree

        def fill_stats() -> None:
            stats_tree.delete(*stats_tree.get_children())
            if not self.settings.catalog_cache:
                stats_tree.insert("", "end", values=(t("catalog_status_off"), ""))
                return
            for what, count in self.catalog_stats_rows():
                stats_tree.insert("", "end", values=(what, count))

        ttk.Button(stats_bar, text=t("catalog_stats_refresh"), command=fill_stats).pack(side="left")
        ttk.Button(stats_bar, text=t("ach_pot_btn"), command=self.on_ach_potential).pack(side="left", padx=(8, 0))
        stats_row = next(rows)

        def toggle_stats() -> None:
            if stats.winfo_ismapped():
                stats.grid_remove()
                stats_btn.configure(text=t("cache_sec_stats") + " ▸")
            else:
                stats.grid(row=stats_row, column=0, columnspan=3, sticky="we", pady=(0, 4))
                stats_btn.configure(text=t("cache_sec_stats") + " ▾")
                fill_stats()

        stats_btn.configure(command=toggle_stats)
        # ⑤ every cache in one table, with what the selected one is for
        section("cache_sec_table")
        cols = ("entries", "size", "changed", "rule")
        tree = ttk.Treeview(grp, columns=cols, show="tree headings", height=len(cache_manager.TABLE),
                            selectmode="browse")
        tree.heading("#0", text=t("cache_col_name"), anchor="w")
        tree.column("#0", width=210, stretch=False)
        for col, width in (("entries", 90), ("size", 80), ("changed", 90), ("rule", 260)):
            tree.heading(col, text=t("cache_col_" + col), anchor="w")
            tree.column(col, width=width, stretch=col == "rule", anchor="e" if col in ("entries", "size") else "w")
        for doc in cache_manager.TABLE:
            tree.insert("", "end", iid=doc, text=t("cache_name_" + doc))
        put(tree, (0, 4))
        tree.bind("<<TreeviewSelect>>", lambda _e: self._on_cache_select())
        self._cache_tree = tree
        self._cache_desc_var = tk.StringVar(value="")
        put(ttk.Label(grp, textvariable=self._cache_desc_var, style="Hint.TLabel", wraplength=820, justify="left"),
            (0, 4))
        self._cache_summary_var = tk.StringVar(value="")
        put(ttk.Label(grp, textvariable=self._cache_summary_var, wraplength=820, justify="left"))
        # Advanced (folded): refresh rules, single-cache buttons, page pause, SQLite details
        adv_btn = ttk.Button(grp, text=t("cache_advanced") + " ▸", style="Compact.TButton")
        put(adv_btn, (6, 2), "w")
        adv = ttk.Frame(grp)
        adv.columnconfigure(0, weight=1)
        rule_row = ttk.Frame(adv)
        ttk.Label(rule_row, text=t("cache_rule")).pack(side="left")
        self._cache_unit_labels = {u: t("cache_unit_" + u) for u in cache_manager.UNITS}
        self.vars["cache_rule_unit"] = tk.StringVar(value=self._cache_unit_labels[cache_manager.UNIT_AUTO])
        unit_box = ttk.Combobox(rule_row, values=list(self._cache_unit_labels.values()), width=28, state="readonly",
                                textvariable=self.vars["cache_rule_unit"])
        unit_box.pack(side="left", padx=(6, 6))
        unit_box.bind("<<ComboboxSelected>>", lambda _e: self._on_cache_rule_change())
        self._cache_unit_box = unit_box
        self.vars["cache_rule_every"] = tk.StringVar(value="1")
        spin = ttk.Spinbox(rule_row, from_=1, to=cache_manager.EVERY_MAX, increment=1, width=5,
                           textvariable=self.vars["cache_rule_every"], command=self._on_cache_rule_change)
        spin.pack(side="left")
        spin.bind("<Return>", lambda _e: self._on_cache_rule_change())
        spin.bind("<FocusOut>", lambda _e: self._on_cache_rule_change())
        self._cache_every_spin = spin
        rule_row.pack(anchor="w", pady=(0, 2))
        ttk.Label(adv, text=t("cache_rule_hint") + " " + t("cache_rule_profile_hint"), style="Muted.TLabel",
                  wraplength=780, justify="left").pack(anchor="w", pady=(0, 4))
        act_row = ttk.Frame(adv)
        for key, cmd in (("cache_refresh_btn", self.on_cache_refresh), ("cache_delete_btn", self.on_cache_delete),
                         ("cache_export_btn", self.on_cache_export)):
            self._cache_export_button = ttk.Button(act_row, text=t(key), command=cmd)       # the last one stays
            self._cache_export_button.pack(side="left", padx=(0, 8))
        act_row.pack(anchor="w", pady=(2, 2))
        all_row = ttk.Frame(adv)
        for key, cmd in (("cache_refresh_all_btn", self.on_cache_refresh_all),
                         ("cache_delete_all_btn", self.on_cache_delete_all),
                         ("cache_delete_catalog_btn", self.on_cache_delete_catalog),
                         ("cache_overview_reload_btn", self._refresh_cache_overview)):
            ttk.Button(all_row, text=t(key), command=cmd).pack(side="left", padx=(0, 8))
        all_row.pack(anchor="w", pady=(2, 6))
        self._cmem_build_advanced(adv)
        delay_row = ttk.Frame(adv)
        ttk.Label(delay_row, text=t("profile_delay_label")).pack(side="left")
        self.vars["profile_page_delay"] = tk.StringVar(value=self._num_text(s.profile_page_delay))
        delay_spin = ttk.Spinbox(delay_row, from_=cfg.PROFILE_PAGE_DELAY_MIN, to=cfg.PROFILE_PAGE_DELAY_MAX,
                                 increment=0.5, width=6, textvariable=self.vars["profile_page_delay"],
                                 command=self._on_profile_scan_option)
        delay_spin.pack(side="left", padx=(8, 0))
        delay_spin.bind("<Return>", lambda _e: self._on_profile_scan_option())
        delay_spin.bind("<FocusOut>", lambda _e: self._on_profile_scan_option())
        delay_row.pack(anchor="w", pady=(2, 2))
        ttk.Label(adv, text=t("profile_delay_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        ttk.Label(adv, text=t("cache_sqlite_hint", file=str(cache_store.db_path(cfg.CACHE_DIR))),
                  style="Muted.TLabel", wraplength=780, justify="left").pack(anchor="w", pady=(0, 2))
        adv_row = next(rows)

        def toggle_adv() -> None:
            if adv.winfo_ismapped():
                adv.grid_remove()
                adv_btn.configure(text=t("cache_advanced") + " ▸")
            else:
                adv.grid(row=adv_row, column=0, columnspan=3, sticky="we", pady=(2, 0))
                adv_btn.configure(text=t("cache_advanced") + " ▾")

        adv_btn.configure(command=toggle_adv)
        self._cache_adv_toggle = toggle_adv
        self._cache_stats_toggle = toggle_stats
        tree.selection_set("steam_catalog")
        self._cache_info_running = False
        self.root.after(self.CACHE_OVERVIEW_TICK_MS, self._cache_overview_tick)

    CACHE_OVERVIEW_TICK_MS = 2000   # v3.7.7: the cache table updates itself while it is on screen

    def _cache_overview_tick(self) -> None:
        tree = getattr(self, "_cache_tree", None)
        if tree is None or getattr(self, "_closing", False):
            return
        try:
            if tree.winfo_viewable():   # v3.9.9: "ismapped" is also true on a tab that is not open
                self._refresh_cache_overview(live=True)
        except tk.TclError:
            return
        except Exception as exc:  # noqa: BLE001
            dlog_warn("cache", f"live overview: {exc}")
        self.root.after(self.CACHE_OVERVIEW_TICK_MS, self._cache_overview_tick)

    def _selected_cache(self) -> str:
        tree = getattr(self, "_cache_tree", None)
        sel = tree.selection() if tree is not None else ()
        return sel[0] if sel else "steam_catalog"

    def _cache_rule_text(self, doc: str) -> str:
        rule = cache_manager.rule_for(self.settings.cache_refresh, doc)
        if rule.unit in (cache_manager.UNIT_AUTO, cache_manager.UNIT_NEVER):
            return self.t("cache_unit_" + rule.unit)
        span = cache_manager.interval_seconds(doc, rule) or 0
        text = self.t("cache_rule_every_text", n=self._num(rule.every), unit=self.t("cache_unit_" + rule.unit))
        if span > rule.every * cache_manager.UNIT_SECONDS[rule.unit]:   # below the cache's floor
            text += self.t("cache_rule_floor_suffix", dur=format_eta_duration(self.t, span))
        return text

    def _refresh_cache_overview(self, live: bool = False) -> None:
        tree = getattr(self, "_cache_tree", None)
        if tree is None:
            return
        if getattr(self, "_cache_info_running", False):
            return
        self._cache_info_running = True
        folder = cfg.CACHE_DIR

        def work() -> None:   # v3.9.9: counts every row of the file, far too slow for the window thread
            try:
                info, size = cache_store.info(folder), cache_store.file_size(folder)
                if self.store_pictures is not None and (row := self.store_pictures.overview()):
                    info[cache_manager.PICTURES] = row
            except Exception as exc:  # noqa: BLE001
                dlog_warn("cache", f"overview failed: {exc}")
                info, size = {}, 0
            self.events.put(("call", lambda: self._show_cache_overview(info, size, live)))

        threading.Thread(target=work, name="cache-overview", daemon=True).start()

    def _show_cache_overview(self, info: dict[str, dict], size: int, live: bool) -> None:
        self._cache_info_running = False
        tree = getattr(self, "_cache_tree", None)
        if tree is None:
            return
        busy = self._cache_busy()
        if info.get("free_cache"):   # v3.7.7: packages, not their achievement counts
            info["free_cache"]["rows"] = self._free_cache_package_count()
        for doc in cache_manager.TABLE:
            row = info.get(doc) or {}
            changed = cache_manager.age_text(float(row.get("updated_at") or 0.0))
            if busy.get(doc):
                changed = self.t("cache_running")
            try:
                tree.item(doc, values=(self._num(int(row.get("rows", 0))) if row else "–",
                                       cache_manager.describe_bytes(int(row.get("bytes", 0))) if row else "–",
                                       changed or "–", self._cache_rule_text(doc) if doc in cache_manager.CACHES
                                       else self.t("cache_unit_" + cache_manager.UNIT_AUTO)))
            except tk.TclError:
                return
        where = (self.t("cache_summary_memory") if cache_store.memory_only()
                 else self.t("cache_summary_file", size=cache_manager.describe_bytes(size),
                             file=str(cache_store.db_path(cfg.CACHE_DIR))))
        legacy = cache_store.legacy_json_files(cfg.CACHE_DIR, [d + ".json" for d in cache_manager.CACHES])
        if legacy:
            where += " " + self.t("cache_summary_legacy", n=len(legacy))
        where += " " + self.t("cache_summary_versions", **cache_store.versions())   # v3.7.6
        self._cache_summary_var.set(self.t("cache_summary", n=len(info), where=where))
        if not live or getattr(self, "_cache_rule_doc", None) != self._selected_cache():
            self._on_cache_select()   # v3.7.7: the live tick never overwrites what is being typed

    def _free_cache_package_count(self) -> int:
        seen: set[str] = set()
        for entry in list(self._free_cache.searches.values()):
            seen.update(it.key for it in list(entry.items))
        return len(seen)

    def _on_cache_select(self) -> None:
        if "cache_rule_unit" not in self.vars:
            return
        doc = self._selected_cache()
        dvar = getattr(self, "_cache_desc_var", None)
        if dvar is not None:   # v3.8.9: what the selected cache is for, when it fills, what a rule does
            dvar.set(self.t("cache_name_" + doc) + ": " + self.t("cache_desc_" + doc))
        self._cache_rule_doc = doc   # v3.7.7: an edit belongs to the cache shown, not to a newer selection
        rule = cache_manager.rule_for(self.settings.cache_refresh, doc)
        own_file = doc == cache_manager.PICTURES      # its rules stand in its own group, just below
        self._cache_unit_box.configure(state="disabled" if own_file else "readonly")
        self._cache_export_button.state(["disabled" if own_file else "!disabled"])
        self._cache_rule_loading = True
        try:
            self.vars["cache_rule_unit"].set(self._cache_unit_labels[rule.unit])
            self.vars["cache_rule_every"].set(str(rule.every))
            self._cache_every_spin.configure(state="normal" if rule.unit in cache_manager.UNIT_SECONDS else "disabled")
        finally:
            self._cache_rule_loading = False

    def _on_cache_rule_change(self) -> None:
        if getattr(self, "_cache_rule_loading", False):
            return
        doc = getattr(self, "_cache_rule_doc", None) or self._selected_cache()
        if doc not in cache_manager.CACHES:
            return
        label = self.vars["cache_rule_unit"].get()
        unit = next((u for u, lbl in self._cache_unit_labels.items() if lbl == label), cache_manager.UNIT_AUTO)
        try:
            every = int(float(str(self.vars["cache_rule_every"].get()).replace(",", ".")))
        except ValueError:
            every = 1
        rule = cache_manager.normalize_rule({"unit": unit, "every": every})
        rules = dict(self.settings.cache_refresh)
        rules[doc] = rule.to_json()
        rules = cache_manager.normalize_rules(rules)
        if rules != self.settings.cache_refresh:
            self.settings.cache_refresh = rules
            self._save_settings(self.settings)
            if rule.unit in cache_manager.UNIT_SECONDS:   # count from now, no refresh burst
                self._cache_mark_refreshed(doc)
            dlog_info("cache", f"rule {doc}: {rule.unit} {rule.every}")
            self._apply_cache_rules()
        self._refresh_cache_overview()

    def _apply_cache_rules(self) -> None:
        """Rules that act through the caches' own timers (profile answers' age)."""
        if self._profile_cache is not None:
            self._profile_cache.max_age = cache_manager.max_age_for(
                cache_manager.rule_for(self.settings.cache_refresh, "profile_features_cache"),
                "profile_features_cache")

    def _cache_busy(self) -> dict[str, bool]:
        return {"steam_catalog": bool(self._catalog_running),
                "profile_features_cache": bool(self._profile_scan_running),
                "free_cache": bool(self._free_scan_active or self.pipeline_active),
                "prices_cache": bool(getattr(self, "_catalog_prices_running", False)),
                "steam_packages": self.packages is not None and self.packages.running}

    def _cache_mark_refreshed(self, doc: str) -> None:
        try:
            cache_store.set_meta(cfg.CACHE_DIR, cache_manager.META_REFRESHED + doc, f"{time.time():.1f}")
        except OSError:
            pass

    def _cache_refreshed_at(self, doc: str) -> float:
        try:
            return float(cache_store.get_meta(cfg.CACHE_DIR, cache_manager.META_REFRESHED + doc, "0") or 0)
        except (OSError, ValueError):
            return 0.0

    def _cache_tick(self) -> None:
        """Every minute: refresh the caches whose rule is due (only complete, idle caches)."""
        try:
            rules = self.settings.cache_refresh
            if rules:
                refreshed = {}
                for doc in rules:
                    stamp = self._cache_refreshed_at(doc)
                    if stamp <= 0 and cache_manager.rule_for(rules, doc).unit in cache_manager.UNIT_SECONDS:
                        self._cache_mark_refreshed(doc)   # first look: count from now
                    refreshed[doc] = stamp
                complete = {"steam_catalog": self._catalog is not None and self._catalog.complete}
                for doc in cache_manager.due_caches(rules, refreshed, complete=complete, busy=self._cache_busy()):
                    dlog_info("cache", f"{doc}: refresh by rule")
                    self._refresh_cache(doc, manual=False)
            self._maybe_start_catalog_prices()
        except Exception as exc:  # noqa: BLE001
            dlog_warn("cache", f"timer: {exc}")
        self.root.after(cache_manager.TICK_SECONDS * 1000, self._cache_tick)

    def _refresh_cache(self, doc: str, manual: bool = True) -> bool:
        """Refresh one cache the way that fits it (see cache_manager.ACTION). True when started."""
        action = cache_manager.ACTION.get(doc)
        self._cache_mark_refreshed(doc)
        if action == cache_manager.ACTION_CATALOG:
            if manual:
                self.on_catalog_update(rebuild=False)
                return True
            if self.settings.catalog_cache and self.settings.has_web_api and str(self.settings.steam_id).strip().isdigit():
                self._load_catalog_async(self._start_catalog_update)
                return True
            return False
        if action == cache_manager.ACTION_PROFILE:
            if self._profile_cache is None:
                self._profile_cache = profile_features.ProfileFeaturesCache(
                    cfg.CACHE_DIR / "profile_features_cache.json")
            if manual:
                self._profile_cache.expire_all()
                self._profile_cache.save()
            self._restart_profile_scan_soft()
            return True
        if action == cache_manager.ACTION_FREE:
            if self._free_scan_active or self.pipeline_active:
                return False
            # v3.7.7: keep the list, walk the Store again and add what is new
            rewalk_free_searches(self._free_cache)
            self._start_free_scan(force_refresh=False)
            return True
        if action == cache_manager.ACTION_LUDUSAVI:
            if not manual and not self.settings.savegame_ludusavi:
                return False
            return self._ludusavi_update(force=False, notify=None)
        if action == cache_manager.ACTION_LIBRARY:
            self._load_library(lambda games: None, force=True, silent=not manual)
            return True
        if action == cache_manager.ACTION_WISHLIST:
            self._run_wishlist_check(manual=manual)
            return True
        if action == cache_manager.ACTION_PICTURES:
            if self.store_pictures is None:
                return False
            threading.Thread(target=self.store_pictures.look_again, name="pictures-refresh", daemon=True).start()
            return True
        if action == cache_manager.ACTION_PACKAGES:
            return self._pkgs_refresh(manual)
        # caches that fill themselves on demand: keep them, mark every entry old (v3.7.7) –
        # the next use asks Steam again; only "Delete" empties a cache
        self._forget_cache_objects(doc)
        cache_store.expire(cfg.CACHE_DIR / f"{doc}.json")
        return True

    def _forget_cache_objects(self, doc: str) -> None:
        if doc == "appdetails_cache":
            self._appdetails_cache = None
            self._store_userdata = None
        elif doc == "free_cache":
            self._free_cache = FreePackageCache()
        elif doc == "profile_features_cache":
            self._profile_scan_gen += 1
            if self._profile_cache is not None:
                self._profile_cache.detach()
            self._profile_cache = None
            self._profile_statuses = {}
            self._profile_scan = None
        elif doc == "steam_catalog":
            self._catalog_gen += 1
            self._catalog_stop = True
            self._catalog_loader = None
            if self._catalog is not None:
                self._catalog.detach()
            self._catalog = None
        elif doc == "prices_cache":
            self._catalog_prices_stop = True
        elif doc == "ludusavi_manifest":
            self._ludusavi = None
        elif doc == "store_bundles":
            bundles.forget()
        elif doc == "steam_packages":
            if self.packages is not None:
                self.packages.forget()
        elif doc == "ach_extras_cache":
            self.ach_rates.forget()

    def on_cache_refresh(self) -> None:
        doc = self._selected_cache()
        if self._refresh_cache(doc, manual=True):
            self._append(self.t("cache_refreshed", name=self.t("cache_name_" + doc)), component="cache")
        self.root.after(1500, self._refresh_cache_overview)

    def on_cache_refresh_all(self) -> None:
        if not messagebox.askyesno(self.t("cache_group"), self.t("cache_refresh_all_confirm"), parent=self.root):
            return
        started = [doc for doc in cache_manager.TABLE if self._refresh_cache(doc, manual=True)]
        self._append(self.t("cache_refreshed_all", n=len(started)), component="cache")
        self.root.after(1500, self._refresh_cache_overview)

    def on_cache_delete(self) -> None:
        doc = self._selected_cache()
        if doc == cache_manager.PICTURES:       # a file of its own that asks with its size
            self._spic_delete()
            return
        if doc == cache_manager.PACKAGES:
            self._pkgs_delete()
            return
        name = self.t("cache_name_" + doc)
        if not messagebox.askyesno(self.t("cache_group"), self.t("cache_delete_confirm", name=name), parent=self.root):
            return
        self._forget_cache_objects(doc)
        removed = cache_store.delete(cfg.CACHE_DIR / f"{doc}.json")
        cache_store.vacuum(cfg.CACHE_DIR)
        dlog_info("cache", f"{doc} deleted by user ({removed})")
        self._append(self.t("cache_deleted", name=name), component="cache")
        self._refresh_profile_status()
        self._refresh_cache_overview()

    def on_cache_delete_catalog(self) -> None:
        if not messagebox.askyesno(self.t("cache_group"), self.t("cache_delete_catalog_confirm"), parent=self.root):
            return
        self._forget_cache_objects("steam_catalog")
        cache_store.delete(self._catalog_path())
        cache_store.vacuum(cfg.CACHE_DIR)
        dlog_info("cache", "catalog deleted by user")
        self._append(self.t("cache_deleted", name=self.t("cache_name_steam_catalog")), component="cache")
        self._refresh_profile_status()
        self._refresh_cache_overview()

    def on_cache_delete_all(self) -> None:
        if not messagebox.askyesno(self.t("cache_group"), self.t("cache_delete_all_confirm"), parent=self.root):
            return
        for doc in cache_manager.CACHES:
            self._forget_cache_objects(doc)
        for doc in cache_manager.CACHES:   # left-over JSON files too
            cache_store.delete(cfg.CACHE_DIR / f"{doc}.json")
        n = cache_store.delete_all(cfg.CACHE_DIR)
        dlog_info("cache", f"all caches deleted by user ({n})")
        self._append(self.t("cache_deleted_all", n=n), component="cache")
        self._refresh_profile_status()
        self._refresh_cache_overview()

    def on_cache_export(self) -> None:
        doc = self._selected_cache()
        if doc not in cache_manager.CACHES:
            return
        self._save_pending_caches()
        target = filedialog.asksaveasfilename(parent=self.root, title=self.t("cache_export_btn"),
                                              initialdir=str(cfg.CACHE_DIR), initialfile=f"{doc}.json",
                                              defaultextension=".json", filetypes=[("JSON", "*.json")])
        if not target:
            return
        try:
            ok = cache_store.export_json(cfg.CACHE_DIR / f"{doc}.json", Path(target))
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror(self.t("cache_group"), str(exc), parent=self.root)
            return
        msg = self.t("cache_exported", file=target) if ok else self.t("cache_export_empty")
        self._append(msg, component="cache")
        messagebox.showinfo(self.t("cache_group"), msg, parent=self.root)

    def _save_pending_caches(self) -> None:
        """Write what the open cache objects still hold, so the export/overview is current."""
        for obj in (self._catalog, self._profile_cache):
            if obj is not None:
                try:
                    obj.save()
                except Exception:  # noqa: BLE001
                    pass
        try:
            save_free_cache(self._free_cache, cfg.FREE_CACHE_FILE)
        except OSError:
            pass

    def _on_cache_storage(self) -> None:
        value = cache_manager.normalize_storage(self.vars["cache_storage"].get())
        if value == self.settings.cache_storage:
            return
        memory = value == cache_manager.STORAGE_MEMORY
        delete_file = False
        if memory:
            answer = messagebox.askyesnocancel(self.t("cache_group"), self.t("cache_storage_to_memory_confirm"),
                                               parent=self.root)
            if answer is None:
                self.vars["cache_storage"].set(self.settings.cache_storage)
                return
            delete_file = bool(answer)
        self._save_pending_caches()
        try:
            cache_store.switch_storage(cfg.CACHE_DIR, memory, delete_file=delete_file)
        except OSError as exc:
            messagebox.showerror(self.t("cache_group"), str(exc), parent=self.root)
            self.vars["cache_storage"].set(self.settings.cache_storage)
            return
        self.settings.cache_storage = value
        self._save_settings(self.settings)
        dlog_info("cache", f"storage -> {value} (file deleted: {delete_file})")
        self._append(self.t("cache_storage_changed_" + value), component="cache")
        self._refresh_cache_overview()

    # -- v3.7.4: prices for the whole catalog (optional) ------------------------------------
    def _on_catalog_prices_toggle(self) -> None:
        on = bool(self.vars["catalog_prices"].get())
        if on != self.settings.catalog_prices:
            self.settings.catalog_prices = on
            self._save_settings(self.settings)
        if on:
            self._maybe_start_catalog_prices()
        else:
            self._catalog_prices_stop = True

    def _maybe_start_catalog_prices(self) -> None:
        """Fill prices_cache.json for every paid app of the catalog, slowly, once a day at most."""
        if (not self.settings.catalog_prices or getattr(self, "_catalog_prices_running", False)
                or self._catalog is None or not self._catalog.complete or self._catalog_running
                or self._stop_holds("scans")):
            return
        last = self._cache_refreshed_at("catalog_prices")
        if last and time.time() - last < price_target.CACHE_MAX_AGE:
            return
        cat = self._catalog
        s = self.settings
        source = price_target.SOURCE_LOWEST if s.itad_key.strip() else price_target.SOURCE_REGULAR
        country, key, folder = s.price_country or "DE", s.itad_key, cfg.CACHE_DIR
        self._catalog_prices_running = True
        self._catalog_prices_stop = False

        def work() -> None:
            done, todo = 0, None
            try:
                have = price_target.load_cache(folder / price_target.CACHE_FILE_NAME)
                fresh = {a for a, p in have.items() if time.time() - p.fetched < price_target.CACHE_MAX_AGE
                         and (p.lowest is not None or not key.strip())}
                todo = [a for a in cache_manager.catalog_price_apps(dict(cat.core), have) if a not in fresh]
                dlog_info("cache", f"catalog prices: {len(todo)} apps ({source})")
                for start in range(0, len(todo), cache_manager.CATALOG_PRICE_CHUNK):
                    if self._catalog_prices_stop or not self.settings.catalog_prices:
                        break
                    chunk = todo[start:start + cache_manager.CATALOG_PRICE_CHUNK]
                    price_target.refresh_prices(chunk, folder, source=source, country=country, itad_key=key,
                                                log=lambda m: dlog_debug("cache", m))
                    done += len(chunk)
                    time.sleep(cache_manager.CATALOG_PRICE_PAUSE_SECONDS)
            except Exception as exc:  # noqa: BLE001
                dlog_warn("cache", f"catalog prices: {exc}")
            finally:
                def finish() -> None:
                    self._catalog_prices_running = False
                    if todo is not None and done >= len(todo):
                        self._cache_mark_refreshed("catalog_prices")
                    dlog_info("cache", f"catalog prices: {done} of {len(todo or [])} apps")
                    self._refresh_cache_overview()
                self.events.put(("call", finish))

        threading.Thread(target=work, daemon=True).start()

    def on_catalog_update(self, rebuild: bool = False) -> None:
        """"Update" = only new/changed apps · "Rebuild" = delete catalog + profile cache, start from zero."""
        if not (self.settings.has_web_api and str(self.settings.steam_id).strip().isdigit()):
            messagebox.showinfo(self.t("catalog_title"), self.t("catalog_need_key"))
            return
        if rebuild:
            if not messagebox.askyesno(self.t("catalog_rebuild_title"), self.t("catalog_rebuild_confirm")):
                return
            self._catalog_gen += 1
            self._catalog_loader = None
            if self._catalog is not None:
                self._catalog.detach()
            self._catalog = None
            removed = profile_features.delete_cache(self._catalog_path())
            self._profile_scan_gen += 1
            if self._profile_cache is not None:
                self._profile_cache.detach()
            self._profile_cache = None
            removed += profile_features.delete_cache(cfg.CACHE_DIR / "profile_features_cache.json")
            self._profile_statuses = {}
            self._profile_scan = None
            dlog_info("catalog", f"catalog + profile cache deleted by user ({removed} file(s))")
            self._append(self.t("catalog_rebuild_log"), component="catalog")
        if not self.settings.catalog_cache:
            self.settings.catalog_cache = True
            if "catalog_cache" in self.vars:
                self.vars["catalog_cache"].set(True)
            self._save_settings(self.settings)
        self._ensure_catalog()
        self._start_catalog_update()
        if rebuild and not self._profile_scan_running:
            self._start_profile_scan()
        self._refresh_profile_status()

    def _start_catalog_update(self) -> None:
        if self._catalog_running:
            return  # a rebuild while one runs: its done() starts the next one (new generation)
        cat = self._ensure_catalog()
        gen = self._catalog_gen
        key, sid = self.settings.api_key, str(self.settings.steam_id)
        self._catalog_running = True
        self._catalog_stop = False
        last = [0.0]
        phase = [catalog.PHASE_IDLE]

        def on_progress(prog: catalog.CatalogProgress) -> None:
            if phase[0] == catalog.PHASE_COUNTS and prog.phase != catalog.PHASE_COUNTS:
                # v3.7.1: the counts are in – the Steam-profile check takes the whole catalog
                # now, not only after the (long) store-details phase
                def counted() -> None:
                    if gen == self._catalog_gen and self.settings.catalog_cache:
                        self._restart_profile_scan_soft()
                self.events.put(("call", counted))
            phase[0] = prog.phase
            now = time.monotonic()
            if prog.running and now - last[0] < 2.0:
                return
            last[0] = now
            snap = catalog.CatalogProgress(**vars(prog))

            def apply() -> None:
                if gen == self._catalog_gen:
                    self._catalog_prog = snap
                    self._refresh_profile_status()

            self.events.put(("call", apply))

        def work() -> None:
            try:
                self.events.put(("call", lambda: self._append(self.t("catalog_start"), component="catalog")))
                prog = catalog.update(cat, key, sid, on_progress=on_progress,
                                      should_stop=lambda: self._catalog_stop or gen != self._catalog_gen)
            except Exception as exc:  # never let the catalog break the app
                dlog_error("catalog", f"catalog update failed: {exc}", exc_info=exc)
                prog = catalog.CatalogProgress(phase=catalog.PHASE_DONE, error=catalog.ERR_NETWORK)

            def done() -> None:
                self._catalog_running = False
                if gen != self._catalog_gen:
                    self._start_catalog_update()   # "rebuild" was pressed while this one ran
                    return
                self._catalog_prog = prog
                if prog.error == catalog.ERR_NO_KEY:
                    self._append(self.t("catalog_need_key"), component="catalog")
                elif prog.error:
                    self._append(self.t("catalog_failed"), component="catalog")
                else:
                    self._append(self.t("catalog_done", apps=self._num(prog.apps),
                                        ach=self._num(prog.with_achievements),
                                        new=self._num(prog.new_or_changed)), component="catalog")
                self._merge_catalog_into_free_cache()
                self._fl_catalog_done()
                if self.settings.catalog_cache:
                    self._restart_profile_scan_soft()
                self._refresh_profile_status()
                self._cmem_apply()      # the choice changed during the update

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def catalog_stats_rows(self) -> list[tuple[str, str]]:
        """v3.6.3: the rows of the catalog statistics window (also used by tests)."""
        t, n = self.t, self._num
        cat = self._ensure_catalog()
        owned = own_appids(self.games or [])
        st = catalog.stats(cat, owned)
        dec = "," if decimal_comma(self.t.language) else "."
        def pct(part: int, whole: int) -> str:
            if not whole:
                return n(part)
            return f"{n(part)} ({f'{part * 100 / whole:.1f}'.replace('.', dec)} %)"
        rows = [(t("catalog_stats_apps"), n(st.apps)),
                (t("catalog_stats_details"), pct(st.with_details, st.apps))]
        for kind, count in st.by_kind.items():
            label = t("catalog_kind_" + kind) if ("catalog_kind_" + kind) in TEXTS["en"] else kind
            rows.append(("   " + label, pct(count, st.apps)))
        rows += [
            (t("catalog_stats_free_now"), n(st.free_now)),
            (t("catalog_stats_f2p"), n(st.free_to_play)),
            (t("catalog_stats_giveaways"), n(st.giveaways)),
            (t("catalog_stats_discounted"), n(st.discounted)),
            (t("catalog_stats_with_ach"), pct(st.with_achievements, st.apps)),
            (t("catalog_stats_ach_total"), n(st.achievements_total)),
            (t("catalog_stats_cards"), pct(st.with_cards, st.apps)),
            (t("catalog_stats_owned"), pct(st.owned, st.apps)),
            (t("catalog_stats_owned_ach"), pct(st.owned_with_achievements, st.with_achievements)),
        ]
        if self.settings.ach_count_steam:
            summ = profile_features.summarize(cat.profile_candidates(), self._profile_statuses)
            rows += [(t("catalog_stats_profile_checked"), pct(summ.checked, summ.checked + summ.open)),
                     (t("catalog_stats_profile_limited"), n(summ.limited))]
        stamp = time.strftime("%Y-%m-%d %H:%M", time.localtime(st.synced_at)) if st.synced_at else "–"
        rows.append((t("catalog_stats_synced"), stamp))
        return rows

    def achievement_potential(self, rows=None, *, load_catalog: bool = False):
        """v3.6.3: achievements with every free package redeemed (library + Free Packages + catalog)."""
        if rows is None:
            rows = build_achievement_view(self.games or [], self.settings, self.ach_done, None,
                                          self.session_unlocked, False, self.session_ach_totals,
                                          random_seed=self._ach_random_seed).rows
        owned: dict[int, tuple[int, Optional[int]]] = {a: (0, None) for a in own_appids(self.games or [])}
        for r in rows:
            if r.kind != KIND_FAMILY:
                owned[r.appid] = (r.unlocked or 0, r.total_achievements)
        if self._catalog is None and load_catalog and self.settings.catalog_cache:
            self._ensure_catalog()
        return achievement_potential(owned, self._free_apps())

    def _free_apps(self) -> list[tuple[int, str, Optional[int]]]:
        """Everything that is free right now, with its achievements (``None`` = not known yet)."""
        known = self._free_cache.achievements
        free: list[tuple[int, str, Optional[int]]] = []
        for entry in list(self._free_cache.searches.values()):
            for it in entry.items:
                if it.appid:
                    ach = it.achievements if it.achievements is not None else known.get(it.appid)
                    free.append((it.appid, it.name, ach))
        cat = self._catalog
        if cat is not None and cat.apps:
            for appid, _pkg, name in catalog.free_candidates(cat, set(catalog.FREE_KINDS.values())):
                e = cat.core[appid]
                ach = e.achievements if e.achievements is not None else (0 if e.store_ach is False else None)
                free.append((appid, name, ach))
        return free

    def _cached_achievement_potential(self, rows):
        """The overview line refreshes every second – work the sum out at most every 30 seconds."""
        now = time.monotonic()
        hit = getattr(self, "_ach_pot_cache", None)
        if hit is not None and now - hit[0] < 30 and hit[1] == len(rows):
            return hit[2]
        if hit is not None and self._catalog is not None:
            # v3.9.9: with the whole catalog this takes a moment: show the last sum until the new one is there
            if not getattr(self, "_ach_pot_running", False):
                self._ach_pot_running = True

                def work() -> None:
                    try:
                        pot = self.achievement_potential(rows)
                    except Exception as exc:  # noqa: BLE001 - e.g. a list that changed meanwhile: next time
                        dlog_debug("ui", f"achievement potential: {exc}")
                        pot = hit[2]
                    self._ach_pot_cache = (time.monotonic(), len(rows), pot)
                    self._ach_pot_running = False

                threading.Thread(target=work, name="ach-potential", daemon=True).start()
            return hit[2]
        pot = self.achievement_potential(rows)
        self._ach_pot_cache = (now, len(rows), pot)
        return pot

    def ach_potential_rows(self) -> list[tuple[str, str]]:
        """v3.6.3: rows of the achievement potential window (also used by tests)."""
        t, n = self.t, self._num
        pot = self.achievement_potential(load_catalog=True)
        self._ach_pot_cache = None
        dec = "," if decimal_comma(self.t.language) else "."
        share = f"{pot.fraction * 100:.1f}".replace(".", dec)
        rows = [(t("ach_pot_owned"), f"{n(pot.owned_unlocked)} / {n(pot.owned_total)}"),
                (t("ach_pot_owned_games"), n(pot.owned_games)),
                (t("ach_pot_free_apps"), n(pot.free_apps)),
                (t("ach_pot_free_with_ach"), n(pot.free_with_ach)),
                (t("ach_pot_free_ach"), "+" + n(pot.free_achievements))]
        if pot.free_unknown:
            rows.append((t("ach_pot_free_unknown"), n(pot.free_unknown)))
        rows += [(t("ach_pot_total"), n(pot.total)),
                 (t("ach_pot_open"), n(pot.open)),
                 (t("ach_pot_share"), f"{share} %")]
        return rows

    def on_ach_potential(self) -> None:
        """v3.6.3: window – how many achievements are possible with every free package redeemed."""
        win = tk.Toplevel(self.root)
        win.title(self.t("ach_pot_title"))
        win.transient(self.root)
        tree = ttk.Treeview(win, columns=("what", "count"), show="headings", height=10)
        tree.heading("what", text=self.t("catalog_stats_col_what"))
        tree.heading("count", text=self.t("catalog_stats_col_count"))
        tree.column("what", width=430, anchor="w")
        tree.column("count", width=170, anchor="e")
        tree.pack(fill="x", padx=10, pady=(10, 4))
        ttk.Label(win, text=self.t("ach_pot_top"), style="Muted.TLabel").pack(fill="x", padx=10)
        top = ttk.Treeview(win, columns=("name", "ach"), show="headings", height=12)
        top.heading("name", text=self.t("ach_pot_col_game"))
        top.heading("ach", text=self.t("ach_pot_col_ach"))
        top.column("name", width=430, anchor="w")
        top.column("ach", width=170, anchor="e")
        top.pack(fill="both", expand=True, padx=10, pady=(0, 4))
        ttk.Label(win, text=self.t("ach_pot_hint"), style="Muted.TLabel", wraplength=560,
                  justify="left").pack(fill="x", padx=10, pady=(0, 4))
        bar = ttk.Frame(win)
        bar.pack(fill="x", padx=10, pady=(0, 10))

        def fill() -> None:
            tree.delete(*tree.get_children())
            for what, count in self.ach_potential_rows():
                tree.insert("", "end", values=(what, count))
            top.delete(*top.get_children())
            for ach, _appid, name in self.achievement_potential().top:
                top.insert("", "end", values=(name, self._num(ach)))

        ttk.Button(bar, text=self.t("catalog_stats_refresh"), command=fill).pack(side="left")
        ttk.Button(bar, text=self.t("coll_close"), command=win.destroy).pack(side="right")
        fill()

    def on_catalog_stats(self) -> None:
        """v3.6.3: a window with what the whole-Steam catalog knows."""
        win = tk.Toplevel(self.root)
        win.title(self.t("catalog_stats_title"))
        win.transient(self.root)
        tree = ttk.Treeview(win, columns=("what", "count"), show="headings", height=24)
        tree.heading("what", text=self.t("catalog_stats_col_what"))
        tree.heading("count", text=self.t("catalog_stats_col_count"))
        tree.column("what", width=430, anchor="w")
        tree.column("count", width=170, anchor="e")
        tree.pack(fill="both", expand=True, padx=10, pady=(10, 4))
        ttk.Label(win, text=self.t("catalog_stats_hint"), style="Muted.TLabel", wraplength=560,
                  justify="left").pack(fill="x", padx=10, pady=(0, 4))
        bar = ttk.Frame(win)
        bar.pack(fill="x", padx=10, pady=(0, 10))

        def fill() -> None:
            tree.delete(*tree.get_children())
            for what, count in self.catalog_stats_rows():
                tree.insert("", "end", values=(what, count))

        ttk.Button(bar, text=self.t("catalog_stats_refresh"), command=fill).pack(side="left")
        ttk.Button(bar, text=self.t("coll_close"), command=win.destroy).pack(side="right")
        fill()

    def _catalog_status_text(self) -> str:
        t = self.t
        if not self.settings.catalog_cache:
            return t("catalog_status_off")
        if not (self.settings.has_web_api and str(self.settings.steam_id).strip().isdigit()):
            return t("catalog_need_key")
        prog = self._catalog_prog
        if self._catalog_running and prog is not None and prog.phase == catalog.PHASE_LIST:
            return t("catalog_status_list", n=self._num(prog.done))
        if self._catalog_running and prog is not None and prog.phase == catalog.PHASE_DETAILS:
            minutes = max(1, round(catalog.list_seconds_left(prog) / 60))
            return t("catalog_status_details", done=self._num(prog.done), total=self._num(prog.total),
                     minutes=self._num(minutes))
        if self._catalog_running and prog is not None and prog.phase == catalog.PHASE_COUNTS:
            minutes = max(1, round(catalog.list_seconds_left(prog) / 60))
            return t("catalog_status_counts", done=self._num(prog.done), total=self._num(prog.total),
                     minutes=self._num(minutes))
        cat = self._catalog
        if cat is None or not cat.apps:
            return t("catalog_status_empty")
        # v3.8.9: only the catalog itself here – the profile check has its own two lines (③)
        return t("catalog_status_ready_short", apps=self._num(len(cat.apps)),
                 ach=self._num(len(cat.profile_candidates())))

    def on_restart_profile_scan(self) -> None:
        """v3.5.6: forget every answer (profile_features_cache.json) and check all games again."""
        if not messagebox.askyesno(self.t("ach_scan_restart_title"), self.t("ach_scan_restart_confirm")):
            return
        self._profile_scan_gen += 1          # a scan still running stops and its answers are dropped
        if self._profile_cache is not None:
            self._profile_cache.detach()     # …and it may not write the old file back
        self._profile_cache = None
        removed = profile_features.delete_cache(cfg.CACHE_DIR / "profile_features_cache.json")
        self._profile_statuses = {}
        self._profile_scan = None
        dlog_info("profile", f"profile cache deleted by user ({removed} file(s))")
        self._stop_by_hand("scans")
        self._append(self.t("ach_scan_restart_log"), component="profile")
        if not self._profile_scan_running:
            self._start_profile_scan()       # else the old scan's done() starts the new one
        self._refresh_profile_status()
        if self.view_mode == "achievements":
            self._render()

    def _explain_ach_counts(self) -> None:
        messagebox.showinfo(self.t("ach_count_explain_title"), self.t("ach_count_explain"))

    def _load_achievement_progress(self, games: list[Game], gen: int, silent: bool = False,
                                   then_list: Optional[list] = None) -> None:
        """Fetch real (unlocked, total) achievement counts in the background for the overview."""
        appids = [g.appid for g in games if g.has_stats]
        if not appids:
            self.ach_loading = False
            for cb in (then_list or []):
                cb(games)
            self._flush_ach_waiters()
            return
        self.ach_loading = True
        settings = self.settings
        api_key, steam_id, steam_path = settings.api_key, settings.steam_id, settings.steam_path

        def work():
            progress = fetch_achievement_progress(api_key, steam_id, appids, steam_path=steam_path, log=self.log)
            if progress:
                kept.save_library(settings, apply_achievement_progress(games, progress))

            def apply():
                if gen != self._library_gen or self.games is None:
                    return
                self.ach_loading = False
                if progress:
                    self.games = apply_achievement_progress(self.games, progress, keep=True)
                    if not silent:
                        done_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u >= tot)
                        open_cnt = sum(1 for u, tot in progress.values() if tot > 0 and u < tot)
                        self._append(self.t("ach_progress_loaded", done=done_cnt, open=open_cnt,
                                            total=done_cnt + open_cnt))
                    self._feed_active_schedulers(self.games)
                    self._start_profile_scan()
                self._render()
                for cb in (then_list or []):
                    cb(self.games)
                self._flush_ach_waiters()

            self.events.put(("call", apply))

        threading.Thread(target=work, daemon=True).start()

    # -- buttons -------------------------------------------------------------
    def on_save(self) -> None:
        if self._read_form() is not None:
            self.status.set(self.t("save"))
            self._refresh_price_targets(self.games)
            self._start_profile_scan()
            if self.settings.auto_refresh_minutes > 0 and (self.playtime_scheduler is not None or self.ach_scheduler is not None):
                self._next_auto_refresh_at = time.monotonic() + self.settings.auto_refresh_minutes * 60.0
            if self.playtime_scheduler is None and self.ach_scheduler is None and not self.pipeline_active:
                self.games, self.kept = None, kept.Library()  # account, extra AppIDs or Steam folder may have changed
                self._load_library(lambda games: None, force=True)

    def on_reload(self) -> None:
        if self._read_form() is None:
            return
        self._load_library(
            lambda _games: None,
            force=True,
            include_achievements=(self.view_mode == "achievements" or self.ach_scheduler is not None),
        )

    def on_show(self) -> None:
        if self._read_form() is None:
            return
        if self.view_mode == "achievements":
            # No extra window any more: the "Open" tab of the table is the list.
            self._load_library(lambda _games: self._set_ach_status_tab(ACH_TAB_OPEN))
        else:
            self._load_library(self._show_list)

    def _set_ach_status_tab(self, tab: str) -> None:
        """Achievements status tab: show All, Open, Done, Checked (protected) or Skipped titles."""
        self._ach_status_tab = tab if tab in ACH_TABS else ACH_TAB_ALL
        dlog_debug("ui", f"Achievements tab -> {self._ach_status_tab}")
        self._render()
        try:
            self.lib_vtable.scroll_to(0)
        except Exception:
            pass

    def _set_pt_status_tab(self, tab: str) -> None:
        """Playtime status tab: show All, Open, Done or Skipped titles."""
        self._pt_status_tab = tab if tab in PT_TABS else ACH_TAB_ALL
        dlog_debug("ui", f"Playtime tab -> {self._pt_status_tab}")
        self._render()
        self.lib_vtable.scroll_to(0)

    def _label_tabs(self, buttons: dict[str, ttk.Button], chosen: str, counts: dict[str, int]) -> None:
        for tab, btn in buttons.items():
            label = self.t(f"ach_tab_{tab}", n=f"{counts.get(tab, 0):,}")
            btn.configure(text=f"● {label}" if tab == chosen else label,
                          style="CompactAccent.TButton" if tab == chosen else "Compact.TButton")

    def _update_pt_tab_buttons(self, counts: dict[str, int]) -> None:
        self._label_tabs(getattr(self, "_pt_tab_buttons", {}), self._pt_status_tab, counts)

    def _update_ach_tab_buttons(self, counts: dict[str, int]) -> None:
        buttons = getattr(self, "_ach_tab_buttons", None)
        if not buttons:
            return
        self._label_tabs(buttons, self._ach_status_tab, counts)
        retry_btn = getattr(self, "btn_ach_retry_protected", None)
        if retry_btn is not None:
            self._ach_checked_count = counts.get("checked", 0)
            show = self._ach_status_tab == ACH_TAB_CHECKED
            if show and not retry_btn.winfo_manager():
                retry_btn.pack(side="left", padx=(10, 0), before=self.ach_order_label)
            elif not show and retry_btn.winfo_manager():
                retry_btn.pack_forget()
            retry_btn.configure(state="normal" if self._ach_checked_count else "disabled")

    def _protected_appids_now(self) -> list[int]:
        """AppIDs currently in the "Checked" tab (protected, or without a licence)."""
        if not self.games:
            return []
        snap = self.ach_snapshot if self.ach_scheduler is not None else None
        view = build_achievement_view(self.games, self.settings, self.ach_done, snap,
                                      self.session_unlocked, snap is not None, self.session_ach_totals,
                                      random_seed=self._ach_random_seed)
        return checked_appids(view.rows)

    def _open_ach_retry_menu(self) -> None:
        """Menu under the retry button: all protected titles, with their count."""
        n = len(self._protected_appids_now())
        menu = tk.Menu(self.root, tearoff=0, bg=CARD, fg=TEXT,
                       activebackground="#2e5c8a", activeforeground="#ffffff", relief="flat", bd=1)
        menu.add_command(label=self.t("ach_retry_menu_all", n=f"{n:,}"), command=self.on_ach_retry_protected,
                         state="normal" if n else "disabled")
        menu.add_separator()
        menu.add_command(label=self.t("ach_retry_menu_hint"), state="disabled")
        btn = self.btn_ach_retry_protected
        try:
            menu.tk_popup(btn.winfo_rootx(), btn.winfo_rooty() + btn.winfo_height())
        finally:
            menu.grab_release()

    def on_ach_retry_protected(self, only: Optional[Iterable[int]] = None) -> None:
        """Send "Checked" titles back to Open so the next Achievements run re-checks them.

        ``only`` limits it to the given AppIDs (right-click on one title); otherwise all of them.
        """
        if not self.games:
            return
        appids = self._protected_appids_now()
        if only is not None:
            wanted_ids = set(only)
            appids = [a for a in appids if a in wanted_ids]
        if not appids:
            messagebox.showinfo(self.t("title"), self.t("ach_retry_protected_none"))
            return
        if only is None and not messagebox.askyesno(
                self.t("title"), self.t("ach_retry_protected_confirm", n=f"{len(appids):,}")):
            return
        self._ach_protected_retry = frozenset(self._ach_protected_retry | set(appids))
        licence.retry(appids)
        for aid in appids:
            self.ach_done.discard(aid)
        self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
        self.games = self.games  # re-apply: these titles count no protected achievements any more
        dlog_info("ui", f"Retry protected achievements: {len(appids)} titles back to Open")
        if self.ach_scheduler is not None and not self._pipeline_owns_ach:
            wanted = set(appids)
            games = [g for g in self.games if g.appid in wanted]
            self.ach_scheduler.enqueue_games(games, sort_order=self.settings.achievements_order,
                                             random_seed=self._ach_random_seed, force_requeue=True)
            self._ach_was_standby = False
            self.ach_snapshot = self.ach_scheduler.snapshot()
        msg = self.t("ach_retry_protected_done", n=f"{len(appids):,}")
        self._append(msg)
        self.status.set(msg)
        if only is None:
            self._set_ach_status_tab(ACH_TAB_OPEN)
        else:
            self._render()
        self._update_controls()

    # -- achievement view (one game) ----------------------------------------
    def _open_achievement_view(self, appid: int, name: str) -> None:
        """Window with every achievement (unlock/lock single ones) and every stat (edit values) of one game."""
        dll = self._dll()
        if dll is None:
            return
        t = self.t
        opts = stats_editor.options_from(self.settings)
        win = tk.Toplevel(self.root)
        win.title(t("achv_title", name=name))
        win.geometry("980x640")
        win.configure(bg=PANEL)
        book = ttk.Notebook(win)
        book.pack(fill="both", expand=True, padx=6, pady=6)
        ach_tab = ttk.Frame(book)
        book.add(ach_tab, text=t("achv_tab_ach"))
        head = ttk.Label(ach_tab, text=t("achv_loading", name=name), padding=(12, 10, 12, 4), justify="left")
        head.pack(fill="x")
        ttk.Label(ach_tab, text=t("achv_hint"), padding=(12, 0, 12, 6), justify="left",
                  foreground=MUTED, wraplength=900).pack(fill="x")
        bar = ttk.Frame(ach_tab, padding=(12, 0, 12, 6))
        bar.pack(fill="x")
        search_var = tk.StringVar()
        show_var = tk.StringVar(value=opts["achv_default_filter"])
        ttk.Label(bar, text=t("achv_search")).pack(side="left")
        search = ttk.Entry(bar, textvariable=search_var, width=28)
        search.pack(side="left", padx=(4, 12))
        for key in ("all", "unlocked", "locked"):
            ttk.Radiobutton(bar, text=t(f"achv_show_{key}"), value=key, variable=show_var).pack(side="left", padx=3)
        frame = ttk.Frame(ach_tab)
        frame.pack(fill="both", expand=True, padx=12)
        cols = ("state", "display", "desc", "when", "percent")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="extended")
        for col, width, anchor in (("state", 46, "center"), ("display", 220, "w"), ("desc", 380, "w"),
                                   ("when", 130, "w"), ("percent", 80, "e")):
            tree.heading(col, text=t(f"achv_col_{col}"), anchor=anchor)
            tree.column(col, width=width, anchor=anchor, stretch=col in ("display", "desc"))
        scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        sel_bar = ttk.Frame(ach_tab, padding=(12, 6, 12, 0))
        sel_bar.pack(fill="x")
        ttk.Button(sel_bar, text=t("achv_select_all"), style="Compact.TButton",
                   command=lambda: tree.selection_set(tree.get_children())).pack(side="left")
        ttk.Button(sel_bar, text=t("achv_select_invert"), style="Compact.TButton",
                   command=lambda: tree.selection_set([i for i in tree.get_children()
                                                       if i not in set(tree.selection())])).pack(side="left", padx=6)
        ttk.Button(sel_bar, text=t("achv_select_none"), style="Compact.TButton",
                   command=lambda: tree.selection_set(())).pack(side="left")

        def search_guide() -> None:
            picked = next((r for r in state["rows"] if r.name in tree.selection()), None)
            if picked is None:
                messagebox.showinfo(t("title"), t("xt_guide_pick"), parent=win)
                return
            webbrowser.open(ach_extras.guide_url(appid, name, picked.display, ach_extras.options_from(self.settings)))

        ttk.Button(sel_bar, text=t("xt_guide_btn"), style="Compact.TButton",
                   command=search_guide).pack(side="left", padx=6)
        buttons = ttk.Frame(ach_tab, padding=12)
        buttons.pack(fill="x")
        state: dict = {"rows": [], "busy": False}

        def render() -> None:
            needle = search_var.get().strip().lower()
            show = show_var.get()
            tree.delete(*tree.get_children())
            for row in state["rows"]:
                if show == "unlocked" and not row.achieved:
                    continue
                if show == "locked" and row.achieved:
                    continue
                if needle and needle not in f"{row.display} {row.desc} {row.name}".lower():
                    continue
                mark = ("🔒" if row.protected else "") + ("✓" if row.achieved else "✗")
                desc = row.desc or (t("achv_hidden") if row.hidden else "")
                pct = "" if row.percent is None else f"{row.percent:.1f} %"
                tree.insert("", "end", iid=row.name,
                            values=(mark, row.display, desc, format_unlock_time(row.unlocktime), pct))
            got, total, prot = achievement_summary(state["rows"])
            head.configure(text=t("achv_summary", name=name, got=got, total=total, protected=prot))

        search_var.trace_add("write", lambda *_: render())
        show_var.trace_add("write", lambda *_: render())

        def set_busy(busy: bool, text: str = "") -> None:
            state["busy"] = busy
            for btn in (b_unlock, b_lock, b_reload):
                btn.state(["disabled"] if busy else ["!disabled"])
            if text:
                head.configure(text=text)

        def load() -> None:
            set_busy(True, t("achv_loading", name=name))

            def work() -> None:
                result = run_worker(appid, list_all=True, dll=dll, steam_path=self.settings.steam_path)
                percents = (self.ach_rates.percentages(appid, self.settings.ach_rates_days, fetch_global_percentages)
                            if result.rows and opts["achv_fetch_percent"] else {})
                apply_percentages(result.rows, percents)

                def done() -> None:
                    if not win.winfo_exists():
                        return
                    state["rows"] = result.rows
                    set_busy(False)
                    if result.rows:
                        self._achievements_read(appid, *achievement_summary(result.rows)[:2])
                    if result.error and not result.rows:
                        head.configure(text=t("achv_error", error=result.error))
                    elif not result.rows:
                        head.configure(text=t("achv_none", name=name))
                    else:
                        render()
                self.events.put(("call", done))

            threading.Thread(target=work, daemon=True).start()

        def change(unlock: bool) -> None:
            if state["busy"]:
                return
            allow = bool(opts["achv_allow_protected"])
            names = plan_changes(state["rows"], tree.selection(), unlock, allow_protected=allow)
            if not names:
                messagebox.showinfo(t("title"), t("achv_nothing_selected"), parent=win)
                return
            key = "achv_confirm_unlock" if unlock else "achv_confirm_lock"
            if opts["achv_confirm"] and not messagebox.askyesno(t("title"), t(key, n=len(names), name=name),
                                                                parent=win):
                return
            set_busy(True, t("achv_saving"))

            def work() -> None:
                result = run_worker(appid, unlock=names if unlock else (), lock=() if unlock else names,
                                    dll=dll, steam_path=self.settings.steam_path, allow_protected=allow)
                ok = sum(1 for _, r in result.changes if r in RESULTS_OK)
                msg = (t("achv_error", error=result.error) if result.error
                       else t("achv_changed", ok=ok, n=len(names), name=name))

                def done() -> None:
                    self._append(msg)
                    self.status.set(msg)
                    if win.winfo_exists():
                        load()
                self.events.put(("call", done))

            threading.Thread(target=work, daemon=True).start()

        b_unlock = ttk.Button(buttons, text=t("achv_unlock"), command=lambda: change(True))
        b_unlock.pack(side="left")
        b_lock = ttk.Button(buttons, text=t("achv_lock"), command=lambda: change(False))
        b_lock.pack(side="left", padx=8)
        b_reload = ttk.Button(buttons, text=t("achv_reload"), command=load)
        b_reload.pack(side="left")
        ttk.Button(buttons, text=t("free_skipped_close"), command=win.destroy).pack(side="right")
        button_rows.wrap(buttons)
        load()
        if opts["stats_editor_enabled"]:
            stats_tab = ttk.Frame(book)
            book.add(stats_tab, text=t("achv_tab_stats"))
            self._build_stats_tab(win, stats_tab, appid, name, dll, opts)

    def _build_stats_tab(self, win: tk.Toplevel, tab: ttk.Frame, appid: int, name: str, dll: str,
                         opts: dict) -> None:
        """Stats editor (B): numeric stats of one game, pending changes, save with safety nets, backups, reset."""
        t = self.t
        se = stats_editor
        dec = int(opts["stats_float_decimals"])
        head = ttk.Label(tab, text=t("stats_loading", name=name), padding=(12, 10, 12, 4), justify="left")
        head.pack(fill="x")
        ttk.Label(tab, text=t("stats_hint"), padding=(12, 0, 12, 6), justify="left",
                  foreground=MUTED, wraplength=900).pack(fill="x")
        bar = ttk.Frame(tab, padding=(12, 0, 12, 6))
        bar.pack(fill="x")
        search_var = tk.StringVar()
        show_var = tk.StringVar(value="all")
        ttk.Label(bar, text=t("achv_search")).pack(side="left")
        ttk.Entry(bar, textvariable=search_var, width=28).pack(side="left", padx=(4, 12))
        for key in ("all", "changed", "nondefault"):
            ttk.Radiobutton(bar, text=t(f"stats_show_{key}"), value=key, variable=show_var).pack(side="left", padx=3)
        frame = ttk.Frame(tab)
        frame.pack(fill="both", expand=True, padx=12)
        cols = ("flags", "display", "name", "value", "new", "default", "range")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="extended")
        for col, width, anchor in (("flags", 50, "center"), ("display", 220, "w"), ("name", 170, "w"),
                                   ("value", 100, "e"), ("new", 100, "e"), ("default", 80, "e"),
                                   ("range", 150, "w")):
            tree.heading(col, text=t(f"stats_col_{col}"), anchor=anchor)
            tree.column(col, width=width, anchor=anchor, stretch=col in ("display", "name"))
        tree.tag_configure("pending", foreground=ACCENT)
        tree.tag_configure("readonly", foreground=MUTED)
        scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        row1 = ttk.Frame(tab, padding=(12, 6, 12, 0))
        row1.pack(fill="x")
        row2 = ttk.Frame(tab, padding=12)
        row2.pack(fill="x")
        state: dict = {"rows": [], "pending": {}, "busy": False}

        def by_name() -> dict:
            return {r.name: r for r in state["rows"]}

        def range_text(row) -> str:
            if row.min is None and row.max is None:
                return t("stats_range_any")
            lo = "−∞" if row.min is None else se.format_value(row.min, row.kind, dec)
            hi = "∞" if row.max is None else se.format_value(row.max, row.kind, dec)
            return f"{lo} … {hi}"

        def readonly_reason(row) -> str:
            if row.kind == se.KIND_AVGRATE:
                return t("stats_reason_avgrate")
            if row.protected and not opts["stats_edit_protected"]:
                return t("stats_reason_protected")
            return ""

        def render() -> None:
            rows = se.visible_rows(state["rows"], opts, search_var.get(), show_var.get(), state["pending"])
            tree.delete(*tree.get_children())
            for row in rows:
                flags = ("🔒" if row.protected else "") + ("⤒" if row.increment_only else "") + \
                        ("⌀" if row.kind == se.KIND_AVGRATE else "")
                new = state["pending"].get(row.name)
                tags = ("pending",) if new is not None else (("readonly",) if readonly_reason(row) else ())
                tree.insert("", "end", iid=row.name, tags=tags, values=(
                    flags, row.display, row.name, se.format_value(row.value, row.kind, dec),
                    "" if new is None else se.format_value(new, row.kind, dec),
                    se.format_value(row.default, row.kind, dec), range_text(row)))
            head.configure(text=t("stats_summary", name=name, total=len(state["rows"]),
                                  changed=len(state["pending"])))

        search_var.trace_add("write", lambda *_: render())
        show_var.trace_add("write", lambda *_: render())

        def set_busy(busy: bool, text: str = "") -> None:
            state["busy"] = busy
            for btn in buttons:
                btn.state(["disabled"] if busy else ["!disabled"])
            if text:
                head.configure(text=text)

        def load() -> None:
            set_busy(True, t("stats_loading", name=name))

            def work() -> None:
                result = se.run_worker(appid, list_all=True, dll=dll, steam_path=self.settings.steam_path)

                def done() -> None:
                    if not win.winfo_exists():
                        return
                    state["rows"] = result.rows
                    state["pending"] = {}
                    set_busy(False)
                    if result.error and not result.rows:
                        head.configure(text=t("achv_error", error=result.error))
                    elif not result.rows:
                        head.configure(text=t("stats_none", name=name))
                    else:
                        render()
                self.events.put(("call", done))

            threading.Thread(target=work, daemon=True).start()

        def edit(_event=None) -> None:
            if state["busy"]:
                return
            sel = tree.focus() or (tree.selection()[0] if tree.selection() else "")
            row = by_name().get(sel)
            if row is None:
                return
            reason = readonly_reason(row)
            if reason:
                messagebox.showinfo(t("title"), t("stats_readonly", display=row.display, reason=reason), parent=win)
                return
            current = state["pending"].get(row.name, row.value)
            kind_text = t(f"stats_kind_{row.kind}")
            answer = simpledialog.askstring(
                t("stats_edit_title"),
                t("stats_edit_prompt", display=row.display, name=row.name,
                  value=se.format_value(row.value, row.kind, dec), kind=kind_text, range=range_text(row)),
                initialvalue="" if current is None else se.format_value(current, row.kind, max(dec, 6)
                                                                        if row.kind != se.KIND_INT else 0),
                parent=win)
            if answer is None:
                return
            value = se.parse_value(answer, row.kind)
            if value is None:
                messagebox.showerror(t("title"), t("stats_bad_value", text=answer, kind=kind_text), parent=win)
                return
            if row.value is not None and value == row.value:
                state["pending"].pop(row.name, None)
            else:
                state["pending"][row.name] = value
            render()

        tree.bind("<Double-1>", edit)
        tree.bind("<Return>", edit)
        tree.stats_edit = edit  # type: ignore[attr-defined]  # for the smoke test (Xvfb has no keyboard focus)

        def selected_rows() -> list:
            rows = by_name()
            return [rows[i] for i in tree.selection() if i in rows and not readonly_reason(rows[i])]

        def to_default() -> None:
            for row in selected_rows():
                if row.value != row.default:
                    state["pending"][row.name] = float(int(row.default)) if row.kind == se.KIND_INT else row.default
            render()

        def add_amount() -> None:
            rows = selected_rows()
            if not rows:
                return
            answer = simpledialog.askstring(t("stats_edit_title"), t("stats_add_prompt"), parent=win)
            if answer is None:
                return
            amount = se.parse_value(answer, se.KIND_FLOAT)
            if amount is None:
                messagebox.showerror(t("title"), t("stats_bad_value", text=answer, kind=t("stats_kind_float")),
                                     parent=win)
                return
            for row in rows:
                base = state["pending"].get(row.name, row.value) or 0.0
                new = base + amount
                state["pending"][row.name] = float(int(round(new))) if row.kind == se.KIND_INT else new
            render()

        def discard() -> None:
            state["pending"] = {}
            render()

        def reason_lines(plan) -> str:
            lines = []
            for p in plan[:25]:
                why = ", ".join(t(f"stats_reason_{r}") for r in p.reasons)
                old = se.format_value(p.old, p.kind, dec)
                lines.append(f"• {p.display}: {old} → {se.format_value(p.new, p.kind, dec)}" + (f"  ({why})" if why else ""))
            if len(plan) > 25:
                lines.append(f"… +{len(plan) - 25}")
            return "\n".join(lines)

        def backup(reason: str) -> None:
            if not opts["stats_backup"]:
                return
            try:
                path = se.save_backup(cfg.DATA_DIR, appid, name, state["rows"], keep=int(opts["stats_backup_keep"]),
                                      reason=reason)
            except OSError as exc:
                self._append(t("achv_error", error=exc))
                return
            if path is not None:
                self._append(t("stats_backup_saved", path=path))

        def save() -> None:
            if state["busy"]:
                return
            if not state["pending"]:
                messagebox.showinfo(t("title"), t("stats_nothing"), parent=win)
                return
            plan = se.plan_stat_changes(state["rows"], state["pending"], opts)
            good = se.sendable(plan)
            blocked = [p for p in plan if p.verdict == se.BLOCK]
            if not good:
                messagebox.showwarning(t("title"), t("stats_blocked_only", lines=reason_lines(blocked)), parent=win)
                return
            if se.needs_confirm(plan, opts):
                text = t("stats_confirm", n=len(good), name=name, lines=reason_lines(good))
                if blocked:
                    text += t("stats_confirm_blocked", m=len(blocked), lines=reason_lines(blocked))
                if not messagebox.askyesno(t("title"), text, parent=win):
                    return
            backup("edit")
            set_busy(True, t("stats_saving"))

            def work() -> None:
                result = se.run_worker(appid, plan=good, save_wait=int(opts["stats_save_wait_seconds"]),
                                       dll=dll, steam_path=self.settings.steam_path)
                ok = sum(1 for _, r in result.changes if r == "set")
                msg = (t("achv_error", error=result.error) if result.error
                       else t("stats_changed", ok=ok, n=len(good), name=name))

                def done() -> None:
                    self._append(msg)
                    self.status.set(msg)
                    if win.winfo_exists():
                        load()
                self.events.put(("call", done))

            threading.Thread(target=work, daemon=True).start()

        def restore() -> None:
            if state["busy"]:
                return
            backups = se.list_backups(cfg.DATA_DIR, appid)
            if not backups:
                messagebox.showinfo(t("title"), t("stats_no_backups"), parent=win)
                return
            dlg = tk.Toplevel(win)
            dlg.title(t("stats_restore"))
            dlg.configure(bg=PANEL)
            dlg.transient(win)
            ttk.Label(dlg, text=t("stats_backup_pick"), wraplength=520, justify="left", padding=10).pack(fill="x")
            box = tk.Listbox(dlg, height=min(12, len(backups)), width=70, bg=BG, fg=TEXT,
                             selectbackground=ACCENT, highlightthickness=0)
            for b in backups:
                when = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(b.time)) if b.time else b.path.stem
                box.insert("end", t("stats_backup_row", when=when, count=len(b.values), reason=b.reason))
            box.selection_set(0)
            box.pack(fill="both", expand=True, padx=10)

            def take() -> None:
                pick = box.curselection()
                dlg.destroy()
                if not pick:
                    return
                pending = se.pending_from_backup(state["rows"], backups[pick[0]])
                if not pending:
                    messagebox.showinfo(t("title"), t("stats_backup_none_differ"), parent=win)
                    return
                state["pending"] = pending
                show_var.set("changed")
                render()

            row = ttk.Frame(dlg, padding=10)
            row.pack(fill="x")
            ttk.Button(row, text="OK", style="Accent.TButton", command=take).pack(side="left")
            ttk.Button(row, text=t("stats_open_backups"),
                       command=lambda: self._open_path(se.backup_dir(cfg.DATA_DIR, appid))).pack(side="left", padx=8)
            ttk.Button(row, text=t("free_skipped_close"), command=dlg.destroy).pack(side="right")
            box.bind("<Double-1>", lambda _e: take())

        def reset_all() -> None:
            if state["busy"]:
                return
            ach = bool(opts["stats_reset_achievements_too"])
            text = t("stats_reset_confirm", name=name, ach=t("stats_reset_confirm_ach") if ach else "")
            if not messagebox.askyesno(t("title"), text, icon="warning", parent=win):
                return
            backup("reset")
            set_busy(True, t("stats_saving"))

            def work() -> None:
                result = se.run_worker(appid, reset=True, reset_achievements=ach,
                                       save_wait=int(opts["stats_save_wait_seconds"]),
                                       dll=dll, steam_path=self.settings.steam_path)
                msg = (t("achv_error", error=result.error) if result.error
                       else t("stats_reset_done" if result.reset == "ok" else "stats_reset_failed", name=name))

                def done() -> None:
                    self._append(msg)
                    self.status.set(msg)
                    if win.winfo_exists():
                        load()
                self.events.put(("call", done))

            threading.Thread(target=work, daemon=True).start()

        buttons = [
            ttk.Button(row1, text=t("stats_set_default"), style="Compact.TButton", command=to_default),
            ttk.Button(row1, text=t("stats_add"), style="Compact.TButton", command=add_amount),
            ttk.Button(row1, text=t("stats_discard"), style="Compact.TButton", command=discard),
            ttk.Button(row1, text=t("stats_restore"), style="Compact.TButton", command=restore),
        ]
        for i, btn in enumerate(buttons):
            btn.pack(side="left", padx=(0 if i == 0 else 6, 0))
        b_save = ttk.Button(row2, text=t("stats_save"), style="Accent.TButton", command=save)
        b_save.pack(side="left")
        b_reload = ttk.Button(row2, text=t("achv_reload"), command=load)
        b_reload.pack(side="left", padx=8)
        buttons += [b_save, b_reload]
        if opts["stats_reset_enabled"]:
            b_reset = ttk.Button(row2, text=t("stats_reset_all"), command=reset_all)
            b_reset.pack(side="left", padx=(16, 0))
            buttons.append(b_reset)
        ttk.Button(row2, text=t("free_skipped_close"), command=win.destroy).pack(side="right")
        load()

    def _show_list(self, games: list[Game]) -> None:
        s = playlists.view(self.settings)
        sel = select_games(games, self.done, s, random_seed=self._pt_random_seed)
        win = tk.Toplevel(self.root)
        win.title(self.t("list_title"))
        win.geometry("700x520")
        win.configure(bg=PANEL)
        endless = is_endless_mode(s)
        summary = self.t("list_summary", todo=len(sel.todo),
                         duration=self.t("endless_label") if endless else format_duration(self.t, sel.estimated_hours(s)),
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
            secs = run_seconds(game, s)
            tree.insert("", "end", values=(game.appid, game.name, f"{game.playtime_hours:.1f}",
                                           self.t("endless_label") if secs <= 0 else format_clock(secs)))
        scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)

    def on_start(self) -> None:
        if self.view_mode == "achievements":
            self.on_achievements()
            return
        if self.playtime_scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy_playtime"))
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        self._stop_by_hand("playtime")
        self._start_when_loaded("playtime", dll)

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

    def _status_of(self, mode: str):
        """What a run calls when its numbers change. It says which run it is, because the line at the
        bottom belongs to the open view (v4.6.1)."""
        return lambda running, done, total: self.events.put(("status", mode, running, done, total))

    def _show_run_status(self) -> None:
        """The numbers of the run whose view is open; in Free Packages the ones of the only run."""
        runs = {MODE_IDLE: self.playtime_scheduler, MODE_ACHIEVEMENTS: self.ach_scheduler}
        if self.view_mode == "free":
            active = [m for m, sched in runs.items() if sched is not None]
            mode = active[0] if active else MODE_IDLE
        else:
            mode = MODE_ACHIEVEMENTS if self.view_mode == "achievements" else MODE_IDLE
        sched, numbers = runs[mode], self._run_status.get(mode)
        if sched is None or numbers is None:
            return
        running, done, total = numbers
        if running == 0 and sched.is_waiting_for_games:
            self.status.set(self.t("standby_manual_hint"))
        else:
            self.status.set(self.t("status", running=running, done=done, total=total))

    def _new_scheduler(self, games: list[Game], dll: str, **extra) -> Scheduler:
        extra.setdefault("on_cleanup", self._cleanup_callback())
        extra.setdefault("slot_pool", self.slot_pool)
        extra.setdefault("allow_achievements", False)
        extra.setdefault("on_job_done", self._on_job_done)
        sched = Scheduler(games, playlists.view(self.settings), self.done, log=self._log_ui_only,
                          on_change=self._status_of(MODE_IDLE), dll=dll, **extra)
        sched.playtime_seed = self._pt_random_seed
        return sched

    def _pacing_summary(self) -> str:
        s = self.settings
        pace = self._pace_summary()
        if pace:
            return pace
        par_label = self._par_text(s.achievements_max_parallel)
        if s.achievements_max <= 0 and s.achievements_delay_seconds <= 0:
            return self.t("pacing_summary_all_instant", par=par_label)
        max_text = str(s.achievements_max) if s.achievements_max > 0 else self.t("pacing_all")
        delay_text = (self.t("pacing_every", sec=f"{s.achievements_delay_seconds:g}")
                      if s.achievements_delay_seconds > 0 else self.t("pacing_instant"))
        if s.achievements_delay_seconds > 0 and s.achievements_delay_max_seconds > s.achievements_delay_seconds:
            delay_text = self.t("pacing_every_random", lo=f"{s.achievements_delay_seconds:g}",
                                hi=f"{s.achievements_delay_max_seconds:g}")
        if s.achievements_natural:
            delay_text += ", " + self.t("pacing_natural_short")
        return self.t("pacing_summary_custom", par=par_label, max=max_text, delay=delay_text)

    def on_achievements(self) -> None:
        if self.ach_scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy_ach"))
            return
        if self._read_form() is None:
            return
        dll = self._dll()
        if dll is None:
            return
        if not messagebox.askyesno(self.t("title"), self.t("confirm_ach_only", pacing=self._pacing_summary())):
            return
        self._stop_by_hand("achievements")
        self._start_when_loaded("achievements", dll)

    def _start_achievements(self, games: list[Game], dll: str) -> None:
        if self._leaving():
            return
        self._start_wishes.pop("achievements", None)
        if self._account_blocked():
            return
        sel = select_achievement_games(games, self.ach_done, self.settings, random_seed=self._ach_random_seed)
        watch = bool(self.settings.watch_for_new_games)
        if not sel.todo and not watch and not self._handed_over(MODE_ACHIEVEMENTS):
            self._end_takeover("achievements")
            self._append(self.t("ach_nothing"))
            self.status.set(self.t("ach_nothing"))
            return
        self._set_view_mode("achievements")
        autostart.mark_running("achievements")
        self._ach_was_standby = not sel.todo
        if sel.todo:
            self._append(self.t("ach_started", todo=len(sel.todo), parallel=self.settings.achievements_max_parallel,
                                no_stats=len(sel.skipped[SKIP_NO_STATS]), done=len(sel.skipped[SKIP_DONE])))
        else:
            self._append(self.t("standby_started_ach"))
            self.status.set(self.t("standby_started_ach"))
        self._run_ach(Scheduler(sel.todo, self.settings, self.ach_done, log=self._log_ui_only,
                                on_change=self._status_of(MODE_ACHIEVEMENTS), dll=dll,
                                done_file=cfg.ACHIEVEMENTS_DONE_FILE, mode=MODE_ACHIEVEMENTS,
                                on_cleanup=self._cleanup_callback(), slot_pool=self.slot_pool,
                                on_job_done=self._on_job_done, watch_mode=watch))

    def _start_run(self, games: list[Game], dll: str) -> None:
        if self._leaving():
            return
        if self._account_blocked():
            self._start_wishes.pop("playtime", None)
            return
        if self._playlist_waits(games, dll):
            return
        s = playlists.view(self.settings)       # v4.5.1: a playlist brings its own goal and places
        if price_target.per_game(s.target_mode) and not price_target.is_active() \
                and not getattr(self, "_start_waits_for_prices", False):
            # price or combined target: wait for the prices instead of starting with none
            self._start_waits_for_prices = True
            self._append(self.t("start_waits_for_beat" if beat_times.is_beat(self.settings.target_mode)
                                else "start_waits_for_prices"))
            self._start_after_prices = (games, dll)
            self._refresh_price_targets(games)
            return
        self._start_waits_for_prices = False
        self._start_wishes.pop("playtime", None)
        sel = select_games(games, self.done, s, random_seed=self._pt_random_seed)
        watch = bool(self.settings.watch_for_new_games)
        if not sel.todo and not watch and not self._handed_over(MODE_IDLE):
            self._end_takeover("playtime")
            text = self.t("nothing") if playlists.active(self.settings) is None \
                else self.t("pl_nothing", name=playlists.label(self.t, self.settings))
            self._append(text)
            self.status.set(text)
            return
        self._set_view_mode("playtime")
        autostart.mark_running("playtime")
        self._playtime_was_standby = not sel.todo
        if not sel.todo:
            self._append(self.t("standby_started_playtime"))
            self.status.set(self.t("standby_started_playtime"))
        elif playlists.active(self.settings) is not None:
            self._append(playlists.start_text(self.t, s, len(sel.todo), slot_share.playtime_slots(s)))
        elif is_endless_mode(s):
            self._append(self.t("started_endless", todo=len(sel.todo), parallel=slot_share.playtime_slots(s)))
        elif s.skip_above_hours > 0 and s.hours_per_game <= 0:
            self._append(self.t("started_target_unlimited", todo=len(sel.todo), parallel=slot_share.playtime_slots(s),
                                target=f"{s.skip_above_hours:g}"))
        elif s.skip_above_hours > 0:
            self._append(self.t("started_target", todo=len(sel.todo), parallel=slot_share.playtime_slots(s),
                                target=f"{s.skip_above_hours:g}"))
        else:
            self._append(self.t("started", todo=len(sel.todo), parallel=slot_share.playtime_slots(s),
                                hours=f"{s.hours_per_game:g}"))
        self._run_playtime(self._new_scheduler(sel.todo, dll, watch_mode=watch))

    def on_test(self) -> None:
        if self._account_blocked():
            return
        if self.playtime_scheduler is not None:
            messagebox.showinfo(self.t("title"), self.t("busy_playtime"))
            return
        if self._read_form() is None and self.settings.test_appid <= 0:
            return
        dll = self._dll()
        if dll is None:
            return
        appid = self.settings.test_appid
        name = next((g.name for g in self.games or [] if g.appid == appid),
                    "Spacewar" if appid == 480 else f"App {appid}")
        self._stop_by_hand("playtime")
        self._append(self.t("test_started", appid=appid))
        self._run_playtime(self._new_scheduler([Game(appid, name)], dll, seconds=120, remember=False))

    def _run_playtime(self, scheduler: Scheduler) -> None:
        self._pipeline_owns_playtime = False
        self.playtime_scheduler = scheduler
        if self.settings.auto_refresh_minutes > 0 and scheduler.fixed_seconds is None:
            self._next_auto_refresh_at = time.monotonic() + self.settings.auto_refresh_minutes * 60.0
        self._update_controls()
        self.tabs.select(self.dashboard_tab)
        self._adopt_into(scheduler)
        scheduler.start()
        self.playtime_snapshot = scheduler.snapshot()
        self._render()

    def _run_ach(self, scheduler: Scheduler) -> None:
        self._pipeline_owns_ach = False
        self.ach_scheduler = scheduler
        if self.settings.auto_refresh_minutes > 0:
            self._next_auto_refresh_at = time.monotonic() + self.settings.auto_refresh_minutes * 60.0
        self._update_controls()
        self.tabs.select(self.dashboard_tab)
        self._adopt_into(scheduler)
        scheduler.start()
        self.ach_snapshot = scheduler.snapshot()
        self._render()

    def on_stop(self) -> None:
        """Stop ONLY the runner belonging to the active Overview sub-view (Playtime OR Achievements)."""
        if self.view_mode == "achievements":
            sched = self.ach_scheduler
            if sched is None:
                return
            self._append(self.t("stopping_ach"))
            self.status.set(self.t("stopping_ach"))
            autostart.mark_stopped("achievements")
            self.btn["stop"].state(["disabled"])
            threading.Thread(target=sched.stop, daemon=True).start()
            return
        sched = self.playtime_scheduler
        if sched is None:
            return
        self._append(self.t("stopping_playtime"))
        self.status.set(self.t("stopping_playtime"))
        autostart.mark_stopped("playtime")
        self.btn["stop"].state(["disabled"])
        threading.Thread(target=sched.stop, daemon=True).start()

    def on_stop_free(self) -> None:
        """Stop ONLY Free Packages / Pipeline (leaving manually started Playtime / Achievements running)."""
        if not self.pipeline_active:
            return
        self._append(self.t("stopping_free"))
        self.status.set(self.t("stopping_free"))
        self.btn_free_stop.state(["disabled"])
        self.pipeline_stop.set()
        if self._pipeline_owns_ach and self.ach_scheduler is not None:
            threading.Thread(target=self.ach_scheduler.stop, daemon=True).start()
        if self._pipeline_owns_playtime and self.playtime_scheduler is not None:
            threading.Thread(target=self.playtime_scheduler.stop, daemon=True).start()

    # -- Free Packages & Auto-Pipeline ---------------------------------------
    def _sync_free_vars_to_settings(self) -> None:
        s = self.settings
        for attr in (
            "free_include_games", "free_include_demos", "free_include_dlc",
            "free_include_software", "free_include_soundtracks", "free_include_mods", "free_include_playtests",
            "free_only_achievements", "free_only_trading_cards", "free_skip_owned",
            "free_owned_from_steam", "free_precheck", "free_skip_ignored", "free_only_wishlist", "free_only_promos",
            "free_save_cookies", "free_cooldown_probe_enabled", "pipeline_loop",
            "free_watch_claim",
        ):
            if attr in self.vars:
                setattr(s, attr, bool(self.vars[attr].get()))
        if "free_watch_hours" in self.vars:
            s.free_watch_hours = free_watch.normalize_watch_hours(self.vars["free_watch_hours"].get())
        if "free_search_term" in self.vars:
            s.free_search_term = self.vars["free_search_term"].get().strip()
        if "free_store_sort_by" in self.vars:
            chosen = self.vars["free_store_sort_by"].get()
            s.free_store_sort_by = next((k for k, v in self._free_store_sort_map.items() if v == chosen), "")
        if "free_sort_by" in self.vars:
            chosen = self.vars["free_sort_by"].get()
            s.free_sort_by = next((k for k, v in self._free_view_sort_map.items() if v == chosen),
                                  normalize_view_sort(s.free_sort_by))
        if "free_sessionid" in self.vars:
            s.free_sessionid = self.vars["free_sessionid"].get().strip()
        if "free_steam_login_secure" in self.vars:
            s.free_steam_login_secure = self.vars["free_steam_login_secure"].get().strip()
        try:
            s.free_batch_size = max(0, min(int(str(self.vars["free_batch_size"].get()).strip()), STEAM_FREE_HOURLY_LIMIT))
        except (KeyError, ValueError):
            pass
        try:
            s.free_cooldown_minutes = max(1, min(int(str(self.vars["free_cooldown_minutes"].get()).strip()), 1440))
        except (KeyError, ValueError):
            pass
        try:
            s.free_window_limit = max(0, min(int(str(self.vars["free_window_limit"].get()).strip()),
                                             FREE_WINDOW_LIMIT_MAX))
        except (KeyError, ValueError):
            pass
        try:
            s.free_window_minutes = max(1, min(int(str(self.vars["free_window_minutes"].get()).strip()), 1440))
        except (KeyError, ValueError):
            pass
        try:
            s.free_cooldown_probe_seconds = max(
                15, min(int(str(self.vars["free_cooldown_probe_seconds"].get()).strip()), 3600)
            )
        except (KeyError, ValueError):
            pass
        try:
            s.free_max_item_rejections = max(
                0, min(int(str(self.vars["free_max_item_rejections"].get()).strip()), 20)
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
            include_playtests=s.free_include_playtests,
            only_achievements=s.free_only_achievements,
            only_trading_cards=s.free_only_trading_cards,
            term=s.free_search_term,
            sort_by=scan_sort_for(s.free_sort_by, s.free_store_sort_by),
            skip_owned=s.free_skip_owned,
        )

    def _free_filter_signature(self, flt: FreeSearchFilter) -> tuple:
        return (
            flt.include_games, flt.include_demos, flt.include_dlc,
            flt.include_software, flt.include_soundtracks, flt.include_mods, flt.include_playtests,
            flt.only_achievements, flt.only_trading_cards,
            flt.term.strip().lower(), flt.sort_by, flt.skip_owned,
        )

    def _invalidate_free_queue(self, reload_cache: bool = True) -> None:
        if self._free_scan_active:
            self._free_scan_stop.set()
        with self._free_lock:
            self._free_catalog_items = []
            self._free_total_matches = 0
            self._free_scan_complete = False
        if reload_cache and hasattr(self, "free_table"):
            self._load_free_cache_for_current_filter()

    def _apply_free_preset(self, preset_name: str) -> None:
        flt = preset_filter(preset_name)
        self.vars["free_include_games"].set(flt.include_games)
        self.vars["free_include_demos"].set(flt.include_demos)
        self.vars["free_include_dlc"].set(flt.include_dlc)
        self.vars["free_include_software"].set(flt.include_software)
        self.vars["free_include_soundtracks"].set(flt.include_soundtracks)
        self.vars["free_include_mods"].set(flt.include_mods)
        self.vars["free_include_playtests"].set(flt.include_playtests)
        self.vars["free_only_achievements"].set(flt.only_achievements)
        self.vars["free_only_trading_cards"].set(flt.only_trading_cards)
        # Presets scan in the Store's relevance order; achievement presets list the most achievements first.
        self.vars["free_store_sort_by"].set(self._free_store_sort_map[""])
        view = "achievements_desc" if flt.sort_by == SORT_MOST_ACHIEVEMENTS else "status"
        self.vars["free_sort_by"].set(self._free_view_sort_map[view])
        self._update_free_filter_summary()

    def _update_free_filter_summary(self) -> None:
        self._invalidate_free_queue(reload_cache=True)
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
        playtests = bool(self.vars["free_include_playtests"].get())
        if len(enabled) == len(type_map):
            parts.append(t("free_preset_all") + (" + " + t("free_type_playtests") if playtests else ""))
        elif playtests:
            parts.append(", ".join(enabled + [t("free_type_playtests")]))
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
        with self._free_lock:
            loaded = len(self._free_catalog_items)
            tot = max(self._free_total_matches, loaded)
        # While the search still runs, Steam's total is only its own estimate ("~"); it is
        # final once every page is loaded.
        approx = "~" if loaded < tot else ""
        if tot and imp:
            self.free_card_vars["free_card_matches"].set(f"{loaded:,}/{approx}{tot:,} +{imp}")
        elif tot:
            self.free_card_vars["free_card_matches"].set(f"{loaded:,} / {approx}{tot:,}")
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
        # Buttons and count first: the text field is 24 lines high and pushed them out of the window.
        btns = ttk.Frame(win, padding=(12, 0, 12, 12))
        btns.pack(side="bottom", fill="x")
        info_var = tk.StringVar(value="")
        ttk.Label(win, textvariable=info_var, style="Hint.TLabel", padding=(12, 0, 12, 6)).pack(side="bottom", anchor="w")
        box.pack(fill="both", expand=True, padx=12, pady=(0, 8))

        steam = find_steam_folder(self.settings.steam_path)
        owned_subs = read_owned_package_ids(steam)

        def update_count(*_):
            subs = parse_subid_import(box.get("1.0", "end"))
            owned = sum(1 for x in subs if x in owned_subs)
            info_var.set(t("free_import_status", total=len(subs), new=len(subs) - owned, owned=owned))

        box.bind("<KeyRelease>", update_count)
        update_count()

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
        button_rows.wrap(btns)

    def on_steam_mini_login(self) -> None:
        """Launch the built-in chromeless Steam Mini-Browser and capture session cookies automatically."""
        if self._login_active:
            self._login_stop.set()
            return
        self._sync_free_vars_to_settings()
        self._login_active = True
        self._login_stop.clear()
        self._update_controls()
        open_msg = self.t("free_mini_login_opening")
        self.free_session_status.set(open_msg)
        self.free_status_var.set(open_msg)
        self.status.set(open_msg)
        self._append(open_msg)
        profile_dir = cfg.LOGIN_PROFILE_DIR
        prev_token = self.settings.free_steam_login_secure

        def on_st(phase: str) -> None:
            if phase == "waiting_login":
                msg = self.t("free_mini_login_waiting")
                self.events.put(("call", lambda m=msg: (
                    self.free_session_status.set(m),
                    self.free_status_var.set(m) if not self.pipeline_active else None,
                    self.status.set(m),
                )))

        def work() -> None:
            try:
                res = capture_steam_login(
                    profile_dir,
                    headless=False,
                    timeout_seconds=300.0,
                    ignore_expired_token=prev_token,
                    stop_event=self._login_stop,
                    on_status=on_st,
                )
            except Exception as exc:  # noqa: BLE001 - v3.7.0: the button must never stay stuck
                dlog_warn("login", f"Mini-Browser login ended unexpectedly: {exc.__class__.__name__}: {exc}")
                res = LoginCaptureResult(ok=False, cancelled=True, reason="window_closed")

            def finish() -> None:
                self._login_active = False
                self._update_controls()
                if res.ok:
                    self.settings.free_sessionid = res.sessionid
                    self.settings.free_steam_login_secure = res.steam_login_secure
                    self._sync_log_secrets()
                    self.vars["free_sessionid"].set(res.sessionid)
                    self.vars["free_steam_login_secure"].set(res.steam_login_secure)
                    self._save_settings(self.settings)
                    badge = self.t("free_verify_ok", user=res.account_name)
                    msg = self.t("free_mini_login_ok", user=res.account_name)
                    self.free_session_status.set(badge)
                    self._refresh_free_session_badge(badge)
                    if not self.pipeline_active:
                        self.free_status_var.set(msg)
                    self.status.set(msg)
                    self._append(f"Free Packages: {msg}")
                    if not res.remembered:
                        self._append(self.t("free_login_not_kept"))
                elif res.cancelled:
                    msg = self.t("free_mini_login_cancelled")
                    self.free_session_status.set(msg)
                    if not self.pipeline_active:
                        self.free_status_var.set(msg)
                    self.status.set(msg)
                    self._append(msg)
                else:
                    msg = self.t("free_mini_login_fail", reason=res.reason)
                    self.free_session_status.set(msg)
                    if not self.pipeline_active:
                        self.free_status_var.set(msg)
                    self.status.set(msg)
                    self._append(msg)
                    messagebox.showwarning(self.t("title"), msg)

            self.events.put(("call", finish))

        self._login_thread = threading.Thread(target=work, daemon=True)
        self._login_thread.start()

    def _renew_login_early(self) -> None:
        """Some hours before the web login ends: a fresh one in the background, nothing has to pause (v4.4.3)."""
        if self._login_active or self._account_busy or self._stop_holds("free") or self._start_order.holds("login"):
            return
        if self._early_renewal.due(self.settings.free_steam_login_secure):
            self._restore_login_from_profile(renew=True, early=True)

    def _restore_login_from_profile(self, renew: bool = False, early: bool = False) -> None:
        """v3.7.0: get the Steam login back after a restart or update without any clicks.

        The Mini-Browser keeps its own Steam login ("Remember me") in ``steam_login_profile``.
        When the app starts without cookies (box "save" off, Credential Manager entry gone, other
        PC …) but that profile exists, the cookies are read from it silently in the background.
        Nothing is written to disk unless the user chose to save the cookies.
        ``renew`` replaces an expired login the same way (v3.9.5, for the device list), ``early`` also
        while Free Packages runs, which takes the new one over without stopping (v4.4.3).
        """
        s = self.settings
        if self._login_active or (not renew and s.free_sessionid and s.free_steam_login_secure):
            return
        if self.pipeline_active and not early:
            return      # v4.2.4: Free Packages went on after an update and gets the login itself
        expired = s.free_steam_login_secure
        # refresh_steam_cookies_headless() itself answers "no_profile" when the folder is missing.
        profile_dir = cfg.LOGIN_PROFILE_DIR
        self._login_active = True
        self._login_stop.clear()
        self._update_controls()
        dlog_info("login", "the Steam login ends soon – renewing it from the Mini-Browser profile" if early else
                  "no Steam cookies at start – trying to restore the login from the Mini-Browser profile")

        def work() -> None:
            try:
                res = refresh_steam_cookies_headless(profile_dir, stop_event=self._login_stop, timeout_seconds=20.0,
                                                     ignore_expired_token=expired if renew else "")
            except Exception as exc:  # noqa: BLE001 - a failed restore just means "please sign in"
                dlog_warn("login", f"restore from profile failed: {exc.__class__.__name__}: {exc}")
                res = LoginCaptureResult(ok=False, reason=str(exc))

            def finish() -> None:
                self._login_active = False
                self._update_controls()
                if not res.ok:
                    dlog_info("login", f"restore from profile: not signed in there ({res.reason or 'no login'})")
                    return
                if self.settings.free_steam_login_secure != expired:
                    return  # signed in by hand meanwhile, or another account
                self.settings.free_sessionid = res.sessionid
                self.settings.free_steam_login_secure = res.steam_login_secure
                self._sync_log_secrets()
                self.vars["free_sessionid"].set(res.sessionid)
                self.vars["free_steam_login_secure"].set(res.steam_login_secure)
                run = self._free_run_session if self.pipeline_active else None
                if run is not None and run.steam_login_secure == expired:
                    run.sessionid, run.steam_login_secure = res.sessionid, res.steam_login_secure
                    run._opener = run._jar = None
                if self.settings.free_save_cookies:
                    self._save_settings(self.settings)
                badge = self.t("free_verify_ok", user=res.account_name)
                self.free_session_status.set(badge)
                self._refresh_free_session_badge(badge)
                self._append(self.t("free_login_restored", user=res.account_name))

            self.events.put(("call", finish))

        threading.Thread(target=work, name="login-restore", daemon=True).start()

    def on_clear_login_profile(self) -> None:
        if self._login_active:
            return
        if not cfg.LOGIN_PROFILE_DIR.exists():
            messagebox.showinfo(self.t("title"), self.t("free_clear_profile_none"))
            return
        if not messagebox.askyesno(self.t("title"), self.t("free_clear_profile_confirm")):
            return
        clear_login_profile(cfg.LOGIN_PROFILE_DIR)
        msg = self.t("free_clear_profile_done")
        self.free_session_status.set(msg)
        self._append(msg)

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

    def _set_free_status_tab(self, tab: str) -> None:
        """Status tab / clickable KPI: show only All, Open, Added or Skipped packages."""
        self._free_status_tab = tab if tab in STATUS_TABS else STATUS_TAB_ALL
        self._render_free_table(force=True, reset_scroll=True)

    def _update_free_tab_buttons(self, counts: dict[str, int]) -> None:
        buttons = getattr(self, "_free_tab_buttons", None)
        if not buttons:
            return
        for tab, btn in buttons.items():
            label = self.t(f"free_tab_{tab}", n=f"{counts.get(tab, 0):,}")
            if tab == self._free_status_tab:
                label = f"● {label}"
            btn.configure(text=label, style="CompactAccent.TButton" if tab == self._free_status_tab
                          else "Compact.TButton")

    def _on_free_view_sort_changed(self) -> None:
        s = self.settings
        scan_before = scan_sort_for(s.free_sort_by, s.free_store_sort_by)
        self._sync_free_vars_to_settings()
        if s.free_sort_by == "random":
            self._free_random_seed = int(time.time() * 1000) & 0x7FFFFFFF  # new shuffle every time
        if scan_sort_for(s.free_sort_by, s.free_store_sort_by) != scan_before:
            self._invalidate_free_queue()  # achievement order needs the counts → reload that catalog
        else:
            self._render_free_table(force=True, reset_scroll=True)  # pure display order: no rescan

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
            CLAIM_OFFLINE: (t("free_row_offline"), ("warn",)),
        }
        return mapping.get(status_code, (status_code, ()))

    def _on_free_viewport_change(self, start: int, end: int, total: int) -> None:
        if not hasattr(self, "free_range_var"):
            return
        if total <= 0:
            self.free_range_var.set("")
        else:
            self.free_range_var.set(self.t(
                "free_list_range", start=f"{start:,}", end=f"{end:,}", total=f"{total:,}"
            ))

    def _clear_free_table(self) -> None:
        self.free_vtable.clear()

    def _format_free_entry(self, _index: int, entry: tuple[FreeItem, str, str]) -> tuple[tuple, tuple[str, ...]]:
        item, status_code, detail = entry
        if item.appid and item.subid:
            id_str = f"App {item.appid} · Sub {item.subid}"
        elif item.appid:
            id_str = f"App {item.appid}"
        elif item.playtest_of:
            id_str = f"🧪 App {item.playtest_of}"
        else:
            id_str = f"Sub {item.subid}"
        ach_str = f"🏆 {item.achievements:,}" if item.achievements is not None else "–"
        src_str = {"import": "SteamDB", "live": self.t("fl_source")}.get(item.source, "Steam Store")
        st_label, tags = self._free_row_style(status_code)
        return (item.display_name, id_str, ach_str, src_str, st_label, claim_reason.shown(detail, self.t)), tags

    def _upsert_free_row(self, item: FreeItem, status_code: str, detail: str = "",
                         at_top: bool = False, scroll_into_view: bool = False,
                         update_state: bool = True) -> None:
        key = item.key
        with self._free_lock:
            if update_state:
                self._free_item_states[key] = (status_code, detail)
            elif self._free_item_states.get(key) != (status_code, detail):
                # State was already superseded or reset to "waiting" by the worker thread; skip stale UI paint.
                return
        if status_code in (CLAIM_OK, CLAIM_OWNED, CLAIM_SKIPPED):
            self._invalidate_owned_cache(include_steam=False)
        self.free_vtable.upsert_by_key(
            key, (item, status_code, detail),
            move_to_top=at_top, scroll_if_at_top=scroll_into_view,
        )

    def _invalidate_owned_cache(self, include_steam: bool = True) -> None:
        self._claimed_hist_cache = None
        if include_steam:
            self._steam_owned_cache = None

    def _refresh_store_userdata(self, session: SteamWebSession, *, force: bool = False) -> None:
        """Ask Steam what the account owns / wishes for / ignores (at most every 15 minutes)."""
        s = self.settings
        if not session.is_configured or not (s.free_owned_from_steam or s.free_skip_ignored or s.free_only_wishlist):
            return
        ud = self._store_userdata
        if not force and ud is not None and time.time() - ud.fetched_at < USERDATA_TTL_SECONDS:
            return
        fresh = fetch_userdata(session.open)
        if fresh is None:
            return
        self._store_userdata = fresh
        self._invalidate_owned_cache()
        self.log(self.t("free_userdata_loaded", apps=f"{len(fresh.owned_apps):,}", subs=f"{len(fresh.owned_subs):,}",
                        wish=f"{len(fresh.wishlist):,}", ignored=f"{len(fresh.ignored_apps):,}"))

    def _free_list_filter(self, item: FreeItem) -> Optional[tuple[str, str]]:
        s = self.settings
        hit = list_filter_reason(item.filter_appid, item.subid, self._store_userdata,
                                 skip_ignored=s.free_skip_ignored, only_wishlist=s.free_only_wishlist)
        # v3.9.4: rating, tags, languages. Unknown details filter nothing here – the claimer asks first.
        return hit if hit is not None else self._ff.reason(item.filter_appid)

    def _on_free_checks_changed(self) -> None:
        self._sync_free_vars_to_settings()
        self._invalidate_owned_cache()
        try:
            self._save_settings(self.settings)
        except OSError:
            pass
        self._update_free_filter_summary()
        self._render_free_table(force=True)

    # -- Autostart and resume after a restart (L) -----------------------------
    def _sync_window_vars_to_settings(self) -> None:
        """v3.5.5: what the X does, minimize-to-tray and window memory (Settings → Extras)."""
        s = self.settings
        if "close_action" not in self.vars:
            return
        label = str(self.vars["close_action"].get())
        for key in cfg.CLOSE_ACTIONS:
            if label == self.t("close_action_" + key):
                s.close_action = key
        s.minimize_to_tray = bool(self.vars["minimize_to_tray"].get())
        if "tray_always" in self.vars:
            s.tray_always = bool(self.vars["tray_always"].get())
        s.remember_window = bool(self.vars["remember_window"].get())
        s.row_numbers = bool(self.vars["row_numbers"].get())
        self._show_row_numbers()
        try:
            self._tray_sync()
        except Exception as exc:  # noqa: BLE001
            dlog_warn("tray", f"tray update failed: {exc}")

    def _on_window_setting_changed(self) -> None:
        """Takes effect at once (no Save click needed): the tray icon appears/disappears right away."""
        self._sync_window_vars_to_settings()
        self._save_settings()

    def _open_taskbar_settings(self) -> None:
        try:
            tray.open_taskbar_settings()
        except OSError as exc:
            self._append(str(exc))

    def _sync_autostart_vars_to_settings(self) -> None:
        s = self.settings
        if "autostart" not in self.vars:
            return
        s.autostart_resume = bool(self.vars["autostart_resume"].get())
        s.autostart_minimized = bool(self.vars["autostart_minimized"].get())
        try:
            s.autostart_delay = max(0, min(int(str(self.vars["autostart_delay"].get()).strip()), 900))
        except ValueError:
            pass
        want = bool(self.vars["autostart"].get())
        s.autostart = want
        if want == autostart.is_enabled():
            return
        try:
            autostart.set_enabled(want)
            self._append(self.t("autostart_on" if want else "autostart_off"))
            if want:
                dlog_info("autostart", f"sign-in entry: {autostart.describe()}")
        except OSError as exc:
            self._append(self.t("autostart_failed", error=str(exc)))

    def _autostart_begin(self) -> None:
        """Started by the system at sign-in: minimize, wait for Steam, resume what ran before."""
        if not autostart.started_by_autostart():
            return
        s = self.settings
        if s.autostart_minimized:
            self.root.after(500, self._minimize_or_tray)
        modes = autostart.resume_modes() if s.autostart_resume else []
        if not modes:
            return
        self._append(self.t("autostart_waiting", delay=s.autostart_delay))
        self.status.set(self.t("autostart_waiting", delay=s.autostart_delay))
        state = {"started": time.time(), "steam": None}
        wanted = {m: self._unless_stopped(m, lambda: True) for m in modes}      # v4.4.0: "Stop everything" while waiting

        def check() -> None:
            if getattr(self, "_closing", False) or not any(go() for go in wanted.values()):
                return
            now = time.time()
            if state["steam"] is None and steam_is_running():
                state["steam"] = now
            step = autostart.resume_ready(now, state["started"], state["steam"], s.autostart_delay)
            if step == "wait":
                self.root.after(5000, check)
                return
            if step == "give_up":
                self._append(self.t("autostart_no_steam"))
                return
            self._autostart_resume([m for m in modes if wanted[m]()])

        self.root.after(1000, check)

    def _autostart_resume(self, modes: list[str]) -> None:
        if not modes:
            return
        dll = self._dll()
        if dll is None:
            for mode in modes:
                self._end_takeover(mode)
            return
        names = ", ".join(self.t("autostart_mode_" + m) for m in modes)
        self._append(self.t("autostart_resumed", modes=names))
        self.status.set(self.t("autostart_resumed", modes=names))
        if "playtime" in modes and self.playtime_scheduler is None:
            self._start_when_loaded("playtime", dll, fresh_is_enough=True)
        if "achievements" in modes and self.ach_scheduler is None:
            self._start_when_loaded("achievements", dll, fresh_is_enough=True)

    # -- Pause while you play yourself (#16) ----------------------------------
    def _idle_runners(self) -> list:
        return [r for r in (self.playtime_scheduler, self.ach_scheduler) if r is not None]

    def _check_own_play(self, now: float) -> None:
        """Every few seconds: is a game running that this tool did not start?"""
        det = self._play_detector
        active = bool(self._idle_runners()) or self.card_farmer is not None
        if not self.settings.pause_when_playing or play_detect.env_disabled() or not active:
            if det.paused:
                det.reset()
                self._set_own_play_pause(False, set())
            return
        if now < self._play_next_check:
            return
        self._play_next_check = now + play_detect.CHECK_SECONDS
        det.ignored = set(play_detect.DEFAULT_IGNORED) | set(self.settings.pause_ignore)
        ours = self.slot_pool.active_appids()
        action, playing = det.check(ours)
        if action == "pause":
            self._limit_desk.before_pause(now, playing, len(ours))
            self._set_own_play_pause(True, playing)
        elif action == "resume":
            self._set_own_play_pause(False, set())
        elif det.paused:
            # a run started while you play waits too
            self._apply_pauses()

    def _game_name(self, appid: int) -> str:
        for g in self.games or []:
            if g.appid == appid:
                return g.name
        return f"App {appid}"

    def _apply_pauses(self) -> None:
        """Pause or resume each runner: paused while you play yourself (#16), while you play
        on another device (v3.9.5) or while an idle schedule (v3.8.1) keeps its function
        outside the allowed time."""
        own = self._play_detector.paused
        other = self._other_device_paused()
        sched = getattr(self, "_schedule_paused", set())
        for mode, runner in (("playtime", self.playtime_scheduler), ("achievements", self.ach_scheduler)):
            if runner is None:
                continue
            want = own or mode in other or mode in sched
            if want and not runner.is_paused:
                runner.pause()
            elif not want and runner.is_paused:
                runner.resume()
        farmer = getattr(self, "card_farmer", None)
        if farmer is not None:
            want = own or "cards" in other or "cards" in sched
            if want != farmer.paused:
                farmer.set_paused(want)

    def _set_own_play_pause(self, paused: bool, playing: set[int]) -> None:
        self._apply_pauses()
        if paused:
            names = ", ".join(f"{self._game_name(a)} ({a})" for a in sorted(playing))
            self._append(self.t("play_paused", games=names))
            self.status.set(self.t("play_paused_status", games=names))
        else:
            self._append(self.t("play_resumed"))
            self.status.set(self.t("play_resumed"))

    # -- Playing on another device (v3.9.5) -------------------------------------
    @staticmethod
    def _community_opener(sessionid: str, login_secure: str):
        return card_farming.CommunitySession(sessionid, login_secure).open

    def _pause_reason(self, mode: str) -> str:
        """Why ``mode`` waits, for the remotes (v4.3.5): "" = it does not."""
        return remote_server.pause_reason(mode, own_play=self._play_detector.paused, other=self._other_device_paused(),
                                          schedule=getattr(self, "_schedule_paused", set()))

    def _other_device_paused(self) -> set[str]:
        """The functions that wait because a game runs on another device."""
        s = self.settings
        watch = getattr(self, "_other_watch", None)
        if watch is None or not watch.active or not s.other_device_enabled or s.other_device_action != "pause":
            return set()
        return set(s.other_device_modes)

    def _own_appids(self) -> set[int]:
        """Games this window runs, and those of the previous one that still wait for their run (v4.1.5)."""
        data = getattr(self, "_handoff", None)
        return set(self.slot_pool.active_appids()) | ({j.appid for j in data.jobs} if data is not None else set())

    def _check_other_device(self, now: float) -> None:
        self._other_prober.memory.add(self._own_appids())     # also those that end before the next question
        active = bool(self._idle_runners()) or self.card_farmer is not None
        if not self.settings.other_device_enabled or play_detect.env_disabled() or not active:
            self._other_next_check = 0.0  # look right away when the next run starts
            self._other_blind = ""
            if self._other_watch.active:
                self._other_watch.reset()
                self._apply_pauses()
            return
        if self._other_watch.active:
            self._apply_pauses()  # a run started meanwhile waits too
        if self._other_busy or now < self._other_next_check:
            return
        self._other_next_check = now + self.settings.other_device_check_seconds
        self._other_probe(self._other_device_result)

    def _other_probe(self, done) -> None:
        """Ask Steam on a worker thread; ``done(result)`` runs on the UI thread."""
        s = self.settings
        self._other_busy = True
        opts = other_device.options_from(s)
        ours = self._own_appids()
        ignored = set(s.pause_ignore)
        key, sid = s.api_key, s.steam_id.strip()
        session, secure = s.free_sessionid, s.free_steam_login_secure

        def work() -> None:
            steam_id = sid or str(card_farming.steamid_from_login_secure(secure) or "") or self._wishlist_steam_id()
            try:
                res = self._other_prober.probe(opts, api_key=key, steam_id=steam_id, sessionid=session,
                                               login_secure=secure, ours=ours, ignored=ignored)
            except Exception as exc:  # noqa: BLE001 - a failed look must not stop later ones
                dlog_warn("app", f"other device check failed: {exc.__class__.__name__}")
                res = other_device.Result(states={src: other_device.ERROR for src in other_device.SOURCES})

            def finish() -> None:
                self._other_busy = False
                if not getattr(self, "_closing", False):
                    done(res)

            self.events.put(("call", finish))

        threading.Thread(target=work, name="other-device", daemon=True).start()

    def _other_device_games(self, hits) -> str:
        names = []
        for hit in hits:
            name = hit.name or (self._game_name(hit.appid) if hit.appid else self.t("od_nonsteam_game"))
            names.append(self.t("od_on", game=name, device=hit.device or self.t("od_elsewhere")))
        return ", ".join(names)

    def _other_device_result(self, res) -> None:
        s = self.settings
        self._other_device_show(res)
        self._other_device_renew(res)
        if not s.other_device_enabled or not (self._idle_runners() or self.card_farmer is not None):
            return
        blind = "" if res.answered or other_device.ERROR in res.states.values() else self._other_device_states(res)
        if blind and blind != self._other_blind:
            self._append(self.t("od_blind", reason=blind))
        self._other_blind = blind
        action = self._other_watch.update(res, s.other_device_resume_minutes, s.other_device_error_minutes)
        if not action:
            return
        self._apply_pauses()
        pausing = s.other_device_action == "pause"
        if action == "pause":
            games = self._other_device_games(self._other_watch.hits)
            self._append(self.t("od_paused" if pausing else "od_noticed", games=games))
            if pausing:
                self.status.set(self.t("od_paused_status", games=games))
        elif pausing:
            text = (self.t("od_resumed") if action == "resume"
                    else self.t("od_gave_up", minutes=s.other_device_error_minutes))
            self._append(text)
            self.status.set(text)

    def _other_device_renew(self, res) -> None:
        """An expired login is renewed from the Mini-Browser profile, at most every six hours."""
        now = time.monotonic()
        if (res.states.get("devices") != other_device.DENIED or self.pipeline_active or self._login_active
                or now < self._other_renew_at):
            return
        self._other_renew_at = now + 6 * 3600
        self._restore_login_from_profile(renew=True)

    def _other_device_states(self, res) -> str:
        return " · ".join(f"{self.t('od_src_' + src)}: {self.t('od_state_' + res.states[src])}"
                          for src in other_device.SOURCES if src in res.states)

    def _other_device_show(self, res) -> None:
        var = getattr(self, "other_device_state_var", None)
        if var is None:
            return
        lines = [self.t("od_found", games=self._other_device_games(res.hits)) if res.hits
                 else self.t("od_none") if res.answered else "", self._other_device_states(res)]
        for dev in res.devices:
            name = f"{dev.name} ({self.t('od_this_pc')})" if dev.here else dev.name
            if dev.reachable:
                games = ", ".join(n or (self._game_name(a) if a else self.t("od_nonsteam_game"))
                                  for a, n in dev.games[:5])
                extra = f" … +{len(dev.games) - 5}" if len(dev.games) > 5 else ""
                lines.append(f"• {name}: {(games + extra) or self.t('od_idle')}")
            else:
                lines.append(f"• {name}: {self.t('od_state_error')}")
        try:
            var.set("\n".join(line for line in lines if line))
        except tk.TclError:
            pass

    def _other_device_test(self) -> None:
        self._other_device_save()
        if self._other_busy:
            return
        self.other_device_state_var.set(self.t("od_testing"))
        self._other_probe(self._other_device_result)

    def _build_other_device_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("od_title"), padding=(10, 6))
        self._settings_groups["other_device_group"] = grp
        grp.columnconfigure(0, weight=1)
        save = self._other_device_save

        def check(parent, key: str, text: str, value: bool) -> ttk.Checkbutton:
            self.vars[key] = tk.BooleanVar(value=value)
            return ttk.Checkbutton(parent, text=text, variable=self.vars[key], command=save)

        check(grp, "other_device_enabled", t("od_enable"), s.other_device_enabled).grid(row=0, column=0, sticky="w")
        ttk.Label(grp, text=t("od_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=1, column=0, sticky="w", pady=(2, 4))
        row = ttk.Frame(grp)
        row.grid(row=2, column=0, sticky="w")
        ttk.Label(row, text=t("od_action")).pack(side="left", padx=(0, 6))
        self._other_action_labels = {a: t("od_action_" + a) for a in other_device.ACTIONS}
        self.vars["other_device_action"] = tk.StringVar(value=self._other_action_labels[s.other_device_action])
        combo = ttk.Combobox(row, textvariable=self.vars["other_device_action"], state="readonly", width=44,
                             values=list(self._other_action_labels.values()))
        combo.pack(side="left")
        combo.bind("<<ComboboxSelected>>", lambda _e: save())
        row = ttk.Frame(grp)
        row.grid(row=3, column=0, sticky="w", pady=(4, 0))
        ttk.Button(row, text=t("od_test"), style="Compact.TButton", command=self._other_device_test).pack(side="left")
        adv_btn = ttk.Button(row, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="left", padx=(6, 0))
        self.other_device_state_var = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self.other_device_state_var, style="Hint.TLabel", wraplength=780, justify="left"
                  ).grid(row=4, column=0, sticky="w", pady=(4, 0))

        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        check(adv, "other_device_devices", t("od_devices"), s.other_device_devices
              ).grid(row=0, column=0, columnspan=2, sticky="w")
        check(adv, "other_device_profile", t("od_profile"), s.other_device_profile
              ).grid(row=1, column=0, columnspan=2, sticky="w")
        check(adv, "other_device_nonsteam", t("od_nonsteam"), s.other_device_nonsteam
              ).grid(row=2, column=0, columnspan=2, sticky="w")
        ttk.Label(adv, text=t("od_modes")).grid(row=3, column=0, sticky="w", pady=(4, 0))
        modes = ttk.Frame(adv)
        modes.grid(row=3, column=1, sticky="w", padx=(8, 0), pady=(4, 0))
        for mode in other_device.MODES:
            check(modes, "other_device_mode_" + mode, t("schedule_mode_" + mode), mode in s.other_device_modes
                  ).pack(side="left", padx=(0, 8))
        for i, (key, low, high) in enumerate((("check_seconds", other_device.CHECK_MIN, other_device.CHECK_MAX),
                                              ("resume_minutes", 0, 240), ("error_minutes", 0, 1440)), start=4):
            ttk.Label(adv, text=t("od_" + key), wraplength=420, justify="left").grid(row=i, column=0, sticky="w", pady=2)
            self.vars["other_device_" + key] = tk.StringVar(value=str(getattr(s, "other_device_" + key)))
            box = ttk.Spinbox(adv, from_=low, to=high, increment=1, width=8, command=save,
                              textvariable=self.vars["other_device_" + key])
            box.grid(row=i, column=1, sticky="w", padx=(8, 0), pady=2)
            box.bind("<FocusOut>", lambda _e: save())
            box.bind("<Return>", lambda _e: save())
        ttk.Label(adv, text=t("od_skip_devices")).grid(row=7, column=0, sticky="w", pady=2)
        self.vars["other_device_skip_devices"] = tk.StringVar(value=", ".join(s.other_device_skip_devices))
        entry = ttk.Entry(adv, textvariable=self.vars["other_device_skip_devices"])
        entry.grid(row=7, column=1, sticky="we", padx=(8, 0), pady=2)
        entry.bind("<FocusOut>", lambda _e: save())
        entry.bind("<Return>", lambda _e: save())
        ttk.Label(adv, text=t("od_skip_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=8, column=0, columnspan=2, sticky="w")

        def toggle_adv() -> None:
            if adv.winfo_manager():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=5, column=0, sticky="we", pady=(4, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)

    def _other_device_apply(self) -> None:
        """Form -> settings (numbers are clamped, the fields show the stored value)."""
        s, v = self.settings, self.vars
        if "other_device_enabled" not in v:
            return
        for key in ("enabled", "profile", "devices", "nonsteam"):
            setattr(s, "other_device_" + key, bool(v["other_device_" + key].get()))
        reverse = {label: a for a, label in self._other_action_labels.items()}
        s.other_device_action = reverse.get(v["other_device_action"].get(), "pause")
        s.other_device_modes = [m for m in other_device.MODES if v["other_device_mode_" + m].get()]
        for key in ("check_seconds", "resume_minutes", "error_minutes", "skip_devices"):
            setattr(s, "other_device_" + key, v["other_device_" + key].get())
        for key, value in other_device.options_from(s).items():
            setattr(s, key, value)
        for key in ("check_seconds", "resume_minutes", "error_minutes"):
            v["other_device_" + key].set(str(getattr(s, "other_device_" + key)))

    def _other_device_save(self) -> None:
        self._other_device_apply()
        self._save_settings(self.settings)
        self._other_next_check = min(self._other_next_check,
                                     time.monotonic() + self.settings.other_device_check_seconds)
        self._apply_pauses()

    # -- Idle schedules (v3.8.1) ----------------------------------------------
    def _schedule_running(self, mode: str) -> bool:
        if mode == "playtime":
            return self.playtime_scheduler is not None
        if mode == "achievements":
            return self.ach_scheduler is not None
        if mode == "cards":
            return getattr(self, "card_farmer", None) is not None
        return bool(getattr(self, "pipeline_active", False))

    def _schedule_quiet(self, fn) -> None:
        """Run ``fn`` with message boxes answered silently (nobody sits at the PC at 3 a.m.)."""
        quiet = _QuietMessages()
        global messagebox
        real_box, messagebox = messagebox, quiet
        try:
            fn()
        except Exception as exc:  # noqa: BLE001 - a schedule must never break the timer
            quiet.messages.append(f"{exc.__class__.__name__}: {exc}")
        finally:
            messagebox = real_box
        for msg in quiet.messages:
            self._append(self.t("schedule_problem", text=msg))

    def _schedule_start(self, mode: str) -> None:
        if self._schedule_running(mode) or self.loading:
            return
        if mode == "playtime":
            self._schedule_quiet(lambda: self._remote_do("playtime_start", {}))
        elif mode == "achievements":
            self._schedule_quiet(lambda: self._remote_do("achievements_start", {"confirm": True}))
        elif mode == "cards":
            self._schedule_quiet(self._start_card_farming)
        else:
            self._schedule_quiet(self.on_start_pipeline)

    def _schedule_stop(self, mode: str) -> None:
        if not self._schedule_running(mode):
            return
        if mode == "playtime":
            self._schedule_quiet(lambda: self._remote_do("playtime_stop", {}))
        elif mode == "achievements":
            self._schedule_quiet(lambda: self._remote_do("achievements_stop", {}))
        elif mode == "cards":
            self._schedule_quiet(self._stop_card_farming)
        else:
            self._schedule_quiet(self.on_stop_free)

    def _schedule_when(self, moment) -> str:
        import datetime as _dt
        if moment is None:
            return self.t("schedule_no_change")
        today = _dt.datetime.now().date()
        if moment.date() == today:
            return self.t("schedule_today", time=moment.strftime("%H:%M"))
        if moment.date() == today + _dt.timedelta(days=1):
            return self.t("schedule_tomorrow", time=moment.strftime("%H:%M"))
        day = self.t("schedule_days_short").split(",")[moment.weekday()]
        return f"{day} {moment.strftime('%d.%m. %H:%M')}"

    def _check_schedule(self, now: float, force: bool = False) -> None:
        s = self.settings
        rules = schedule.normalize_rules(s.schedule_rules)
        if not s.schedule_enabled or not rules:
            if self._schedule_paused:
                self._schedule_paused = set()
                self._apply_pauses()
                self._append(self.t("schedule_off_resumed"))
            for runner in (self.playtime_scheduler, self.ach_scheduler):
                if runner is not None:
                    runner.set_schedule_cap(0)
            self._schedule_watcher.reset()
            if force:
                self._schedule_status_refresh()
            return
        if not force and now < self._schedule_next_check:
            return
        self._schedule_next_check = now + schedule.CHECK_SECONDS
        import datetime as _dt
        wall = _dt.datetime.now()
        opts = schedule.normalize_mode_options(s.schedule_modes)
        first = self._schedule_first
        self._schedule_first = False
        for mode, state in self._schedule_watcher.check(rules, wall, report_start=first):
            o = opts[mode]
            name = self.t("schedule_mode_" + mode)
            if state == "allowed":
                if not first and s.schedule_log:
                    self._append(self.t("schedule_log_allowed", mode=name,
                                        until=self._schedule_when(schedule.next_change(rules, mode, wall))))
                if o["auto_start"] and not self._stop_holds(mode):
                    if not self._schedule_running(mode):
                        self._append(self.t("schedule_log_autostart", mode=name))
                        self._schedule_start(mode)
            elif not first:
                if s.schedule_log:
                    self._append(self.t("schedule_log_blocked", mode=name,
                                        until=self._schedule_when(schedule.next_change(rules, mode, wall))))
                if o["outside"] == "stop" and self._schedule_running(mode):
                    self._append(self.t("schedule_log_stopped", mode=name))
                    self._schedule_stop(mode)
        paused = {m for m in schedule.PAUSABLE
                  if opts[m]["outside"] == "pause" and not schedule.is_allowed(rules, m, wall)}
        if paused != self._schedule_paused:
            newly = paused - self._schedule_paused
            self._schedule_paused = paused
            for m in sorted(newly):
                if self._schedule_running(m):
                    self.status.set(self.t("schedule_status_paused", mode=self.t("schedule_mode_" + m),
                                           until=self._schedule_when(schedule.next_change(rules, m, wall))))
        self._apply_pauses()
        for mode, runner in (("playtime", self.playtime_scheduler), ("achievements", self.ach_scheduler)):
            if runner is not None:
                cap = schedule.parallel_limit(rules, mode, wall) if s.schedule_apply_parallel else 0
                runner.set_schedule_cap(cap)
        self._schedule_status_refresh(rules, wall)

    def _schedule_status_lines(self, rules: Optional[list] = None, wall=None) -> list[str]:
        import datetime as _dt
        s = self.settings
        rules = schedule.normalize_rules(s.schedule_rules) if rules is None else rules
        wall = wall or _dt.datetime.now()
        if not s.schedule_enabled:
            return [self.t("schedule_state_off")]
        if not rules:
            return [self.t("schedule_state_norules")]
        lines = []
        for mode in schedule.MODES:
            name = self.t("schedule_mode_" + mode)
            if not schedule.has_rules(rules, mode):
                lines.append(self.t("schedule_state_free", mode=name))
                continue
            allowed = schedule.is_allowed(rules, mode, wall)
            when = self._schedule_when(schedule.next_change(rules, mode, wall))
            key = "schedule_state_allowed" if allowed else "schedule_state_blocked"
            line = self.t(key, mode=name, when=when)
            cap = schedule.parallel_limit(rules, mode, wall) if mode in ("playtime", "achievements") else 0
            if allowed and cap and s.schedule_apply_parallel:
                line += " · " + self.t("schedule_rule_parallel", n=cap)
            lines.append(line)
        return lines

    def _schedule_status_refresh(self, rules: Optional[list] = None, wall=None) -> None:
        var = getattr(self, "schedule_state_var", None)
        if var is None:
            return
        try:
            var.set("\n".join(self._schedule_status_lines(rules, wall)))
        except tk.TclError:
            pass

    def _schedule_texts(self) -> dict:
        t = self.t
        return {"every_day": t("schedule_every_day"), "no_days": t("schedule_no_days"),
                "whole_day": t("schedule_whole_day"), "no_modes": t("schedule_no_modes"),
                "parallel": t("schedule_rule_parallel", n="{n}")}

    def _schedule_mode_names(self) -> dict:
        return {m: self.t("schedule_mode_" + m) for m in schedule.MODES}

    def _schedule_describe(self, rule: dict) -> str:
        return schedule.describe_rule(rule, self.t("schedule_days_short").split(","),
                                      self._schedule_mode_names(), self._schedule_texts())

    def _build_schedule_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        s.schedule_rules = schedule.normalize_rules(s.schedule_rules)
        s.schedule_modes = schedule.normalize_mode_options(s.schedule_modes)
        grp = ttk.Labelframe(inner, text=t("schedule_group"), padding=(10, 6))
        self._settings_groups["schedule_group"] = grp
        grp.columnconfigure(0, weight=1)
        ttk.Label(grp, text=t("schedule_intro"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).grid(row=0, column=0, sticky="w", pady=(0, 4))
        self.vars["schedule_enabled"] = tk.BooleanVar(value=s.schedule_enabled)
        ttk.Checkbutton(grp, text=t("schedule_enable"), variable=self.vars["schedule_enabled"],
                        command=self._schedule_save).grid(row=1, column=0, sticky="w")
        self.schedule_state_var = tk.StringVar(value="")
        ttk.Label(grp, textvariable=self.schedule_state_var, style="Hint.TLabel", wraplength=820,
                  justify="left").grid(row=2, column=0, sticky="w", pady=(4, 6))

        # rule list
        ttk.Label(grp, text=t("schedule_rules")).grid(row=3, column=0, sticky="w")
        box = ttk.Frame(grp)
        box.grid(row=4, column=0, sticky="we")
        box.columnconfigure(0, weight=1)
        cols = ("on", "name", "action", "when")
        tree = ttk.Treeview(box, columns=cols, show="headings", height=5, selectmode="browse")
        for col, width, stretch in (("on", 40, False), ("name", 140, False), ("action", 90, False), ("when", 380, True)):
            tree.heading(col, text=t("schedule_col_" + col))
            tree.column(col, width=width, stretch=stretch, anchor="w")
        tree.grid(row=0, column=0, sticky="we")
        tree.bind("<Double-1>", lambda _e: self._schedule_edit_selected())
        self._schedule_tree = tree
        bar = ttk.Frame(grp)
        bar.grid(row=5, column=0, sticky="w", pady=(4, 4))
        ttk.Button(bar, text=t("schedule_add"), style="Compact.TButton",
                   command=lambda: self._schedule_edit(None)).pack(side="left", padx=(0, 4))
        presets = ttk.Menubutton(bar, text=t("schedule_presets"), style="Compact.TButton")
        menu = tk.Menu(presets, tearoff=False)
        for key in schedule.PRESETS:
            menu.add_command(label=t("schedule_preset_" + key), command=lambda k=key: self._schedule_add_preset(k))
        presets["menu"] = menu
        presets.pack(side="left", padx=(0, 4))
        for key, fn in (("schedule_edit", self._schedule_edit_selected),
                        ("schedule_duplicate", lambda: self._schedule_modify("dup")),
                        ("schedule_toggle", lambda: self._schedule_modify("toggle")),
                        ("schedule_up", lambda: self._schedule_modify("up")),
                        ("schedule_down", lambda: self._schedule_modify("down")),
                        ("schedule_delete", lambda: self._schedule_modify("delete"))):
            ttk.Button(bar, text=t(key), style="Compact.TButton", command=fn).pack(side="left", padx=(0, 4))

        # per function
        per = ttk.Labelframe(grp, text=t("schedule_per_mode"), padding=(8, 4))
        per.grid(row=6, column=0, sticky="we", pady=(4, 4))
        ttk.Label(per, text=t("schedule_outside"), style="Muted.TLabel").grid(row=0, column=1, sticky="w", padx=(8, 0))
        ttk.Label(per, text=t("schedule_auto_start"), style="Muted.TLabel").grid(row=0, column=2, sticky="w", padx=(8, 0))
        self._schedule_outside_labels = {o: t("schedule_outside_" + o) for o in schedule.OUTSIDE}
        for i, mode in enumerate(schedule.MODES, start=1):
            ttk.Label(per, text=t("schedule_mode_" + mode)).grid(row=i, column=0, sticky="w", pady=1)
            choices = [o for o in schedule.OUTSIDE if mode in schedule.PAUSABLE or o != "pause"]
            var = tk.StringVar(value=self._schedule_outside_labels[s.schedule_modes[mode]["outside"]])
            self.vars["schedule_outside_" + mode] = var
            combo = ttk.Combobox(per, textvariable=var, state="readonly", width=34,
                                 values=[self._schedule_outside_labels[o] for o in choices])
            combo.grid(row=i, column=1, sticky="w", padx=(8, 0), pady=1)
            combo.bind("<<ComboboxSelected>>", lambda _e: self._schedule_save())
            av = tk.BooleanVar(value=s.schedule_modes[mode]["auto_start"])
            self.vars["schedule_auto_" + mode] = av
            ttk.Checkbutton(per, variable=av, command=self._schedule_save).grid(row=i, column=2, sticky="w", padx=(8, 0))
        ttk.Label(per, text=t("schedule_per_mode_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).grid(row=len(schedule.MODES) + 1, column=0, columnspan=3, sticky="w", pady=(4, 0))

        # advanced (folded)
        adv_btn = ttk.Button(grp, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.grid(row=7, column=0, sticky="w", pady=(2, 0))
        adv = ttk.Frame(grp)
        self.vars["schedule_log"] = tk.BooleanVar(value=s.schedule_log)
        ttk.Checkbutton(adv, text=t("schedule_log"), variable=self.vars["schedule_log"],
                        command=self._schedule_save).pack(anchor="w")
        self.vars["schedule_apply_parallel"] = tk.BooleanVar(value=s.schedule_apply_parallel)
        ttk.Checkbutton(adv, text=t("schedule_apply_parallel"), variable=self.vars["schedule_apply_parallel"],
                        command=self._schedule_save).pack(anchor="w")
        ttk.Label(adv, text=t("schedule_rules_hint"), style="Muted.TLabel", wraplength=780, justify="left"
                  ).pack(anchor="w", pady=(4, 0))

        def toggle_adv() -> None:
            if adv.winfo_ismapped():
                adv.grid_remove()
                adv_btn.configure(text=t("schedule_advanced") + " ▸")
            else:
                adv.grid(row=8, column=0, sticky="w", pady=(2, 0))
                adv_btn.configure(text=t("schedule_advanced") + " ▾")
        adv_btn.configure(command=toggle_adv)
        self._schedule_fill_tree()
        self._schedule_status_refresh()

    def _schedule_fill_tree(self, select: Optional[int] = None) -> None:
        tree = getattr(self, "_schedule_tree", None)
        if tree is None:
            return
        tree.delete(*tree.get_children())
        for i, rule in enumerate(self.settings.schedule_rules):
            tree.insert("", "end", iid=str(i), values=(
                "✔" if rule["enabled"] else "–",
                rule["name"] or self.t("schedule_unnamed", n=i + 1),
                self.t("schedule_action_" + rule["action"]),
                self._schedule_describe(rule)))
        if select is not None and 0 <= select < len(self.settings.schedule_rules):
            tree.selection_set(str(select))
            tree.see(str(select))

    def _schedule_selected(self) -> Optional[int]:
        tree = getattr(self, "_schedule_tree", None)
        sel = tree.selection() if tree is not None else ()
        return int(sel[0]) if sel else None

    def _schedule_save(self) -> None:
        s = self.settings
        if "schedule_enabled" in self.vars:
            s.schedule_enabled = bool(self.vars["schedule_enabled"].get())
            s.schedule_log = bool(self.vars["schedule_log"].get())
            s.schedule_apply_parallel = bool(self.vars["schedule_apply_parallel"].get())
            reverse = {v: k for k, v in self._schedule_outside_labels.items()}
            modes = {}
            for mode in schedule.MODES:
                modes[mode] = {"outside": reverse.get(self.vars["schedule_outside_" + mode].get(), "pause"),
                               "auto_start": bool(self.vars["schedule_auto_" + mode].get())}
            s.schedule_modes = schedule.normalize_mode_options(modes)
        s.schedule_rules = schedule.normalize_rules(s.schedule_rules)
        self._save_settings(s)
        self._schedule_watcher.reset()
        self._schedule_first = False
        self._schedule_watcher.check(s.schedule_rules, __import__("datetime").datetime.now())
        self._check_schedule(time.monotonic(), force=True)

    def _schedule_modify(self, what: str) -> None:
        idx = self._schedule_selected()
        rules = self.settings.schedule_rules
        if idx is None or idx >= len(rules):
            return
        if what == "dup" and len(rules) < schedule.MAX_RULES:
            copy = dict(rules[idx])
            copy["name"] = (copy["name"] + " " + self.t("schedule_copy")).strip()
            rules.insert(idx + 1, copy)
            idx += 1
        elif what == "toggle":
            rules[idx]["enabled"] = not rules[idx]["enabled"]
        elif what == "up" and idx > 0:
            rules[idx - 1], rules[idx] = rules[idx], rules[idx - 1]
            idx -= 1
        elif what == "down" and idx < len(rules) - 1:
            rules[idx + 1], rules[idx] = rules[idx], rules[idx + 1]
            idx += 1
        elif what == "delete":
            if not messagebox.askyesno(self.t("title"), self.t("schedule_delete_ask",
                                                                name=rules[idx]["name"] or str(idx + 1))):
                return
            rules.pop(idx)
            idx = min(idx, len(rules) - 1)
        self._schedule_save()
        self._schedule_fill_tree(idx)

    def _schedule_add_preset(self, key: str) -> None:
        if len(self.settings.schedule_rules) >= schedule.MAX_RULES:
            return
        rule = dict(schedule.PRESETS[key], name=self.t("schedule_preset_" + key), modes=list(schedule.MODES))
        self._schedule_edit(None, template=schedule.normalize_rule(rule))

    def _schedule_edit_selected(self) -> None:
        idx = self._schedule_selected()
        if idx is not None:
            self._schedule_edit(idx)

    def _schedule_edit(self, idx: Optional[int], template: Optional[dict] = None) -> None:
        """Dialog for one rule (new when ``idx`` is None)."""
        import datetime as _dt
        t = self.t
        rules = self.settings.schedule_rules
        if idx is None and len(rules) >= schedule.MAX_RULES:
            messagebox.showinfo(t("title"), t("schedule_too_many", n=schedule.MAX_RULES))
            return
        rule = dict(rules[idx]) if idx is not None else (template or schedule.normalize_rule(
            {"name": "", "action": "allow", "days": list(schedule.WEEKDAYS), "start": "22:00", "end": "08:00",
             "modes": ["playtime"]}))
        win = tk.Toplevel(self.root)
        win.title(t("schedule_dialog_title"))
        win.configure(bg=BG)
        win.transient(self.root)
        body = ttk.Frame(win, padding=12)
        body.pack(fill="both", expand=True)
        body.columnconfigure(1, weight=1)
        r = 0
        name = tk.StringVar(value=rule["name"])
        ttk.Label(body, text=t("schedule_f_name")).grid(row=r, column=0, sticky="w", pady=2)
        ttk.Entry(body, textvariable=name, width=30).grid(row=r, column=1, sticky="we", pady=2)
        r += 1
        enabled = tk.BooleanVar(value=rule["enabled"])
        ttk.Checkbutton(body, text=t("schedule_f_enabled"), variable=enabled).grid(row=r, column=1, sticky="w")
        r += 1
        action = tk.StringVar(value=rule["action"])
        ttk.Label(body, text=t("schedule_f_action")).grid(row=r, column=0, sticky="nw", pady=2)
        af = ttk.Frame(body)
        af.grid(row=r, column=1, sticky="w")
        for a in schedule.ACTIONS:
            ttk.Radiobutton(af, text=t("schedule_action_long_" + a), value=a, variable=action).pack(anchor="w")
        r += 1
        ttk.Label(body, text=t("schedule_f_days")).grid(row=r, column=0, sticky="nw", pady=2)
        df = ttk.Frame(body)
        df.grid(row=r, column=1, sticky="w")
        day_names = t("schedule_days_short").split(",")
        day_vars = [tk.BooleanVar(value=d in rule["days"]) for d in schedule.WEEKDAYS]
        for d in schedule.WEEKDAYS:
            ttk.Checkbutton(df, text=day_names[d], variable=day_vars[d]).grid(row=0, column=d, padx=(0, 4))
        quick = ttk.Frame(df)
        quick.grid(row=1, column=0, columnspan=7, sticky="w", pady=(2, 0))

        def set_days(days) -> None:
            for d in schedule.WEEKDAYS:
                day_vars[d].set(d in days)
        for key, days in (("schedule_days_all", schedule.WEEKDAYS), ("schedule_days_work", (0, 1, 2, 3, 4)),
                          ("schedule_days_weekend", (5, 6)), ("schedule_days_none", ())):
            ttk.Button(quick, text=t(key), style="Compact.TButton",
                       command=lambda ds=days: set_days(ds)).pack(side="left", padx=(0, 4))
        r += 1
        times = [f"{h:02d}:{m:02d}" for h in range(24) for m in (0, 15, 30, 45)]
        start = tk.StringVar(value=rule["start"])
        end = tk.StringVar(value=rule["end"])
        ttk.Label(body, text=t("schedule_f_time")).grid(row=r, column=0, sticky="w", pady=2)
        tf = ttk.Frame(body)
        tf.grid(row=r, column=1, sticky="w")
        ttk.Combobox(tf, textvariable=start, values=times, width=7).pack(side="left")
        ttk.Label(tf, text=" – ").pack(side="left")
        ttk.Combobox(tf, textvariable=end, values=times, width=7).pack(side="left")
        whole = tk.BooleanVar(value=rule["start"] == rule["end"])
        ttk.Checkbutton(tf, text=t("schedule_whole_day"), variable=whole).pack(side="left", padx=(10, 0))
        r += 1
        ttk.Label(body, text=t("schedule_f_time_hint"), style="Muted.TLabel", wraplength=460, justify="left"
                  ).grid(row=r, column=1, sticky="w")
        r += 1
        ttk.Label(body, text=t("schedule_f_modes")).grid(row=r, column=0, sticky="nw", pady=2)
        mf = ttk.Frame(body)
        mf.grid(row=r, column=1, sticky="w")
        mode_vars = {m: tk.BooleanVar(value=m in rule["modes"]) for m in schedule.MODES}
        for m in schedule.MODES:
            ttk.Checkbutton(mf, text=t("schedule_mode_" + m), variable=mode_vars[m]).pack(anchor="w")
        r += 1
        dfrom = tk.StringVar(value=rule["date_from"])
        duntil = tk.StringVar(value=rule["date_until"])
        ttk.Label(body, text=t("schedule_f_dates")).grid(row=r, column=0, sticky="w", pady=2)
        dtf = ttk.Frame(body)
        dtf.grid(row=r, column=1, sticky="w")
        ttk.Entry(dtf, textvariable=dfrom, width=17).pack(side="left")
        ttk.Label(dtf, text=" → ").pack(side="left")
        ttk.Entry(dtf, textvariable=duntil, width=17).pack(side="left")
        r += 1
        ttk.Label(body, text=t("schedule_f_dates_hint"), style="Muted.TLabel", wraplength=460, justify="left"
                  ).grid(row=r, column=1, sticky="w")
        r += 1
        par = tk.StringVar(value=str(rule["max_parallel"]))
        ttk.Label(body, text=t("schedule_f_parallel")).grid(row=r, column=0, sticky="w", pady=2)
        pf = ttk.Frame(body)
        pf.grid(row=r, column=1, sticky="w")
        ttk.Spinbox(pf, from_=0, to=32, width=5, textvariable=par).pack(side="left")
        ttk.Label(pf, text=t("schedule_f_parallel_hint"), style="Muted.TLabel").pack(side="left", padx=(8, 0))
        r += 1
        preview = tk.StringVar(value="")
        ttk.Label(body, textvariable=preview, style="Hint.TLabel", wraplength=460, justify="left"
                  ).grid(row=r, column=0, columnspan=2, sticky="w", pady=(8, 4))
        r += 1

        def collect() -> dict:
            st = schedule.parse_time(start.get(), rule["start"])
            en = st if whole.get() else schedule.parse_time(end.get(), rule["end"])
            try:
                p = int(par.get() or 0)
            except ValueError:
                p = 0
            return schedule.normalize_rule({
                "name": name.get(), "enabled": enabled.get(), "action": action.get(),
                "days": [d for d in schedule.WEEKDAYS if day_vars[d].get()], "start": st, "end": en,
                "modes": [m for m in schedule.MODES if mode_vars[m].get()],
                "date_from": dfrom.get(), "date_until": duntil.get(), "max_parallel": p})

        def update(*_a) -> None:
            new = collect()
            now = _dt.datetime.now()
            covers = schedule.window_covers(new, now) and schedule._date_ok(new, now)
            bad = [x for x, v in (("date_from", dfrom.get()), ("date_until", duntil.get()))
                   if v.strip() and not new[x]]
            text = self._schedule_describe(new) + "\n" + t("schedule_preview_now_" + ("in" if covers else "out"))
            if bad:
                text += "\n" + t("schedule_bad_date")
            if not new["days"] or not new["modes"]:
                text += "\n" + t("schedule_warn_empty")
            preview.set(text)
        for v in [name, enabled, action, start, end, whole, dfrom, duntil, par, *day_vars, *mode_vars.values()]:
            v.trace_add("write", update)
        update()

        def ok() -> None:
            new = collect()
            if idx is None:
                rules.append(new)
                pos = len(rules) - 1
            else:
                rules[idx] = new
                pos = idx
            win.destroy()
            self._schedule_save()
            self._schedule_fill_tree(pos)
        btns = ttk.Frame(body)
        btns.grid(row=r, column=0, columnspan=2, sticky="e", pady=(6, 0))
        ttk.Button(btns, text=t("schedule_ok"), style="Accent.TButton", command=ok).pack(side="right")
        ttk.Button(btns, text=t("schedule_cancel"), command=win.destroy).pack(side="right", padx=(0, 6))
        win.bind("<Escape>", lambda _e: win.destroy())
        win.grab_set()

    # -- Trading card farming (#15) -------------------------------------------
    def _card_session(self) -> tuple[Optional["card_farming.CommunitySession"], Optional[int]]:
        self._sync_free_vars_to_settings()
        s = self.settings
        session = card_farming.CommunitySession(s.free_sessionid, s.free_steam_login_secure)
        steamid = card_farming.steamid_from_login_secure(s.free_steam_login_secure)
        if not session.is_configured or steamid is None:
            return None, None
        return session, steamid

    def _start_card_farming(self) -> bool:
        """Start the farming loop; False when something is missing."""
        if self._account_blocked():
            return False
        t = self.t
        if getattr(self, "card_farmer", None) is not None:
            return True
        session, steamid = self._card_session()
        if session is None or steamid is None:
            messagebox.showwarning(t("title"), t("free_need_cookies"))
            return False
        dll = self._dll()
        if dll is None:
            return False
        self._stop_by_hand("cards")
        stop_dir = Path(tempfile.mkdtemp(prefix="steam_idle_cards_"))
        s = self.settings

        def fetch():
            return card_farming.fetch_card_games(session, steamid)

        def start(game: "card_farming.CardGame"):
            if not self.slot_pool.wait_acquire(game.appid, "cards", slot_share.ask_seconds(self.settings),
                                               lambda: farmer.stopping or farmer.paused):
                return None
            try:
                return Job(Game(game.appid, game.name), 0.0, False, dll, stop_dir,
                           lambda job, line: None, steam_path=s.steam_path)
            except OSError as exc:
                self.slot_pool.release(game.appid)
                self.log(t("cards_start_failed", name=game.name, error=exc))
                return None

        def release(game: "card_farming.CardGame") -> None:
            self.slot_pool.release(game.appid)

        def on_event(kind: str, *args) -> None:
            if kind == card_farming.EV_ROUND:
                todo = args[0]
                self.log(t("cards_round", games=len(todo), drops=sum(g.drops for g in todo)))
            elif kind == card_farming.EV_STARTED:
                self.log(t("cards_started_one", name=args[0].name, drops=args[0].drops))
            elif kind == card_farming.EV_FINISHED:
                self.log(t("cards_finished_one", name=args[0].name))
            elif kind == card_farming.EV_AUTH:
                self.log(t("cards_auth"))
            elif kind == card_farming.EV_ERROR:
                self.log(t("cards_error", error=args[0]))
            elif kind == card_farming.EV_DONE:
                self.log(t("cards_all_done"))
            elif kind == card_farming.EV_ENDED:
                def ended() -> None:
                    self.card_farmer = None
                    self._card_ui_refresh()
                self.events.put(("call", ended))
                return
            self.events.put(("call", self._card_ui_refresh))

        farmer = self.card_farmer = card_farming.CardFarmer(
            fetch, start, release, on_event, max_parallel=s.cards_parallel,
            check_minutes=s.cards_check_minutes, excluded=s.excluded, order=s.cards_order,
            warmup_hours=s.cards_warmup_hours, warmup_parallel=s.cards_warmup_parallel,
            seed=random.randrange(1, 1 << 31))
        self.card_farmer.start()
        self._append(t("cards_on", n=s.cards_parallel, minutes=s.cards_check_minutes))
        return True

    def _stop_card_farming(self) -> None:
        if getattr(self, "card_farmer", None) is not None:
            self.card_farmer.stop()
            self._append(self.t("cards_stopping"))

    def _card_ui_refresh(self) -> None:
        hook = getattr(self, "_card_ui_hook", None)
        if hook is not None:
            try:
                hook()
            except tk.TclError:
                self._card_ui_hook = None

    def _open_card_farming(self) -> None:
        """Window: games with card drops left, settings, Start/Stop farming."""
        t = self.t
        session, steamid = self._card_session()
        if session is None or steamid is None:
            messagebox.showwarning(t("title"), t("free_need_cookies"))
            return
        old = getattr(self, "_card_win", None)
        if old is not None:
            try:
                old.lift()
                return
            except tk.TclError:
                pass
        win = tk.Toplevel(self.root)
        self._card_win = win
        win.title(t("cards_title"))
        win.geometry("860x660")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("cards_hint"), style="Muted.TLabel", wraplength=780,
                  justify="left").pack(anchor="w", pady=(0, 6))
        opts = ttk.Frame(frame)
        opts.pack(fill="x", pady=(0, 6))
        par = tk.StringVar(value=str(self.settings.cards_parallel))
        mins = tk.StringVar(value=str(self.settings.cards_check_minutes))
        ttk.Label(opts, text=t("cards_parallel")).pack(side="left")
        ttk.Spinbox(opts, from_=1, to=32, increment=1, width=5, textvariable=par).pack(side="left", padx=(4, 14))
        ttk.Label(opts, text=t("cards_check_minutes")).pack(side="left")
        ttk.Spinbox(opts, from_=card_farming.MIN_CHECK_MINUTES, to=card_farming.MAX_CHECK_MINUTES, increment=5,
                    width=5, textvariable=mins).pack(side="left", padx=(4, 0))
        more = ttk.Frame(frame)
        more.pack(fill="x", pady=(0, 6))
        orders = {t(f"cards_order_{k}"): k for k in card_farming.ORDERS}
        order = tk.StringVar(value=t(f"cards_order_{self.settings.cards_order}"))
        warm = tk.StringVar(value=f"{self.settings.cards_warmup_hours:g}")
        warm_par = tk.StringVar(value=str(self.settings.cards_warmup_parallel))
        for i, (key, box) in enumerate((
                ("cards_order", ttk.Combobox(more, textvariable=order, values=list(orders), state="readonly", width=32)),
                ("cards_warmup_hours", ttk.Spinbox(more, from_=0, to=card_farming.WARMUP_MAX_HOURS, increment=0.5,
                                                   width=6, textvariable=warm)),
                ("cards_warmup_parallel", ttk.Spinbox(more, from_=1, to=32, width=6, textvariable=warm_par)))):
            ttk.Label(more, text=t(key), wraplength=520, justify="left").grid(row=i, column=0, sticky="w", pady=2)
            box.grid(row=i, column=1, sticky="w", padx=(8, 0), pady=2)
        cols = ("name", "appid", "drops", "hours", "state")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="none")
        for col, width in zip(cols, (380, 90, 90, 90, 120)):
            tree.heading(col, text=t(f"cards_col_{col}"))
            tree.column(col, width=width, anchor="w" if col == "name" else "center")
        tree.pack(fill="both", expand=True)
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        state: dict = {"games": [], "busy": False}

        def fill() -> None:
            farmer = getattr(self, "card_farmer", None)
            games = farmer.todo if farmer is not None and farmer.rounds > 0 else state["games"]
            running = farmer.running_appids() if farmer is not None else set()
            tree.delete(*tree.get_children())
            left = card_farming.with_drops(games, self.settings.excluded, self.settings.cards_order,
                                           farmer.seed if farmer is not None else 0)
            for g in left:
                tree.insert("", "end", iid=str(g.appid), values=(
                    g.name, g.appid, g.drops, f"{g.hours:g}",
                    t("cards_state_running") if g.appid in running else ""))
            if state["busy"]:
                status.set(t("cards_loading"))
            elif farmer is not None:
                status.set(t("cards_status_running", running=len(running), games=len(left),
                             drops=sum(g.drops for g in left)))
            else:
                status.set(t("cards_status_idle", games=len(left), drops=sum(g.drops for g in left)))
            btn_start.state(["disabled"] if farmer is not None else ["!disabled"])
            btn_stop.state(["!disabled"] if farmer is not None and not farmer.stopping else ["disabled"])

        def load() -> None:
            state["busy"] = True
            fill()

            def work() -> None:
                try:
                    games = card_farming.fetch_card_games(session, steamid)
                    err = None if games is not None else t("cards_auth")
                except Exception as exc:  # shown in the window
                    games, err = None, str(exc)

                def done() -> None:
                    state["busy"] = False
                    if not win.winfo_exists():
                        return
                    if games is None:
                        fill()
                        status.set(t("cards_error", error=err))
                        return
                    state["games"] = games
                    fill()
                self.events.put(("call", done))
            threading.Thread(target=work, daemon=True).start()

        def save() -> None:
            s = self.settings
            s.cards_parallel = max(1, min(32, int(par.get()) if par.get().strip().isdigit() else s.cards_parallel))
            s.cards_check_minutes = card_farming.normalize_check_minutes(mins.get())
            mins.set(str(s.cards_check_minutes))
            s.cards_order = orders.get(order.get(), s.cards_order)
            s.cards_warmup_hours = max(0.0, min(market.to_number(warm.get(), s.cards_warmup_hours),
                                                card_farming.WARMUP_MAX_HOURS))
            s.cards_warmup_parallel = max(1, min(32, market.to_number(warm_par.get(), s.cards_warmup_parallel)))
            try:
                self._save_settings(s)
            except OSError:
                pass

        def reorder(_event=None) -> None:
            save()
            farmer = getattr(self, "card_farmer", None)
            if farmer is not None:
                farmer.order = self.settings.cards_order
            fill()

        def start() -> None:
            save()
            if self._start_card_farming():
                fill()

        def stop() -> None:
            self._stop_card_farming()
            fill()

        more.winfo_children()[1].bind("<<ComboboxSelected>>", reorder)

        def close() -> None:
            self._card_ui_hook = None
            self._card_win = None
            win.destroy()

        btn_start = ttk.Button(buttons, text=t("cards_start"), style="Accent.TButton", command=start)
        btn_start.pack(side="left")
        btn_stop = ttk.Button(buttons, text=t("cards_stop"), command=stop)
        btn_stop.pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("lic_reload"), command=load).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("free_skipped_close"), command=close).pack(side="right")
        button_rows.wrap(buttons)
        win.protocol("WM_DELETE_WINDOW", close)
        self._card_ui_hook = lambda: fill() if win.winfo_exists() else None
        load()

    # -- Redeem many keys (G) -------------------------------------------------
    # -- Installation and disk space (H) ---------------------------------------
    def _open_storage(self) -> None:
        """Window: library folders, installed apps by size, leftovers that can go to the recycle bin."""
        from .library import find_steam_folder
        t = self.t
        steam = find_steam_folder(self.settings.steam_path)
        if steam is None:
            messagebox.showwarning(t("title"), t("storage_no_steam"))
            return
        win = tk.Toplevel(self.root)
        win.title(t("storage_title"))
        win.geometry("940x680")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("storage_hint"), style="Muted.TLabel", wraplength=900,
                  justify="left").pack(anchor="w", pady=(0, 6))
        folders_var = tk.StringVar(value=t("storage_loading"))
        ttk.Label(frame, textvariable=folders_var, justify="left").pack(anchor="w", pady=(0, 6))
        nb = ttk.Notebook(frame)
        nb.pack(fill="both", expand=True)
        apps_tab, left_tab = ttk.Frame(nb, padding=4), ttk.Frame(nb, padding=4)
        nb.add(apps_tab, text=t("storage_tab_apps"))
        nb.add(left_tab, text=t("storage_tab_leftovers"))
        app_cols = ("name", "size", "folder", "played", "updated")
        apps_tree = ttk.Treeview(apps_tab, columns=app_cols, show="headings", selectmode="browse")
        for col, width in zip(app_cols, (380, 100, 200, 100, 100)):
            apps_tree.heading(col, text=t(f"storage_col_{col}"))
            apps_tree.column(col, width=width, anchor="w" if col in ("name", "folder") else "center")
        apps_tree.pack(fill="both", expand=True)
        left_cols = ("kind", "appid", "size", "path")
        left_tree = ttk.Treeview(left_tab, columns=left_cols, show="headings", selectmode="extended")
        for col, width in zip(left_cols, (170, 90, 100, 500)):
            left_tree.heading(col, text=t(f"storage_col_{col}"))
            left_tree.column(col, width=width, anchor="w" if col in ("kind", "path") else "center")
        left_tree.pack(fill="both", expand=True)
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=900,
                  justify="left").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        state: dict = {"report": None, "busy": False}

        def fill(report: "storage.StorageReport") -> None:
            if not win.winfo_exists():
                return
            state["report"], state["busy"] = report, False
            lines = [t("storage_folder_line", path=str(f.path), apps=len(f.apps), size=storage.human_size(f.apps_size),
                       free=storage.human_size(f.free), total=storage.human_size(f.total)) for f in report.folders]
            folders_var.set("\n".join(lines) or t("storage_no_steam"))
            apps_tree.delete(*apps_tree.get_children())
            names = {}
            for app in report.apps:
                names[app.appid] = app.name
                apps_tree.insert("", "end", iid=f"{app.library}|{app.appid}",
                                 values=(app.name, storage.human_size(app.size), str(app.library),
                                         storage.format_time(app.last_played), storage.format_time(app.last_updated)))
            left_tree.delete(*left_tree.get_children())
            for i, item in enumerate(report.leftovers):
                left_tree.insert("", "end", iid=str(i),
                                 values=(t(f"storage_kind_{item.kind}"), item.appid, storage.human_size(item.size),
                                         str(item.path)))
            status.set(t("storage_summary", apps=len(report.apps), size=storage.human_size(
                sum(a.size for a in report.apps)), left=len(report.leftovers),
                left_size=storage.human_size(report.leftover_size)))
            btn_reload.state(["!disabled"])

        def load() -> None:
            if state["busy"]:
                return
            state["busy"] = True
            btn_reload.state(["disabled"])
            status.set(t("storage_loading"))

            def work() -> None:
                report = storage.scan(steam)
                self.events.put(("call", lambda: fill(report)))
            threading.Thread(target=work, daemon=True).start()

        def trash_selected() -> None:
            report = state["report"]
            if report is None or state["busy"]:
                return
            picked = [report.leftovers[int(i)] for i in left_tree.selection()]
            picked = [p for p in picked if storage.is_safe_leftover(p.path, p.library)]
            if not picked:
                status.set(t("storage_pick_first"))
                return
            total = storage.human_size(sum(p.size for p in picked))
            if not messagebox.askyesno(t("storage_title"), t("storage_confirm", n=len(picked), size=total), parent=win):
                return
            state["busy"] = True
            status.set(t("storage_trashing"))

            def work() -> None:
                ok = 0
                for item in picked:
                    done, detail = storage.move_to_trash(item.path)
                    ok += int(done)
                    self.log(t("storage_trashed_log", path=str(item.path), size=storage.human_size(item.size))
                             if done else t("storage_trash_failed", path=str(item.path), detail=detail))
                report2 = storage.scan(steam)

                def after() -> None:
                    fill(report2)
                    status.set(t("storage_trashed", ok=ok, n=len(picked), size=total))
                self.events.put(("call", after))
            threading.Thread(target=work, daemon=True).start()

        def uninstall() -> None:
            sel = apps_tree.selection()
            if sel:
                webbrowser.open(f"steam://uninstall/{sel[0].rsplit('|', 1)[1]}")

        def open_folder() -> None:
            report = state["report"]
            sel = apps_tree.selection()
            if report is None or not sel:
                return
            lib, appid = sel[0].rsplit("|", 1)
            for app in report.apps:
                if str(app.library) == lib and str(app.appid) == appid:
                    self._open_path(app.path if app.path.exists() else app.library)

        btn_reload = ttk.Button(buttons, text=t("storage_reload"), command=load)
        btn_reload.pack(side="left")
        ttk.Button(buttons, text=t("storage_trash_btn"), style="Accent.TButton",
                   command=trash_selected).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("storage_uninstall_btn"), command=uninstall).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("storage_open_btn"), command=open_folder).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("free_skipped_close"), command=win.destroy).pack(side="right")
        button_rows.wrap(buttons)
        load()

    def _open_path(self, path: Path) -> None:
        try:
            if sys.platform.startswith("win"):
                os.startfile(str(path))  # type: ignore[attr-defined]
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(path)])
            else:
                subprocess.Popen(["xdg-open", str(path)])
        except OSError:
            pass

    # -- v3.9.0: savegame tab – the whole library next to the saves on this PC -----------------
    def _build_savetab(self, tab: ttk.Frame) -> None:
        """Main tab "Savegames": search the library, see which games have saves, edit / back up / open them."""
        t = self.t
        st = self.settings
        self._savetab_saves: list = []
        self._savetab_backups: list = []
        self._savetab_rows: list = []
        self._savetab_scanned = False
        self._savetab_busy = False
        top = ttk.Frame(tab)
        top.pack(fill="x")
        ttk.Label(top, text=t("svt_tab").strip(), style="Section.TLabel").pack(side="left")
        ttk.Button(top, text=t("save_open"), style="Compact.TButton",
                   command=self._open_savegames).pack(side="right")
        self.btn_savetab_scan = ttk.Button(top, text=t("svt_scan"), style="Compact.TButton",
                                           command=lambda: self._savetab_scan(force=True))
        self.btn_savetab_scan.pack(side="right", padx=(0, 6))
        ttk.Label(tab, text=t("svt_hint"), style="Hint.TLabel", wraplength=960,
                  justify="left").pack(fill="x", pady=(6, 6))

        # basic row: search, show, sort
        bar = ttk.Frame(tab)
        bar.pack(fill="x")
        ttk.Label(bar, text=t("svt_search")).pack(side="left")
        self.savetab_query = tk.StringVar(value="")
        search = ttk.Entry(bar, textvariable=self.savetab_query, width=34)
        search.pack(side="left", padx=(6, 14))
        self._savetab_show_labels = {k: t("svt_show_" + k) for k in save_browser.SHOWS}
        self._savetab_sort_labels = {k: t("svt_sort_" + k) for k in save_browser.SORTS}
        self._savetab_double_labels = {k: t("svt_double_" + k) for k in save_browser.DOUBLE_CLICKS}
        ttk.Label(bar, text=t("svt_show")).pack(side="left")
        self.savetab_show = tk.StringVar(value=self._savetab_show_labels[save_browser.normalize_show(st.savetab_show)])
        show_cb = ttk.Combobox(bar, textvariable=self.savetab_show, state="readonly", width=20,
                               values=list(self._savetab_show_labels.values()))
        show_cb.pack(side="left", padx=(6, 14))
        ttk.Label(bar, text=t("svt_sort")).pack(side="left")
        self.savetab_sort = tk.StringVar(value=self._savetab_sort_labels[save_browser.normalize_sort(st.savetab_sort)])
        sort_cb = ttk.Combobox(bar, textvariable=self.savetab_sort, state="readonly", width=16,
                               values=list(self._savetab_sort_labels.values()))
        sort_cb.pack(side="left", padx=(6, 0))
        adv_btn = ttk.Button(bar, text=t("lud_advanced") + " ▸", style="Compact.TButton")
        adv_btn.pack(side="right")
        button_rows.wrap(bar)

        # "Advanced" fold-out – everything saved in config.json
        adv = ttk.Frame(tab)
        self.savetab_flags = {k: tk.BooleanVar(value=bool(getattr(st, k)))
                              for k in ("savetab_autoscan", "savetab_extra", "savetab_backups")}
        for i, k in enumerate(self.savetab_flags):
            ttk.Checkbutton(adv, text=t("svt_opt_" + k.split("_", 1)[1]), variable=self.savetab_flags[k],
                            command=self._savetab_options_changed).grid(row=0, column=i, sticky="w", padx=(0, 18))
        dbl = ttk.Frame(adv)
        dbl.grid(row=1, column=0, columnspan=3, sticky="w", pady=(4, 0))
        ttk.Label(dbl, text=t("svt_double")).pack(side="left")
        self.savetab_double = tk.StringVar(
            value=self._savetab_double_labels[save_browser.normalize_double(st.savetab_double)])
        dbl_cb = ttk.Combobox(dbl, textvariable=self.savetab_double, state="readonly", width=24,
                              values=list(self._savetab_double_labels.values()))
        dbl_cb.pack(side="left", padx=(6, 0))
        adv_open = tk.BooleanVar(value=False)

        def toggle_adv() -> None:
            adv_open.set(not adv_open.get())
            if adv_open.get():
                adv.pack(fill="x", pady=(6, 0), after=bar)
                adv_btn.configure(text=t("lud_advanced") + " ▾")
            else:
                adv.pack_forget()
                adv_btn.configure(text=t("lud_advanced") + " ▸")
        adv_btn.configure(command=toggle_adv)

        # the list
        cols = ("name", "appid", "source", "files", "size", "modified", "backups")
        box = ttk.Frame(tab)
        box.pack(fill="both", expand=True, pady=(8, 0))
        tree = ttk.Treeview(box, columns=cols, show="headings", selectmode="browse")
        heads = {"name": t("save_col_name"), "appid": t("save_col_appid"), "source": t("save_col_source"),
                 "files": t("save_col_files"), "size": t("save_col_size"), "modified": t("save_col_modified"),
                 "backups": t("svt_col_backups")}
        for col, width in zip(cols, (300, 80, 130, 60, 80, 130, 140)):
            tree.heading(col, text=heads[col])
            tree.column(col, width=width, anchor="w" if col in ("name", "source") else "center",
                        stretch=col == "name")
        sb = ttk.Scrollbar(box, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        tree.tag_configure("nosave", foreground=MUTED)
        self.savetab_tree = tree

        btns = ttk.Frame(tab)
        btns.pack(fill="x", pady=(8, 0))
        ttk.Button(btns, text=t("sed_open_btn"), style="Accent.TButton",
                   command=lambda: self._savetab_action("edit")).pack(side="left")
        ttk.Button(btns, text=game_cheats.menu_label(t.language), command=self._savetab_cheats).pack(side="left",
                                                                                                    padx=(6, 0))
        ttk.Button(btns, text=t("svt_btn_backup"),
                   command=lambda: self._savetab_action("backup")).pack(side="left", padx=(6, 0))
        ttk.Button(btns, text=t("svt_btn_folder"),
                   command=lambda: self._savetab_action("folder")).pack(side="left", padx=(6, 0))
        ttk.Button(btns, text=t("lud_places_btn"),
                   command=lambda: self._savetab_action("places")).pack(side="left", padx=(6, 0))
        ttk.Button(btns, text=t("svt_btn_file"), command=self._savetab_open_file).pack(side="left", padx=(6, 0))
        button_rows.wrap(btns)
        self.savetab_status = tk.StringVar(value=t("svt_status_idle"))
        ttk.Label(tab, textvariable=self.savetab_status, style="Hint.TLabel", wraplength=960,
                  justify="left").pack(fill="x", pady=(6, 0))

        def on_double(_e=None) -> None:
            self._savetab_action(self._savetab_option("savetab_double"))
        tree.bind("<Double-1>", on_double)
        tree.bind("<Return>", on_double)
        self.savetab_query.trace_add("write", lambda *_: self._savetab_render())
        for cb in (show_cb, sort_cb, dbl_cb):
            cb.bind("<<ComboboxSelected>>", lambda _e: self._savetab_options_changed())

    def _savetab_option(self, key: str) -> str:
        """Current value of a combobox option of the savegame tab (internal key, not the label)."""
        labels, var = {
            "savetab_show": (self._savetab_show_labels, self.savetab_show),
            "savetab_sort": (self._savetab_sort_labels, self.savetab_sort),
            "savetab_double": (self._savetab_double_labels, self.savetab_double),
        }[key]
        label = var.get()
        return next((k for k, v in labels.items() if v == label), save_browser.DEFAULTS[key])

    def _savetab_options_changed(self) -> None:
        st = self.settings
        for key in ("savetab_show", "savetab_sort", "savetab_double"):
            setattr(st, key, self._savetab_option(key))
        for key, var in self.savetab_flags.items():
            setattr(st, key, bool(var.get()))
        try:
            self._save_settings(st)
        except OSError:
            pass
        self._savetab_render()

    def _savetab_render(self) -> None:
        tree = getattr(self, "savetab_tree", None)
        if tree is None:
            return
        t = self.t
        st = self.settings
        games = list(self.games or [])
        rows = save_browser.build_rows(
            games, self._savetab_saves, self._savetab_backups if st.savetab_backups else (),
            query=self.savetab_query.get(), show=st.savetab_show if self._savetab_scanned else save_browser.SHOW_ALL,
            extra=st.savetab_extra, sort=st.savetab_sort, names=self._game_name)
        self._savetab_rows = rows
        sel = tree.selection()
        keep = sel[0] if sel else None
        tree.delete(*tree.get_children())

        def when(ts: float) -> str:
            return time.strftime("%d.%m.%Y %H:%M", time.localtime(ts)) if ts else ""
        for i, r in enumerate(rows):
            name = r.name if r.in_library else f"{r.name}  {t('svt_not_lib')}"
            if r.has_save:
                vals = (name, r.appid, t("lud_source_" + r.source), r.files, storage.human_size(r.size),
                        when(r.modified))
            else:
                vals = (name, r.appid, t("svt_none") if self._savetab_scanned else "", "", "", "")
            backups = (f"{r.backups} · {when(r.last_backup)}" if r.backups else "") if st.savetab_backups else ""
            tree.insert("", "end", iid=str(r.appid), values=(*vals, backups),
                        tags=() if r.has_save or not self._savetab_scanned else ("nosave",))
        if keep and tree.exists(keep):
            tree.selection_set(keep)
            tree.see(keep)
        elif rows:
            tree.selection_set(str(rows[0].appid))   # search hit is ready for Enter / the buttons
        if self._savetab_busy:
            return
        if self._savetab_scanned:
            n, w, size = save_browser.summary(rows)
            self.savetab_status.set(t("svt_summary", n=n, w=w, size=storage.human_size(size)))
        else:
            self.savetab_status.set(t("svt_status_idle"))

    def _collect_saves(self, steam: Path, account: int, opts: "ludusavi.Options",
                       progress: Optional[Callable[[int, int], None]] = None) -> list:
        """Steam Cloud saves + Ludusavi places, merged (worker thread). Same as the savegame window's list."""
        t = self.t
        saves = savegames.scan(steam, account, self._game_name)
        if opts.enabled and opts.scope != ludusavi.SCOPE_OFF:
            man = self._ludusavi_manifest()
            if man.count == 0 or man.due():
                try:
                    man.update(opts.url)
                except Exception as exc:  # noqa: BLE001
                    self.log(t("lud_update_failed", detail=str(exc)))
            try:
                found = self._savegame_find(steam, account, opts, progress)
            except Exception as exc:  # noqa: BLE001
                self.log(t("lud_update_failed", detail=str(exc)))
                found = []
            if not opts.include_cloud:
                saves = []
            saves = savegames.merge(saves, found, account)
        return saves

    def _savetab_scan(self, force: bool = False) -> None:
        """Look for saves of the whole library in the background (first visit of the tab, or the button)."""
        from .library import find_steam_folder
        if self._savetab_busy or (self._savetab_scanned and not force):
            return
        t = self.t
        steam = find_steam_folder(self.settings.steam_path)
        if steam is None:
            self.savetab_status.set(t("save_no_steam"))
            return
        account = savegames.account_id(self._wishlist_steam_id())
        opts = ludusavi.options_from(self.settings)
        dest = self._savegame_dir()
        self._savetab_busy = True
        self.btn_savetab_scan.state(["disabled"])
        self.savetab_status.set(t("save_loading"))

        def progress(done: int, total: int) -> None:
            self.events.put(("call", lambda: self.savetab_status.set(t("lud_searching", done=done, total=total))))

        def work() -> None:
            try:
                saves = self._collect_saves(steam, account, opts, progress)
                backups = savegames.list_backups(dest)
            except Exception as exc:  # noqa: BLE001 – a broken folder must not kill the tab
                self.log(t("lud_update_failed", detail=str(exc)))
                saves, backups = [], []

            def done() -> None:
                self._savetab_saves, self._savetab_backups = saves, backups
                self._savetab_scanned = True
                self._savetab_busy = False
                try:
                    self.btn_savetab_scan.state(["!disabled"])
                except tk.TclError:
                    pass
                self._savetab_render()
            self.events.put(("call", done))
        threading.Thread(target=work, daemon=True).start()

    def _savetab_selected(self):
        tree = getattr(self, "savetab_tree", None)
        sel = tree.selection() if tree is not None else ()
        if not sel:
            return None
        return next((r for r in self._savetab_rows if str(r.appid) == sel[0]), None)

    def _savetab_action(self, action: str) -> None:
        """edit | backup | folder | places for the selected game of the savegame tab."""
        t = self.t
        row = self._savetab_selected()
        if row is None:
            self.savetab_status.set(t("save_pick_first"))
            return
        if not self._savetab_scanned:
            # not searched yet: the savegame window finds this one game's saves on its own
            self._open_savegames(focus_appid=row.appid, edit=action == "edit")
            return
        if not row.has_save:
            self.savetab_status.set(t("sed_no_save_for_game", name=row.name))
            return
        save = row.save
        if action == "edit":
            self._open_save_editor(self.root, save)
        elif action == "places":
            self._show_save_places(self.root, save)
        elif action == "folder":
            folder = save.path
            if folder is None:
                for loc in getattr(save, "locations", []):
                    p = Path(str(getattr(loc, "path", "")))
                    if p.exists():
                        folder = p if p.is_dir() else p.parent
                        break
            if folder is None or not Path(folder).exists():
                self.savetab_status.set(t("svt_no_folder", name=row.name))
            else:
                self._open_path(Path(folder))
        elif action == "backup":
            self._savetab_backup(save)

    def _savetab_cheats(self) -> None:
        row = self._savetab_selected()
        self._open_cheats(row.appid if row is not None else 0)

    def _open_cheats(self, appid: int = 0, save=None, parent: Optional[tk.Misc] = None) -> "cheat_window.CheatWindow":
        """v4.0.0: values in plain words, ready-made cheats, the game's own codes and mods."""
        return cheat_window.CheatWindow(self, parent or self.root, appid, save)

    def _savetab_backup(self, save) -> None:
        t = self.t
        dest = self._savegame_dir()
        keep = self.settings.savegame_keep
        opts = ludusavi.options_from(self.settings)
        self.savetab_status.set(t("save_loading"))

        def work() -> None:
            msg = ""
            try:
                b = savegames.backup(save, dest, keep=keep, max_files=opts.max_files,
                                     max_bytes=opts.max_mb * 1024 * 1024, registry=opts.registry)
                self.log(t("save_backup_log", name=save.name, appid=save.appid, path=str(b.path)))
                msg = t("save_backed_up", n=1, size=storage.human_size(b.size))
            except savegames.TooBigError as exc:
                msg = t("lud_too_big", name=save.name, appid=save.appid, detail=str(exc))
                self.log(msg)
            except OSError as exc:
                msg = t("save_backup_failed", name=save.name, appid=save.appid, detail=str(exc))
                self.log(msg)
            backups = savegames.list_backups(dest)

            def done() -> None:
                self._savetab_backups = backups
                self._savetab_render()
                self.savetab_status.set(msg)
            self.events.put(("call", done))
        threading.Thread(target=work, daemon=True).start()

    def _savetab_open_file(self) -> None:
        """Open any file in the savegame editor (a save the search did not find)."""
        path = filedialog.askopenfilename(parent=self.root, title=self.t("svt_btn_file"))
        if path:
            self._open_save_editor(self.root, None, file=Path(path))

    # -- Savegame manager (A) --------------------------------------------------
    def _savegame_dir(self) -> Path:
        custom = (self.settings.savegame_dir or "").strip()
        return Path(custom).expanduser() if custom else cfg.DATA_DIR / "savegames"

    # -- v3.8.2: Ludusavi manifest (save places beyond Steam Cloud) ---------------------------
    def _ludusavi_manifest(self) -> "ludusavi.Manifest":
        man = getattr(self, "_ludusavi", None)
        if man is None or man.path.parent != Path(cfg.CACHE_DIR):
            man = ludusavi.Manifest(cfg.CACHE_DIR)
            self._ludusavi = man
        return man

    def _ludusavi_update(self, force: bool = False, notify: Optional[Callable[[object], None]] = None) -> bool:
        """Look for a new manifest in the background. False when an update is already running."""
        if getattr(self, "_ludusavi_busy", False):
            return False
        self._ludusavi_busy = True
        man = self._ludusavi_manifest()
        url = ludusavi.options_from(self.settings).url

        def work() -> None:
            try:
                res = man.update(url, force=force)
            except Exception as exc:  # noqa: BLE001 – never let a download break the app
                res = ludusavi.FetchResult(False, man.count, "", str(exc), True)
            self._ludusavi_busy = False
            if res.error:
                msg = self.t("lud_update_failed", detail=res.detail)
            elif res.changed:
                msg = self.t("lud_updated", n=res.games)
            else:
                msg = self.t("lud_unchanged", n=res.games)
            self.events.put(("call", lambda: self._append(msg, component="cache")))
            if notify is not None:
                self.events.put(("call", lambda: notify(res)))
        threading.Thread(target=work, daemon=True).start()
        return True

    def _ludusavi_status(self) -> str:
        man = self._ludusavi_manifest()
        if man.count == 0:
            return self.t("lud_status_none")
        stamp = time.strftime("%d.%m.%Y %H:%M", time.localtime(man.fetched)) if man.fetched else "–"
        return self.t("lud_status", n=f"{man.count:,}".replace(",", "."), date=stamp)

    def _savegame_find(self, steam: Path, account: int, opts: "ludusavi.Options",
                       progress: Optional[Callable[[int, int], None]] = None) -> list:
        """Ludusavi places of the games in scope (worker thread)."""
        from .library import library_folders
        if not opts.enabled or opts.scope == ludusavi.SCOPE_OFF:
            return []
        man = self._ludusavi_manifest()
        if man.count == 0:
            return []
        roots = library_folders(steam)
        installdirs = ludusavi.installdirs_of(roots)
        appids = set(installdirs)
        if opts.scope == ludusavi.SCOPE_LIBRARY:
            appids |= {g.appid for g in (self.games or [])}
        skip = []
        if opts.include_cloud:
            for acc in ([account] if account else savegames.accounts(steam)):
                skip.append(str(steam / "userdata" / str(acc)))
        return ludusavi.find(sorted(appids), man, opts, steam=steam, steam_roots=roots, installdirs=installdirs,
                             account=account, names=self._game_name, skip=skip, progress=progress)

    def _show_save_places(self, parent: tk.Misc, save: "savegames.SaveSet") -> None:
        t = self.t
        win = tk.Toplevel(parent)
        win.title(t("lud_places_title", name=save.name))
        win.geometry("860x420")
        win.transient(parent)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        cols = ("kind", "path", "portable", "files", "size")
        tree = ttk.Treeview(frame, columns=cols, show="headings")
        for col, width in zip(cols, (90, 330, 250, 60, 80)):
            tree.heading(col, text=t(f"lud_col_{col}"))
            tree.column(col, width=width, anchor="w" if col in ("path", "portable") else "center")
        tree.pack(fill="both", expand=True)
        if save.path is not None:
            tree.insert("", "end", values=(t("lud_kind_cloud"), str(save.path), "Steam Cloud", "", ""))
        for loc in save.locations:
            tree.insert("", "end", values=(t("lud_kind_" + loc.kind), loc.path, loc.portable, loc.files,
                                           storage.human_size(loc.size)))
        for key in save.registry:
            tree.insert("", "end", values=(t("lud_kind_registry"), key.key, ", ".join(key.tags), "", ""))
        ttk.Button(frame, text=t("free_skipped_close"), command=win.destroy).pack(anchor="e", pady=(8, 0))

    def _open_savegames(self, focus_appid: int = 0, edit: bool = False) -> None:
        """Window: Steam Cloud saves per game, ZIP backups, restore (also from another PC).

        ``focus_appid`` selects that game once the list is loaded; ``edit`` then opens the savegame editor for it
        (v3.9.0, right-click in the game list)."""
        from .cleanup import steam_is_running
        from .library import find_steam_folder
        t = self.t
        steam = find_steam_folder(self.settings.steam_path)
        if steam is None:
            messagebox.showwarning(t("title"), t("save_no_steam"))
            return
        account = savegames.account_id(self._wishlist_steam_id())
        win = tk.Toplevel(self.root)
        win.title(t("save_title"))
        win.geometry("980x820")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("save_hint"), style="Muted.TLabel", wraplength=900,
                  justify="left").pack(anchor="w", pady=(0, 6))
        opts = ttk.Frame(frame)
        opts.pack(fill="x", pady=(0, 6))
        ttk.Label(opts, text=t("save_dir")).pack(side="left")
        v_dir = tk.StringVar(value=str(self._savegame_dir()))
        ttk.Entry(opts, textvariable=v_dir, width=24).pack(side="left", padx=(6, 0), fill="x", expand=True)
        ttk.Label(opts, text=t("save_keep")).pack(side="left", padx=(10, 0))
        v_keep = tk.StringVar(value=str(self.settings.savegame_keep))
        ttk.Spinbox(opts, from_=0, to=999, textvariable=v_keep, width=5).pack(side="left", padx=(6, 0))
        ttk.Label(frame, text=t("save_keep_hint"), style="Muted.TLabel").pack(anchor="w")
        # v3.8.2: Ludusavi manifest – basic row + "Advanced" fold-out
        st = self.settings
        lud_box = ttk.LabelFrame(frame, text=t("lud_group"), padding=6)
        lud_box.pack(fill="x", pady=(6, 0))
        lud_row = ttk.Frame(lud_box)
        lud_row.pack(fill="x")
        v_lud = tk.BooleanVar(value=st.savegame_ludusavi)
        ttk.Checkbutton(lud_row, text=t("lud_enable"), variable=v_lud).pack(side="left")
        ttk.Label(lud_row, text=t("lud_scope")).pack(side="left", padx=(12, 0))
        scope_names = {sc: t("lud_scope_" + sc) for sc in ludusavi.SCOPES}
        v_scope = tk.StringVar(value=scope_names[ludusavi.normalize_scope(st.savegame_ludusavi_scope)])
        ttk.Combobox(lud_row, textvariable=v_scope, values=list(scope_names.values()), state="readonly",
                     width=34).pack(side="left", padx=(6, 0))
        lud_status = tk.StringVar(value=self._ludusavi_status())
        lud_row2 = ttk.Frame(lud_box)
        lud_row2.pack(fill="x", pady=(4, 0))
        ttk.Label(lud_row2, textvariable=lud_status, style="Muted.TLabel").pack(side="left")
        adv_open = tk.BooleanVar(value=False)
        adv = ttk.Frame(lud_box)
        adv_btn = ttk.Button(lud_row2, text=t("lud_advanced") + " ▸")
        adv_btn.pack(side="right")
        v_flags = {name: tk.BooleanVar(value=getattr(st, "savegame_ludusavi_" + name))
                   for name in ("save", "config", "untagged", "other_os", "proton", "registry", "cloud")}
        grid = ttk.Frame(adv)
        grid.pack(fill="x", pady=(4, 0))
        for i, name in enumerate(v_flags):
            ttk.Checkbutton(grid, text=t("lud_opt_" + name), variable=v_flags[name]).grid(
                row=i // 2, column=i % 2, sticky="w", padx=(0, 18), pady=1)
        nums = ttk.Frame(adv)
        nums.pack(fill="x", pady=(4, 0))
        ttk.Label(nums, text=t("lud_opt_max_files")).pack(side="left")
        v_max_files = tk.StringVar(value=str(st.savegame_ludusavi_max_files))
        ttk.Spinbox(nums, from_=1, to=1_000_000, textvariable=v_max_files, width=8).pack(side="left", padx=(6, 14))
        ttk.Label(nums, text=t("lud_opt_max_mb")).pack(side="left")
        v_max_mb = tk.StringVar(value=str(st.savegame_ludusavi_max_mb))
        ttk.Spinbox(nums, from_=1, to=1_000_000, textvariable=v_max_mb, width=8).pack(side="left", padx=(6, 0))
        roots_row = ttk.Frame(adv)
        roots_row.pack(fill="x", pady=(4, 0))
        ttk.Label(roots_row, text=t("lud_opt_roots")).pack(side="left")
        v_roots = tk.StringVar(value="; ".join(st.savegame_ludusavi_extra_roots))
        ttk.Entry(roots_row, textvariable=v_roots).pack(side="left", fill="x", expand=True, padx=(6, 0))
        url_row = ttk.Frame(adv)
        url_row.pack(fill="x", pady=(4, 0))
        ttk.Label(url_row, text=t("lud_opt_url")).pack(side="left")
        v_url = tk.StringVar(value=st.savegame_ludusavi_url or ludusavi.MANIFEST_URL)
        ttk.Entry(url_row, textvariable=v_url).pack(side="left", fill="x", expand=True, padx=(6, 0))
        lud_btns = ttk.Frame(adv)
        lud_btns.pack(fill="x", pady=(4, 0))
        ttk.Label(adv, text=t("lud_license", text=ludusavi.LICENSE_TEXT), style="Muted.TLabel",
                  wraplength=880, justify="left").pack(anchor="w", pady=(4, 0))

        def toggle_adv() -> None:
            adv_open.set(not adv_open.get())
            if adv_open.get():
                adv.pack(fill="x")
                adv_btn.configure(text=t("lud_advanced") + " ▾")
            else:
                adv.pack_forget()
                adv_btn.configure(text=t("lud_advanced") + " ▸")
        adv_btn.configure(command=toggle_adv)

        def lud_options() -> "ludusavi.Options":
            return ludusavi.options_from(self.settings)
        nb = ttk.Notebook(frame)
        nb.pack(fill="both", expand=True, pady=(6, 0))
        games_tab, backups_tab = ttk.Frame(nb, padding=4), ttk.Frame(nb, padding=4)
        nb.add(games_tab, text=t("save_tab_games"))
        nb.add(backups_tab, text=t("save_tab_backups"))
        g_cols = ("name", "appid", "source", "files", "size", "modified", "account")
        games_tree = ttk.Treeview(games_tab, columns=g_cols, show="headings", selectmode="extended", height=8)
        for col, width in zip(g_cols, (300, 70, 120, 60, 80, 130, 90)):
            games_tree.heading(col, text=t(f"save_col_{col}"))
            games_tree.column(col, width=width, anchor="w" if col == "name" else "center")
        games_tree.pack(fill="both", expand=True)
        b_cols = ("name", "appid", "created", "tag", "files", "size")
        backups_tree = ttk.Treeview(backups_tab, columns=b_cols, show="headings", selectmode="browse", height=8)
        for col, width in zip(b_cols, (320, 80, 150, 130, 70, 90)):
            backups_tree.heading(col, text=t(f"save_col_{col}"))
            backups_tree.column(col, width=width, anchor="w" if col == "name" else "center")
        backups_tree.pack(fill="both", expand=True)
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=900,
                  justify="left").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        state: dict = {"saves": [], "backups": [], "busy": False}
        if focus_appid:
            state["focus"] = (int(focus_appid), bool(edit))

        def when(stamp: float) -> str:
            return time.strftime("%d.%m.%Y %H:%M", time.localtime(stamp)) if stamp else "–"

        def apply_options() -> Path:
            text = v_dir.get().strip()
            default = cfg.DATA_DIR / "savegames"
            self.settings.savegame_dir = "" if not text or Path(text).expanduser() == default else text
            self.settings.savegame_keep = savegames.normalize_keep(v_keep.get())
            self.settings.savegame_ludusavi = bool(v_lud.get())
            back = {v: k for k, v in scope_names.items()}
            self.settings.savegame_ludusavi_scope = back.get(v_scope.get(), ludusavi.SCOPE_LIBRARY)
            for name, var in v_flags.items():
                setattr(self.settings, "savegame_ludusavi_" + name, bool(var.get()))
            self.settings.savegame_ludusavi_max_files = ludusavi.normalize_int(v_max_files.get(), 20000, 1, 1_000_000)
            self.settings.savegame_ludusavi_max_mb = ludusavi.normalize_int(v_max_mb.get(), 4096, 1, 1_000_000)
            self.settings.savegame_ludusavi_extra_roots = ludusavi.normalize_roots(v_roots.get())
            url = v_url.get().strip()
            self.settings.savegame_ludusavi_url = (url if url.startswith("https://") and url != ludusavi.MANIFEST_URL
                                                   else "")
            try:
                self._save_settings(self.settings)
            except OSError:
                pass
            return self._savegame_dir()

        def fill(saves: list, backups: list) -> None:
            if not win.winfo_exists():
                return
            state.update(saves=saves, backups=backups, busy=False)
            games_tree.delete(*games_tree.get_children())
            for i, s in enumerate(saves):
                games_tree.insert("", "end", iid=str(i), values=(
                    s.name, s.appid, t("lud_source_" + s.source), s.files, storage.human_size(s.size),
                    when(s.modified), s.account or "–"))
            backups_tree.delete(*backups_tree.get_children())
            for i, b in enumerate(backups):
                backups_tree.insert("", "end", iid=str(i), values=(
                    b.name or self._game_name(b.appid), b.appid, when(b.created),
                    t(f"save_tag_{b.tag}") if b.tag in (savegames.TAG_MANUAL, savegames.TAG_BEFORE_RESTORE) else b.tag,
                    b.files, storage.human_size(b.size)))
            status.set(t("save_summary", n=len(saves), size=storage.human_size(sum(s.size for s in saves)),
                         b=len(backups)))
            lud_status.set(self._ludusavi_status())
            focus = state.pop("focus", None)
            if focus:
                idx = savegames.find_index(saves, focus[0])
                if idx is None:
                    status.set(t("sed_no_save_for_game", name=self._game_name(focus[0]) or f"App {focus[0]}"))
                    return
                games_tree.selection_set(str(idx))
                games_tree.see(str(idx))
                if focus[1]:
                    self._open_save_editor(win, saves[idx])

        def load() -> None:
            if state["busy"]:
                return
            state["busy"] = True
            status.set(t("save_loading"))
            dest = self._savegame_dir()

            opts = lud_options()

            def work() -> None:
                saves = collect(opts)
                backups = savegames.list_backups(dest)
                self.events.put(("call", lambda: fill(saves, backups)))
            threading.Thread(target=work, daemon=True).start()

        def collect(opts: "ludusavi.Options") -> list:
            saves = savegames.scan(steam, account, self._game_name)
            if opts.enabled and opts.scope != ludusavi.SCOPE_OFF:
                man = self._ludusavi_manifest()
                if man.count == 0 or man.due():
                    try:
                        man.update(opts.url)     # first use: download; later once a week (ETag)
                    except Exception as exc:  # noqa: BLE001
                        self.log(t("lud_update_failed", detail=str(exc)))

                def progress(done: int, total: int) -> None:
                    self.events.put(("call", lambda: win.winfo_exists() and status.set(
                        t("lud_searching", done=done, total=total))))
                try:
                    found = self._savegame_find(steam, account, opts, progress)
                except Exception as exc:  # noqa: BLE001
                    self.log(t("lud_update_failed", detail=str(exc)))
                    found = []
                if not opts.include_cloud:
                    saves = []
                saves = savegames.merge(saves, found, account)
            return saves

        def run_backups(items: list) -> None:
            if not items or state["busy"]:
                if not items:
                    status.set(t("save_pick_first"))
                return
            dest = apply_options()
            keep = self.settings.savegame_keep
            opts = lud_options()
            state["busy"] = True
            status.set(t("save_loading"))

            def work() -> None:
                done, size = 0, 0
                for item in items:
                    try:
                        b = savegames.backup(item, dest, keep=keep, max_files=opts.max_files,
                                             max_bytes=opts.max_mb * 1024 * 1024, registry=opts.registry)
                        done += 1
                        size += b.size
                        self.log(t("save_backup_log", name=item.name, appid=item.appid, path=str(b.path)))
                    except savegames.TooBigError as exc:
                        self.log(t("lud_too_big", name=item.name, appid=item.appid, detail=str(exc)))
                    except OSError as exc:
                        self.log(t("save_backup_failed", name=item.name, appid=item.appid, detail=str(exc)))
                saves = collect(opts)
                backups = savegames.list_backups(dest)

                def after() -> None:
                    fill(saves, backups)
                    status.set(t("save_backed_up", n=done, size=storage.human_size(size)))
                self.events.put(("call", after))
            threading.Thread(target=work, daemon=True).start()

        def backup_selected() -> None:
            run_backups([state["saves"][int(i)] for i in games_tree.selection()])

        def backup_all() -> None:
            run_backups(list(state["saves"]))

        def do_restore(item: "savegames.Backup") -> None:
            acc = account
            if not acc:
                for s in state["saves"]:
                    if s.appid == item.appid:
                        acc = s.account
                        break
            if not acc:
                accs = savegames.accounts(steam)
                acc = accs[0] if len(accs) == 1 else 0
            if not acc:
                messagebox.showwarning(t("save_title"), t("save_no_target"), parent=win)
                return
            name = item.name or self._game_name(item.appid)
            if not messagebox.askyesno(t("save_title"), t("save_confirm_restore", name=name, date=when(item.created)),
                                       parent=win):
                return
            if steam_is_running() and not messagebox.askyesno(t("save_title"), t("save_steam_running"), parent=win):
                return
            dest = apply_options()
            opts = lud_options()
            from .library import library_folders
            roots = library_folders(steam)
            resolve = ludusavi.resolver(item.appid, self._ludusavi_manifest(), steam_roots=roots,
                                        extra_roots=opts.extra_roots, account=acc,
                                        installdirs=ludusavi.installdirs_of(roots))
            target = savegames.target_for(steam, acc, item.appid) if item.has_remote else None
            res = savegames.restore(item, target, dest, account=acc, resolve=resolve, registry=opts.registry)
            if res.ok:
                msg = t("save_restored", files=res.files, name=name, safety=str(res.safety_backup or "–"))
                if res.skipped:
                    msg += " " + t("lud_restore_skipped", n=res.skipped)
                if res.registry:
                    msg += " " + t("lud_restore_registry", n=res.registry)
            else:
                msg = t("save_restore_failed", detail=res.detail)
            self.log(msg)
            load()
            status.set(msg)

        def restore_selected() -> None:
            sel = backups_tree.selection()
            if not sel:
                nb.select(backups_tab)
                status.set(t("save_pick_first"))
                return
            do_restore(state["backups"][int(sel[0])])

        def import_file() -> None:
            path = filedialog.askopenfilename(parent=win, title=t("save_import_btn"),
                                              filetypes=[("ZIP", "*.zip")])
            if not path:
                return
            item = savegames.read_backup(Path(path))
            if item is None or item.appid <= 0:
                messagebox.showwarning(t("save_title"), t("save_bad_file"), parent=win)
                return
            do_restore(item)

        def open_dir() -> None:
            dest = apply_options()
            dest.mkdir(parents=True, exist_ok=True)
            self._open_path(dest)

        def pick_dir() -> None:
            chosen = filedialog.askdirectory(parent=win, initialdir=v_dir.get(), title=t("save_dir"))
            if chosen:
                v_dir.set(chosen)
                apply_options()
                load()

        ttk.Button(opts, text=t("save_dir_pick"), command=pick_dir).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("save_backup_btn"), style="Accent.TButton",
                   command=backup_selected).pack(side="left")
        ttk.Button(buttons, text=t("save_backup_all"), command=backup_all).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("save_restore_btn"), command=restore_selected).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("save_import_btn"), command=import_file).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("save_open_dir"), command=open_dir).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("save_reload"), command=load).pack(side="left", padx=(6, 0))

        def show_places(_event=None) -> None:
            sel = games_tree.selection()
            if sel:
                self._show_save_places(win, state["saves"][int(sel[0])])
        games_tree.bind("<Double-1>", show_places)
        ttk.Button(buttons, text=t("lud_places_btn"), command=show_places).pack(side="left", padx=(6, 0))

        def edit_selected() -> None:
            sel = games_tree.selection()
            if not sel:
                nb.select(games_tab)
                status.set(t("save_pick_first"))
                return
            apply_options()
            self._open_save_editor(win, state["saves"][int(sel[0])])
        ttk.Button(buttons, text=t("sed_open_btn"), command=edit_selected).pack(side="left", padx=(6, 0))

        def lud_refresh(force: bool = False) -> None:
            apply_options()
            lud_status.set(t("lud_downloading"))

            def done(_res: object) -> None:
                if win.winfo_exists():
                    lud_status.set(self._ludusavi_status())
                    load()
            if not self._ludusavi_update(force=force, notify=done):
                lud_status.set(t("lud_busy"))

        def lud_import() -> None:
            path = filedialog.askopenfilename(parent=win, title=t("lud_import_btn"),
                                              filetypes=[("YAML", "*.yaml *.yml"), ("*", "*")])
            if not path:
                return
            try:
                n = self._ludusavi_manifest().import_text(Path(path).read_text(encoding="utf-8", errors="replace"))
            except (OSError, ValueError) as exc:
                n, detail = 0, str(exc)
            else:
                detail = ""
            status.set(t("lud_imported", n=n) if n else t("lud_update_failed", detail=detail or "0"))
            lud_status.set(self._ludusavi_status())
            if n:
                load()

        def open_link(url: str) -> None:
            import webbrowser
            webbrowser.open(url)
        ttk.Button(lud_row2, text=t("lud_update_btn"), command=lud_refresh).pack(side="right", padx=(0, 6))
        button_rows.wrap(lud_row2)
        ttk.Button(lud_btns, text=t("lud_force_btn"), command=lambda: lud_refresh(True)).pack(side="left")
        ttk.Button(lud_btns, text=t("lud_import_btn"), command=lud_import).pack(side="left", padx=(6, 0))
        ttk.Button(lud_btns, text=t("lud_project_btn"),
                   command=lambda: open_link(ludusavi.PROJECT_URL)).pack(side="left", padx=(6, 0))
        ttk.Button(lud_btns, text=t("lud_source_btn"),
                   command=lambda: open_link(ludusavi.DATA_SOURCE_URL)).pack(side="left", padx=(6, 0))
        button_rows.wrap(lud_btns)

        def close() -> None:
            apply_options()
            win.destroy()
        ttk.Button(buttons, text=t("free_skipped_close"), command=close).pack(side="right")
        button_rows.wrap(buttons)
        win.protocol("WM_DELETE_WINDOW", close)
        load()

    # -- Savegame editor (v3.8.4) ---------------------------------------------
    def _save_editor_root(self) -> Path:
        return self._savegame_dir() / "editor"

    def _open_save_editor(self, parent: tk.Misc, save: Optional["savegames.SaveSet"] = None,
                          file: Optional[Path] = None, *, plain: bool = True) -> None:
        """Window: change values inside a game's save files (JSON, INI, XML, plist, SQLite, registry, hex).

        Games described in game_cheats.json open in the plain view first (``plain``), online games read-only."""
        t = self.t
        st = self.settings
        appid = int(getattr(save, "appid", 0) or 0)
        defs = game_cheats.Definitions.load()
        if plain and save is not None and st.cheats_prefer and (defs.game(appid) or {}).get("fields"):
            self._open_cheats(appid, save, parent)
            return
        locked = defs.lock_reason(appid)
        if appid and not locked:
            from .library import find_steam_folder
            locked = defs.lock_reason(appid, cheat_window.install_folder(find_steam_folder(st.steam_path), appid))
        title = save.name if save is not None else (file.name if file else "")
        win = tk.Toplevel(parent)
        win.title(t("sed_title", name=title))
        win.geometry("1280x860")
        win.transient(parent)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=("🔒 " + defs.text("locked_" + locked, t.language)) if locked else t("sed_hint"),
                  style="Muted.TLabel", wraplength=1220,
                  justify="left").pack(anchor="w", pady=(0, 6))

        # ---- options: basic row + "Advanced" fold-out (all saved in config.json)
        bools = ("backup", "full_backup", "confirm", "keep_types", "check_changed", "decompress", "hex_fallback",
                 "registry", "list_all", "case", "regex", "keys", "values", "whole")
        v_bool = {n: tk.BooleanVar(value=bool(getattr(st, "save_editor_" + n))) for n in bools}
        v_keep = tk.StringVar(value=str(st.save_editor_backup_keep))
        v_max_mb = tk.StringVar(value=str(st.save_editor_max_mb))
        v_rows = tk.StringVar(value=str(st.save_editor_sqlite_rows))
        v_width = tk.StringVar(value=str(st.save_editor_hex_width))
        v_endian = tk.StringVar(value=st.save_editor_endian)
        v_indent = tk.StringVar(value=st.save_editor_json_indent)
        v_enc = tk.StringVar(value=st.save_editor_encoding)
        v_map = tk.StringVar(value=st.save_editor_format_map)

        def apply_options() -> "save_editor.Options":
            for n, var in v_bool.items():
                setattr(st, "save_editor_" + n, bool(var.get()))
            st.save_editor_backup_keep = v_keep.get()
            st.save_editor_max_mb = v_max_mb.get()
            st.save_editor_sqlite_rows = v_rows.get()
            st.save_editor_hex_width = v_width.get()
            st.save_editor_endian = v_endian.get()
            st.save_editor_json_indent = v_indent.get()
            st.save_editor_encoding = v_enc.get()
            st.save_editor_format_map = v_map.get()
            o = save_editor.options_from(st)
            for name, value in o.__dict__.items():
                setattr(st, "save_editor_" + name, value)
            try:
                self._save_settings(st)
            except OSError:
                pass
            return o

        top = ttk.Frame(frame)
        top.pack(fill="x")
        ttk.Checkbutton(top, text=t("sed_opt_backup"), variable=v_bool["backup"]).pack(side="left")
        ttk.Checkbutton(top, text=t("sed_opt_confirm"), variable=v_bool["confirm"]).pack(side="left", padx=(12, 0))
        ttk.Checkbutton(top, text=t("sed_opt_keep_types"), variable=v_bool["keep_types"]).pack(side="left",
                                                                                            padx=(12, 0))
        adv = ttk.LabelFrame(frame, text=t("lud_advanced"), padding=6)
        adv_btn = ttk.Button(top, text=t("lud_advanced") + " ▸")
        adv_btn.pack(side="right")
        grid = ttk.Frame(adv)
        grid.pack(fill="x")
        for i, n in enumerate(("full_backup", "check_changed", "decompress", "hex_fallback", "registry", "list_all")):
            ttk.Checkbutton(grid, text=t("sed_opt_" + n), variable=v_bool[n]).grid(
                row=i // 3, column=i % 3, sticky="w", padx=(0, 18), pady=1)
        nums = ttk.Frame(adv)
        nums.pack(fill="x", pady=(4, 0))
        for label, var, lo, hi in (("sed_opt_backup_keep", v_keep, 0, 999), ("sed_opt_max_mb", v_max_mb, 1, 4096),
                                   ("sed_opt_sqlite_rows", v_rows, 10, 1_000_000), ("sed_opt_hex_width", v_width, 4, 64)):
            ttk.Label(nums, text=t(label)).pack(side="left")
            ttk.Spinbox(nums, from_=lo, to=hi, textvariable=var, width=8).pack(side="left", padx=(4, 14))
        combos = ttk.Frame(adv)
        combos.pack(fill="x", pady=(4, 0))
        for label, var, values in (("sed_opt_json_indent", v_indent, save_editor.INDENTS),
                                   ("sed_opt_encoding", v_enc, save_editor.ENCODINGS),
                                   ("sed_opt_endian", v_endian, save_editor.ENDIANS)):
            ttk.Label(combos, text=t(label)).pack(side="left")
            ttk.Combobox(combos, textvariable=var, values=list(values), state="readonly",
                         width=9).pack(side="left", padx=(4, 14))
        maprow = ttk.Frame(adv)
        maprow.pack(fill="x", pady=(4, 0))
        ttk.Label(maprow, text=t("sed_opt_format_map")).pack(side="left")
        ttk.Entry(maprow, textvariable=v_map).pack(side="left", fill="x", expand=True, padx=(4, 0))
        ttk.Label(adv, text=t("sed_adv_hint"), style="Muted.TLabel", wraplength=1200,
                  justify="left").pack(anchor="w", pady=(4, 0))
        adv_open = tk.BooleanVar(value=False)

        def toggle_adv() -> None:
            adv_open.set(not adv_open.get())
            if adv_open.get():
                adv.pack(fill="x", pady=(4, 0), after=top)
                adv_btn.configure(text=t("lud_advanced") + " ▾")
            else:
                adv.pack_forget()
                adv_btn.configure(text=t("lud_advanced") + " ▸")
                apply_options()
        adv_btn.configure(command=toggle_adv)

        # ---- left: files of the game, right: entries of the open file
        panes = ttk.PanedWindow(frame, orient="horizontal")
        panes.pack(fill="both", expand=True, pady=(6, 0))
        left = ttk.Frame(panes, padding=(0, 0, 6, 0))
        right = ttk.Frame(panes)
        panes.add(left, weight=2)
        panes.add(right, weight=5)
        f_cols = ("file", "fmt", "size")
        files_tree = ttk.Treeview(left, columns=f_cols, show="tree headings", selectmode="browse")
        files_tree.heading("#0", text=t("sed_col_place"))
        files_tree.column("#0", width=110)
        for col, width in zip(f_cols, (180, 60, 70)):
            files_tree.heading(col, text=t("sed_col_" + col))
            files_tree.column(col, width=width, anchor="w" if col == "file" else "center")
        files_tree.pack(fill="both", expand=True)
        lbtn = ttk.Frame(left)
        lbtn.pack(fill="x", pady=(4, 0))
        doc_label = tk.StringVar(value=t("sed_pick_file"))
        ttk.Label(right, textvariable=doc_label, wraplength=880, justify="left").pack(anchor="w")
        bar = ttk.Frame(right)
        bar.pack(fill="x", pady=(4, 0))
        ttk.Label(bar, text=t("sed_find")).pack(side="left")
        v_query = tk.StringVar()
        q_entry = ttk.Entry(bar, textvariable=v_query, width=22)
        q_entry.pack(side="left", padx=(4, 6), fill="x", expand=True)
        v_repl = tk.StringVar()
        v_htype = tk.StringVar(value="auto")
        htype_box = ttk.Combobox(bar, textvariable=v_htype, values=list(save_editor.HEX_TYPES), state="readonly",
                                 width=7)
        bar2 = ttk.Frame(right)
        bar2.pack(fill="x", pady=(2, 0))
        bar3 = ttk.Frame(right)
        bar3.pack(fill="x", pady=(2, 0))
        ttk.Label(bar3, text=t("sed_replace_with")).pack(side="left")
        ttk.Entry(bar3, textvariable=v_repl).pack(side="left", padx=(4, 6), fill="x", expand=True)
        for n in ("case", "regex", "keys", "values", "whole"):
            ttk.Checkbutton(bar2, text=t("sed_opt_" + n), variable=v_bool[n],
                            command=lambda: refresh()).pack(side="left", padx=(0, 10))
        e_cols = ("path", "kind", "value")
        entries_tree = ttk.Treeview(right, columns=e_cols, show="headings", selectmode="extended")
        for col, width in zip(e_cols, (360, 70, 440)):
            entries_tree.heading(col, text=t("sed_col_" + col))
            entries_tree.column(col, width=width, anchor="center" if col == "kind" else "w")
        ysb = ttk.Scrollbar(right, orient="vertical", command=entries_tree.yview)
        entries_tree.configure(yscrollcommand=ysb.set)
        ysb.pack(side="right", fill="y", pady=(4, 0))
        entries_tree.pack(fill="both", expand=True, pady=(4, 0))
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=1220,
                  justify="left").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        SHOW_MAX = 20000
        state: dict = {"files": {}, "doc": None, "shown": [], "hits": None, "full_done": False}

        def when(stamp: float) -> str:
            return time.strftime("%d.%m.%Y %H:%M", time.localtime(stamp)) if stamp else "–"

        # ---- files
        def load_files() -> None:
            opts = apply_options()
            files_tree.delete(*files_tree.get_children())
            state["files"] = {}
            items = save_editor.list_files(save, opts) if save is not None else []
            groups: dict[str, str] = {}
            for i, f in enumerate(items):
                g = groups.get(f.root)
                if g is None:
                    g = files_tree.insert("", "end", text=f.root, open=True)
                    groups[f.root] = g
                iid = files_tree.insert(g, "end", text="", values=(f.rel, f.fmt or "?", storage.human_size(f.size)))
                state["files"][iid] = ("file", f.path)
            if save is not None and opts.registry and getattr(save, "registry", None):
                if save_editor.registry_backend() is not None:
                    g = files_tree.insert("", "end", text=t("lud_kind_registry"), open=True)
                    for key in save.registry:
                        iid = files_tree.insert(g, "end", text="", values=(key.key, "registry", ""))
                        state["files"][iid] = ("registry", key.key)
            if file is not None:
                g = files_tree.insert("", "end", text=t("sed_other_file"), open=True)
                iid = files_tree.insert(g, "end", text="", values=(str(file), save_editor.guess_format(file, opts),
                                                                  storage.human_size(file.stat().st_size)
                                                                  if file.exists() else ""))
                state["files"][iid] = ("file", file)
            if not state["files"]:
                status.set(t("sed_no_files"))
            else:
                status.set(t("sed_files", n=len(items)))

        def confirm_discard() -> bool:
            doc = state["doc"]
            if doc is None or not doc.dirty:
                return True
            return messagebox.askyesno(t("sed_title", name=title), t("sed_discard", n=len(doc.changes)), parent=win)

        def open_item(kind: str, target, fmt: str = "") -> None:
            if not confirm_discard():
                return
            opts = apply_options()
            try:
                if kind == "registry":
                    doc = save_editor.open_registry(target, opts)
                else:
                    doc = save_editor.open_file(Path(target), opts, fmt=fmt)
            except (OSError, save_editor.EditorError) as exc:
                messagebox.showwarning(t("sed_title", name=title), t("sed_open_failed", detail=str(exc)), parent=win)
                return
            if locked:
                doc.readonly = True
            state["doc"] = doc
            state["hits"] = None
            if doc.fmt == "hex":
                htype_box.pack(side="left", padx=(0, 6), before=search_btn)
            else:
                htype_box.pack_forget()
            refresh()
            describe()

        def describe() -> None:
            doc = state["doc"]
            if doc is None:
                doc_label.set(t("sed_pick_file"))
                return
            name = doc.label or str(doc.path)
            bits = [t("sed_fmt_" + doc.fmt)]
            if doc.wrap:
                bits.append(t("sed_packed", how=doc.wrap))
            if doc.readonly:
                bits.append(t("sed_readonly"))
            if doc.dirty:
                bits.append(t("sed_unsaved", n=len(doc.changes)))
            doc_label.set(f"{name}\n" + " · ".join(bits))

        def on_file(_event=None) -> None:
            sel = files_tree.selection()
            if sel and sel[0] in state["files"]:
                kind, target = state["files"][sel[0]]
                open_item(kind, target)
        files_tree.bind("<<TreeviewSelect>>", on_file)

        # ---- entries
        def refresh() -> None:
            doc = state["doc"]
            entries_tree.delete(*entries_tree.get_children())
            state["shown"] = []
            if doc is None:
                return
            if state["hits"] is not None:
                for i, (off, label, raw) in enumerate(state["hits"][:SHOW_MAX]):
                    entries_tree.insert("", "end", iid=f"h{i}", values=(f"{off:08X}", label, raw.hex(" ")))
                return
            opts = apply_options()
            entries = doc.entries()
            query = v_query.get()
            if query and doc.fmt != "hex":
                try:
                    entries = [m.entry for m in save_editor.search(entries, query, opts)]
                except save_editor.EditorError as exc:
                    status.set(t("sed_bad_query", detail=str(exc)))
                    return
            state["shown"] = entries[:SHOW_MAX]
            for i, e in enumerate(state["shown"]):
                if doc.fmt == "hex":
                    ascii_ = "".join(chr(b) if 32 <= b < 127 else "." for b in e.value)
                    shown = f"{e.text()}   {ascii_}"
                else:
                    shown = e.text()
                    if len(shown) > 300:
                        shown = shown[:300] + "…"
                entries_tree.insert("", "end", iid=str(i), values=(e.path, e.kind, shown.replace("\n", "⏎")))
            extra = t("sed_shown_max", n=SHOW_MAX) if len(entries) > SHOW_MAX else ""
            status.set(t("sed_entries", n=len(entries)) + (" " + extra if extra else ""))

        def edit_dialog(entry: "save_editor.Entry") -> None:
            doc = state["doc"]
            if doc is None:
                return
            if doc.readonly or not entry.editable:
                status.set(t("sed_not_editable"))
                return
            dlg = tk.Toplevel(win)
            dlg.title(t("sed_edit_title"))
            dlg.transient(win)
            body = ttk.Frame(dlg, padding=10)
            body.pack(fill="both", expand=True)
            ttk.Label(body, text=entry.path, wraplength=640).pack(anchor="w")
            ttk.Label(body, text=t("sed_old_value", value=entry.text()[:500]), style="Muted.TLabel",
                      wraplength=640).pack(anchor="w", pady=(2, 6))
            multi = entry.kind in ("str", "bytes") and (len(entry.text()) > 60 or "\n" in entry.text())
            if multi:
                txt = tk.Text(body, width=80, height=10, wrap="word")
                txt.insert("1.0", entry.text())
                txt.pack(fill="both", expand=True)
                get_text = lambda: txt.get("1.0", "end-1c")  # noqa: E731
            else:
                v_new = tk.StringVar(value=entry.text())
                ent = ttk.Entry(body, textvariable=v_new, width=70)
                ent.pack(fill="x")
                ent.focus_set()
                ent.select_range(0, "end")
                get_text = v_new.get
            row = ttk.Frame(body)
            row.pack(fill="x", pady=(6, 0))
            ttk.Label(row, text=t("sed_col_kind")).pack(side="left")
            v_kind = tk.StringVar(value=entry.kind)
            ttk.Combobox(row, textvariable=v_kind, values=list(save_editor.KINDS), width=8,
                         state="readonly" if not doc.options.keep_types else "disabled").pack(side="left", padx=(4, 0))
            decoded = save_editor.b64_view(entry.text()) if entry.kind == "str" else None
            if decoded:
                ttk.Label(body, text=t("sed_base64", text=decoded[:400]), style="Muted.TLabel",
                          wraplength=640, justify="left").pack(anchor="w", pady=(6, 0))
            err = tk.StringVar(value="")
            ttk.Label(body, textvariable=err, foreground="#ff7b72").pack(anchor="w")

            def ok(_e=None) -> None:
                try:
                    kind = v_kind.get() if v_kind.get() != entry.kind else None
                    doc.set(entry, get_text(), kind)
                except save_editor.EditorError as exc:
                    err.set(t("sed_bad_value", detail=str(exc)))
                    return
                dlg.destroy()
                refresh()
                describe()
            btns = ttk.Frame(body)
            btns.pack(fill="x", pady=(8, 0))
            ttk.Button(btns, text="OK", style="Accent.TButton", command=ok).pack(side="right")
            ttk.Button(btns, text=t("sed_cancel"), command=dlg.destroy).pack(side="right", padx=(0, 6))
            if not multi:
                dlg.bind("<Return>", ok)
            dlg.bind("<Escape>", lambda _e: dlg.destroy())

        def hex_hit_dialog(hit: tuple) -> None:
            doc = state["doc"]
            off, label, raw = hit
            if label in ("utf8", "utf16", "hex"):
                new = simpledialog.askstring(t("sed_edit_title"), t("sed_hex_new_text", off=f"{off:08X}"),
                                             parent=win)
                if new is None:
                    return
                enc = dict(save_editor.encode_needle(new, label, doc.options.endian))[label]
                if len(enc) != len(raw):
                    status.set(t("sed_same_length", n=len(raw)))
                    return
                doc.patch(off, enc)
            else:
                new = simpledialog.askstring(t("sed_edit_title"), t("sed_hex_new_value", off=f"{off:08X}", kind=label),
                                             parent=win)
                if new is None:
                    return
                try:
                    save_editor.hex_replace(doc, off, label, new)
                except (save_editor.EditorError, ValueError) as exc:
                    status.set(t("sed_bad_value", detail=str(exc)))
                    return
            status.set(t("sed_hex_patched", off=f"{off:08X}"))
            describe()

        def on_entry(_event=None) -> None:
            sel = entries_tree.selection()
            if not sel:
                return
            if sel[0].startswith("h"):
                hex_hit_dialog(state["hits"][int(sel[0][1:])])
                return
            edit_dialog(state["shown"][int(sel[0])])
        entries_tree.bind("<Double-1>", on_entry)
        entries_tree.bind("<Return>", on_entry)
        entries_tree.sed_edit = on_entry  # type: ignore[attr-defined]  # (tests)

        def do_search() -> None:
            doc = state["doc"]
            if doc is None:
                return
            if doc.fmt == "hex" and v_query.get().strip():
                try:
                    state["hits"] = save_editor.hex_search(doc, v_query.get(), v_htype.get())
                except (save_editor.EditorError, ValueError) as exc:
                    status.set(t("sed_bad_query", detail=str(exc)))
                    return
                refresh()
                status.set(t("sed_hex_hits", n=len(state["hits"])))
                return
            state["hits"] = None
            refresh()

        def replace_selected() -> None:
            doc = state["doc"]
            if doc is None or doc.fmt == "hex":
                return
            opts = apply_options()
            n, errors = 0, []
            for iid in entries_tree.selection():
                if iid.startswith("h"):
                    continue
                e = state["shown"][int(iid)]
                text = save_editor.replace_text(e.text(), v_query.get(), v_repl.get(), opts) if v_query.get() \
                    else v_repl.get()
                try:
                    doc.set(e, text)
                    n += 1
                except save_editor.EditorError as exc:
                    errors.append(f"{e.path}: {exc}")
            refresh()
            describe()
            status.set(t("sed_replaced", n=n) + (" " + t("sed_errors", detail="; ".join(errors[:5])) if errors else ""))

        def replace_all() -> None:
            doc = state["doc"]
            if doc is None or doc.fmt == "hex" or not v_query.get():
                return
            opts = apply_options()
            n, errors = save_editor.replace_all(doc, v_query.get(), v_repl.get(), opts)
            refresh()
            describe()
            status.set(t("sed_replaced", n=n) + (" " + t("sed_errors", detail="; ".join(errors[:5])) if errors else ""))

        search_btn = ttk.Button(bar, text=t("sed_find_btn"), command=do_search)
        search_btn.pack(side="left")
        ttk.Button(bar3, text=t("sed_replace_sel"), command=replace_selected).pack(side="left")
        ttk.Button(bar3, text=t("sed_replace_all"), command=replace_all).pack(side="left", padx=(6, 0))
        q_entry.bind("<Return>", lambda _e: do_search())

        # ---- saving
        def do_save() -> None:
            doc = state["doc"]
            if doc is None or not doc.dirty:
                status.set(t("sed_nothing"))
                return
            opts = apply_options()
            if opts.confirm and not messagebox.askyesno(
                    t("sed_title", name=title),
                    t("sed_confirm", n=len(doc.changes), changes=save_editor.describe_changes(doc, 25)), parent=win):
                return
            if opts.full_backup and save is not None and not state["full_done"]:
                try:
                    savegames.backup(save, self._savegame_dir(), tag="before-edit", keep=st.savegame_keep)
                    state["full_done"] = True
                except (OSError, savegames.TooBigError) as exc:
                    self.log(t("save_backup_failed", name=title, appid=appid, detail=str(exc)))
            n = len(doc.changes)
            try:
                made = doc.save(self._save_editor_root(), appid=appid)
            except save_editor.ChangedOnDisk:
                messagebox.showwarning(t("sed_title", name=title), t("sed_changed_on_disk"), parent=win)
                return
            except (OSError, sqlite3.Error, save_editor.EditorError) as exc:
                messagebox.showerror(t("sed_title", name=title), t("sed_save_failed", detail=str(exc)), parent=win)
                return
            msg = t("sed_saved", n=n, name=doc.label or doc.path.name, backup=str(made or "–"))
            self.log(msg)
            status.set(msg)
            refresh()
            describe()

        def undo_last() -> None:
            doc = state["doc"]
            if doc is None or doc.path is None:
                status.set(t("sed_pick_file"))
                return
            if not messagebox.askyesno(t("sed_title", name=title), t("sed_undo_confirm"), parent=win):
                return
            try:
                done = save_editor.restore_last(self._save_editor_root(), doc.path, appid)
            except (OSError, save_editor.EditorError) as exc:
                status.set(t("sed_save_failed", detail=str(exc)))
                return
            if done is None:
                status.set(t("sed_no_backup"))
                return
            doc.changes.clear()
            self.log(t("sed_undone", name=doc.path.name))
            open_item("file", doc.path, doc.fmt if doc.fmt == "hex" else "")
            status.set(t("sed_undone", name=doc.path.name))

        def open_hex() -> None:
            doc = state["doc"]
            if doc is not None and doc.path is not None:
                open_item("file", doc.path, "hex")

        def open_other() -> None:
            path = filedialog.askopenfilename(parent=win, title=t("sed_open_other"))
            if path:
                nonlocal file
                file = Path(path)
                load_files()
                open_item("file", file)

        def open_backups() -> None:
            folder = self._save_editor_root() / (str(appid) if appid else "files")
            folder.mkdir(parents=True, exist_ok=True)
            self._open_path(folder)

        def reload_doc() -> None:
            doc = state["doc"]
            if doc is None:
                return
            if doc.path is not None:
                open_item("file", doc.path, doc.fmt if doc.fmt == "hex" else "")
            else:
                open_item("registry", doc.key)

        ttk.Button(lbtn, text=t("sed_open_other"), command=open_other).pack(side="left")
        ttk.Button(lbtn, text=t("save_reload"), command=load_files).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("sed_save_btn"), style="Accent.TButton", command=do_save).pack(side="left")
        ttk.Button(buttons, text=t("sed_undo_btn"), command=undo_last).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("sed_hex_btn"), command=open_hex).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("sed_reload_btn"), command=reload_doc).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("sed_backups_btn"), command=open_backups).pack(side="left", padx=(6, 0))

        def close() -> None:
            if not confirm_discard():
                return
            apply_options()
            win.destroy()
        ttk.Button(buttons, text=t("free_skipped_close"), command=close).pack(side="right")
        button_rows.wrap(buttons)
        win.protocol("WM_DELETE_WINDOW", close)
        load_files()
        if file is not None and save is None:
            open_item("file", file)

    # -- Wishlist and deal alarm (E) -------------------------------------------
    def _wishlist_steam_id(self) -> str:
        from .library import detect_local_steam_id, find_steam_folder
        sid = self.settings.steam_id.strip()
        if sid.isdigit():
            return sid
        try:
            return detect_local_steam_id(find_steam_folder(self.settings.steam_path))
        except Exception:  # noqa: BLE001
            return ""

    def _maybe_run_wishlist_check(self) -> None:
        s = self.settings
        if s.wishlist_check_hours <= 0 or getattr(self, "_wishlist_busy", False) or self._stop_holds("scans"):
            return
        last = getattr(self, "_wishlist_last_check", None)
        if last is None:
            last = self._wishlist_last_check = wishlist.load_last_check(cfg.DATA_DIR / wishlist.ALERTS_FILE)
        if wishlist.is_due(last, s.wishlist_check_hours):
            self._run_wishlist_check(manual=False)

    def _run_wishlist_check(self, manual: bool = False, on_done=None) -> None:
        """Reads wishlist + prices in the background, logs new deals; ``on_done(items, deals, error)`` in the UI."""
        if getattr(self, "_wishlist_busy", False):
            return
        s = self.settings
        sid = self._wishlist_steam_id()
        t = self.t
        if not sid:
            if on_done:
                on_done([], [], t("wish_no_steamid"))
            return
        self._wishlist_busy = True
        country = s.wishlist_country or wishlist.default_country()
        language = steam_language(self.t.language)
        min_discount, max_price = s.wishlist_min_discount, s.wishlist_max_price
        alerts_path = cfg.DATA_DIR / wishlist.ALERTS_FILE

        def work() -> None:
            items: list = []
            deals: list = []
            error = ""
            now = time.time()
            wish = wishlist.fetch_wishlist(sid, s.api_key)
            if wish is None:
                error = t("wish_error")
            elif not wish:
                error = t("wish_empty")
            else:
                prices = wishlist.fetch_prices([w.appid for w in wish], country, language)
                items = wishlist.sort_items(wishlist.merge(wish, prices))
                kept.save_wishlist(sid, items)
                reported = wishlist.load_alerts(alerts_path)
                deals, updated = wishlist.new_deals(items, reported, min_discount, max_price)
                try:
                    wishlist.save_alerts(alerts_path, updated, now)
                except OSError:
                    pass
            self._wishlist_last_check = now

            def done() -> None:
                self._wishlist_busy = False
                if items:
                    on_sale = sum(1 for i in items if i.on_sale)
                    self._append(t("wish_checked", total=len(items), sale=on_sale, new=len(deals)), component="wishlist")
                for d in deals[:25]:
                    self._append(t("wish_deal", name=d.display_name, pct=d.discount_pct, price=d.price_text,
                                   was=d.original_text or "–"), level=LVL_WARN, component="wishlist")
                if error and manual:
                    self._append(error, component="wishlist")
                if on_done:
                    on_done(items, deals, error)
            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def _open_wishlist(self) -> None:
        """Window: wishlist with current prices, deal alarm settings and a check button."""
        t = self.t
        old = getattr(self, "_wish_win", None)
        if old is not None:
            try:
                old.lift()
                return
            except tk.TclError:
                pass
        s = self.settings
        win = tk.Toplevel(self.root)
        self._wish_win = win
        win.title(t("wish_title"))
        win.geometry("900x620")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("wish_hint"), style="Muted.TLabel", wraplength=860,
                  justify="left").pack(anchor="w", pady=(0, 6))
        opts = ttk.Frame(frame)
        opts.pack(fill="x", pady=(0, 6))
        v_hours = tk.StringVar(value=str(s.wishlist_check_hours))
        v_disc = tk.StringVar(value=str(s.wishlist_min_discount))
        v_price = tk.StringVar(value=(f"{s.wishlist_max_price:g}" if s.wishlist_max_price else "0"))
        v_cc = tk.StringVar(value=s.wishlist_country)
        ttk.Label(opts, text=t("wish_every")).pack(side="left")
        ttk.Spinbox(opts, from_=0, to=wishlist.HOURS_MAX, width=5, textvariable=v_hours).pack(side="left", padx=(4, 2))
        ttk.Label(opts, text=t("wish_hours_off")).pack(side="left", padx=(0, 12))
        ttk.Label(opts, text=t("wish_min_discount")).pack(side="left")
        ttk.Spinbox(opts, from_=0, to=100, increment=5, width=5, textvariable=v_disc).pack(side="left", padx=(4, 12))
        ttk.Label(opts, text=t("wish_max_price")).pack(side="left")
        ttk.Entry(opts, textvariable=v_price, width=7).pack(side="left", padx=(4, 12))
        ttk.Label(opts, text=t("wish_country")).pack(side="left")
        ttk.Entry(opts, textvariable=v_cc, width=4).pack(side="left", padx=(4, 0))
        ttk.Label(opts, text=f"({wishlist.default_country()})", style="Muted.TLabel").pack(side="left", padx=(4, 0))
        cols = ("name", "price", "was", "discount", "ends")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="browse")
        for col, width in zip(cols, (420, 100, 100, 80, 150)):
            tree.heading(col, text=t(f"wish_col_{col}"))
            tree.column(col, width=width, anchor="w" if col == "name" else "center")
        tree.tag_configure("deal", foreground=GREEN)
        tree.pack(fill="both", expand=True)
        status = tk.StringVar(value=t("wish_press_check"))
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=860,
                  justify="left").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        urls: dict[str, str] = {}

        def save_opts() -> None:
            s.wishlist_check_hours = wishlist.normalize_hours(v_hours.get())
            s.wishlist_min_discount = wishlist.normalize_discount(v_disc.get())
            s.wishlist_max_price = wishlist.normalize_price(v_price.get())
            s.wishlist_country = wishlist.normalize_country(v_cc.get())
            v_cc.set(s.wishlist_country)
            try:
                self._save_settings(s)
            except OSError:
                pass

        def fill(items, deals, error) -> None:
            if not win.winfo_exists():
                return
            btn_check.state(["!disabled"])
            tree.delete(*tree.get_children())
            urls.clear()
            for item in items:
                iid = str(item.appid)
                urls[iid] = item.url
                ends = time.strftime("%d.%m. %H:%M", time.localtime(item.discount_end)) if item.discount_end else ""
                deal = wishlist.is_deal(item, s.wishlist_min_discount, s.wishlist_max_price)
                tree.insert("", "end", iid=iid, tags=("deal",) if deal else (),
                            values=(item.display_name, item.price_text,
                                    item.original_text if item.on_sale else "",
                                    f"-{item.discount_pct} %" if item.on_sale else "", ends))
            if error:
                status.set(error)
            else:
                status.set(t("wish_checked", total=len(items), sale=sum(1 for i in items if i.on_sale), new=len(deals)))

        def show_kept(found: kept.Wishes) -> None:      # v4.5.7: until "Check now" is pressed
            if win.winfo_exists() and not tree.get_children() and not btn_check.instate(["disabled"]):
                fill(wishlist.sort_items(found.items), [], "")
                status.set(t("kept_from", age=cache_manager.age_text(found.fetched)))

        def read_kept() -> None:
            found = kept.load_wishlist(kept.owner(s))
            if found.items:
                self.events.put(("call", lambda: show_kept(found)))

        threading.Thread(target=read_kept, name="kept-wishlist", daemon=True).start()

        def check() -> None:
            save_opts()
            btn_check.state(["disabled"])
            status.set(t("wish_loading"))
            self._run_wishlist_check(manual=True, on_done=fill)

        def open_store(_event=None) -> None:
            sel = tree.selection()
            if sel and sel[0] in urls:
                webbrowser.open(urls[sel[0]])

        def close() -> None:
            save_opts()
            self._wish_win = None
            win.destroy()

        btn_check = ttk.Button(buttons, text=t("wish_check_now"), style="Accent.TButton", command=check)
        btn_check.pack(side="left")
        ttk.Button(buttons, text=t("wish_open_store"), command=open_store).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("free_skipped_close"), command=close).pack(side="right")
        button_rows.wrap(buttons)
        tree.bind("<Double-1>", open_store)
        win.protocol("WM_DELETE_WINDOW", close)

    def _open_key_redeem(self) -> None:
        """Window: paste text, every Steam key in it is redeemed one after another."""
        t = self.t
        self._sync_free_vars_to_settings()
        s = self.settings
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        if not session.is_configured:
            messagebox.showwarning(t("title"), t("free_need_cookies"))
            return
        old = getattr(self, "_keys_win", None)
        if old is not None:
            try:
                old.lift()
                return
            except tk.TclError:
                pass
        win = tk.Toplevel(self.root)
        self._keys_win = win
        win.title(t("keys_title"))
        win.geometry("820x600")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("keys_hint"), style="Muted.TLabel", wraplength=780,
                  justify="left").pack(anchor="w", pady=(0, 6))
        text = tk.Text(frame, height=7, wrap="word", bg=CARD, fg=TEXT, insertbackground=TEXT,
                       bd=0, highlightthickness=0, padx=8, pady=6)
        text.pack(fill="x")
        found = tk.StringVar(value=t("keys_found", n=0))
        ttk.Label(frame, textvariable=found, style="Muted.TLabel").pack(anchor="w", pady=(4, 6))
        cols = ("key", "state", "title")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="none")
        for col, width in zip(cols, (210, 170, 400)):
            tree.heading(col, text=t(f"keys_col_{col}"))
            tree.column(col, width=width, anchor="w")
        tree.pack(fill="both", expand=True)
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=780,
                  justify="left").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        state: dict = {"busy": False, "stop": False}

        def keys_now() -> list[str]:
            return key_redeem.extract_keys(text.get("1.0", "end"))

        def refresh_found(*_args) -> None:
            found.set(t("keys_found", n=len(keys_now())))

        def show(result: "key_redeem.RedeemResult") -> None:
            label = t(f"keys_state_{result.state}")
            title = result.title or result.detail
            iid = result.key
            if tree.exists(iid):
                tree.item(iid, values=(result.key, label, title))
            else:
                tree.insert("", "end", iid=iid, values=(result.key, label, title))

        def start() -> None:
            keys = keys_now()
            if not keys or state["busy"]:
                return
            if not messagebox.askyesno(t("keys_title"), t("keys_confirm", n=len(keys)), parent=win):
                return
            state["busy"], state["stop"] = True, False
            tree.delete(*tree.get_children())
            for key in keys:
                show(key_redeem.RedeemResult(key, key_redeem.STATE_WAITING))
            btn_start.state(["disabled"])
            btn_stop.state(["!disabled"])
            status.set(t("keys_running"))

            def work() -> None:
                def on_result(result) -> None:
                    self.events.put(("call", lambda r=result: show(r) if win.winfo_exists() else None))
                    if result.state != key_redeem.STATE_WAITING:
                        self.log(f"Key {key_redeem.mask(result.key)}: {result.state} {result.title or result.detail}")

                results = key_redeem.redeem_all(keys, lambda k: key_redeem.redeem_key(k, session),
                                                on_result=on_result, should_stop=lambda: state["stop"])
                try:
                    key_redeem.append_history(cfg.DATA_DIR, results)
                except OSError:
                    pass

                def done() -> None:
                    state["busy"] = False
                    if not win.winfo_exists():
                        return
                    counts = key_redeem.summary(results)
                    msg = t("keys_done", ok=counts.get(key_redeem.STATE_REDEEMED, 0),
                            owned=counts.get(key_redeem.STATE_OWNED, 0),
                            waiting=counts.get(key_redeem.STATE_WAITING, 0))
                    if counts.get(key_redeem.STATE_RATE_LIMIT):
                        msg += " " + t("keys_rate_limited")
                    if counts.get(key_redeem.STATE_AUTH):
                        msg += " " + t("free_need_cookies")
                    status.set(msg)
                    btn_start.state(["!disabled"])
                    btn_stop.state(["disabled"])
                self.events.put(("call", done))
            threading.Thread(target=work, daemon=True).start()

        def stop() -> None:
            state["stop"] = True
            btn_stop.state(["disabled"])

        def close() -> None:
            state["stop"] = True
            self._keys_win = None
            win.destroy()

        self._stop_tools["keys"] = (stop, lambda: state["busy"])        # v4.4.0
        btn_start = ttk.Button(buttons, text=t("keys_start"), style="Accent.TButton", command=start)
        btn_start.pack(side="left")
        btn_stop = ttk.Button(buttons, text=t("cards_stop"), command=stop)
        btn_stop.pack(side="left", padx=(6, 0))
        btn_stop.state(["disabled"])
        ttk.Button(buttons, text=t("free_skipped_close"), command=close).pack(side="right")
        button_rows.wrap(buttons)
        text.bind("<KeyRelease>", refresh_found)
        text.bind("<<Paste>>", lambda e: win.after(50, refresh_found))
        win.protocol("WM_DELETE_WINDOW", close)
        text.focus_set()

    # -- Clean up free licenses (#14) ----------------------------------------
    def _open_license_cleanup(self) -> None:
        """Window listing the account's free licenses; removes only what the person picks."""
        t = self.t
        self._sync_free_vars_to_settings()
        s = self.settings
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        if not session.is_configured:
            messagebox.showwarning(t("title"), t("free_need_cookies"))
            return
        win = tk.Toplevel(self.root)
        win.title(t("lic_title"))
        win.geometry("860x560")
        win.transient(self.root)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("lic_hint"), style="Muted.TLabel", wraplength=820,
                  justify="left").pack(anchor="w", pady=(0, 6))
        top = ttk.Frame(frame)
        top.pack(fill="x", pady=(0, 6))
        search = tk.StringVar(value="")
        only_claimed = tk.BooleanVar(value=True)
        ttk.Label(top, text=t("free_search_term")).pack(side="left")
        ttk.Entry(top, textvariable=search, width=28).pack(side="left", padx=(4, 10))
        ttk.Checkbutton(top, text=t("lic_only_claimed"), variable=only_claimed,
                        command=lambda: fill()).pack(side="left")
        kind_keys = (license_cleanup.FILTER_ALL,) + license_cleanup.KINDS
        kind_names = [t(f"lic_kind_{k}") for k in kind_keys]
        kind_var = tk.StringVar(value=kind_names[0])
        ttk.Label(top, text=t("lic_filter_kind")).pack(side="left", padx=(10, 0))
        kind_box = ttk.Combobox(top, textvariable=kind_var, values=kind_names, state="readonly", width=16)
        kind_box.pack(side="left", padx=(4, 0))
        kind_box.bind("<<ComboboxSelected>>", lambda _e: fill())
        protect = tk.BooleanVar(value=True)
        ttk.Checkbutton(top, text=t("lic_protect"), variable=protect,
                        command=lambda: fill()).pack(side="left", padx=(10, 0))
        cols = ("name", "packageid", "kind", "ach", "acquired", "app")
        tree = ttk.Treeview(frame, columns=cols, show="headings", selectmode="extended")
        tree.tag_configure("protected", foreground="#7a8794")
        for col, width in zip(cols, (360, 90, 110, 100, 120, 100)):
            tree.heading(col, text=t(f"lic_col_{col}"))
            tree.column(col, width=width, anchor="w" if col == "name" else "center")
        tree.pack(fill="both", expand=True)
        status = tk.StringVar(value=t("lic_loading"))
        ttk.Label(frame, textvariable=status, style="Muted.TLabel").pack(anchor="w", pady=(6, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(6, 0))
        state = {"all": [], "busy": False}

        def fill() -> None:
            tree.delete(*tree.get_children())
            kind = kind_keys[kind_names.index(kind_var.get())] if kind_var.get() in kind_names else "all"
            shown = license_cleanup.filter_licenses(state["all"], search.get(), only_claimed.get(), kind)
            for lic in shown:
                ach = "?" if lic.achievements is None else ("✓" if lic.achievements else "–")
                tree.insert("", "end", iid=str(lic.packageid), values=(
                    lic.name, lic.packageid, t(f"lic_kind_{lic.kind}"), ach, lic.acquired,
                    "✓" if lic.claimed_by_app else ""),
                    tags=("protected",) if lic.protected(protect.get()) else ())
            if not state["busy"]:
                status.set(t("lic_count", shown=len(shown), total=len(state["all"])))

        search.trace_add("write", lambda *_: fill())

        def load() -> None:
            state["busy"] = True
            status.set(t("lic_loading"))

            def work() -> None:
                try:
                    lics = license_cleanup.fetch_free_licenses(session)
                    err = None if lics is not None else t("free_auth_failed")
                    if lics:
                        self.events.put(("call", lambda: status.set(t("lic_kinds_loading"))))
                        license_cleanup.apply_kinds(lics, cfg.CACHE_DIR)
                except Exception as exc:  # network errors are shown in the window
                    lics, err = None, str(exc)
                with self._claimed_lock:
                    hist = load_claimed(cfg.CLAIMED_FREE_FILE)

                def done() -> None:
                    if not win.winfo_exists():
                        return
                    state["busy"] = False
                    if lics is None:
                        status.set(t("lic_error", error=err))
                        return
                    state["all"] = license_cleanup.mark_claimed(lics, hist.subids)
                    fill()
                self.events.put(("call", done))
            threading.Thread(target=work, daemon=True).start()

        def remove_selected() -> None:
            if state["busy"]:
                return
            selected = [lic for lic in state["all"] if str(lic.packageid) in set(tree.selection())]
            if not selected:
                messagebox.showinfo(t("title"), t("lic_pick_first"), parent=win)
                return
            picked = license_cleanup.removable(selected, protect.get())
            skipped = len(selected) - len(picked)
            if not picked:
                messagebox.showinfo(t("title"), t("lic_all_protected"), parent=win)
                return
            if skipped:
                self.log(t("lic_protected_skipped", n=skipped))
            names = "\n".join(f"• {lic.name}" for lic in picked[:12])
            if len(picked) > 12:
                names += "\n…"
            if skipped:
                names += "\n\n" + t("lic_protected_skipped", n=skipped)
            if not messagebox.askyesno(t("title"), t("lic_confirm", n=len(picked), names=names), parent=win):
                return
            state["busy"], state["stop"] = True, False

            def halt() -> None:
                state["stop"] = True

            self._stop_tools["licences"] = (halt, lambda: state["busy"])        # v4.4.0

            def work() -> None:
                removed: list[int] = []
                for i, lic in enumerate(picked, 1):
                    if state["stop"]:
                        break
                    self.events.put(("call", lambda i=i, lic=lic: status.set(
                        t("lic_removing", i=i, n=len(picked), name=lic.name))))
                    result, detail = license_cleanup.remove_free_license(lic.packageid, session)
                    if result == license_cleanup.REMOVE_OK:
                        removed.append(lic.packageid)
                        self.log(t("lic_removed_one", name=lic.name, id=lic.packageid))
                    else:
                        self.log(t("lic_failed_one", name=lic.name, id=lic.packageid, detail=detail))
                        if result == license_cleanup.REMOVE_AUTH:
                            break
                    if i < len(picked):
                        time.sleep(license_cleanup.REMOVE_DELAY_SECONDS)

                def done() -> None:
                    state["busy"] = False
                    state["all"] = [lic for lic in state["all"] if lic.packageid not in removed]
                    msg = t("lic_done", removed=len(removed), n=len(picked))
                    self._append(msg)
                    self._invalidate_owned_cache()
                    if win.winfo_exists():
                        fill()
                        status.set(msg)
                self.events.put(("call", done))
            threading.Thread(target=work, daemon=True).start()

        ttk.Button(buttons, text=t("lic_remove"), command=remove_selected).pack(side="left")
        ttk.Button(buttons, text=t("lic_reload"), command=load).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("free_skipped_close"), command=win.destroy).pack(side="right")
        button_rows.wrap(buttons)
        load()

    # -- Watcher mode for giveaways (#13) -------------------------------------
    def _on_free_watch_changed(self) -> None:
        before = self.settings.free_watch_hours
        self._sync_free_vars_to_settings()
        try:
            self._save_settings(self.settings)
        except OSError:
            pass
        if self.settings.free_watch_hours != before:
            if self.settings.free_watch_hours > 0:
                self._append(self.t("free_watch_on", hours=self.settings.free_watch_hours))
            else:
                self._append(self.t("free_watch_off"))
        self._update_free_watch_status()

    def _update_free_watch_status(self) -> None:
        if "free_watch_status" not in self.vars:
            return
        hours = self.settings.free_watch_hours
        st = self._free_watch_state
        if self._free_watch_busy:
            text = self.t("free_watch_checking")
        elif hours <= 0:
            text = self.t("free_watch_status_off")
        else:
            nxt = st.next_check_at(hours)
            when = time.strftime("%H:%M", time.localtime(nxt)) if nxt > time.time() else self.t("free_watch_soon")
            text = self.t("free_watch_status_next", when=when)
        if st.last_check > 0:
            text += "  ·  " + self.t("free_watch_last",
                                      when=time.strftime("%d.%m. %H:%M", time.localtime(st.last_check)))
        self.vars["free_watch_status"].set(text)

    def _maybe_run_free_watch(self) -> None:
        hours = self.settings.free_watch_hours
        if hours <= 0 or self._free_watch_busy or self.pipeline_active or self._account_busy or self._stop_holds("free"):
            return
        if self._free_watch_state.is_due(hours):
            # v3.9.4: you are playing – look again in a minute instead of claiming now
            now = time.monotonic()
            if now < self._ff_watch_after:
                return
            if self.settings.free_watch_claim and self._ff_playing_now():
                self._ff_watch_after = now + 60.0
                return
            self._run_free_watch(manual=False)

    def _run_free_watch(self, manual: bool = False, found: Optional[list[FreeItem]] = None) -> None:
        """Ask Steam for current giveaways and claim the new ones (in the background).

        ``found``: add these finds of the live listener instead of asking for giveaways.
        """
        if self._free_watch_busy:
            return
        if self.pipeline_active and manual:
            messagebox.showinfo(self.t("title"), self.t("busy_free"))
            return
        if manual:
            self._sync_free_vars_to_settings()
        s = self.settings
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        claim = (bool(s.free_watch_claim) or found is not None) and session.is_configured
        owned_apps, _owned_subs, _hist = self._owned_sets_fast()
        owned_apps = set(owned_apps)
        self._free_watch_busy = True
        go_on = self._unless_stopped("free", lambda: True)     # v4.4.0: "Stop everything" ends it between two packages
        self._update_free_watch_status()
        t = self.t

        def ui(fn) -> None:
            self.events.put(("call", fn))

        def work() -> None:
            results: dict[str, str] = {}
            items: list[FreeItem] = []
            lines: list[str] = []
            try:
                items = free_watch.find_giveaways() if found is None else found
                with self._claimed_lock:
                    hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                new = free_watch.select_new_giveaways(items, hist, owned_apps)
                if found is None:
                    lines.append(t("free_watch_found", total=len(items), new=len(new)))
                if new and not claim:
                    names = ", ".join(i.display_name for i in new[:10])
                    lines.append(t("free_watch_report_only", names=names) if s.free_watch_claim
                                 else t("free_watch_report", names=names))
                    for item in new:
                        results[item.key] = "found"
                for item in (new if claim else []):
                    if not go_on():
                        break
                    if self.pipeline_active:
                        lines.append(t("free_watch_pipeline_took_over"))
                        break
                    with self._claimed_lock:
                        hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                    if s.free_window_limit > 0 and hist.window_count(s.free_window_minutes) >= s.free_window_limit:
                        lines.append(t("free_watch_window_full"))
                        break
                    subid = item.subid
                    if subid is None and item.appid is not None:
                        subid, rstatus = resolve_free_subid(item.appid, session)
                        if rstatus == CLAIM_AUTH_ERROR:
                            lines.append(t("free_auth_failed"))
                            break
                        if rstatus == CLAIM_OWNED:
                            results[item.key] = CLAIM_OWNED
                            continue
                    if subid is None:
                        results[item.key] = CLAIM_SKIPPED
                        lines.append(t("free_single_failed", name=item.display_name, detail="no free SubID"))
                        continue
                    item.subid = subid
                    status, detail = claim_free_license(subid, session)
                    results[item.key] = status
                    with self._claimed_lock:
                        hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                        if status == CLAIM_OK:
                            hist.record_success(item)
                        elif status == CLAIM_OWNED:
                            hist.record_skipped(item, detail, category=SKIP_CAT_OWNED)
                        if status in (CLAIM_OK, CLAIM_OWNED):
                            save_claimed(hist, cfg.CLAIMED_FREE_FILE)
                    if status == CLAIM_OK:
                        lines.append(t("free_watch_claimed", name=item.display_name))
                    elif status == CLAIM_OWNED:
                        lines.append(t("free_single_owned", name=item.display_name))
                    elif status == CLAIM_RATE_LIMITED:
                        lines.append(t("free_watch_window_full"))
                        break
                    elif status == CLAIM_OFFLINE:
                        lines.append(t("free_watch_offline"))
                        break
                    elif status == CLAIM_AUTH_ERROR:
                        lines.append(t("free_auth_failed"))
                        break
                    else:
                        lines.append(t("free_single_failed", name=item.display_name, detail=detail))
                    time.sleep(max(0.5, float(s.free_request_delay)))
            except FreePackagesError as exc:
                lines.append(t("free_watch_error", error=str(exc)))
            finally:
                if found is None:
                    state = self._free_watch_state
                    state.remember(items, results)
                    try:
                        free_watch.save_watch_state(state, cfg.FREE_WATCH_FILE)
                    except OSError:
                        pass

                def done() -> None:
                    self._free_watch_busy = False
                    if found is not None:
                        self._fl_claimed(results)
                    for line in lines:
                        self._append(line)
                    if any(r == CLAIM_OK for r in results.values()):
                        self._invalidate_owned_cache(include_steam=False)
                        if self.view_mode == "free":
                            self._render_free_table(force=True)
                    self._update_free_watch_status()
                ui(done)

        threading.Thread(target=work, daemon=True).start()

    def _base_game_owned_set(self, fallback: set[int]) -> set[int]:
        """Apps that really count as "you own the base game" for DLC / soundtrack / mod checks.

        The broad owned set also holds every AppID from the local ``packageinfo.vdf``, which
        lists cached packages too (Family Sharing, free weekends …). Steam only hands out a
        DLC when the account itself owns the base game, so when the account data from Steam is
        available the check uses that, the Web API library and our own successful claims.
        """
        ud = self._store_userdata
        if ud is None or not ud.owned_apps:
            return fallback
        strict = set(ud.owned_apps) | own_appids(self.games or [])
        try:
            strict |= load_claimed(cfg.CLAIMED_FREE_FILE).appids
        except Exception:  # noqa: BLE001 – a broken history file must not break claiming
            pass
        return strict

    def _new_appdetails_cache(self) -> AppDetailsCache:
        """App-details cache; with the whole-Steam catalog on, the catalog answers first (v3.6.3)."""
        cache = AppDetailsCache(cfg.CACHE_DIR / "appdetails_cache.json")
        if self.settings.catalog_cache:
            cache.fallback = self._catalog_app_info
        return cache

    def _catalog_app_info(self, appid: int):
        cat = self._catalog
        return cat.app_info(appid) if cat is not None else None

    def _base_game_verdict(self, session: SteamWebSession, item: FreeItem, owned_apps: set[int],
                           *, when: str) -> Optional[tuple[str, str, bool]]:
        """Store check (missing base game, no store page) as ``(category, reason, persist)``."""
        if item.appid is None:
            return None
        if self._appdetails_cache is None:
            self._appdetails_cache = self._new_appdetails_cache()
        cache = self._appdetails_cache
        hit = precheck_reason(item.appid, self._base_game_owned_set(owned_apps), cache,
                              lambda aid: fetch_appdetails(aid, session.open),
                              lambda aid: fetch_store_parent(aid, session.open), when=when,
                              fetch_page_reason=lambda aid: store_page_reason(aid, session.open))
        cache.save()
        if hit is None:
            return None
        if hit[0] != PRE_BASE_GAME:
            cat = SKIP_CAT_PAID if hit[1].startswith("costs money") else SKIP_CAT_REJECTED
            return cat, hit[1], True
        base = self._free_base_item(session, hit[1])
        if base is not None:
            # The base game costs nothing itself (Simutrans, free-to-play, -100 % giveaway):
            # the claimer adds it first and then the DLC instead of skipping the DLC for good.
            return SKIP_CAT_BASE_GAME, hit[1], True, base
        return SKIP_CAT_BASE_GAME, hit[1], True

    def _claim_base_inline(self, session: SteamWebSession, base: FreeItem) -> str:
        """Add a free base game right away (manual single claim). ``"owned"`` or why not."""
        if base.appid is None:
            return "no AppID"
        subid, rstatus = resolve_free_subid(base.appid, session)
        if rstatus == CLAIM_OWNED:
            return "owned"
        if subid is None:
            why_cat, why = no_free_sub_detail(base.appid) if rstatus == CLAIM_SKIPPED else (SKIP_CAT_NO_FREE_SUB, str(rstatus))
            if rstatus == CLAIM_SKIPPED:
                with self._claimed_lock:
                    hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                    hist.record_skipped(base, why, category=why_cat)
                    save_claimed(hist, cfg.CLAIMED_FREE_FILE)
            return why
        base.subid = subid
        status, detail = claim_free_license(subid, session)
        if status in (CLAIM_OK, CLAIM_OWNED):
            with self._claimed_lock:
                hist = load_claimed(cfg.CLAIMED_FREE_FILE)
                if status == CLAIM_OK:
                    hist.record_success(base)
                else:
                    hist.record_skipped(base, detail, category=SKIP_CAT_OWNED)
                save_claimed(hist, cfg.CLAIMED_FREE_FILE)
            return "owned"
        return detail or status

    def _free_base_item(self, session: SteamWebSession, reason: str) -> Optional[FreeItem]:
        """The missing base game as a claimable FreeItem when it is free itself, else ``None``."""
        base_id = base_appid_from_reason(reason)
        if base_id is None or self._appdetails_cache is None:
            return None
        cache = self._appdetails_cache
        info = cache.get(base_id)
        if info is None:
            info = fetch_appdetails(base_id, session.open)
            if info is None:
                return None
            cache.put(base_id, info)
            cache.save()
        if not base_game_is_free(info):
            return None
        m = re.search(r"needs the base game (.+?) \(AppID \d+\)", reason)
        return FreeItem(appid=base_id, name=m.group(1) if m else "", source="base")

    def _make_free_postcheck(self, session: SteamWebSession, owned_apps: set[int]):
        """After a reason-less refusal (HTTP 500): is a missing base game the real cause?

        Runs even with the pre-check switched off – it only explains an error Steam already gave.
        Only a missing base game counts here; "no store page" stays a normal error.
        """
        def check(item: FreeItem) -> Optional[tuple[str, str, bool]]:
            verdict = self._base_game_verdict(session, item, owned_apps, when="after")
            if verdict is None or verdict[0] != SKIP_CAT_BASE_GAME:
                return None
            return verdict
        return check

    def _make_free_precheck(self, session: SteamWebSession, owned_apps: set[int]):
        """Pre-check for claim_free_batch: user filters first (not saved), then the store check (saved)."""
        if self._appdetails_cache is None:
            self._appdetails_cache = self._new_appdetails_cache()
        cache = self._appdetails_cache
        s = self.settings

        def check(item: FreeItem) -> Optional[tuple[str, str, bool]]:
            flt_hit = self._free_list_filter(item)
            if flt_hit is None:
                flt_hit = self._ff_verdict_now(item.filter_appid)
            if flt_hit is not None:
                return SKIP_CAT_OTHER, flt_hit[1], False
            if item.playtest_of is not None:
                return None   # no price, no SubID, no base game to check: the join button decides
            if item.appid is not None and (s.free_only_promos or (s.free_precheck and not s.free_include_demos)):
                info = cache.get(item.appid)
                if info is None:
                    info = fetch_appdetails(item.appid, session.open)
                    if info is not None:
                        cache.put(item.appid, info)
                        cache.save()
                cost_hit = cost_filter_reason(info, only_promos=s.free_only_promos,
                                              include_demos=s.free_include_demos)
                if cost_hit is not None:
                    return SKIP_CAT_OTHER, cost_hit[1], False
            if not s.free_precheck:
                return None
            if item.appid is not None and item.subid is None:
                # Found by the "free" store search but it has a price (free weekend, trial):
                # there is no free licence to add, so do not even look for a SubID.
                info = cache.get(item.appid)
                if info is None:
                    info = fetch_appdetails(item.appid, session.open)
                    if info is not None:
                        cache.put(item.appid, info)
                        cache.save()
                paid = paid_reason(info)
                if paid is not None:
                    return SKIP_CAT_PAID, f"{paid} – checked before claiming", True
            return self._base_game_verdict(session, item, owned_apps, when="before")

        return check

    def _owned_sets_fast(self) -> tuple[set[int], set[int], ClaimedHistory]:
        now = time.monotonic()
        steam_cached = self._steam_owned_cache
        if steam_cached is not None and (now - steam_cached[0]) < 30.0:
            owned_apps, owned_subs = steam_cached[1], steam_cached[2]
        else:
            owned_apps = own_appids(self.games or [])
            steam = find_steam_folder(self.settings.steam_path)
            if steam is not None:
                owned_apps |= set(read_packageinfo(steam).keys())
                owned_subs = read_owned_package_ids(steam)
            else:
                owned_subs = set()
            ud = self._store_userdata if self.settings.free_owned_from_steam else None
            if ud is not None:
                owned_apps |= ud.owned_apps
                owned_subs |= ud.owned_subs
            self._steam_owned_cache = (now, owned_apps, owned_subs)
        hist_cached = self._claimed_hist_cache
        if hist_cached is not None and (now - hist_cached[0]) < 2.0:
            hist = hist_cached[1]
        else:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            self._claimed_hist_cache = (now, hist)
        return owned_apps, owned_subs, hist

    def _top_free_label(self, items: list[FreeItem]) -> str:
        for it in items:
            if it.achievements is not None and it.achievements > 0:
                return f"🏆 {it.achievements:,} {it.display_name[:28]}"
        return items[0].display_name[:28] if items else "–"

    def _load_free_cache_for_current_filter(self) -> None:
        """Instantly hydrate the live overview from Documents\\Steam Idle Automation\\free_cache.json."""
        flt = self._current_free_filter()
        entry = cached_kinds_view(flt, self._free_cache)   # v3.7.7: one cached scan per kind
        if not entry.items:
            self._update_free_matches_card()
            self._clear_free_table()
            self.free_bar["value"] = 0
            self.free_progress_var.set("")
            return
        apply_cached_achievements(entry.items, self._free_cache)
        sorted_items = sort_free_items(entry.items, flt.sort_by)
        with self._free_lock:
            self._free_catalog_items = sorted_items
            self._free_total_matches = max(entry.total, len(sorted_items))
            self._free_scan_complete = entry.complete
        self._update_free_matches_card()
        self._render_free_table(force=True, reset_scroll=True)
        self._ff_load_missing()
        state_txt = self.t("free_cache_complete") if entry.complete else self.t("free_cache_partial")
        self.free_status_var.set(self.t(
            "free_cache_loaded",
            loaded=f"{len(sorted_items):,}",
            total=f"{max(entry.total, len(sorted_items)):,}",
            state=state_txt,
            top=self._top_free_label(sorted_items),
        ))

    def _schedule_free_table_render(self, force: bool = False) -> None:
        now = time.monotonic()
        with self._free_lock:
            n_cat = len(self._free_catalog_items)
        min_gap = 0.40 if n_cat > 3000 else 0.22
        if not force and (self._free_render_pending or now - self._free_last_render < min_gap):
            return
        self._free_render_pending = True

        def _do():
            self._free_render_pending = False
            self._render_free_table(force=force)

        self.events.put(("call", _do))

    def _render_free_table(self, force: bool = False, reset_scroll: bool = False) -> None:
        """Load ALL matching packages into the virtualized table (zero display cap) + progress bar."""
        self._free_last_render = time.monotonic()
        with self._free_lock:
            catalog = list(self._free_catalog_items)
            states = dict(self._free_item_states)
            total_matches = max(self._free_total_matches, len(catalog))
        imported = list(self._free_imported_subids)
        owned_apps, owned_subs, hist = self._owned_sets_fast()
        hist_apps = hist.appids
        hist_subs = hist.subids

        active_entries: list[tuple[FreeItem, str, str]] = []
        pending_entries: list[tuple[FreeItem, str, str]] = []
        done_entries: list[tuple[FreeItem, str, str]] = []
        owned_entries: list[tuple[FreeItem, str, str]] = []
        seen_keys: set[str] = set()

        total_done = 0
        total_open = 0

        def classify(item: FreeItem) -> None:
            nonlocal total_done, total_open
            key = item.key
            if key in seen_keys:
                return
            seen_keys.add(key)
            st_pair = states.get(key)
            skipped_hist = hist.skipped.get(key)
            if (st_pair is not None and skipped_hist is not None
                    and skipped_hist.category != SKIP_CAT_OWNED
                    and st_pair[0] not in (CLAIM_CLAIMING, CLAIM_CHECKING, CLAIM_OK, CLAIM_OWNED)):
                # Saved as skipped (e.g. auto-skip after repeated rejections, base game missing):
                # an older live "error" / "cooldown" label must not keep it in the Open tab.
                st_pair = (CLAIM_SKIPPED, skipped_hist.reason)
            if st_pair is not None:
                st_code, detail = st_pair
            else:
                skipped_e = skipped_hist
                if skipped_e is not None and skipped_e.category != SKIP_CAT_OWNED:
                    st_code, detail = CLAIM_SKIPPED, skipped_e.reason
                else:
                    aid, sid = item.appid, item.subid
                    already = ((aid is not None and (aid in owned_apps or aid in hist_apps))
                               or (sid is not None and (sid in owned_subs or sid in hist_subs)))
                    joined = hist.playtests.get(item.playtest_of) if item.playtest_of is not None else None
                    filtered = self._free_list_filter(item)
                    if already:
                        st_code, detail = CLAIM_OWNED, "already in library"
                    elif joined is not None:
                        st_code = CLAIM_OWNED
                        detail = PLAYTEST_GRANTED_TEXT if joined[0] == PLAYTEST_GRANTED else PLAYTEST_REQUESTED_TEXT
                    elif filtered is not None:
                        st_code, detail = CLAIM_SKIPPED, filtered[1]
                    else:
                        st_code, detail = "waiting", ""

            if st_code in (CLAIM_OK, CLAIM_OWNED, CLAIM_SKIPPED):
                total_done += 1
            else:
                total_open += 1

            if st_code == "waiting":
                pending_entries.append((item, st_code, detail))
            elif st_code == CLAIM_OWNED:
                owned_entries.append((item, st_code, detail))
            elif st_code in (CLAIM_OK, CLAIM_SKIPPED):
                done_entries.append((item, st_code, detail))
            else:
                active_entries.append((item, st_code, detail))

        for sid in imported:
            classify(FreeItem(subid=sid, source="import"))
        for it in self._fl_items() + catalog:
            classify(it)

        # Put EVERY SINGLE package into the virtualized scrollable list:
        # Active -> ALL Open/Waiting -> ALL Claimed/Skipped -> ALL Already Owned
        all_entries = active_entries + pending_entries + done_entries + owned_entries
        self._free_all_entries = all_entries
        self._update_free_tab_buttons(count_status_tabs(all_entries))
        shown = filter_status_tab(all_entries, self._free_status_tab)
        shown = sort_view_entries(shown, self.settings.free_sort_by, self._free_random_seed)
        shown = finds_first(shown, self._fl.front(), lambda e: e[0].key if e[1] == "waiting" else "")
        self.free_vtable.set_data(
            shown,
            self._format_free_entry,
            key_fn=lambda e: e[0].key,
            reset_scroll=reset_scroll,
        )

        known_ach = [e[0].achievements for e in pending_entries if e[0].achievements is not None]
        if known_ach:
            with_ach = [a for a in known_ach if a > 0]
            self._free_open_ach_share = len(with_ach) / len(known_ach)
            self._free_open_avg_ach = (sum(with_ach) / len(with_ach)) if with_ach else 12.0

        # Overall progress across ALL packages (no artificial X / 50 batch cap!)
        grand_total = max(total_matches + len(imported), total_done + total_open)
        open_remaining = max(0, grand_total - total_done)
        # The ETA still estimates everything Steam has (incl. pages not loaded yet) ...
        self._free_last_open_count = open_remaining
        self._update_free_matches_card()
        # ... but "open" on screen counts only loaded titles, the same number as the Open tab.
        loaded = len(catalog) + len(imported)
        not_loaded = max(0, grand_total - loaded)
        if grand_total > 0 and not_loaded:
            self.free_card_subs["free_card_matches"].set(self.t(
                "free_sub_open_unloaded", open=f"{total_open:,}", unloaded=f"{not_loaded:,}"))
        elif grand_total > 0:
            self.free_card_subs["free_card_matches"].set(self.t("free_sub_open", open=f"{total_open:,}"))
        else:
            self.free_card_subs["free_card_matches"].set("")
        self._update_free_eta_card()
        if self._free_scan_active and not self.pipeline_active and grand_total > 0:
            frac = min(1.0, loaded / grand_total)
            self.free_bar["value"] = int(round(frac * 1000))
            self.free_progress_var.set(self.t(
                "free_progress_scan",
                loaded=f"{loaded:,}", total=f"{grand_total:,}",
                percent=int(round(frac * 100)),
                claimed=f"{self._free_session_claimed:,}",
                open=f"{total_open:,}",
                skipped=f"{self._free_session_skipped:,}",
            ))
        elif grand_total > 0:
            frac = min(1.0, total_done / grand_total)
            self.free_bar["value"] = int(round(frac * 1000))
            self.free_progress_var.set(self.t(
                "free_progress_text",
                done=f"{total_done:,}", total=f"{grand_total:,}",
                percent=int(round(frac * 100)),
                claimed=f"{self._free_session_claimed:,}",
                open=f"{total_open:,}",
                skipped=f"{self._free_session_skipped:,}",
            ))
        else:
            self.free_bar["value"] = 0
            self.free_progress_var.set("")

    def _start_free_scan(self, force_refresh: bool = False) -> None:
        flt = self._current_free_filter()
        if not flt.selected_category1() and not flt.all_types_selected():
            messagebox.showinfo(self.t("title"), self.t("free_need_source"))
            return
        if self._free_scan_active:
            return
        self._free_scan_active = True
        self._free_scan_stop.clear()
        self._free_scan_started_at = time.monotonic()
        scan_start_loaded = 0 if force_refresh else len(self._free_catalog_items)
        self._update_controls()
        s = self.settings
        api_key, steam_id = s.api_key, s.steam_id
        self.free_status_var.set(self.t("free_searching_ach") if flt.sort_by == SORT_MOST_ACHIEVEMENTS
                                 else self.t("free_searching"))
        # v3.7.4: what the catalog already knows shows up at once (a demo filter switched on is
        # there instantly); the Store search adds the rest while it runs.
        try:
            catalog_items = self._catalog_free_items(flt)
        except Exception as exc:  # noqa: BLE001
            dlog_warn("free", f"catalog items: {exc}")
            catalog_items = []
        if catalog_items:
            with self._free_lock:
                base = [] if force_refresh else self._free_catalog_items
                self._free_catalog_items = self._with_catalog_items(base, catalog_items, flt.sort_by)
                self._free_total_matches = max(self._free_total_matches, len(self._free_catalog_items))
            self._render_free_table(force=True)
            self.free_status_var.set(self.t("free_catalog_instant", n=self._num(len(catalog_items))))

        def on_page(loaded: int, total: int, _new_items: list[FreeItem],
                    sorted_all: list[FreeItem], complete: bool) -> None:
            sorted_all = self._with_catalog_items(sorted_all, catalog_items, flt.sort_by)
            with self._free_lock:
                self._free_catalog_items = list(sorted_all)
                self._free_total_matches = max(total, loaded)
                self._free_scan_complete = complete
            pct = int(round(min(1.0, loaded / max(1, total)) * 100))
            top_lbl = self._top_free_label(sorted_all)
            if not self.pipeline_active:
                status_msg = self.t("free_stream_live", loaded=f"{loaded:,}", total=f"{max(total, loaded):,}",
                                    percent=pct, top=top_lbl)
                delta_loaded = max(0, loaded - scan_start_loaded)
                delta_total = max(delta_loaded, max(total, loaded) - scan_start_loaded)
                scan_eta = estimate_scan_eta(delta_loaded, delta_total, time.monotonic() - self._free_scan_started_at)
                if scan_eta is not None and not complete:
                    status_msg += self.t("free_scan_eta_suffix", dur=format_eta_duration(self.t, scan_eta.remaining_seconds))
                self.events.put(("call", lambda m=status_msg: self.free_status_var.set(m)))
            self._schedule_free_table_render(force=complete)

        last_logged_wait: list = ["", 0]

        def on_wait(kind: str, remaining_sec: float, attempt: int, loaded: int, total: int) -> None:
            clock = format_clock(remaining_sec)
            if kind == "rate_limit":
                msg = self.t("free_scan_rate_limit", loaded=f"{loaded:,}", total=f"{total:,}", clock=clock)
            elif kind == "offline":
                msg = self.t("free_scan_offline", loaded=f"{loaded:,}", total=f"{total:,}", clock=clock)
                if last_logged_wait[0] != "offline":
                    last_logged_wait[:] = ["offline", attempt]
                    self.log(msg)
                if not self.pipeline_active:
                    self.events.put(("call", lambda m=msg: self.free_status_var.set(m)))
                return
            else:
                msg = self.t("free_scan_retry", attempt=attempt, loaded=f"{loaded:,}", total=f"{total:,}", clock=clock)
            if last_logged_wait != [kind, attempt]:
                last_logged_wait[:] = [kind, attempt]
                self.log(msg)
            if not self.pipeline_active:
                self.events.put(("call", lambda m=msg: self.free_status_var.set(m)))

        def work() -> None:
            err_msg: Optional[str] = None
            entry = None
            try:
                entry = stream_all_kinds(   # v3.7.7: every kind is cached, the filter picks
                    flt,
                    self._free_cache,
                    cache_path=cfg.FREE_CACHE_FILE,
                    force_refresh=force_refresh,
                    api_key=api_key,
                    steam_id=steam_id,
                    fetch_achievements=True,
                    page_size=100,
                    save_every_pages=5,
                    stop_event=self._free_scan_stop,
                    on_page=on_page,
                    on_wait=on_wait,
                    connectivity_fn=internet_available,
                )
            except Exception as exc:
                err_msg = str(exc) or type(exc).__name__
            finally:
                def finish() -> None:
                    self._free_scan_active = False
                    self._update_controls()
                    if err_msg:
                        self.free_status_var.set(err_msg)
                        self._append(f"Free Packages scan error: {err_msg}")
                    elif entry is not None:
                        added = self._merge_catalog_free_candidates(flt, entry) if entry.complete else 0
                        if added:
                            self._append(self.t("free_catalog_added", n=self._num(added)), component="catalog")
                        with self._free_lock:
                            self._free_catalog_items = list(entry.items)
                            self._free_total_matches = max(entry.total, len(entry.items))
                            self._free_scan_complete = entry.complete
                        self._ff_load_missing()
                        self._render_free_table(force=True)
                        owned_apps, owned_subs, hist = self._owned_sets_fast()
                        owned_cnt = sum(
                            1 for it in entry.items
                            if (it.appid is not None and (it.appid in owned_apps or it.appid in hist.appids))
                            or (it.subid is not None and (it.subid in owned_subs or it.subid in hist.subids))
                        )
                        open_cnt = max(0, len(entry.items) - owned_cnt)
                        top_lbl = self._top_free_label(entry.items)
                        if not self.pipeline_active:
                            if entry.complete:
                                msg = self.t("free_stream_done", loaded=f"{len(entry.items):,}",
                                             total=f"{max(entry.total, len(entry.items)):,}",
                                             open=f"{open_cnt:,}", owned=f"{owned_cnt:,}", top=top_lbl)
                            else:
                                msg = self.t("free_cache_loaded", loaded=f"{len(entry.items):,}",
                                             total=f"{max(entry.total, len(entry.items)):,}",
                                             state=self.t("free_cache_partial"), top=top_lbl)
                            self.free_status_var.set(msg)
                            self._append(msg)
                self.events.put(("call", finish))

        self._free_scan_thread = threading.Thread(target=work, daemon=True)
        self._free_scan_thread.start()

    def _catalog_free_items(self, flt: FreeSearchFilter) -> list[FreeItem]:
        """v3.6.3/v3.7.4: free items of the whole-Steam catalog that fit the filter (no Store request)."""
        if not self.settings.catalog_cache or self._catalog is None:
            return []
        wanted = {catalog.FREE_KINDS[k] for k, on in (
            ("games", flt.include_games), ("demos", flt.include_demos), ("dlc", flt.include_dlc),
            ("software", flt.include_software), ("soundtracks", flt.include_soundtracks),
            ("mods", flt.include_mods)) if on}
        found = catalog.free_candidates(self._catalog, wanted, only_achievements=flt.only_achievements,
                                        only_cards=flt.only_trading_cards, term=flt.term)
        if not found:
            return []
        owned_apps, _owned_subs, hist = self._owned_sets_fast()
        counts = self._catalog.known_counts()
        return [FreeItem(appid=appid, subid=package or None, name=name, source="catalog",
                         achievements=counts.get(appid))
                for appid, package, name in found
                if not (flt.skip_owned and (appid in owned_apps or appid in hist.appids))]

    @staticmethod
    def _with_catalog_items(items: list[FreeItem], extra: list[FreeItem], sort_by: str) -> list[FreeItem]:
        if not extra:
            return list(items)
        seen = {it.appid for it in items if it.appid is not None}
        add = [it for it in extra if it.appid not in seen]
        return sort_free_items(list(items) + add, sort_by) if add else list(items)

    def _merge_catalog_free_candidates(self, flt: FreeSearchFilter, entry) -> int:
        """v3.6.3: free items the whole-Steam catalog knows but the store search did not list."""
        extra = self._catalog_free_items(flt)
        merged = self._with_catalog_items(entry.items, extra, flt.sort_by)
        added = len(merged) - len(entry.items)
        if added:
            entry.items[:] = merged
            try:
                save_free_cache(self._free_cache, cfg.FREE_CACHE_FILE)
            except OSError:
                pass
        return added

    def on_free_preview(self) -> None:
        if self._free_scan_active:
            self._free_scan_stop.set()
            return
        self._start_free_scan(force_refresh=False)

    def on_free_rescan(self) -> None:
        """🔄 Reload: a short dialog asks what to wipe, then the whole Store is searched again from zero.

        Options (remembered): search cache, App-details cache, automatic skips, manual skips.
        Added titles always stay. The counters start at 0 again and grow while the search runs.
        "⚡ Load ALL" in contrast keeps everything and only continues where the last search stopped.
        """
        if self._free_scan_active:
            return
        if self.pipeline_active:
            messagebox.showinfo(self.t("title"), self.t("busy_free"))
            return
        choice = self._ask_free_reload_options()
        if choice is None:
            return
        removed = self._wipe_free_caches(**choice)
        msg = self.t("free_rescan_wiped", files=removed, skips=f"{self._free_skips_dropped:,}")
        self.log(msg)
        self.free_status_var.set(msg)
        self._start_free_scan(force_refresh=True)

    def _ask_free_reload_options(self) -> Optional[dict[str, bool]]:
        """Small dialog: what should "Reload" wipe? Returns the choice, or None on Cancel."""
        t, s = self.t, self.settings
        win = tk.Toplevel(self.root)
        win.title(t("free_reload_title"))
        win.configure(bg=PANEL)
        win.transient(self.root)
        win.resizable(False, False)
        ttk.Label(win, text=t("free_reload_intro"), padding=(14, 12, 14, 6), wraplength=460,
                  justify="left").pack(fill="x")
        opts = (("search", "free_reload_search"), ("details", "free_reload_details"),
                ("auto_skips", "free_reload_auto_skips"), ("manual_skips", "free_reload_manual_skips"))
        vars_: dict[str, tk.BooleanVar] = {}
        for name, key in opts:
            var = tk.BooleanVar(value=bool(getattr(s, key)))
            vars_[name] = var
            ttk.Checkbutton(win, text=t(f"free_reload_opt_{name}"), variable=var).pack(anchor="w", padx=18, pady=2)
        ttk.Label(win, text=t("free_reload_keep_note"), padding=(14, 6, 14, 4), wraplength=460,
                  justify="left", foreground=MUTED).pack(fill="x")
        result: dict[str, Optional[dict[str, bool]]] = {"choice": None}

        def ok() -> None:
            choice = {name: bool(var.get()) for name, var in vars_.items()}
            for name, key in opts:
                setattr(s, key, choice[name])
            self._save_settings(s)
            result["choice"] = choice
            win.destroy()

        bar = ttk.Frame(win, padding=(14, 8, 14, 12))
        bar.pack(fill="x")
        ttk.Button(bar, text=t("free_reload_ok"), style="Accent.TButton", command=ok).pack(side="right")
        ttk.Button(bar, text=t("free_reload_cancel"), command=win.destroy).pack(side="right", padx=(0, 8))
        win.bind("<Return>", lambda _e: ok())
        win.bind("<Escape>", lambda _e: win.destroy())
        win.grab_set()
        self.root.wait_window(win)
        return result["choice"]

    def _wipe_free_caches(self, search: bool = True, details: bool = True,
                          auto_skips: bool = True, manual_skips: bool = False) -> int:
        """Delete the chosen Free Packages caches and skips (never the added titles).

        Returns how many cache files were removed; ``self._free_skips_dropped`` = skips reset.
        """
        removed = 0
        paths = []
        if search:
            self._free_cache = FreePackageCache()
            paths.append(cfg.FREE_CACHE_FILE)
        if details:
            paths.append(cfg.CACHE_DIR / "appdetails_cache.json")
        for path in paths:
            try:
                if cache_store.delete(path):   # v3.7.4: the caches live in steam_cache.db
                    removed += 1
            except Exception as exc:  # noqa: BLE001
                dlog_warn("free", f"Could not delete cache {path.name}: {exc}")
        if details:
            self._appdetails_cache = None
        self._store_userdata = None
        # Automatic skips came from those caches (price, base game, no free SubID …), so by
        # default they go too and get checked again. Added titles always stay.
        cats = [*(RETRY_ALL_CATEGORIES if auto_skips else ()), *((SKIP_CAT_MANUAL,) if manual_skips else ())]
        dropped = 0
        if cats:
            with self._claimed_lock:
                history = load_claimed(cfg.CLAIMED_FREE_FILE)
                dropped = sum(history.unskip_category(cat) for cat in cats)
                if dropped:
                    save_claimed(history, cfg.CLAIMED_FREE_FILE)
                if manual_skips and hasattr(self, "_manual_skip_overlay"):
                    self._manual_skip_overlay.clear()
        self._free_skips_dropped = dropped
        self._invalidate_owned_cache()
        with self._free_lock:
            self._free_catalog_items = []
            self._free_item_states.clear()
            self._free_total_matches = 0
            self._free_scan_complete = False
        self._free_last_open_count = 0
        if hasattr(self, "free_card_subs"):
            self.free_card_subs["free_card_matches"].set("")
        if hasattr(self, "free_card_vars"):
            self._update_free_matches_card()
            self._update_free_eta_card()
        if hasattr(self, "free_bar"):
            self.free_bar["value"] = 0
            self.free_progress_var.set("")
        if hasattr(self, "free_vtable"):
            self._clear_free_table()
        if hasattr(self, "free_card_vars"):
            self._refresh_skipped_card_count()
        dlog_info("free", f"Reload: Free Packages caches wiped ({removed} files, {dropped} automatic skips)")
        return removed

    def on_free_clear_history(self) -> None:
        if self.pipeline_active or self._free_scan_active:
            messagebox.showinfo(self.t("title"), self.t("busy_free"))
            return
        if not messagebox.askyesno(self.t("title"), self.t("free_confirm_clear_history")):
            return
        with self._claimed_lock:
            self._manual_skip_overlay.clear()
            save_claimed(ClaimedHistory(), cfg.CLAIMED_FREE_FILE)
        self._invalidate_owned_cache()
        self._free_cache = FreePackageCache()
        save_free_cache(self._free_cache, cfg.FREE_CACHE_FILE)
        with self._free_lock:
            self._free_catalog_items = []
            self._free_item_states.clear()
            self._free_total_matches = 0
            self._free_scan_complete = False
        self._free_session_claimed = 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
        self._free_last_open_count = 0
        self.free_card_vars["free_card_claimed"].set("0")
        self.free_card_vars["free_card_skipped"].set(self.t("free_sub_skipped", skipped=0))
        self.free_card_subs["free_card_matches"].set("")
        self._update_free_matches_card()
        self._update_free_eta_card()
        self.free_bar["value"] = 0
        self.free_progress_var.set("")
        self._clear_free_table()
        msg = self.t("free_history_cleared")
        self.free_status_var.set(msg)
        self._append(msg)

    def _refresh_skipped_card_count(self) -> int:
        """Update the clickable skipped counter under the Added card from persisted history."""
        try:
            persisted = len(load_claimed(cfg.CLAIMED_FREE_FILE).skipped)
        except Exception:
            persisted = 0
        count = max(persisted, self._free_session_skipped)
        if hasattr(self, "free_card_vars") and "free_card_skipped" in self.free_card_vars:
            self.free_card_vars["free_card_skipped"].set(self.t("free_sub_skipped", skipped=f"{count:,}"))
        return count

    def _open_free_retry_menu(self) -> None:
        """Menu under the retry button: all skipped packages, or one kind of skip, with counts."""
        with self._claimed_lock:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
        counts = collections.Counter(e.category for e in hist.skipped.values())
        t = self.t
        menu = tk.Menu(self.root, tearoff=0, bg=CARD, fg=TEXT,
                       activebackground="#2e5c8a", activeforeground="#ffffff", relief="flat", bd=1)
        total = sum(counts.get(c, 0) for c in RETRY_ALL_CATEGORIES)
        menu.add_command(label=t("free_retry_menu_all", count=total),
                         command=lambda: self.on_free_retry_skipped(RETRY_ALL_CATEGORIES),
                         state="normal" if total else "disabled")
        menu.add_separator()
        for cat in (*RETRY_ALL_CATEGORIES, SKIP_CAT_MANUAL):
            n = counts.get(cat, 0)
            menu.add_command(label=f"{t('free_skipped_cat_' + cat)}  ({n})",
                             command=lambda c=cat: self.on_free_retry_skipped((c,)),
                             state="normal" if n else "disabled")
        btn = getattr(self, "_free_retry_btn", None)
        try:
            if btn is not None:
                menu.tk_popup(btn.winfo_rootx(), btn.winfo_rooty() + btn.winfo_height())
            else:
                menu.tk_popup(self.root.winfo_pointerx(), self.root.winfo_pointery())
        finally:
            menu.grab_release()

    def on_free_retry_rejected(self) -> int:
        """Re-enable every package Steam rejected (kept for the phone remote / older callers)."""
        return self.on_free_retry_skipped((SKIP_CAT_REJECTED,))

    def on_free_retry_skipped(self, categories: tuple[str, ...] = RETRY_ALL_CATEGORIES) -> int:
        """Re-enable skipped packages of the given kinds, so the next run tries them again.

        Before 3.3.6 the button only took "rejected" ones back – DLCs waiting for a base game,
        "no free SubID" and the rest stayed skipped, so the button looked dead.
        """
        with self._claimed_lock:
            hist = load_claimed(cfg.CLAIMED_FREE_FILE)
            rejected_keys = [k for k, e in hist.skipped.items() if e.category in categories]
            for k in rejected_keys:
                hist.unskip(k)
            n = len(rejected_keys)
            if n <= 0:
                self.status.set(self.t("free_skipped_retried_many", count=0))
                return 0
            for k in rejected_keys:
                self._manual_skip_overlay[k] = None
            save_claimed(hist, cfg.CLAIMED_FREE_FILE)
        with self._free_lock:
            for k in rejected_keys:
                self._free_item_states.pop(k, None)
        self._invalidate_owned_cache()
        self._free_session_skipped = max(0, self._free_session_skipped - n)
        self._refresh_skipped_card_count()
        self._render_free_table(force=True)
        msg = self.t("free_skipped_retried_many", count=n)
        self.status.set(msg)
        self._append(msg)
        return n

    def _carry_on_free(self, note: dict) -> None:
        """The previous version was adding packages: go on, and sit out what is left of Steam's limit (v4.2.3)."""
        if self.pipeline_active or getattr(self, "_closing", False):
            return
        if note["imported"] and not self._free_imported_subids:
            self._free_imported_subids = list(note["imported"])
        self.on_start_pipeline(note)

    def on_start_pipeline(self, note: Optional[dict] = None) -> None:
        """``note``: go on where the previous version stopped (:func:`steam_idle.handoff.read_free_note`)."""
        if self._account_blocked():
            return
        if self.pipeline_active:
            messagebox.showinfo(self.t("title"), self.t("busy_free"))
            return
        if self._read_form() is None:
            return
        s = self.settings
        session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
        flt = self._current_free_filter()
        use_store = bool(self.vars["free_use_store_search"].get())
        imported = list(self._free_imported_subids)
        if not session.is_configured:
            if cfg.LOGIN_PROFILE_DIR.is_dir():
                # Allow the claimer to auto-renew silently from saved Mini-Browser profile!
                pass
            elif note:      # nobody may be there to answer
                self._append(self.t("free_need_cookies"))
                return
            elif messagebox.askyesno(self.t("title"), self.t("free_need_cookies_prompt")):
                self.on_steam_mini_login()
                return
            else:
                self._open_free_settings()
                return
        if not imported and (not use_store or (not flt.selected_category1() and not flt.all_types_selected())):
            if note:
                self._append(self.t("free_need_source"))
                return
            messagebox.showwarning(self.t("title"), self.t("free_need_source"))
            return
        # Free Packages only claims (3.4.8): no DLL needed, Achievements/Playtime run on their own tabs.
        dll: Optional[str] = None
        self._free_rest = handoff.free_rest(note)
        self._append(self.t("free_pipeline_started"))

        if note is None:
            self._stop_by_hand("free")
        self.pipeline_active = True
        self._free_run_session = session
        self.pipeline_stop.clear()
        self._ff_check_play(time.monotonic(), force=True)   # already playing? then wait from the start
        self._free_eta_last_tick = time.monotonic()
        self._free_session_claimed = note["claimed"] if note else 0
        self._free_session_skipped = 0
        self._free_session_errors = 0
        self.free_card_vars["free_card_claimed"].set(str(self._free_session_claimed))
        self._refresh_skipped_card_count()
        self._update_controls()

        # Automatically start streaming ALL matching store packages in background while claiming!
        if use_store and (flt.selected_category1() or flt.all_types_selected()):
            if not self._free_catalog_items:
                self._load_free_cache_for_current_filter()
            if not self._free_scan_complete and not self._free_scan_active:
                self._start_free_scan(force_refresh=False)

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

        offline_state = {"since": None, "logged": False}

        def on_offline(is_offline: bool, secs: float, announce: bool = True) -> None:
            """Live "no internet" display for the claimer: phase card, status line and two log lines."""
            if is_offline:
                if offline_state["since"] is None:
                    offline_state["since"] = time.monotonic() - max(0.0, secs)
                if not offline_state["logged"]:
                    offline_state["logged"] = True
                    self.log(t("free_offline_log"))
                elapsed = time.monotonic() - offline_state["since"]
                clock = format_clock(elapsed)
                set_phase(t("free_phase_offline", clock=clock), t("free_offline_banner", clock=clock))
                return
            started = offline_state["since"]
            offline_state["since"] = None
            offline_state["logged"] = False
            if started is not None:
                self.log(t("free_online_again", clock=format_clock(time.monotonic() - started)))
            if announce:
                set_phase(t("free_phase_claim", done=self._free_session_claimed))

        def pending_store_snapshot(owned_apps: set[int], owned_subs: set[int],
                                   history: ClaimedHistory) -> list[FreeItem]:
            self._apply_manual_skip_overlay(history)
            with self._free_lock:
                catalog = list(self._free_catalog_items)
            finds = self._fl.items(flt)
            known = {it.key for it in finds}
            catalog = finds + [it for it in catalog if it.key not in known]

            def in_order(rows: list[FreeItem]) -> list[FreeItem]:
                return finds_first(sort_view_items(rows, self.settings.free_sort_by, self._free_random_seed),
                                   self._fl.front(), lambda it: it.key)

            if not flt.skip_owned:
                return in_order([it for it in catalog if it.key not in history.skipped])
            pending: list[FreeItem] = []
            for it in catalog:
                if it.key in history.skipped or (it.playtest_of is not None and it.playtest_of in history.playtests):
                    continue
                if self._free_list_filter(it) is not None:
                    continue
                if it.appid is not None and (it.appid in owned_apps or it.appid in history.appids):
                    continue
                if it.subid is not None and (it.subid in owned_subs or it.subid in history.subids):
                    continue
                pending.append(it)
            # Claim in the order the list shows, so the visible top is taken first and moves.
            return in_order(pending)

        renew_times: list[float] = []
        braked = ""         # text of the emergency brake once it was pulled

        def try_auto_renew_session() -> bool:
            """Silently renew expired 24h cookies via the saved Mini-Browser profile (if present).

            Emergency brake: at most RENEW_BRAKE_MAX renewals per RENEW_BRAKE_WINDOW seconds. A real
            expired session needs one renewal; dozens in a row mean Steam refuses something else
            (e.g. a blocked package answering HTTP 403), and looping would only hammer Steam.
            """
            nonlocal braked
            if not cfg.LOGIN_PROFILE_DIR.is_dir() or stop.is_set():
                return False
            now_m = time.monotonic()
            renew_times[:] = [ts for ts in renew_times if now_m - ts < RENEW_BRAKE_WINDOW]
            if len(renew_times) >= RENEW_BRAKE_MAX:
                braked = t("free_renew_brake", count=len(renew_times), minutes=int(RENEW_BRAKE_WINDOW // 60))
                self.log(braked)
                return False
            renew_times.append(now_m)
            self.log(t("free_auto_renew_trying"))
            set_phase(t("free_verify_checking"), t("free_auto_renew_trying"))
            res = refresh_steam_cookies_headless(
                cfg.LOGIN_PROFILE_DIR,
                ignore_expired_token=session.steam_login_secure,
                stop_event=stop,
                timeout_seconds=22.0,
            )
            if not res.ok:
                return False
            session.sessionid = res.sessionid
            session.steam_login_secure = res.steam_login_secure
            session._opener = None  # rebuild CookieJar with the fresh cookies
            session._jar = None
            ok_badge = t("free_verify_ok", user=res.account_name)
            renew_msg = t("free_auto_renew_ok", user=res.account_name)
            self.log(f"Free Packages: {renew_msg}")

            def _apply_renewed():
                self.settings.free_sessionid = res.sessionid
                self.settings.free_steam_login_secure = res.steam_login_secure
                self._sync_log_secrets()
                self.vars["free_sessionid"].set(res.sessionid)
                self.vars["free_steam_login_secure"].set(res.steam_login_secure)
                self._save_settings(self.settings)
                self.free_session_status.set(ok_badge)
                self._refresh_free_session_badge(ok_badge)
                self.free_status_var.set(renew_msg)

            ui(_apply_renewed)
            return True

        def wait_for_login() -> bool:
            """Only Free Packages pauses; it goes on by itself with the next working login (v4.4.3)."""
            problems.note(problems.LOGIN)
            if braked:
                return False        # Steam refuses something else, a new sign-in would not help
            text = t("free_login_paused")
            self.log(text)

            def tell() -> None:
                self._free_login_wait = True
                badge = t("free_session_expired_badge")
                self.free_session_status.set(badge)
                self._refresh_free_session_badge(badge)
                self._tray_say(t("title"), text)
                self.phone_login.needed()

            def show() -> None:
                self.free_card_vars["free_card_phase"].set(t("free_login_phase"))
                if not self._login_active:
                    self.free_status_var.set(text)

            def accept(sessionid: str, secure: str) -> bool:
                fresh = SteamWebSession(sessionid, secure)
                ok, info = verify_session(fresh)
                if ok:
                    session.sessionid, session.steam_login_secure = fresh.sessionid, secure
                    session._opener = session._jar = None
                    badge = t("free_verify_ok", user=info)
                    ui(lambda: (self.free_session_status.set(badge), self._refresh_free_session_badge(badge)))
                return ok

            ui(tell)
            try:
                back = login_pause.wait_for_login(
                    stop, session.steam_login_secure, accept=accept, renew=try_auto_renew_session,
                    current=lambda: (self.settings.free_sessionid, self.settings.free_steam_login_secure),
                    online=internet_available, show=lambda: ui(show))
            finally:
                ui(lambda: setattr(self, "_free_login_wait", False))
            if back:
                self.log(t("free_login_back"))
                set_phase(t("free_phase_claim", done=self._free_session_claimed), t("free_login_back"))
            return back

        try:
            # Verify web session once upfront (and silently renew from Mini-Browser profile if expired!)
            if s.pipeline_claim:
                set_phase(t("free_verify_checking"), t("free_verify_checking"))
                ok_sess, sess_info = verify_session(session) if session.is_configured else (False, "missing")
                # No internet (e.g. the router restarts): wait for it instead of calling the login dead.
                while (not ok_sess and session.is_configured and not stop.is_set()
                       and not internet_available()):
                    on_offline(True, 0.0)
                    if wait_for_internet(stop, on_tick=lambda secs: on_offline(True, secs)) < 0:
                        break
                    on_offline(False, 0.0, announce=False)
                    set_phase(t("free_verify_checking"), t("free_verify_checking"))
                    ok_sess, sess_info = verify_session(session)
                if stop.is_set():
                    return
                if not ok_sess and try_auto_renew_session():
                    ok_sess, sess_info = verify_session(session)
                if ok_sess:
                    ok_msg = t("free_verify_ok", user=sess_info)
                    self.log(f"Free Packages: {ok_msg}")
                    ui(lambda m=ok_msg: (
                        self.free_session_status.set(m),
                        self._refresh_free_session_badge(m),
                    ))
                else:
                    self.log(f"Free Packages: {t('free_verify_fail', reason=sess_info)}")
                    if not wait_for_login():
                        return

            loop_idx = 0
            carried = self._free_rest       # Steam's limit was already reached before the update
            restarted_after_cooldown = False
            probe_pre_claimed = 0

            while not stop.is_set():
                next_claim_at = 0.0
                cooldown_reason = ""
                window_wait = False
                exhausted = False
                batch_claimed = probe_pre_claimed
                hit_rate_limit = False
                last_rejected: list[FreeItem] = []

                def on_item(item: FreeItem, st_code: str, detail: str) -> None:
                    if st_code == "waiting":
                        with self._free_lock:
                            self._free_item_states.pop(item.key, None)
                        self._schedule_free_table_render(force=True)
                        return
                    with self._free_lock:
                        self._free_item_states[item.key] = (st_code, detail)
                    if st_code == CLAIM_OK:
                        with self._eta_lock:
                            self.eta_stats.record_free_progress(claimed=1, processed=1)
                        # Push freshly claimed game immediately in real time to Playtime & Achievements!
                        ui(lambda it=item: self._on_free_item_claimed_realtime(it))
                    elif st_code == CLAIM_SKIPPED:
                        with self._eta_lock:
                            self.eta_stats.record_free_progress(processed=1)
                    ui(lambda it=item, sc=st_code, dt=detail: self._upsert_free_row(
                        it, sc, dt, at_top=(sc in (CLAIM_CHECKING, CLAIM_CLAIMING)),
                        scroll_into_view=(sc in (CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_OK, CLAIM_RATE_LIMITED)),
                        update_state=False,
                    ))

                # Stage 1: Claim free packages continuously from the live-sorted full catalog!
                if s.pipeline_claim:
                    steam = find_steam_folder(s.steam_path)
                    owned_apps = own_appids(self.games or []) | set(read_packageinfo(steam).keys())
                    owned_subs = read_owned_package_ids(steam)
                    self._refresh_store_userdata(session)
                    if s.free_owned_from_steam and self._store_userdata is not None:
                        owned_apps |= self._store_userdata.owned_apps
                        owned_subs |= self._store_userdata.owned_subs
                    history = load_claimed(cfg.CLAIMED_FREE_FILE)
                    revived = history.revive_skips(self._base_game_owned_set(owned_apps),
                                                   request_access=self.settings.free_playtest_request)
                    if revived:
                        self._save_claimed_safe(history)
                        with self._free_lock:
                            for k in revived:
                                self._free_item_states.pop(k, None)
                        self.log(f"Free Packages: ↻ {len(revived)} skipped package(s) back in the queue "
                                 f"(base game now owned, or a week-old price check)")

                    # Wait briefly for the first wave of items if background stream just started
                    if use_store and not imported_subids:
                        wait_until = time.monotonic() + 15.0
                        while not stop.is_set() and time.monotonic() < wait_until:
                            with self._free_lock:
                                have_any = bool(self._free_catalog_items)
                            if have_any or not self._free_scan_active:
                                break
                            time.sleep(0.2)

                    if restarted_after_cooldown:
                        self.log(t("free_restarting_from_front"))
                        with self._free_lock:
                            for k, (st_c, _d) in list(self._free_item_states.items()):
                                if st_c in (CLAIM_RATE_LIMITED, CLAIM_ERROR, CLAIM_OFFLINE, CLAIM_CHECKING, CLAIM_CLAIMING):
                                    self._free_item_states.pop(k, None)
                        self._schedule_free_table_render(force=True)
                        restarted_after_cooldown = False

                    if stop.is_set():
                        break

                    base_claimed = probe_pre_claimed
                    probe_pre_claimed = 0
                    # batch_size == 0 -> nonstop until Steam's activation limit or catalog exhausted!
                    if s.free_batch_size > 0:
                        effective_limit = max(0, s.free_batch_size - base_claimed)
                        run_claim = effective_limit > 0
                    else:
                        effective_limit = 0
                        run_claim = True

                    set_phase(t("free_phase_claim", done=self._free_session_claimed))

                    def on_prog(st: BatchClaimStats, current: str) -> None:
                        tot_c = self._free_session_claimed + st.claimed
                        persisted_sk = len(history.skipped)
                        tot_s = max(persisted_sk, self._free_session_skipped + st.already_owned + st.skipped)

                        def _u():
                            self.free_card_vars["free_card_claimed"].set(str(tot_c))
                            self.free_card_vars["free_card_skipped"].set(t("free_sub_skipped", skipped=f"{tot_s:,}"))
                            self.free_card_vars["free_card_phase"].set(t("free_phase_claim", done=tot_c))
                            self.free_status_var.set(current)
                            self._render_free_table()
                        ui(_u)

                    def live_item_provider(attempted_keys: set[str]) -> Optional[FreeItem]:
                        """Always pull the current #1 highest-achievement unowned item from the live catalog."""
                        while not stop.is_set():
                            for cand in pending_store_snapshot(owned_apps, owned_subs, history):
                                if cand.key not in attempted_keys:
                                    return cand
                            # If the background scanner is still streaming more pages, wait for the next wave!
                            if self._free_scan_active:
                                time.sleep(0.3)
                                continue
                            return None
                        return None

                    def live_deep_probe_provider(exclude_keys: set[str]) -> Optional[FreeItem]:
                        """Pick a brand-new random unowned candidate from the entire catalog on every check."""
                        pool: list[FreeItem] = []
                        if use_store:
                            for cand in pending_store_snapshot(owned_apps, owned_subs, history):
                                if cand.key not in exclude_keys and cand.playtest_of is None:
                                    pool.append(cand)
                        if not pool and imported_subids:
                            self._apply_manual_skip_overlay(history)
                            for sid in imported_subids:
                                if sid in owned_subs or sid in history.subids:
                                    continue
                                imp = FreeItem(subid=sid, source="import")
                                if imp.key not in exclude_keys and imp.key not in history.skipped:
                                    pool.append(imp)
                        if not pool:
                            return None
                        fresh = [c for c in pool if history.fail_counts.get(c.key, 0) == 0]
                        src = fresh if fresh else pool
                        return random.choice(src)

                    if carried is not None:
                        stats = BatchClaimStats(rate_limited=True, rate_limit_reason=carried["reason"],
                                                window_full=carried["window"], resume_at=carried["until"])
                    elif run_claim:
                        stats = claim_free_batch(
                            flt, session, owned_apps, owned_subs, history,
                            imported_subids=imported_subids or None,
                            item_provider=live_item_provider if use_store else None,
                            deep_probe_provider=live_deep_probe_provider,
                            use_store_search=False,
                            batch_size=effective_limit,
                            request_delay=s.free_request_delay,
                            max_item_rejections=s.free_max_item_rejections,
                            stop_event=stop,
                            log=self.log,
                            on_progress=on_prog,
                            on_item_event=on_item,
                            save_history=self._save_claimed_safe,
                            window_limit=s.free_window_limit,
                            window_minutes=s.free_window_minutes,
                            precheck=self._make_free_precheck(session, owned_apps),
                            postcheck=self._make_free_postcheck(session, owned_apps),
                            on_offline=on_offline,
                            playtest_fn=lambda aid, sess: join_playtest(
                                aid, sess, request_access=self.settings.free_playtest_request),
                            pause_gate=lambda: self._ff_wait_while_playing(
                                stop, set_phase,
                                lambda: set_phase(t("free_phase_claim", done=self._free_session_claimed))),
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
                    remaining_now = pending_store_snapshot(owned_apps, owned_subs, history) if use_store else []
                    if not use_store:
                        exhausted = stats.exhausted and not last_rejected
                    else:
                        exhausted = (not self._free_scan_active and self._free_scan_complete
                                     and not remaining_now and not last_rejected)
                    window_wait = bool(stats.window_full and stats.resume_at > 0)
                    if window_wait:
                        # Our own limit counter says the window is full: wait exactly until the
                        # oldest activation leaves it (plus a small safety margin), no probing.
                        next_claim_at = time.monotonic() + max(0.0, stats.resume_at - time.time()) + 15.0
                    else:
                        next_claim_at = time.monotonic() + s.free_cooldown_minutes * 60.0
                    if carried is not None:
                        next_claim_at = time.monotonic() + max(0.0, carried["until"] - time.time())
                        carried = None
                    if stats.claimed > 0 and (self.playtime_scheduler is not None or self.ach_scheduler is not None):
                        self._free_claim_refresh_at = time.monotonic() + 5.0
                    sk_disp = max(len(history.skipped), self._free_session_skipped)
                    ui(lambda c=self._free_session_claimed, sk=sk_disp: (
                        self.free_card_vars["free_card_claimed"].set(str(c)),
                        self.free_card_vars["free_card_skipped"].set(t("free_sub_skipped", skipped=f"{sk:,}")),
                        self._render_free_table(force=True),
                    ))
                    if stats.auth_error:
                        if try_auto_renew_session() or wait_for_login():
                            restarted_after_cooldown = True
                            continue
                        break
                    if stop.is_set():
                        break

                loop_idx += 1

                # Decide whether to wait out cooldown & loop again
                if not s.pipeline_loop or exhausted:
                    break
                if batch_claimed == 0 and not hit_rate_limit and not last_rejected and not remaining_now:
                    break

                # Build ordered probe list starting with the first cooldown-rejected item!
                steam = find_steam_folder(s.steam_path)
                owned_apps = own_appids(self.games or []) | set(read_packageinfo(steam).keys())
                owned_subs = read_owned_package_ids(steam)
                if s.free_owned_from_steam and self._store_userdata is not None:
                    owned_apps |= self._store_userdata.owned_apps
                    owned_subs |= self._store_userdata.owned_subs
                history = load_claimed(cfg.CLAIMED_FREE_FILE)

                probe_candidates: list[FreeItem] = []
                probe_keys: set[str] = set()
                # Prefer items without prior individual failures first so a broken/region-locked item
                # (like a 1x-failed package) never blocks cooldown detection!
                ordered_rejected = sorted((it for it in last_rejected if it.playtest_of is None), key=lambda it: history.fail_counts.get(it.key, 0))
                top_rejected_keys = {it.key for it in ordered_rejected}
                for it in ordered_rejected:
                    if it.key not in probe_keys:
                        probe_candidates.append(it)
                        probe_keys.add(it.key)
                for sid in imported_subids:
                    imp_item = FreeItem(subid=sid, source="import")
                    if imp_item.key not in probe_keys:
                        probe_candidates.append(imp_item)
                        probe_keys.add(imp_item.key)
                all_pending_for_probe = pending_store_snapshot(owned_apps, owned_subs, history)
                sample_pool = [it for it in all_pending_for_probe
                               if it.key not in probe_keys and it.playtest_of is None]
                if len(sample_pool) > 50:
                    sample_pool = random.sample(sample_pool, 50)
                else:
                    random.shuffle(sample_pool)
                for it in sample_pool:
                    probe_candidates.append(it)
                    probe_keys.add(it.key)

                probe_interval = max(15, int(s.free_cooldown_probe_seconds))
                next_probe_at = time.monotonic() + probe_interval
                probe_attempt = 0

                self._free_rest = {"until": time.time() + max(0.0, next_claim_at - time.monotonic()),
                                   "reason": cooldown_reason, "window": window_wait}
                # Wait out cooldown in background, optionally probing every N seconds for early unlock!
                while not stop.is_set():
                    now = time.monotonic()
                    left = next_claim_at - now
                    if left <= 0:
                        break
                    # v3.9.4: no trial claim while you play yourself (the countdown goes on)
                    probe_enabled = (bool(s.free_cooldown_probe_enabled) and not window_wait
                                     and not self._ff_gate.blocked)
                    probe_interval = max(15, int(s.free_cooldown_probe_seconds))

                    if probe_enabled and probe_candidates and now >= next_probe_at:
                        self._apply_manual_skip_overlay(history)
                        active_probes = [
                            it for it in probe_candidates
                            if it.key not in history.skipped
                            and (it.appid is None or it.appid not in history.appids)
                            and (it.subid is None or it.subid not in history.subids)
                        ]
                        if not active_probes:
                            probe_candidates.clear()
                            exhausted = True
                            break
                        probe_attempt += 1
                        # Rotate starting probe candidate each attempt so no single region-locked item stalls probes
                        rot = (probe_attempt - 1) % len(active_probes)
                        rotated_probes = active_probes[rot:] + active_probes[:rot]
                        set_phase(
                            t("free_phase_cooldown", clock=format_clock(left)),
                            t("free_cooldown_probing", attempt=probe_attempt),
                        )
                        outcome, p_item, p_detail = probe_cooldown_ready(
                            rotated_probes, session, owned_apps, owned_subs, history,
                            skip_owned=flt.skip_owned,
                            log=self.log,
                            on_item_event=on_item,
                            save_history=self._save_claimed_safe,
                        )
                        if outcome == "ready_claimed":
                            self._free_session_claimed += 1
                            probe_pre_claimed = 1
                            msg = t("free_cooldown_early_ok", name=p_item.display_name if p_item else "Package")
                            ui(lambda c=self._free_session_claimed, m=msg: (
                                self.free_card_vars["free_card_claimed"].set(str(c)),
                                self.free_status_var.set(m),
                                self._render_free_table(force=True),
                            ))
                            break
                        if outcome == "ready_retry":
                            break
                        if outcome == "auth_error":
                            if try_auto_renew_session() or wait_for_login():
                                next_probe_at = time.monotonic() + 2.0
                                continue
                            exhausted = True        # stopped, or the emergency brake
                            break
                        if outcome == "exhausted":
                            exhausted = True
                            break
                        if outcome == "offline":
                            # No internet during the cooldown: keep counting down, just say so.
                            if offline_state["since"] is None:
                                offline_state["since"] = time.monotonic()
                            if not offline_state["logged"]:
                                offline_state["logged"] = True
                                self.log(t("free_offline_cooldown_log"))
                            cooldown_reason = t("free_offline_short")
                            next_probe_at = time.monotonic() + probe_interval
                            continue
                        if offline_state["since"] is not None:
                            on_offline(False, 0.0, announce=False)
                        # If a random background probe from deep in the catalog failed during cooldown,
                        # immediately return it to its original rank instead of pinning it at the top!
                        if p_item is not None and p_item.key not in top_rejected_keys:
                            on_item(p_item, "waiting", "")
                        cooldown_reason = p_detail or cooldown_reason
                        next_probe_at = time.monotonic() + probe_interval

                    now = time.monotonic()
                    left = max(0.0, next_claim_at - now)
                    clock = format_clock(left)
                    if probe_enabled and probe_candidates:
                        p_clock = format_clock(max(0.0, next_probe_at - now))
                        banner = t("free_cooldown_probe_banner",
                                   reason=claim_reason.shown(cooldown_reason, t) or t("free_limit_short"),
                                   probe_clock=p_clock, attempt=probe_attempt + 1, clock=clock)
                    else:
                        banner = (t("free_cooldown_banner", reason=claim_reason.shown(cooldown_reason, t), clock=clock)
                                  if cooldown_reason else t("free_phase_cooldown", clock=clock))
                    set_phase(t("free_phase_cooldown", clock=clock), banner)
                    time.sleep(min(1.0, max(0.2, left)))

                self._free_rest = None
                if exhausted:
                    break
                restarted_after_cooldown = True
        finally:
            stopped = stop.is_set()
            with self._eta_lock:
                try:
                    save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
                except OSError:
                    pass

            def _finish():
                with self._free_lock:
                    for k, (st_c, _d) in list(self._free_item_states.items()):
                        if st_c in (CLAIM_CHECKING, CLAIM_CLAIMING):
                            self._free_item_states.pop(k, None)
                self.pipeline_active = False
                self._free_rest = None
                self._free_eta_last_tick = None
                self._update_controls()
                if stopped or braked:
                    phase = t("free_phase_stopped")
                    msg = braked or t("free_pipeline_stopped", claimed=self._free_session_claimed, skipped=self._free_session_skipped)
                else:
                    phase = t("free_phase_done")
                    msg = t("free_pipeline_finished", claimed=self._free_session_claimed, skipped=self._free_session_skipped)
                self.free_card_vars["free_card_phase"].set(phase)
                self.free_status_var.set(msg)
                self._append(msg)
                self._append(t("steam_installed_log_hint"))
                self.status.set(msg)
                self._render_free_table(force=True)
            ui(_finish)

    def on_cleanup_steam(self) -> None:
        if self.playtime_scheduler is not None or self.ach_scheduler is not None:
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
                self._update_controls()
                msg = (self.t("cleanup_done", shader=res.shadercache_removed, reg=res.registry_removed)
                       if res.total > 0 else self.t("cleanup_nothing"))
                self._append(msg)
                self.status.set(msg)
                messagebox.showinfo(self.t("title"), msg)

            self.events.put(("call", done))

        threading.Thread(target=work, daemon=True).start()

    def on_restart_steam(self) -> None:
        if self._account_blocked():
            return
        if self.playtime_scheduler is not None or self.ach_scheduler is not None:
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
                self._update_controls()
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
            self._save_done(self.done)
            self.ach_done.clear()
            self._save_done(self.ach_done, cfg.ACHIEVEMENTS_DONE_FILE)
            self._append(self.t("reset_done"))
            self.status.set(self.t("reset_done"))

    def _finish_destroy(self) -> None:
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    # -- updates ---------------------------------------------------------------
    def on_check_updates(self, manual: bool = False) -> None:
        """Asks GitHub for a newer release of the Python/Tkinter edition (in the background)."""
        if getattr(self, "_update_checking", False):
            return
        self._update_checking = True
        before = self._update_seen
        sign = not manual and self._watch.sign_is_enough(update_tools.options(self.settings))

        def work() -> None:
            try:
                seen, error = update_tools.look(self.settings, before, sign), ""
            except Exception as exc:  # network, GitHub limit, …
                seen, error = None, str(exc)
            self.events.put(("call", lambda: self._on_update_result(seen, error, manual)))

        threading.Thread(target=work, name="update-check", daemon=True).start()

    def _on_update_result(self, seen: Optional["updater.Look"], error: str, manual: bool) -> None:
        self._update_checking = False
        info, building = (seen.offer, seen.building) if seen is not None else (None, None)
        same = seen is self._update_seen
        self._watch.looked(update_tools.options(self.settings), failed=seen is None, building=building is not None,
                           full=not same)
        if seen is not None:
            changelog.keep_in_background(self.settings, (info or building).version if info or building else __version__,
                                         self.t.language, cfg.CACHE_DIR)
        if same and not manual:             # the newest number is still the one we know
            return
        if seen is not None:
            self._update_seen = seen
        if error:
            dlog_info("update", f"update check failed: {error}")
            if manual:
                messagebox.showwarning(self.t("update_title"), self.t("update_failed", error=error))
            return
        if building is not None:
            dlog_info("update", f"v{building.version} is out, its files are not there yet - "
                                f"offering {info.version if info else 'nothing'}, looking again soon")
            if info is None:
                if manual:
                    self._show_update_dialog(None)
                return
        if info is None:
            dlog_info("update", f"up to date (v{__version__})")
            if manual:
                messagebox.showinfo(self.t("update_title"),
                                    self.t("update_none", version=__version__, edition=updater.EDITION))
            return
        ready = getattr(self, "_update_ready", None)
        if ready is not None and ready[0].version == info.version:
            if manual:
                self._show_update_dialog(info)
            return
        self._append(self.t("update_available_log", version=info.version, edition=updater.EDITION))
        if not manual and self.settings.update_mode != update_auto.OFF and self._self_update_asset(info) is not None:
            self._start_update_download(info)  # quietly in the background, then the button appears
            return
        self._show_update_dialog(info)

    # -- v3.6.8: update without a Setup, games keep running ------------------------
    def _self_update_init(self) -> None:
        """Start of every run: tidy up after an update and take over the games of the old version."""
        self._update_ready: Optional[tuple["updater.ReleaseInfo", Path]] = None
        self._update_seen = updater.Look()      # the last answer of GitHub
        self._update_downloading = False
        self._update_applying = False
        self._auto_update_init()
        self._restart_cmd: Optional[list[str]] = None
        self._handoff: Optional[handoff.Handoff] = None
        self._setup_live = setup_live.SetupLive()   # v4.1.6: a Setup may ask to swap the files under the running games
        self.root.after(setup_live.POLL_MS, self._look_for_setup)
        copy = self_update.detect_copy()
        if copy.kind == self_update.KIND_FOLDER and copy.folder is not None:
            removed = self_update.sweep_leftovers(copy.folder)
            if removed:
                dlog_info("update", f"removed {removed} file(s) of the previous version")
        self._sweep_old_onefiles()
        old_pid, replaced = self_update.parse_after_update(sys.argv[1:])
        if old_pid is None:
            return
        replaced = self_update.old_onefile_beside(replaced, sys.executable) if replaced is not None else None
        if replaced is not None:
            self._remember_old_onefile(replaced)
            self._sweep_old_onefiles()
            if self.settings.autostart and autostart.is_enabled():
                try:
                    autostart.set_enabled(True)  # the sign-in entry now points at the program folder
                except OSError as exc:
                    dlog_warn("update", f"could not move the autostart entry: {exc}")
        data = handoff.load_app_handoff(handoff.app_handoff_file(cfg.DATA_DIR, "python"), "python")
        if data is None or data.version_from != __version__:    # the same version: only another window
            self._append(self.t("update_done_log", version=__version__,
                                old=(data.version_from if data else "?") or "?"))
        if data is None:
            return
        self._come_back(data.extra, data.version_from or "?")
        note = handoff.read_free_note(data.extra)
        if note is not None:
            self.root.after(1500, self._unless_stopped("free", lambda: self._carry_on_free(note)))
        me = os.getpid()
        claimed = [j for j in data.jobs if handoff.same_process(j.pid, j.created)
                   and handoff.claim_worker(j.stop_file, me)]
        self._handoff = data
        handoff.hold_places(self.slot_pool, claimed)
        self._other_prober.memory.add(j.appid for j in data.jobs)
        dlog_info("update", f"after update: {len(claimed)}/{len(data.jobs)} worker(s) claimed, modes={data.modes}")
        if claimed:
            self._append(self.t("update_games_kept", count=len(claimed)))
        modes = [m for m in data.modes if m in ("playtime", "achievements")]
        if modes:
            # the games run although this window does not know them yet: say so instead of "stopped"
            runner = {"playtime": MODE_IDLE, "achievements": MODE_ACHIEVEMENTS}
            self._takeover_running = {m: sum(1 for j in claimed if j.mode == runner[m]) for m in modes}
            self._update_controls()
            self._render()
            wanted = {m: self._unless_stopped(m, lambda: True) for m in modes}
            self.root.after(1500, lambda: self._autostart_resume([m for m in modes if wanted[m]()]))

    def _takeover_count(self, mode: str) -> int:
        """Games of the previous version that keep running until the library is there (v3.9.9)."""
        return getattr(self, "_takeover_running", {}).get(mode, 0)

    def _end_takeover(self, mode: str) -> None:
        if getattr(self, "_takeover_running", {}).pop(mode, 0):
            self._update_controls()

    def _handed_over(self, mode: str) -> bool:
        data = getattr(self, "_handoff", None)
        return data is not None and bool(data.jobs_for(mode))

    def _take_handoff(self, mode: str) -> list["handoff.HandoffJob"]:
        data = getattr(self, "_handoff", None)
        if data is None:
            return []
        jobs = data.jobs_for(mode)
        data.jobs = [j for j in data.jobs if j.mode != mode]
        return jobs

    def _adopt_into(self, scheduler: Scheduler) -> None:
        if scheduler.fixed_seconds is not None:
            return
        records = self._take_handoff(scheduler.mode)
        self._end_takeover("achievements" if scheduler.mode == MODE_ACHIEVEMENTS else "playtime")
        if records:
            games = scheduler.adopt(records)
            if games:
                self._append(self.t("update_adopted", count=len(games),
                                    games=", ".join(g.name for g in games[:6]) + (" …" if len(games) > 6 else "")))

    def _leftover_file(self) -> Path:
        return cfg.DATA_DIR / self_update.LEFTOVER_FILE_NAME

    def _remember_old_onefile(self, path: Path) -> None:
        paths = set(safe_store.read_json(self._leftover_file(), default=[], expect=list) or [])
        paths.add(str(path))
        try:
            safe_store.atomic_write_json(self._leftover_file(), sorted(paths), keep_backup=False)
        except Exception as exc:  # noqa: BLE001
            dlog_warn("update", f"could not remember {path}: {exc}")

    def _sweep_old_onefiles(self) -> None:
        """Deletes the old Portable .exe once no worker of the old version runs it any more."""
        file = self._leftover_file()
        paths = safe_store.read_json(file, default=None, expect=list)
        if not paths:
            return
        left = []
        for raw in paths:
            path = self_update.old_onefile_beside(str(raw), sys.executable)
            if path is None or not path.exists():
                continue
            try:
                path.unlink()
                dlog_info("update", f"deleted the old Portable {path}")
            except OSError:
                left.append(str(path))
        try:
            if left:
                safe_store.atomic_write_json(file, sorted(left), keep_backup=False)
                self.root.after(10 * 60 * 1000, self._sweep_old_onefiles)
            else:
                file.unlink(missing_ok=True)
        except Exception:  # noqa: BLE001
            pass

    def _self_update_asset(self, info: "updater.ReleaseInfo") -> Optional[tuple[str, str]]:
        """The ``…-Update.zip`` this copy can swap in by itself, or ``None`` (then: Setup / download page)."""
        if sys.platform != "win32":
            return None
        copy = self_update.detect_copy()
        if not copy.can_swap or copy.exe is None:
            return None
        if copy.kind == self_update.KIND_ONEFILE and self_update.data_next_to(cfg.DATA_DIR, copy.exe.parent):
            return None  # data "next to the program": a new program folder would not find it
        if copy.kind == self_update.KIND_ONEFILE and not self_update.folder_writable(copy.exe.parent):
            return None
        # A locked program folder (all-users Setup) is fine since v3.9.3: Windows asks once.
        return info.asset_for("Update")

    def _start_update_download(self, info: "updater.ReleaseInfo",
                               status: Optional[tk.StringVar] = None, then_apply: bool = False) -> None:
        asset = self._self_update_asset(info)
        if asset is None or self._update_downloading:
            return
        self._update_downloading = True
        name, url = asset
        t = self.t
        dlog_info("update", f"downloading {name} in the background")
        self._set_update_button(t("update_btn_downloading", version=info.version, pct=""), enabled=False)

        def progress(done: int, total: int) -> None:
            pct = f" {done * 100 // total} %" if total else ""
            def show() -> None:
                self._set_update_button(t("update_btn_downloading", version=info.version, pct=pct), enabled=False)
                if status is not None:
                    status.set(t("update_downloading_zip") + pct)
            self.events.put(("call", show))

        def work() -> None:
            try:
                path = updater.download(url, name, progress, sha256=info.digests.get(name, ""))
            except Exception as exc:  # noqa: BLE001
                err = str(exc)
                self.events.put(("call", lambda: self._on_update_download_failed(info, err, status)))
                return
            self.events.put(("call", lambda: self._on_update_downloaded(info, path, then_apply)))

        threading.Thread(target=work, name="update-download", daemon=True).start()

    def _on_update_download_failed(self, info: "updater.ReleaseInfo", error: str,
                                   status: Optional[tk.StringVar]) -> None:
        self._update_downloading = False
        dlog_warn("update", f"download failed: {error}")
        self._set_update_button(None)
        if status is not None:
            status.set(self.t("update_failed", error=error))
        else:
            self._append(self.t("update_failed", error=error))

    def _on_update_downloaded(self, info: "updater.ReleaseInfo", path: Path, then_apply: bool) -> None:
        self._update_downloading = False
        self._update_ready = (info, path)
        self._set_update_button(self.t("update_btn_ready", version=info.version))
        if then_apply:
            self._append(self.t("update_ready_log", version=info.version))
            self._apply_self_update()
        else:
            self._tell_ready(info.version)

    def _set_update_button(self, text: Optional[str], enabled: bool = True) -> None:
        btn = getattr(self, "btn_update_ready", None)
        if btn is None:
            return
        try:
            if text is None:
                btn.pack_forget()
                return
            btn.configure(text=text)
            btn.state(["!disabled"] if enabled else ["disabled"])
            if not btn.winfo_ismapped():
                btn.pack(side="right", padx=(0, 10))
        except tk.TclError:
            pass

    def _on_update_ready_click(self) -> None:
        ready = self._update_ready
        if ready is not None:
            self._show_update_dialog(ready[0])

    def _show_changelog(self) -> None:
        """v4.1.4: the change log at any time; an update that is already out is offered in the same window."""
        self._show_update_dialog(self._update_seen.offer)

    def _show_update_dialog(self, info: Optional["updater.ReleaseInfo"]) -> None:
        """``info`` = the version to change to; without one only the change log (and what is being built)."""
        t = self.t
        old = getattr(self, "_update_win", None)
        if old is not None:
            try:
                old.destroy()
            except tk.TclError:
                pass
        building = self._update_seen.building
        win = tk.Toplevel(self.root)
        self._update_win = win
        win.title(t("update_title") if info or building else t("upd_log_btn"))
        width, height = min(1080, win.winfo_screenwidth() - 80), min(780, win.winfo_screenheight() - 120)
        win.geometry(f"{width}x{height}")
        win.minsize(640, 420)
        win.configure(bg=PANEL)
        win.transient(self.root)
        if info is not None:
            head = t("update_available", version=info.version, current=__version__, edition=updater.EDITION)
            if building is not None:
                head += "\n" + t("upd_building_offer", newer=building.version, version=info.version)
        elif building is not None:
            head = t("upd_building", version=building.version) + " " + (
                t("upd_building_auto", minutes=self.settings.update_pending_minutes) if update_auto.looks(self.settings)
                else t("upd_building_manual"))
        else:
            head = t("update_current", version=__version__, edition=updater.EDITION)
        ttk.Label(win, text=head, padding=(14, 12, 14, 6), wraplength=width - 40, justify="left").pack(fill="x")
        bar = ttk.Frame(win, padding=(14, 8, 14, 14))
        bar.pack(side="bottom", fill="x")
        status = tk.StringVar(value="")
        ttk.Label(win, textvariable=status, style="Muted.TLabel", padding=(14, 6, 14, 0),
                  wraplength=width - 40, justify="left").pack(side="bottom", fill="x")
        ChangelogFrame(win, t, self.settings, (info or building).version if info or building else __version__,
                       self._update_seen.releases, lambda fn: self.events.put(("call", fn)),
                       {"field": FIELD, "text": TEXT, "accent": ACCENT, "panel": PANEL},
                       fetch=updater.fetch_releases, go_back=self._go_back
                       ).pack(fill="both", expand=True, padx=14)
        ttk.Button(bar, text=t("update_later_btn") if info else t("free_skipped_close"), command=win.destroy).pack(side="right")
        if info is None:
            return
        self_asset = self._self_update_asset(info)
        if self_asset is not None:
            running = self._running_game_count()
            copy = self_update.detect_copy()
            hints = [t("update_self_hint_games", count=running) if running else t("update_self_hint")]
            if copy.kind == self_update.KIND_ONEFILE and copy.folder is not None:
                hints.append(t("update_onefile_hint", folder=str(copy.folder)))
            if self_update.needs_elevation(copy):
                hints.append(t("update_admin_hint"))
            status.set("\n".join(hints))
            btn_now = ttk.Button(bar, text=t("update_now_btn"), style="Accent.TButton")

            def now() -> None:
                btn_now.state(["disabled"])
                ready = self._update_ready
                if ready is not None and ready[0].version == info.version and ready[1].is_file():
                    self._apply_self_update()
                    if not self._update_applying:  # it did not work out: the button may be used again
                        self._enable_widget(btn_now)
                else:
                    self._start_update_download(info, status=status, then_apply=True)

            btn_now.configure(command=now)
            self._update_now_btn = btn_now
            btn_now.pack(side="left")
        else:
            setup = info.asset_for("Setup") if sys.platform == "win32" else None
            installed = updater.is_installed_copy()
            if setup is not None and installed:
                btn_install = ttk.Button(bar, text=t("update_install_btn"), style="Accent.TButton")

                def install() -> None:
                    btn_install.state(["disabled"])
                    name, url = setup

                    def progress(done: int, total: int) -> None:
                        pct = f" {done * 100 // total} %" if total else ""
                        self.events.put(("call", lambda: status.set(t("update_downloading") + pct)))

                    def work() -> None:
                        try:
                            path = updater.download(url, name, progress, sha256=info.digests.get(name, ""))
                        except Exception as exc:
                            err = str(exc)  # "exc" is gone once the except block ends; the lambda runs later
                            self.events.put(("call", lambda: (status.set(t("update_failed", error=err)),
                                                              btn_install.state(["!disabled"]))))
                            return
                        self.events.put(("call", lambda: (self._run_installer(path),
                                                          self._enable_widget(btn_install))))

                    threading.Thread(target=work, name="update-download", daemon=True).start()

                btn_install.configure(command=install)
                btn_install.pack(side="left")
            if not installed:
                status.set(t("update_portable_hint"))
        ttk.Button(bar, text=t("update_open_page_btn"),
                   command=lambda: webbrowser.open(info.page_url)).pack(side="left", padx=(8, 0))
        button_rows.wrap(bar)

    def _running_game_count(self) -> int:
        total = 0
        for sched, owned in ((self.playtime_scheduler, self._pipeline_owns_playtime),
                             (self.ach_scheduler, self._pipeline_owns_ach)):
            if sched is not None and not owned and sched.fixed_seconds is None:
                total += len(sched.snapshot().running)
        return total

    def _apply_self_update(self, quietly: bool = False) -> None:
        """Swap the files, hand the running games over, restart into the new version."""
        ready = self._update_ready
        if ready is None or self._update_applying:
            return
        info, zip_path = ready
        copy = self_update.detect_copy()
        self._update_applying, self._update_quiet = True, quietly
        self._show_count(None)
        self.status.set(self.t("update_applying", version=info.version))
        self._set_update_button(self.t("update_applying", version=info.version), enabled=False)
        try:
            self.root.update_idletasks()
        except tk.TclError:
            pass

        def work() -> None:
            # Admin rights (all-users installation): the task of update_permission, else Windows asks
            # once. The window stays alive and the games keep running whatever the answer is.
            try:
                exe = update_tools.install(zip_path, info, quietly)     # on failure nothing has changed
            except Exception as exc:  # noqa: BLE001
                err = exc  # "exc" is gone once the except block ends
                self.events.put(("call", lambda: self._on_self_update_failed(info, err)))
                return
            self.events.put(("call", lambda: self._finish_self_update(info, copy, exe)))

        threading.Thread(target=work, name="update-apply", daemon=True).start()

    @staticmethod
    def _enable_widget(widget: "ttk.Button") -> None:
        try:
            widget.state(["!disabled"])
        except tk.TclError:
            pass  # its window is closed

    def _on_self_update_failed(self, info: "updater.ReleaseInfo", exc: Exception) -> None:
        self._update_applying = False
        self._set_update_button(self.t("update_btn_ready", version=info.version))
        btn = getattr(self, "_update_now_btn", None)
        if btn is not None:
            self._enable_widget(btn)
        if isinstance(exc, self_update.ElevationDeclined):
            dlog_info("update", "the Windows question was declined, nothing changed")
            self.status.set(self.t("update_admin_declined"))
            messagebox.showinfo(self.t("update_title"), self.t("update_admin_declined"))
            return
        dlog_error("update", f"update could not be applied: {exc}")
        if self._update_quiet:
            text = self.t("upd_auto_failed", version=info.version, error=str(exc))
            self.status.set(text)
            self._append(text)
            self._tray_tell(text)
            return
        messagebox.showerror(self.t("update_title"), self.t("update_apply_failed", error=str(exc)))

    def _finish_self_update(self, info: "updater.ReleaseInfo", copy: "self_update.CopyInfo", new_exe: Path) -> None:
        """The new files are in place: hand the running games over and restart."""
        if self._update_quiet and (self._question_open() or self._tied_up()):
            self.root.after(1000, lambda: self._finish_self_update(info, copy, new_exe))   # let them finish first
            return
        dlog_info("update", f"v{info.version} is in place ({copy.kind}), handing over and restarting")
        self._restart_with(self_update.restart_command(
            new_exe, os.getpid(), copy.exe if copy.kind == self_update.KIND_ONEFILE else None))

    def _open_qt_window(self) -> None:
        """v4.0.1: restart with the Qt window; the running games go on."""
        why = window_choice.problem(window_choice.QT)
        if why:
            messagebox.showwarning(self.t("title"), why)
            return
        self.settings.ui_window = window_choice.QT
        self._save_settings(self.settings)
        self._restart_with(window_choice.restart_command())

    def _look_for_setup(self) -> None:
        """Somebody started the Setup by hand: hand the games over, wait outside and come back (v4.1.6)."""
        if self._closing or getattr(self, "_closing_for_update", False):
            return
        if self._setup_live.tick(self.settings.setup_live_update) is not None:
            if not self._update_applying:
                self._append(self.t("setup_live_log"))
                self._restart_with(None)
                return
            self._setup_live.refuse()
        self.root.after(setup_live.POLL_MS, self._look_for_setup)

    def _wait_for_setup(self) -> None:
        """The very last step of this window; its program files are replaced meanwhile."""
        self.root.withdraw()
        self.root.update_idletasks()
        cache_store.close_all()
        self._setup_live.stand_by(update_tools.baton_file(), self.settings.setup_live_wait_minutes)
        try:
            self._setup_live.start_again()
        except OSError as exc:
            dlog_error("update", f"could not start the new version: {exc}")
            messagebox.showerror(self.t("update_title"), self.t("update_restart_failed",
                                                                path=sys.executable, error=str(exc)))
        os._exit(0)     # Python's own tidying up would load modules from the replaced .exe

    def _restart_with(self, cmd: Optional[list[str]]) -> None:
        """Hand the running games over and end; ``cmd`` carries on. ``None``: a Setup is waiting for us."""
        records: list[handoff.HandoffJob] = []
        modes: list[str] = []
        for mode_name, attr, owned in (("playtime", "playtime_scheduler", self._pipeline_owns_playtime),
                                       ("achievements", "ach_scheduler", self._pipeline_owns_ach)):
            sched = getattr(self, attr)
            if sched is None or owned or sched.fixed_seconds is not None:
                continue  # test runs and the free-games pipeline stop as usual
            try:
                records += sched.detach_for_handoff()
                modes.append(mode_name)
                setattr(self, attr, None)
            except Exception as exc:  # noqa: BLE001 - then this run just stops like on any close
                dlog_warn("update", f"{mode_name}: hand-over failed: {exc}")
        for mode_name, mode in (("playtime", MODE_IDLE), ("achievements", MODE_ACHIEVEMENTS)):
            waiting = self._take_handoff(mode)  # of the version before, while the library is still being read
            for job in waiting:
                try:
                    handoff.write_worker_handoff(job.stop_file, time.time() + handoff.WORKER_GRACE_SECONDS)
                    records.append(job)
                except OSError as exc:
                    dlog_warn("update", f"[{job.appid}] could not hand the worker over: {exc}")
            if waiting:
                modes.append(mode_name)
        # v4.4.7: pressed Start, but the library was still being read. The next version starts it.
        modes += [m for m in self._start_wishes if m not in modes]
        self._other_prober.memory.add(r.appid for r in records)
        self._other_prober.memory.save()     # Steam still shows them when the next program looks
        try:
            handoff.save_app_handoff(handoff.app_handoff_file(cfg.DATA_DIR, "python"), handoff.Handoff(
                edition="python", old_pid=os.getpid(), created=time.time(), version_from=__version__,
                jobs=records, modes=modes, extra=self._restart_extra()))
        except OSError as exc:
            dlog_warn("update", f"hand-over file not written: {exc}")
        self._restart_cmd = cmd
        self._closing_for_update = True
        self.on_close()

    def _launch_new_version(self) -> None:
        live = getattr(self, "_setup_live", None)
        if live is not None and live.request is not None:
            self._wait_for_setup()
            return
        cmd = getattr(self, "_restart_cmd", None)
        if not cmd:
            return
        self._restart_cmd = None
        try:
            self_update.launch(cmd)
            dlog_info("update", f"started {cmd[0]}")
        except OSError as exc:
            dlog_error("update", f"could not start the new version: {exc}")
            try:
                messagebox.showerror(self.t("update_title"), self.t("update_restart_failed",
                                                                    path=cmd[0], error=str(exc)))
            except tk.TclError:
                pass

    def _run_installer(self, path: Path) -> None:
        """The way with a Setup: close this program first, start the Setup as the very last step.

        v3.9.3: it was the other way round. The Setup opened on top of the
        "games are still running, quit?" question, found the program running
        and asked to close it.
        """
        any_active = (self.playtime_scheduler is not None or self.ach_scheduler is not None
                      or self.pipeline_active or self._free_scan_active)
        if any_active and not messagebox.askyesno(self.t("title"), self.t("confirm_quit")):
            return
        self._installer_path = path
        self._closing_for_update = True
        self.on_close()

    def _launch_installer(self) -> None:
        path = getattr(self, "_installer_path", None)
        if path is None:
            return
        self._installer_path = None
        dlog_info("update", f"starting installer {path}")
        try:
            if sys.platform == "win32":
                # /SIAUPDATE: the Setup waits for this window to go instead of asking.
                os.startfile(str(path), arguments="/SIAUPDATE")  # type: ignore[attr-defined,call-arg]
            else:
                subprocess.Popen([str(path)])
        except OSError as exc:
            messagebox.showerror(self.t("update_title"), self.t("update_failed", error=str(exc)))

    def on_close(self, *, defer_destroy_ms: int = 50, ask: bool = True) -> None:
        """``ask`` False: "Stop everything and quit" has already asked and stopped (v4.4.0)."""
        if getattr(self, "_closing", False):
            return
        self._login_stop.set()
        if self.phone_login is not None:
            self.phone_login.stop()
        if self._event_desk is not None:
            self._event_desk.stop()
        if getattr(self, "card_farmer", None) is not None:
            self.card_farmer.stop()
        any_active = (self.playtime_scheduler is not None or self.ach_scheduler is not None
                      or self.pipeline_active or self._free_scan_active)
        if any_active:
            if ask and not getattr(self, "_closing_for_update", False) \
                    and not messagebox.askyesno(self.t("title"), self.t("confirm_quit")):
                return
            self._closing = True
            self.status.set(self.t("stopping"))
            self.root.update_idletasks()
            self.pipeline_stop.set()
            self._free_scan_stop.set()
            if self.playtime_scheduler is not None:
                self.playtime_scheduler.stop()
            if self.ach_scheduler is not None:
                self.ach_scheduler.stop()
            if self._pipeline_thread is not None and self._pipeline_thread.is_alive():
                self._pipeline_thread.join(timeout=5)
            if self._free_scan_thread is not None and self._free_scan_thread.is_alive():
                self._free_scan_thread.join(timeout=3)
        else:
            self._closing = True
        if self._rgb is not None:               # the old lighting comes back
            self._rgb.close()
        if self.phone_relay is not None:
            self.phone_relay.close()
        if self.phone_push is not None:         # closed before the window was complete
            self.phone_push.close(update=bool(getattr(self, "_closing_for_update", False)))
        self._spic_close()
        self._pkgs_close()
        self._fl_close()
        if getattr(self, "_realtime_feed_after_id", None) is not None:
            try:
                self.root.after_cancel(self._realtime_feed_after_id)  # type: ignore[arg-type]
            except Exception:
                pass
            self._realtime_feed_after_id = None
        try:
            with self._eta_lock:
                try:
                    save_eta_stats(self.eta_stats, cfg.ETA_STATS_FILE)
                except OSError:
                    pass
            review_open.close()
            play_history.stop()
            self._read_form_silently()
            self._save_window_state()
            if getattr(self, "_tray_panel", None) is not None:
                self._tray_panel.destroy()
            if getattr(self, "_tray_icon", None) is not None:
                self._tray_icon.stop()
                self._tray_icon = None
            self._control_stop()
            self._remote_stop()
            self._ai_stop()
            self._dlog.remove_listener(self._on_dlog_entry)
            self._dlog.end_session("clean shutdown" if not getattr(self, "_restart_cmd", None)
                                   else "restart into the new version")
        finally:
            self._launch_new_version()
            self._launch_installer()
            if defer_destroy_ms > 0:
                try:
                    self.root.after(defer_destroy_ms, self._finish_destroy)
                except tk.TclError:
                    self._finish_destroy()
            else:
                self._finish_destroy()

    # -- v3.5.5: window memory, close action, notification-area icon ------------
    def _window_init(self) -> None:
        """Put the window back where it was last time and start following its moves."""
        self._win_normal: Optional[tuple[int, int, int, int]] = None
        self._win_shown = "normal"      # normal | zoomed: how it stood when it was last not minimized
        self._win_spot: Optional[tuple[int, int, int, int]] = None  # where it stood while maximized
        self._win_fullscreen = False
        self._in_tray = False
        self._tray_icon: Optional[tray.TrayIcon] = None
        self._tray_panel: Optional[tray_panel.TrayPanel] = None
        self._tray_next_update = 0.0
        self._tray_modes: Optional[tuple[bool, bool]] = None
        self._tray_failed = False
        self._tray_status_cache: Optional[dict] = None
        self.root.bind("<Configure>", self._on_root_configure, add="+")
        self.root.bind("<Unmap>", self._on_root_unmap, add="+")
        self.root.bind("<F11>", lambda _e: self._toggle_fullscreen(), add="+")
        if not self.settings.remember_window:
            return
        saved = window_memory.load(cfg.WINDOW_FILE)
        if saved is None:
            return
        try:
            monitors = window_memory.list_monitors(self.root.winfo_screenwidth(), self.root.winfo_screenheight())
            (x, y, w, h), mon, how = window_memory.restore_rect(saved, monitors, 640, 480)
            self.root.geometry(window_memory.format_geometry(x, y, w, h))
            self._win_normal = (x, y, w, h)
            self._win_shown = "zoomed" if saved.state == "zoomed" else "normal"
            dlog_info("window", f"restored {saved.state} at {x},{y} {w}x{h} on {mon.name or 'monitor'} ({how})")
            if saved.state == "zoomed":
                self.root.after(50, lambda: self._apply_zoomed((x, y, w, h)))
            elif saved.state == "fullscreen":
                self.root.after(80, lambda: self._toggle_fullscreen(True))
            else:
                # Tk moves a window only when it is idle, and forgets the move when the window is
                # minimized before that (after an update): it then came back on the main monitor.
                self.root.after(50, self.root.update_idletasks)
        except Exception as exc:  # noqa: BLE001 - a bad file must never stop the start
            dlog_warn("window", f"could not restore the window position: {exc}")

    def _apply_zoomed(self, wanted: Optional[tuple[int, int, int, int]] = None) -> None:
        """Maximize on the monitor of ``wanted`` (the restored normal rectangle).

        Tk moves a window only when it is idle. While the start was still busy this timer came
        first, so Windows maximized the window where it was created: on the main monitor (v3.9.9).
        """
        try:
            if wanted is not None:
                self.root.geometry(window_memory.format_geometry(*wanted))
                self.root.update_idletasks()
            self.root.state("zoomed")
            if wanted is not None:
                self.root.update_idletasks()
                if window_memory.on_other_monitor(self.root, wanted):
                    dlog_info("window", "maximized on the wrong monitor, moving it")
                    self.root.state("normal")
                    self.root.geometry(window_memory.format_geometry(*wanted))
                    self.root.update_idletasks()
                    self.root.state("zoomed")
                self._win_normal = wanted
        except tk.TclError:
            try:
                self.root.attributes("-zoomed", True)   # Linux window managers
            except tk.TclError:
                pass

    def _window_state_name(self) -> str:
        if self._win_fullscreen:
            return "fullscreen"
        try:
            state = self.root.state()
        except tk.TclError:
            return "normal"
        if state == "zoomed":
            return "zoomed"
        if state == "iconic":           # v4.2.9: remember how it comes back, not "small"
            back = window_memory.minimized_from_maximized(self.root)
            if back is not None:
                return "zoomed" if back else "normal"
            return getattr(self, "_win_shown", "normal")
        try:
            if bool(self.root.attributes("-zoomed")):   # Linux window managers
                return "zoomed"
        except tk.TclError:
            pass
        return "normal"

    def _on_root_configure(self, event: tk.Event) -> None:
        if event.widget is not self.root:
            return
        try:
            if self.root.state() not in ("normal", "zoomed"):
                return
            name = self._window_state_name()
            if name != "normal":
                self._win_spot = (self.root.winfo_rootx(), self.root.winfo_rooty(),
                                  self.root.winfo_width(), self.root.winfo_height())
            if name == "fullscreen":
                return
            self._win_shown = name
            if name != "normal":
                return
            rect = window_memory.parse_geometry(self.root.wm_geometry())
        except tk.TclError:
            return
        if rect is not None and rect[2] >= 200 and rect[3] >= 150:
            self._win_normal = rect

    def _toggle_fullscreen(self, on: Optional[bool] = None) -> None:
        """F11: fullscreen on/off (remembered like maximized)."""
        want = (not self._win_fullscreen) if on is None else bool(on)
        try:
            self.root.attributes("-fullscreen", want)
            self._win_fullscreen = want
        except tk.TclError:
            self._win_fullscreen = False

    def _save_window_state(self) -> None:
        if not getattr(self.settings, "remember_window", False) or getattr(self, "_in_tray", False):
            return                      # hidden in the tray: the spot was saved when it was hidden
        if not hasattr(self, "_win_normal"):
            return                      # window memory never started (tests build a bare App)
        try:
            rect = self._win_normal or window_memory.parse_geometry(self.root.wm_geometry())
            if rect is None:
                return
            x, y, w, h = rect
            monitors = window_memory.list_monitors(self.root.winfo_screenwidth(), self.root.winfo_screenheight())
            name, spot = self._window_state_name(), getattr(self, "_win_spot", None)
            if name != "normal" and spot is not None:
                x, y, w, h = window_memory.follow_monitor(rect, spot, monitors)
            mon = window_memory.monitor_of(x, y, w, h, monitors)
            state = window_memory.WindowState(x=x, y=y, w=w, h=h, state=name,
                                              monitor=mon.name if mon else "",
                                              monitor_rect=[mon.x, mon.y, mon.w, mon.h] if mon else [])
            if window_memory.save(cfg.WINDOW_FILE, state):
                dlog_debug("window", f"saved {state.state} {x},{y} {w}x{h} on {state.monitor}")
        except (tk.TclError, OSError) as exc:
            dlog_warn("window", f"could not save the window position: {exc}")

    def _tray_wanted(self) -> bool:
        s = self.settings
        return tray.is_supported() and (s.tray_always or s.close_action == "tray" or s.minimize_to_tray or self._in_tray)

    def _tray_sync(self) -> None:
        """Show the icon next to the clock while it is wanted, remove it otherwise."""
        if self._tray_wanted():
            if self._tray_icon is None:
                icon = tray.TrayIcon(f"{self.t('title')} v{__version__}", _find_icon("icon.ico"),
                                     on_click=lambda kind, x, y: self.events.put(("call", lambda: self._tray_click(kind, x, y))),
                                     on_action=lambda a: self.events.put(("call", lambda: self._tray_action(a))))
                icon.set_menu(self._tray_menu(self._tray_status()))
                if icon.start():
                    self._tray_icon = icon
                    self._tray_failed = False
                    dlog_info("tray", "notification-area icon shown")
                else:
                    if not self._tray_failed:       # the tick tries again, e.g. until the taskbar is there after sign-in
                        dlog_warn("tray", f"notification-area icon not available: {icon.error}")
                    self._tray_failed = True
                    icon.stop()
        elif self._tray_icon is not None:
            self._tray_icon.stop()
            self._tray_icon = None

    def _tray_status(self) -> dict:
        try:
            self._tray_status_cache = self.remote_status()
        except Exception as exc:  # noqa: BLE001
            dlog_debug("tray", f"status for the tray failed: {exc}")
        return self._tray_status_cache or {}

    def _tray_menu(self, status: dict) -> list:
        t = self.t
        items = [tray.MenuItem.info(f"🎮 {t('title')} v{__version__}"), tray.MenuItem.sep()]
        for card in tray_panel.mode_lines(status, t):
            state = t("tray_state_" + card["state"])
            pct = "" if card["state"] == "off" else f" – {card['fraction'] * 100:.0f} %"
            items.append(tray.MenuItem.info(f"{card['title']}: {state}{pct}"))
        pt_on = self.playtime_scheduler is not None
        ach_on = self.ach_scheduler is not None
        items += [
            tray.MenuItem.sep(),
            tray.MenuItem(t("tray_show_overview"), "overview"),
            tray.MenuItem(t("tray_open"), "open", default=True),
            tray.MenuItem.sep(),
            tray.MenuItem(t("tray_stop_playtime" if pt_on else "tray_start_playtime"),
                          "playtime_stop" if pt_on else "playtime_start"),
            tray.MenuItem(t("tray_stop_achievements" if ach_on else "tray_start_achievements"),
                          "achievements_stop" if ach_on else "achievements_start"),
            tray.MenuItem.sep(),
            tray.MenuItem(t("stopall_btn"), "stop_all"),
            tray.MenuItem(t("stopall_quit_btn"), "stop_all_quit"),
        ]
        return items

    def _tray_tick(self, now: float) -> None:
        modes = (self.playtime_scheduler is not None, self.ach_scheduler is not None)
        if now < self._tray_next_update and modes == self._tray_modes:
            return
        self._tray_modes = modes
        if self._tray_icon is None:
            self._tray_next_update = now + 15.0
            self._tray_sync()
            return
        self._tray_icon.check()
        started = time.monotonic()
        status = self._tray_status()
        self._tray_next_update = now + tray.refresh_pause(time.monotonic() - started, self._in_tray)
        self._tray_icon.set_menu(self._tray_menu(status))
        self._tray_icon.set_tooltip(f"{self.t('title')} – {tray_panel.summary_line(status, self.t)}")

    def _tray_say(self, title: str, text: str) -> None:
        """A note in the corner of the screen; unlike a message box nothing waits for it."""
        if self._tray_icon is not None:
            self._tray_icon.notify(title, text)

    def _tray_click(self, kind: str, x: int, y: int) -> None:
        if kind in ("double", "balloon"):
            self._show_from_tray()
        elif kind == "left":
            self._toggle_tray_panel(x, y)

    def _toggle_tray_panel(self, x: int, y: int) -> None:
        if self._tray_panel is None:
            self._tray_panel = tray_panel.TrayPanel(self.root, self.t, self.t("title"), self._tray_status,
                                                    on_open=self._show_from_tray, on_quit=self._quit_from_tray)
        monitors = window_memory.list_monitors(self.root.winfo_screenwidth(), self.root.winfo_screenheight())
        mon = window_memory.monitor_of(x - 1, y - 1, 2, 2, monitors) or window_memory.primary_of(monitors)
        self._tray_panel.toggle(x, y, mon.work)

    def _tray_action(self, action: str) -> None:
        if action == "open":
            self._show_from_tray()
        elif action == "overview":
            try:
                x, y = self.root.winfo_pointerxy()
            except tk.TclError:
                x, y = 0, 0
            self._toggle_tray_panel(x, y)
        elif action == "quit":
            self._quit_from_tray()
        elif action == "stop_all":
            self._stop_all()
        elif action == "stop_all_quit":
            self._stop_all_quit()
        elif action == "achievements_start":
            # unlocking is never started blindly from a menu: show the window and ask like the button does
            self._show_from_tray()
            if messagebox.askyesno(self.t("title"), self.t("tray_confirm_achievements")):
                self.remote_action(action, {"confirm": True})
        else:
            self.remote_action(action, {})
        self._tray_next_update = 0.0

    def _hide_to_tray(self) -> bool:
        """Hide the window; the icon next to the clock brings it back. False = no tray here."""
        self._save_window_state()       # before _in_tray: a hidden window is not saved
        self._in_tray = True
        self._tray_sync()
        if self._tray_icon is None:
            self._in_tray = False
            return False
        self._tray_was_state = self._window_state_name()
        self.root.withdraw()
        if not self.settings.tray_hint_shown:
            self.settings.tray_hint_shown = True
            self._save_settings()
            self._tray_icon.notify(self.t("title"), self.t("tray_hint_bubble"))
        self._append(self.t("tray_hidden_log"))
        return True

    def _show_from_tray(self) -> None:
        if self._tray_panel is not None:
            self._tray_panel.hide()
        was = getattr(self, "_tray_was_state", "normal")
        self._in_tray = False
        try:
            self.root.deiconify()
            if was == "zoomed":
                self._apply_zoomed()
            self.root.lift()
            self.root.attributes("-topmost", True)
            self.root.after(200, lambda: self.root.attributes("-topmost", False))
            self.root.focus_force()
        except tk.TclError:
            pass
        self._tray_sync()

    def _minimize_or_tray(self) -> None:
        """Autostart 'minimized': into the notification area when the tray is in use, else the taskbar."""
        s = self.settings
        if (s.close_action == "tray" or s.minimize_to_tray) and self._hide_to_tray():
            return
        self.root.iconify()

    def _on_root_unmap(self, event: tk.Event) -> None:
        if event.widget is not self.root or not self.settings.minimize_to_tray or self._in_tray:
            return
        # the minimize button: let Windows finish the animation, then hide into the tray
        self.root.after(10, lambda: self.root.state() == "iconic" and self._hide_to_tray())

    def _quit_from_tray(self) -> None:
        if self._in_tray:
            self._show_from_tray()
        self.on_close()

    def on_window_close(self) -> None:
        """The window's X. Depending on Settings: ask, hide next to the clock, or quit."""
        action = self.settings.close_action
        if action == "ask" and tray.is_supported():
            action = self._ask_close_action()
            if action is None:
                return
        if action == "tray" and self._hide_to_tray():
            return
        if action == "tray":               # no notification area on this system
            self.root.iconify()
            return
        self.on_close()

    def _ask_close_action(self) -> Optional[str]:
        """Small dialog: 'Keep running next to the clock' / 'Quit' / cancel, with 'remember'."""
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("close_ask_title"))
        win.transient(self.root)
        win.resizable(False, False)
        win.configure(bg=PANEL)
        result: dict = {"action": None}
        remember = tk.BooleanVar(value=False)
        frame = ttk.Frame(win, padding=18)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("close_ask_title"), style="Header.TLabel").pack(anchor="w")
        ttk.Label(frame, text=t("close_ask_text"), wraplength=440, justify="left").pack(anchor="w", pady=(6, 12))
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x")

        def pick(action: Optional[str]) -> None:
            result["action"] = action
            win.destroy()

        ttk.Button(buttons, text=t("close_ask_tray"), style="Accent.TButton",
                   command=lambda: pick("tray")).pack(side="left")
        ttk.Button(buttons, text=t("close_ask_quit"), command=lambda: pick("quit")).pack(side="left", padx=(8, 0))
        ttk.Button(buttons, text=t("close_ask_cancel"), command=lambda: pick(None)).pack(side="right")
        ttk.Checkbutton(frame, text=t("close_ask_remember"), variable=remember).pack(anchor="w", pady=(12, 0))
        win.bind("<Escape>", lambda _e: pick(None))
        win.protocol("WM_DELETE_WINDOW", lambda: pick(None))
        win.grab_set()
        self.root.wait_window(win)
        action = result["action"]
        if action and remember.get():
            self.settings.close_action = action
            if "close_action" in self.vars:
                self.vars["close_action"].set(t("close_action_" + action))
            self._save_settings()
        return action

    def _read_form_silently(self) -> None:
        """Save what is in the form without nagging about invalid fields."""
        s = self.settings
        s.api_key = self.vars["api_key"].get().strip()
        s.steam_id = self.vars["steam_id"].get().strip()
        s.excluded = parse_excluded(self.vars["excluded"].get())
        s.watch_for_new_games = bool(self.vars["watch_for_new_games"].get())
        s.pause_when_playing = bool(self.vars["pause_when_playing"].get())
        s.pause_ignore = play_detect.parse_ignore_list(self.vars["pause_ignore"].get())
        self._other_device_apply()
        s.steam_library = self._steam_library_mode()
        self._editor_apply()
        self._pace_apply()
        self._share_apply()
        self._limit_apply()
        self._stop_apply()
        self._family_apply()
        self._spic_apply()
        self._pkgs_apply()
        self._accounts_apply()
        self._events_apply()
        self._push_apply()
        self._relay_apply()
        self._phone_login_apply()
        self._tripwire_apply()
        self._rank_apply()
        self._morning_apply()
        self._rgb_apply()
        self._cli_apply()
        try:
            s.auto_refresh_minutes = max(0, min(int(str(self.vars["auto_refresh_minutes"].get()).strip()), 1440))
        except (KeyError, ValueError):
            pass
        s.unlock_achievements = False
        s.cleanup_steam_leftovers = bool(self.vars["cleanup_steam_leftovers"].get())
        s.check_updates = bool(self.vars["check_updates"].get())
        self._sync_update_options()
        self._sync_autostart_vars_to_settings()
        self._sync_window_vars_to_settings()
        self._sync_refund_vars_to_settings()
        s.debug_log_level = normalize_log_level(self._selected_debug_level())
        self._sync_free_vars_to_settings()
        self._sync_log_secrets()
        try:
            s.hours_per_game = max(0.0, float(str(self.vars["hours_per_game"].get()).replace(",", ".").strip()))
        except ValueError:
            pass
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
        try:
            s.achievements_delay_max_seconds = max(0.0, float(str(self.vars["achievements_delay_max_seconds"].get()).replace(",", ".")))
        except ValueError:
            pass
        s.achievements_natural = bool(self.vars["achievements_natural"].get())
        s.achievements_order = normalize_achievements_order(self._selected_ach_order())
        s.ach_count_library = bool(self.vars["ach_count_library"].get())
        s.ach_count_steam = bool(self.vars["ach_count_steam"].get())
        self._read_reach_options(s)
        s.catalog_cache = bool(self.vars["catalog_cache"].get())
        self._save_settings(s)


def _find_icon(filename: str = "icon.ico") -> Optional[Path]:
    bases = [Path(getattr(sys, "_MEIPASS", ROOT)), ROOT]
    for base in bases:
        candidate = base / "assets" / filename
        if candidate.is_file():
            return candidate
    return None


def _wait_for_previous_version(timeout: float = 15.0) -> None:
    """v3.6.8: right after an update, let the old window close completely first (ports, tray icon)."""
    old_pid, _ = self_update.parse_after_update(sys.argv[1:])
    if not old_pid:
        return
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline and handoff.pid_alive(old_pid):
        time.sleep(0.2)


def main() -> None:
    _wait_for_previous_version()
    version_back.come_back()
    enable_windows_dpi_awareness()
    root = tk.Tk()
    if sys.platform == "win32":
        icon = _find_icon("icon.ico")
        if icon is not None:
            try:
                root.iconbitmap(default=str(icon))
            except tk.TclError:
                pass
    else:
        icon_png = _find_icon("icon.png")
        if icon_png is not None:
            try:
                photo = tk.PhotoImage(file=str(icon_png))
                root.iconphoto(True, photo)
                root._icon_photo = photo  # type: ignore[attr-defined]  # keep strong reference
            except tk.TclError:
                pass
    apply_theme(root)
    finish_move(root, App)
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
