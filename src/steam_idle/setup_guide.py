"""The setup assistant (v2.9.1) without its window: what an answer changes and what is left to do afterwards.

:mod:`qt_ui.guide_dialog` asks one question per step. In here is what the answers mean, so all of it can be tested:

* :data:`QUESTIONS`: the possible answers, the first one is the most careful one,
* :func:`read`: the answers the settings stand for now,
* :func:`changes`: the settings an answer writes,
* :data:`TODO`: what has to wait until the assistant is closed. It is kept in the setting ``setup_todo``.

Every answer counts at once, as in the settings. Nothing is deleted and no file is moved from here, and the only
secret that is asked for is Steam's Web API key, never the password of Steam.
"""
from __future__ import annotations

import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import config as cfg, folder_move

EDITION = 1                             # higher = everybody sees the assistant once more
FIRST, ALWAYS, NEVER = SHOWS = ("first", "always", "never")
RISK_EDITION = 1                        # v4.1.9: higher = everybody has to confirm the notice about Steam's rules once more
RULES_PAGE = "https://store.steampowered.com/subscriber_agreement/"
OFF_SWITCH = "SIA_NO_GUIDE"             # environment variable of the build checks: no assistant and no notice at the start

AI, PICTURES, PROGRAM = "ai", "pictures", "program"
OFF = "off"
QUESTIONS: dict[str, tuple[str, ...]] = {
    AI: (OFF, "read", "control"),
    PICTURES: (OFF, "mine", "store"),
    PROGRAM: ("ask", OFF, "tray", "always"),
}
RECOMMENDED = {AI: OFF, PICTURES: "mine", PROGRAM: "tray"}

MOVE_CACHE, STORE_PICTURES = TODO = ("move_cache", "store_pictures")

# Measured on 22.12.2026 for v1.7.4: about 42 KB per picture, about 288,900 pages in the whole store.
STORE_BYTES = {"small": 3_300_000_000, "normal": 12_000_000_000, "large": 25_000_000_000}
STORE_HOURS = (4, 8)
SPARE_BYTES = 5_000_000_000             # so much stays free, as in ``spic_min_free_gb``


def wanted(settings: Any, env: Any = None) -> bool:
    """Does the assistant open by itself at this start? (Never after an update or by the autostart: see its window.)"""
    if (os.environ if env is None else env).get(OFF_SWITCH):
        return False
    return settings.setup_show == ALWAYS or settings.setup_show == FIRST and settings.setup_seen < EDITION


def risk_wanted(settings: Any, env: Any = None) -> bool:
    """Does the notice about Steam's rules open at this start? Everybody sees it once, also who has had the program for long."""
    return not (os.environ if env is None else env).get(OFF_SWITCH) and settings.risk_seen < RISK_EDITION


def read(settings: Any) -> dict[str, str]:
    """The answer every question has right now."""
    s = settings
    return {
        AI: OFF if not s.ai_enabled else "control" if s.ai_control else "read",
        PICTURES: "store" if s.spic_on and s.spic_scope == "store" or STORE_PICTURES in clean_todo(s.setup_todo) else
                  "mine" if s.qt_pic_prefetch else OFF,
        PROGRAM: {"tray": "always" if s.autostart else "tray", "quit": OFF}.get(s.close_action, "ask"),
    }


def changes(question: str, answer: str, settings: Any) -> dict[str, Any]:
    """Settings that ``answer`` writes. An answer that is already true changes nothing, fine tuning stays."""
    if answer not in QUESTIONS[question]:
        raise ValueError(f"{question}: {answer}")
    now = read(settings)[question]
    if now == answer:
        return {}
    if question == AI:
        return {"ai_enabled": answer != OFF, "ai_control": answer == "control"}
    if question == PICTURES:
        rest = [x for x in clean_todo(settings.setup_todo) if x != STORE_PICTURES]
        if answer == "store":           # measured and asked for once more before it really starts
            return {"qt_pic_prefetch": True, "setup_todo": clean_todo([*rest, STORE_PICTURES])}
        return {"qt_pic_prefetch": answer == "mine", "spic_on": False, "setup_todo": rest}
    out: dict[str, Any] = {"close_action": {OFF: "quit", "ask": "ask"}.get(answer, "tray")}
    if answer == "always" or now == "always":
        out["autostart"] = answer == "always"
    return out


def folder_changes(folder: str, settings: Any) -> dict[str, Any]:
    """The caches shall live in ``folder`` ("" = the standard folder). They move once the assistant is closed."""
    rest = [x for x in clean_todo(settings.setup_todo) if x != MOVE_CACHE]
    if folder == settings.cache_dir:
        return {"setup_todo": rest, "setup_folder": ""}
    return {"setup_todo": clean_todo([*rest, MOVE_CACHE]), "setup_folder": folder}


def folder_now(settings: Any) -> str:
    """The folder of the caches as the assistant shows it."""
    return settings.setup_folder if MOVE_CACHE in clean_todo(settings.setup_todo) else settings.cache_dir


def clean_todo(value: Any) -> list[str]:
    """``setup_todo`` from the file: known names, each once, in their order."""
    given = value if isinstance(value, (list, tuple)) else ()
    return [name for name in TODO if name in given]


def normalize(settings: Any, data: Any) -> None:
    """After loading. ``data``: the file itself; one from before v2.9.1 belongs to somebody who knows the program."""
    s = settings
    if "setup_seen" not in data:
        s.setup_seen = EDITION
    s.setup_seen = s.setup_seen if type(s.setup_seen) is int else 0
    s.risk_seen = s.risk_seen if type(s.risk_seen) is int else 0
    s.setup_show = s.setup_show if s.setup_show in SHOWS else FIRST
    s.setup_todo = clean_todo(s.setup_todo)
    if not isinstance(s.setup_folder, str) or s.setup_folder and cfg.check_cache_dir(s.setup_folder) is None:
        s.setup_folder, s.setup_todo = "", [x for x in s.setup_todo if x != MOVE_CACHE]


# -- where to ------------------------------------------------------------------------------
@dataclass(frozen=True)
class Place:
    """A folder somebody picked for the caches, and what speaks against it."""
    folder: str                         # "" = it cannot be used
    free: int = 0
    cloud: bool = False                 # a program uploads it all the time
    problem: str = ""                   # "" · "bad" · "write" · "room"


def look_at(chosen: Any, need: int = 0) -> Place:
    """Check a picked folder without leaving anything in it."""
    wanted_dir = cfg.check_cache_dir(str(chosen))
    if wanted_dir is None or not os.path.isdir(wanted_dir):
        return Place("", problem="bad")
    folder = cfg.check_cache_dir(str(folder_move.suggest(folder_move.CACHE, wanted_dir)))
    if folder is None:
        return Place("", problem="bad")
    if not os.access(wanted_dir, os.W_OK):
        return Place("", problem="write")
    free = free_bytes(wanted_dir)
    return Place(str(folder), free, folder_move.in_cloud(folder), "room" if free < need + SPARE_BYTES * (need > 0) else "")


def free_bytes(folder: Any) -> int:
    """Free room on the drive of ``folder``, which need not exist yet. 0 = unknown."""
    path = Path(folder)
    for step in (path, *path.parents):
        try:
            return shutil.disk_usage(step).free
        except OSError:
            continue
    return 0


def need_bytes(answer: str, size: str = "normal") -> int:
    """Room the pictures take, estimated from the measured average. 0 = not worth mentioning."""
    return STORE_BYTES.get(size, STORE_BYTES["normal"]) if answer == "store" else 0
