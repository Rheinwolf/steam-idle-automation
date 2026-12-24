"""The setup assistant (v4.7.7): its questions, what every answer changes, and what is left to do afterwards.

The welcome screen (:mod:`qt_ui.welcome_window`) asks one question per step. In here is what the answers mean,
without any window, so all of it can be tested:

* :data:`QUESTIONS`: the possible answers of every step, the first one is the most careful one,
* :func:`read`: the answers the settings stand for now, so nobody is asked twice from zero,
* :func:`changes`: the settings an answer writes,
* :func:`left_to_do`: what needs the main window, e.g. the QR code for the phone. It is kept in the setting
  ``setup_todo`` until the main window has shown it.

Rules: a question may be skipped, then nothing of it changes. Nothing is deleted and no file is moved from here.
No secret is asked for except Steam's Web API key, and never the password of Steam.
"""
from __future__ import annotations

import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Optional

from . import config as cfg, folder_move

PHONE, AI, PICTURES, PROGRAM = "phone", "ai", "pictures", "program"
OFF = "off"
QUESTIONS: dict[str, tuple[str, ...]] = {
    PHONE: (OFF, "home", "road"),
    AI: (OFF, "read", "control"),
    PICTURES: (OFF, "mine", "store"),
    PROGRAM: (OFF, "tray", "always"),
}
RECOMMENDED = {PHONE: "home", AI: OFF, PICTURES: "mine", PROGRAM: "tray"}

# what the main window does after the assistant, in this order
MOVE_CACHE, STORE_PICTURES, PHONE_CODE, PHONE_ROAD, CONNECT_AI = "move_cache", "store_pictures", "phone", "road", "ai"
TODO = (MOVE_CACHE, STORE_PICTURES, PHONE_CODE, PHONE_ROAD, CONNECT_AI)

# Measured on 22.12.2026 for v4.1.7: about 42 KB per picture, about 288,900 pages in the whole store.
BYTES_PER_PICTURE = 42_000
STORE_BYTES = {"small": 3_300_000_000, "normal": 12_000_000_000, "large": 25_000_000_000}
STORE_HOURS = (4, 8)
SPARE_BYTES = 5_000_000_000             # so much stays free, as in ``spic_min_free_gb``


def read(settings: Any) -> dict[str, str]:
    """The answer every question has right now."""
    s = settings
    kept = s.cache_storage != "memory"
    return {
        PHONE: OFF if not s.remote_enabled else "road" if s.remote_relay else "home",
        AI: OFF if not s.ai_enabled else "control" if s.ai_control else "read",
        PICTURES: "store" if kept and s.spic_on and s.spic_scope == "store" else
                  "mine" if kept and s.qt_pic_prefetch else OFF,
        PROGRAM: "always" if s.autostart else "tray" if s.close_action == "tray" else OFF,
    }


def changes(question: str, answer: str, settings: Any) -> dict[str, Any]:
    """Settings that ``answer`` writes. An answer that is already true changes nothing, fine tuning stays."""
    if answer not in QUESTIONS[question]:
        raise ValueError(f"{question}: {answer}")
    if read(settings)[question] == answer:
        return {}
    if question == PHONE:
        out: dict[str, Any] = {"remote_enabled": answer != OFF}
        if answer == "home":
            out["remote_relay"] = False
        elif answer == "road":          # without a mailbox of its own yet, the main window sets it up first
            out.update(remote_tls=True, remote_relay=bool(settings.remote_relay_url))
        return out
    if question == AI:
        return {"ai_enabled": answer != OFF, "ai_control": answer == "control"}
    if question == PICTURES:
        if answer == OFF:
            return {"cache_storage": "memory", "qt_pic_prefetch": False, "spic_on": False}
        out = {"cache_storage": "file", "qt_pic_prefetch": True}
        if answer == "mine":
            out["spic_on"] = False
        return out                      # "store": the main window measures, asks once more and switches it on
    return {"autostart": answer == "always", "close_action": "quit" if answer == OFF else "tray"}


def left_to_do(answers: Mapping[str, str], settings: Any, move: bool = False) -> list[str]:
    """What the main window still has to show. ``settings`` as they were before the assistant."""
    before, out = read(settings), set()
    if move and caches_exist():
        out.add(MOVE_CACHE)
    if answers.get(PICTURES) == "store" and before[PICTURES] != "store":
        out.add(STORE_PICTURES)
    phone = answers.get(PHONE, before[PHONE])
    if phone != before[PHONE]:
        if phone == "road" and not settings.remote_relay_url:
            out.add(PHONE_ROAD)
        elif phone != OFF and before[PHONE] == OFF:
            out.add(PHONE_CODE)
    if answers.get(AI, OFF) != OFF and before[AI] == OFF:
        out.add(CONNECT_AI)
    return [name for name in TODO if name in out]


def clean_todo(value: Any) -> list[str]:
    """``setup_todo`` from the file: known names, each once, in their order."""
    given = value if isinstance(value, (list, tuple)) else ()
    return [name for name in TODO if name in given]


# every setting the assistant may write
KEYS = {"language", "qt_design", "qt_accent", "remote_enabled", "remote_relay", "remote_tls", "ai_enabled", "ai_control",
        "cache_storage", "qt_pic_prefetch", "spic_on", "autostart", "close_action", "cache_dir", "setup_todo",
        "setup_folder"}


# -- where to ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Place:
    """A folder somebody picked for the caches, and what speaks against it."""
    folder: str                         # "" = it cannot be used
    free: int = 0
    cloud: bool = False                 # a program uploads it all the time
    problem: str = ""                   # "" · "bad" · "write" · "room"


def caches_exist() -> bool:
    """Something lies in the cache folder already, so another folder means moving it."""
    return next(folder_move.files_of(folder_move.CACHE, Path(cfg.CACHE_DIR)), None) is not None


def look_at(chosen: Any, need: int = 0) -> Place:
    """Check a picked folder without leaving anything in it."""
    wanted = cfg.check_cache_dir(str(chosen))
    if wanted is None or not os.path.isdir(wanted):
        return Place("", problem="bad")
    folder = cfg.check_cache_dir(str(folder_move.suggest(folder_move.CACHE, wanted)))
    if folder is None:
        return Place("", problem="bad")
    if not os.access(wanted, os.W_OK):
        return Place("", problem="write")
    free = free_bytes(wanted)
    return Place(str(folder), free, folder_move.in_cloud(folder), "room" if free < need + SPARE_BYTES * (need > 0) else "")


def free_bytes(folder: Any) -> int:
    """Free room on the drive of ``folder``, which need not exist yet. 0 = unknown or no place for caches."""
    path = cfg.check_cache_dir(str(folder))
    if path is None:
        return 0
    for step in (path, *path.parents):
        try:
            return shutil.disk_usage(step).free
        except OSError:
            continue
    return 0


def need_bytes(answer: str, games: int = 0, size: str = "normal") -> int:
    """Room the pictures take, estimated from the measured average."""
    if answer == "store":
        return STORE_BYTES.get(size, STORE_BYTES["normal"])
    return max(0, games) * BYTES_PER_PICTURE if answer == "mine" else 0


# -- the end ------------------------------------------------------------------------------
def result(settings: Any, answers: Mapping[str, str], folder: Optional[str] = None) -> dict[str, Any]:
    """All changes of the assistant at once. ``folder``: ``None`` = not asked, ``""`` = the standard folder."""
    out: dict[str, Any] = {}
    for question in QUESTIONS:
        if question in answers:
            out.update(changes(question, answers[question], settings))
    move = folder is not None and folder != settings.cache_dir
    if move and not caches_exist():
        out["cache_dir"] = folder       # nothing there yet: simply begin at the new place
    todo = left_to_do(answers, settings, move)
    out["setup_todo"] = todo
    out["setup_folder"] = folder if MOVE_CACHE in todo else ""
    return out



def trusted(chosen: Any) -> dict[str, Any]:
    """What the assistant said on its way to the running program: only its own settings, only the right types."""
    out: dict[str, Any] = {}
    if not isinstance(chosen, Mapping):
        return out
    fresh = cfg.Settings()
    for key in KEYS & set(chosen):
        value = chosen[key]
        if type(value) is not type(getattr(fresh, key)):
            continue
        if key == "setup_todo":
            value = clean_todo(value)
        elif key in ("setup_folder", "cache_dir") and value and cfg.check_cache_dir(value) is None:
            continue
        out[key] = value
    return out
