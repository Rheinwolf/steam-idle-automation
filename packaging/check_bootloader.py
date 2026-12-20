"""Make sure PyInstaller uses a bootloader WE compiled, not the ready-made one.

Why: the ready-made bootloader from PyPI is byte-for-byte the same in thousands
of malware samples, so Microsoft Defender's machine learning tends to call every
.exe that carries it a "Trojan" (it did so for v3.5.7). The release builds the
bootloader from source (PYINSTALLER_COMPILE_BOOTLOADER=1, pip --no-binary).

This script downloads the official wheel of the SAME PyInstaller version and
fails if the installed Windows bootloaders are identical to the ones in it, so
a silent fallback to the stock bootloader can never slip into a release.

Usage (Windows CI, after installing PyInstaller):  python packaging/check_bootloader.py
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

NAMES = ("run.exe", "runw.exe")


def bootloader_target() -> tuple[str, str]:
    """``(bootloader folder, wheel platform)`` of this machine: x64 or native ARM64 (v3.6.1)."""
    import platform  # noqa: PLC0415

    if platform.machine().strip().lower() in ("arm64", "aarch64"):
        return "Windows-64bit-arm", "win_arm64"
    return "Windows-64bit-intel", "win_amd64"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def installed_bootloaders() -> tuple[str, dict[str, bytes]]:
    import PyInstaller  # noqa: PLC0415 - only needed here

    folder = Path(PyInstaller.__file__).parent / "bootloader" / bootloader_target()[0]
    found = {n: (folder / n).read_bytes() for n in NAMES if (folder / n).is_file()}
    return PyInstaller.__version__, found


def stock_bootloaders(version: str, workdir: Path) -> dict[str, bytes]:
    subprocess.run(
        [sys.executable, "-m", "pip", "download", "--quiet", "--no-deps", "--only-binary", ":all:",
         "--platform", bootloader_target()[1], "--dest", str(workdir), f"pyinstaller=={version}"],
        check=True,
    )
    wheel = next(workdir.glob("pyinstaller-*.whl"))
    out: dict[str, bytes] = {}
    with zipfile.ZipFile(wheel) as zf:
        for n in NAMES:
            member = f"PyInstaller/bootloader/{bootloader_target()[0]}/{n}"
            if member in zf.namelist():
                out[n] = zf.read(member)
    return out


def compare(own: dict[str, bytes], stock: dict[str, bytes]) -> list[str]:
    """Return the names of bootloaders that are still the stock ones (or missing)."""
    bad = []
    for n in NAMES:
        if n not in own:
            bad.append(f"{n} (missing)")
        elif n in stock and sha256(own[n]) == sha256(stock[n]):
            bad.append(n)
    return bad


def main() -> int:
    version, own = installed_bootloaders()
    with tempfile.TemporaryDirectory() as tmp:
        stock = stock_bootloaders(version, Path(tmp))
    for n in NAMES:
        mine = sha256(own[n])[:16] if n in own else "-"
        theirs = sha256(stock[n])[:16] if n in stock else "-"
        print(f"PyInstaller {version} {n}: own {mine}  stock {theirs}")
    bad = compare(own, stock)
    if bad:
        print("ERROR: still the ready-made PyInstaller bootloader: " + ", ".join(bad))
        return 1
    print("OK: self-built bootloader in use")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
