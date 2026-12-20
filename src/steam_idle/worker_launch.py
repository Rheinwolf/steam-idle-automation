"""How the GUI starts a background worker process.

Normally the packaged program starts *itself* again with ``--worker``.

Exception: the native **Windows ARM64** build. Valve only ships the Steam
library (``steam_api64.dll`` / ``steamclient64.dll``) for x64, and an ARM64
process cannot load an x64 DLL. That build therefore carries a small x64
helper, ``steam_worker_x64.exe``, which Windows runs in its x64 emulation
(just like Steam itself on ARM laptops). The window stays native ARM64.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

X64_WORKER_NAME = "steam_worker_x64.exe"


def bundled_x64_worker() -> Optional[Path]:
    """Path of the bundled x64 helper, or ``None`` (every build except Windows ARM64)."""
    if sys.platform != "win32" or not getattr(sys, "frozen", False):
        return None
    for base in (getattr(sys, "_MEIPASS", None), Path(sys.executable).resolve().parent):
        if base:
            candidate = Path(base) / X64_WORKER_NAME
            if candidate.is_file():
                return candidate
    return None


def worker_prefix(frozen: Optional[bool] = None) -> list[str]:
    """Command start for a worker process; the worker's own arguments follow."""
    is_exe = bool(getattr(sys, "frozen", False)) if frozen is None else frozen
    if not is_exe:
        return [sys.executable, "-m", "steam_idle.worker"]
    helper = bundled_x64_worker()  # None unless this really is the frozen ARM64 build
    if helper is not None:
        return [str(helper), "--worker"]
    return [sys.executable, "--worker"]
