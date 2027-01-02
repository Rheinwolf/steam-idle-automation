"""Switch between your own Steam accounts without ever touching a password (checklist K, v1.5.9).

Steam itself remembers every account that signed in with "Remember me". Which of them signs in
on the next start is decided by two plain switches, and only those are changed here:

* ``<Steam>/config/loginusers.vdf`` – the list of remembered accounts (``MostRecent``,
  ``AllowAutoLogin``),
* ``AutoLoginUser`` – ``HKCU\\Software\\Valve\\Steam`` on Windows, ``registry.vdf`` elsewhere.

Passwords and login tokens live in other files; this module neither reads nor copies them.

A switch runs in this order, and every step before "write" leaves Steam untouched:

1. close Steam (it rewrites its files on exit, so they may only change afterwards),
2. back up both switches,
3. write them and read them back; anything unexpected restores the backup,
4. put the lists and settings of the old account away and lay out those of the new one,
5. start Steam and look which account really signed in.

No user interface in here: the caller passes callbacks, so Tk, Qt and the command line can all use
it.

Analogy: a hotel key rack. The keys (logins) stay on their hooks; we only turn the sign that
says whose key is handed out next, and swap the suitcase in the lobby.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import beat_times, cleanup, family, plans, playlists, safe_store, slot_share, unlock_pacing
from .debug_log import dlog_info, dlog_warn

STEAMID64_BASE = 76561197960265728
STEAM_REG_PATH = r"Software\Valve\Steam"
VDF_REG_PATH = ("Registry", "HKCU", "Software", "Valve", "Steam")

# -- options (config.json) --------------------------------------------------------------
PART_LISTS = "lists"        # finished games (playtime + achievements)
PART_FREE = "free"          # Free Packages history and watcher
PART_TARGETS = "targets"    # hours, parallel games, order, price target, achievement pace
PART_LIBRARY = "library"    # exclusion list, extra AppIDs, library filters
PARTS = (PART_LISTS, PART_FREE, PART_TARGETS, PART_LIBRARY)
AFTER_NONE, AFTER_SAME, AFTER_LAST = "none", "same", "last"
AFTER_MODES = (AFTER_NONE, AFTER_SAME, AFTER_LAST)

LIMITS = {"account_shutdown_seconds": (60, 10, 600), "account_login_seconds": (120, 10, 900),
          "account_backup_keep": (10, 0, 200)}
_ON = ("account_confirm", "account_start_steam", "account_silent", "account_go_online")
_OFF = ("account_force_close", "account_allow_unsaved", "account_show_login")

# Files that belong to one account, per part.
PART_FILES = {PART_LISTS: ("done.json", "achievements_done.json", "playtime_dice.json"),
              PART_FREE: ("claimed_free.json", "free_watch.json")}
EMPTY = {"done.json": [], "achievements_done.json": [], "playtime_dice.json": {}, "claimed_free.json": {}, "free_watch.json": {}}
# Always switched: they identify the account. Sharing them would claim or look up things for the wrong one.
LOGIN_KEYS = ("api_key", "free_sessionid", "free_steam_login_secure")
PART_KEYS = {
    PART_TARGETS: ("hours_per_game", "max_parallel", "skip_above_hours", "playtime_order", "target_mode",
                   "price_source", "price_goal", "price_max_hours", "unlock_achievements",
                   "achievements_max_parallel", "achievements_max", "achievements_delay_seconds",
                   "achievements_delay_max_seconds", "achievements_natural", "achievements_order",
                   *unlock_pacing.DEFAULTS, "ach_pace_games", *(k for k in beat_times.DEFAULTS if k not in ("beat_column", "beat_cache_days")),
                   *slot_share.DEFAULTS, *playlists.KEYS, *plans.KEYS),
    PART_LIBRARY: ("excluded", "hidden_games", "extra_appids", "name_filter", "include_games", "include_free",
                   "include_apps", "include_tools", "include_demos", "include_unclear", "include_extra", "collections_auto_rules", *family.DEFAULTS),
}
LOGIN_PROFILE = "steam_login_profile"
ACCOUNTS_DIR = "accounts"
INDEX_FILE = "index.json"
JOURNAL_FILE = "pending.json"
BACKUP_DIR = "steam_backup"

# -- result codes ------------------------------------------------------------------------
OK = "ok"
UNCONFIRMED = "unconfirmed"          # switched, but Steam did not say who signed in (in time)
OTHER_SIGNED_IN = "other_signed_in"  # switched, but somebody else signed in (account chooser)
NOT_STARTED = "not_started"          # switched, Steam was not (or could not be) started
UNKNOWN_ACCOUNT = "unknown_account"
NO_SAVED_LOGIN = "no_saved_login"
STEAM_NOT_FOUND = "steam_not_found"
STILL_RUNNING = "still_running"
BACKUP_FAILED = "backup_failed"
WRITE_FAILED = "write_failed"
PROFILE_FAILED = "profile_failed"
RESTORE_FAILED = "restore_failed"    # writing failed AND the backup could not be put back
SWITCHED = (OK, UNCONFIRMED, OTHER_SIGNED_IN, NOT_STARTED)

STEPS = ("closing", "backup", "writing", "profile", "starting", "waiting")


class SwitchError(Exception):
    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code, self.detail = code, detail


def options_from(settings: Any) -> dict[str, Any]:
    """Every ``account_*`` setting, cleaned up."""
    out: dict[str, Any] = {}
    for key in _ON:
        out[key] = getattr(settings, key, True) is not False
    for key in _OFF:
        out[key] = getattr(settings, key, False) is True
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(int(float(getattr(settings, key, default))), high))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    after = getattr(settings, "account_after", AFTER_NONE)
    out["account_after"] = after if after in AFTER_MODES else AFTER_NONE
    parts = getattr(settings, "account_parts", list(PARTS))
    out["account_parts"] = [p for p in PARTS if p in parts] if isinstance(parts, (list, tuple)) else list(PARTS)
    return out


# -- text VDF, edited in place -----------------------------------------------------------
_TOKEN = re.compile(r'["{}]|//[^\n]*|[^\s"{}]+')
_IN_QUOTES = re.compile(r'["\\]')


def _tokens(text: str) -> Iterable[tuple[str, str, int, int]]:
    """``(kind, word, start, end)`` with kind ``{``, ``}`` or ``word``. One pass, also over a damaged file."""
    at = 0
    while (m := _TOKEN.search(text, at)) is not None:
        start, at, found = m.start(), m.end(), m.group()
        if found == '"':
            stop = _IN_QUOTES.search(text, at)
            while stop is not None and stop.group() == "\\":
                stop = _IN_QUOTES.search(text, stop.end() + 1)
            if stop is None:
                raise ValueError("unclosed quote")
            word, at = _unescape(text[at:stop.start()]), stop.end()
            yield "word", word, start, at
        elif found in "{}":
            yield found, found, start, at
        elif not found.startswith("//"):
            yield "word", found, start, at


@dataclass
class VdfNode:
    """A ``"key" "value"`` pair or a ``"key" { … }`` block with its place in the text."""
    key: str
    value: str = ""
    start: int = 0              # first character of the key token
    value_start: int = 0        # first character of the value token (pairs only)
    value_end: int = 0
    open_end: int = 0           # right behind "{"
    close: int = 0              # position of "}"
    children: Optional[list["VdfNode"]] = None

    def child(self, key: str) -> Optional["VdfNode"]:
        low = key.lower()
        return next((c for c in self.children or () if c.key.lower() == low), None)

    def text(self, key: str, default: str = "") -> str:
        node = self.child(key)
        return default if node is None or node.children is not None else node.value


def _unescape(raw: str) -> str:
    return re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t"}.get(m.group(1), m.group(1)), raw, flags=re.S)


def _quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_vdf(text: str) -> VdfNode:
    """Parse text VDF. Raises ``ValueError`` when braces or pairs do not match up."""
    root = VdfNode("", children=[], close=len(text))
    stack, pending = [root], None
    for kind, word, start, end in _tokens(text):
        if kind == "{":
            if pending is None:
                raise ValueError("block without a name")
            node = VdfNode(pending[0], start=pending[1], open_end=end, children=[])
            stack[-1].children.append(node)
            stack.append(node)
            pending = None
        elif kind == "}":
            if pending is not None or len(stack) == 1:
                raise ValueError("unexpected }")
            stack.pop().close = start
        elif pending is None:
            pending = (word, start)
        else:
            stack[-1].children.append(VdfNode(pending[0], word, pending[1], start, end))
            pending = None
    if pending is not None or len(stack) != 1:
        raise ValueError("file ends too early")
    return root


def _set_values(text: str, block: VdfNode, values: dict[str, str]) -> list[tuple[int, int, str]]:
    """Edits ``(start, end, new text)`` that give ``block`` these values; everything else stays as it is."""
    edits, missing = [], []
    for key, value in values.items():
        node = block.child(key)
        if node is None:
            missing.append((key, value))
        elif node.children is None and node.value != value:
            edits.append((node.value_start, node.value_end, _quote(value)))
    if missing:
        newline = "\r\n" if "\r\n" in text else "\n"
        line = text.rfind("\n", 0, block.close) + 1
        indent = text[line:block.close]
        if indent.strip():      # "}" shares its line with something else
            line, indent = block.close, ""
        added = "".join(f"{indent}\t{_quote(k)}\t\t{_quote(v)}{newline}" for k, v in missing)
        edits.append((line, line, added))
    return edits


def _apply(text: str, edits: Iterable[tuple[int, int, str]]) -> str:
    for start, end, new in sorted(edits, reverse=True):
        text = text[:start] + new + text[end:]
    return text


def _read_text(path: Path) -> str:
    # surrogateescape + newline="": bytes we do not understand are written back unchanged
    with open(path, encoding="utf-8", errors="surrogateescape", newline="") as fh:
        return fh.read()


def _write_text(path: Path, text: str) -> None:
    """Atomic, byte-exact write next to the target."""
    tmp = path.with_name(f"{path.name}.sia{os.getpid()}.tmp")
    try:
        with open(tmp, "w", encoding="utf-8", errors="surrogateescape", newline="") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


# -- the accounts Steam remembers --------------------------------------------------------
@dataclass
class Account:
    steam_id: str
    login: str = ""             # the name used to sign in – private, hidden by default
    persona: str = ""           # the name friends see
    saved: bool = False         # Steam remembers the login
    most_recent: bool = False
    timestamp: int = 0

    @property
    def account_id(self) -> int:
        return int(self.steam_id) - STEAMID64_BASE

    @property
    def name(self) -> str:
        return self.persona or self.steam_id


def valid_steam_id(value: str) -> bool:
    return bool(re.fullmatch(r"7656119\d{10}", str(value or "")))


def _users_block(text: str) -> VdfNode:
    users = parse_vdf(text).child("users")
    if users is None or users.children is None:
        raise ValueError("no users block")
    return users


def parse_accounts(text: str) -> list[Account]:
    """The accounts in ``loginusers.vdf``, the most recent one first."""
    out = []
    for node in _users_block(text).children:
        if node.children is None or not valid_steam_id(node.key):
            continue
        stamp = node.text("Timestamp")
        out.append(Account(node.key, node.text("AccountName"), node.text("PersonaName"),
                           node.text("RememberPassword") == "1", node.text("MostRecent") == "1",
                           int(stamp) if stamp.isdigit() else 0))
    return sorted(out, key=lambda a: (not a.most_recent, -a.timestamp, a.steam_id))


def loginusers_file(steam: Path) -> Path:
    return Path(steam) / "config" / "loginusers.vdf"


def read_accounts(steam: Optional[Path]) -> list[Account]:
    """Never raises: no Steam, no file or an unreadable one is an empty list."""
    if steam is None:
        return []
    try:
        return parse_accounts(_read_text(loginusers_file(steam)))
    except FileNotFoundError:
        return []
    except (OSError, ValueError) as exc:
        dlog_warn("accounts", f"loginusers.vdf could not be read: {exc}")
        return []


def select_account(text: str, steam_id: str, go_online: bool = True) -> str:
    """``loginusers.vdf`` with ``steam_id`` as the account that signs in next."""
    users = _users_block(text)
    if users.child(steam_id) is None:
        raise ValueError("account not in the list")
    edits = []
    for node in users.children:
        if node.children is None:
            continue
        if node.key == steam_id:
            values = {"MostRecent": "1", "AllowAutoLogin": "1"}
            if go_online and node.child("WantsOfflineMode") is not None:
                values["WantsOfflineMode"] = "0"
        elif node.child("MostRecent") is not None:
            values = {"MostRecent": "0"}
        else:
            continue
        edits += _set_values(text, node, values)
    return _apply(text, edits)


# -- the AutoLoginUser switch ------------------------------------------------------------
class WindowsAutoLogin:
    """``HKCU\\Software\\Valve\\Steam``: ``AutoLoginUser`` (text) and ``RememberPassword`` (number)."""

    NAMES = ("AutoLoginUser", "RememberPassword")

    def read(self) -> dict[str, Any]:
        import winreg
        out: dict[str, Any] = {}
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, STEAM_REG_PATH) as key:
            for name in self.NAMES:
                try:
                    out[name] = winreg.QueryValueEx(key, name)[0]
                except FileNotFoundError:
                    out[name] = None
        return out

    def write(self, values: dict[str, Any]) -> None:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, STEAM_REG_PATH, 0, winreg.KEY_SET_VALUE) as key:
            for name in self.NAMES:
                value = values.get(name)
                if value is None:
                    try:
                        winreg.DeleteValue(key, name)
                    except FileNotFoundError:
                        pass
                elif name == "RememberPassword":
                    winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, int(value))
                else:
                    winreg.SetValueEx(key, name, 0, winreg.REG_SZ, str(value))

    def signed_in(self) -> Optional[int]:
        """Account number of whoever is signed in now, 0 = nobody, ``None`` = cannot tell."""
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, STEAM_REG_PATH + r"\ActiveProcess") as key:
                return int(winreg.QueryValueEx(key, "ActiveUser")[0])
        except (OSError, TypeError, ValueError):
            return None


class VdfAutoLogin:
    """The same switch in ``registry.vdf`` (Linux, macOS)."""

    def __init__(self, path: Optional[Path]) -> None:
        self.path = path

    def _steam_block(self, text: str) -> VdfNode:
        node: Optional[VdfNode] = parse_vdf(text)
        for key in VDF_REG_PATH:
            node = node.child(key) if node is not None and node.children is not None else None
        if node is None or node.children is None:
            raise ValueError("no Steam section in registry.vdf")
        return node

    def read(self) -> dict[str, Any]:
        if self.path is None:
            raise OSError("registry.vdf not found")
        block = self._steam_block(_read_text(self.path))
        return {name: (block.text(name) if block.child(name) is not None else None)
                for name in WindowsAutoLogin.NAMES}

    def write(self, values: dict[str, Any]) -> None:
        if self.path is None:
            raise OSError("registry.vdf not found")
        text = _read_text(self.path)
        wanted = {k: str(v) for k, v in values.items() if k in WindowsAutoLogin.NAMES and v is not None}
        _write_text(self.path, _apply(text, _set_values(text, self._steam_block(text), wanted)))

    def signed_in(self) -> Optional[int]:
        return None     # Steam does not publish it here


def registry_vdf(steam: Path, home: Optional[Path] = None, platform: Optional[str] = None) -> Optional[Path]:
    """The ``registry.vdf`` that belongs to this Steam folder (native, Flatpak or Snap)."""
    base, plat = Path(home or Path.home()), platform or sys.platform
    if plat == "darwin":
        places = [Path(steam) / "registry.vdf"]
    else:
        text = str(steam)
        if "com.valvesoftware.Steam" in text:
            root = base / ".var" / "app" / "com.valvesoftware.Steam"
        elif "/snap/" in text:
            root = base / "snap" / "steam" / "common"
        else:
            root = base
        places = [root / ".steam" / "registry.vdf"]
    return next((p for p in places if p.is_file()), None)


# -- closing and starting Steam ----------------------------------------------------------
class SteamClient:
    """The few things the switch needs from the running Steam client."""

    def __init__(self, steam: Path) -> None:
        self.steam = Path(steam)
        self.auto_login = (WindowsAutoLogin() if sys.platform == "win32"
                           else VdfAutoLogin(registry_vdf(self.steam)))

    def running(self) -> bool:
        try:
            return cleanup.steam_is_running()
        except (OSError, subprocess.SubprocessError):
            return True     # when in doubt nothing is changed

    def _command(self) -> Optional[list[str]]:
        if sys.platform == "win32":
            exe = self.steam / "steam.exe"
            return [str(exe)] if exe.is_file() else None
        if sys.platform == "darwin":
            apps = (Path("/Applications/Steam.app"), Path.home() / "Applications" / "Steam.app")
            return ["open", "-g", "-a", "Steam", "--args"] if any(a.exists() for a in apps) else None
        return cleanup._linux_steam_command(self.steam)

    def available(self) -> bool:
        return self._command() is not None

    def _spawn(self, args: list[str]) -> None:
        extra: dict[str, Any] = {"start_new_session": True}
        if sys.platform == "win32":
            extra = {"creationflags": cleanup.DETACHED_PROCESS | cleanup.CREATE_NEW_PROCESS_GROUP}
        subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         stdin=subprocess.DEVNULL, close_fds=True, **extra)

    def close(self) -> None:
        if sys.platform == "darwin":
            subprocess.run(["osascript", "-e", 'tell application "Steam" to quit'], timeout=15,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        command = self._command()
        if command is None:
            raise OSError("Steam program not found")
        self._spawn([*command, "-shutdown"])

    def kill(self) -> None:
        if sys.platform == "win32":
            args = ["taskkill", "/F", "/IM", "steam.exe"]
        else:
            args = ["pkill", "-x", "steam_osx" if sys.platform == "darwin" else "steam"]
        subprocess.run(args, timeout=15, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       creationflags=cleanup.CREATE_NO_WINDOW if sys.platform == "win32" else 0)

    def start(self, silent: bool = True) -> None:
        command = self._command()
        if command is None:
            raise OSError("Steam program not found")
        self._spawn(command + (["-silent"] if silent else []))


# -- backup of the two switches ----------------------------------------------------------
def save_backup(folder: Path, loginusers: Path, auto_login, keep: int = 10,
                now: Optional[float] = None) -> Path:
    """Copy both switches into ``<folder>/<date>``. Contains no password and no login token."""
    stamp = time.strftime("%Y-%m-%d_%H-%M-%S", time.localtime(now))
    target = folder / stamp
    n = 2
    while target.exists():
        target, n = folder / f"{stamp}_{n}", n + 1
    target.mkdir(parents=True)
    text = _read_text(loginusers)
    values = auto_login.read()
    _write_text(target / "loginusers.vdf", text)
    safe_store.atomic_write_json(target / "auto_login.json", values, keep_backup=False)
    if _read_text(target / "loginusers.vdf") != text:
        raise OSError("backup differs from the original")
    if keep > 0:
        named = re.compile(r"\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d(_\d+)?")
        old = sorted(p for p in folder.iterdir() if p.is_dir() and named.fullmatch(p.name) and p != target)
        for entry in old[:max(0, len(old) + 1 - keep)]:
            for name in ("loginusers.vdf", "auto_login.json"):
                (entry / name).unlink(missing_ok=True)
            try:
                entry.rmdir()       # stays when somebody put a file of their own into it
            except OSError:
                pass
    return target


def restore_backup(backup: Path, loginusers: Path, auto_login) -> None:
    _write_text(loginusers, _read_text(backup / "loginusers.vdf"))
    auto_login.write(json.loads((backup / "auto_login.json").read_text(encoding="utf-8")))


# -- lists and settings per account ------------------------------------------------------
def inside(base: Path, *names: str) -> Path:
    """``base/names`` as an absolute path that provably stays inside ``base``."""
    top = os.path.abspath(str(base))
    full = os.path.abspath(os.path.join(top, *names))
    if not full.startswith(top.rstrip(os.sep) + os.sep):
        raise ValueError("path outside its folder")
    return Path(full)


class ProfileStore:
    """``<data folder>/accounts``: one folder per account plus ``index.json`` (whose lists are laid out now).

    The active account keeps using the normal files (``done.json`` …), so everything else in both
    apps works as before. A switch puts them into the old account's folder and lays out the new ones.
    ``pending.json`` makes that survive a crash: :meth:`recover` finishes a half-done switch.
    """

    def __init__(self, data_dir: Path) -> None:
        self.data = Path(data_dir)
        self.root = self.data / ACCOUNTS_DIR

    def folder(self, steam_id: str) -> Path:
        if not valid_steam_id(steam_id):
            raise ValueError("not a SteamID64")
        return inside(self.root, steam_id)

    def file(self, steam_id: str, name: str) -> Path:
        self.folder(steam_id)
        return inside(self.root, steam_id, name)

    def busy(self) -> bool:
        """A switch is under way (or was interrupted by a crash)."""
        return os.path.isfile(inside(self.root, JOURNAL_FILE))

    def _drop_journal(self) -> None:
        inside(self.root, JOURNAL_FILE).unlink(missing_ok=True)

    def _make_folder(self, steam_id: str) -> None:
        self.folder(steam_id)
        os.makedirs(inside(self.root, steam_id), exist_ok=True)

    def active(self) -> str:
        data = safe_store.read_json(inside(self.root, INDEX_FILE), default={}, expect=dict)
        value = str(data.get("active", ""))
        return value if valid_steam_id(value) else ""

    def owner(self, steam_id: str, accounts: Iterable[Account]) -> str:
        """Whose lists are loaded: the noted account, else the SteamID in the settings, else Steam's."""
        steam_id = steam_id.strip()
        known = self.active() or (steam_id if valid_steam_id(steam_id) else "")
        return known or next((a.steam_id for a in accounts if a.most_recent), "")

    def set_active(self, steam_id: str) -> None:
        self.folder(steam_id)
        safe_store.atomic_write_json(inside(self.root, INDEX_FILE), {"active": steam_id}, keep_backup=False)

    def known(self, steam_id: str) -> bool:
        return valid_steam_id(steam_id) and self.file(steam_id, "settings.json").is_file()

    def last_modes(self, steam_id: str) -> list[str]:
        if not self.known(steam_id):
            return []
        data = safe_store.read_json(self.file(steam_id, "settings.json"), default={}, expect=dict)
        modes = data.get("modes")
        return [str(m) for m in modes] if isinstance(modes, list) else []

    # -- switching
    @staticmethod
    def _files(parts: Iterable[str]) -> list[str]:
        return [name for part in PARTS if part in parts for name in PART_FILES.get(part, ())]

    @staticmethod
    def _keys(parts: Iterable[str]) -> list[str]:
        return [*LOGIN_KEYS, *(key for part in PARTS if part in parts for key in PART_KEYS.get(part, ()))]

    def swap(self, old: str, new: str, parts: Iterable[str] = PARTS, modes: Iterable[str] = ()) -> None:
        """Put ``old`` away and lay out ``new``. The caller has saved its settings before and loads
        them again afterwards. ``old`` empty = nobody known yet: the lists now belong to ``new``."""
        if old == new or not old:
            self.folder(new)
            self._set_steam_id(new)
            self.set_active(new)
            return
        parts = [p for p in PARTS if p in set(parts)]
        self.folder(new)
        journal = {"old": old, "new": new, "parts": parts, "stored": False}
        os.makedirs(inside(self.data, ACCOUNTS_DIR), exist_ok=True)
        safe_store.atomic_write_json(inside(self.root, JOURNAL_FILE), journal, keep_backup=False)
        try:
            self._store(old, parts, list(modes))
        except (OSError, ValueError):
            self._drop_journal()      # nothing in use was changed yet
            raise
        journal["stored"] = True
        safe_store.atomic_write_json(inside(self.root, JOURNAL_FILE), journal, keep_backup=False)
        try:
            self._finish(journal)
        except (OSError, ValueError):
            # Lay the old account out again from the copies just made. Should that fail as
            # well, the note stays and :meth:`recover` does it on the next start.
            journal["old"], journal["new"] = new, old
            safe_store.atomic_write_json(inside(self.root, JOURNAL_FILE), journal, keep_backup=False)
            self._finish(journal)
            raise

    def _set_steam_id(self, steam_id: str) -> None:
        path = inside(self.data, "config.json")
        with safe_store.FileLock(path):
            config = self._config()
            if config.get("steam_id") != steam_id:
                config["steam_id"] = steam_id
                safe_store.atomic_write_json(path, config)

    def recover(self) -> bool:
        """Finish a switch that a crash interrupted. ``True`` when something was done."""
        if not self.busy():
            return False
        journal = safe_store.read_json(inside(self.root, JOURNAL_FILE), default={}, expect=dict)
        if journal.get("stored") is not True or not valid_steam_id(str(journal.get("new", ""))):
            self._drop_journal()
            return False
        self._finish(journal)
        return True

    def _config(self) -> dict:
        return safe_store.read_json(inside(self.data, "config.json"), default={}, expect=dict)

    def _store(self, old: str, parts: list[str], modes: list[str]) -> None:
        self._make_folder(old)
        for name in self._files(parts):
            data = safe_store.read_json(inside(self.data, name), default=EMPTY[name], expect=type(EMPTY[name]))
            safe_store.atomic_write_json(self.file(old, name), data)
        config = self._config()
        safe_store.atomic_write_json(self.file(old, "settings.json"), {
            "modes": modes, "settings": {k: config[k] for k in self._keys(parts) if k in config}})

    def _finish(self, journal: dict) -> None:
        old, new = str(journal.get("old", "")), str(journal["new"])
        parts = [p for p in PARTS if p in (journal.get("parts") or ())]
        self._move_login_profile(old, new)
        self._make_folder(new)
        for name in self._files(parts):
            source = self.file(new, name)
            data = (safe_store.read_json(source, default=EMPTY[name], expect=type(EMPTY[name]))
                    if source.exists() else EMPTY[name])
            target = inside(self.data, name)
            with safe_store.FileLock(target):
                safe_store.atomic_write_json(target, data, keep_backup=False)
                # the rolling backup still holds the other account's list
                inside(self.data, name + safe_store.BACKUP_SUFFIX).unlink(missing_ok=True)
        saved = safe_store.read_json(self.file(new, "settings.json"), default={}, expect=dict)
        values = saved.get("settings") if isinstance(saved.get("settings"), dict) else {}
        config_file = inside(self.data, "config.json")
        with safe_store.FileLock(config_file):
            config = self._config()
            for key in LOGIN_KEYS:
                config[key] = values.get(key, "")       # never inherit somebody else's login
            for key in self._keys(parts):
                if key in values:
                    config[key] = values[key]           # a new account starts with the current values
            if PART_TARGETS in parts and "hours_per_game" in values and "plan_active" not in values:
                for key in plans.KEYS:          # put away before v3.1.7: its own old settings become its plan
                    config.pop(key, None)
            config["steam_id"] = new
            safe_store.atomic_write_json(config_file, config)
        self.set_active(new)
        self._drop_journal()

    def _move_login_profile(self, old: str, new: str) -> None:
        """The Mini-Browser's own Steam login belongs to one account as well."""
        current, stored = inside(self.data, LOGIN_PROFILE), self.file(new, LOGIN_PROFILE)
        marker = inside(self.root, "login_profile.json")
        note = safe_store.read_json(marker, default={}, expect=dict)
        if note.get("owner") == new:
            return      # already moved before a crash
        if note.get("away_for") != new:
            if current.exists():
                self._make_folder(old)
                away = self.file(old, LOGIN_PROFILE)
                n = 2
                while away.exists():        # never overwrite, never delete
                    away, n = self.file(old, f"{LOGIN_PROFILE}_{n}"), n + 1
                _rename(current, away)
            safe_store.atomic_write_json(marker, {"away_for": new}, keep_backup=False)
        if stored.exists() and not current.exists():
            _rename(stored, current)
        safe_store.atomic_write_json(marker, {"owner": new}, keep_backup=False)


def _rename(source: Path, target: Path, tries: int = 10) -> None:
    """A browser that just closed may hold its files for a moment."""
    for attempt in range(tries):
        try:
            os.rename(source, target)
            return
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(0.3)


# -- the switch --------------------------------------------------------------------------
@dataclass
class Outcome:
    code: str
    account: Optional[Account] = None
    detail: str = ""
    signed_in: int = 0
    backup: Optional[Path] = None
    steps: list[str] = field(default_factory=list)

    @property
    def switched(self) -> bool:
        return self.code in SWITCHED


class Switcher:
    def __init__(self, steam: Path, data_dir: Path, options: dict[str, Any], client: Optional[SteamClient] = None,
                 clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep) -> None:
        self.steam, self.options = Path(steam), options
        self.store = ProfileStore(data_dir)
        self.client = client or SteamClient(self.steam)
        self.clock, self.sleep = clock, sleep

    def _wait(self, done: Callable[[], bool], seconds: float) -> bool:
        end = self.clock() + seconds
        while not done():
            if self.clock() >= end:
                return False
            self.sleep(0.5)
        return True

    def switch(self, steam_id: str, old: str = "", modes: Iterable[str] = (),
               on_step: Callable[[str], None] = lambda step: None) -> Outcome:
        """Blocking (run it on a worker thread). Idle workers must be stopped before."""
        out = Outcome(UNKNOWN_ACCOUNT)

        def step(name: str) -> None:
            out.steps.append(name)
            on_step(name)

        try:
            self._run(out, steam_id, old, list(modes), step)
        except SwitchError as exc:
            out.code, out.detail = exc.code, exc.detail
        dlog_info("accounts", f"switch: {out.code}" + (f" ({out.detail})" if out.detail else ""))
        return out

    def _run(self, out: Outcome, steam_id: str, old: str, modes: list[str], step: Callable[[str], None]) -> None:
        o, client = self.options, self.client
        users = loginusers_file(self.steam)
        self._pick(out, steam_id)
        if not client.available():
            raise SwitchError(STEAM_NOT_FOUND)
        was_running = client.running()
        if was_running:
            step("closing")
            self._close()
        try:
            self._pick(out, steam_id)       # Steam rewrote the file while closing
            step("backup")
            try:
                out.backup = save_backup(self.store.root / BACKUP_DIR, users, client.auto_login,
                                         o["account_backup_keep"])
            except (OSError, ValueError) as exc:
                raise SwitchError(BACKUP_FAILED, str(exc)) from exc
            step("writing")
            self._write(out, users)
            step("profile")
            try:
                self.store.swap(old, steam_id, o["account_parts"], modes)
            except (OSError, ValueError) as exc:
                self._undo(out, users)
                raise SwitchError(PROFILE_FAILED, str(exc)) from exc
        except SwitchError:
            if was_running:                 # back to how it was
                self._start_quietly()
            raise
        if not o["account_start_steam"]:
            out.code = NOT_STARTED
            return
        step("starting")
        started = time.time()
        try:
            client.start(o["account_silent"])
        except (OSError, subprocess.SubprocessError) as exc:
            out.code, out.detail = NOT_STARTED, str(exc)
            return
        step("waiting")
        self._confirm(out, started)

    def _pick(self, out: Outcome, steam_id: str) -> None:
        account = next((a for a in read_accounts(self.steam) if a.steam_id == steam_id), None)
        if account is None:
            raise SwitchError(UNKNOWN_ACCOUNT)
        if not account.login or not (account.saved or self.options["account_allow_unsaved"]):
            raise SwitchError(NO_SAVED_LOGIN)
        out.account = account

    def _close(self) -> None:
        client = self.client
        try:
            client.close()
            closed = self._wait(lambda: not client.running(), self.options["account_shutdown_seconds"])
            if not closed and self.options["account_force_close"]:
                dlog_warn("accounts", "Steam did not close in time and is ended (option)")
                client.kill()
                closed = self._wait(lambda: not client.running(), 15)
        except (OSError, subprocess.SubprocessError) as exc:
            raise SwitchError(STILL_RUNNING, str(exc)) from exc
        if not closed:
            raise SwitchError(STILL_RUNNING)
        self.sleep(1.0)     # let Steam's helpers finish writing

    def _write(self, out: Outcome, users: Path) -> None:
        account, auto = out.account, self.client.auto_login
        try:
            _write_text(users, select_account(_read_text(users), account.steam_id, self.options["account_go_online"]))
            auto.write({"AutoLoginUser": account.login, "RememberPassword": 1})
            now = next((a for a in parse_accounts(_read_text(users)) if a.most_recent), None)
            if now is None or now.steam_id != account.steam_id or auto.read().get("AutoLoginUser") != account.login:
                raise OSError("the change did not stick")
        except (OSError, ValueError) as exc:
            self._undo(out, users)
            raise SwitchError(WRITE_FAILED, str(exc)) from exc

    def _undo(self, out: Outcome, users: Path) -> None:
        try:
            restore_backup(out.backup, users, self.client.auto_login)
        except (OSError, ValueError) as exc:
            raise SwitchError(RESTORE_FAILED, f"{exc} – {out.backup}") from exc

    def _start_quietly(self) -> None:
        try:
            if not self.client.running():
                self.client.start(self.options["account_silent"])
        except (OSError, subprocess.SubprocessError) as exc:
            dlog_warn("accounts", f"Steam could not be started again: {exc}")

    def _confirm(self, out: Outcome, started: float) -> None:
        """Who really signed in? Somebody else can win through Steam's account chooser."""

        def read() -> int:
            number = self.client.auto_login.signed_in()
            if number is None:      # not Windows: Steam notes the time of the sign-in in its list
                recent = next((a for a in read_accounts(self.steam) if a.most_recent), None)
                number = recent.account_id if recent is not None and recent.timestamp >= int(started) else 0
            return number

        wanted = out.account.account_id
        self._wait(lambda: read() == wanted, self.options["account_login_seconds"])
        out.signed_in = read()
        out.code = OK if out.signed_in == wanted else OTHER_SIGNED_IN if out.signed_in else UNCONFIRMED
