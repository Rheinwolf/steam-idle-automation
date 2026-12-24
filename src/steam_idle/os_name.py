"""The operating system in plain words, for the phone app: "Windows 11", "Ubuntu 24.04", "macOS 15.2" (v4.7.9)."""
from __future__ import annotations

import functools
import platform
import sys

WINDOWS_11_BUILD = 22000        # Windows 11 still calls itself version 10.0, only the build number tells
_SERVER = 3                     # product_type of Windows Server
MAX_CHARS = 40


def windows(build: int, product_type: int = 1) -> str:
    if product_type == _SERVER:
        return "Windows Server"
    return "Windows 11" if build >= WINDOWS_11_BUILD else "Windows 10"


def linux(release: dict) -> str:
    name = " ".join(f"{release.get('NAME', '')} {release.get('VERSION_ID', '')}".split())
    return name or "Linux"


def _find() -> str:
    if sys.platform == "win32":
        info = sys.getwindowsversion()
        # platform_version is the real one, build alone can be what an old manifest is told
        return windows(max(info.build, info.platform_version[2]), info.product_type)
    if sys.platform == "darwin":
        return f"macOS {platform.mac_ver()[0]}".strip()
    return linux(platform.freedesktop_os_release())


@functools.lru_cache(maxsize=1)
def os_name() -> str:
    """Never fails; at worst the bare name of the system."""
    try:
        name = _find()
    except Exception:           # e.g. no /etc/os-release
        name = platform.system()
    return "".join(c for c in name if c.isprintable())[:MAX_CHARS].strip()
