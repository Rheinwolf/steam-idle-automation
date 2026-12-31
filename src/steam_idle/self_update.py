"""Built-in updater: swap the program files without a Setup (v1.2.5).

The update file is ``…-windows-<arch>-Update.zip``: the finished program
folder (what the Setup copies), one per edition and Windows architecture.

How the swap works, in one picture: you cannot take the engine out of a car
that is driving, but you can park the new engine next to it, write "old" on
the running one and point the ignition at the new one. Windows behaves the
same way: a running ``.exe`` or ``.dll`` cannot be overwritten or deleted, but
it CAN be renamed. So every file that is in use (by this window or by the
idle workers that keep running) is renamed to ``<name>.sia-old`` and the new
file takes its place. The next start sweeps the ``.sia-old`` files away once
nothing uses them any more.

Three kinds of copies:

* **folder** – an installed copy (Setup) or a copy that already is a plain
  program folder: the files are swapped in place.
* **onefile** – a single Portable ``.exe``: the update is unpacked into a program folder next to it
  (``Steam Idle Automation``); from then on that folder is the copy and later updates swap
  it in place. Fun fact: a folder copy starts faster, because a one-file ``.exe`` unpacks itself
  into a temp folder at every start. An all-users installation (Program Files) is locked for normal
  programs: since v1.5.0 the program starts itself once more with admin rights (one Windows
  question), and that helper swaps the files (``--apply-update``).
* **source** – running from the source code (``python -m steam_idle.entry``): no swap, the
  release page opens instead.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import zipfile
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Callable, Optional

from . import language_files, start_menu

OLD_SUFFIX = ".sia-old"
STAGE_DIR_NAME = ".sia-update"
FOLDER_NAME = "Steam Idle Automation"   # program folder made from a one-file Portable (until v2.7.0 "… (Python)")
APP_EXE_NAME = "SteamIdleAutomation.exe"         # name inside the program folder (Setup + Update.zip)
UNINSTALL_KEY = "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}_is1"  # packaging/installer.iss
LEFTOVER_FILE_NAME = "update_leftovers_python.json"
MAX_ZIP_FILES = 20000
MAX_UNPACKED_BYTES = 2 * 1024 ** 3

KIND_FOLDER = "folder"
KIND_ONEFILE = "onefile"
KIND_SOURCE = "source"


class SelfUpdateError(RuntimeError):
    """The update could not be applied; the old program stays as it was."""


@dataclass
class CopyInfo:
    kind: str
    exe: Optional[Path]       # the program file that is running now
    folder: Optional[Path]    # the program folder the update goes into

    @property
    def can_swap(self) -> bool:
        return self.kind in (KIND_FOLDER, KIND_ONEFILE) and self.folder is not None


WRITE_PROBE_TRIES = 5  # folder_writable: a few random names, never thousands


def detect_copy(frozen: Optional[bool] = None, executable: Optional[str] = None,
                meipass: Optional[str] = None) -> CopyInfo:
    """Which kind of copy is running (see the module text)."""
    is_frozen = bool(getattr(sys, "frozen", False)) if frozen is None else frozen
    if not is_frozen:
        return CopyInfo(KIND_SOURCE, None, None)
    exe = Path(executable or sys.executable).resolve()
    base = meipass if meipass is not None else getattr(sys, "_MEIPASS", None)
    if base:
        try:
            Path(base).resolve().relative_to(exe.parent)
            return CopyInfo(KIND_FOLDER, exe, exe.parent)  # onedir: _internal sits next to the exe
        except ValueError:
            pass
        return CopyInfo(KIND_ONEFILE, exe, exe.parent / FOLDER_NAME)
    return CopyInfo(KIND_FOLDER, exe, exe.parent)


def data_next_to(data_dir: Path, folder: Path) -> bool:
    """True when the data folder is ``folder`` or inside it (storage mode "next to the program")."""
    try:
        Path(data_dir).resolve().relative_to(Path(folder).resolve())
        return True
    except (ValueError, OSError):
        return False


def folder_writable(folder: Path) -> bool:
    """Can this program write into ``folder``? (an all-users Setup in Program Files: no)

    v1.4.4: one plain probe file instead of ``tempfile.mkstemp``. On Windows
    ``mkstemp`` reads "access denied" as "that name is probably a folder" and
    simply tries the next random name – up to 2,147,483,647 times, because
    ``os.access`` only looks at the read-only flag and says "writable" for
    Program Files. Like a key that does not fit and someone who tries the
    same door two billion times: the window froze for hours on "Check for
    updates" with an all-users installation.
    """
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        return False
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    for _ in range(WRITE_PROBE_TRIES):
        probe = folder / f".sia-write-test-{os.getpid()}-{secrets.token_hex(4)}"
        try:
            fd = os.open(probe, flags, 0o600)
        except FileExistsError:
            continue  # a leftover with the same random name: try another one
        except OSError:
            return False  # access denied (or anything else): not writable, answer at once
        os.close(fd)
        try:
            os.unlink(probe)
        except OSError:
            pass
        return True
    return False


# -- unpacking -------------------------------------------------------------------

def _safe_member(name: str) -> Optional[PurePosixPath]:
    path = PurePosixPath(name.replace("\\", "/"))
    if not path.parts or path.is_absolute() or any(p in ("..", "") for p in path.parts) \
            or ":" in path.parts[0]:
        return None
    return path


def unpack_zip(zip_path: Path, target: Path, exe_name: str = APP_EXE_NAME) -> Path:
    """Unpacks the update into ``target`` (made empty first) and returns the program root.

    Refuses names that would leave the folder, absurd sizes and a zip without
    the program file. When everything sits in one top folder, that folder is
    the root.
    """
    if target.exists():
        shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    try:
        with zipfile.ZipFile(zip_path) as zf:
            infos = zf.infolist()
            if len(infos) > MAX_ZIP_FILES:
                raise SelfUpdateError("the update file has too many entries")
            if sum(max(0, i.file_size) for i in infos) > MAX_UNPACKED_BYTES:
                raise SelfUpdateError("the update file is too large")
            for info in infos:
                rel = _safe_member(info.filename)
                if rel is None:
                    raise SelfUpdateError(f"unsafe name in the update file: {info.filename!r}")
                dest = target.joinpath(*rel.parts)
                if info.is_dir():
                    dest.mkdir(parents=True, exist_ok=True)
                    continue
                dest.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(info) as src, open(dest, "wb") as out:
                    shutil.copyfileobj(src, out, 1024 * 1024)
    except zipfile.BadZipFile as exc:
        raise SelfUpdateError(f"the update file is damaged: {exc}") from exc
    root = target
    entries = [p for p in target.iterdir()]
    if len(entries) == 1 and entries[0].is_dir() and not (target / exe_name).is_file():
        root = entries[0]
    if not (root / exe_name).is_file():
        raise SelfUpdateError(f"{exe_name} is missing in the update file")
    return root


# -- swapping ----------------------------------------------------------------------

def _free_old_name(path: Path) -> Path:
    candidate = path.with_name(path.name + OLD_SUFFIX)
    n = 1
    while candidate.exists():
        try:
            candidate.unlink()  # an older leftover that is no longer in use
            break
        except OSError:
            n += 1
            candidate = path.with_name(f"{path.name}{OLD_SUFFIX}{n}")
    return candidate


def unwanted_languages(new_root: Path, folder: Path) -> list[str]:
    """Language files of the new version that this program folder does not have, because somebody left them out.

    A folder from before v3.6.0 has no ``languages`` yet: it gets all of them, so nobody loses a language.
    A dialect that is new in this version comes along (v3.6.9): the Setup does not ask about them.
    """
    new, here = new_root / language_files.FOLDER, folder / language_files.FOLDER
    if not new.is_dir() or not here.is_dir():
        return []
    known = _offered(folder)
    return [f"{language_files.FOLDER}/{path.name}" for path in sorted(new.glob("*.json"))
            if path.stem != language_files.RESERVE and not (here / path.name).exists() and (path.stem in known or not _is_dialect(path))]


def _offered(folder: Path) -> set[str]:
    """The languages that the program in ``folder`` knows, installed or not."""
    for inside in (folder / "_internal", folder):
        try:
            rows = json.loads((inside / language_files.FOLDER / language_files.OFFERS).read_text(encoding="utf-8"))["languages"]
            return {str(row["code"]) for row in rows}
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return set()


def _is_dialect(path: Path) -> bool:
    try:
        return bool(language_files.language_of(path.stem, language_files.head(path)).dialect_of)
    except (OSError, ValueError, KeyError, TypeError):
        return False


def swap_tree(new_root: Path, folder: Path, keep: tuple[str, ...] = ("installed.flag",),
              replace: Callable[[Path, Path], None] = os.replace) -> int:
    """Moves every file of ``new_root`` into ``folder``; returns how many files changed.

    A file in use is renamed to ``<name>.sia-old`` first. If anything fails,
    every step done so far is undone, so the old program is left complete.
    ``new_root`` has to be on the same drive as ``folder`` (see :func:`stage_dir`).
    A language that was left out stays out (v3.6.0, :func:`unwanted_languages`).
    """
    keep = (*keep, *unwanted_languages(new_root, folder))
    # (destination, renamed old file or None, new file moved in yet?)
    journal: list[tuple[Path, Optional[Path], bool]] = []
    files = sorted(p for p in new_root.rglob("*") if p.is_file())
    try:
        for src in files:
            rel = src.relative_to(new_root)
            if rel.as_posix() in keep:
                continue
            dest = folder / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            backup: Optional[Path] = None
            if dest.exists():
                backup = _free_old_name(dest)
                replace(dest, backup)  # allowed even while the file runs
                journal.append((dest, backup, False))
            replace(src, dest)
            if backup is not None:
                journal.pop()
            journal.append((dest, backup, True))
    except OSError as exc:
        for dest, backup, moved in reversed(journal):
            try:
                if backup is not None:
                    replace(backup, dest)  # replaces the new file when it is already in
                elif moved:
                    dest.unlink()
            except OSError:
                pass
        raise SelfUpdateError(f"could not replace the program files: {exc}") from exc
    return len(journal)


def stage_dir(folder: Path) -> Path:
    """Where the update is unpacked: inside the program folder, so the swap is a rename."""
    return folder / STAGE_DIR_NAME


def sweep_leftovers(folder: Path) -> int:
    """Deletes ``*.sia-old`` files nobody uses any more and the unpack folder; returns the count."""
    removed = 0
    if not folder.is_dir():
        return 0
    shutil.rmtree(stage_dir(folder), ignore_errors=True)
    for path in folder.rglob(f"*{OLD_SUFFIX}*"):
        if path.is_file() and OLD_SUFFIX in path.name:
            try:
                path.unlink()
                removed += 1
            except OSError:
                pass  # still in use (a worker of the old version), next start
    return removed


def install(zip_path: Path, info: CopyInfo, exe_name: str = APP_EXE_NAME) -> Path:
    """Puts the new version in place and returns the program file to start."""
    if not info.can_swap or info.folder is None:
        raise SelfUpdateError("this copy cannot update itself")
    folder = info.folder
    if not folder_writable(folder):
        raise SelfUpdateError(f"no write access to {folder}")
    root = unpack_zip(zip_path, stage_dir(folder), exe_name)
    try:
        swap_tree(root, folder)
    finally:
        shutil.rmtree(stage_dir(folder), ignore_errors=True)
    return folder / exe_name


# -- all-users installation: one Windows question instead of a Setup (v1.5.0) ------

APPLY_FLAG = "--apply-update"
STAGE_ZIP_NAME = ".sia-update.zip"
HELPER_TIMEOUT_MS = 15 * 60 * 1000
# Exit codes of the helper (it has no window and nobody reads its output).
HELPER_OK = 0
HELPER_BAD_CALL = 20
HELPER_CHECKSUM = 21
HELPER_FAILED = 22
HELPER_ERRORS = {
    HELPER_BAD_CALL: "the update helper was called with wrong values",
    HELPER_CHECKSUM: "the update file is damaged or was changed (checksum)",
    HELPER_FAILED: "the program files could not be replaced",
}
_ERROR_CANCELLED = 1223  # the person said "No" to the Windows question


class ElevationDeclined(SelfUpdateError):
    """Windows asked for permission and the answer was no; nothing has changed."""


def needs_elevation(info: CopyInfo) -> bool:
    """True for a program folder only an administrator may change (all-users Setup)."""
    return info.kind == KIND_FOLDER and info.folder is not None and not folder_writable(info.folder)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def helper_arguments(zip_path: Path, sha256: str, version: str) -> list[str]:
    return [APPLY_FLAG, str(zip_path), sha256, version]


def install_elevated(zip_path: Path, info: CopyInfo, version: str, sha256: str = "",
                     run: Optional[Callable[[Path, list[str]], int]] = None) -> Path:
    """Like :func:`install`, but the swap runs in a copy of this program with admin rights.

    Blocks until the person has answered Windows and the files are swapped:
    call it from a background thread.
    """
    if info.kind != KIND_FOLDER or info.folder is None or info.exe is None:
        raise SelfUpdateError("this copy cannot update itself")
    code = (run or _run_as_admin)(info.exe, helper_arguments(zip_path, sha256 or file_sha256(zip_path), version))
    if code != HELPER_OK:
        raise SelfUpdateError(HELPER_ERRORS.get(code, f"the update helper ended with code {code}"))
    return info.folder / APP_EXE_NAME


def _run_as_admin(exe: Path, args: list[str]) -> int:
    """Starts ``exe`` with admin rights (Windows asks once), waits and returns its exit code."""
    import ctypes
    from ctypes import wintypes

    class ShellExecuteInfo(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.DWORD), ("fMask", wintypes.ULONG), ("hwnd", wintypes.HWND),
                    ("lpVerb", wintypes.LPCWSTR), ("lpFile", wintypes.LPCWSTR),
                    ("lpParameters", wintypes.LPCWSTR), ("lpDirectory", wintypes.LPCWSTR),
                    ("nShow", ctypes.c_int), ("hInstApp", wintypes.HINSTANCE), ("lpIDList", ctypes.c_void_p),
                    ("lpClass", wintypes.LPCWSTR), ("hkeyClass", wintypes.HKEY), ("dwHotKey", wintypes.DWORD),
                    ("hIcon", wintypes.HANDLE), ("hProcess", wintypes.HANDLE)]

    shell32 = ctypes.WinDLL("shell32", use_last_error=True)      # type: ignore[attr-defined]
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)    # type: ignore[attr-defined]
    shell32.ShellExecuteExW.argtypes = [ctypes.POINTER(ShellExecuteInfo)]
    shell32.ShellExecuteExW.restype = wintypes.BOOL
    kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel32.WaitForSingleObject.restype = wintypes.DWORD
    kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    ctypes.windll.ole32.CoInitializeEx(None, 0x2 | 0x4)  # ShellExecuteEx wants COM on its thread
    info = ShellExecuteInfo()
    info.cbSize = ctypes.sizeof(info)
    info.fMask = 0x00000040 | 0x00000100  # SEE_MASK_NOCLOSEPROCESS | SEE_MASK_NOASYNC
    info.lpVerb = "runas"
    info.lpFile = str(exe)
    info.lpParameters = subprocess.list2cmdline(args)
    info.lpDirectory = str(exe.parent)
    info.nShow = 0
    if not shell32.ShellExecuteExW(ctypes.byref(info)):
        err = ctypes.get_last_error()  # type: ignore[attr-defined]
        if err == _ERROR_CANCELLED:
            raise ElevationDeclined("permission was declined")
        raise SelfUpdateError(f"Windows error {err}")
    try:
        if kernel32.WaitForSingleObject(info.hProcess, HELPER_TIMEOUT_MS) != 0:
            raise SelfUpdateError("the update helper did not finish in time")
        code = wintypes.DWORD()
        if not kernel32.GetExitCodeProcess(info.hProcess, ctypes.byref(code)):
            raise SelfUpdateError("the update helper gave no answer")
        return int(code.value)
    finally:
        kernel32.CloseHandle(info.hProcess)


def _downloaded_zip(path: str) -> str:
    """The update file as a real path in a temp or user folder, else :class:`SelfUpdateError`.

    The admin rights must not be usable to open just any file (another
    program's folder, a network share). The user folders count as a whole:
    whoever answers Windows with another account has another temp folder.
    """
    real = os.path.realpath(path)
    for allowed in (tempfile.gettempdir(), os.path.dirname(os.path.expanduser("~"))):
        root = os.path.realpath(allowed)
        if real.startswith(root + os.sep):
            return real
    raise SelfUpdateError("the update file is not in a temp or user folder")


def helper_main(argv: list[str], info: Optional[CopyInfo] = None) -> int:
    """The part with admin rights: ``<zip> <sha256> <version>`` → exit code.

    It only ever changes the folder its own program file is in (never a path
    from the command line). The zip lies in a folder every program of the user
    can write to, so it is copied into the locked program folder first and the
    checksum is taken from that copy: what was checked is what gets unpacked.
    """
    info = info or detect_copy()
    if len(argv) != 3 or info.kind != KIND_FOLDER or info.folder is None:
        return HELPER_BAD_CALL
    source, expected, version = argv[0], argv[1].strip().lower(), argv[2]
    if not re.fullmatch(r"[0-9a-f]{64}", expected) or not re.fullmatch(r"\d{1,4}\.\d{1,4}\.\d{1,4}", version):
        return HELPER_BAD_CALL
    if sys.platform == "win32":  # load everything now: after the swap this .exe is no longer the running one
        import ctypes  # noqa: F401
        import winreg  # noqa: F401
    folder = info.folder
    sweep_leftovers(folder)  # the normal program may not delete here
    copy = folder / STAGE_ZIP_NAME
    try:
        shutil.copyfile(_downloaded_zip(source), copy)
        if not hmac.compare_digest(file_sha256(copy), expected):
            return HELPER_CHECKSUM
        install(copy, info)
    except (SelfUpdateError, OSError):
        return HELPER_FAILED
    finally:
        try:
            copy.unlink()
        except OSError:
            pass
    _delete_leftovers_at_restart(folder)
    _register_version(folder, version)
    start_menu.tidy(folder)     # v2.7.0
    return HELPER_OK


def _delete_leftovers_at_restart(folder: Path) -> None:
    """Files still in use: Windows deletes them at its next restart."""
    if sys.platform != "win32":
        return
    import ctypes
    for path in folder.rglob(f"*{OLD_SUFFIX}*"):
        if path.is_file():
            ctypes.windll.kernel32.MoveFileExW(str(path), None, 0x4)  # MOVEFILE_DELAY_UNTIL_REBOOT


def _register_version(folder: Path, version: str) -> None:
    """Keeps "Apps & Features" (and the next Setup) informed about the installed version."""
    if sys.platform != "win32":
        return
    import winreg
    root = r"Software\Microsoft\Windows\CurrentVersion\Uninstall"
    key_name = root + "\\" + UNINSTALL_KEY
    for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
        try:
            with winreg.OpenKey(hive, key_name, 0,
                                winreg.KEY_READ | winreg.KEY_SET_VALUE | winreg.KEY_WOW64_64KEY) as key:
                where = str(winreg.QueryValueEx(key, "InstallLocation")[0])
                if os.path.normcase(os.path.normpath(where)) != os.path.normcase(os.path.normpath(str(folder))):
                    continue
                old = str(winreg.QueryValueEx(key, "DisplayVersion")[0])
                name = str(winreg.QueryValueEx(key, "DisplayName")[0])
                winreg.SetValueEx(key, "DisplayVersion", 0, winreg.REG_SZ, version)
                if old and name.endswith(" " + old):
                    winreg.SetValueEx(key, "DisplayName", 0, winreg.REG_SZ, name[:-len(old)] + version)
        except OSError:
            continue


def restart_command(new_exe: Path, old_pid: int, replaced_onefile: Optional[Path] = None) -> list[str]:
    cmd = [str(new_exe), "--after-update", str(old_pid)]
    if replaced_onefile is not None:
        cmd += ["--replaced-onefile", str(replaced_onefile)]
    return cmd


def launch(cmd: list[str]) -> None:
    """Starts the new version on its own (it outlives this window)."""
    kwargs: dict = {"close_fds": True, "cwd": str(Path(cmd[0]).parent),
                    "stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if sys.platform == "win32":
        kwargs["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    env = dict(os.environ)
    for key in ("_MEIPASS2", "_PYI_APPLICATION_HOME_DIR", "_PYI_ARCHIVE_FILE", "_PYI_PARENT_PROCESS_LEVEL"):
        env.pop(key, None)  # the new program must not think it is a child of this one-file program
    subprocess.Popen(cmd, env=env, **kwargs)


def parse_after_update(argv: list[str]) -> tuple[Optional[int], Optional[Path]]:
    """``--after-update <old pid> [--replaced-onefile <path>]`` → (old pid, old one-file path)."""
    old_pid: Optional[int] = None
    replaced: Optional[Path] = None
    for i, arg in enumerate(argv):
        if arg == "--after-update" and i + 1 < len(argv):
            try:
                old_pid = int(argv[i + 1])
            except ValueError:
                old_pid = 0
        elif arg == "--replaced-onefile" and i + 1 < len(argv):
            replaced = Path(argv[i + 1])
    return old_pid, replaced


def is_old_onefile(path: Path) -> bool:
    """Only an old Portable of this program may be deleted after the update."""
    name = path.name.lower()
    return path.suffix.lower() == ".exe" and name.startswith("steamidleautomation") and "portable" in name


def old_onefile_beside(path: str | os.PathLike, exe: str | os.PathLike) -> Optional[Path]:
    """The old Portable, but only when it sits right next to this program's folder.

    After the first update the program runs from ``<dir>/Steam Idle Automation/``
    and the old Portable is ``<dir>/SteamIdleAutomation-…-Portable.exe``; any other
    path (from the command line or the leftover list) is never deleted.
    """
    root = os.path.realpath(os.path.dirname(os.path.dirname(os.path.realpath(os.fspath(exe)))))
    real = os.path.realpath(os.fspath(path))
    if not real.startswith(root + os.sep) or os.path.dirname(real) != root:
        return None
    return Path(real) if is_old_onefile(Path(real)) else None
