"""What the operating system offers around sleep (v5.1.7): keep the PC awake, notice who uses it, put it to sleep.

Nothing is decided in here, see :mod:`pc_power`. Every answer may be "unknown": a missing tool or a refused call
must never stop a run. Nothing is ever forced, a program with unsaved work may always say no to a shutdown.

Windows: the request belongs to the thread that made it, so one thread (the engine's) has to make all calls.
"""
from __future__ import annotations

import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Optional, Sequence

from .cleanup import CREATE_NO_WINDOW

SLEEP, HIBERNATE, SHUTDOWN = "sleep", "hibernate", "shutdown"
TOOL_SECONDS = 4.0


class PowerError(RuntimeError):
    """The PC said no; the text is what it answered."""


def clean_env() -> dict[str, str]:
    """Tools of the system must not load the libraries this program brings along."""
    env = dict(os.environ)
    for key in ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH"):
        old = env.pop(key + "_ORIG", None)
        if getattr(sys, "frozen", False):
            env.pop(key, None)
        if old:
            env[key] = old
    return env


def tool(args: Sequence[str], seconds: float = TOOL_SECONDS) -> Optional[str]:
    """What the tool prints, ``None`` when it is missing or fails."""
    try:
        got = subprocess.run(list(args), capture_output=True, text=True, timeout=seconds, env=clean_env(),
                             stdin=subprocess.DEVNULL, errors="replace", creationflags=CREATE_NO_WINDOW)
    except (OSError, subprocess.SubprocessError, ValueError):
        return None
    return got.stdout if got.returncode == 0 else None


def order(args: Sequence[str], seconds: float = 30.0) -> None:
    """Run the tool that puts the PC to sleep; it may take until the PC is awake again."""
    try:
        got = subprocess.run(list(args), capture_output=True, text=True, timeout=seconds, env=clean_env(),
                             stdin=subprocess.DEVNULL, errors="replace", creationflags=CREATE_NO_WINDOW)
    except subprocess.TimeoutExpired:
        return
    except (OSError, ValueError) as exc:
        raise PowerError(str(exc) or exc.__class__.__name__) from exc
    if got.returncode != 0:
        raise PowerError((got.stderr or got.stdout or "").strip()[:200] or f"{args[0]}: {got.returncode}")


class Power:
    """Also the stand-in for a system nobody knows: it can do nothing."""
    slow = False            # asking starts a tool each time

    def __init__(self) -> None:
        self.held = (False, False)      # keep the PC awake, keep the screen on

    # -- awake -------------------------------------------------------------------------------------------
    def keep(self, system: bool, display: bool = False) -> None:
        want = (bool(system), bool(system and display))
        if want != self.held:
            self.held = want
            self._keep(*want)

    def _keep(self, system: bool, display: bool) -> None:
        """Tell the system."""

    def close(self) -> None:
        self.keep(False)

    # -- questions ---------------------------------------------------------------------------------------
    def actions(self) -> frozenset[str]:
        return frozenset()

    def idle_seconds(self) -> Optional[float]:
        """Seconds without mouse and keyboard, ``None`` = this system does not tell."""
        return None

    def battery(self) -> Optional[int]:
        """Percent left while the PC runs on its battery, ``None`` = on mains or unknown."""
        return None

    def others(self) -> bool:
        """Does another program keep the PC awake (film, download, presentation)? Own request put aside."""
        held = self.held
        self.keep(False)
        try:
            return self._others()
        finally:
            self.keep(*held)

    def _others(self) -> bool:
        return False

    # -- the end -----------------------------------------------------------------------------------------
    def do(self, action: str) -> None:
        raise PowerError(action)


# -- Windows ----------------------------------------------------------------------------------------------
ES_CONTINUOUS, ES_SYSTEM, ES_DISPLAY = 0x80000000, 0x1, 0x2
SYSTEM_EXECUTION_STATE = 16             # CallNtPowerInformation


def windows_actions(caps: bytes) -> frozenset[str]:
    """From SYSTEM_POWER_CAPABILITIES: S1 to S4 at 3 to 6, hibernation file at 8, Modern Standby at 20."""
    out = {SHUTDOWN}
    if len(caps) > 20:
        if any(caps[3:6]) or caps[20]:
            out.add(SLEEP)
        if caps[6] and caps[8]:
            out.add(HIBERNATE)
    return frozenset(out)


class WindowsPower(Power):
    def __init__(self) -> None:
        super().__init__()
        import ctypes
        from ctypes import wintypes
        self.c, self.w = ctypes, wintypes
        dll: Callable[..., Any] = getattr(ctypes, "WinDLL")
        self.kernel, self.user = dll("kernel32", use_last_error=True), dll("user32", use_last_error=True)
        self.prof, self.adv = dll("powrprof", use_last_error=True), dll("advapi32", use_last_error=True)
        self.kernel.SetThreadExecutionState.argtypes = [wintypes.DWORD]
        self.kernel.SetThreadExecutionState.restype = wintypes.DWORD
        self.kernel.GetTickCount.restype = wintypes.DWORD
        self.kernel.GetCurrentProcess.restype = wintypes.HANDLE
        self._caps: Optional[bytes] = None

    def _keep(self, system: bool, display: bool) -> None:
        self.kernel.SetThreadExecutionState(ES_CONTINUOUS | (ES_SYSTEM if system else 0) | (ES_DISPLAY if display else 0))

    def _capabilities(self) -> bytes:
        buf = self.c.create_string_buffer(256)
        return buf.raw if self.prof.GetPwrCapabilities(buf) else b""

    def actions(self) -> frozenset[str]:
        self._caps = self._capabilities()       # hibernation can be switched on while the program runs
        return windows_actions(self._caps)

    def idle_seconds(self) -> Optional[float]:
        c = self.c

        class Info(c.Structure):
            _fields_ = [("cbSize", c.c_uint), ("dwTime", c.c_uint)]

        info = Info(c.sizeof(Info), 0)
        if not self.user.GetLastInputInfo(c.byref(info)):
            return None
        return ((self.kernel.GetTickCount() - info.dwTime) & 0xFFFFFFFF) / 1000.0

    def battery(self) -> Optional[int]:
        buf = (self.c.c_ubyte * 12)()
        if not self.kernel.GetSystemPowerStatus(self.c.byref(buf)) or buf[0] != 0:      # 0 = not on mains
            return None
        return min(100, buf[2])         # 255 = unknown

    def _others(self) -> bool:
        flags = self.w.ULONG(0)
        ask = self.prof.CallNtPowerInformation
        if ask(SYSTEM_EXECUTION_STATE, None, 0, self.c.byref(flags), self.c.sizeof(flags)):
            return False
        return bool(flags.value & (ES_SYSTEM | ES_DISPLAY))

    def _allow(self) -> None:
        """Windows wants the shutdown privilege switched on before it lets a program put the PC to sleep."""
        c, w = self.c, self.w

        class Luid(c.Structure):
            _fields_ = [("low", w.DWORD), ("high", w.LONG)]

        class Privileges(c.Structure):
            _fields_ = [("count", w.DWORD), ("luid", Luid), ("attributes", w.DWORD)]

        token = w.HANDLE()
        self.adv.OpenProcessToken.argtypes = [w.HANDLE, w.DWORD, c.POINTER(w.HANDLE)]
        self.adv.LookupPrivilegeValueW.argtypes = [w.LPCWSTR, w.LPCWSTR, c.POINTER(Luid)]
        self.adv.AdjustTokenPrivileges.argtypes = [w.HANDLE, w.BOOL, c.POINTER(Privileges), w.DWORD, c.c_void_p, c.c_void_p]
        self.kernel.CloseHandle.argtypes = [w.HANDLE]
        if not self.adv.OpenProcessToken(self.kernel.GetCurrentProcess(), 0x28, c.byref(token)):    # adjust + query
            return
        try:
            row = Privileges(1, Luid(), 0x2)        # enabled
            if self.adv.LookupPrivilegeValueW(None, "SeShutdownPrivilege", c.byref(row.luid)):
                self.adv.AdjustTokenPrivileges(token, False, c.byref(row), 0, None, None)
        finally:
            self.kernel.CloseHandle(token)

    def _system(self) -> str:
        """The folder of Windows' own programs, asked from Windows: a variable could point anywhere."""
        room = self.c.create_unicode_buffer(260)
        if not 0 < self.kernel.GetSystemDirectoryW(room, 260) < 260:
            raise PowerError("GetSystemDirectory")
        return room.value

    def do(self, action: str) -> None:
        if action not in self.actions():
            raise PowerError(action)
        if action == SHUTDOWN:
            # Without /f and without a wait of Windows' own: either would close programs with unsaved work.
            return order([self._system() + r"\shutdown.exe", "/s", "/t", "0"])
        caps = self._caps or b""
        if action == SLEEP and not any(caps[3:6]):
            # Modern Standby has no sleep to call: the PC dozes off as soon as the screen is off.
            self.user.PostMessageW.argtypes = [self.w.HWND, self.w.UINT, self.w.WPARAM, self.w.LPARAM]
            if not self.user.PostMessageW(0xFFFF, 0x0112, 0xF170, 2):       # everybody, WM_SYSCOMMAND, SC_MONITORPOWER, off
                raise PowerError(f"Windows {self.c.get_last_error()}")
            return None
        self._allow()
        self.prof.SetSuspendState.argtypes = [self.c.c_ubyte] * 3
        self.prof.SetSuspendState.restype = self.c.c_ubyte
        if not self.prof.SetSuspendState(int(action == HIBERNATE), 0, 0):
            raise PowerError(f"Windows {self.c.get_last_error()}")
        return None


# -- Linux and Mac: small helpers of the system hold the request ---------------------------------------------
class HelperPower(Power):
    slow = True

    def __init__(self) -> None:
        super().__init__()
        self._helpers: list[subprocess.Popen] = []

    def _commands(self, display: bool) -> list[list[str]]:
        return []

    def _keep(self, system: bool, display: bool) -> None:
        helpers, self._helpers = self._helpers, []
        for proc in helpers:
            with contextlib.suppress(OSError):
                if proc.stdin is not None:
                    proc.stdin.close()
                proc.terminate()
        for proc in helpers:
            with contextlib.suppress(OSError, subprocess.SubprocessError):
                proc.wait(timeout=2)
        if not system:
            return
        for args in self._commands(display):
            with contextlib.suppress(OSError, ValueError):
                # The helper waits for the end of its input: when this program dies, the request goes with it.
                self._helpers.append(subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                                                      stderr=subprocess.DEVNULL, env=clean_env()))


def linux_others(answer: str, ours: Sequence[int] = ()) -> bool:
    """``busctl --json=short … ListInhibitors``: rows of what, who, why, mode, user, process."""
    try:
        rows = json.loads(answer)["data"][0]
        return any(row[3] == "block" and {"idle", "sleep"} & set(row[0].split(":")) and int(row[5]) not in ours
                   for row in rows)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        return False


def linux_battery(root: Path) -> Optional[int]:
    """Percent while a battery of the PC itself is being emptied (mice and headsets have one as well)."""
    levels, mains = [], False
    try:
        for supply in root.iterdir():
            def read(name: str, at: Path = supply) -> str:
                try:
                    return (at / name).read_text(encoding="utf-8").strip()
                except OSError:
                    return ""
            kind = read("type")
            if kind in ("Mains", "USB"):
                mains = mains or read("online") == "1"
            elif kind == "Battery" and read("scope") != "Device" and read("status") == "Discharging":
                levels.append(int(read("capacity") or 100))
    except (OSError, ValueError):
        return None
    return min(levels) if levels and not mains else None


class LinuxPower(HelperPower):
    SUPPLY = Path("/sys/class/power_supply")
    LOGIND = ("org.freedesktop.login1", "/org/freedesktop/login1", "org.freedesktop.login1.Manager")

    def _desktop(self) -> str:
        return os.environ.get("XDG_CURRENT_DESKTOP", "").upper()

    def _graphical(self) -> bool:
        return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))

    def _commands(self, display: bool) -> list[list[str]]:
        who, why = "Steam Idle Automation", "Games are running"
        out = []
        if shutil.which("systemd-inhibit"):
            out.append(["systemd-inhibit", "--what=idle", f"--who={who}", f"--why={why}", "--mode=block", "cat"])
        if not self._graphical():
            return out
        if "KDE" in self._desktop() and shutil.which("kde-inhibit"):
            out.append(["kde-inhibit", "--power", *(["--screenSaver"] if display else []), "cat"])
        elif shutil.which("gnome-session-inhibit"):
            out.append(["gnome-session-inhibit", "--app-id", "steam-idle-automation", "--reason", why,
                        "--inhibit", "suspend:idle" if display else "suspend", "cat"])
        return out

    def _can(self, what: str) -> bool:
        return '"yes"' in (tool(["busctl", "call", *self.LOGIND, what]) or "")

    def _shutdown(self) -> Optional[list[str]]:
        """Only a way that lets open programs object. Without a desktop there are none."""
        if not self._graphical():
            return ["systemctl", "poweroff"] if self._can("CanPowerOff") else None
        if "GNOME" in self._desktop() and shutil.which("gnome-session-quit"):
            return ["gnome-session-quit", "--power-off", "--no-prompt"]
        if "KDE" in self._desktop() and shutil.which("busctl"):
            return ["busctl", "--user", "call", "org.kde.Shutdown", "/Shutdown", "org.kde.Shutdown", "logoutAndShutdown"]
        return None

    def actions(self) -> frozenset[str]:
        if not shutil.which("systemctl") or not shutil.which("busctl"):
            return frozenset()
        out = {name for name, what in ((SLEEP, "CanSuspend"), (HIBERNATE, "CanHibernate")) if self._can(what)}
        return frozenset(out | ({SHUTDOWN} if self._shutdown() else set()))

    def idle_seconds(self) -> Optional[float]:
        if "GNOME" in self._desktop():
            path = "/org/gnome/Mutter/IdleMonitor/Core"
            got = re.search(r"uint64 (\d+)", tool(["gdbus", "call", "--session", "--dest", "org.gnome.Mutter.IdleMonitor",
                                                   "--object-path", path, "--method",
                                                   "org.gnome.Mutter.IdleMonitor.GetIdletime"]) or "")
            if got:
                return int(got[1]) / 1000.0
        if os.environ.get("XDG_SESSION_TYPE") == "x11" and shutil.which("xprintidle"):
            text = (tool(["xprintidle"]) or "").strip()
            return int(text) / 1000.0 if text.isdigit() else None
        return None

    def battery(self) -> Optional[int]:
        return linux_battery(self.SUPPLY)

    def _others(self) -> bool:
        if linux_others(tool(["busctl", "--json=short", "call", *self.LOGIND, "ListInhibitors"]) or ""):
            return True
        if "GNOME" not in self._desktop():
            return False
        return "true" in (tool(["gdbus", "call", "--session", "--dest", "org.gnome.SessionManager", "--object-path",
                                "/org/gnome/SessionManager", "--method", "org.gnome.SessionManager.IsInhibited", "12"]) or "")

    def do(self, action: str) -> None:
        args = {SLEEP: ["systemctl", "suspend"], HIBERNATE: ["systemctl", "hibernate"], SHUTDOWN: self._shutdown()}.get(action)
        if not args:
            raise PowerError(action)
        order(args)


def mac_others(answer: str) -> bool:
    """``pmset -g assertions``: a named process that holds sleep back; the system's own housekeeping does not count."""
    for name, what in re.findall(r"pid \d+\(([^)]*)\):.*?(PreventUserIdleSystemSleep|PreventUserIdleDisplaySleep|"
                                 r"NoIdleSleepAssertion|NoDisplaySleepAssertion|PreventSystemSleep)", answer):
        if what and name not in ("powerd", "caffeinate"):
            return True
    return False


class MacPower(HelperPower):
    def _commands(self, display: bool) -> list[list[str]]:
        return [["caffeinate", "-i", *(["-d"] if display else []), "-w", str(os.getpid())]]

    def actions(self) -> frozenset[str]:
        return frozenset({SLEEP, SHUTDOWN})

    def idle_seconds(self) -> Optional[float]:
        got = re.search(r'"HIDIdleTime"\s*=\s*(\d+)', tool(["ioreg", "-r", "-k", "HIDIdleTime", "-d", "1"]) or "")
        return int(got[1]) / 1e9 if got else None

    def battery(self) -> Optional[int]:
        text = tool(["pmset", "-g", "batt"]) or ""
        got = re.search(r"(\d+)%", text)
        return int(got[1]) if got and "Battery Power" in text else None

    def _others(self) -> bool:
        return mac_others(tool(["pmset", "-g", "assertions"]) or "")

    def do(self, action: str) -> None:
        if action == SLEEP:
            return order(["pmset", "sleepnow"])
        if action == SHUTDOWN:      # like the Apple menu: every program may still ask about unsaved work
            return order(["osascript", "-e", 'tell application "System Events" to shut down'], 120.0)
        raise PowerError(action)


def disabled() -> bool:
    """``STEAM_IDLE_NO_POWER=1``: hands off this PC (tests, special setups)."""
    return os.environ.get("STEAM_IDLE_NO_POWER", "") == "1"


def current() -> Power:
    if disabled():
        return Power()
    try:
        if os.name == "nt":
            return WindowsPower()
        return MacPower() if sys.platform == "darwin" else LinuxPower()
    except (OSError, AttributeError):
        return Power()
