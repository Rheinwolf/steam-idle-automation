"""Settings (config.json) and progress (done.json) stored in a selectable shared or local folder."""

from __future__ import annotations

import ctypes
import json
import os
import shutil
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from glob import escape as glob_escape
from pathlib import Path
from typing import Iterable, Optional

from . import credstore, env_paths, safe_store, secret_box
from .debug_log import (LOG_ALL, LOG_IMPORTANT, LOG_LEVELS, LOG_OFF, clamp_rotate_keep, clamp_rotate_mb,
                        normalize_log_level)
from .playlists import PAID_DEFAULTS as _PAID_DEFAULTS, SPLIT_DEFAULTS as _SPLIT_DEFAULTS
from .stop_all import PARTS as _STOP_PARTS

_BOOM_KINDS = ("game", "free", "app", "tool", "extra", "family")      # self_destruct.KINDS, which must not be imported here

APP_NAME = "Steam Idle Automation"
ROOT = Path(__file__).resolve().parent.parent.parent

STORAGE_DOCUMENTS = "documents"
STORAGE_LOCAL = "local"
STORAGE_APPDATA = "appdata"
STORAGE_CUSTOM = "custom"
STORAGE_MODES = (STORAGE_DOCUMENTS, STORAGE_LOCAL, STORAGE_APPDATA, STORAGE_CUSTOM)
DATA_FILES = ("config.json", "done.json", "achievements_done.json", "claimed_free.json", "rank_hunter.json", "market_watch.json", "card_drops.json")
# v1.1.9: caches move along to a new data folder too (never overwritten there) – rebuilding the
# whole Steam catalog takes days, so a folder change must not throw it away.
CACHE_FILES = ("free_cache.json", "profile_features_cache.json", "steam_catalog.json",
               "appdetails_cache.json", "store_tags_cache.json", "license_kinds_cache.json", "prices_cache.json",
               "beat_times.json", "protondb_cache.json", "store_bundles.json", "steam_packages.json", "market_catalog.json", "price_history.json", "inventory_log.json", "card_swaps.json", "friend_hours.json", "game_news.json", "friend_achievements.json", "card_buy.json", "steam_tags.json", "ach_extras_cache.json", "changelog_cache.json", "family.json", "steam_cache.db", "market_history.db")   # v1.3.1: all caches in one SQLite file (the .json names: left-overs)


def is_frozen() -> bool:
    """True when running inside a packaged executable (e.g. PyInstaller)."""
    return bool(getattr(sys, "frozen", False))


def app_dir() -> Path:
    """Folder containing the executable (frozen) or the repository root (source).

    Inside a macOS ``.app`` bundle (``Foo.app/Contents/MacOS/Foo``), returns the
    parent folder containing ``Foo.app`` so ``portable.flag`` and user-supplied
    ``libsteam_api.dylib`` placed next to the app bundle are picked up cleanly.

    Inside a Linux AppImage the program runs from a temporary read-only mount
    that changes on every start; the folder holding the ``.AppImage`` file
    (``$APPIMAGE``) is returned instead.
    """
    if is_frozen():
        # Only a real, absolute path to an ``.AppImage`` file counts: a stray or
        # crafted variable must not move the data folder somewhere else.
        appimage = env_paths.appimage() if sys.platform.startswith("linux") else ""
        if appimage:
            return Path(appimage).resolve().parent
        exe_dir = Path(sys.executable).resolve().parent
        if (
            sys.platform == "darwin"
            and exe_dir.name == "MacOS"
            and exe_dir.parent.name == "Contents"
            and exe_dir.parent.parent.suffix == ".app"
        ):
            return exe_dir.parent.parent.parent
        return exe_dir
    return ROOT


def documents_dir(home: Optional[Path] = None, platform: Optional[str] = None) -> Path:
    """Return the user's Documents folder (respecting Windows folder redirection)."""
    plat = sys.platform if platform is None else platform
    if plat == "win32" and home is None:
        try:
            buf = ctypes.create_unicode_buffer(260)
            # CSIDL_PERSONAL = 5 (My Documents / Dokumente)
            if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf) == 0 and buf.value:  # type: ignore[attr-defined]
                return Path(buf.value)
        except (AttributeError, OSError):
            pass
    home_dir = Path.home() if home is None else Path(home)
    return home_dir / "Documents"


def appdata_dir(appdata: Optional[str] = None, home: Optional[Path] = None,
                platform: Optional[str] = None) -> Path:
    plat = sys.platform if platform is None else platform
    home_dir = Path.home() if home is None else Path(home)
    if plat == "win32":
        base = Path(appdata) if appdata else Path(env_paths.folder("APPDATA") or (home_dir / "AppData" / "Roaming"))
        return base / APP_NAME
    if plat == "darwin":
        return home_dir / "Library" / "Application Support" / APP_NAME
    base = env_paths.xdg_dir("XDG_CONFIG_HOME", ".config") if home is None else home_dir / ".config"
    return base / "steam-idle-automation"


def location_pointer_file(localappdata: Optional[str] = None, home: Optional[Path] = None,
                          platform: Optional[str] = None) -> Path:
    """Small per-user pointer storing which data folder mode the user selected."""
    plat = sys.platform if platform is None else platform
    home_dir = Path.home() if home is None else Path(home)
    if plat == "win32":
        base = Path(localappdata) if localappdata else Path(
            env_paths.folder("LOCALAPPDATA", "APPDATA") or (home_dir / "AppData" / "Local")
        )
        return base / APP_NAME / "location.json"
    if plat == "darwin":
        return home_dir / "Library" / "Application Support" / APP_NAME / "location.json"
    base = env_paths.xdg_dir("XDG_CONFIG_HOME", ".config") if home is None else home_dir / ".config"
    return base / "steam-idle-automation" / "location.json"


def _is_writable(folder: Path) -> bool:
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / f".write_test_{os.getpid()}"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return True
    except OSError:
        return False


def load_storage_choice(pointer_file: Optional[Path] = None,
                        executable_dir: Optional[Path] = None) -> tuple[str, str]:
    """Return ``(mode, custom_dir)``. Default is ``documents`` (shared across all versions)."""
    exe_dir = app_dir() if executable_dir is None else Path(executable_dir)
    if (exe_dir / "portable.flag").is_file():
        return STORAGE_LOCAL, ""
    ptr = location_pointer_file() if pointer_file is None else Path(pointer_file)
    try:
        data = json.loads(ptr.read_text(encoding="utf-8"))
        mode = str(data.get("mode", STORAGE_DOCUMENTS))
        custom = str(data.get("custom_dir", "")).strip()
        if mode in STORAGE_MODES:
            return mode, custom
    except (OSError, ValueError, AttributeError):
        pass
    return STORAGE_DOCUMENTS, ""


def save_storage_choice(mode: str, custom_dir: str = "", pointer_file: Optional[Path] = None) -> None:
    if mode not in STORAGE_MODES:
        raise ValueError(f"Unknown storage mode: {mode}")
    ptr = location_pointer_file() if pointer_file is None else Path(pointer_file)
    _write_json(ptr, {"mode": mode, "custom_dir": custom_dir.strip()})


def resolve_data_dir(mode: Optional[str] = None, custom_dir: str = "",
                     frozen: Optional[bool] = None, executable_dir: Optional[Path] = None,
                     appdata: Optional[str] = None, home: Optional[Path] = None,
                     platform: Optional[str] = None, pointer_file: Optional[Path] = None) -> Path:
    """Resolve the active data directory for config, progress and logs.

    * ``documents`` (default): ``Documents\\Steam Idle Automation`` – shared by
      Installer, Portable EXE and source runs alike.
    * ``local``: next to the executable / ``python -m steam_idle.entry`` (falls back to ``documents``
      if that folder is read-only, e.g. under ``Program Files``).
    * ``appdata``: ``%APPDATA%\\Steam Idle Automation`` (Windows) / ``~/.config/…``.
    * ``custom``: user-picked folder path.
    """
    exe_dir = app_dir() if executable_dir is None else Path(executable_dir)
    if mode is None:
        mode, saved_custom = load_storage_choice(pointer_file=pointer_file, executable_dir=exe_dir)
        if not custom_dir:
            custom_dir = saved_custom
    if mode == STORAGE_CUSTOM and custom_dir.strip():
        return Path(custom_dir.strip())
    if mode == STORAGE_APPDATA:
        return appdata_dir(appdata=appdata, home=home, platform=platform)
    if mode == STORAGE_LOCAL:
        is_exe = is_frozen() if frozen is None else frozen
        if not is_exe or (not (exe_dir / "installed.flag").is_file() and _is_writable(exe_dir)):
            return exe_dir
        if (exe_dir / "portable.flag").is_file():
            return exe_dir
    return documents_dir(home=home, platform=platform) / APP_NAME


def migrate_data_files(target_dir: Path, sources: Iterable[Path], overwrite: bool = False) -> list[str]:
    """Copy existing config/progress files into ``target_dir`` without deleting originals."""
    target_dir.mkdir(parents=True, exist_ok=True)
    target_resolved = target_dir.resolve()
    copied: list[str] = []
    for src in sources:
        try:
            if not src.is_dir() or src.resolve() == target_resolved:
                continue
        except OSError:
            continue
        found_any = False
        for name in (*DATA_FILES, *sorted(p.name for p in src.glob("play_history_*.json"))):
            src_file = src / name
            dst_file = target_dir / name
            if src_file.is_file() and (overwrite or not dst_file.is_file()):
                try:
                    shutil.copy2(src_file, dst_file)
                    copied.append(name)
                    found_any = True
                except OSError:
                    pass
        _copy_accounts(src / "accounts", target_dir / "accounts", overwrite)
        if found_any:
            break
    return copied


def _copy_accounts(source: Path, target: Path, overwrite: bool) -> None:
    """v1.5.9: the lists of the other Steam accounts (not the Mini-Browser logins, like above)."""
    top, goal = os.path.abspath(source), os.path.abspath(target)
    names = [os.path.relpath(f, top) for f in (*Path(top).glob("*.json"), *Path(top).glob("*/*.json"))]
    try:
        for name in names:
            src_file, dst_file = os.path.abspath(os.path.join(top, name)), os.path.abspath(os.path.join(goal, name))
            if not src_file.startswith(top + os.sep) or not dst_file.startswith(goal + os.sep):
                continue
            if overwrite or not os.path.isfile(dst_file):
                os.makedirs(os.path.dirname(dst_file), exist_ok=True)
                shutil.copy2(src_file, dst_file)
    except OSError:
        pass


DATA_DIR = resolve_data_dir()
CONFIG_FILE = DATA_DIR / "config.json"
DONE_FILE = DATA_DIR / "done.json"
ACHIEVEMENTS_DONE_FILE = DATA_DIR / "achievements_done.json"
CLAIMED_FREE_FILE = DATA_DIR / "claimed_free.json"
FREE_CACHE_FILE = DATA_DIR / "cache" / "free_cache.json"
FREE_WATCH_FILE = DATA_DIR / "free_watch.json"
ETA_STATS_FILE = DATA_DIR / "eta_stats.json"
LOGIN_PROFILE_DIR = DATA_DIR / "steam_login_profile"
LOG_FILE = DATA_DIR / "steam_idle.log"
WINDOW_FILE = DATA_DIR / "window_python.json"   # v1.1.2: where the main window was (monitor, spot, size)
SERVER_STARTS = ("playtime", "achievements", "both", "resume", "none")   # v1.5.5 "steam-idle serve"
_custom_log_dir = ""
CLOSE_ACTIONS = ("ask", "tray", "quit")
# v1.4.6: how far the Steam-profile check reaches and how fast it reads store pages
PROFILE_SCAN_SCOPES = ("library", "catalog")
PROFILE_PAGE_DELAY_MIN = 1.0
PROFILE_PAGE_DELAY_MAX = 60.0


CACHE_SUBDIR = "cache"
CACHE_DIR = DATA_DIR / CACHE_SUBDIR             # v1.1.9: caches live in a folder of their own
_custom_cache_dir = ""


def default_cache_dir(data_dir: Optional[Path] = None) -> Path:
    """Where caches go when no folder of their own was chosen: ``<data folder>\\cache``."""
    return Path(data_dir or DATA_DIR) / CACHE_SUBDIR


def cache_dir_roots() -> tuple[str, ...]:
    """Places a cache folder of its own may live in (v1.1.9).

    Your user folder, the app's own folder, the data folder, the temp folder, other drives
    (Windows: every drive but the system drive; macOS/Linux: /Volumes, /media, /mnt, /run/media).
    System folders such as ``C:\\Windows`` or ``/etc`` are never accepted.
    """
    roots: list[str] = []
    for base in (Path.home(), app_dir(), DATA_DIR, Path(tempfile.gettempdir())):
        try:
            roots.append(os.path.realpath(str(base)))
        except (OSError, RuntimeError, ValueError):
            pass
    if sys.platform == "win32":
        system_drive = (os.environ.get("SystemDrive") or "C:").upper().rstrip("\\")
        roots += [f"{letter}:\\" for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if f"{letter}:" != system_drive]
    else:
        roots += ["/Volumes/", "/media/", "/mnt/", "/run/media/"]
    return tuple(r if r.endswith(("/", "\\")) else r + os.sep for r in roots)


def check_cache_dir(custom: str) -> Optional[Path]:
    """The cleaned-up custom cache folder, or ``None`` when it is not a place we write caches to."""
    raw = (custom or "").strip()
    if not raw or "\x00" in raw:
        return None
    try:
        expanded = os.path.expanduser(raw)
        if not os.path.isabs(expanded):
            return None
        named = os.path.realpath(expanded)
    except (OSError, RuntimeError, ValueError):
        return None
    if sys.platform == "win32":
        named = named[:1].upper() + named[1:]                 # "f:\\Games" is "F:\\Games"
    roots = cache_dir_roots()
    if named.startswith(roots):                               # v1.8.3: the folder keeps its capital letters
        return Path(named)
    real = os.path.normcase(named)
    if real.startswith(tuple(os.path.normcase(r) for r in roots)):
        return Path(real)
    return None


def resolve_cache_dir(custom: str = "", data_dir: Optional[Path] = None) -> Path:
    checked = check_cache_dir(custom)
    if checked is None:
        checked = check_cache_dir(str(default_cache_dir(data_dir)))
    return checked if checked is not None else default_cache_dir(data_dir)


def set_cache_dir(custom: str = "") -> Path:
    """Point every cache path at ``custom`` (``""`` = ``<data folder>\\cache``)."""
    global CACHE_DIR, FREE_CACHE_FILE, _custom_cache_dir
    _custom_cache_dir = (custom or "").strip() if check_cache_dir(custom or "") is not None else ""
    CACHE_DIR = resolve_cache_dir(_custom_cache_dir)
    FREE_CACHE_FILE = CACHE_DIR / "free_cache.json"
    return CACHE_DIR


def set_log_dir(custom: str = "") -> Path:
    """v1.8.3: write ``steam_idle.log`` to ``custom`` (``""`` = the data folder). Returns the folder."""
    global LOG_FILE, _custom_log_dir
    checked = check_cache_dir(custom or "")
    _custom_log_dir = str(checked) if checked is not None else ""
    folder = checked if checked is not None else DATA_DIR
    LOG_FILE = folder / "steam_idle.log"
    return folder


def move_cache_files(target: Path, sources: Iterable[Path]) -> list[str]:
    """v1.1.9: move every cache file (and its .bak/.lock/… side files) into ``target``.

    Only files that ``target`` does not have yet are moved; nothing is ever overwritten,
    and a file that cannot be moved stays where it is (it is read from there no more,
    the cache is simply loaded again from Steam).
    """
    moved: list[str] = []
    try:   # v1.3.1: the database must be closed before it can move
        from . import cache_store
        cache_store.close_all()
    except Exception:  # noqa: BLE001
        pass
    checked_target = check_cache_dir(str(target))      # only folders inside the known roots
    if checked_target is None:
        return moved
    target = checked_target
    try:
        target.mkdir(parents=True, exist_ok=True)
        target_real = target.resolve()
    except OSError:
        return moved
    for raw_src in sources:
        src = check_cache_dir(str(raw_src))
        if src is None:
            continue
        try:
            if not src.is_dir() or src.resolve() == target_real:
                continue
        except OSError:
            continue
        for name in CACHE_FILES:
            sides = sorted(src.glob(glob_escape(name) + ".*")) + sorted(src.glob(glob_escape(name) + "-*"))
            if name.endswith(".db") and (target / name).exists():
                continue   # never mix the write-ahead log of one database with another one
            for src_file in [src / name] + sides:
                dst_file = target / src_file.name
                if not src_file.is_file() or src_file.is_symlink() or dst_file.exists():
                    continue
                try:
                    shutil.move(str(src_file), str(dst_file))
                    if src_file.name == name:
                        moved.append(name)
                except OSError:
                    pass
        _move_pictures(src / "cover_cache", target / "cover_cache")
    return moved


def _move_pictures(src: Path, target: Path) -> None:
    """v1.6.8: the game pictures go along; only the app's own files, and never over an existing one."""
    try:
        if not src.is_dir() or src.is_symlink():
            return
        target.mkdir(parents=True, exist_ok=True)
        for file in list(src.iterdir()):
            ours = file.suffix == ".jpg" and file.stem.isdigit() or file.name == "pictures.json"
            if ours and file.is_file() and not file.is_symlink() and not (target / file.name).exists():
                shutil.move(str(file), str(target / file.name))
        src.rmdir()                       # only works when nothing else is in there
    except OSError:
        pass


def set_data_dir(path: Path) -> Path:
    """Update the active data paths in place (used when switching storage in Settings)."""
    global DATA_DIR, CONFIG_FILE, DONE_FILE, ACHIEVEMENTS_DONE_FILE, CLAIMED_FREE_FILE, FREE_CACHE_FILE, FREE_WATCH_FILE, ETA_STATS_FILE, LOGIN_PROFILE_DIR, LOG_FILE, WINDOW_FILE
    DATA_DIR = Path(path)
    CONFIG_FILE = DATA_DIR / "config.json"
    DONE_FILE = DATA_DIR / "done.json"
    ACHIEVEMENTS_DONE_FILE = DATA_DIR / "achievements_done.json"
    CLAIMED_FREE_FILE = DATA_DIR / "claimed_free.json"
    FREE_CACHE_FILE = DATA_DIR / "free_cache.json"
    FREE_WATCH_FILE = DATA_DIR / "free_watch.json"
    ETA_STATS_FILE = DATA_DIR / "eta_stats.json"
    LOGIN_PROFILE_DIR = DATA_DIR / "steam_login_profile"
    set_log_dir(_custom_log_dir)
    WINDOW_FILE = DATA_DIR / "window_python.json"
    set_cache_dir(_custom_cache_dir)
    return DATA_DIR


def ensure_data_dir() -> list[str]:
    """Ensure the active data folder exists and import existing data on first launch."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if CONFIG_FILE.is_file():
        return []
    return migrate_data_files(DATA_DIR, [app_dir(), appdata_dir()])

STEAM_PARALLEL_LIMIT = 32  # Steam refuses more games at the same time

# Achievement queue & overview sort orders
ACH_ORDER_PROGRESS = "progress"
ACH_ORDER_MOST = "most_achievements"
ACH_ORDER_LEAST = "least_achievements"
ACH_ORDER_MOST_OPEN = "most_open"
ACH_ORDER_NAME_ASC = "name_asc"
ACH_ORDER_NAME_DESC = "name_desc"
ACH_ORDER_RANDOM = "random"
ACH_ORDER_MODES = (
    ACH_ORDER_PROGRESS,
    ACH_ORDER_MOST,
    ACH_ORDER_LEAST,
    ACH_ORDER_MOST_OPEN,
    ACH_ORDER_NAME_ASC,
    ACH_ORDER_NAME_DESC,
    ACH_ORDER_RANDOM,
)


# Playtime queue & overview sort orders
PT_ORDER_LEAST_LEFT = "least_left"   # closest to the target first (default)
PT_ORDER_MOST_LEFT = "most_left"
PT_ORDER_NAME_ASC = "name_asc"
PT_ORDER_NAME_DESC = "name_desc"
PT_ORDER_RANDOM = "random"
PT_ORDER_MOST_DONE = "most_done"     # v3.1.7: the largest part of its target behind it first
PT_ORDER_MODES = (
    PT_ORDER_LEAST_LEFT,
    PT_ORDER_MOST_LEFT,
    PT_ORDER_MOST_DONE,
    PT_ORDER_NAME_ASC,
    PT_ORDER_NAME_DESC,
    PT_ORDER_RANDOM,
)


def normalize_playtime_order(value: object) -> str:
    """Return a valid playtime sort order code, falling back to ``least_left``."""
    raw = str(value or "").strip().lower()
    return raw if raw in PT_ORDER_MODES else PT_ORDER_LEAST_LEFT


def normalize_achievements_order(value: object) -> str:
    """Return a valid achievements sort order code, falling back to ``progress``."""
    raw = str(value or "").strip().lower()
    return raw if raw in ACH_ORDER_MODES else ACH_ORDER_PROGRESS

# Multiplayer / anti-cheat games that should never be idled.
DEFAULT_EXCLUDED = {
    730: "Counter-Strike 2",
    570: "Dota 2",
    440: "Team Fortress 2",
    578080: "PUBG: BATTLEGROUNDS",
    1172470: "Apex Legends",
    252490: "Rust",
    359550: "Tom Clancy's Rainbow Six Siege",
    271590: "Grand Theft Auto V",
    3240220: "Grand Theft Auto V Enhanced",
}


_STORE_SEARCH_COLUMNS = ("appid", "name", "kind", "ach", "price", "discount", "ppa", "reviews", "released",
                         "deck", "beat", "proton", "tags", "owned")


# AI interface: key, lowest, highest, recommended value
BROWSER_LIMITS = (("browser_port", 1024, 65535, 8767), ("browser_lock_tries", 3, 100, 10), ("browser_lock_seconds", 10, 3600, 60))
AI_LIMITS = (("ai_max_page", 10, 1000, 200), ("ai_lock_tries", 3, 100, 10), ("ai_lock_seconds", 10, 3600, 60))


@dataclass
class Settings:
    def __getattr__(self, name: str) -> Any:
        """v3.1.7: "plan.<plan>.<block>.<key>" is a value of the Playtime plan, see :func:`plans.value`."""
        if name.startswith("plan."):
            from . import plans
            return plans.value(self, name)
        raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")

    api_key: str = ""
    steam_id: str = ""
    hours_per_game: float = 12.0
    max_parallel: int = 30
    skip_above_hours: float = 100.0  # 0 = never skip because of playtime
    excluded: list[int] = field(default_factory=lambda: sorted(DEFAULT_EXCLUDED))
    unlock_achievements: bool = False
    achievements_max_parallel: int = 1       # separate concurrency for Achievements mode (1–32)
    achievements_max: int = 0                # 0 = unlock all achievements per game
    achievements_delay_seconds: float = 0.0  # 0 = instant; >0 = wait N seconds between achievements
    achievements_delay_max_seconds: float = 0.0  # > delay = random pause between the two (natural unlocking)
    achievements_natural: bool = False       # most common achievements first (worldwide unlock rate)
    # v1.6.6 (slot_share.py): Playtime uses every place and lends some to Achievements
    slot_share: bool = False
    slot_share_total: int = 32
    slot_share_pick: str = "most_left"
    slot_share_same_game: bool = True
    slot_share_resume: str = "first"
    slot_share_batch: int = 1
    slot_share_wait_minutes: float = 60.0
    slot_share_keep_minutes: float = 5.0
    slot_share_min_run_minutes: float = 0.0
    slot_share_return_seconds: float = 30.0
    slot_share_slow_minutes: float = 30.0
    slot_share_slow_max: int = 0
    # v1.9.5 rank hunter (rank_hunter.DEFAULTS explains every key)
    rank_card: bool = True
    rank_view: str = "all"
    rank_table: bool = True
    rank_paid_unsold: bool = False
    rank_goal_mode: str = "list"
    rank_goals: str = "10000; 20000; 50000; 100000; 250000; 500000; 1000000"
    rank_step_hours: int = 2000
    rank_step_rows: int = 5
    rank_far_goal: int = 100_000
    rank_clock: str = "seconds"
    rank_titles: bool = True
    rank_decimals: int = 3
    rank_split: bool = True
    rank_live_rate: int = 10
    rank_days: str = "total"
    rank_pace: str = "auto"
    rank_window_days: int = 7
    rank_min_hours: int = 12
    rank_history_days: int = 0
    rank_count_free: bool = True
    rank_count_apps: bool = True
    rank_count_tools: bool = True         # v4.0.6
    rank_count_family: bool = False
    rank_ladder: bool = False
    rank_ladder_area: str = "country"
    rank_ladder_minutes: int = 10
    rank_ladder_rows: int = 5
    rank_ladder_patron: bool = False
    rank_ladder_refresh: bool = True
    rank_ladder_refresh_hours: int = 4
    rank_stripes: str = "rows"
    rank_cards_first: bool = True
    rank_places: bool = True
    rank_place_step: int = 0
    rank_place_rows: int = 5
    rank_place_since: str = "day"
    ladder_key: str = ""                   # own Steam Ladder key
    # v3.0.7 a party when the total reaches a goal (milestones.DEFAULTS explains every key)
    party_on: bool = True
    party_goals: str = "20000"
    party_source: str = "own"
    party_view: str = "all"
    party_late_days: int = 7
    party_show: str = "note"
    party_animate: bool = True
    party_wait_play: bool = True
    party_quiet: bool = True
    party_quiet_from: int = 22
    party_quiet_to: int = 8
    party_phone: bool = True
    party_humor: bool = True
    party_pic_form: str = "wide"
    party_pic_look: str = "auto"
    party_pic_name: str = ""
    party_pic_date: bool = True
    party_pic_days: bool = True
    party_pic_games: bool = True
    # v1.6.9 Steam Families (family.DEFAULTS explains every key)
    family_enabled: bool = True
    include_family: bool = True
    family_show_all: bool = True
    family_owner_column: bool = True
    family_playtime: bool = True
    family_idle: bool = False
    family_achievements: bool = False
    family_quiet_days: int = 14
    family_min_copies: int = 1
    family_max_parallel: int = 0
    family_guard_own_days: int = 0
    family_skip_members: list[str] = field(default_factory=list)
    family_refresh_hours: int = 24
    # v1.7.5 games without a licence (licence.DEFAULTS explains both)
    licence_check: bool = True
    licence_retry_days: int = 7
    # v2.4.5 achievements of DLCs this account does not have (dlc_sets.DEFAULTS explains all of them)
    dlc_check: bool = True
    dlc_archived: bool = True
    dlc_retry_days: int = 7
    dlc_click_minutes: int = 10
    dlc_prices: bool = True
    dlc_price_hours: int = 24
    dlc_button: bool = True
    # v2.5.9 achievement sets and their goals (ach_sets.DEFAULTS explains all of them)
    achs_on: bool = True
    achs_run: bool = True
    achs_goal: int = 100
    achs_goal_dlc: int = 100
    achs_pick: str = "common"
    achs_sort: str = "steam"
    achs_show: str = "all"
    achs_single: bool = True
    achs_column: bool = True
    achs_english: bool = False
    # v1.9.9 (limit_watch.py): you start a game yourself while Steam's 32 places are full
    limit_watch: bool = True
    limit_watch_action: str = "room"
    limit_watch_room_default: bool = True    # v2.1.7: False/missing = "tell" may be the old default (limit_watch.py)
    limit_watch_pick: str = "most_left"
    limit_watch_total: int = 32
    limit_watch_seconds: float = 5.0
    limit_watch_after_seconds: float = 0.0
    limit_watch_repeat_minutes: float = 0.0
    limit_watch_desktop: bool = True
    limit_watch_phone: bool = True
    # v1.9.8 year in review (idle_review.DEFAULTS)
    review_top: int = 8                      # games on the duty list, 3-12
    review_ach_runs: bool = True             # runs that only unlock achievements count as well
    review_names: bool = True                # names of games, also in saved pictures
    review_humor: bool = True                # the reference letter with a wink
    review_animate: bool = True              # pages turn, the stamp comes down
    review_remind: bool = True               # a line on the statistics page around New Year
    review_steam: bool = True                # page with the numbers of Steam Replay (v2.6.8)
    review_steam_compare: bool = True        # what the app recorded next to it
    review_steam_months: bool = True         # hours per month
    review_steam_top: int = 5                # most played games, 0-10
    review_steam_open: str = "browser"       # the button opens Steam Replay in: browser | steam
    # v1.5.4 playthrough pace (unlock_pacing.DEFAULTS): order and pauses like a real playthrough
    ach_pace_mode: str = "manual"            # manual (the options above) | global | friend
    ach_pace_basis: str = "game"             # game | achievement
    ach_pace_hours: float = 10.0
    ach_pace_minutes: float = 15.0
    ach_pace_even_share: int = 25
    ach_pace_jitter: int = 30
    ach_pace_min_gap_seconds: float = 20.0
    ach_pace_max_gap_minutes: float = 180.0
    ach_pace_first_delay_minutes: float = 5.0
    ach_pace_friend: str = ""
    ach_pace_friend_speed: float = 1.0
    ach_pace_missing: str = "global"
    ach_pace_fallback: str = "global"
    # v2.5.4: several profiles, what makes a good template, quiet nights
    ach_pace_more: str = ""
    ach_pace_pick: str = "first"              # first (that fits) | most (achievements)
    ach_pace_take: str = "both"               # both | order (only the order)
    ach_pace_stretch: str = "speed"           # speed | total (the whole game takes ach_pace_hours/minutes)
    ach_pace_min_cover: int = 20
    ach_pace_max_bulk: int = 50
    ach_pace_keep_days: int = 30
    ach_pace_night: bool = False
    ach_pace_night_from: int = 23
    ach_pace_night_to: int = 7
    ach_pace_night_spread: int = 45
    ach_pace_games: dict = field(default_factory=dict)      # {AppID: profile} a template of its own
    # v1.6.5 quickest 100 %, guide search and unlocks per day (ach_extras.DEFAULTS)
    ach_fast_sort: str = "effort"
    ach_fast_max_open: int = 0
    ach_fast_min_rate: float = 0.0
    ach_fast_min_progress: int = 0
    ach_fast_only_started: bool = False
    ach_fast_hide_excluded: bool = False
    ach_fast_hide_limited: bool = False
    ach_fast_free_games: bool = True
    ach_fast_relative: bool = True
    ach_fast_overlap: int = 75
    ach_fast_rarity: float = 0.7
    ach_rates_days: int = 30
    ach_scan_parallel: int = 4
    ach_scan_delay_ms: int = 200
    ach_guide_site: str = "steam"
    ach_guide_custom: str = ""
    ach_guide_words: str = ""
    ach_guide_quotes: bool = False
    ach_guide_order: str = "trend"
    ach_chart_span: int = 90
    ach_chart_group: str = "day"
    ach_chart_source: str = "auto"
    ach_chart_log: bool = False
    ach_chart_total: bool = False
    achievements_order: str = ACH_ORDER_PROGRESS  # queue & overview ordering for Achievements mode
    ach_count_library: bool = True           # v1.0.9: show the app's own count (every game in the library)
    ach_count_steam: bool = True             # v1.0.9: show the count as the Steam profile does it
    ach_table_on: bool = True                # v2.2.1: table library / free packages / all of Steam in the Achievements tab
    ach_table_games: bool = True             # … with the number of games
    ach_table_have: bool = True              # … with what is unlocked already
    ach_table_gone: bool = False             # … count games that are no longer sold as well
    ach_table_only_games: bool = False       # … last row without demos and software
    catalog_cache: bool = False              # v1.1.9: cache answers for EVERY app on Steam, not only the library
    log_dir: str = ""                        # v1.8.3: own folder for steam_idle.log ("" = data folder)
    connect_settings: str = "old"            # v2.1.5: connecting an old folder: whose settings count: old (the folder) | new (this PC)
    move_compare: str = "content"            # v1.8.3: moving folders compares: content (SHA-256) | size
    move_originals: str = "delete"           # v1.8.3: originals after the comparison: delete | keep
    cache_dir: str = ""                      # v1.1.9: own folder for all caches ("" = <data folder>\\cache)
    cache_storage: str = "file"              # v1.3.1: "file" = steam_cache.db · "memory" = RAM only, gone at exit
    cache_refresh: dict = field(default_factory=dict)  # v1.3.1: {cache: {"unit": never|minutes|hours|days, "every": N}}
    catalog_memory: str = "auto"             # v2.0.2: "full" = whole catalog in RAM · "part" = most of it stays in the file
    catalog_memory_auto_gb: int = 24         # "auto": the whole catalog from this much built-in RAM on (2–1024)
    catalog_memory_entries: int = 5000       # "part": full entries that stay in RAM (500–400000)
    catalog_prices: bool = False             # v1.3.1: keep prices (current + lowest ever) for the whole catalog
    profile_scan_scope: str = "catalog"      # v1.4.6: Steam-profile check: "library" only or library + "catalog"
    profile_page_delay: float = 2.0          # v1.4.6: seconds between two store pages of the profile check
    playtime_order: str = PT_ORDER_LEAST_LEFT     # queue & overview ordering for Playtime mode
    language: str = ""  # "" = automatic
    language_autofetch: bool = True          # v3.6.0: fetch a missing language file by itself (language_store)
    test_appid: int = 480
    # What counts as "library" (all on by default = really everything)
    include_games: bool = True
    include_free: bool = True       # free licenses (free-to-play, free weekends kept, …)
    include_apps: bool = True       # programs (until v4.0.5 tools as well)
    include_tools: bool = True      # v4.0.6: what Steam calls a tool (dedicated servers, editors, SDKs)
    include_demos: bool = False     # v4.0.6: demos get playtime, see demo_check.py
    include_unclear: bool = False   # v4.0.6: titles Steam does not call anything; only counts while demos are off
    include_extra: bool = True      # AppIDs typed in by hand
    extra_appids: list[int] = field(default_factory=list)
    name_filter: str = ""           # only titles whose name contains this text
    steam_path: str = ""            # "" = find the Steam folder automatically
    cleanup_steam_leftovers: bool = True  # remove empty shadercache dirs & orphaned registry keys for uninstalled games
    auto_refresh_minutes: int = 3         # 0 = off; periodically refresh library while Playtime/Achievements is active
    watch_for_new_games: bool = True      # when finished, stay in Standby/Pause waiting for new games until Stop
    check_updates: bool = True            # update_mode "off": still look on start and tell
    update_auto_download: bool = True     # until v1.7.6; follows update_mode for an older version of the other program
    # v1.7.1 (updater.OPTIONS): a version whose files are still being built, and the change log window
    update_unfinished: str = "previous"   # previous = newest finished one | wait | early = as soon as our file is there
    update_pending_minutes: int = 15      # ... and this often while a new version is being built
    update_log_language: str = ""         # "" = language of the program
    update_log_others: bool = False       # also changes of the other program and the phone app
    update_log_tests: bool = False        # also the lines about new tests
    # v1.7.7 (updater.OPTIONS, update_auto): automatic updates like on a phone
    update_check_start: bool = True       # update_watch: look right after the start
    update_check_plan: str = "every"      # every ... | push = when told (update_push)
    update_check_every: int = 6
    update_check_unit: str = "hours"      # minutes | hours | days | weeks | months
    update_push_rest_hours: int = 24      # v1.8.5, push: look this often anyway
    update_push_spread_seconds: int = 30  # push: wait a random time up to this after the message
    update_mode: str = "load"             # off | load (and tell) | auto (install by itself, games keep running)
    update_install_when: str = "unused"   # unused | away | no_games | start | now
    update_quiet_minutes: int = 5         # unused/away: for this long
    update_hours_on: bool = False         # only between these hours of the day
    update_hours_from: int = 2
    update_hours_to: int = 7
    update_countdown_seconds: int = 30    # notice before it starts, 0 = without
    update_later_hours: int = 4           # what "Later" means
    update_min_age_hours: int = 0         # let others try a new version first
    update_min_gap_hours: int = 0         # at least this long between two automatic updates
    update_tell_after: bool = True        # say afterwards what was installed
    update_back_updates: str = "stay"     # v2.2.0, after a downgrade: stay = off, but told | quiet = off | keep
    update_back_backup: bool = True       # copy settings and lists before a downgrade ...
    update_back_keep: int = 5             # ... and keep so many copies
    setup_live_update: bool = True        # v1.7.3: a Setup may swap the files of the running program, games keep going
    setup_live_wait_minutes: int = 10     # v1.7.3: longest wait for that Setup, 1-60 (setup_live.WAIT_RANGE)
    setup_show: str = "first"             # v2.9.1: setup assistant: "first" start only · "always" · "never" (setup_guide)
    setup_seen: int = 0                   # v2.9.1: edition of the assistant that was closed last (0 = never seen)
    risk_seen: int = 0                    # v4.1.9: edition of the notice about Steam's rules that was confirmed (0 = never)
    setup_todo: list[str] = field(default_factory=list)   # v2.9.1: what it leaves for afterwards (setup_guide.TODO)
    setup_folder: str = ""                # v2.9.1: where the caches shall move to, "" = the standard folder
    autostart: bool = False               # L: start with the operating system (sign-in entry of this edition)
    autostart_resume: bool = True         # L: after an autostart, carry on with the modes that were running
    autostart_minimized: bool = True      # L: an autostart opens the window minimized
    autostart_delay: int = 60             # L: seconds to wait after Steam is seen before resuming (0–900)
    start_order: str = "staged"           # v2.0.4: "staged" = window and overview first, the rest after · "together"
    start_wait_seconds: int = 3           # staged: pause after the overview is there (0-120)
    start_pause_seconds: int = 2          # staged: pause between two parts (0-60)
    start_limit_seconds: int = 90         # staged: go on without the overview after this long (10-600)
    start_pages: str = "quiet"            # v2.5.6: pages behind the overview: "quiet" moment after the start · "needed" · "together"
    start_pages_seconds: int = 1          # quiet: the mouse has to rest this long before the next page is made (0-30)
    close_action: str = "ask"             # v1.1.2: the window's X: "ask" | "tray" (keep running next to the clock) | "quit"
    minimize_to_tray: bool = False        # v1.1.2: the minimize button also hides into the notification area
    tray_always: bool = True              # v1.8.7: the icon next to the clock is there as long as the program runs
    tray_keep_shown: bool = True          # v2.7.0: Windows lost "always show this icon": switch it on again
    tray_shown: bool = False              # v2.7.0: the user had switched the icon on in the taskbar settings
    remember_window: bool = True          # v1.1.2: reopen on the same monitor, spot, size and maximized/fullscreen
    tray_hint_shown: bool = False         # v1.1.2: the "still running next to the clock" bubble was shown once
    # v1.9.7: "Stop everything" / "Stop everything and quit" (stop_all.py)
    stop_all_buttons: str = "both"        # at the top of the window: "both" | "stop" | "quit" | "none"
    stop_all_ask: str = "never"           # "never" | "running" | "always"
    stop_all_parts: list = field(default_factory=lambda: list(_STOP_PARTS))
    stop_all_hold: str = "manual"         # automatic starts afterwards: "manual" (rest) | "minutes" | "none"
    stop_all_hold_minutes: int = 60
    stop_quit_ask: str = "never"
    stop_quit_wait_seconds: int = 15      # what games get to end cleanly before they are killed
    stop_quit_resume: bool = True         # the next autostart carries on with what ran
    stop_quit_server: bool = True         # also ends a server mode that runs on its own
    # v2.0.8: playlists and "paid games only" (playlists.py explains every key)
    playlists: list = field(default_factory=list)
    playlist_active: str = ""             # what a Playtime run takes: "" = library, "@paid", "@free", "@free_first", "@paid_first", "@touch" or the id of a list
    playlist_paid: dict = field(default_factory=lambda: dict(_PAID_DEFAULTS))
    playlist_split: dict = field(default_factory=lambda: dict(_SPLIT_DEFAULTS))     # v3.0.3: free / paid one after the other
    # v3.0.3: "every game for a few minutes" (playlists.TOUCH), so that none stays "never played"
    touch_minutes: int = 5                # every game gets this much playtime, 1-600
    touch_games: str = "all"              # all | free_first | paid_first | free | paid
    touch_extra_minutes: int = 1          # runs this much longer, Steam counts whole minutes and a little late
    touch_parallel: int = 0               # games at the same time, 0 = as many as the settings say
    # v3.1.7: the Playtime plan, block after block (plans.py explains it); the keys above only count while there is none
    plans: list = field(default_factory=list)
    plan_active: str = ""                 # the id of a plan
    # v3.1.6: what "Save" does to a running Playtime run
    run_save_restart: str = "all"         # all (stop every game, then begin again) | needed (only games whose time changes)
    # v3.0.3: the list a view begins with (list_start.py explains the values)
    list_start_tab: str = "all"           # all | open | done | skipped
    list_start_when: str = "switch"       # switch (every time a view is opened) | start (only when the program starts)
    list_start_playtime: str = ""         # "" = as above, or one of the four names
    list_start_achievements: str = ""     # ... here also "checked"
    list_start_free: str = ""
    # v2.8.0: the dice "What do I play today?" (game_dice.py explains the values)
    dice_state: str = "any"               # any | new (never really played) | started | forgotten
    dice_time: int = 0                    # playthrough at most … hours, 0-500 (0 = never mind)
    dice_time_from: int = 0               # ... and at least
    dice_genres: list = field(default_factory=list)     # Steam's numbers of the genres, empty = all
    dice_players: str = "any"             # any | solo | coop | couch | multi
    dice_installed: str = "any"           # any | yes | no
    dice_reviews: int = 0                 # percent positive at least, 0-100 (0 = never mind)
    dice_count: int = 1                   # games per throw, 1-6
    dice_weight: str = "equal"            # comes up more often: equal | new | reviews | short | forgotten
    dice_real: bool = True                # take off the time this program idled
    dice_new_hours: int = 1               # up to this playtime a game counts as never really played, 0-100
    dice_rest_days: int = 180             # "forgotten": not played for so many days, 1-3650
    dice_repeat: int = 20                 # the last … suggestions do not come up again, 0-500
    dice_free: bool = True                # free games too
    dice_family: bool = True              # games of the Steam family too
    dice_apps: bool = False               # programs too (v4.0.6, until then together with the next ones)
    dice_tools: bool = False              # tools too
    dice_demos: bool = False              # demos too
    dice_other: bool = False              # soundtracks and the rest too
    dice_unknown: bool = False            # also games Steam or IGDB tells nothing about
    dice_match: str = "all"               # own conditions: all | any
    dice_conds: list = field(default_factory=list)      # own conditions, like in collections_auto_rules
    dice_never: list = field(default_factory=list)      # AppIDs that never come up
    dice_last: list = field(default_factory=list)       # what came up, latest first
    dice_animate: bool = True
    # v3.0.8: the catch-up calculator for the ranking of one game (chase.py explains the values)
    chase_pace: str = "nonstop"           # my own hours a day: nonstop | weeks (the last two) | own
    chase_pace_hours: int = 12            # ... typed in, 1-24
    chase_lead: int = 1                   # so many hours ahead counts as passed, 0-10000
    chase_still: bool = True              # columns: the other one stops, goes on as before, runs around the clock
    chase_same: bool = True
    chase_nonstop: bool = True
    chase_sort: str = "hours"             # hours | soon (who is passed first)
    chase_refresh_hours: int = 12         # read public profiles again after so long, 0-720 (0 = only with the button)
    chase_game: int = 0                   # the game looked at last
    chase_rivals: dict = field(default_factory=dict)    # AppID -> players with their readings
    # v2.6.6: self-destruct mode, the whole library at once (self_destruct.py). That it runs is never saved.
    boom_timer_seconds: int = 120         # wait before "Start" can be clicked, never less than 120
    boom_kinds: list = field(default_factory=lambda: list(_BOOM_KINDS))
    boom_excluded: bool = False           # True = also start the games of the exclusion list
    boom_wave: int = 10                   # games that start together …
    boom_wave_pause: float = 1.0          # … and the seconds until the next ones
    boom_minutes: int = 0                 # ends by itself after so long, 0 = until somebody stops it
    boom_min_free_mb: int = 0             # emergency brake: ends when less memory is free, 0 = off
    boom_low_priority: bool = True        # the games leave the processor to the window and the log
    boom_resume: bool = True              # what ran before carries on afterwards
    boom_backup: bool = True              # copies of settings, lists and databases before the start
    boom_beat_seconds: float = 1.0        # how often the crash log notes the state of the PC
    boom_keep_logs: int = 10
    boom_what: str = "idle"               # idle = the whole library | real = the installed games, really started | both
    boom_phone: bool = False              # may a phone start it? Off counts for admin phones too, stopping always works
    boom_real_pause: float = 5.0          # seconds between two real games
    boom_real_max: int = 0                # at most so many real games, 0 = all that are installed
    boom_real_grace: int = 10             # seconds a real game has to close by itself, then it is ended by force
    refund_guard: bool = True             # do not idle games that may still be refunded
    refund_guard_days: int = 14           # Steam's refund window: bought less than X days ago …
    refund_guard_hours: float = 2.0       # … and played less than Y hours
    remote_enabled: bool = False          # phone remote: serve the remote page + API on remote_port
    remote_port: int = 8765
    remote_address: str = ""              # address in the QR code, "" = the first one (home network)
    remote_token: str = ""                # pairing code, generated when the remote is first turned on
    remote_tls: bool = True               # HTTPS with the PC's own certificate (pinned by the phone)
    remote_cert_renew: str = "start"      # "never" | "start" (every program start) | "interval"
    remote_cert_every: int = 30           # with "interval": renew after this many …
    remote_cert_unit: str = "days"        # … "days" or "weeks"
    remote_pair_secret: str = ""          # proves renewed certificates to paired phones; new with "New code"
    # v2.5.7: every phone by itself, with rights (see phones.py)
    remote_phones: str = ""               # the paired phones with their secrets (stored encrypted)
    remote_new_role: str = "control"      # what a newly paired phone may do, and the shared code: "read" | "control"
    remote_control_login: bool = True     # phones that may control may sign in to Steam as well; off = only admin phones
    remote_sync_phones: bool = True  # v3.1.5: the paired phones have the same settings as this PC, see ``chat_sync``
    remote_control_settings: bool = True  # … and change the settings of this program (v2.9.8); off = only admin phones
    remote_read_log: bool = True          # phones that may only look see the log too
    remote_friends: str = "all"           # which phones see the comparison with friends (v3.2.1): all | control | admin | off
    remote_paid: str = "admin"            # … and what was paid for the games (v3.3.0): all | control | admin | off
    remote_wishes: str = "all"            # … and the wishlist with its prices (v3.3.3): all | control | admin | off
    remote_saves: str = "all"             # … and which games have savegame backups (v3.3.4): all | control | admin | off
    remote_level: str = "all"             # … and the Steam level with the way to the next one (v3.3.5): all | control | admin | off
    remote_steam_check: str = "all"       # … and the Steam check (v3.3.7): all | control | admin | off
    remote_shots: str = "all"             # … and which games have screenshots and copies of them (v3.3.8): all | control | admin | off
    remote_shot_pics: str = "off"         # … and Steam's small pictures of them: off | admin | control | all
    remote_room: str = "all"              # … and how full the drives are, with the installed games (v3.4.0): all | control | admin | off
    remote_trophies: str = "all"          # … and the rarest achievements (v3.4.3): all | control | admin | off
    remote_diary: str = "all"             # … and the diary of what was really played (v3.4.1): all | control | admin | off
    remote_pile: str = "all"              # … and the pile of shame (v3.4.4): all | control | admin | off
    remote_downloads: str = "all"         # … and what Steam is downloading (v3.4.6): all | control | admin | off
    remote_gone: str = "all"              # … and the games that can no longer be bought (v3.4.7): all | control | admin | off
    remote_addons: str = "all"            # … and the DLCs of the own games (v3.4.9): all | control | admin | off
    remote_cloud: str = "all"             # … and the savegames in the Steam Cloud (v3.5.3): all | control | admin | off
    remote_mods: str = "all"              # … and the mods from the Workshop (v3.5.9): all | control | admin | off
    remote_launch: str = "control"        # … and Steam's launch options, to read only (v3.5.0): all | control | admin | off
    remote_players: str = "all"           # … and how many people are playing the own games (v3.5.2): all | control | admin | off
    remote_jotter: str = "control"        # … and the own notes about the games (v3.5.5): all | control | admin | off
    remote_shops: str = "all"             # … and the games from other shops (v3.5.6): all | control | admin | off
    remote_companions: str = "control"    # … and the programs that start with the games (v3.5.8): all | control | admin | off
    remote_friend_achievements: str = "same"    # … and that of the achievements (v3.2.6): same (as the line above) | all | control | admin | off
    remote_night: str = "same"            # … and the game night with friends (v3.6.7): same (as the hours of the friends) | all | control | admin | off
    remote_relay_admin: bool = True       # admin phones may manage the other phones on the road too
    remote_phone_note: bool = True        # message on this PC when a phone was paired
    remote_relay_pair: bool = True        # a new phone may be paired through the mailbox (v2.7.2)
    remote_invite_minutes: int = 10       # how long such a QR code is valid
    remote_invite_phones: int = 1         # how many phones it lets in
    remote_away_days: int = 0             # sign off phones that did not ask for so many days, 0 = never
    remote_patch_show: bool = True        # the phone list shows the day of Android's security update (v2.9.4)
    remote_patch_days: int = 90           # … and points it out when it is more days old than that, 0 = never
    # v2.5.8 messenger between this PC and the phones, end-to-end encrypted (see chat_options.py)
    chat_on: bool = True
    chat_between: bool = True             # phones may write to each other
    chat_read_only: bool = True           # phones that may only look may write
    chat_road: bool = True                # also over the own Cloudflare mailbox
    chat_receipts: bool = True            # tell the others what was read here
    chat_sound: bool = True
    chat_secret: bool = False             # new messages start covered
    chat_enter: bool = True               # Enter sends
    chat_note: str = "name"               # notification on this PC: off | some | name | full
    chat_burn: int = 0                    # new messages destroy themselves so many seconds after reading: 0, 10, 60, 3600, 86400
    chat_keep_days: int = 0               # delete older messages here: 0 = never, 1, 7, 30, 90, 365
    chat_days: int = 14                   # so long letters wait for their reader: 1, 7, 14, 30
    chat_key_days: int = 7                # a new letter key every 1, 7 or 30 days
    # v2.9.5 what this PC has in common with the other devices, once the user has switched that on (see chat_sync.py)
    chat_sync_what: list[str] = field(default_factory=lambda: ["note", "receipts", "secret", "burn", "keep", "keys", "groups"])
    # v2.9.7 … and beyond the messenger: change log, public address, updates
    chat_sync_more: list[str] = field(default_factory=lambda: ["news_others", "news_tests", "net_ask", "update_told", "update_back"])
    ai_enabled: bool = False              # AI assistants (MCP) may read status/lists on http://127.0.0.1:ai_port/mcp
    ai_control: bool = False              # … and may start/stop modes (off = read-only)
    ai_port: int = 8766
    ai_key: str = ""                      # Bearer key of the MCP endpoint, made when first turned on
    ai_blocked_tools: list[str] = field(default_factory=list)  # v1.5.6: MCP tools the AI may not use
    ai_max_page: int = 200                # most rows one search answer may hold (10–1000)
    ai_lock_tries: int = 10               # wrong keys until the endpoint locks (3–100) …
    ai_lock_seconds: int = 60             # … for this long (10–3600)
    ai_plugin_link: bool = False          # ai-connection.json for the Claude plugin/extension ("Connect Claude")
    # v2.7.8 browser extension: shows on Steam's pages what this program knows about a game (see browser_link.py)
    browser_enabled: bool = False         # the extension may ask on http://127.0.0.1:browser_port
    browser_control: bool = True          # … and may start and stop games (off = it only looks)
    browser_prices: bool = True           # v3.2.3 … and may ask what the game on the store page costs and cost at best
    browser_market: bool = True           # v3.6.4 … and may show what things on the market, in the inventory and for a badge are worth
    browser_port: int = 8767
    browser_key: str = ""                 # its own key, made when first turned on (stored encrypted)
    browser_lock_tries: int = 10          # wrong keys until the door locks (3–100) …
    browser_lock_seconds: int = 60        # … for this long (10–3600)
    debug_log_level: str = LOG_IMPORTANT  # "off" | "important" | "all" – continuous file logging level
    log_rotate_mb: int = 10               # split the log file at this size; 0 = never split
    log_keep_files: int = 3               # old parts kept after a split; 0 = keep all of them
    # Free Packages discovery & Auto-Pipeline settings
    free_include_games: bool = True
    free_include_demos: bool = False
    free_include_dlc: bool = True
    free_include_software: bool = True
    free_include_soundtracks: bool = False
    free_include_mods: bool = False
    free_only_achievements: bool = True
    free_only_trading_cards: bool = False
    # v1.5.1 fine filter (see free_filter.py) – defaults = recommended, 0 / [] = filter off
    free_include_playtests: bool = False      # a kind of its own: join playtests
    free_playtest_request: bool = False       # closed ones too: send the "Request access" click
    free_min_rating: int = 0                  # at least this many percent positive reviews
    free_min_reviews: int = 0                 # … out of at least this many reviews
    free_keep_unrated: bool = False           # keep titles nobody reviewed yet
    free_rating_from_base: bool = True        # DLC / demo without reviews: the base game's rating counts
    free_tags_include: list[int] = field(default_factory=list)   # wanted tag IDs
    free_tags_mode: str = "any"               # any | all of them
    free_tags_exclude: list[int] = field(default_factory=list)   # unwanted tag IDs
    free_languages: list[int] = field(default_factory=list)      # wanted languages (Steam's ELanguage)
    free_languages_mode: str = "any"          # any | all of them
    free_language_audio: bool = False         # full audio instead of just interface / subtitles
    free_keep_unknown: bool = True            # keep titles Steam gives no store details for
    free_refine_open: bool = False            # the fine filter box is unfolded
    free_pause_when_playing: bool = True      # hold claiming back while you play a game yourself
    free_pause_resume_minutes: int = 0        # minutes to wait after the game was closed
    free_search_term: str = ""
    free_sort_by: str = "achievements_desc"   # list order
    free_store_sort_by: str = ""              # Store scan order: "" | "Released_DESC" | "Reviews_DESC"
    free_skip_owned: bool = True
    free_owned_from_steam: bool = True     # ask Steam (/dynamicstore/userdata) what the account owns
    free_precheck: bool = True             # skip packages Steam would refuse (base game missing, no store page)
    free_skip_ignored: bool = True         # leave out apps on the Steam ignore list
    free_only_wishlist: bool = False       # only claim apps on the Steam wishlist
    free_only_promos: bool = False         # only limited-time giveaways (-100 %), no free-to-play
    # 🔄 Reload dialog (v0.9.4): what a reload wipes; the last choice is remembered.
    free_reload_search: bool = True        # search cache: list, total, achievement counts (free_cache.json)
    free_reload_details: bool = True       # App-details cache: prices, base games (appdetails_cache.json)
    free_reload_auto_skips: bool = True    # automatic skips (costs money, base game missing, no free SubID …)
    free_reload_manual_skips: bool = False # skips you chose yourself (right-click)
    free_watch_hours: int = 0              # watcher mode (#13): check for new giveaways every N hours, 0 = off
    free_watch_claim: bool = True          # watcher mode claims new giveaways itself (else only reports them)
    # v1.8.4: new free packages from Steam's own list of changes, read without an account (free_live.py)
    free_live: bool = True
    free_live_minutes: int = 5             # look every N minutes
    free_live_first: str = "all"           # in front of the queue: all | timed (limited giveaways) | off
    free_live_claim: bool = False          # add finds at once, also while Free Packages is not running
    free_live_tell: str = "all"            # announce: all | timed | off
    free_live_unreleased: bool = True      # remember packages that are not out yet
    free_live_recheck_hours: int = 6       # look at those again every N hours
    free_live_keep_days: int = 30          # drop a find nobody added after N days
    free_live_catalog: bool = True         # write changed games into the Steam catalog (needs catalog_cache)
    # v2.4.6: free DLCs of the games in the account (free_dlc.DEFAULTS explains all of them)
    free_dlc: bool = True
    free_dlc_own: bool = True
    free_dlc_first: str = "new"
    free_dlc_claim: str = "new"
    free_dlc_always: bool = True
    free_dlc_steam: bool = False
    free_dlc_tell: bool = True
    free_dlc_days: int = 14
    free_dlc_pause_ms: int = 1000
    wishlist_check_hours: int = 0          # E: look at wishlist prices every N hours, 0 = off
    wishlist_min_discount: int = 50        # E: report wishlist games with at least this discount (%), 0 = ignore
    wishlist_max_price: float = 0.0        # E: report discounted wishlist games at or below this price, 0 = ignore
    wishlist_country: str = ""             # E: store country for prices ("" = from the system language)
    # v3.3.3 wishes for single games and messages about the wishlist (see wish_prices.py)
    wp_scope: str = "all"                  # report: all = every game by the rules above | own = only games with a wish of their own
    wp_low: str = "off"                    # the lowest price is a reason as well: off | match = reached | new = beaten
    wp_ends: int = 0                       # remind this many hours before an offer ends, 0-168, 0 = no
    wp_desktop: bool = True                # message on the PC
    wp_phone: bool = True                  # message on the phone
    savegame_dir: str = ""                 # A: savegame backups ("" = <data folder>/savegames)
    savegame_keep: int = 10                # A: manual backups kept per game, 0 = all
    # v3.3.4 savegames backed up by themselves after playing (see save_guard.py)
    asv_on: bool = False
    asv_wait: int = 20                     # seconds between the end of the game and the copy, 5-600
    asv_start: bool = False                # also a copy when a game starts
    asv_every: int = 0                     # also every … minutes while it runs, 0-240, 0 = no
    asv_min: int = 0                       # only after at least … minutes of playing, 0-120
    asv_scope: str = "all"                 # all | only = the games of the list | except = all but these
    asv_games: list[int] = field(default_factory=list)
    asv_keep: int = 5                      # automatic backups kept per game, 0-999, 0 = all
    asv_days: int = 0                      # delete them after … days, 0-3650, 0 = never; the newest always stays
    asv_max_mb: int = 500                  # leave out games with larger savegames (MB)
    asv_total_mb: int = 0                  # room for all automatic backups together (MB), 0 = no limit
    asv_tell: str = "trouble"              # messages: trouble | all | none
    asv_desktop: bool = True               # message on the PC
    asv_phone: bool = True                 # message on the phone
    # v3.3.5 the Steam level and the cheapest way to the next one (see steam_level.py)
    lv_on: bool = False                    # ask Steam by itself
    lv_hours: int = 12                     # … every … hours, 1-168
    lv_goal: str = "next"                  # next = one level more | ten = the next full ten | own
    lv_own: int = 100                      # own: this level, 1-5000
    lv_badge: int = 5                      # badges are made up to this level, 1-5
    lv_foil: bool = False                  # buy foil cards, too
    lv_skip_drops: bool = True             # buy nothing for games that still drop cards
    lv_step: float = 0.0                   # one badge level costs this at most, 0 = never mind
    lv_budget: float = 0.0                 # … and all of them together
    lv_sets: int = 10                      # sets whose prices are read in one go, 1-200
    lv_tell: str = "up"                    # messages: up = every new level | goal = only the own goal | none
    lv_desktop: bool = True                # message on the PC
    lv_phone: bool = True                  # message on the phone
    # v3.3.7 does Steam still answer the way the program expects? (see steam_check.py)
    sc_on: bool = False                    # check by itself
    sc_hours: int = 24                     # … every … hours, 1-336
    sc_probes: list[str] = field(default_factory=lambda: ["price", "details", "page", "search", "tags", "rare", "sets", "news", "dlcs", "players", "mods", "servers", "market",
                                                          "library", "counts", "trophies", "level", "profile", "wishes", "friends", "owned", "licences", "history", "cloud",
                                                          "badges", "inventory", "wallet", "listings", "boosters", "family", "devices"])     # what is asked
    sc_tell: str = "changed"               # messages: changed = only when Steam rebuilt something | all = login, key and faults, too | none
    sc_well: bool = True                   # … and when it works again
    sc_sure: int = 2                       # so many looks in a row before a message, 1-5
    sc_slow: int = 10                      # an answer counts as slow from so many seconds, 0 = never
    sc_pause: float = 1.0                  # seconds between two questions, 0.5-30
    sc_desktop: bool = True                # message on the PC
    sc_phone: bool = True                  # message on the phone
    # v3.3.8 new screenshots copied into a folder of one's own (see shot_guard.py)
    ssg_on: bool = False
    ssg_dir: str = ""                      # "" = <pictures>/Steam-Screenshots
    ssg_play: bool = True                  # look when a game was closed
    ssg_wait: int = 10                     # … so many seconds later, 5-600
    ssg_every: int = 60                    # and every … minutes, 0-1440, 0 = no
    ssg_start: bool = True                 # and after the start of the program
    ssg_scope: str = "all"                 # all | only = the games of the list | except = all but these
    ssg_games: list[int] = field(default_factory=list)
    ssg_past: bool = True                  # also the pictures taken before this was switched on
    ssg_hidden: bool = False               # also those of hidden games: their name would stand on the folder
    ssg_accounts: bool = False             # of every Steam account of this PC
    ssg_layout: str = "game"               # game | game_year | year_game | month | flat
    ssg_readable: bool = True              # "Game 2026-12-21 23-45-10.jpg" instead of Steam's numbers
    ssg_free_mb: int = 1000                # leave so much room on the drive (MB), 0 = do not look
    ssg_tell: str = "trouble"              # messages: trouble | all | none
    ssg_desktop: bool = True               # message on the PC
    ssg_phone: bool = True                 # message on the phone
    # v3.4.0 room on full drives: which installed games could go (see room_guard.py)
    room_on: bool = False                  # look at the drives and say when one is nearly full
    room_mode: str = "gb"                  # nearly full: gb | percent
    room_gb: int = 50                      # … with less than so many GB free, 1-100000
    room_percent: int = 10                 # … with less than this share free, 1-90
    room_goal: int = 100                   # so many GB should be free in the end, 1-100000
    room_order: str = "mix"                # what goes first: mix = large and long not played | old | size | hours
    room_real: bool = True                 # take this program's own idling off before it is judged
    room_rest: int = 90                    # really played within … days stays, 0-3650, 0 = never mind
    room_fresh: int = 14                   # not tried yet stays … days after the installation, 0-365
    room_hours: int = 0                    # … own hours or more stays, 0 = never mind
    room_min_mb: int = 1000                # smaller games do not help
    room_leftovers: bool = True            # what Steam forgot counts first
    room_never: list[int] = field(default_factory=list)     # never suggest these
    room_skip: str = ""                    # drives to leave alone, separated by ";"
    room_every: int = 60                   # look every … minutes, 5-1440
    room_again: int = 7                    # say it again after … days, 0-365, 0 = only once
    room_desktop: bool = True              # message on the PC
    room_phone: bool = True                # message on the phone
    # v3.4.1 diary of what the person plays, without the idling (see play_diary.py)
    diary_on: bool = True                  # note which game runs that this program did not start
    diary_min: int = 3                     # shorter sessions do not count, minutes 0-120
    diary_gap: int = 10                    # a break up to … minutes belongs to the same session, 0-240
    diary_max: int = 24                    # a session of more hours was a game left open and does not count, 0-168, 0 = never mind
    diary_day: int = 0                     # a day begins at … o'clock, 0-12
    diary_never: list[int] = field(default_factory=list)    # not in the diary
    diary_keep: int = 0                    # forget sessions after … days, 0 = never
    diary_break: int = 0                   # ask for a break after … minutes without one, 0 = never
    diary_break_again: int = 30            # … and again every … minutes, 0 = only once
    diary_limit: int = 0                   # say so when more than … minutes were played on one day, 0 = never
    diary_report: str = "none"             # sum up the last whole: none | week | month
    diary_hour: int = 9                    # … not before … o'clock, 0-23
    diary_desktop: bool = True             # message on the PC
    diary_phone: bool = True               # message on the phone
    # v3.4.3 the rarest achievements of the library (see trophies.py)
    trophy_on: bool = False                # look for new ones by itself
    trophy_hours: int = 24                 # … every … hours, 1-336
    trophy_tell: str = "none"              # say so when a rare one has come: none | own (only games without this program's help) | all
    trophy_rare: float = 5.0               # … that at most … % of the players have, 0.1-50
    trophy_own: bool = False               # only games this program never unlocked anything in
    trophy_secret: bool = True             # show the text of hidden achievements
    trophy_zero: bool = True               # count achievements Steam gives 0.0 % for
    trophy_days: int = 30                  # read the percentages of unchanged games again after … days, 1-365
    trophy_most: int = 0                   # leave out games with more than … achievements, 0-10000, 0 = no limit
    trophy_per_game: int = 0               # at most … of each game in the list, 0-50, 0 = the 50 rarest
    trophy_skip: list[int] = field(default_factory=list)    # not in the cabinet
    trophy_batch: int = 50                 # games per question to Steam, 5-100
    trophy_pause: float = 1.0              # seconds between two questions, 0.5-30
    trophy_desktop: bool = True            # message on the PC
    trophy_phone: bool = True              # message on the phone
    # v3.4.4 pile of shame: which games still wait to be played or finished (see shame_pile.py)
    pile_on: bool = True                   # look a few times a day, and note once a day how high the pile is
    pile_touch: int = 15                   # really played less than … minutes = never touched, 0-600
    pile_rest: int = 60                    # not played for … days = left lying, 1-3650
    pile_time: str = "main"                # which playthrough time: main | extra | full
    pile_done: int = 100                   # finished from … percent of it, 10-500
    pile_full: bool = True                 # every achievement unlocked by the person = mastered
    pile_guess: int = 0                    # games without a known time: assume … hours, 0-1000, 0 = not known
    pile_igdb: bool = True                 # ask IGDB for missing times (needs the person's own key)
    pile_going: bool = True                # what is being played right now is on the pile as well
    pile_free: bool = False                # free games count
    pile_family: bool = False              # games borrowed from the Steam family count
    pile_never: list[int] = field(default_factory=list)     # do not belong in the list
    pile_order: str = "near"               # what to finish next: near (furthest on) | short (least left) | old (waits the longest) | long
    pile_next_max: int = 0                 # only games with at most … hours left, 0-10000, 0 = any
    pile_pace: int = 0                     # hours played in a week, 0-168, 0 = work it out
    pile_pace_days: int = 30               # … from the last … days of the diary, 7-365
    pile_cheer: bool = False               # say so when a game is finished
    pile_report: str = "none"              # sum up: none | week | month
    pile_hour: int = 9                     # … not before … o'clock, 0-23
    pile_desktop: bool = True              # message on the PC
    pile_phone: bool = True                # message on the phone
    # v3.4.6 Steam's downloads: what loads, what waits, and idling that makes way for it (see downloads.py)
    dl_on: bool = True                     # keep an eye on them
    dl_every: int = 15                     # look every … seconds while something is open, 5-600
    dl_calm: int = 60                      # … and while nothing is, 10-3600
    dl_tools: bool = False                 # Steam's own tools count as well (Proton, redistributables)
    dl_never: list[int] = field(default_factory=list)       # leave these alone
    dl_tell: str = "none"                  # say so when a download is finished: none | each | all (once, when everything is here)
    dl_min_mb: int = 0                     # … only from … MB, 0-1000000
    dl_held: bool = False                  # say so when Steam holds downloads back because something runs
    dl_held_after: int = 10                # held back for … minutes before anything happens, 1-1440
    dl_yield: bool = False                 # idling makes way for downloads that are held back
    dl_yield_max: int = 120                # … for at most … minutes, 5-1440
    dl_yield_from: int = 0                 # … only from … o'clock, 0-23
    dl_yield_to: int = 0                   # … until … o'clock; the same hour twice = all day
    dl_power: str = "wait"                 # PC sleep: off | wait (until everything is loaded) | alone (a finished download counts as finished work)
    dl_unit: str = "bytes"                 # speed in: bytes | bits
    dl_keep: int = 365                     # keep the list of finished downloads for … days, 0-3650, 0 = for ever
    dl_desktop: bool = True                # message on the PC
    dl_phone: bool = True                  # message on the phone
    # v3.4.7 games that can no longer be bought (see gone_games.py)
    gone_on: bool = True                   # look by itself, so the day on which a game vanishes is known
    gone_hours: int = 24                   # … every … hours, 6-336
    gone_tell: str = "none"                # message: none | gone | both (also when it is back)
    gone_wishes: bool = False              # watch the wishlist as well
    gone_order: str = "newest"             # newest | name | hours
    gone_elsewhere: bool = True            # ask whether it is still sold in another country
    gone_sure: int = 12                    # counts only when a second look … hours later agrees, 0-72
    gone_apps: bool = False                # programs as well (v4.0.6, until then together with the next ones)
    gone_tools: bool = False               # tools as well
    gone_demos: bool = False               # demos and test versions as well
    gone_family: bool = False              # games borrowed from the Steam family as well
    gone_skip: list[int] = field(default_factory=list)      # leave these games out
    gone_batch: int = 200                  # games per question, 20-200
    gone_pause: float = 2.0                # seconds between two questions, 0.5-30
    gone_desktop: bool = True              # message on the PC
    gone_phone: bool = True                # message on the phone
    # v3.4.9 the DLCs of the own games (see addons.py)
    addon_on: bool = True                  # keep the prices up to date
    addon_hours: int = 24                  # … every … hours, 6-336
    addon_days: int = 7                    # ask which DLCs a game has every … days, 1-90
    addon_tell: str = "none"               # message: none | sale | new | both
    addon_cut: int = 50                    # … only from this discount in %, 1-100
    addon_max: float = 0.0                 # … and up to this price in the currency of the store, 0 = any
    addon_order: str = "cut"               # cut | price | name | game | newest
    addon_games_order: str = "near"        # near (fewest missing) | cost | name | hours
    addon_music: bool = True               # soundtracks count
    addon_soon: bool = False               # announced DLCs as well
    addon_off: bool = False                # DLCs that cannot be bought as well
    addon_family: bool = False             # games borrowed from the Steam family as well
    addon_played: int = 0                  # only games with at least … hours, 0-10000
    addon_skip: list[int] = field(default_factory=list)     # leave these games or DLCs out
    addon_batch: int = 200                 # games or DLCs per question, 20-200
    addon_pause: float = 2.0               # seconds between two questions, 0.5-30
    addon_desktop: bool = True             # message on the PC
    addon_phone: bool = True               # message on the phone
    # v3.5.2 how many people are playing the own games right now (see players_now.py)
    players_on: bool = True                # look by itself, so it is known what is usual
    players_hours: int = 24                # … at every game every … hours, 3-336
    players_tell: str = "none"             # message: none | wake | fall | both
    players_order: str = "most"            # most | least | change | name | hours
    players_tiny: int = 20                 # fewer than … players are hardly anybody, 2-1000
    players_big: int = 10000               # from … players it is crowded, 100-1000000
    players_rise: int = 200                # wakes up: at least … % more than usual, 20-5000
    players_fall: int = 70                 # falls asleep: at least … % fewer than usual, 20-95
    players_least: int = 50                # … and by at least so many players, 1-100000
    players_days: int = 14                 # usual is the middle of the last … days, 3-60
    players_sure: int = 3                  # counts only when a second look … hours later agrees, 0-72
    players_played: bool = False           # only games that were played
    players_apps: bool = False             # programs as well (v4.0.6, until then together with the next ones)
    players_tools: bool = False            # tools as well
    players_demos: bool = False            # demos as well
    players_family: bool = True            # games borrowed from the Steam family as well
    players_skip: list[int] = field(default_factory=list)   # leave these games out
    players_batch: int = 200               # games per look, 20-2000; the next ones follow 15 minutes later
    players_pause: float = 1.5             # seconds between two questions, 0.5-30
    players_keep: int = 60                 # keep the numbers of each day for … days, 7-365
    players_desktop: bool = True           # message on the PC
    players_phone: bool = True             # message on the phone
    # v3.5.5 the own notes about the games (see jotter.py)
    jot_tell: str = "none"                 # remind: none | start (show the note) | stop (ask where the person stopped) | both
    jot_scale: str = "stars"               # ratings as stars (five, with halves) | ten | hundred; always stored as 1-100
    jot_order: str = "changed"             # changed | name | rating | hours; pinned games come first
    jot_pinned: bool = False               # remind only about pinned games
    jot_known: bool = False                # at the end ask only when the game has a note already
    jot_after: int = 10                    # … and only after … minutes of play, 0-600
    jot_again: int = 60                    # show the same note again after … minutes at the earliest, 0-1440
    jot_show: int = 300                    # characters of the note in a message, 20-1000
    jot_never: list[int] = field(default_factory=list)      # never remind about these games
    jot_desktop: bool = True               # message on the PC
    jot_phone: bool = False                # message on the phone, without what was written
    # v3.5.6 games from other shops, read from the files of their launchers (see other_shops.py)
    shops_on: bool = False                 # look by itself; opening the page always looks
    shops_hours: int = 24                  # … every … hours, 1-336
    shops_tell: str = "none"               # message: none | double (also in the Steam library) | wish (on the Steam wishlist) | both
    shops_order: str = "name"              # name | shop | hours
    shops_epic: bool = True                # read the Epic Games Launcher
    shops_galaxy: bool = True              # … GOG Galaxy
    shops_linked: bool = True              # … and in it the games of the accounts that are linked to it (Epic, Xbox, Ubisoft …)
    shops_heroic: bool = True              # … Heroic (Epic, GOG and Amazon)
    shops_amazon: bool = True              # … Amazon Games
    shops_loose: bool = True               # "Ultimate Edition" and the like behind a name do not count
    shops_family: bool = False             # a game borrowed from the Steam family counts as in the library
    shops_wishes: bool = True              # compare with the wishlist that was read last
    shops_apart: list[str] = field(default_factory=list)    # names that only happen to be the same: never compare these games
    shops_desktop: bool = True             # message on the PC
    shops_phone: bool = True               # message on the phone
    # v3.5.8 programs that start and end with the games (see companions.py); the programs themselves stand in companions.json
    comp_on: bool = True                   # start and close them by themselves
    comp_linger: int = 15                  # wait … seconds after the game, 0-600: it may only have crashed
    comp_grace: int = 10                   # seconds a program gets to close, 1-120
    comp_keep: int = 100                   # entries in the history, 0-1000
    comp_tell: str = "trouble"             # message: none | trouble | all
    comp_never: list[int] = field(default_factory=list)     # these games never start a program
    comp_desktop: bool = True              # message on the PC
    comp_phone: bool = False               # message on the phone
    # v3.5.0 Steam's launch options of every game (see launch_options.py)
    lo_on: bool = True                     # look by itself, so options that vanish are noticed
    lo_minutes: int = 60                   # … every … minutes, 5-1440
    lo_auto: bool = True                   # write waiting changes as soon as Steam is closed
    lo_wait: int = 10                      # … after so many seconds, 0-120
    lo_notice: bool = True                 # note what is changed outside of this program
    lo_order: str = "name"                 # name | hours | changed
    lo_hints: bool = True                  # say what looks like a slip
    lo_tools: bool = False                 # also what is not in the library
    lo_templates: list[str] = field(default_factory=lambda: ["-novid -nojoy", "-windowed -noborder", "gamemoderun %command%"])
    lo_keep: int = 365                     # keep the changes for … days, 0-3650, 0 = for ever
    lo_backups: int = 10                   # copies of Steam's file, 1-50
    lo_desktop: bool = True                # message on the PC when options are lost
    # v3.5.3 the files in the Steam Cloud (see cloud_saves.py)
    cl_on: bool = True                     # ask Steam by itself which games have files there (needs the web login)
    cl_days: int = 3                       # … every … days, 1-90
    cl_copy: bool = False                  # and fetch what is new or has changed
    cl_dir: str = ""                       # "" = <documents>/Steam-Cloud
    cl_scope: str = "all"                  # all | only = the games of the list | except = all but these | absent = not installed here
    cl_games: list[int] = field(default_factory=list)
    cl_hidden: bool = False                # also those of hidden games: their name would stand on the folder
    cl_keep: int = 3                       # older versions of a file, 0-50
    cl_recheck: int = 14                   # look into every game again after … days, 1-365
    cl_file_mb: int = 500                  # leave out files larger than … MB, 1-10000
    cl_free_mb: int = 1000                 # leave so much room on the drive (MB), 0 = do not look
    cl_pause: float = 1.0                  # seconds between two questions, 0.5-30
    cl_order: str = "size"                 # size | name | files | copied
    cl_tell: str = "trouble"               # messages: trouble | all | none
    cl_desktop: bool = True                # message on the PC
    cl_phone: bool = True                  # message on the phone
    # v3.5.9 mods from the Steam Workshop (see mod_watch.py)
    mods_on: bool = True                   # ask Steam by itself which mods have an update and which have vanished (no key, no login)
    mods_hours: int = 12                   # … every … hours, 1-336
    mods_fresh: int = 14                   # an update counts as recent for … days, 1-365
    mods_sure: int = 6                     # a vanished mod is news when a second look … hours later says the same, 0-72
    mods_skip: list[int] = field(default_factory=list)      # games whose mods are left out altogether
    mods_copy: bool = False                # and copy what is new or has changed
    mods_dir: str = ""                     # "" = <documents>/Steam-Workshop
    mods_scope: str = "all"                # all | only = the games of the list | except = all but these
    mods_games: list[int] = field(default_factory=list)
    mods_gone_only: bool = False           # copy only what has vanished from the Workshop
    mods_hidden: bool = False              # also those of hidden games: their name would stand on the folder
    mods_keep: int = 1                     # older versions of a mod, 0-20
    mods_item_mb: int = 5000               # leave out mods larger than … MB, 1-200000
    mods_free_mb: int = 5000               # leave so much room on the drive (MB), 0 = do not look
    mods_order: str = "state"              # state | changed | name | game | size
    mods_tell: str = "none"                # messages: none | gone | update | both
    mods_desktop: bool = True              # message on the PC
    mods_phone: bool = True                # message on the phone
    # v1.3.9: save places from the open Ludusavi manifest (see ludusavi.py)
    savegame_ludusavi: bool = True         # use the Ludusavi database (downloaded on demand, ~18 MB)
    savegame_ludusavi_scope: str = "library"  # library | installed | cloud (= Steam Cloud folders only)
    savegame_ludusavi_save: bool = True    # places tagged "save"
    savegame_ludusavi_config: bool = True  # places tagged "config" (settings, key bindings)
    savegame_ludusavi_untagged: bool = True  # places without a tag
    savegame_ludusavi_other_os: bool = False  # also check places the manifest names for another system
    savegame_ludusavi_proton: bool = True  # Linux: look inside Proton prefixes
    savegame_ludusavi_registry: bool = True  # Windows: back up / restore the game's registry keys
    savegame_ludusavi_cloud: bool = True   # keep backing up Steam's own cloud folder as well
    savegame_ludusavi_max_files: int = 20000  # safety brake per game
    savegame_ludusavi_max_mb: int = 4096   # safety brake per game (MB)
    savegame_ludusavi_extra_roots: list[str] = field(default_factory=list)  # more game folders (<root>)
    savegame_ludusavi_url: str = ""        # "" = the official manifest (only https:// accepted)
    # v2.5.5 savegames in the registry (see reg_saves.py) and of games that are not from Steam (nonsteam.py)
    savegame_registry_machine: bool = True  # also keys for all users of the PC (HKEY_LOCAL_MACHINE)
    savegame_registry_mode: str = "merge"  # restore: merge (newer values stay) | exact (as in the backup)
    savegame_registry_max_kb: int = 10240  # safety brake per game (KB)
    savegame_nonsteam: bool = True         # also games that are not from Steam
    savegame_nonsteam_shortcuts: bool = True  # games added to Steam by hand
    savegame_nonsteam_hidden: bool = True  # also those hidden in Steam
    savegame_nonsteam_unknown: bool = True  # list shortcuts without a known save place as well
    savegame_nonsteam_match: str = "folder"  # find them in the database: folder (by name, else by folder) | name
    savegame_nonsteam_steam_places: bool = False  # also places listed only for the Steam version
    savegame_nonsteam_folders: list[str] = field(default_factory=list)  # folders with other games
    savegame_own_games: list[dict] = field(default_factory=list)  # own entries: name, paths, folder, title, database
    collections_rules: list[str] = field(default_factory=lambda: ["tag", "playtime"])  # D: rules for app collections
    collections_prefix: str = "SIA · "     # D: name prefix of the collections the app writes
    collections_auto_rules: list = field(default_factory=list)   # v1.5.3: own rules (see collection_rules.py)
    collections_min_size: int = 2          # v1.5.3: built-in rules leave out smaller collections
    target_mode: str = "hours"             # "hours" = fixed target playtime, "price" = per game until price per hour
    price_source: str = "regular"          # regular | current | lowest (IsThereAnyDeal) | paid (v3.3.0, see paid_prices.py) | own
    price_goal: float = 0.0                # price per hour to reach, rounded to cents (0.00 = below 0.005)
    price_max_hours: float = 0.0           # 0 = no upper limit for the per-game target
    price_country: str = "DE"              # store country for prices (currency)
    itad_key: str = ""                     # own IsThereAnyDeal API key (only for the lowest price)
    # v1.6.4 playthrough times as the target (beat_times.DEFAULTS, target_mode "beat")
    beat_kind: str = "main"                # main (story) | extra (story + extras) | full (100 %)
    beat_next_best: bool = True            # wanted time unknown: take the closest other one
    beat_factor: int = 100                 # percent of that time
    beat_extra_hours: float = 0.0          # added on top
    beat_min_hours: float = 0.0            # lower limit
    beat_max_hours: float = 0.0            # upper limit, 0 = none
    beat_min_reports: int = 1              # ignore times that fewer players reported
    beat_missing: str = "skip"             # games without a time: skip | fixed (skip_above_hours)
    beat_column: bool = True               # show the times in the library
    beat_cache_days: int = 30              # ask IGDB again after this many days
    # v1.9.0 ProtonDB ratings (protondb.DEFAULTS)
    proton_cache_days: int = 30            # ask ProtonDB again after this many days
    proton_pause_ms: int = 300             # pause between two questions
    igdb_client_id: str = ""               # own Twitch application (free), for IGDB
    igdb_client_secret: str = ""
    # v1.6.8 game pictures (pictures.DEFAULTS)
    pic_library: bool = True               # show them in the library list
    pic_store_lists: bool = True           # ... and in the Store search and Free Packages (v1.7.4)
    pic_steam_lookup: bool = True          # look up the picture of newer games in Steam's store details
    pic_sgdb: bool = True                  # games without one: SteamGridDB, only with sgdb_key
    pic_sgdb_style: str = "any"            # any | alternate | blurred | white_logo | material | no_logo
    pic_sgdb_humor: bool = False
    pic_sgdb_nsfw: bool = False
    pic_retry_days: int = 14               # ask again for games nobody has a picture for
    # v1.7.4: collect the pictures of the whole Steam store (store_pictures.DEFAULTS has the same values)
    spic_on: bool = False
    spic_paused: bool = False
    spic_scope: str = "store"              # store | library | wishlist
    spic_size: str = "normal"              # small | normal | large
    spic_games: bool = True
    spic_dlc: bool = True
    spic_demos: bool = True
    spic_software: bool = True
    spic_other: bool = True                # soundtracks, videos, series, mods, hardware
    spic_soon: bool = True                 # not released yet
    spic_min_reviews: int = 0              # only games with at least this many reviews
    spic_folder: str = ""                  # "" = the cache folder
    spic_place: str = ""                   # where the file lies now (written by the app)
    spic_cap_gb: int = 0                   # 0 = no limit
    spic_min_free_gb: int = 5              # always leave this much room on the drive
    spic_parallel: int = 6
    spic_per_second: int = 20              # pictures per second at most
    spic_mbit: int = 0                     # 0 = no limit
    spic_when: str = "always"              # always | idle | window
    spic_from_hour: int = 22
    spic_to_hour: int = 7
    spic_pause_playing: bool = True
    spic_refresh_days: int = 90            # look for changed pictures again, 0 = never
    sgdb_key: str = ""                     # own free SteamGridDB key
    cards_parallel: int = 4                # card farming (#15): games idled at the same time
    cards_check_minutes: int = 20          # card farming: look at the badges page every N minutes
    # v1.6.1: which game first (card_farming.ORDERS) and the warm-up: games below N hours run together first
    cards_order: str = "fewest_drops"
    cards_warmup_hours: float = 0.0        # 0 = no warm-up
    cards_warmup_parallel: int = 20
    # v3.0.4 all open cards in one sweep (card_farming.MODES): sweep = warm up together, then one game at a time;
    # all = as many as Steam allows at once; own = the three options above
    cards_mode: str = "sweep"
    cards_sweep_hours: float = 3.0         # so many hours a game needs before the sweep plays it alone
    cards_quick_minutes: int = 5           # look at the page of the running game alone, 0 = only at all badges
    cards_skip_hours: float = 6.0          # no card for so long: the other games go first, 0 = never
    cards_hold_others: bool = True         # playtime and achievements wait while the cards need Steam for themselves
    cards_tell: str = "card"               # message for every card | finished game | end | off
    # v3.3.1 the card watch looks for open cards by itself (see card_watch.py)
    cw_on: bool = False
    cw_hours: int = 12                     # read the badges page every N hours, 1-168
    cw_do: str = "start"                   # start = collect them | tell = only say so
    cw_which: str = "all"                  # all = every open card | new = only what was added since the last look
    cw_only: bool = False                  # with "new": the run takes just those games
    cw_min: int = 1                        # not before so many cards are open, 1-100
    cw_busy: str = "now"                   # now | wait until playtime and achievements have ended
    cw_refund: bool = True                 # not games that can still be returned
    cw_desktop: bool = True                # message on the PC
    cw_phone: bool = True                  # message on the phone
    # v1.6.1 inventory & market (market.DEFAULTS explains every key); nothing is sold while this is off
    market_sell_enabled: bool = False
    market_strategy: str = "lowest"
    market_undercut: int = 1
    market_adjust_percent: int = 0
    market_min_price: float = 0.05
    market_review_above: float = 2.0
    market_keep_copies: int = 1
    market_keep_foil: bool = True
    market_kinds: str = "card"
    market_exclude: str = ""
    market_daily_items: int = 50
    market_daily_value: float = 0.0
    market_price_pause: float = 4.0
    market_sell_pause: float = 10.0
    market_sell_block: int = 0             # v3.2.5: the pace of a sale (sale_pace.py)
    market_sell_rest: int = 5
    market_sell_waiting: int = 0
    market_sell_order: str = "list"
    market_backoff_minutes: int = 5
    market_price_hours: int = 12
    market_currency: int = 3
    market_destroy_enabled: bool = False
    # v1.8.9: buy orders, new prices for own listings, booster packs
    market_orders_with_prices: bool = False
    market_order_min_percent: int = 70
    market_order_levels: int = 1
    market_reprice_raise: bool = True
    market_reprice_max_drop: int = 50
    market_reprice_min_change: int = 1
    market_reprice_min_days: int = 0
    market_booster_keep: int = 0
    market_booster_gems_keep: int = 0
    market_booster_untradable: bool = False
    market_booster_max: int = 10
    # v1.9.1 missing cards at the exchange bot, only shown
    market_trade_bot: bool = True
    market_trade_auto: bool = False
    market_trade_details: bool = True
    market_trade_hours: int = 6
    market_trade_filter: str = "all"
    market_trade_max_missing: int = 0
    market_trade_max_credits: int = 0
    # v1.9.3 inventory tab (inventory.DEFAULTS explains every key); it sells by the market rules and these
    inventory_filter: dict = field(default_factory=dict)
    inventory_protect: list[str] = field(default_factory=list)      # never sold, never turned into gems
    inventory_kinds: str = "card,foil,booster,background,emoticon,other"
    inventory_keep_copies: int = 0
    inventory_keep_foil: bool = False
    inventory_min_price: float = 0.03
    inventory_review_above: float = 2.0
    inventory_daily_items: int = 0
    inventory_daily_value: float = 0.0
    inventory_fresh_hours: int = 6
    inventory_autoload: bool = True
    inventory_autoprice: bool = False
    inventory_skip_games: str = ""
    inventory_load_pause: float = 3.0
    inventory_double: str = "market"
    inventory_columns: list[str] = field(default_factory=lambda: [
        "name", "game", "kind", "count", "net", "total", "state"])
    inventory_old_prices: bool = True      # v2.3.8: what is kept (inventory.py)
    inventory_worth: bool = True
    inventory_history_auto: bool = False
    inventory_update_days: int = 1         # v2.4.4: contents and prices by itself, 0 = only by hand
    inventory_history_hours: int = 168
    inventory_history_days: int = 0        # 0 = everything Steam knows
    inventory_chart_days: int = 365
    # v2.4.0: the logbook of every single item (inventory_log.py), off until it is wanted
    inventory_log_keep: str = "off"
    inventory_log_own_days: int = 60
    inventory_log_items: dict = field(default_factory=dict)
    inventory_log_counts: bool = True
    inventory_log_prices: bool = True
    inventory_log_step: str = "change"
    inventory_log_auto_hours: int = 24
    inventory_log_auto_prices: bool = False
    # v2.6.5: swapping spare cards with friends (card_swap.DEFAULTS explains every key); only offered to look at
    swap_keep: int = 1
    swap_keep_theirs: int = 1
    swap_need: str = "missing"
    swap_fair: str = "missing"
    swap_foil: bool = True
    swap_max: int = 20
    swap_max_loss: float = 0.0
    swap_skip_games: str = ""
    swap_skip_full: bool = True
    swap_remember_days: int = 3
    swap_pause: int = 8
    swap_most: int = 50
    swap_hours: int = 12
    swap_login: bool = False
    swap_fill: bool = True
    swap_only: bool = False
    swap_people: list[dict] = field(default_factory=list)
    swap_hidden: list[str] = field(default_factory=list)
    # v3.1.2 playtime compared with friends (see friend_hours.py)
    fc_by: str = "total"                   # places by: total | recent (last two weeks)
    fc_view: str = "friends"               # opens with: friends | together | games
    fc_open: bool = True                   # opening the page reads what is too old
    fc_free: bool = True                   # free games that were played count too
    fc_private: bool = True                # also list friends whose hours Steam does not show
    fc_played: bool = False                # only games both have played
    fc_min_hours: int = 0                  # games from so many hours, 0-10000
    fc_skip_games: str = ""                # AppIDs that never count
    fc_most: int = 0                       # friends read in one go, 0-2000, 0 = all
    fc_pause: int = 1                      # seconds between two friends, 0-60
    fc_hours: int = 24                     # their hours count this long, 1-720
    fc_hidden: list[str] = field(default_factory=list)     # SteamIDs that are never asked
    # v3.2.2 games nobody wants to see (see hidden_games.py)
    hidden_games: list[int] = field(default_factory=list)  # AppIDs that the lists leave out
    hide_places: list[str] = field(default_factory=lambda: ["library", "tools", "files", "phone"])
    hide_running: bool = False             # shown all the same while the game runs
    hide_alone: bool = False               # neither idled nor unlocked, like ``excluded``
    hide_sums: bool = True                 # count in totals and progress
    hide_note: bool = True                 # say under the list how many are hidden
    # v3.2.4 news and patch notes of the own games (see game_news.py)
    gn_on: bool = True                     # look by itself
    gn_games: str = "all"                  # look at: all | played | recent
    gn_notify: str = "star"                # message for: off | star | recent | played | all
    gn_tell: list[str] = field(default_factory=lambda: ["patch", "news"])     # + press
    gn_hours_recent: int = 6               # games with a star or of the last two weeks: every … hours, 1-168
    gn_hours_played: int = 24              # other played games: every … hours, 1-720
    gn_hours_rest: int = 168               # the rest: every … hours, 6-2160
    gn_most_hour: int = 240                # questions to Steam per hour at most, 10-1200
    gn_pause: int = 2                      # seconds between two questions, 1-60
    gn_each: int = 5                       # newest posts per game, 1-20
    gn_keep_days: int = 90                 # older posts leave the list, 7-730
    gn_bundle: int = 60                    # minutes: news are collected into one message, 0-1440
    gn_press: bool = False                 # also articles of the press
    gn_guess: bool = True                  # "Update 1.2" counts as patch notes, also without Steam's mark
    gn_translate: bool = True              # show the translated text where there is one
    gn_open_reads: bool = True             # opening a post marks it as read
    gn_view: str = "all"                   # opens with: all | patch | news | press
    gn_unread: bool = False                # … and with unread posts only
    gn_desktop: bool = True                # message on the PC
    gn_phone: bool = True                  # message on the phone
    # v3.2.6 achievements compared with friends (see friend_achievements.py); fc_private, fc_skip_games and fc_hidden count there, too
    fa_by: str = "unlocked"                # places by: unlocked | perfect (games at 100 %) | average (completion of started games)
    fa_view: str = "friends"               # opens with: friends | together | games
    fa_show: str = "all"                   # one friend: all | theirs (the friend has more) | mine (you have more)
    fa_open: bool = True                   # opening the page reads what is too old
    fa_started: bool = False               # only games both have started
    fa_min_total: int = 0                  # games from so many achievements, 0-5000
    fa_unplayed: bool = False              # also ask about games without playtime
    fa_secret: bool = False                # show the text of hidden achievements
    fa_single: int = 50                    # if Steam only answers game by game: so many per friend, 0-500
    fa_most: int = 0                       # friends read in one go, 0-2000, 0 = all
    fa_pause: int = 1                      # seconds between two questions, 0-60
    fa_hours: int = 72                     # what was read counts this long, 1-720
    # v3.6.7 a game night with friends (see game_night.py); fc_hidden and fc_free count there, too
    ng_people: list[str] = field(default_factory=list)     # SteamIDs that were ticked last, 20 at most
    ng_groups: list[dict] = field(default_factory=list)    # saved groups: {"name": …, "ids": […]}, 30 at most
    ng_kind: str = "any"                   # the game can: any (multiplayer) | online | coop | versus | couch | lan
    ng_show: str = "any"                   # any | all (have it) | share (one copy is enough) | buy (somebody lacks it)
    ng_sort: str = "played"                # played | fresh (hardly played) | liked | name | price
    ng_played: str = "any"                 # any | new (nobody has played it) | known (everybody has)
    ng_missing: int = 1                    # suggest buying while at most so many lack it, 0-10, 0 = never
    ng_price: int = 0                      # … and it costs each of them no more, 0-500, 0 = never mind
    ng_reviews: int = 0                    # percent of positive reviews, 0-100
    ng_share: bool = True                  # Remote Play Together: one copy is enough
    ng_free: bool = True                   # free games that somebody does not have yet
    ng_most: int = 2000                    # games the shop is asked about, 100-20000
    ng_open: bool = True                   # another group reads what is missing by itself
    ng_names: bool = True                  # the copied text says who lacks a game
    ng_skip: str = ""                      # AppIDs that never come
    ng_hours: int = 24                     # what the shop said counts this long, 1-168
    # v3.2.7 missing trading cards as one parcel (card_buy.DEFAULTS explains every key); the app only opens Steam's page
    buy_goal: str = "set"                  # v4.0.1 set = finish every set once | level = all levels up to buy_level
    buy_level: int = 5                     # cards up to this badge level, 1-5
    buy_foil: bool = False                 # foil badges, too
    buy_min_have: int = 1                  # only sets with so many different cards, 0-20, 0 = also sets that were never started
    buy_min_share: int = 0                 # … and so many percent of the set, 0-100
    buy_min_hours: float = 0.0             # only games with so many hours
    buy_max_sets: int = 10                 # so many sets in one go, 0-500, 0 = all
    buy_order: str = "fewest"              # fewest (missing cards) | cheap | played | name
    buy_max_card: float = 0.0              # without sets that have a dearer card, 0 = never mind
    buy_max_set: float = 0.0               # … or cost more altogether
    buy_budget: float = 0.0                # the parcel does not cost more, 0 = never mind
    buy_skip_drops: bool = False           # without games that still drop cards
    buy_skip_games: str = ""               # AppIDs
    buy_again_days: int = 1                # a set opened at Steam is not suggested again for so many days, 0-60
    buy_per_page: int = 15                 # different cards on one page of Steam, 1-100
    buy_open: bool = True                  # opening the list reads what is too old
    buy_pause: int = 3                     # seconds between two questions, 1-60
    buy_hours: int = 6                     # what was read counts this long, 1-720
    buy_all: bool = True                   # v3.9.8 reads the prices of the whole list bit by bit in the background
    buy_all_pause: int = 8                 # … with so many seconds between two questions, 3-120
    buy_all_days: int = 7                  # … and again after so many days, 1-90
    pause_when_playing: bool = True        # #16: stop idling while you play a game yourself
    pause_ignore: list[int] = field(default_factory=list)  # extra AppIDs that do not count as "playing"
    # v1.5.2 playing on another device (see other_device.py)
    other_device_enabled: bool = True
    other_device_action: str = "pause"     # pause | notify (log only)
    other_device_modes: list[str] = field(default_factory=lambda: ["playtime", "achievements", "cards"])
    other_device_profile: bool = True      # ask the Steam profile (Web API key)
    other_device_devices: bool = True      # ask the signed-in Steam clients (Steam login)
    other_device_check_seconds: int = 60   # 30-1800
    other_device_resume_minutes: int = 2   # wait after the game ends, 0-240
    other_device_error_minutes: int = 15   # go on after N minutes without an answer, 0 = keep waiting
    other_device_nonsteam: bool = False    # count non-Steam games too (device list only)
    other_device_skip_devices: list[str] = field(default_factory=list)  # device names that do not count
    # v1.5.9 switching between your own Steam accounts (see account_switch.py)
    account_confirm: bool = True           # ask before switching
    account_after: str = "none"            # none | same (what was running) | last (what ran last on that account)
    account_parts: list[str] = field(default_factory=lambda: ["lists", "free", "targets", "library"])  # separate per account
    account_start_steam: bool = True       # start Steam again afterwards
    account_silent: bool = True            # … minimized
    account_go_online: bool = True         # turn off Steam's offline mode for the chosen account
    account_show_login: bool = False       # show the login names in the list
    account_allow_unsaved: bool = False    # also accounts whose login Steam does not remember
    account_force_close: bool = False      # end Steam by force when it does not close in time
    account_shutdown_seconds: int = 60     # 10-600
    account_login_seconds: int = 120       # wait for the sign-in, 10-900
    account_backup_keep: int = 10          # backups of the Steam settings, 0 = all
    # v1.6.2 Steam events: discovery queue, free stickers, dates (see event_helper.py)
    event_mode: str = "remind"             # off | remind (only looks) | auto (goes through the queue)
    event_check_hours: int = 6             # 1-48
    event_start_hour: int = 0              # not before this hour of the day, 0-23
    event_queue: bool = True               # discovery queue, only while a sale gives something for it
    event_queue_type: str = "new"          # new | soon | releases
    event_queues_max: int = 3              # queues per day, 1-10
    event_queue_always: bool = False       # also without a sale
    event_item_seconds: int = 5            # pause per game, 1-60
    event_sticker: bool = True             # take the free sticker of the day, if the sale has one
    event_notify: list[str] = field(default_factory=lambda: ["sale", "open", "ending", "awards", "nextfest"])  # + fest
    event_days_before: int = 1             # announce events this many days ahead, 0-14
    event_last_days: int = 2               # warn this many days before the end, 0-14
    event_desktop: bool = True             # message on the PC
    event_phone: bool = True               # message on the phone
    # v2.6.4 free games at Epic, GOG and Prime Gaming (see giveaways.py)
    gw_on: bool = True                     # look by itself
    gw_stores: list[str] = field(default_factory=lambda: ["epic", "gog", "prime"])
    gw_hours: int = 6                      # look every … hours, 1-168
    gw_tell: list[str] = field(default_factory=lambda: ["new"])    # new | ending | next
    gw_end_hours: int = 6                  # "ends soon" this many hours before the end, 1-72
    gw_extras: bool = False                # also free add-ons
    gw_upcoming: bool = True               # also announced games in the list
    gw_on_time: bool = True                # look again shortly after an announced start
    gw_prime_days: int = 34                # Amazon names no end: so long a game stays listed, 7-120
    gw_country: str = ""                   # two letters, "" = as for the wishlist
    gw_hide_done: bool = False             # hide what the person already has
    gw_desktop: bool = True                # message on the PC
    gw_phone: bool = True                  # message on the phone
    # v2.8.1 release calendar of the wishlist (see release_calendar.py)
    cal_on: bool = True                    # look by itself
    cal_hours: int = 12                    # look every … hours, 1-168
    cal_on_time: bool = True               # look again shortly after the planned hour of a release
    cal_tell: list[str] = field(default_factory=lambda: ["soon", "out", "moved", "dated"])
    cal_days_before: int = 1               # remind this many days before, 1-60
    cal_days_first: int = 0                # one more reminder this many days before, 0-180, 0 = none
    cal_from_hour: int = 9                 # reminders not before this hour, 0-23
    cal_extras: bool = True                # also DLCs, soundtracks, software
    cal_early: bool = True                 # also Early Access releases
    cal_rough: bool = True                 # also games with only a month, a quarter or a year
    cal_undated: bool = True               # also games without any date
    cal_past_days: int = 30                # released games stay listed this many days, 0-365
    cal_view: str = "month"                # month | list
    cal_week: str = "auto"                 # auto | monday | sunday
    cal_desktop: bool = True               # message on the PC
    cal_phone: bool = True                 # message on the phone
    # v3.2.0 games that lose their 100 % because achievements were added (see perfect_games.py)
    perfect_on: bool = True                # look by itself
    perfect_hours: int = 12                # look every … hours, 1-168
    perfect_tell: list[str] = field(default_factory=lambda: ["new", "gone"])    # + back
    perfect_min: int = 1                   # report from this many new achievements on, 1-100
    perfect_again: str = "run"             # the achievements mode takes them: run = at once | wait = after some days | hand = only by hand
    perfect_wait_days: int = 7             # wait: this many days, 1-90
    perfect_family: bool = False           # also games borrowed from the Steam family
    perfect_keep_days: int = 365           # games at 100 % again stay listed this many days, 0-3650, 0 = always
    perfect_desktop: bool = True           # message on the PC
    perfect_phone: bool = True             # message on the phone
    # v3.3.0 what was really paid, out of Steam's purchase history (see paid_prices.py)
    paid_on: bool = False                  # read it by itself (needs the web login); the button always works
    paid_days: int = 1                     # read it every … days, 1-30
    paid_else: str = "regular"             # price source "paid", game without a known purchase: regular | current | none
    paid_split: str = "price"              # a cart with one total: price = in proportion of the normal prices | even
    paid_dlc: bool = False                 # what extras (DLC, soundtrack) have cost counts for the game
    paid_gifts: bool = True                # gifts for others count as spent
    paid_ingame: bool = True               # so does what was bought inside games
    paid_guard: bool = True                # the refund protection counts from the real day of the purchase
    paid_tell: list[str] = field(default_factory=lambda: ["deadline", "cheaper"])
    paid_tell_days: int = 2                # say so this many days before the deadline, 1-13
    paid_cheaper: int = 20                 # say so when a game that can still be returned is this many percent cheaper today, 1-90
    paid_desktop: bool = True              # message on the PC
    paid_phone: bool = True                # message on the phone
    # v2.9.6 one message in the phone app instead of many (see note_bundle.py)
    nb_kinds: list[str] = field(default_factory=lambda: ["free", "game"])      # + other (events, prices, internet …)
    nb_way: str = "calm"                   # calm = once nothing new comes | every = every … minutes | daily = once a day | each = every single one at once
    nb_quiet_minutes: int = 5              # calm: nothing new for so long, 1-120
    nb_max_minutes: int = 60               # calm: never wait longer than this, 1-1440
    nb_every_minutes: int = 60             # every: 5-1440
    nb_hour: int = 18                      # daily: at this hour, 0-23
    nb_names: int = 5                      # name so many packages or games, 0-30
    # v4.0.2 a new version of this program, told on the phone (see version_news.py)
    nb_ver_way: str = "pace"               # pace = the first at once, the next ones together after nb_ver_hours | daily = once a day | each = every version at once
    nb_ver_hours: int = 6                  # pace: 1-72
    nb_ver_hour: int = 18                  # daily: at this hour, 0-23
    # v1.8.8 push messages through the ntfy app, also while the phone app is closed (see phone_push.py)
    push_enabled: bool = False             # off: nothing goes to the ntfy server
    push_server: str = "https://ntfy.sh"   # or an ntfy server of your own
    push_topic: str = ""                   # secret channel name, made by itself (stored encrypted)
    push_token: str = ""                   # access token of an ntfy account, optional (stored encrypted)
    push_tell: list[str] = field(default_factory=lambda: ["game", "finished", "stopped", "standby", "free", "notice",
                                                          "offline"])   # + started
    push_offline_minutes: int = 30         # alarm when the PC is silent that long, 20-1440
    push_offline_running: bool = True      # only while a run is active
    push_names: bool = True                # name the games
    push_pc_name: bool = False             # name this PC
    push_collect_minutes: int = 5          # finished games in one message, 0-120
    push_priority: int = 3                 # 1 (silent) - 5 (urgent); the alarm has at least 4
    push_quiet: bool = False               # no sound between push_quiet_from and push_quiet_to (hours, 0-23)
    push_quiet_from: int = 22
    push_quiet_to: int = 8
    push_alarm_loud: bool = False          # the alarm rings in the quiet hours too
    push_day_max: int = 100                # messages per day, 1-1000
    push_click: bool = True                # a tap opens the phone app of this program
    # v2.6.0 the same news on Discord, Telegram, Home Assistant or an own address (see outlets.py)
    out_discord_on: bool = False
    out_discord_url: str = ""              # webhook address of the channel (stored encrypted)
    out_discord_card: bool = True          # coloured card instead of plain text
    out_discord_tell: list[str] = field(default_factory=lambda: ["game", "finished", "stopped", "standby", "free", "event",
                                                              "check", "limit", "net", "morning", "price", "giveaway", "release", "news", "party", "perfect", "paid", "cards", "wish", "saves", "level", "steam", "shots", "room", "diary", "trophy", "pile", "download", "gone", "addon", "players", "cloud", "mods", "shops", "power"])   # + started
    out_discord_names: bool = True      # name the games
    out_discord_silent: bool = False    # always without a sound
    out_telegram_on: bool = False
    out_telegram_token: str = ""           # of the user's own bot (stored encrypted)
    out_telegram_chat: str = ""            # number of the chat or @channel (stored encrypted)
    out_telegram_topic: int = 0            # topic of a group, 0 = none
    out_telegram_tell: list[str] = field(default_factory=lambda: ["game", "finished", "stopped", "standby", "free", "event",
                                                              "check", "limit", "net", "morning", "price", "giveaway", "release", "news", "party", "perfect", "paid", "cards", "wish", "saves", "level", "steam", "shots", "room", "diary", "trophy", "pile", "download", "gone", "addon", "players", "cloud", "mods", "shops", "power"])   # + started
    out_telegram_names: bool = True     # name the games
    out_telegram_silent: bool = False   # always without a sound
    out_home_on: bool = False
    out_home_url: str = ""                 # http://homeassistant.local:8123
    out_home_way: str = "panel"            # panel | notify | event | webhook
    out_home_token: str = ""               # long-lived access token (stored encrypted)
    out_home_service: str = ""             # way "notify": mobile_app_…
    out_home_hook: str = ""                # way "webhook": its ID (stored encrypted)
    out_home_alive: int = 0                # ways "event" and "webhook": sign of life every … minutes, 0-1440
    out_home_tell: list[str] = field(default_factory=lambda: ["game", "finished", "stopped", "standby", "free", "event",
                                                              "check", "limit", "net", "morning", "price", "giveaway", "release", "news", "party", "perfect", "paid", "cards", "wish", "saves", "level", "steam", "shots", "room", "diary", "trophy", "pile", "download", "gone", "addon", "players", "cloud", "mods", "shops", "power"])   # + started
    out_home_names: bool = True         # name the games
    out_home_silent: bool = False       # always without a sound
    out_web_on: bool = False
    out_web_url: str = ""                  # stored encrypted, it may contain a key
    out_web_form: str = "json"             # json | slack | text
    out_web_token: str = ""                # sent as "Authorization: Bearer …", optional (stored encrypted)
    out_web_alive: int = 0                 # form "json": sign of life every … minutes, 0-1440
    out_web_tell: list[str] = field(default_factory=lambda: ["game", "finished", "stopped", "standby", "free", "event",
                                                              "check", "limit", "net", "morning", "price", "giveaway", "release", "news", "party", "perfect", "paid", "cards", "wish", "saves", "level", "steam", "shots", "room", "diary", "trophy", "pile", "download", "gone", "addon", "players", "cloud", "mods", "shops", "power"])   # + started
    out_web_names: bool = True          # name the games
    out_web_silent: bool = False        # always without a sound
    out_collect_minutes: int = 5           # finished games in one message, 0-120
    out_quiet: bool = False                # no sound between out_quiet_from and out_quiet_to (hours, 0-23)
    out_quiet_from: int = 22
    out_quiet_to: int = 8
    out_pc_name: bool = False              # name this PC
    out_day_max: int = 200                 # messages per day and target, 1-2000
    # v2.1.6 phone remote on the road through a mailbox in the user's own Cloudflare account (see remote_relay.py)
    remote_relay: bool = False             # needs remote_enabled and remote_tls
    remote_relay_url: str = ""             # https://steam-idle-relay-….workers.dev, filled in by the setup
    remote_relay_access: str = ""          # this PC's key to the mailbox (stored encrypted)
    remote_relay_key: str = ""             # seals the letters, Cloudflare never sees it (stored encrypted)
    remote_relay_actions: bool = True      # off: on the road the phone may only look
    remote_relay_login: bool = True        # Steam sign-in on the road too
    remote_relay_log: bool = True          # show the log on the road too
    # v2.3.3 history of the pings between phone and PC (see ping_history.py)
    ping_keep: bool = True                 # write every measurement of a phone into steam_cache.db
    ping_keep_days: int = 365              # 0 = for good
    # v2.0.3 Steam sign-in approved in the Steam app of the phone (see phone_login.py)
    phone_login: bool = True               # the phone remote may start a sign-in (encrypted line only)
    phone_login_keep: bool = True          # keep it encrypted and renew the daily cookies without asking
    phone_login_notify: bool = True        # tell the phone when Free Packages needs a sign-in
    phone_login_screen: bool = True        # v3.7.3: the PC shows the QR code large; Steam only takes one scanned from a screen
    phone_login_warn: bool = True          # v3.7.3: say so hours before the end when the sign-in cannot renew itself any more
    phone_login_minutes: int = 5           # wait for the approval, 1-30
    phone_login_name: str = ""             # name of this PC in the Steam app ("" = program + computer name)
    # v1.9.4 tripwire: Steam counts no playtime, or other hours than the app shows (see tripwire.py)
    tripwire: bool = True
    tripwire_stall: bool = True            # Steam counts no time for a running game
    tripwire_diff: bool = True             # the app shows other hours than Steam
    tripwire_minutes: int = 120            # running time without a new minute from Steam, 30-1440
    tripwire_diff_hours: float = 3.0       # 0.5-100
    tripwire_check_minutes: int = 10       # 5-120
    tripwire_confirm: int = 3              # answers in a row before an alarm, 1-20
    tripwire_learn: bool = True            # wait longer when Steam usually reports later
    tripwire_repeat_hours: int = 24        # tell the same problem again, 0 = never (0-720)
    tripwire_recovered: bool = True        # say so when it is fine again
    tripwire_done_minutes: int = 30        # v2.8.6: so much may be missing once a game has ended, 5-600
    tripwire_restart: bool = True          # v2.8.6: start a game again that Steam stopped counting
    tripwire_catch_up: bool = True         # v2.8.6: play the missing time again
    tripwire_tries: int = 2                # v2.8.6: restarts of one game before the app gives up, 1-20
    tripwire_ignore: list[int] = field(default_factory=list)
    tripwire_desktop: bool = True
    tripwire_phone: bool = True
    # v2.5.1 internet outage: the games run on, afterwards the app compares with Steam (see net_watch.py)
    net_watch: bool = True
    net_check_minutes: int = 1             # look for the internet, 1-60
    net_compare: bool = True               # compare with Steam afterwards
    net_compare_minutes: int = 120         # so long Steam may take to report, 30-720
    net_catch_up: bool = True              # run or unlock again what did not arrive
    net_min_minutes: int = 2               # shorter outages stay in the log, 0-120
    net_note_back: bool = True             # tell when the internet is back
    net_note_result: bool = True           # tell what the comparison found
    net_board: bool = True                 # the phone app shows the result once
    net_desktop: bool = True
    net_phone: bool = True
    # v2.8.5 history of the outages and the addresses of PC and phones (see net_history.py)
    net_keep: bool = True                  # write every outage into steam_cache.db
    net_keep_short: bool = True            # also those shorter than net_min_minutes
    net_keep_days: int = 365               # 0 = for good
    net_public_ip: bool = True             # ask Cloudflare for the address the internet sees
    # v3.2.9 invisible to the Steam friends while games idle (see friend_status.py)
    inv_on: bool = False
    inv_status: str = "invisible"          # invisible | offline (without the chat)
    inv_after: str = "before"              # before = as it was | online | away | busy | nothing = stays hidden
    inv_parts: list[str] = field(default_factory=lambda: ["playtime", "achievements", "cards"])
    inv_paused: bool = True                # also while the games are paused
    inv_own: bool = False                  # visible while you play a game of your own
    inv_delay: int = 60                    # seconds after the last game, 0-3600
    inv_respect: bool = True               # a status changed by hand stays
    inv_strict: bool = False               # start no game before Steam has taken the status
    inv_window: bool = False               # only between these hours
    inv_from: int = 8                      # 0-23
    inv_to: int = 18                       # 0-23
    inv_tell: str = "trouble"              # message on PC and phone: trouble | all | none
    # v2.7.9 keep the PC awake while it idles, put it to sleep when everything is finished (see pc_power.py)
    awake_on: bool = True
    awake_parts: list[str] = field(default_factory=lambda: ["playtime", "achievements", "free", "cards"])
    awake_display: bool = False            # the screen stays on as well
    awake_paused: bool = True              # also while something only waits
    awake_standby: bool = False            # also while "wait for new games" has nothing to do
    awake_battery: bool = False            # also without mains ...
    awake_battery_min: int = 30            # ... down to this charge in percent, 5-100
    after_action: str = "none"             # none | sleep | hibernate | shutdown
    after_parts: list[str] = field(default_factory=lambda: ["playtime", "achievements", "free", "cards"])
    after_schedule: bool = False           # the end of a schedule's time counts as finished
    after_idle_minutes: int = 10           # nobody at mouse and keyboard, 0-240 (0 = do not look)
    after_countdown: int = 120             # seconds to cancel it, 30-3600
    after_respect: bool = True             # wait while another program keeps the PC awake
    after_window: bool = False             # only between these hours
    after_from: int = 22                   # 0-23
    after_to: int = 7                      # 0-23
    after_snooze: int = 30                 # "later": minutes, 5-480
    after_repeat: bool = False             # stays set after it has happened once
    after_desktop: bool = True
    after_phone: bool = True
    # v3.0.9 what idling costs in electricity, always an estimate (see power_cost.py)
    cost_on: bool = True
    cost_watts: float = 60.0               # the PC while nothing but idling runs, 1-3000
    cost_price: float = 0.373              # per kWh, in the currency below
    cost_currency: str = "EUR"
    cost_anyway: str = "never"             # would the PC be on anyway? never | hours | always
    cost_from: int = 8                     # 0-23
    cost_to: int = 23                      # 0-23
    cost_days: list[int] = field(default_factory=lambda: [0, 1, 2, 3, 4, 5, 6])     # 0 = Monday
    cost_extra_watts: float = 5.0          # what idling adds while the PC is on anyway
    cost_parts: list[str] = field(default_factory=lambda: ["playtime", "achievements"])
    cost_main: str = "month"               # the large number: today | week | month | year | all
    cost_night: bool = False               # a second price ...
    cost_night_price: float = 0.3
    cost_night_from: int = 22              # ... between these hours, 0-23
    cost_night_to: int = 6
    # v1.9.6 good-morning report: what happened since yesterday (see morning_report.py)
    morning_enabled: bool = True
    morning_hour: int = 8                  # 0-23
    morning_minute: int = 0                # 0-59
    morning_days: list[int] = field(default_factory=lambda: list(range(7)))     # 0 = Monday
    morning_late_hours: int = 6            # the PC was off: still send it this many hours later, 0-23
    morning_parts: list[str] = field(default_factory=lambda: ["hours", "games", "free", "ach", "errors", "now", "total", "joke"])
    morning_top: int = 3                   # names per line, 1-10
    morning_skip_empty: bool = False       # no message when nothing has happened
    morning_phone: bool = True             # message on the phone
    morning_push_names: bool = False       # game names in what passes through the ntfy server
    morning_desktop: bool = False          # message on the PC
    # v2.0.9: keyboard, mouse, fans … show the running light of the window (see rgb_sync.py)
    rgb_sync: bool = False
    rgb_source: str = "auto"               # auto · openrgb · windows (Dynamic Lighting)
    rgb_host: str = "127.0.0.1"            # where the SDK server of OpenRGB runs
    rgb_port: int = 6742
    rgb_effect: str = "app"                # app (like the window) · loop · comet · pulse · static
    rgb_colors: str = "app"                # app (like the window) · design · accent · rainbow
    rgb_spread: str = "device"             # device = a full lap on each · chain = one lap across all · same = one colour
    rgb_when: str = "always"               # always · window (only while it is in front) · games (only while one runs)
    rgb_brightness: int = 100              # percent, 5-100
    rgb_seconds: int = 0                   # seconds per lap, 0 = like the window
    rgb_reverse: bool = False              # other way round
    rgb_fps: int = 30                      # pictures per second, 5-60
    rgb_restore: bool = True               # put the old lighting back afterwards
    rgb_skip: list[str] = field(default_factory=list)      # names of devices that are left alone
    # v1.4.7 savegame tab: the whole library next to the saves found (see save_browser.py)
    savetab_show: str = "all"              # all | with | without (saves on this PC)
    savetab_autoscan: bool = True          # look for saves the first time the tab is opened
    savetab_extra: bool = True             # also list saves of games that are not in the library
    savetab_backups: bool = True           # show backup count + date of the last backup
    savetab_sort: str = "name"             # name | modified | size | appid
    savetab_double: str = "edit"           # double-click: edit | places | folder | backup
    # v1.6.3 screenshots and Workshop (see media_library.DEFAULTS)
    shots_show: str = "all"                # all | local | uploaded | unlisted (missing in Steam's list)
    shots_sort: str = "newest"             # newest | oldest | largest | smallest
    shots_double: str = "open"             # double-click: open | folder | steam
    shots_thumb_size: int = 160            # width of the previews, 80-400
    shots_autoscan: bool = True            # read the folders the first time the page is opened
    shots_all_accounts: bool = False       # every Steam account of this PC, not only the own one
    shots_export_kind: str = "zip"         # zip | folder
    shots_export_readable: bool = True     # "Game 2026-12-21 23-45-10.jpg" instead of Steam's numbers
    shots_export_folders: bool = True      # one folder per game
    shots_add_date: str = "file"           # own pictures: date of the file | now
    shots_add_quality: int = 90            # own pictures: JPG quality, 50-100
    shots_add_max_side: int = 0            # own pictures: longest side in pixels, 0 = as large as Steam allows
    shots_backup_dir: str = ""             # deleted screenshots go here first; "" = data folder/screenshots
    shots_backup_keep: int = 20            # 0 = keep all
    workshop_show: str = "all"             # all | outdated | problems | orphan
    workshop_double: str = "web"           # double-click: web | steam | folder
    workshop_titles: bool = True           # ask Steam for names and newest versions (public, no login)
    # v1.5.7 plain-text savegames + cheat menu (see game_cheats.DEFAULTS)
    cheats_prefer: bool = True             # "Edit save" opens the plain view first when the game supports it
    cheats_only_library: bool = False      # list only games of the own library
    cheats_confirm: bool = True            # list the changes and ask before writing
    cheats_verify: bool = True             # read the file again after writing and compare
    cheats_clamp: bool = True              # keep values inside the range the game can handle
    cheats_check_running: bool = True      # refuse to write while the game is running
    cheats_group_digits: bool = True       # 1.000.000 instead of 1000000
    cheats_mod_updates: bool = True        # ask GitHub for the newest mod version when a game is opened
    cheats_own_file: str = ""              # own game descriptions (JSON, same layout as game_cheats.json)
    # v1.4.1 savegame editor: defaults = recommended (see save_editor.Options)
    save_editor_backup: bool = True        # copy every file before it is changed
    save_editor_backup_keep: int = 20      # copies per game (0 = keep all)
    save_editor_full_backup: bool = False  # also a full ZIP of the game's saves before the first change
    save_editor_confirm: bool = True       # list the changes and ask before writing
    save_editor_keep_types: bool = True    # numbers stay numbers, true/false stays true/false
    save_editor_check_changed: bool = True  # stop when the game changed the file meanwhile
    save_editor_decompress: bool = True    # unpack gzip/zlib saves (and pack them again)
    save_editor_hex_fallback: bool = True  # unknown formats open in the hex view
    save_editor_max_mb: int = 64           # bigger files open read-only
    save_editor_sqlite_rows: int = 5000    # rows per table
    save_editor_case: bool = False         # search: match case
    save_editor_regex: bool = False        # search: regular expressions
    save_editor_keys: bool = True          # search in names/paths
    save_editor_values: bool = True        # search in values
    save_editor_whole: bool = False        # search: whole value only
    # v1.4.9 Store search tab (see store_search.py) – defaults = recommended
    store_search_query: dict = field(default_factory=dict)      # the last search (form + search line)
    store_search_presets: list = field(default_factory=list)    # own saved searches [{"name", "query"}]
    store_search_columns: list = field(default_factory=lambda: list(_STORE_SEARCH_COLUMNS))
    store_search_columns_rev: int = 0      # v1.9.0: 1 = the columns were checked for the new default ones
    store_search_facts_limit: int = 200    # playthrough times / ProtonDB ratings fetched per click at most
    store_search_limit: int = 5000         # rows shown at most (0 = every hit; CSV export always gets all)
    store_search_live: bool = True         # search while typing
    store_search_delay_ms: int = 400       # pause after the last key before searching
    store_search_double: str = "store"     # double-click: store | steamdb | achievements | copy
    store_search_tag_count: int = 3        # tags shown in the Tags column
    store_search_mark_owned: bool = True   # owned apps in green
    store_search_cheap_max: float = 1.0    # "Many games for little money": highest price in euros
    store_search_tag_language: str = ""    # "" = the language of the app
    # v2.1.1 cheap packs (bundles.py) and the Steam cart (cart.py)
    bundles_query: dict = field(default_factory=dict)      # the last search
    bundles_auto: bool = True              # load the list again when it is shown and too old
    bundles_cache_hours: int = 24          # too old after this many hours
    bundles_full_days: int = 14            # look through every bundle number again after this many days
    bundles_pause_ms: int = 500            # pause between two questions to Steam
    bundles_limit: int = 5000              # rows shown at most (0 = all)
    bundles_double: str = "store"          # double-click: store | content | mark | steamdb
    # v2.1.9: every package of Steam in the cache (steam_packages.LIMITS and SWITCHES have the same values)
    pkgs_on: bool = False
    pkgs_paused: bool = False
    pkgs_scope: str = "hidden"             # hidden = every number that exists | all = what the Store shows | store = its lists
    pkgs_stream: bool = True               # changed packages at once, from Steam's list of changes
    pkgs_minutes: int = 5                  # own look at that list while Free Packages does not listen
    pkgs_full_days: int = 30               # through every number again after this many days
    pkgs_recent: int = 100_000             # newest numbers the short walk looks at again
    pkgs_pause_ms: int = 500               # pause between two questions
    pkgs_single: bool = False              # pack search: also packages with only one game
    # v2.3.8: everything on the Steam market in the cache (market_catalog.LIMITS and SWITCHES have the same values)
    mkt_on: bool = False
    mkt_paused: bool = False
    mkt_scope: str = "all"                 # all | steam (cards, backgrounds …) | games
    mkt_only: str = ""                     # AppIDs, "" = every game
    mkt_skip: str = ""
    mkt_auto: bool = True                  # through everything again after mkt_days
    mkt_days: int = 7                      # v2.4.4: was 30
    mkt_week_default: bool = True          # the 7 days have replaced the old 30 already
    mkt_pause: int = 5                     # seconds between two questions
    mkt_rest_minutes: int = 5              # after "too many requests"; doubles every time
    mkt_points: int = 60                   # earlier prices kept per thing
    mkt_convert: bool = True               # show the prices in the own currency
    mkt_results: int = 1000                # lines a search shows
    mkt_order: str = "dear"                # dear | cheap | offers | name
    # v2.4.4: the price history of everything on the market (market_history.LIMITS, SWITCHES and CHOICES)
    mh_on: bool = False
    mh_paused: bool = False
    mh_scope: str = "all"                  # all | steam (cards, backgrounds …) | games | own
    mh_order: str = "offers"               # what comes first: offers | dear | cheap | name
    mh_own_first: bool = True
    mh_days: int = 0                       # ask again after … days, 0 = once; the market list brings new prices
    mh_keep_days: int = 0                  # days of history that are kept, 0 = everything Steam knows
    mh_min_offers: int = 0
    mh_min_price: float = 0.0              # US dollars
    mh_only: str = ""                      # AppIDs, "" = every game
    mh_skip: str = ""
    mh_pause: int = 8                      # seconds between two questions
    mh_adapt: bool = True                  # slower after "too many requests"
    mh_rest_minutes: int = 5
    mh_cap_gb: int = 10                    # stops when the file is that big
    mh_min_free_gb: int = 5                # or when the drive has less room than that
    # v2.6.1: the watch list of the market and its price alarm, which only tells (market_watch.LIMITS, SWITCHES and CHOICES)
    mw_on: bool = True                     # without anything on the list nobody is asked
    mw_minutes: int = 30                   # between two looks at the same thing
    mw_source: str = "lowest"              # lowest (cheapest offer) | median (sold for in 24 hours)
    mw_confirm: int = 1                    # rings after so many looks in a row
    mw_rearm: int = 3                      # percent the price has to go back before it may ring again
    mw_more: int = 10                      # rings again after another … percent, 0 = no
    mw_repeat_hours: int = 0               # reminds again while it lasts, 0 = no
    mw_min_sold: int = 0                   # only if so many were sold in 24 hours
    mw_quiet: bool = False
    mw_quiet_from: int = 22
    mw_quiet_to: int = 8
    mw_quiet_do: str = "later"             # later (tell afterwards) | drop (only write it down)
    mw_desktop: bool = True
    mw_phone: bool = True
    mw_new_drop: int = 10                  # what a new thing on the list starts with
    mw_new_rise: int = 0
    mw_new_days: int = 7                   # 0 = since it was put on the list
    mw_new_once: bool = False
    mw_pause: int = 8                      # seconds between two questions
    mw_adapt: bool = True                  # slower by itself after "too many requests"
    mw_rest_minutes: int = 5               # doubles every time
    mw_log_most: int = 200                 # past alarms that are kept
    cart_max_items: int = 50               # into the cart with one click at most
    cart_batch: int = 10                   # sent to Steam together
    cart_pause_ms: int = 1000              # pause between two of these
    cart_confirm: bool = True              # show the list with today's prices first
    cart_warn_total: float = 50.0          # ask once more above this sum in euros (0 = never)
    cart_unmark: bool = True               # take the marks off what lies in the cart
    cart_open: str = "browser"             # afterwards: browser | steam | none
    save_editor_hex_width: int = 16        # bytes per hex row
    save_editor_endian: str = "little"     # little | big (hex number search)
    save_editor_json_indent: str = "auto"  # auto (keep layout) | 0 | 2 | 4 | tab
    save_editor_encoding: str = "auto"     # auto | utf-8 | utf-16 | cp1252 | latin-1
    save_editor_registry: bool = True      # Windows: edit the game's registry keys (Unity PlayerPrefs)
    save_editor_list_all: bool = False     # list every file of the save places, not only known formats
    save_editor_format_map: str = ""       # own rules, e.g. "sav=json; dat=hex"
    # v1.3.8: idle schedules – when each function (playtime, achievements, cards, free) may run
    schedule_enabled: bool = False
    schedule_rules: list = field(default_factory=list)      # see schedule.normalize_rule
    schedule_modes: dict = field(default_factory=dict)      # {mode: {"outside": pause|stop|ignore, "auto_start": bool}}
    schedule_log: bool = True                               # write every change into the log
    schedule_apply_parallel: bool = True                    # rules may lower "games at the same time"
    # v1.5.5 command line and server mode (see cli.py, headless.py)
    cli_enabled: bool = True                # the window answers "steam-idle status/start/stop" of this user
    cli_achievements: bool = True           # … and may start unlocking achievements (always needs --yes)
    server_start: str = "playtime"          # what "serve" starts: playtime | achievements | both | resume | none
    server_wait_minutes: float = 10.0       # wait so long for Steam and its login, 0 = forever
    server_check_seconds: float = 60.0      # ask again whether Steam is still there, 0 = never
    server_status_minutes: float = 30.0     # one status line every N minutes, 0 = never
    server_exit_when_done: bool = False     # end the server when nothing is left to do
    server_remote: bool = True              # serve the phone remote (when it is switched on)
    server_ai: bool = True                  # serve the AI endpoint (when it is switched on)
    # v1.3.7 stats & achievement editor (B): every safety rule is an option, defaults = recommended
    stats_editor_enabled: bool = True
    stats_confirm: str = "always"            # always | warnings | never
    stats_respect_limits: bool = True
    stats_respect_increment_only: bool = True
    stats_respect_max_change: bool = True
    stats_edit_protected: bool = False
    stats_show_protected: bool = True
    stats_show_avgrate: bool = True
    stats_warn_percent: float = 1000.0
    stats_warn_absolute: float = 1_000_000.0
    stats_backup: bool = True
    stats_backup_keep: int = 20
    stats_reset_enabled: bool = False
    stats_reset_achievements_too: bool = False
    stats_save_wait_seconds: int = 5
    stats_float_decimals: int = 2
    achv_confirm: bool = True
    achv_fetch_percent: bool = True
    achv_default_filter: str = "all"
    achv_allow_protected: bool = False
    achv_allow_closed: bool = False
    steam_library: str = "steamclient"  # "steamclient" = Steam's own steamclient64.dll (default); "game" = debug: a game's steam_api64.dll
    free_batch_size: int = 0        # 0 = run continuously until Steam's activation limit; 1–50 = pause/pipeline checkpoint
    free_cooldown_minutes: int = 91
    # Own activation counter (rolling window). New installs: 30 per 90 minutes (Steam's real limit).
    # Existing installs without these keys keep the old assumption 50 per 60 minutes (see load_settings).
    # free_window_limit 0 = counter off (only Steam's own "rate limited" answer pauses the pipeline).
    free_window_limit: int = 30
    free_window_minutes: int = 90
    # v3.8.4: how many random packages decide after a refusal; 0 = go on until one works, also during the pause
    free_random_checks: int = 2
    free_request_delay: float = 1.5
    free_save_cookies: bool = False
    free_sessionid: str = ""
    free_steam_login_secure: str = ""
    # Since 1.0.5 Free Packages only claims; the old pipeline steps stay as fields for config
    # compatibility with older versions, but are always claim=on, rest=off.
    pipeline_claim: bool = True
    pipeline_reload: bool = False
    pipeline_achievements: bool = False
    pipeline_playtime: bool = False
    pipeline_loop: bool = True
    # The Qt window (PySide6 + QFluentWidgets), see src/steam_idle/qt_ui/
    qt_theme: str = "auto"                  # auto (like the system) · light · dark
    qt_design: str = "fluent"               # colour scheme, see qt_ui/designs.py (fluent, deepblue, neon, …, custom)
    qt_bg1: str = "#1d2233"                 # window colour top left (design "custom")
    qt_bg2: str = "#12151f"                 # window colour bottom right (design "custom")
    qt_accent: str = "#66c0f4"              # accent colour (buttons, progress bars, selection)
    qt_mica: bool = True                    # Mica glass background on Windows 11 (drawn by Windows itself)
    qt_knot: str = "alive"                  # the knot on the overview: alive · still · off
    qt_glow: str = "window"                 # light running around: off · window · cards · table · all
    qt_glow_style: str = "loop"             # loop · comet · pulse · static
    qt_glow_colors: str = "design"          # design · accent · rainbow · custom
    qt_glow_c1: str = "#66c0f4"             # own glow colours (qt_glow_colors = custom)
    qt_glow_c2: str = "#8a7bff"
    qt_glow_c3: str = "#ff7ad9"
    qt_glow_seconds: int = 6                # seconds per lap (1–60)
    qt_glow_width: int = 2                  # line width in pixels (1–8)
    qt_glow_soft: int = 8                   # soft light around the line in pixels (0–24)
    qt_glow_strength: int = 90              # brightness in percent (10–100)
    qt_glow_tail: int = 35                  # length of the comet's tail in percent of the frame (5–100)
    qt_glow_fps: int = 30                   # frames per second (10–120, 30 recommended)
    qt_glow_reverse: bool = False           # run counter-clockwise
    qt_glow_pause_scroll: bool = True       # stand still while a list scrolls
    qt_glow_only_active: bool = True        # stand still while another window is in front
    qt_smooth_scroll: bool = True           # animated scrolling in tables and pages
    qt_scroll_ms: int = 120                 # glide per wheel notch in ms (0–600, 120 recommended)
    qt_scroll_fps: int = 0                  # scroll animation frame rate (0 = monitor refresh rate)
    qt_scroll_accel: bool = False           # speed up when the wheel spins fast
    qt_scroll_snap: str = "row"             # row = always stop on a whole row (like Tk) · pixel = anywhere
    qt_scroll_style: str = "direct"         # direct = starts at once and fades out · soft = also starts gently
    qt_row_cache: bool = True               # keep finished rows as pictures: less work per frame while scrolling
    qt_pic_preload: bool = True             # read all cached game pictures into memory, not only the visible ones
    qt_pic_prefetch: bool = True            # quietly fetch the missing ones of the whole library from Steam
    qt_pic_memory_mb: int = 256             # memory for finished pictures (16–8192)
    qt_scroll_rows: int = 3                 # rows per wheel notch (1–10, 3 = Windows default)
    qt_row_height: int = 30                 # table row height in pixels (20–60)
    qt_alt_rows: bool = True                # alternate row colours in tables
    row_numbers: bool = True                # v1.7.6: place in the list left of the game (both Python windows)
    qt_font_scale: int = 100                # text size in percent (80–150)
    qt_font: str = ""                       # v3.6.1: font of the window ("" = the one of the system, recommended)
    qt_font_title: str = ""                 # … of headings ("" = like the text)
    qt_font_list: str = ""                  # … of the lists ("" = like the text)
    qt_font_mono: str = ""                  # … of log, code and tables of figures ("" = Consolas)
    qt_font_files: list[str] = field(default_factory=list)     # files of chosen fonts from one's own folders
    font_folders: list[str] = field(default_factory=list)      # folders with one's own fonts, only read
    font_web: bool = True                   # list the free fonts that can be loaded; nothing is asked before "Load"
    font_favourites: list[str] = field(default_factory=list)   # v3.6.6: fonts with a star
    font_shuffle: bool = False              # another font every now and then; the chosen ones above stay as they are
    font_shuffle_every: int = 1             # … every so many (1–999)
    font_shuffle_unit: str = "days"         # … minutes · hours · days · weeks · months
    font_shuffle_from: str = "program"      # program = came with it or loaded · favourites · pc = system and own folders · all
    font_shuffle_parts: str = "one"         # one = one font for everything · titles = only headings · mixed = each part its own
    font_shuffle_kinds: list[str] = field(default_factory=lambda: ["sans", "serif", "display", "hand", "mono", "other"])
    font_shuffle_start: bool = False        # also at every start of the program
    font_shuffle_fair: bool = True          # none comes twice before each one was there
    font_shuffle_tell: bool = True          # say which one it is, with a button back
    font_sample: str = ""                   # one's own test text in the window "Fonts" ("" = the usual sentence)
    font_sample_size: int = 22              # … in pixels (8–72)
    font_sample_list: bool = False          # … also in every line of the list
    qt_list_zoom: int = 115                 # v1.7.9: size of the lists in percent, rows, text and pictures (70–250)
    qt_zoom_snap: bool = True               # whole rows only, and every zoom step shows exactly some more or fewer
    qt_zoom_rows: int = 1                   # how many rows one zoom step is (1–5)
    qt_ui_zoom: int = 100                   # v1.7.9: size of the whole window in percent, after a restart (80–200)
    # v2.3.5: updates in plain sight
    qt_title_update: bool = True            # box "Check for updates" / "Update to vX" in the title bar
    qt_title_click: str = "now"             # a click on "Update to vX": now | window = change log and question first
    qt_title_log: bool = True               # box "Change log" next to it
    qt_update_note: str = "system"          # notice of an update: system (Windows, with buttons) | window | both
    qt_update_card: bool = True             # small card while the window is away for the update
    qt_nav_open: bool = True                # v1.7.9: menu on the left with its names, not only the icons
    qt_free_panel: bool = True              # Free Packages: the filter panel is open
    qt_free_open: list[str] = field(default_factory=lambda: ["presets", "types", "search"])   # its unfolded parts
    qt_store_panel: bool = True             # Store search: the filter panel is open
    qt_packs_open: list[str] = field(default_factory=lambda: ["price", "mine"])    # Packs: its unfolded parts
    qt_store_open: list[str] = field(default_factory=lambda: ["kinds", "price"])   # its unfolded parts
    qt_saves_panel: bool = True             # Savegames: the options panel is open
    qt_saves_open: list[str] = field(default_factory=lambda: ["list", "backups", "places"])   # its unfolded parts
    qt_media_panel: bool = True             # Screenshots & Workshop: the options panel is open
    qt_media_open: list[str] = field(default_factory=lambda: ["shots", "workshop"])   # its unfolded parts
    qt_inventory_panel: bool = True         # Inventory: the filter panel is open
    qt_inventory_open: list[str] = field(default_factory=lambda: ["filter", "rules"])   # its unfolded parts
    qt_editor_panel: bool = False           # Savegame editor: the options panel is open
    qt_editor_open: list[str] = field(default_factory=lambda: ["search", "safety"])   # its unfolded parts
    qt_cheats_panel: bool = False           # Cheat menu: the options panel is open
    qt_cheats_open: list[str] = field(default_factory=lambda: ["basic"])   # its unfolded parts
    qt_run_split: int = 50                  # Playtime in two tables: percent of the height for the upper one, 15-85
    qt_demo_rows: int = 0                   # extra test rows for the scroll test (0 = off, max 200000)

    @property
    def has_web_api(self) -> bool:
        """True when a Steam Web API key is configured (enables cloud playtimes & full achievement counts)."""
        return len(self.api_key.strip()) == 32

    def validate(self) -> list[str]:
        """Return a list of problems (empty if everything is fine).

        ``api_key`` and ``steam_id`` are optional: when omitted the tool loads the
        library directly from the local Steam client; when entered they are validated.
        """
        problems = []
        key = self.api_key.strip()
        sid = self.steam_id.strip()
        if key and len(key) != 32:
            problems.append("api_key")
        if sid and not (sid.isdigit() and len(sid) == 17):
            problems.append("steam_id")
        if self.hours_per_game < 0:
            problems.append("hours_per_game")
        if not 1 <= self.max_parallel <= STEAM_PARALLEL_LIMIT:
            problems.append("max_parallel")
        if self.skip_above_hours < 0:
            problems.append("skip_above_hours")
        if not 1 <= self.achievements_max_parallel <= STEAM_PARALLEL_LIMIT:
            problems.append("achievements_max_parallel")
        if self.achievements_max < 0:
            problems.append("achievements_max")
        if self.achievements_delay_seconds < 0:
            problems.append("achievements_delay_seconds")
        if self.achievements_order not in ACH_ORDER_MODES:
            problems.append("achievements_order")
        if self.playtime_order not in PT_ORDER_MODES:
            problems.append("playtime_order")
        if not 0 <= self.auto_refresh_minutes <= 1440:
            problems.append("auto_refresh_minutes")
        if self.debug_log_level not in LOG_LEVELS:
            problems.append("debug_log_level")
        return problems


# AppID lists in config.json whose order means nothing; saved sorted (v1.1.7).
ID_SET_KEYS = ("excluded", "extra_appids", "pause_ignore", "hidden_games")


def _ip4(value: object) -> str:
    """An IPv4 address in its plain form, else ""."""
    parts = str(value or "").strip().split(".")
    good = len(parts) == 4 and all(p.isascii() and p.isdigit() and str(int(p)) == p and int(p) < 256 for p in parts)
    return ".".join(parts) if good else ""


def parse_excluded(text: str) -> list[int]:
    """Read AppIDs from free text: numbers separated by commas, spaces or lines."""
    ids = []
    for token in text.replace(";", ",").replace("\n", ",").replace(" ", ",").split(","):
        token = token.strip()
        if token.isdigit() and int(token) > 0 and int(token) not in ids:
            ids.append(int(token))
    return ids


def _write_json(path: Path, data) -> None:
    """Crash-safe write (unique temp file, fsync, validate, one rolling .bak) – see safe_store."""
    safe_store.atomic_write_json(Path(path), data)


FREE_WINDOW_LIMIT_MAX = 200
LEGACY_FREE_WINDOW_LIMIT = 50
LEGACY_FREE_WINDOW_MINUTES = 60


def _migrate_steam_check(settings: Settings, data: dict) -> None:
    """v3.4.3: the Steam check has a new question. Whoever had it ask for the achievements gets it, once; a file with ``trophy_on`` already knows it."""
    old = data.get("sc_probes")
    if "trophy_on" not in data and isinstance(old, list) and "counts" in old and "trophies" not in old:
        settings.sc_probes = [*old, "trophies"]
    # v3.4.9: the same for the DLCs, for whoever had it ask for the prices
    if "addon_on" not in data and isinstance(old, list) and "price" in old and "dlcs" not in old:
        settings.sc_probes = [*settings.sc_probes, "dlcs"]
    # v3.5.2: and for the player numbers
    if "players_on" not in data and isinstance(old, list) and "price" in old and "players" not in old:
        settings.sc_probes = [*settings.sc_probes, "players"]
    # v3.5.3: and for the Steam Cloud, for whoever had it ask for the purchases
    if "cl_on" not in data and isinstance(old, list) and "history" in old and "cloud" not in old:
        settings.sc_probes = [*settings.sc_probes, "cloud"]
    # v3.5.9: and for the mods, for whoever had it ask for the player numbers
    if "mods_on" not in data and isinstance(old, list) and "players" in old and "mods" not in old:
        settings.sc_probes = [*settings.sc_probes, "mods"]


def _migrate_kinds(settings: Settings, data: dict) -> None:
    """v4.0.6: tools have a choice of their own. Whoever had "apps and tools" off, or out of the self-destruction, keeps both so."""
    if "include_tools" in data or not data:
        return
    settings.include_tools, settings.rank_count_tools = settings.include_apps, settings.rank_count_apps
    settings.dice_apps = settings.dice_tools = settings.dice_other          # demos have to be ticked on purpose
    settings.gone_apps, settings.players_apps = settings.gone_tools, settings.players_tools
    if "boom_kinds" in data and isinstance(settings.boom_kinds, list) and "app" in settings.boom_kinds and "tool" not in settings.boom_kinds:
        settings.boom_kinds = [*settings.boom_kinds, "tool"]


def _migrate_free_window(settings: Settings, data: dict) -> None:
    """Existing installs (config written before v0.6.0) keep the old 50-per-hour assumption.

    Only brand-new installs get Steam's real limit (30 per 90 minutes) as default; everyone can
    change both values freely in the settings.
    """
    if "free_window_limit" not in data:
        settings.free_window_limit = LEGACY_FREE_WINDOW_LIMIT
    if "free_window_minutes" not in data:
        settings.free_window_minutes = LEGACY_FREE_WINDOW_MINUTES
    if "free_cooldown_minutes" not in data and data:
        settings.free_cooldown_minutes = 61


def load_settings(path: Optional[Path] = None) -> Settings:
    target = CONFIG_FILE if path is None else Path(path)
    settings = Settings()
    # Damaged/empty file: kept as config.json.corrupt and the last good config.json.bak is used.
    data = safe_store.read_json(target, default=None, expect=dict)
    if data is None:
        safe_store.remember(target, asdict(settings))
        return settings
    plain = dict(data)
    unreadable = secret_box.open_dict(plain)  # v1.3.6: secrets are sealed as sia1: (AES-256-GCM)
    for key, value in plain.items():
        if hasattr(settings, key):
            setattr(settings, key, value)
    if unreadable:
        from .debug_log import dlog_warn
        from . import key_vault
        dlog_warn("config", "Encrypted settings could not be opened (other PC or account? import a transfer "
                            "package): " + ", ".join(unreadable) + (f" – {key_vault.last_error()}"
                                                                   if key_vault.last_error() else ""))
    _migrate_free_sort(settings, data)
    _migrate_free_window(settings, data)
    _migrate_steam_check(settings, data)
    _migrate_kinds(settings, data)
    from . import setup_guide
    setup_guide.normalize(settings, data)
    from . import limit_watch
    old_room = {}
    if limit_watch.room_by_default(data):
        settings.limit_watch_action, settings.limit_watch_room_default = limit_watch.ACTION_ROOM, True
        old_room = {"limit_watch_action": data.get("limit_watch_action"), limit_watch.ROOM_KEY: False}
    if "mkt_week_default" not in data and data.get("mkt_days") == 30:       # v2.3.8 wrote its default down
        settings.mkt_days = 7
    if "rank_decimals" not in data and data.get("stats_float_decimals", 2) != 2:     # one setting for both until v2.7.5
        settings.rank_decimals = data["stats_float_decimals"]
    if "rank_ladder_minutes" not in data and data.get("rank_ladder_hours", 24) != 24:     # hours until v2.9.9; 24 was only its default
        settings.rank_ladder_minutes = data["rank_ladder_hours"] * 60 if isinstance(data["rank_ladder_hours"], int) else 10
    from .update_auto import mode_from
    settings.update_mode = mode_from(data)      # before v1.7.7: two switches
    if "update_check_every" not in data and "update_check_hours" in data:   # v1.7.1 to v1.7.6: hours only
        settings.update_check_every, settings.update_check_unit = data["update_check_hours"], "hours"
    settings.pipeline_claim = True
    settings.pipeline_reload = settings.pipeline_achievements = settings.pipeline_playtime = False
    settings.free_watch_hours = max(0, min(int(settings.free_watch_hours), 168))
    settings.free_watch_claim = bool(settings.free_watch_claim)
    from .free_live import normalize as _normalize_live
    _normalize_live(settings)
    try:
        from . import wishlist as _wl
        settings.wishlist_check_hours = _wl.normalize_hours(settings.wishlist_check_hours)
        settings.wishlist_min_discount = _wl.normalize_discount(settings.wishlist_min_discount)
        settings.wishlist_max_price = _wl.normalize_price(settings.wishlist_max_price)
        settings.wishlist_country = _wl.normalize_country(settings.wishlist_country)
    except Exception:  # noqa: BLE001 - never block loading settings
        pass
    try:
        from . import savegames as _sg
        settings.savegame_keep = _sg.normalize_keep(settings.savegame_keep)
        settings.savegame_dir = str(settings.savegame_dir or "").strip()
        from . import ludusavi as _lud
        for name in ("savegame_ludusavi", "savegame_ludusavi_save", "savegame_ludusavi_config",
                     "savegame_ludusavi_untagged", "savegame_ludusavi_other_os", "savegame_ludusavi_proton",
                     "savegame_ludusavi_registry", "savegame_ludusavi_cloud"):
            setattr(settings, name, bool(getattr(settings, name)))
        settings.savegame_ludusavi_scope = _lud.normalize_scope(settings.savegame_ludusavi_scope)
        settings.savegame_ludusavi_max_files = _lud.normalize_int(settings.savegame_ludusavi_max_files,
                                                                  20000, 1, 1_000_000)
        settings.savegame_ludusavi_max_mb = _lud.normalize_int(settings.savegame_ludusavi_max_mb, 4096, 1, 1_000_000)
        settings.savegame_ludusavi_extra_roots = _lud.normalize_roots(settings.savegame_ludusavi_extra_roots)
        url = str(settings.savegame_ludusavi_url or "").strip()
        from . import nonsteam as _ns
        for name in ("savegame_registry_machine", "savegame_nonsteam", "savegame_nonsteam_shortcuts",
                     "savegame_nonsteam_hidden", "savegame_nonsteam_unknown", "savegame_nonsteam_steam_places"):
            setattr(settings, name, bool(getattr(settings, name)))
        settings.savegame_registry_mode = _lud.normalize_mode(settings.savegame_registry_mode)
        settings.savegame_registry_max_kb = _lud.normalize_int(settings.savegame_registry_max_kb, 10240, 1, 1_000_000)
        settings.savegame_nonsteam_match = _ns.normalize_match(settings.savegame_nonsteam_match)
        settings.savegame_nonsteam_folders = _lud.normalize_roots(settings.savegame_nonsteam_folders)
        settings.savegame_own_games = _ns.normalize_own(settings.savegame_own_games)
        settings.savegame_ludusavi_url = url if url.startswith("https://") and url != _lud.MANIFEST_URL else ""
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import save_browser as _sb
        for key, value in _sb.options_from(settings).items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import media_library as _ml
        for key, value in _ml.options_from(settings).items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import game_cheats as _gc
        for key, value in _gc.options_from(settings).items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import save_editor as _se
        o = _se.options_from(settings)
        for name, value in o.__dict__.items():
            setattr(settings, "save_editor_" + name, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import collections_tidy as _ct
        settings.collections_rules = _ct.normalize_rules(settings.collections_rules)
        settings.collections_prefix = _ct.normalize_prefix(settings.collections_prefix)
        from . import collection_rules as _cr
        settings.collections_auto_rules = _cr.normalize_auto_rules(settings.collections_auto_rules)
        settings.collections_min_size = _cr._whole(settings.collections_min_size, 1, 9999, 2)
        from . import price_target as _pt
        settings.target_mode = _pt.normalize_mode(settings.target_mode)
        settings.price_source = _pt.normalize_source(settings.price_source)
        try:
            settings.price_goal = max(0.0, min(float(settings.price_goal), 100.0))
        except (TypeError, ValueError):
            settings.price_goal = 0.0
        try:
            settings.price_max_hours = max(0.0, float(settings.price_max_hours))
        except (TypeError, ValueError):
            settings.price_max_hours = 0.0
        country = str(settings.price_country or "DE").strip().upper()
        settings.price_country = country if len(country) == 2 and country.isalpha() else "DE"
        settings.itad_key = str(settings.itad_key or "").strip()
        from . import beat_times as _bt, protondb as _pdb
        for key, value in {**_bt.options_from(settings), **_pdb.options_from(settings)}.items():
            setattr(settings, key, value)
        settings.igdb_client_id = str(settings.igdb_client_id or "").strip()
        settings.igdb_client_secret = str(settings.igdb_client_secret or "").strip()
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import store_search as _ss
        for key, value in _ss.options_from(settings).items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import bundles as _bd, cart as _cart, market_catalog as _mc, market_history as _mh, market_watch as _mw, steam_packages as _sp
        for key, value in {**_bd.options_from(settings), **_cart.options_from(settings), **_sp.options_from(settings),
                           **_mc.options_from(settings), **_mh.options_from(settings), **_mw.options_from(settings)}.items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    try:
        from . import free_filter as _ff
        for key, value in _ff.options_from(settings).items():
            setattr(settings, key, value)
    except Exception:  # noqa: BLE001
        pass
    settings.cards_parallel = max(1, min(int(settings.cards_parallel), 32))
    settings.cards_check_minutes = max(5, min(int(settings.cards_check_minutes), 120))
    from . import card_farming, market
    settings.cards_order = card_farming.normalize_order(settings.cards_order)
    settings.cards_warmup_hours = max(0.0, min(market.to_number(settings.cards_warmup_hours, 0.0),
                                               card_farming.WARMUP_MAX_HOURS))
    settings.cards_warmup_parallel = max(1, min(market.to_number(settings.cards_warmup_parallel, 20), 32))
    if "cards_mode" not in data and (settings.cards_parallel != Settings.cards_parallel or settings.cards_warmup_hours > 0):
        settings.cards_mode = card_farming.OWN      # before v3.0.4 these options were all there was
    settings.cards_mode = card_farming.normalize_mode(settings.cards_mode)
    settings.cards_sweep_hours = max(0.0, min(market.to_number(settings.cards_sweep_hours, card_farming.SWEEP_HOURS),
                                              card_farming.WARMUP_MAX_HOURS))
    settings.cards_quick_minutes = max(0, min(market.to_number(settings.cards_quick_minutes, 5), card_farming.QUICK_MAX))
    settings.cards_skip_hours = max(0.0, min(market.to_number(settings.cards_skip_hours, 6.0), card_farming.SKIP_MAX_HOURS))
    settings.cards_hold_others = settings.cards_hold_others is not False
    if settings.cards_tell not in card_farming.TELL:
        settings.cards_tell = card_farming.TELL[0]
    for key, value in market.options_from(settings).items():
        setattr(settings, key, value)
    from . import card_buy, card_swap, friend_achievements, friend_hours, game_night, hidden_games, inventory
    for key, value in (inventory.options_from(settings) | card_swap.options_from(settings) | friend_hours.options_from(settings)
                       | hidden_games.options_from(settings) | game_night.options_from(settings)
                       | friend_achievements.options_from(settings) | card_buy.options_from(settings)).items():
        setattr(settings, key, value)
    settings.pause_when_playing = bool(settings.pause_when_playing)
    from . import other_device
    for key, value in other_device.options_from(settings).items():
        setattr(settings, key, value)
    from . import chat_options, event_helper, outlets, phone_push, phones, remote_relay
    for key, value in (phone_push.options_from(settings) | outlets.options_from(settings) | remote_relay.options_from(settings)
                       | phones.options_from(settings) | chat_options.options_from(settings)).items():
        setattr(settings, key, value)
    from . import net_history, ping_history
    for key, value in (ping_history.options_from(settings) | net_history.options_from(settings)).items():
        setattr(settings, key, value)
    for key, value in event_helper.options_from(settings).items():
        setattr(settings, key, value)
    from . import addons, card_watch, cloud_saves, companions, downloads, friend_status, game_news, giveaways, gone_games, jotter, launch_options, mod_watch, net_watch, other_shops, paid_prices, pc_power, perfect_games, play_diary, players_now, power_cost, release_calendar, room_guard, save_guard, shame_pile, shot_guard, steam_check, steam_level, tripwire, trophies, wish_prices
    for key, value in {**wish_prices.options_from(settings), **save_guard.options_from(settings), **shot_guard.options_from(settings), **room_guard.options_from(settings), **play_diary.options_from(settings), **trophies.options_from(settings), **shame_pile.options_from(settings), **downloads.options_from(settings), **gone_games.options_from(settings), **addons.options_from(settings), **cloud_saves.options_from(settings), **mod_watch.options_from(settings), **launch_options.options_from(settings), **players_now.options_from(settings), **jotter.options_from(settings), **companions.options_from(settings), **other_shops.options_from(settings), **steam_level.options_from(settings), **steam_check.options_from(settings), **giveaways.options_from(settings), **release_calendar.options_from(settings), **game_news.options_from(settings), **tripwire.options_from(settings), **net_watch.options_from(settings),
                       **pc_power.options_from(settings), **friend_status.options_from(settings), **perfect_games.options_from(settings), **paid_prices.options_from(settings), **card_watch.options_from(settings), **power_cost.options_from(settings)}.items():
        setattr(settings, key, value)
    from . import rgb_sync
    for key, value in rgb_sync.options_from(settings).items():
        setattr(settings, key, value)
    from . import morning_report
    for key, value in morning_report.options_from(settings).items():
        setattr(settings, key, value)
    from . import font_shuffle, font_store
    for key, value in {**font_store.options_from(settings), **font_shuffle.options_from(settings)}.items():
        setattr(settings, key, value)
    # "auto" (old default, game DLL first) and anything unknown become the new default "steamclient".
    settings.steam_library = settings.steam_library if settings.steam_library in ("steamclient", "game") else "steamclient"
    from .stats_editor import options_from
    for key, value in options_from(settings).items():
        setattr(settings, key, value)
    try:
        settings.pause_ignore = sorted({int(x) for x in settings.pause_ignore if int(x) > 0})
    except (TypeError, ValueError):
        settings.pause_ignore = []
    settings.hours_per_game = max(0.0, float(settings.hours_per_game))
    settings.max_parallel = max(1, min(int(settings.max_parallel), STEAM_PARALLEL_LIMIT))
    settings.achievements_max_parallel = max(1, min(int(settings.achievements_max_parallel), STEAM_PARALLEL_LIMIT))
    settings.achievements_max = max(0, int(settings.achievements_max))
    settings.achievements_delay_seconds = max(0.0, float(settings.achievements_delay_seconds))
    settings.achievements_delay_max_seconds = max(0.0, float(settings.achievements_delay_max_seconds))
    settings.achievements_natural = bool(settings.achievements_natural)
    from . import ach_extras, unlock_pacing
    for key, value in (*unlock_pacing.options_from(settings).items(), *ach_extras.options_from(settings).items()):
        setattr(settings, key, value)
    settings.ach_pace_games = unlock_pacing.clean_games(settings.ach_pace_games)
    from . import pictures, slot_share, updater
    for key, value in updater.options_from(settings).items():
        setattr(settings, key, value)
    from . import idle_review, store_pictures
    for key, value in idle_review.options_from(settings).items():
        setattr(settings, key, value)
    for key, value in (*pictures.options_from(settings).items(), *store_pictures.options_from(settings).items()):
        setattr(settings, key, value)
    settings.spic_place = str(settings.spic_place or "").strip()
    settings.sgdb_key = str(settings.sgdb_key or "").strip()
    settings.ladder_key = str(settings.ladder_key or "").strip()
    from . import ach_sets, chase, dlc_sets, family, free_dlc, game_dice, licence, list_start, milestones, plans, playlists, rank_hunter, self_destruct, stop_all
    for key, value in (*chase.options_from(settings).items(), *game_dice.options_from(settings).items(), *self_destruct.options_from(settings).items(), *stop_all.options_from(settings).items(), *playlists.options_from(settings).items(), *plans.options_from(settings).items(), *list_start.options_from(settings).items(), *rank_hunter.options_from(settings).items(), *milestones.options_from(settings).items(), *slot_share.options_from(settings).items(),
                       *family.options_from(settings).items(),
                       *licence.options_from(settings).items(), *dlc_sets.options_from(settings).items(), *ach_sets.options_from(settings).items(), *free_dlc.options_from(settings).items(), *limit_watch.options_from(settings).items()):
        setattr(settings, key, value)
    settings.ach_count_library = bool(settings.ach_count_library)
    settings.ach_count_steam = bool(settings.ach_count_steam)
    from . import ach_reach
    for key, value in ach_reach.options_from(settings).items():
        setattr(settings, key, value)
    settings.catalog_cache = bool(settings.catalog_cache)
    settings.cache_dir = str(settings.cache_dir or "").strip()
    settings.log_dir = str(settings.log_dir or "").strip()
    settings.move_compare = settings.move_compare if settings.move_compare in ("content", "size") else "content"
    settings.connect_settings = settings.connect_settings if settings.connect_settings in ("old", "new") else "old"
    settings.move_originals = settings.move_originals if settings.move_originals in ("delete", "keep") else "delete"
    from . import cache_manager, catalog_part, start_order
    settings.cache_storage = cache_manager.normalize_storage(settings.cache_storage)
    settings.cache_refresh = cache_manager.normalize_rules(settings.cache_refresh)
    settings.catalog_prices = bool(settings.catalog_prices)
    settings.start_order = start_order.normalize_mode(settings.start_order)
    settings.start_pages = start_order.normalize_pages(settings.start_pages)
    for key in start_order.LIMITS:
        setattr(settings, key, start_order.clamp(key, getattr(settings, key)))
    settings.catalog_memory = catalog_part.normalize_mode(settings.catalog_memory)
    settings.catalog_memory_auto_gb = catalog_part.clamp(
        settings.catalog_memory_auto_gb, catalog_part.MIN_AUTO_GB, catalog_part.MAX_AUTO_GB, catalog_part.DEFAULT_AUTO_GB)
    settings.catalog_memory_entries = catalog_part.clamp(
        settings.catalog_memory_entries, catalog_part.MIN_ENTRIES, catalog_part.MAX_ENTRIES, catalog_part.DEFAULT_ENTRIES)
    scope = str(settings.profile_scan_scope or "").strip().lower()
    settings.profile_scan_scope = scope if scope in PROFILE_SCAN_SCOPES else "catalog"
    try:
        raw_delay = settings.profile_page_delay
        delay = float(raw_delay.replace(",", ".") if isinstance(raw_delay, str) else raw_delay)
    except (TypeError, ValueError):
        delay = 2.0
    if delay != delay:  # NaN
        delay = 2.0
    settings.profile_page_delay = min(PROFILE_PAGE_DELAY_MAX, max(PROFILE_PAGE_DELAY_MIN, delay))
    settings.achievements_order = normalize_achievements_order(settings.achievements_order)
    settings.playtime_order = normalize_playtime_order(settings.playtime_order)
    settings.free_batch_size = max(0, min(int(settings.free_batch_size), 50))
    settings.free_cooldown_minutes = max(1, min(int(settings.free_cooldown_minutes), 1440))
    settings.free_window_limit = max(0, min(int(settings.free_window_limit), FREE_WINDOW_LIMIT_MAX))
    settings.free_window_minutes = max(1, min(int(settings.free_window_minutes), 1440))
    settings.free_random_checks = max(0, min(int(settings.free_random_checks), 20))
    settings.free_request_delay = max(0.5, float(settings.free_request_delay))
    settings.auto_refresh_minutes = max(0, min(int(settings.auto_refresh_minutes), 1440))
    settings.remote_enabled = settings.remote_enabled is True
    settings.autostart = settings.autostart is True
    from . import schedule as _schedule
    settings.schedule_enabled = settings.schedule_enabled is True
    if settings.server_start not in SERVER_STARTS:
        settings.server_start = "playtime"
    for key, top in (("server_wait_minutes", 1440.0), ("server_check_seconds", 3600.0),
                     ("server_status_minutes", 1440.0)):
        try:
            setattr(settings, key, max(0.0, min(float(getattr(settings, key)), top)))
        except (TypeError, ValueError):
            setattr(settings, key, getattr(Settings, key))
    settings.schedule_rules = _schedule.normalize_rules(settings.schedule_rules)
    settings.schedule_modes = _schedule.normalize_mode_options(settings.schedule_modes)
    settings.schedule_log = settings.schedule_log is not False
    settings.schedule_apply_parallel = settings.schedule_apply_parallel is not False
    settings.autostart_resume = settings.autostart_resume is not False
    settings.autostart_minimized = settings.autostart_minimized is not False
    try:
        settings.autostart_delay = max(0, min(int(settings.autostart_delay), 900))
    except (TypeError, ValueError):
        settings.autostart_delay = 60
    if settings.close_action not in CLOSE_ACTIONS:
        settings.close_action = "ask"
    settings.minimize_to_tray = settings.minimize_to_tray is True
    settings.tray_always = settings.tray_always is not False
    settings.tray_keep_shown = settings.tray_keep_shown is not False
    settings.tray_shown = settings.tray_shown is True
    settings.remember_window = settings.remember_window is not False
    settings.tray_hint_shown = settings.tray_hint_shown is True
    try:
        settings.remote_port = max(1024, min(int(settings.remote_port), 65535))
    except (TypeError, ValueError):
        settings.remote_port = 8765
    settings.remote_token = str(settings.remote_token or "").strip()
    settings.remote_address = _ip4(settings.remote_address)
    settings.remote_tls = settings.remote_tls is not False
    if settings.remote_cert_renew not in ("never", "start", "interval"):
        settings.remote_cert_renew = "start"
    try:
        settings.remote_cert_every = max(1, min(int(settings.remote_cert_every), 999))
    except (TypeError, ValueError):
        settings.remote_cert_every = 30
    if settings.remote_cert_unit not in ("days", "weeks"):
        settings.remote_cert_unit = "days"
    settings.remote_pair_secret = str(settings.remote_pair_secret or "").strip()
    settings.ai_enabled = settings.ai_enabled is True
    settings.ai_control = settings.ai_control is True
    settings.ai_plugin_link = settings.ai_plugin_link is True
    try:
        settings.ai_port = max(1024, min(int(settings.ai_port), 65535))
    except (TypeError, ValueError):
        settings.ai_port = 8766
    settings.ai_key = str(settings.ai_key or "").strip()
    raw_blocked = settings.ai_blocked_tools
    settings.ai_blocked_tools = sorted({str(x) for x in raw_blocked}) if isinstance(raw_blocked, list) else []
    settings.browser_enabled = settings.browser_enabled is True
    settings.browser_control = settings.browser_control is not False
    settings.browser_prices = settings.browser_prices is not False
    settings.browser_market = settings.browser_market is not False
    settings.browser_key = str(settings.browser_key or "").strip()
    for key, low, high, default in AI_LIMITS + BROWSER_LIMITS:
        try:
            setattr(settings, key, max(low, min(int(getattr(settings, key)), high)))
        except (TypeError, ValueError):
            setattr(settings, key, default)
    try:
        settings.qt_pic_memory_mb = max(16, min(int(settings.qt_pic_memory_mb), 8192))
    except (TypeError, ValueError):
        settings.qt_pic_memory_mb = 256
    settings.watch_for_new_games = bool(settings.watch_for_new_games)
    settings.debug_log_level = normalize_log_level(settings.debug_log_level)
    settings.log_rotate_mb = clamp_rotate_mb(settings.log_rotate_mb)
    settings.log_keep_files = clamp_rotate_keep(settings.log_keep_files)
    settings.excluded = [int(x) for x in settings.excluded]
    settings.extra_appids = [int(x) for x in settings.extra_appids]
    # What this process now believes is in the file: the base of the three-way merge on save,
    # so settings changed meanwhile by another window are not overwritten.
    # ``old_room`` is what the file really says, so the next save writes the new default.
    safe_store.remember(target, secret_box.seal_dict({**asdict(settings), **old_room}))
    if secret_box.has_plain(data):
        # Plain-text secrets of an older version (or of an older app next to this one): seal them now.
        try:
            save_settings(settings, target)
        except (OSError, safe_store.StoreError) as exc:
            from .debug_log import dlog_warn
            dlog_warn("config", f"Could not encrypt the secrets in {target.name}: {exc.__class__.__name__}")
    _apply_credential_store(settings, data, target)
    return settings


def settings_load_status(path: Optional[Path] = None) -> str:
    """``ok`` / ``missing`` / ``recovered`` (backup used) / ``corrupt`` for the last load of config.json."""
    return safe_store.last_status(CONFIG_FILE if path is None else Path(path))


_VIEW_SORTS = ("achievements_desc", "achievements_asc", "name_asc", "name_desc",
               "appid_desc", "appid_asc", "status", "random")
_STORE_SORTS = ("", "Released_DESC", "Reviews_DESC")


def _migrate_free_sort(settings: Settings, data: dict) -> None:
    """Before v0.5.0 ``free_sort_by`` held the Store scan order. It is now the list order; the scan
    order moved to ``free_store_sort_by``."""
    old = str(settings.free_sort_by or "")
    if "free_store_sort_by" not in data and old in ("", "Released_DESC", "Reviews_DESC"):
        settings.free_store_sort_by = old
        settings.free_sort_by = "status"
    if settings.free_sort_by not in _VIEW_SORTS:
        settings.free_sort_by = "achievements_desc"
    if settings.free_store_sort_by not in _STORE_SORTS:
        settings.free_store_sort_by = ""


def save_settings(settings: Settings, path: Optional[Path] = None) -> None:
    """Save the settings without losing changes made elsewhere in the meantime.

    Under a lock, the file is re-read and merged three-way: keys this window knows but did not
    change keep the value now on disk, unknown keys are kept, keys changed here win. Raises
    :class:`safe_store.StoreError` when the file could not be written (the previous file stays
    intact).
    """
    target = CONFIG_FILE if path is None else Path(path)
    ours = asdict(settings)
    for key in ID_SET_KEYS:  # v1.1.7: AppID lists are sets – stored 0 to infinity
        if isinstance(ours.get(key), list):
            ours[key] = sorted({int(x) for x in ours[key]})
    # v1.3.6: remembered Steam login cookies are sealed as sia1: in the file like every other
    # secret (no longer in the Windows Credential Manager); box off = strictly in RAM.
    blank_cookies = not settings.free_save_cookies
    if blank_cookies:
        if credstore.available() and credstore.load_cookies() != ("", ""):
            credstore.clear_cookies()  # an entry left by v0.6.4–v1.3.5
        ours["free_sessionid"] = ""
        ours["free_steam_login_secure"] = ""

    # Secrets as sia1:… (stable ciphertext per value, so unchanged ones merge as unchanged).
    secret_box.seal_dict(ours)

    def _never_cookies(merged: dict) -> dict:
        if blank_cookies:
            merged["free_sessionid"] = ""
            merged["free_steam_login_secure"] = ""
        secret_box.seal_dict(merged)  # also seals plain text / dpapi1: another (older) app left on disk
        return merged

    safe_store.save_json_merged(target, ours, transform=_never_cookies)


def _apply_credential_store(settings: Settings, data: dict, target: Path) -> None:
    """Up to v1.3.5 Windows kept the cookies in the Credential Manager. v1.3.6 moves them
    into ``config.json`` (sealed as ``sia1:``, only with the box "remember" on) and
    removes the old entry once the file holds them."""
    if not credstore.available():
        return
    sid, sec = credstore.load_cookies()
    if not sid and not sec:
        return
    if not settings.free_save_cookies:
        credstore.clear_cookies()
        return
    if not (settings.free_sessionid or settings.free_steam_login_secure):
        settings.free_sessionid, settings.free_steam_login_secure = sid, sec
    if not secret_box.available():
        return  # keep the old entry until the cookies can be sealed
    try:
        save_settings(settings, target)
    except (OSError, safe_store.StoreError) as exc:
        from .debug_log import dlog_warn
        dlog_warn("config", f"Could not move the Steam login into {target.name}: {exc.__class__.__name__}")
        return
    credstore.clear_cookies()


def load_done(path: Optional[Path] = None) -> set[int]:
    target = DONE_FILE if path is None else Path(path)
    raw = safe_store.read_json(target, default=[], expect=list)
    try:
        ids = {int(x) for x in raw}
    except (TypeError, ValueError):
        ids = set()
    safe_store.remember(target, sorted(ids))
    return ids


def save_done(done: set[int], path: Optional[Path] = None) -> None:
    """Merge our additions/removals into the list on disk (the other app may have added games)."""
    target = DONE_FILE if path is None else Path(path)
    merged = safe_store.save_id_set_merged(target, done)
    # Adopt the merged state (entries the other app finished or reset meanwhile).
    if set(merged) != done:
        done.intersection_update(merged)
        done.update(merged)
