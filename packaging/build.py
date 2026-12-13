"""Build Windows executables: Portable (.exe) and Installer (Setup.exe via Inno Setup).

Usage::

    python packaging/build.py              # build portable + installer (if Inno Setup is found)
    python packaging/build.py --portable   # only portable standalone .exe
    python packaging/build.py --installer  # only onedir + Inno Setup installer
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BUILD = ROOT / "build"
ENTRY = ROOT / "src" / "steam_idle" / "entry.py"
ICON = ROOT / "assets" / "icon.ico"
ISS = ROOT / "packaging" / "installer.iss"

EXCLUDES = [
    "doctest", "unittest", "pydoc", "pydoc_data", "pdb", "test", "idlelib",
    "turtledemo", "turtle", "xmlrpc", "ftplib", "imaplib", "poplib", "smtplib",
    "ensurepip", "venv", "pip", "setuptools", "wheel", "sqlite3",
]


def read_version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def find_iscc() -> Path | None:
    which = shutil.which("iscc") or shutil.which("ISCC")
    if which:
        return Path(which)
    candidates = [
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Inno Setup 6" / "ISCC.exe",
        Path(r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"),
        Path(r"C:\Program Files\Inno Setup 6\ISCC.exe"),
    ]
    for path in candidates:
        if path.is_file():
            return path
    return None


def _pyinstaller_common(version: str) -> list[str]:
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean", "--windowed",
        "--paths", str(ROOT / "src"),
        "--add-data", f"{ICON}{os.pathsep}assets",
        "--icon", str(ICON),
        "--hidden-import", "steam_idle.worker",
        "--hidden-import", "steam_idle.app",
    ]
    for mod in EXCLUDES:
        cmd += ["--exclude-module", mod]
    return cmd


def build_portable(version: str) -> Path:
    name = f"SteamIdleAutomation-v{version}-portable"
    cmd = [
        *_pyinstaller_common(version),
        "--onefile",
        "--name", name,
        "--workpath", str(BUILD / "portable"),
        "--specpath", str(BUILD / "spec"),
        "--distpath", str(DIST),
        str(ENTRY),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    return DIST / f"{name}.exe"


def build_onedir(version: str) -> Path:
    cmd = [
        *_pyinstaller_common(version),
        "--onedir",
        "--name", "SteamIdleAutomation",
        "--workpath", str(BUILD / "onedir"),
        "--specpath", str(BUILD / "spec"),
        "--distpath", str(DIST),
        str(ENTRY),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    return DIST / "SteamIdleAutomation"


def build_installer(version: str, require_iscc: bool = True) -> Path | None:
    iscc = find_iscc()
    if iscc is None:
        if require_iscc:
            raise FileNotFoundError("Inno Setup (ISCC.exe) not found. Install Inno Setup 6 first.")
        print("Inno Setup (ISCC.exe) not found – skipping Setup.exe.")
        return None
    flag = DIST / "installed.flag"
    flag.write_text("installed\n", encoding="utf-8")
    try:
        subprocess.run([str(iscc), f"/DAppVersion={version}", str(ISS)], cwd=ROOT, check=True)
    finally:
        flag.unlink(missing_ok=True)
    return DIST / f"SteamIdleAutomation-v{version}-setup.exe"


def smoke_test(version: str, portable: bool = True, installer: bool = True) -> None:
    """Verify packaged executables dispatch ``--worker`` and stream STATUS lines cleanly."""
    targets: list[tuple[str, Path]] = []
    if portable:
        targets.append(("portable", DIST / f"SteamIdleAutomation-v{version}-portable.exe"))
    if installer:
        targets.append(("onedir", DIST / "SteamIdleAutomation" / "SteamIdleAutomation.exe"))
    for label, exe in targets:
        if not exe.is_file():
            raise FileNotFoundError(f"Expected built executable missing: {exe}")
        for mode, with_appid in (("direct", True), ("relaunch", False)):
            env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
            if with_appid:
                env["SteamAppId"] = "480"
                env["SteamGameId"] = "480"
            else:
                env.pop("SteamAppId", None)
                env.pop("SteamGameId", None)
            proc = subprocess.run(
                [str(exe), "--worker", "--appid", "480", "--minutes", "1", "--dll", r"C:\nonexistent\steam_api64.dll"],
                env=env, capture_output=True, text=True, timeout=60,
            )
            if proc.returncode != 2 or "STATUS starting" not in proc.stdout or "STATUS error" not in proc.stdout:
                raise RuntimeError(
                    f"Smoke test failed for {label} ({mode}): exit={proc.returncode}, "
                    f"stdout={proc.stdout!r}, stderr={proc.stderr!r}"
                )
            print(f"Smoke test OK: {label} ({mode})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Windows portable and installer executables.")
    parser.add_argument("--portable", action="store_true", help="Build portable single-file .exe")
    parser.add_argument("--installer", action="store_true", help="Build onedir bundle and Inno Setup installer")
    parser.add_argument("--smoke-test", action="store_true", help="Smoke-test built executables after building")
    args = parser.parse_args()
    do_portable = args.portable or not args.installer
    do_installer = args.installer or not args.portable

    if not ICON.is_file():
        subprocess.run([sys.executable, str(ROOT / "packaging" / "make_icon.py")], cwd=ROOT, check=True)

    version = read_version()
    DIST.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    if do_portable:
        outputs.append(build_portable(version))
    if do_installer:
        build_onedir(version)
        setup = build_installer(version, require_iscc=True)
        if setup is not None:
            outputs.append(setup)
    if args.smoke_test:
        smoke_test(version, portable=do_portable, installer=do_installer)

    print("\nBuilt artifacts:")
    for path in outputs:
        print(f"  {path}  ({path.stat().st_size / (1024 * 1024):.1f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
