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
import shutil
import sys
import time
from pathlib import Path
from typing import Optional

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
    "claude_desktop": "%APPDATA%\\Claude\\claude_desktop_config.json",
    "claude_code": "Terminal / PowerShell",
    "cursor": "%USERPROFILE%\\.cursor\\mcp.json",
    "vscode": ".vscode\\mcp.json  (or: MCP: Add Server…)",
    "windsurf": "%USERPROFILE%\\.codeium\\windsurf\\mcp_config.json",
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


def claude_desktop_config_files(appdata: Optional[str] = None, localappdata: Optional[str] = None,
                                home: Optional[Path] = None, platform: Optional[str] = None) -> list[Path]:
    """Claude Desktop's config file(s): the normal install, plus the Microsoft Store install if present."""
    plat = platform or sys.platform
    home_dir = home or Path.home()
    if plat == "win32":
        roaming = Path(appdata) if appdata else (_known_folder(_FOLDERID_ROAMING)
                                                 or home_dir / "AppData" / "Roaming")
        files = [roaming / "Claude" / CONFIG_NAME]
        local = Path(localappdata) if localappdata else (_known_folder(_FOLDERID_LOCAL)
                                                         or home_dir / "AppData" / "Local")
        try:
            for pkg in sorted((local / "Packages").glob("Claude_*")):
                files.append(pkg / "LocalCache" / "Roaming" / "Claude" / CONFIG_NAME)
        except OSError:
            pass
        return files
    if plat == "darwin":
        return [home_dir / "Library" / "Application Support" / "Claude" / CONFIG_NAME]
    return [home_dir / ".config" / "Claude" / CONFIG_NAME]


def _checked_config(path: Path) -> Optional[Path]:
    """The real path of a Claude config file, or None if it is not one: it must be named
    ``claude_desktop_config.json`` and sit directly in a folder called ``Claude``. We never read,
    back up or write any other file, wherever a path came from."""
    real = os.path.realpath(os.fspath(path))
    folder = os.path.dirname(real)
    expected = os.path.join(folder, CONFIG_NAME)
    if not real.startswith(folder + os.sep) or real != expected:
        return None
    if os.path.basename(folder).lower() != "claude":
        return None
    return Path(real)


class SetupError(Exception):
    pass


def install_claude_desktop(command: str, args: list[str], env: dict,
                           files: Optional[list[Path]] = None) -> list[Path]:
    """Adds/updates our entry in Claude Desktop's config. Other servers and settings stay untouched;
    the old file is kept as ``.bak``. Raises SetupError when a file is not valid JSON (we never
    overwrite what we cannot read). Returns the files written."""
    candidates = files if files is not None else claude_desktop_config_files()
    targets = [c for c in (_checked_config(f) for f in candidates) if c is not None]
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
    for given in files if files is not None else claude_desktop_config_files():
        f = _checked_config(given)
        if f is None:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and isinstance(data.get("mcpServers"), dict) and SERVER_KEY in data["mcpServers"]:
            return True
    return False
