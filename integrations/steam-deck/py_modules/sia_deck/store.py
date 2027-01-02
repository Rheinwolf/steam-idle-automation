"""Settings and paired PCs of the plugin: one readable JSON file that only the Deck's user can open."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

FILE_NAME = "settings.json"
LANGUAGES = ("auto", "en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko",
             "ar", "hi", "id", "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga", "bar", "nds", "gsw")
# name: (default, allowed) – a tuple of values, a (min, max) range of numbers or bool
PREFS: dict[str, tuple[Any, Any]] = {
    "language": ("auto", LANGUAGES),
    # panel
    "refresh_seconds": (3, range(1, 61)),
    "show_playtime": (True, bool),
    "show_achievements": (True, bool),
    "show_free": (True, bool),
    "show_games": (True, bool),
    "show_controls": (True, bool),
    "show_eta": (True, bool),
    "games_max": (5, range(1, 33)),
    "games_sort": ("progress", ("progress", "name", "hours")),
    "confirm_stop": (True, bool),
    "icon_badge": ("dot", ("off", "dot", "count")),
    # in the background
    "background": (True, bool),
    "background_seconds": (30, range(10, 901)),
    "notify_in_game": (True, bool),
    "notify_sound": (False, bool),
    "notify_seconds": (5, range(2, 31)),
    "notify_group_from": (3, range(2, 21)),
    "offline_minutes": (30, range(5, 241)),
    "notify_finished": (True, bool),
    "notify_game_finished": (True, bool),
    "notify_free_claimed": (True, bool),
    "notify_standby": (False, bool),
    "notify_started": (False, bool),
    "notify_stopped": (True, bool),
    "notify_paused": (False, bool),
    "notify_notice": (True, bool),
    "notify_offline": (False, bool),
}
PC_FIELDS = {"id": str, "name": str, "host": str, "port": int, "tls": bool, "fp": str, "secret": str, "code": str,
             "app": str, "offset": int}


def clean_pref(name: str, value: Any) -> Any:
    """The value if it is allowed, else the default."""
    default, allowed = PREFS[name]
    if allowed is bool:
        return value if isinstance(value, bool) else default
    if isinstance(allowed, range):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return default
        return min(max(int(value), allowed.start), allowed.stop - 1)
    return value if value in allowed else default


def clean_pc(raw: Any) -> dict | None:
    if not isinstance(raw, dict):
        return None
    pc = {k: raw[k] if isinstance(raw.get(k), t) and (t is bool or not isinstance(raw[k], bool)) else t()
          for k, t in PC_FIELDS.items()}
    ok = pc["id"] and pc["host"] and 0 < pc["port"] < 65536 and (pc["fp"] or not pc["tls"])
    return pc if ok else None


class Store:
    def __init__(self, folder: str | Path) -> None:
        self.file = Path(folder) / FILE_NAME
        self.prefs = {name: default for name, (default, _allowed) in PREFS.items()}
        self.pcs: list[dict] = []
        self.current = ""

    def load(self) -> None:
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return
        except (OSError, ValueError):
            self._keep_broken()
            return
        if not isinstance(data, dict):
            self._keep_broken()
            return
        prefs = data.get("prefs")
        self.set_prefs(prefs if isinstance(prefs, dict) else {})
        pcs = data.get("pcs")
        self.pcs = [pc for pc in map(clean_pc, pcs if isinstance(pcs, list) else []) if pc]
        self.select(data.get("current"))

    def _keep_broken(self) -> None:
        try:
            os.replace(self.file, self.file.with_suffix(".broken.json"))
        except OSError:
            pass

    def set_prefs(self, changes: dict) -> None:
        self.prefs.update({k: clean_pref(k, v) for k, v in changes.items() if k in PREFS})

    def select(self, pc_id: Any) -> None:
        ids = [pc["id"] for pc in self.pcs]
        self.current = pc_id if pc_id in ids else (ids[0] if ids else "")

    def find(self, pc_id: str) -> dict | None:
        return next((pc for pc in self.pcs if pc["id"] == pc_id), None)

    def save(self) -> None:
        """Whole new file first, then swapped in: a dead battery never leaves half a file."""
        self.file.parent.mkdir(parents=True, exist_ok=True)
        new = self.file.with_suffix(".new")
        text = json.dumps({"current": self.current, "pcs": self.pcs, "prefs": self.prefs}, ensure_ascii=False, indent=2,
                          sort_keys=True)
        new.unlink(missing_ok=True)
        with open(os.open(new, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as out:
            out.write(text + "\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(new, self.file)
