"""Settings (config.json) and progress (done.json) stored in the app or user data folder."""

from __future__ import annotations

import json
import os
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Optional

APP_NAME = "Steam Idle Automation"
ROOT = Path(__file__).resolve().parent.parent.parent


def is_frozen() -> bool:
    """True when running inside a packaged executable (e.g. PyInstaller)."""
    return bool(getattr(sys, "frozen", False))


def app_dir() -> Path:
    """Folder containing the executable (frozen) or the repository root (source)."""
    if is_frozen():
        return Path(sys.executable).resolve().parent
    return ROOT


def _is_writable(folder: Path) -> bool:
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / f".write_test_{os.getpid()}"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return True
    except OSError:
        return False


def resolve_data_dir(frozen: Optional[bool] = None, executable_dir: Optional[Path] = None,
                     appdata: Optional[str] = None, home: Optional[Path] = None,
                     platform: Optional[str] = None) -> Path:
    """Choose where user data (config, progress, logs) is stored.

    * Source run: project root (next to ``start.bat``).
    * Portable EXE (default when frozen and writable, or with ``portable.flag``):
      next to the executable.
    * Installed EXE (marked by ``installed.flag`` or in a read-only folder like
      ``Program Files``): ``%APPDATA%\\Steam Idle Automation`` on Windows.
    """
    frozen = is_frozen() if frozen is None else frozen
    if not frozen:
        return ROOT
    exe_dir = app_dir() if executable_dir is None else Path(executable_dir)
    if (exe_dir / "portable.flag").is_file():
        return exe_dir
    if not (exe_dir / "installed.flag").is_file() and _is_writable(exe_dir):
        return exe_dir
    plat = sys.platform if platform is None else platform
    home_dir = Path.home() if home is None else Path(home)
    if plat == "win32":
        base = Path(appdata) if appdata else Path(os.environ.get("APPDATA") or (home_dir / "AppData" / "Roaming"))
        return base / APP_NAME
    return home_dir / ".config" / "steam-idle-automation"


DATA_DIR = resolve_data_dir()
CONFIG_FILE = DATA_DIR / "config.json"
DONE_FILE = DATA_DIR / "done.json"
ACHIEVEMENTS_DONE_FILE = DATA_DIR / "achievements_done.json"
LOG_FILE = DATA_DIR / "steam_idle.log"

STEAM_PARALLEL_LIMIT = 32  # Steam refuses more games at the same time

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


@dataclass
class Settings:
    api_key: str = ""
    steam_id: str = ""
    hours_per_game: float = 12.0
    max_parallel: int = 30
    skip_above_hours: float = 100.0  # 0 = never skip because of playtime
    excluded: list[int] = field(default_factory=lambda: sorted(DEFAULT_EXCLUDED))
    unlock_achievements: bool = False
    language: str = ""  # "" = automatic
    test_appid: int = 480
    # What counts as "library" (all on by default = really everything)
    include_games: bool = True
    include_free: bool = True       # free licenses (free-to-play, free weekends kept, …)
    include_apps: bool = True       # installed apps, tools and software found in the Steam folder
    include_extra: bool = True      # AppIDs typed in by hand
    extra_appids: list[int] = field(default_factory=list)
    name_filter: str = ""           # only titles whose name contains this text
    steam_path: str = ""            # "" = find the Steam folder automatically

    def validate(self) -> list[str]:
        """Return a list of problems (empty if everything is fine)."""
        problems = []
        if len(self.api_key.strip()) != 32:
            problems.append("api_key")
        if not (self.steam_id.strip().isdigit() and len(self.steam_id.strip()) == 17):
            problems.append("steam_id")
        if self.hours_per_game <= 0:
            problems.append("hours_per_game")
        if not 1 <= self.max_parallel <= STEAM_PARALLEL_LIMIT:
            problems.append("max_parallel")
        if self.skip_above_hours < 0:
            problems.append("skip_above_hours")
        return problems


def parse_excluded(text: str) -> list[int]:
    """Read AppIDs from free text: numbers separated by commas, spaces or lines."""
    ids = []
    for token in text.replace(";", ",").replace("\n", ",").replace(" ", ",").split(","):
        token = token.strip()
        if token.isdigit() and int(token) > 0 and int(token) not in ids:
            ids.append(int(token))
    return ids


def _write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def load_settings(path: Path = CONFIG_FILE) -> Settings:
    settings = Settings()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return settings
    for key, value in data.items():
        if hasattr(settings, key):
            setattr(settings, key, value)
    settings.max_parallel = max(1, min(int(settings.max_parallel), STEAM_PARALLEL_LIMIT))
    settings.excluded = [int(x) for x in settings.excluded]
    settings.extra_appids = [int(x) for x in settings.extra_appids]
    return settings


def save_settings(settings: Settings, path: Path = CONFIG_FILE) -> None:
    _write_json(path, asdict(settings))


def load_done(path: Path = DONE_FILE) -> set[int]:
    try:
        return {int(x) for x in json.loads(path.read_text(encoding="utf-8"))}
    except (OSError, ValueError, TypeError):
        return set()


def save_done(done: set[int], path: Path = DONE_FILE) -> None:
    _write_json(path, sorted(done))
