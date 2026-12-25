"""One question instead of one per update: the all-users installation updates itself (v4.2.0).

Program Files is locked, so every update there needs a "Yes" to Windows. That is fine for a click
on "Update now" and useless for an update at night. With the owner's permission (one Windows
question, in the settings, can be taken back) the program leaves a key with the janitor: a task in
the Windows Task Scheduler that runs this very program as ``--update-task`` with system rights.

What keeps that key safe:

* The task takes **no input at all**: no path, no version, no file somebody else could have placed.
  It asks GitHub itself, takes only the newest finished release of this program, only if it is newer
  than what is installed, and only with the SHA-256 checksum GitHub states for the file.
* It only exists for a copy inside Program Files, where normal programs cannot change the program
  file the task starts, and it only changes the folder that file is in.
* Signed-in people may start and read the task, only administrators may change it.

If old names still hang in the Start menu (v5.0.8), a run of the task changes those and nothing else, so
the window can ask for it without setting off an update.

The window starts the task, waits for the small result file in the program folder and restarts
without admin rights as always. The uninstaller removes the task.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Callable, Optional
from xml.sax.saxutils import escape

from . import self_update, start_menu, updater
from .self_update import (HELPER_BAD_CALL, HELPER_FAILED, HELPER_OK, KIND_FOLDER, CopyInfo, SelfUpdateError)

TASK_NAME = r"\Steam Idle Automation\Update Python"     # packaging/installer.iss deletes it
SET_FLAG = "--update-permission"    # on | off, with admin rights
TASK_FLAG = "--update-task"         # what the task runs
RESULT_NAME = ".sia-update-result.json"
TASK_XML_NAME = ".sia-update-task.xml"
NOTHING_NEW = 30
NAMES_DONE = 31         # v5.0.8: old shortcut names were changed, nothing else was done
WAIT_SECONDS = 20 * 60
# Administrators and Windows itself: everything. Signed-in people: read and start.
SECURITY = "D:P(A;;FA;;;BA)(A;;FA;;;SY)(A;;GRGX;;;IU)"


# -- where it is allowed -------------------------------------------------------------------
def program_files() -> list[str]:
    """From the part of the registry only administrators can change, never from the environment."""
    if sys.platform != "win32":
        return []
    import winreg
    out = []
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion", 0,
                        winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
        for name in ("ProgramFilesDir", "ProgramFilesDir (x86)"):
            try:
                out.append(str(winreg.QueryValueEx(key, name)[0]))
            except OSError:
                pass
    return out


def protected(copy: CopyInfo, roots: Optional[list[str]] = None) -> bool:
    """Is this copy a program folder inside Program Files?"""
    if copy.kind != KIND_FOLDER or copy.folder is None or copy.exe is None:
        return False
    here = os.path.normcase(os.path.realpath(copy.folder))
    try:
        found = program_files() if roots is None else roots
    except OSError:
        return False
    return any(root and here.startswith(os.path.normcase(os.path.realpath(root)) + os.sep) for root in found)


def _schtasks(*args: str) -> subprocess.CompletedProcess:
    import ctypes
    buffer = ctypes.create_unicode_buffer(300)      # the environment could name another folder
    ctypes.windll.kernel32.GetSystemDirectoryW(buffer, 300)  # type: ignore[attr-defined]
    return subprocess.run([os.path.join(buffer.value, "schtasks.exe"), *args], capture_output=True, timeout=60,
                          stdin=subprocess.DEVNULL, creationflags=0x08000000)     # CREATE_NO_WINDOW


# -- the window's side ------------------------------------------------------------------------
def granted(copy: Optional[CopyInfo] = None, run: Optional[Callable[..., subprocess.CompletedProcess]] = None) -> bool:
    """Is the task there, and does it start this copy? Asks Windows: not on the window's thread."""
    copy = copy or self_update.detect_copy()
    if copy.exe is None or (sys.platform != "win32" and run is None):
        return False
    try:
        answer = (run or _schtasks)("/Query", "/TN", TASK_NAME, "/XML")
    except (OSError, subprocess.SubprocessError):
        return False
    if answer.returncode:
        return False
    raw = answer.stdout
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "mbcs" if sys.platform == "win32" else "utf-8",
                      errors="replace").replace("\x00", "")
    return escape(str(copy.exe)).casefold() in text.casefold()


def ask(on: bool, copy: Optional[CopyInfo] = None, run: Optional[Callable[[Path, list[str]], int]] = None) -> None:
    """Give or take back the permission; Windows asks once. Raises when nothing has changed."""
    copy = copy or self_update.detect_copy()
    if copy.exe is None or not protected(copy):
        raise SelfUpdateError("this copy does not need the permission")
    code = (run or self_update._run_as_admin)(copy.exe, [SET_FLAG, "on" if on else "off"])
    if code != HELPER_OK:
        raise SelfUpdateError(f"Windows did not accept the task (code {code})")


def read_result(folder: Path) -> dict:
    try:
        data = json.loads((folder / RESULT_NAME).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def run_task(copy: CopyInfo, *, start: Optional[Callable[[], bool]] = None,
             sleep: Callable[[float], None] = time.sleep, clock: Callable[[], float] = time.monotonic) -> dict:
    """Start the task and wait for its answer."""
    assert copy.folder is not None
    before = read_result(copy.folder)
    if not (start or (lambda: _schtasks("/Run", "/TN", TASK_NAME).returncode == 0))():
        raise SelfUpdateError("Windows did not start the update task")
    deadline = clock() + WAIT_SECONDS
    while (result := read_result(copy.folder)) == before or not result:
        if clock() > deadline:
            raise SelfUpdateError("the update task did not finish in time")
        sleep(0.5)
    return result


def tidy_names(copy: CopyInfo, run: Callable[[CopyInfo], dict] = run_task) -> bool:
    """All-users installation: let the task change the old shortcut names. Only if there are any."""
    return bool(start_menu.outdated(copy.folder)) and granted(copy) and run(copy).get("code") == NAMES_DONE


def install(copy: CopyInfo, version: str, *, start: Optional[Callable[[], bool]] = None,
            sleep: Callable[[float], None] = time.sleep, clock: Callable[[], float] = time.monotonic) -> Path:
    """Let the task put the newest version in place; returns the program file to start."""
    assert copy.folder is not None
    result = run_task(copy, start=start, sleep=sleep, clock=clock)
    if result.get("code") == NAMES_DONE:        # it was busy with the names: now the update
        result = run_task(copy, start=start, sleep=sleep, clock=clock)
    if result.get("code") != HELPER_OK:
        raise SelfUpdateError(f"the update task ended with code {result.get('code')} ({result.get('detail') or '-'})")
    if updater.parse_version(str(result.get("version"))) < updater.parse_version(version):
        raise SelfUpdateError(f"the update task installed {result.get('version')} instead of {version}")
    return copy.folder / self_update.APP_EXE_NAME


# -- the side with admin rights ------------------------------------------------------------------
def task_xml(exe: Path) -> str:
    return f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>Installs new versions of Steam Idle Automation (Python) in this program folder. Started by the program, see its settings.</Description>
    <URI>{escape(TASK_NAME)}</URI>
    <SecurityDescriptor>{SECURITY}</SecurityDescriptor>
  </RegistrationInfo>
  <Principals><Principal id="Author"><UserId>S-1-5-18</UserId><RunLevel>HighestAvailable</RunLevel></Principal></Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <ExecutionTimeLimit>PT20M</ExecutionTimeLimit>
  </Settings>
  <Actions Context="Author"><Exec><Command>{escape(str(exe))}</Command><Arguments>{TASK_FLAG}</Arguments></Exec></Actions>
</Task>
"""


def set_main(argv: list[str], copy: Optional[CopyInfo] = None, roots: Optional[list[str]] = None,
             run: Optional[Callable[..., subprocess.CompletedProcess]] = None) -> int:
    """``on`` or ``off`` → exit code."""
    copy, run = copy or self_update.detect_copy(), run or _schtasks
    if argv not in (["on"], ["off"]) or copy.exe is None or copy.folder is None:
        return HELPER_BAD_CALL
    if argv == ["off"]:
        return HELPER_OK if run("/Delete", "/TN", TASK_NAME, "/F").returncode == 0 else HELPER_FAILED
    if not protected(copy, roots):
        return HELPER_BAD_CALL
    xml = copy.folder / TASK_XML_NAME       # in the locked folder: nobody can change it on the way
    try:
        xml.write_text(task_xml(copy.exe), encoding="utf-16")
        return HELPER_OK if run("/Create", "/TN", TASK_NAME, "/XML", str(xml), "/F").returncode == 0 else HELPER_FAILED
    finally:
        xml.unlink(missing_ok=True)


def task_main(copy: Optional[CopyInfo] = None, roots: Optional[list[str]] = None,
              look: Callable[..., updater.Look] = updater.look, get: Callable[..., Path] = updater.download) -> int:
    """The task itself: newest finished release, checked, swapped in; the answer goes into the result file."""
    copy = copy or self_update.detect_copy()
    if not protected(copy, roots) or copy.folder is None:
        return HELPER_BAD_CALL
    code, version, detail = HELPER_FAILED, "", ""
    try:
        tidied = start_menu.tidy(copy.folder)
        offer = None if tidied else look(
            lambda r: (file := r.asset_for("Update")) is not None and file[0] in r.digests).offer
        if offer is None:
            code = NAMES_DONE if tidied else NOTHING_NEW
        else:
            name, url = offer.asset_for("Update")
            version, digest = offer.version, offer.digests[name]
            path = get(url, name, sha256=digest)
            try:
                code = self_update.helper_main([str(path), digest, version], copy)
            finally:
                shutil.rmtree(path.parent, ignore_errors=True)
    except Exception as exc:  # noqa: BLE001 - the window tells about it
        detail = re.sub(r"\s+", " ", f"{type(exc).__name__}: {exc}")[:300]
    data = json.dumps({"code": code, "detail": detail, "time": time.time(), "version": version}, sort_keys=True)
    target = copy.folder / RESULT_NAME
    part = target.with_name(RESULT_NAME + ".part")
    part.write_text(data, encoding="utf-8")
    os.replace(part, target)
    return code
