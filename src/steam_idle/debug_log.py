"""Configurable continuous file logger with secret redaction and crash hooks.

Supports three user-selectable levels persisted in ``config.json``:

* ``off``       – Writes nothing to disk at all.
* ``important`` – Logs lifecycle events, starts/stops, summaries, warnings,
                  errors, and uncaught exceptions (default).
* ``all``       – Full diagnostic trace across every subsystem (HTTP requests,
                  retries, rate limits, VDF parsing, 32-slot pool, worker
                  commands & every output line, Mini-Browser CDP, cleanup, ETA).

When enabled, all logs append continuously to a single file (``steam_idle.log``).
Every new app launch leaves three blank lines after the previous session and
writes a clear session header banner so multi-day / multi-restart runs stay easy
to follow. API keys and Steam web session cookies are always redacted.
"""

from __future__ import annotations

import datetime
import os
import platform
import re
import sys
import threading
import traceback
import urllib.parse
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

LOG_OFF = "off"
LOG_IMPORTANT = "important"
LOG_ALL = "all"
LOG_LEVELS = (LOG_OFF, LOG_IMPORTANT, LOG_ALL)

LVL_DEBUG = "DEBUG"
LVL_INFO = "INFO"
LVL_WARN = "WARN"
LVL_ERROR = "ERROR"

RESTART_BLANK_LINES = 3
BANNER_LINE = "=" * 80
LOG_ROTATE_MB_DEFAULT = 10           # split the log at 10 MB (0 = never split)
LOG_ROTATE_KEEP_DEFAULT = 3          # keep steam_idle.log.1 … .3 (0 = keep every old part)
LOG_ROTATE_MB_MAX = 10000
LOG_ROTATE_KEEP_MAX = 999
LOG_ROTATE_BYTES = LOG_ROTATE_MB_DEFAULT * 1024 * 1024
LOG_ROTATE_KEEP = LOG_ROTATE_KEEP_DEFAULT

_SECRET_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"(?i)([?&;]key=)([0-9a-f]{16,64})"), r"\1<REDACTED>"),
    (re.compile(r"(?i)(?<![a-z_])(steamLoginSecure\s*=\s*)(?!<)([^\s;\"',&]+)"), r"\1<REDACTED>"),
    (re.compile(r"(?i)(?<![a-z_])(sessionid\s*=\s*)(?!<)([^\s;\"',&]+)"), r"\1<REDACTED>"),
    (re.compile(r"\b7656\d{13}(?:%7C%7C|\|\|)[^\s\"'&;,<>]+"), "<REDACTED_STEAM_TOKEN>"),
)

# v3.7.0: every secret of config.json (ai_key and itad_key were missing and showed up in the log).
_SENSITIVE_SETTINGS = frozenset({"api_key", "free_sessionid", "free_steam_login_secure",
                                 "itad_key", "igdb_client_secret", "ai_key", "remote_token",
                                 "remote_pair_secret", "sgdb_key", "push_topic", "push_token", "ladder_key",
                                 "remote_relay_access", "remote_relay_key"})


def normalize_log_level(value: Any) -> str:
    """Normalize any user/config value to one of ``off``, ``important``, ``all``."""
    text = str(value or "").strip().lower()
    if text in LOG_LEVELS:
        return text
    return LOG_IMPORTANT


def clamp_rotate_mb(value: Any) -> int:
    try:
        return max(0, min(int(float(value)), LOG_ROTATE_MB_MAX))
    except (TypeError, ValueError):
        return LOG_ROTATE_MB_DEFAULT


def clamp_rotate_keep(value: Any) -> int:
    try:
        return max(0, min(int(float(value)), LOG_ROTATE_KEEP_MAX))
    except (TypeError, ValueError):
        return LOG_ROTATE_KEEP_DEFAULT


def format_file_size(num_bytes: int) -> str:
    """Format byte count for human-readable UI display."""
    size = max(0, int(num_bytes))
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    if size < 1024 * 1024 * 1024:
        return f"{size / (1024 * 1024):.2f} MB"
    return f"{size / (1024 * 1024 * 1024):.2f} GB"


def format_settings_summary(settings: Any) -> str:
    """Return a single-line sanitized dump of ``Settings`` safe for debug logs."""
    items: list[str] = []
    raw = getattr(settings, "__dict__", {})
    for key in sorted(raw):
        val = raw[key]
        if key in _SENSITIVE_SETTINGS:
            text = str(val or "").strip()
            items.append(f"{key}={'<set len=' + str(len(text)) + '>' if text else '<empty>'}")
        elif isinstance(val, list):
            if len(val) > 12:
                items.append(f"{key}=[{len(val)} items]")
            else:
                items.append(f"{key}={val}")
        else:
            items.append(f"{key}={val!r}")
    return ", ".join(items)


def _now_stamps() -> tuple[str, str]:
    now = datetime.datetime.now()
    full = now.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    short = now.strftime("%H:%M:%S")
    return full, short


def _needs_leading_newline(path: Path) -> bool:
    try:
        with open(path, "rb") as fh:
            fh.seek(-1, os.SEEK_END)
            return fh.read(1) != b"\n"
    except OSError:
        return False


class DebugLogger:
    """Thread-safe continuous file logger with secret redaction and level filtering."""

    def __init__(self, path: Optional[Path] = None, level: str = LOG_OFF) -> None:
        self._lock = threading.RLock()
        self._path: Optional[Path] = Path(path) if path is not None else None
        self._level: str = normalize_log_level(level)
        self._session_started: bool = False
        self._app_version: str = ""
        self._storage_mode: str = ""
        self._secrets: set[str] = set()
        self._listeners: list[Callable[[str, str, str, str], None]] = []
        self._hooks_installed: bool = False
        self._orig_sys_excepthook: Any = None
        self._orig_thread_excepthook: Any = None
        self._writes_since_check: int = 0
        self._rotate_checked: bool = False
        self._rotate_bytes: int = LOG_ROTATE_BYTES
        self._rotate_keep: int = LOG_ROTATE_KEEP

    # -- properties & state --------------------------------------------------
    @property
    def level(self) -> str:
        return self._level

    @property
    def path(self) -> Optional[Path]:
        return self._path

    def is_off(self) -> bool:
        return self._level == LOG_OFF

    def is_important(self) -> bool:
        return self._level == LOG_IMPORTANT

    def is_all(self) -> bool:
        return self._level == LOG_ALL

    def should_log(self, severity: str) -> bool:
        if self._level == LOG_OFF:
            return False
        if self._level == LOG_ALL:
            return True
        return severity != LVL_DEBUG

    # -- secret redaction ----------------------------------------------------
    def set_secrets(self, values: Iterable[str]) -> None:
        cleaned: set[str] = set()
        for raw in values:
            val = str(raw or "").strip()
            if len(val) < 6:
                continue
            cleaned.add(val)
            unquoted = urllib.parse.unquote(val)
            if len(unquoted) >= 6:
                cleaned.add(unquoted)
            quoted = urllib.parse.quote(val, safe="")
            if len(quoted) >= 6:
                cleaned.add(quoted)
        with self._lock:
            self._secrets = cleaned

    def register_secrets(self, *values: str) -> None:
        with self._lock:
            merged = set(self._secrets)
            for raw in values:
                val = str(raw or "").strip()
                if len(val) < 6:
                    continue
                merged.add(val)
                unquoted = urllib.parse.unquote(val)
                if len(unquoted) >= 6:
                    merged.add(unquoted)
            self._secrets = merged

    def redact(self, text: str) -> str:
        if not text:
            return ""
        out = str(text)
        with self._lock:
            secrets = sorted(self._secrets, key=len, reverse=True)
        for secret in secrets:
            if secret in out:
                out = out.replace(secret, "<REDACTED>")
        for pattern, repl in _SECRET_PATTERNS:
            out = pattern.sub(repl, out)
        return out

    # -- listeners (optional live UI mirror) ---------------------------------
    def add_listener(self, callback: Callable[[str, str, str, str], None]) -> None:
        with self._lock:
            if callback not in self._listeners:
                self._listeners.append(callback)

    def remove_listener(self, callback: Callable[[str, str, str, str], None]) -> None:
        with self._lock:
            self._listeners = [cb for cb in self._listeners if cb is not callback]

    # -- configuration & session lifecycle -----------------------------------
    def configure(
        self,
        *,
        path: Optional[Path] = None,
        level: Optional[str] = None,
        start_session: bool = False,
        header_lines: Iterable[str] = (),
        app_version: str = "",
        storage_mode: str = "",
    ) -> None:
        with self._lock:
            if path is not None:
                new_path = Path(path)
                if self._path != new_path:
                    self._path = new_path
                    self._session_started = False
            if level is not None:
                self._level = normalize_log_level(level)
            if app_version:
                self._app_version = app_version
            if storage_mode:
                self._storage_mode = storage_mode
        if start_session:
            self.start_session(header_lines=header_lines)

    def set_level(self, new_level: str, *, header_lines: Iterable[str] = ()) -> bool:
        target = normalize_log_level(new_level)
        with self._lock:
            old = self._level
            if target == old:
                return False
            if target == LOG_OFF:
                self._write_entry(LVL_INFO, "log", f"Log level changed: {old} -> {LOG_OFF} (file logging paused)")
                self._level = LOG_OFF
                return True
            self._level = target
            if not self._session_started:
                self._write_session_header(header_lines=header_lines)
            self._write_entry(LVL_INFO, "log", f"Log level changed: {old} -> {target}")
            if target == LOG_ALL and header_lines:
                for line in header_lines:
                    self._write_entry(LVL_DEBUG, "config", str(line))
            return True

    def set_path(self, new_path: Path, *, header_lines: Iterable[str] = ()) -> bool:
        target = Path(new_path)
        with self._lock:
            if self._path == target:
                return False
            old = self._path
            if self._level != LOG_OFF and self._session_started and old is not None:
                self._write_entry(LVL_INFO, "log", f"Log file moved to: {target}")
            self._path = target
            self._session_started = False
            if self._level != LOG_OFF:
                self._write_session_header(header_lines=header_lines)
            return True

    def start_session(self, header_lines: Iterable[str] = ()) -> None:
        with self._lock:
            if self._level == LOG_OFF or self._path is None or self._session_started:
                return
            self._write_session_header(header_lines=header_lines)

    def end_session(self, reason: str = "clean shutdown") -> None:
        with self._lock:
            if self._level == LOG_OFF or not self._session_started:
                return
            self._write_entry(LVL_INFO, "app", f"=== Session end ({reason}) ===")

    def _write_session_header(self, header_lines: Iterable[str] = ()) -> None:
        if self._path is None:
            return
        full_ts, _ = _now_stamps()
        prefix = ""
        try:
            if self._path.is_file() and self._path.stat().st_size > 0:
                extra = "\n" if _needs_leading_newline(self._path) else ""
                prefix = extra + ("\n" * RESTART_BLANK_LINES)
        except OSError:
            prefix = ""

        ver = f" v{self._app_version}" if self._app_version else ""
        os_info = f"{platform.system()} {platform.release()} ({platform.machine()})"
        py_info = platform.python_version()
        frozen = bool(getattr(sys, "frozen", False))
        mode_part = f" (mode={self._storage_mode})" if self._storage_mode else ""

        lines = [
            BANNER_LINE,
            (
                f"{full_ts} [{LVL_INFO:<5}] [app] === Session start: Steam Idle Automation{ver} | "
                f"PID={os.getpid()} | Level={self._level} | OS={os_info} | Python={py_info} | Frozen={frozen} ==="
            ),
            f"{full_ts} [{LVL_INFO:<5}] [app] Log file: {self._path}{mode_part}",
            BANNER_LINE,
        ]
        for extra_line in header_lines:
            redacted = self.redact(str(extra_line))
            lines.append(f"{full_ts} [{LVL_DEBUG:<5}] [config] {redacted}")
        payload = prefix + "\n".join(lines) + "\n"
        self._append_raw(payload)
        self._session_started = True

    # -- size limits ---------------------------------------------------------
    def set_rotation(self, max_mb: Any, keep: Any) -> None:
        """Split the log at ``max_mb`` MB (0 = never) and keep ``keep`` old parts (0 = all of them)."""
        mb = clamp_rotate_mb(max_mb)
        kept = clamp_rotate_keep(keep)
        with self._lock:
            self._rotate_bytes = mb * 1024 * 1024
            self._rotate_keep = kept
            self._rotate_checked = False
            self._writes_since_check = 0

    @property
    def rotate_bytes(self) -> int:
        return self._rotate_bytes

    @property
    def rotate_keep(self) -> int:
        return self._rotate_keep

    def part_paths(self) -> list[Path]:
        """Old parts ``steam_idle.log.1``, ``.2`` … that exist, newest first."""
        if self._path is None:
            return []
        parts: list[tuple[int, Path]] = []
        prefix = self._path.name + "."
        try:
            for entry in self._path.parent.iterdir():
                if entry.name.startswith(prefix) and entry.name[len(prefix):].isdigit():
                    parts.append((int(entry.name[len(prefix):]), entry))
        except OSError:
            return []
        return [path for _, path in sorted(parts)]

    def total_size(self) -> int:
        """Size of the current log plus every old part."""
        total = self.file_size()
        for part in self.part_paths():
            try:
                total += int(part.stat().st_size)
            except OSError:
                pass
        return total

    def _rotate_if_needed(self) -> None:
        """Past the size limit the log becomes ``.1`` (older ones ``.2``, ``.3`` …); parts past the keep limit go."""
        if self._path is None or self._rotate_bytes <= 0:
            return
        self._writes_since_check += 1
        if self._writes_since_check < 200 and self._rotate_checked:
            return
        self._writes_since_check = 0
        self._rotate_checked = True
        try:
            if self._path.stat().st_size < self._rotate_bytes:
                return
        except OSError:
            return
        self._rotate_now()

    def _rotate_now(self) -> None:
        if self._path is None:
            return
        try:
            parts = self.part_paths()
            highest = 0
            for part in parts:
                highest = max(highest, int(part.name.rsplit(".", 1)[1]))
            keep = self._rotate_keep
            for idx in range(highest, 0, -1):
                older = self._path.with_name(f"{self._path.name}.{idx}")
                if not older.exists():
                    continue
                if keep and idx >= keep:
                    older.unlink(missing_ok=True)
                else:
                    os.replace(older, self._path.with_name(f"{self._path.name}.{idx + 1}"))
            os.replace(self._path, self._path.with_name(f"{self._path.name}.1"))
        except OSError:
            pass

    def _append_raw(self, payload: str) -> None:
        if self._path is None:
            return
        self._rotate_if_needed()
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            with open(self._path, "a", encoding="utf-8", errors="replace") as fh:
                fh.write(payload)
                fh.flush()
        except OSError:
            pass

    def _write_entry(self, severity: str, component: str, message: str, exc_text: str = "") -> None:
        full_ts, short_ts = _now_stamps()
        comp = (component or "app").strip() or "app"
        clean_msg = self.redact(str(message)).rstrip("\r\n")
        clean_exc = self.redact(exc_text).rstrip("\r\n") if exc_text else ""

        if self._path is not None:
            if not self._session_started:
                self._write_session_header()
            text_lines = clean_msg.splitlines() or [""]
            formatted = [f"{full_ts} [{severity:<5}] [{comp}] {text_lines[0]}"]
            for cont in text_lines[1:]:
                formatted.append(f"{full_ts} [{severity:<5}] [{comp}]   {cont}")
            if clean_exc:
                for tb_line in clean_exc.splitlines():
                    formatted.append(f"{full_ts} [{severity:<5}] [{comp}]   {tb_line}")
            self._append_raw("\n".join(formatted) + "\n")

        listeners = list(self._listeners)
        for cb in listeners:
            try:
                cb(short_ts, severity, comp, clean_msg + (f"\n{clean_exc}" if clean_exc else ""))
            except Exception:
                pass

    # -- public logging API --------------------------------------------------
    def log(self, severity: str, component: str, message: str, *, exc_info: Any = None) -> None:
        sev = severity.upper()
        if sev == "WARNING":
            sev = LVL_WARN
        if not self.should_log(sev):
            return
        exc_text = ""
        if exc_info is True:
            exc_text = traceback.format_exc()
            if exc_text.strip() == "NoneType: None":
                exc_text = ""
        elif isinstance(exc_info, BaseException):
            exc_text = "".join(traceback.format_exception(type(exc_info), exc_info, exc_info.__traceback__))
        elif isinstance(exc_info, tuple) and len(exc_info) == 3:
            exc_text = "".join(traceback.format_exception(*exc_info))
        with self._lock:
            if not self.should_log(sev):
                return
            self._write_entry(sev, component, message, exc_text=exc_text)

    def debug(self, component: str, message: str) -> None:
        if self._level == LOG_ALL:
            self.log(LVL_DEBUG, component, message)

    def info(self, component: str, message: str) -> None:
        if self._level != LOG_OFF:
            self.log(LVL_INFO, component, message)

    def warn(self, component: str, message: str) -> None:
        if self._level != LOG_OFF:
            self.log(LVL_WARN, component, message)

    def error(self, component: str, message: str, *, exc_info: Any = None) -> None:
        if self._level != LOG_OFF:
            self.log(LVL_ERROR, component, message, exc_info=exc_info)

    def exception(self, component: str, message: str) -> None:
        if self._level != LOG_OFF:
            self.log(LVL_ERROR, component, message, exc_info=True)

    # -- file utilities ------------------------------------------------------
    def file_size(self) -> int:
        with self._lock:
            if self._path is None:
                return 0
            try:
                return int(self._path.stat().st_size)
            except OSError:
                return 0

    def clear_file(self) -> bool:
        with self._lock:
            if self._path is None:
                return False
            try:
                if self._path.is_file():
                    self._path.write_text("", encoding="utf-8")
                for part in self.part_paths():
                    part.unlink(missing_ok=True)
                self._session_started = False
                if self._level != LOG_OFF:
                    self._write_session_header()
                    self._write_entry(LVL_INFO, "log", "Log file cleared by user.")
                return True
            except OSError:
                return False

    # -- crash / uncaught exception hooks ------------------------------------
    def install_exception_hooks(self, tk_root: Any = None) -> None:
        with self._lock:
            if not self._hooks_installed:
                self._orig_sys_excepthook = sys.excepthook

                def _sys_hook(exc_type, exc_value, exc_tb):
                    self.log(LVL_ERROR, "crash", f"Uncaught exception: {exc_value}",
                             exc_info=(exc_type, exc_value, exc_tb))
                    if self._orig_sys_excepthook is not None:
                        self._orig_sys_excepthook(exc_type, exc_value, exc_tb)

                sys.excepthook = _sys_hook

                if hasattr(threading, "excepthook"):
                    self._orig_thread_excepthook = threading.excepthook

                    def _thread_hook(args):
                        name = getattr(getattr(args, "thread", None), "name", "unknown")
                        self.log(
                            LVL_ERROR,
                            "crash",
                            f"Uncaught thread exception in '{name}': {args.exc_value}",
                            exc_info=(args.exc_type, args.exc_value, args.exc_traceback),
                        )
                        if self._orig_thread_excepthook is not None:
                            self._orig_thread_excepthook(args)

                    threading.excepthook = _thread_hook
                self._hooks_installed = True

        if tk_root is not None:
            orig_tk_hook = getattr(tk_root, "report_callback_exception", None)

            def _tk_hook(exc_type, exc_value, exc_tb):
                self.log(LVL_ERROR, "tk", f"Uncaught Tkinter callback exception: {exc_value}",
                         exc_info=(exc_type, exc_value, exc_tb))
                if orig_tk_hook is not None:
                    orig_tk_hook(exc_type, exc_value, exc_tb)

            tk_root.report_callback_exception = _tk_hook


# Global singleton — starts in LOG_OFF so unit tests never touch user log files until App configures it.
_GLOBAL_LOGGER = DebugLogger(path=None, level=LOG_OFF)


def get_logger() -> DebugLogger:
    return _GLOBAL_LOGGER


def is_debug_all() -> bool:
    return _GLOBAL_LOGGER.is_all()


def dlog_debug(component: str, message: str) -> None:
    _GLOBAL_LOGGER.debug(component, message)


def dlog_info(component: str, message: str) -> None:
    _GLOBAL_LOGGER.info(component, message)


def dlog_warn(component: str, message: str) -> None:
    _GLOBAL_LOGGER.warn(component, message)


def dlog_error(component: str, message: str, *, exc_info: Any = None) -> None:
    _GLOBAL_LOGGER.error(component, message, exc_info=exc_info)


def dlog_exc(component: str, message: str) -> None:
    _GLOBAL_LOGGER.exception(component, message)
