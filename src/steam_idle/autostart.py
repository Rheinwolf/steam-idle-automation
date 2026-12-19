"""Start the app when the user signs in, and carry on idling after a PC restart (checklist L).

Three small pieces, like a hotel wake-up call with a note on the door:

* **Wake-up call** – an entry the operating system runs at sign-in:
  Windows ``HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run``, Linux
  ``~/.config/autostart/*.desktop`` (XDG), macOS ``~/Library/LaunchAgents/*.plist``.
  It only touches the current user, so no administrator rights are needed.
* **Note on the door** – ``resume.json`` in the data folder remembers which modes
  were running (``playtime`` / ``achievements``). Starting a mode writes it, the
  Stop button removes it; closing the window or a PC crash leaves it in place.
* **Morning routine** – started with ``--autostart`` the app waits until Steam runs
  (plus a short grace time for the sign-in) and then starts the remembered modes.

The Flutter edition does the same in ``flutter_preview/lib/core/autostart.dart``
with its own entry name, so both editions can autostart side by side.
"""

from __future__ import annotations

import json
import os
import shlex
import sys
from pathlib import Path
from typing import Optional

from . import config as cfg
from . import safe_store

FLAG = "--autostart"
MODES = ("playtime", "achievements")

ENTRY_NAME = "SteamIdleAutomation-Python"           # Windows Run value
DESKTOP_FILE = "steam-idle-automation-python.desktop"  # Linux
PLIST_LABEL = "io.github.rheinwolf.steamidle.python"  # macOS
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"

DEFAULT_DELAY = 60   # seconds after Steam is seen, so its sign-in can finish
MAX_WAIT = 15 * 60   # give up waiting for Steam after 15 minutes


def started_by_autostart(argv: Optional[list[str]] = None) -> bool:
    return FLAG in (sys.argv if argv is None else argv)


# -- the command the system runs ------------------------------------------------
def command(frozen: Optional[bool] = None, executable: Optional[str] = None,
            appimage: Optional[str] = None, src_dir: Optional[Path] = None) -> list[str]:
    """The program and arguments to start this edition with ``--autostart``."""
    frozen = cfg.is_frozen() if frozen is None else frozen
    appimage = os.environ.get("APPIMAGE", "") if appimage is None else appimage
    exe = executable or sys.executable
    # Only a real absolute .AppImage path counts (same rule as config.app_dir).
    if appimage and not (os.path.isabs(appimage) and appimage.endswith(".AppImage")):
        appimage = ""
    if appimage:
        return [appimage, FLAG]
    if frozen:
        return [exe, FLAG]
    # From the source code: prefer pythonw (no console window) and put src/ on the path.
    win_exe = Path(exe)
    if win_exe.name.lower() == "python.exe" and (win_exe.parent / "pythonw.exe").exists():
        exe = str(win_exe.parent / "pythonw.exe")
    src = str(src_dir or Path(__file__).resolve().parent.parent)
    code = f"import sys; sys.path.insert(0, {src!r}); from steam_idle.app import main; main()"
    return [exe, "-c", code, FLAG]


def windows_command_line(args: list[str]) -> str:
    """Quote the arguments the way Windows' CommandLineToArgvW reads them back."""
    import subprocess
    return subprocess.list2cmdline(args)


def desktop_entry(args: list[str], name: str = "Steam Idle Automation (Python/Tkinter)") -> str:
    exec_line = " ".join(_desktop_quote(a) for a in args)
    return ("[Desktop Entry]\n"
            "Type=Application\n"
            f"Name={name}\n"
            f"Exec={exec_line}\n"
            "X-GNOME-Autostart-enabled=true\n"
            "Hidden=false\n"
            "NoDisplay=false\n"
            "Terminal=false\n")


def _desktop_quote(arg: str) -> str:
    # Desktop Entry spec: quote arguments with reserved characters, escape \ " ` $ inside quotes.
    if arg and not any(c in arg for c in " \t\n\"'\\><~|&;$*?#()`"):
        return arg
    inner = arg.replace("\\", "\\\\").replace('"', '\\"').replace("`", "\\`").replace("$", "\\$")
    return f'"{inner}"'


def launch_agent(args: list[str], label: str = PLIST_LABEL) -> str:
    from xml.sax.saxutils import escape
    items = "\n".join(f"        <string>{escape(a)}</string>" for a in args)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
            '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
            '<plist version="1.0">\n<dict>\n'
            f"    <key>Label</key>\n    <string>{escape(label)}</string>\n"
            f"    <key>ProgramArguments</key>\n    <array>\n{items}\n    </array>\n"
            "    <key>RunAtLoad</key>\n    <true/>\n"
            "</dict>\n</plist>\n")


def _desktop_path() -> Path:
    # XDG says: ignore a relative XDG_CONFIG_HOME. The file name itself is fixed.
    base = os.environ.get("XDG_CONFIG_HOME", "")
    root = Path(base) if base and os.path.isabs(base) else Path.home() / ".config"
    return root.resolve() / "autostart" / DESKTOP_FILE


def _plist_path() -> Path:
    return Path.home() / "Library" / "LaunchAgents" / f"{PLIST_LABEL}.plist"


# -- switching it on and off -------------------------------------------------------
def is_enabled() -> bool:
    try:
        if sys.platform == "win32":
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
                value, _ = winreg.QueryValueEx(key, ENTRY_NAME)
                return bool(str(value).strip())
        if sys.platform == "darwin":
            return _plist_path().is_file()
        return _desktop_path().is_file()
    except OSError:
        return False


def set_enabled(on: bool, args: Optional[list[str]] = None) -> None:
    """Create or remove the sign-in entry. Raises ``OSError`` when the system refuses."""
    args = args or command()
    if sys.platform == "win32":
        import winreg
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
            if on:
                winreg.SetValueEx(key, ENTRY_NAME, 0, winreg.REG_SZ, windows_command_line(args))
            else:
                try:
                    winreg.DeleteValue(key, ENTRY_NAME)
                except FileNotFoundError:
                    pass
        return
    path = _plist_path() if sys.platform == "darwin" else _desktop_path()
    if on:
        path.parent.mkdir(parents=True, exist_ok=True)
        text = launch_agent(args) if sys.platform == "darwin" else desktop_entry(args)
        path.write_text(text, encoding="utf-8")
    elif path.exists():
        path.unlink()


def describe(args: Optional[list[str]] = None) -> str:
    """Human-readable command, for the log."""
    args = args or command()
    return windows_command_line(args) if sys.platform == "win32" else " ".join(shlex.quote(a) for a in args)


# -- the note on the door ----------------------------------------------------------
def _resume_file() -> Path:
    return Path(cfg.DATA_DIR) / "resume.json"


def resume_modes() -> list[str]:
    try:
        data = json.loads(_resume_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    modes = data.get("modes") if isinstance(data, dict) else None
    return [m for m in MODES if isinstance(modes, list) and m in modes]


def _write_modes(modes: list[str]) -> None:
    path = _resume_file()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        data = {"modes": [m for m in MODES if m in modes]}
        # Exact compact format shared with the Flutter app (no trailing newline).
        safe_store.atomic_write_json(path, data, text=json.dumps(data, separators=(",", ":")), keep_backup=False)
    except OSError:
        pass  # resume after restart just does not happen; logged by safe_store


def mark_running(mode: str) -> None:
    if mode in MODES and mode not in (modes := resume_modes()):
        _write_modes(modes + [mode])


def mark_stopped(mode: str) -> None:
    modes = resume_modes()
    if mode in modes:
        _write_modes([m for m in modes if m != mode])


def resume_ready(now: float, started: float, steam_seen: Optional[float], delay: int) -> str:
    """Decide what the waiting app does next: ``"wait"``, ``"go"`` or ``"give_up"``.

    ``steam_seen`` is when Steam was first seen running (None = not yet).
    """
    if steam_seen is not None and now - steam_seen >= max(0, delay):
        return "go"
    if steam_seen is None and now - started >= MAX_WAIT:
        return "give_up"
    return "wait"
