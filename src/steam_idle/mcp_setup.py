"""AI assistants: ready-made connection settings for the common AI apps.

The settings page shows these texts with a *Copy* button, and *Connect Claude
Desktop* writes the entry into Claude Desktop's own config file (with a backup).
Two ways to connect, both the open MCP standard:

* **stdio** – the AI app starts ``SteamIdleAutomation.exe --mcp`` (the
  ``mcp_stdio`` bridge). No key in the AI app's settings: the bridge reads it
  from this program's data folder. Used for Claude Desktop, Claude Code, Cursor,
  VS Code, Windsurf, LM Studio, Gemini CLI and Codex.
* **HTTP** – ``http://127.0.0.1:<port>/mcp`` with ``Authorization: Bearer <key>``
  for apps that only take a URL. Only apps on this PC can reach it.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import Optional

from . import key_vault

SERVER_KEY = "steam-idle"
CLIENTS = ("claude_desktop", "claude_code", "cursor", "vscode", "windsurf", "lm_studio", "gemini_cli", "codex",
           "http")
CLIENT_NAMES = {
    "claude_desktop": "Claude Desktop", "claude_code": "Claude Code (CLI)", "cursor": "Cursor",
    "vscode": "VS Code (Copilot)", "windsurf": "Windsurf", "lm_studio": "LM Studio", "gemini_cli": "Gemini CLI",
    "codex": "OpenAI Codex CLI", "http": "Other apps (HTTP URL)",
}
# Where the snippet goes, shown under it (file names are the same in every language).
CLIENT_PLACES = {
    "claude_desktop": "%LOCALAPPDATA%\\Claude-Data\\claude_…\\claude_desktop_config.json  "
                      "(older versions: %APPDATA%\\Claude\\claude_desktop_config.json)",
    "claude_code": "Terminal / PowerShell",
    "cursor": "%USERPROFILE%\\.cursor\\mcp.json",
    "vscode": ".vscode\\mcp.json  (or: MCP: Add Server…)",
    "windsurf": "MCP → Open MCP config file  (%APPDATA%\\devin\\mcp_config.json)",
    "lm_studio": "LM Studio → Program → Install → Edit mcp.json",
    "gemini_cli": "%USERPROFILE%\\.gemini\\settings.json",
    "codex": "%USERPROFILE%\\.codex\\config.toml",
    "http": "URL + header",
}


def stdio_command(frozen: Optional[bool] = None, executable: Optional[str] = None,
                  src_dir: Optional[Path] = None) -> tuple[str, list[str], dict]:
    """(command, args, env) that starts the stdio bridge on this PC."""
    is_frozen = bool(getattr(sys, "frozen", False)) if frozen is None else frozen
    exe = executable or sys.executable
    if is_frozen:
        return exe, ["--mcp"], {}
    # From source: python.exe, not pythonw.exe (that one has no stdin/stdout).
    p = Path(exe)
    if p.name.lower() == "pythonw.exe" and (p.parent / "python.exe").is_file():
        exe = str(p.parent / "python.exe")
    src = src_dir or Path(__file__).resolve().parent.parent
    return exe, ["-m", "steam_idle.mcp_stdio"], {"PYTHONPATH": str(src)}


def _server_entry(command: str, args: list[str], env: dict) -> dict:
    entry: dict = {"command": command, "args": list(args)}
    if env:
        entry["env"] = dict(env)
    return entry


def _quote(s: str) -> str:
    return f'"{s}"' if (" " in s or "\\" in s) else s


def _toml_str(s: str) -> str:
    return "'" + s + "'" if "'" not in s else json.dumps(s)


def snippet(client: str, command: str, args: list[str], env: dict, url: str, key: str) -> str:
    """The text to paste for ``client``."""
    entry = _server_entry(command, args, env)
    if client in ("claude_desktop", "cursor", "windsurf", "lm_studio", "gemini_cli"):
        return json.dumps({"mcpServers": {SERVER_KEY: entry}}, indent=2, ensure_ascii=False)
    if client == "vscode":
        return json.dumps({"servers": {SERVER_KEY: {"type": "stdio", **entry}}}, indent=2, ensure_ascii=False)
    if client == "claude_code":
        env_part = "".join(f" -e {k}={_quote(v)}" for k, v in env.items())
        return (f"claude mcp add --scope user{env_part} {SERVER_KEY} -- {_quote(command)} "
                + " ".join(_quote(a) for a in args))
    if client == "codex":
        lines = [f"[mcp_servers.{SERVER_KEY}]", f"command = {_toml_str(command)}",
                 "args = [" + ", ".join(_toml_str(a) for a in args) + "]"]
        if env:
            lines.append("env = { " + ", ".join(f"{k} = {_toml_str(v)}" for k, v in env.items()) + " }")
        return "\n".join(lines)
    # http
    return json.dumps({"mcpServers": {SERVER_KEY: {"type": "http", "url": url,
                                                    "headers": {"Authorization": f"Bearer {key}"}}}},
                      indent=2, ensure_ascii=False)


CONFIG_NAME = "claude_desktop_config.json"
# Windows "known folders" (asked from Windows itself, not from environment variables).
_FOLDERID_ROAMING = "{3EB685DB-65F9-4CF6-A03A-E3EF65729F3D}"
_FOLDERID_LOCAL = "{F1B32785-6FBA-4FCF-9D55-7B8E7F157091}"


def _known_folder(folder_id: str) -> Optional[Path]:
    """A Windows known folder (Roaming/Local AppData) via SHGetKnownFolderPath; None elsewhere."""
    if sys.platform != "win32":
        return None
    try:
        import ctypes
        from ctypes import wintypes
        import uuid

        class _Guid(ctypes.Structure):
            _fields_ = [("d1", wintypes.DWORD), ("d2", wintypes.WORD), ("d3", wintypes.WORD),
                        ("d4", ctypes.c_ubyte * 8)]

        u = uuid.UUID(folder_id)
        guid = _Guid(u.time_low, u.time_mid, u.time_hi_version, (ctypes.c_ubyte * 8)(*u.bytes[8:]))
        out = ctypes.c_wchar_p()
        shell32 = ctypes.windll.shell32  # type: ignore[attr-defined]
        if shell32.SHGetKnownFolderPath(ctypes.byref(guid), 0, None, ctypes.byref(out)) != 0:
            return None
        try:
            return Path(out.value) if out.value else None
        finally:
            ctypes.windll.ole32.CoTaskMemFree(out)  # type: ignore[attr-defined]
    except (OSError, AttributeError, ValueError):
        return None


# Newer Claude Desktop versions (Store/MSIX and the normal installer alike) moved their data from
# ...\Roaming\Claude (or the Store's ...\Packages\Claude_<id>\LocalCache\Roaming\Claude) to
# %LOCALAPPDATA%\Claude-Data\claude_<id>\. The old folder then only holds a "moved" note.
NEW_DATA_DIR = "Claude-Data"
_PROFILE_RE = re.compile(r"claude_[a-z0-9]{1,64}", re.IGNORECASE)
_HINT_RE = re.compile(r"Claude-Data[\\/]+(claude_[a-z0-9]{1,64})", re.IGNORECASE)
_HINT_MAX_FILES = 20
_HINT_MAX_BYTES = 64 * 1024


def _moved_hints(folder: Path) -> list[str]:
    """Profile folder names (``claude_<id>``) that a "data moved" note in an old Claude folder points
    to. Only the validated folder *name* is taken from the note, never a path: the caller puts it under
    the real %LOCALAPPDATA%\\Claude-Data, so a note can never send us anywhere else."""
    names: list[str] = []
    try:
        entries = sorted(folder.iterdir())[:200]
    except OSError:
        return names
    read = 0
    for entry in entries:
        if read >= _HINT_MAX_FILES:
            break
        try:
            if not entry.is_file() or entry.stat().st_size > _HINT_MAX_BYTES:
                continue
            read += 1
            text = entry.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            continue
        # JSON notes write two backslashes for one: the pattern accepts any number of them.
        for m in _HINT_RE.finditer(text):
            name = m.group(1)
            if name.lower() not in (n.lower() for n in names):
                names.append(name)
    return names


def claude_desktop_config_files(appdata: Optional[str] = None, localappdata: Optional[str] = None,
                                home: Optional[Path] = None, platform: Optional[str] = None) -> list[Path]:
    """Claude Desktop's config file(s), the current location first: the new
    ``%LOCALAPPDATA%\\Claude-Data\\claude_<id>`` folder(s) (found directly or through the "moved" note in an
    old folder), then the normal install and the Microsoft Store install."""
    plat = platform or sys.platform
    home_dir = home or Path.home()
    if plat == "win32":
        roaming = Path(appdata) if appdata else (_known_folder(_FOLDERID_ROAMING)
                                                 or home_dir / "AppData" / "Roaming")
        local = Path(localappdata) if localappdata else (_known_folder(_FOLDERID_LOCAL)
                                                         or home_dir / "AppData" / "Local")
        old = [roaming / "Claude" / CONFIG_NAME]
        try:
            for pkg in sorted((local / "Packages").glob("Claude_*")):
                old.append(pkg / "LocalCache" / "Roaming" / "Claude" / CONFIG_NAME)
        except OSError:
            pass
        data_root = local / NEW_DATA_DIR
        profiles: list[str] = []
        try:
            for d in sorted(data_root.iterdir()):
                if d.is_dir() and _PROFILE_RE.fullmatch(d.name):
                    profiles.append(d.name)
        except OSError:
            pass
        for f in old:
            for name in _moved_hints(f.parent):
                if name.lower() not in (p.lower() for p in profiles):
                    profiles.append(name)
        return [data_root / name / CONFIG_NAME for name in profiles] + old
    if plat == "darwin":
        return [home_dir / "Library" / "Application Support" / "Claude" / CONFIG_NAME]
    return [home_dir / ".config" / "Claude" / CONFIG_NAME]


def _is_new_location(path: Path) -> bool:
    """True for a (checked) file in %LOCALAPPDATA%\\Claude-Data\\claude_<id>\\."""
    return path.parent.parent.name.lower() == NEW_DATA_DIR.lower()


def _checked_config(path: Path) -> Optional[Path]:
    """The real path of a Claude config file, or None if it is not one: it must be named
    ``claude_desktop_config.json`` and sit directly in a folder called ``Claude`` (older versions) or in
    a ``claude_<id>`` folder directly inside ``Claude-Data`` (newer versions). We never read, back up
    or write any other file, wherever a path came from."""
    real = os.path.realpath(os.fspath(path))
    folder = os.path.dirname(real)
    expected = os.path.join(folder, CONFIG_NAME)
    if not real.startswith(folder + os.sep) or real != expected:
        return None
    name = os.path.basename(folder)
    if name.lower() == "claude":
        return Path(real)
    parent = os.path.basename(os.path.dirname(folder))
    if _PROFILE_RE.fullmatch(name) and parent.lower() == NEW_DATA_DIR.lower():
        return Path(real)
    return None


def _live_targets(targets: list[Path]) -> list[Path]:
    """The files Claude Desktop really reads. Once it has moved to Claude-Data, only those: the old
    folders are left behind and are no longer read, so an entry there would do nothing."""
    moved = [f for f in targets if _is_new_location(f) and f.parent.is_dir()]
    return moved or [f for f in targets if not _is_new_location(f)]


class SetupError(Exception):
    pass


def install_claude_desktop(command: str, args: list[str], env: dict,
                           files: Optional[list[Path]] = None) -> list[Path]:
    """Adds/updates our entry in Claude Desktop's config. Other servers and settings stay untouched;
    the old file is kept as ``.bak``. Raises SetupError when a file is not valid JSON (we never
    overwrite what we cannot read). Returns the files written."""
    candidates = files if files is not None else claude_desktop_config_files()
    targets = _live_targets([c for c in (_checked_config(f) for f in candidates) if c is not None])
    if not targets:
        raise SetupError("no Claude Desktop config file")
    existing = [f for f in targets if f.is_file()]
    if not existing:
        # Claude Desktop not started yet (or Store install without file): create the normal one.
        existing = [f for f in targets if f.parent.is_dir()] or targets[:1]
    written = []
    for f in existing:
        data: dict = {}
        if f.is_file():
            try:
                raw = f.read_text(encoding="utf-8-sig")
                data = json.loads(raw) if raw.strip() else {}
            except (OSError, ValueError) as exc:
                raise SetupError(f"{f}: {exc.__class__.__name__}") from exc
            if not isinstance(data, dict):
                raise SetupError(f"{f}: not a JSON object")
            backup = f.with_name(f.name + ".bak")
            try:
                shutil.copy2(f, backup)
            except OSError:
                pass
        servers = data.get("mcpServers")
        if not isinstance(servers, dict):
            servers = {}
        servers[SERVER_KEY] = _server_entry(command, args, env)
        data["mcpServers"] = servers
        f.parent.mkdir(parents=True, exist_ok=True)
        tmp = f.with_name(f".{f.name}.{os.getpid()}.{int(time.time() * 1000)}.tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, f)
        written.append(f)
    return written


def claude_desktop_connected(files: Optional[list[Path]] = None) -> bool:
    given = files if files is not None else claude_desktop_config_files()
    for f in _live_targets([c for c in (_checked_config(g) for g in given) if c is not None]):
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and isinstance(data.get("mcpServers"), dict) and SERVER_KEY in data["mcpServers"]:
            return True
    return False


# -- the Claude plugin / Claude Desktop extension (v3.9.9) ----------------------------------------
# Both are the same small Node script (integrations/claude-plugin/server/index.js). It runs inside
# Claude, never starts this program and finds port and key in ``ai-connection.json``.
EXTENSION_NAME = "steam-idle.mcpb"
MARKETPLACE = "Rheinwolf/steam-idle-automation"
PLUGIN_COMMAND = f"claude plugin install steam-idle --marketplace {MARKETPLACE}"
CONNECTION_NAME = "ai-connection.json"
CONNECTION_FORMAT = "sia-ai-connection"


def connection_file() -> Path:
    """Next to ``master_key.json``, in the user's own app folder (not in the synced data folder)."""
    return Path(key_vault._inside(key_vault.key_dir(), CONNECTION_NAME))


def write_connection(port: int, key: str) -> Path:
    """Lets the plugin in: port and key for programs of this Windows/macOS/Linux user."""
    target = connection_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".ai-connection.", dir=target.parent)  # 0600 from the start
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump({"format": CONNECTION_FORMAT, "key": key, "port": int(port)}, fh, indent=2)
        os.replace(tmp, target)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return target


def remove_connection() -> None:
    try:
        connection_file().unlink()
    except OSError:
        pass


def bundled_extension() -> Optional[Path]:
    base = getattr(sys, "_MEIPASS", None)
    roots = [Path(base)] if base else []
    roots.append(Path(__file__).resolve().parent.parent.parent)
    return next((r / "assets" / EXTENSION_NAME for r in roots if (r / "assets" / EXTENSION_NAME).is_file()), None)


def export_extension() -> Path:
    """A copy of the extension the user can open: the program's own copy may vanish with a portable .exe."""
    src = bundled_extension()
    if src is None:
        raise SetupError(f"{EXTENSION_NAME} is missing")
    folder = key_vault.key_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = Path(key_vault._inside(folder, EXTENSION_NAME))
    raw = src.read_bytes()
    if not target.is_file() or target.read_bytes() != raw:
        target.write_bytes(raw)
    return target


def remove_direct_entry(files: Optional[list[Path]] = None) -> list[Path]:
    """Takes the old direct entry (``… --mcp``) out of Claude Desktop's config once the extension works:
    two connections would show every tool twice, and the old one keeps the program's .exe open, which
    blocks updates. Everything else in the file stays, the old file is kept as ``.bak``."""
    changed = []
    for f in (files if files is not None else claude_desktop_config_files()):
        path = _checked_config(f)
        if path is None or not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        servers = data.get("mcpServers") if isinstance(data, dict) else None
        if not isinstance(servers, dict) or SERVER_KEY not in servers:
            continue
        shutil.copy2(path, path.with_name(path.name + ".bak"))
        del servers[SERVER_KEY]
        tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, path)
        changed.append(path)
    return changed
