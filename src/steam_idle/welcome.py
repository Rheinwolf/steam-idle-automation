"""Welcome screen before the main window (v4.7.9): when it opens, its options, its pictures.

It is a small program of its own (``--welcome``, drawn by :mod:`qt_ui.welcome_window`), and what is chosen
there (language, window, design, account) is
already in ``config.json`` when the main window is built:

* the starting program calls :func:`show_first` and waits for the button,
* the welcome screen says ``go`` and stays on the screen while the main window loads,
* the main window calls :func:`window_ready`, which closes the welcome screen.

Every way it can fail (no PySide6, a crash, an old computer) simply opens the main window.
No Qt in here, so all of it can be tested anywhere.
"""
from __future__ import annotations

import json
import os
import random
import subprocess
import sys
import threading
from itertools import islice
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import account_switch, autostart, config as cfg, pictures, safe_store, store_pictures
from .debug_log import dlog_info, dlog_warn
from .library import find_steam_folder, read_local_playtimes

FLAG, REPLAY, AGAIN = "--welcome", "--replay", "--again"
ENV_OFF = "SIA_NO_WELCOME"              # for tests and scripts that start the program
GO, STOP = "go", "stop"                 # what the welcome screen says to the program that opened it
EDITION = 1                             # raise it when "only once" should show the screen once more

SHOWS = ("first", "always", "never")
PICKS = ("played", "random")
DEFAULTS: dict[str, Any] = {
    "welcome_show": "first",
    "welcome_seen": 0,                  # EDITION that was finished, written by the screen itself
    "welcome_animation": True,
    "welcome_intro": True,              # the monitor starts and the camera backs out of it
    "welcome_tour": True,               # the introduction: four scenes in the room
    "welcome_camera": True,             # the mouse looks around in the room
    "welcome_pick": "played",
    "welcome_pictures": 15,
    "welcome_speed": 100,
    "welcome_fps": 60,
    "welcome_auto_seconds": 0,          # 0 = wait for the button
    "welcome_skip_games": [],
}
LIMITS = {"welcome_pictures": (0, 60), "welcome_speed": (25, 300),
          "welcome_fps": (15, 120), "welcome_auto_seconds": (0, 300),
          "welcome_seen": (0, 1_000_000)}
CHOICES = {"welcome_show": SHOWS, "welcome_pick": PICKS}


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if key in CHOICES:
            value = value if value in CHOICES[key] else default
        elif isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        elif isinstance(default, list):
            value = [int(x) for x in value if str(x).isdigit()] if isinstance(value, (list, tuple)) else []
        else:
            try:
                low, high = LIMITS[key]
                value = max(low, min(high, type(default)(float(value))))
            except (TypeError, ValueError, OverflowError):
                value = default
        out[key] = value
    return out


# -- does it open? -----------------------------------------------------------------------
def wanted(argv: Iterable[str], opts: Mapping[str, Any]) -> bool:
    """Only when a person starts the program: never at sign-in, after an update or in a test."""
    argv = list(argv)
    if os.environ.get(ENV_OFF) or autostart.FLAG in argv or "--after-update" in argv or "--qt-smoke-test" in argv:
        return False
    show = opts["welcome_show"]
    return show == "always" or show == "first" and opts["welcome_seen"] < EDITION


def _has(folder: Path, name: str) -> bool:
    try:
        return os.path.isfile(safe_store.inside(folder, name))
    except OSError:
        return False


def _old_data_waits() -> bool:
    """Settings of an older place are taken over by the main window first."""
    return not _has(cfg.CONFIG_FILE.parent, cfg.CONFIG_FILE.name) and any(
        _has(folder, "config.json") for folder in (cfg.app_dir(), cfg.appdata_dir()))


def command(*more: str) -> list[str]:
    start = [sys.executable] if cfg.is_frozen() else [sys.executable, "-m", "steam_idle.entry"]
    return start + [FLAG, *more]


def _environment() -> dict[str, str]:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    if not cfg.is_frozen():
        env["PYTHONPATH"] = str(Path(__file__).resolve().parent.parent) + os.pathsep + env.get("PYTHONPATH", "")
    return env


_open: Optional[subprocess.Popen] = None


def show_first(argv: Iterable[str]) -> bool:
    """Show the screen if it is wanted. ``False`` = the user closed it and wants no program at all."""
    global _open
    try:
        from . import folder_move
        if folder_move.pending():       # settings are on the move: nobody else may write them now
            return True
        if _old_data_waits() or not wanted(argv, options_from(cfg.load_settings())):
            return True
        from . import window_choice
        why = window_choice.problem()
        if why:
            dlog_info("welcome", f"no welcome screen without Qt: {why}")
            return True
        process = subprocess.Popen(command(), env=_environment(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.DEVNULL)
    except Exception as exc:  # noqa: BLE001 - the welcome screen must never keep the program from starting
        dlog_warn("welcome", f"the welcome screen did not open: {exc}")
        return True
    answer = ""
    for raw in process.stdout or ():
        answer = raw.decode("utf-8", "replace").strip()
        if answer in (GO, STOP):
            break
    if answer == STOP:
        process.wait()
        return False
    if answer == GO:
        _open = process
    else:
        dlog_warn("welcome", f"the welcome screen ended by itself (code {process.wait()})")
    return True


def window_ready() -> None:
    """The main window is on the screen: the welcome screen may go."""
    global _open
    process, _open = _open, None
    if process is None:
        return
    try:
        if process.stdin:
            process.stdin.close()
    except OSError:
        pass
    threading.Thread(target=process.wait, daemon=True).start()


def replay() -> None:
    """Show the introduction again; it changes no settings."""
    process = subprocess.Popen(command(REPLAY), env=_environment(), stdin=subprocess.DEVNULL,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    threading.Thread(target=process.wait, daemon=True).start()


def again() -> dict[str, Any]:
    """The setup assistant beside the running program: waits for it and gives back what was chosen.

    ``{}`` = it was closed or changed nothing. Saving is left to the running program, the only one that may.
    """
    done = subprocess.run(command(AGAIN), env=_environment(), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, check=False)
    for raw in done.stdout.decode("utf-8", "replace").splitlines():
        if raw.startswith("{"):
            try:
                chosen = json.loads(raw)
            except ValueError:
                continue
            return chosen if isinstance(chosen, dict) else {}
    return {}


# -- pictures ----------------------------------------------------------------------------
# What the Steam client itself keeps for its library, in the order we like them.
TALL = ("library_600x900_2x.jpg", "library_600x900.jpg", "library_capsule.jpg")
WIDE = ("library_header.jpg", "header.jpg")
MIN_BYTES = 2048


def _good(path: Path) -> bool:
    try:
        return path.stat().st_size >= MIN_BYTES
    except OSError:
        return False


def steam_pictures(steam: Optional[Path], names: tuple[str, ...]) -> dict[int, Path]:
    """Pictures in Steam's own cache. Three layouts exist: ``<appid>_<name>``, ``<appid>/<name>`` and
    ``<appid>/<hash>/<name>`` (newer clients)."""
    out: dict[int, Path] = {}
    if steam is None:
        return out
    try:
        entries = list(os.scandir(Path(steam) / "appcache" / "librarycache"))
    except OSError:
        return out
    for entry in entries:
        appid, _, rest = entry.name.partition("_")
        if not appid.isdigit():
            continue
        if rest:
            if rest in names and _good(Path(entry.path)):
                out.setdefault(int(appid), Path(entry.path))
            continue
        try:
            inside = {e.name: e for e in os.scandir(entry.path)}
            found = next((Path(inside[n].path) for n in names if n in inside), None)
            if found is None:
                deeper = {e.name: e.path for d in inside.values() if d.is_dir() for e in os.scandir(d.path)}
                found = next((Path(deeper[n]) for n in names if n in deeper), None)
        except OSError:
            continue
        if found is not None and _good(found):
            out[int(appid)] = found
    return out


def stored_pictures(settings: Any, appids: Iterable[int]) -> dict[int, bytes]:
    """Wide pictures of the lists (``store_pictures.db`` since v4.5.7), at most 60 of them."""
    archive = store_pictures.Archive(store_pictures.folder_for(store_pictures.options_from(settings))
                                     / store_pictures.FILE_NAME)
    if not archive.path.is_file():
        return {}
    try:
        found = ((a, archive.read(a)) for a in appids)
        return dict(islice(((a, body) for a, body in found if body and len(body) >= MIN_BYTES), 60))
    finally:
        archive.close()


def own_pictures(cache_dir: Path) -> dict[int, Path]:
    """Wide pictures this program has loaded before v4.5.7 (``cover_cache``)."""
    out: dict[int, Path] = {}
    try:
        folder = safe_store.inside(cache_dir, pictures.FOLDER)
        for name in os.listdir(folder):
            appid, ending = os.path.splitext(name)
            if ending == ".jpg" and appid.isdigit():
                file = safe_store.inside(folder, name)
                if os.path.getsize(file) >= MIN_BYTES:
                    out[int(appid)] = Path(file)
    except OSError as exc:
        dlog_info("welcome", f"own pictures: {exc}")
    return out


def choose_pictures(settings, opts: Mapping[str, Any], rng: Optional[random.Random] = None) -> tuple[str, list[Path | bytes]]:
    """``("tall" | "wide", files or their contents)`` from the user's own library, nothing is loaded from the net."""
    if not opts["welcome_pictures"]:
        return "tall", []
    steam = find_steam_folder(settings.steam_path)
    accounts = account_switch.read_accounts(steam)
    steam_id = settings.steam_id or (accounts[0].steam_id if accounts else "")
    played = read_local_playtimes(steam, steam_id)
    cached = own_pictures(cfg.CACHE_DIR)
    wide = {**{a: f for a, f in cached.items() if not played or a in played}, **steam_pictures(steam, WIDE)}
    sets: list[tuple[str, Mapping[int, Any]]] = [("tall", steam_pictures(steam, TALL)), ("wide", wide), ("wide", cached)]
    if max(len(files) for _kind, files in sets) < 6:
        sets.append(("wide", stored_pictures(settings, sorted(played, key=lambda a: -played[a])[:400])))
    skip = set(opts["welcome_skip_games"])
    sets = [(kind, {a: f for a, f in files.items() if a not in skip}) for kind, files in sets]
    kind, files = next(((k, f) for k, f in sets if len(f) >= 6), max(sets, key=lambda s: len(s[1])))
    ids = sorted(files)
    rng = rng or random.Random()
    rng.shuffle(ids)
    if opts["welcome_pick"] == "played":
        ids.sort(key=lambda a: -played.get(a, 0))
    ids = ids[:opts["welcome_pictures"]]
    rng.shuffle(ids)
    return kind, [files[a] for a in ids]


def avatar(steam: Optional[Path], steam_id: str) -> Optional[Path]:
    if steam is None or not account_switch.valid_steam_id(steam_id):
        return None
    file = Path(steam) / "config" / "avatarcache" / f"{steam_id}.png"
    return file if _good(file) else None


def system_wants_calm() -> bool:
    """Windows: "Animation effects" is switched off in the accessibility settings."""
    if sys.platform != "win32":
        return False
    import ctypes
    value = ctypes.c_int(1)
    try:
        ctypes.windll.user32.SystemParametersInfoW(0x1042, 0, ctypes.byref(value), 0)   # SPI_GETCLIENTAREAANIMATION
    except (AttributeError, OSError):
        return False
    return not value.value
