"""Cross-platform builder for Steam Idle Automation release packages.

Builds native standalone packages for whichever OS it runs on:
  * **Windows:** Portable ``.exe`` + Inno Setup ``-setup.exe``
  * **macOS (Apple Silicon ARM64 / Intel):** ``SteamIdleAutomation.app`` bundle
    (ad-hoc signed) packaged inside ``SteamIdleAutomation-v<V>-macos-<arch>.dmg``
    + Portable ``…-macos-<arch>-Portable.zip`` (the same ``.app``, just zipped)
  * **Linux (x86_64 / ARM64):** Portable ``.AppImage`` (one file, needs
    ``appimagetool`` on PATH) + ``.tar.gz`` (with
    ``install.sh``, ``uninstall.sh`` and ``.desktop`` entry) + Debian/Ubuntu ``.deb``

Usage::

    python packaging/build.py --smoke-test       # build all formats for current OS + smoke-test
    python packaging/build.py --portable         # Windows: portable .exe / macOS: .zip / Linux: .AppImage + .tar.gz
    python packaging/build.py --installer        # Windows: setup.exe / macOS: .dmg / Linux: .deb
"""

from __future__ import annotations

import argparse
import json
import importlib.util
import os
import platform
import plistlib
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))

import languages  # noqa: E402 - the language files, packaging/languages.py
import licences  # noqa: E402 - the licence texts, packaging/licences.py

DIST = ROOT / "dist"
BUILD = ROOT / "build"
ENTRY = ROOT / "src" / "steam_idle" / "entry.py"
WORKER_ENTRY = ROOT / "packaging" / "worker_entry.py"
X64_WORKER_NAME = "steam_worker_x64.exe"  # same name as steam_idle.worker_launch.X64_WORKER_NAME
# Windows ARM64 only: the x64 helper built by the x64 job is put here (fixed place, see --with-x64-worker)
X64_WORKER_DROP = ROOT / "x64worker" / X64_WORKER_NAME
_X64_WORKER: Path | None = None
ICON_ICO = ROOT / "assets" / "icon.ico"
ICON_PNG = ROOT / "assets" / "icon.png"
REMOTE_WEB = ROOT / "src" / "steam_idle" / "remote_web" / "index.html"
ICON_ICNS = ROOT / "assets" / "icon.icns"
KNOT = ROOT / "assets" / "knot"
WIKI = ROOT / "docs" / "wiki"
GAME_CHEATS = ROOT / "src" / "steam_idle" / "game_cheats.json"
PLAYTIME_NET = ROOT / "src" / "steam_idle" / "playtime_net.json"
FONTS = ROOT / "fonts"
RELAY_WORKER = ROOT / "src" / "steam_idle" / "relay_worker.js"
ISS = ROOT / "packaging" / "installer.iss"
MACOS_BUNDLE_ID = "io.github.rheinwolf.steam-idle-automation"

EXCLUDES = [
    "doctest", "unittest", "pydoc", "pydoc_data", "pdb", "test", "idlelib",
    "turtledemo", "turtle", "xmlrpc", "ftplib", "imaplib", "poplib", "smtplib",
    "ensurepip", "venv", "pip", "setuptools", "wheel",
    "tkinter", "_tkinter",      # v2.2.8: the window is Qt; Pillow would bring Tk along
    # v1.3.2: NOT sqlite3 – the caches live in steam_cache.db since 1.3.1
]


# Qt parts that draw through the GPU (would wake MSI Afterburner) or are not used at all
QT_EXCLUDES = [
    "PySide6.QtQuick", "PySide6.QtQml", "PySide6.QtQuickWidgets", "PySide6.QtQuickControls2",
    "PySide6.QtOpenGL", "PySide6.QtOpenGLWidgets", "PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets",
    "PySide6.QtWebEngineQuick", "PySide6.Qt3DCore", "PySide6.QtCharts", "PySide6.QtGraphs",
    "PySide6.QtMultimedia", "PySide6.QtPdf", "PySide6.QtDataVisualization", "PySide6.QtBluetooth",
]


def read_version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def host_arch() -> tuple[str, str]:
    """Return ``(release_arch, deb_arch)`` for the current machine."""
    raw = platform.machine().strip().lower()
    if raw in ("arm64", "aarch64"):
        return "arm64", "arm64"
    if raw in ("x86_64", "amd64"):
        return "x86_64", "amd64"
    return raw or "unknown", raw or "unknown"


def windows_tag() -> str:
    """File-name part of the Windows build: ``""`` for x64, ``"-windows-arm64"`` for native ARM64."""
    if sys.platform == "win32" and host_arch()[0] == "arm64":
        return "-windows-arm64"
    return ""


def ensure_icons() -> None:
    if not ICON_ICO.is_file() or not ICON_PNG.is_file() or not ICON_ICNS.is_file():
        subprocess.run([sys.executable, str(ROOT / "packaging" / "make_icon.py")], cwd=ROOT, check=True)


def find_iscc() -> Path | None:
    which = shutil.which("iscc") or shutil.which("ISCC")
    if which:
        return Path(which)
    candidates = [
        # per-user Inno install (%LOCALAPPDATA%); built from the home folder so no environment
        # value ends up in the ISCC command line (CodeQL "uncontrolled command line")
        Path.home() / "AppData" / "Local" / "Programs" / "Inno Setup 6" / "ISCC.exe",
        Path(r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"),
        Path(r"C:\Program Files\Inno Setup 6\ISCC.exe"),
    ]
    for path in candidates:
        if path.is_file():
            return path
    return None


def beside_the_program() -> bool:
    """v3.6.0: Windows and Linux folders have ``languages`` next to the program; a Mac app and the one-file .exe carry all inside."""
    return sys.platform != "darwin"


def languages_inside(version: str, everything: bool) -> Path:
    """The folder that goes into the program: the list of what can be fetched, and English or every language."""
    folder = BUILD / "languages" / ("all" if everything else "reserve")
    shutil.rmtree(folder, ignore_errors=True)
    languages.put_into(folder, None if everything else {languages.RESERVE})
    (folder / languages.lf.OFFERS).write_text(languages.offers(version), encoding="utf-8", newline="\n")
    return folder


def _pyinstaller_common(version: str, *, windowed: bool = True, all_languages: bool = True) -> list[str]:
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean",
        "--paths", str(ROOT / "src"),
        "--hidden-import", "steam_idle.worker",
        "--hidden-import", "steam_idle.qt_ui.main",
    ]
    if windowed:
        cmd.append("--windowed")
    if sys.platform == "win32":
        cmd += ["--add-data", f"{ICON_ICO}{os.pathsep}assets"]
        if importlib.util.find_spec("winrt") is not None:   # PC lighting (rgb_windows.py), with its licence text
            cmd += ["--copy-metadata", "winrt-runtime"]
        cmd += ["--add-data", f"{ICON_PNG}{os.pathsep}assets"]
        cmd += ["--icon", str(ICON_ICO)]
    elif sys.platform == "darwin":
        cmd += ["--add-data", f"{ICON_PNG}{os.pathsep}assets"]
        cmd += ["--add-data", f"{ICON_ICNS}{os.pathsep}assets"]
        cmd += ["--icon", str(ICON_ICNS)]
        cmd += ["--osx-bundle-identifier", MACOS_BUNDLE_ID]
    else:
        cmd += ["--add-data", f"{ICON_PNG}{os.pathsep}assets"]
    # The living knot of the overview (read by steam_idle.qt_ui.knot)
    cmd += ["--add-data", f"{KNOT}{os.pathsep}assets/knot"]
    # Phone remote control page (served by steam_idle.remote_server)
    cmd += ["--add-data", f"{REMOTE_WEB}{os.pathsep}steam_idle/remote_web"]
    # The texts of the program (read by steam_idle.language_files)
    cmd += ["--add-data", f"{languages_inside(version, all_languages)}{os.pathsep}languages"]
    # Savegame values, cheats and mods per game (read by steam_idle.game_cheats)
    cmd += ["--add-data", f"{GAME_CHEATS}{os.pathsep}steam_idle"]
    # The neural network of the random playtimes and the usual playtime of each game (read by steam_idle.playtime_dice)
    cmd += ["--add-data", f"{PLAYTIME_NET}{os.pathsep}steam_idle"]
    # The mailbox of the phone remote for the user's Cloudflare account (read by steam_idle.relay_setup)
    cmd += ["--add-data", f"{RELAY_WORKER}{os.pathsep}steam_idle"]
    # The fonts to choose from, with their licences (read by steam_idle.font_store, made by packaging/gen_fonts.py)
    cmd += ["--add-data", f"{FONTS}{os.pathsep}fonts"]
    # The manual (wiki, 35 languages): AI assistants read it through MCP (get_help, sia://help/…)
    cmd += ["--add-data", f"{WIKI}{os.pathsep}docs/wiki"]
    cmd += ["--hidden-import", "steam_idle.mcp_stdio"]
    cmd += ["--hidden-import", "qrcodegen"]  # QR code of the phone remote
    # v4.1.9: the licence of every part has to travel with it (opened by steam_idle.licences)
    cmd += ["--add-data", f"{licences.write(BUILD / 'licenses', version)}{os.pathsep}licenses"]
    # Claude Desktop extension, opened by "Connect Claude" (packaging/gen_mcp_files.py)
    cmd += ["--add-data", f"{ROOT / 'assets' / 'steam-idle.mcpb'}{os.pathsep}assets"]
    # Browser extension, unpacked into the user's folder by the settings page (read by steam_idle.browser_link)
    cmd += ["--add-data", f"{ROOT / 'integrations' / 'browser-extension'}{os.pathsep}browser-extension"]
    cmd += ["--hidden-import", "steam_idle.cli"]  # v1.5.5: command line + server mode (pulls in headless)
    cmd += ["--hidden-import", "steam_idle.headless"]
    # The Qt window (requirements-qt.txt); its icons and styles are data files of qfluentwidgets
    cmd += ["--collect-data", "qfluentwidgets", "--collect-submodules", "steam_idle"]
    for mod in QT_EXCLUDES:
        cmd += ["--exclude-module", mod]
    if _X64_WORKER is not None:
        # Windows ARM64: Valve's Steam DLL is x64-only, so workers run in this bundled x64 helper
        cmd += ["--add-binary", f"{_X64_WORKER}{os.pathsep}."]
    for mod in EXCLUDES:
        cmd += ["--exclude-module", mod]
    return cmd


# -- Windows -----------------------------------------------------------------

PUBLISHER = "Rheinwolf"
PRODUCT = "Steam Idle Automation"
REPO_URL = "https://github.com/rheinwolf/steam-idle-automation"


def version_tuple(version: str) -> tuple[int, int, int, int]:
    """``"1.1.5"`` -> ``(1, 1, 5, 0)`` (Windows wants exactly four numbers)."""
    parts = [int(p) for p in version.split(".") if p.isdigit()][:4]
    return tuple(parts + [0] * (4 - len(parts)))  # type: ignore[return-value]


def version_info_text(version: str, *, description: str, original_filename: str) -> str:
    """Windows "Details" tab of the .exe (publisher, product, version).

    An .exe without this block is one more thing that makes Microsoft Defender's
    machine-learning guess "malware" – real programs almost always carry it.
    """
    vt = version_tuple(version)

    def esc(text: str) -> str:
        return text.replace("\\", "\\\\").replace("'", "\\'")

    strings = [
        ("CompanyName", PUBLISHER),
        ("FileDescription", description),
        ("FileVersion", version),
        ("InternalName", PRODUCT),
        ("LegalCopyright", f"Copyright (c) {PUBLISHER} - GPLv3, source code MIT - {REPO_URL}"),
        ("OriginalFilename", original_filename),
        ("ProductName", PRODUCT),
        ("ProductVersion", version),
        ("Comments", f"Open source: {REPO_URL}"),
    ]
    rows = ",\n".join(f"          StringStruct('{k}', '{esc(v)}')" for k, v in strings)
    return (
        "VSVersionInfo(\n"
        f"  ffi=FixedFileInfo(filevers={vt}, prodvers={vt}, mask=0x3f, flags=0x0,\n"
        "                    OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),\n"
        "  kids=[\n"
        "    StringFileInfo([StringTable('040904B0', [\n"
        f"{rows}\n"
        "    ])]),\n"
        "    VarFileInfo([VarStruct('Translation', [1033, 1200])])\n"
        "  ]\n"
        ")\n"
    )


VERSION_DIR = BUILD / "version"


def version_file_path(exe_name: str) -> Path:
    """``build/version/<exe stem>.txt`` – always inside ``build/version``."""
    base = os.path.normpath(str(VERSION_DIR))
    target = os.path.normpath(os.path.join(base, os.path.basename(exe_name).removesuffix(".exe") + ".txt"))
    if not target.startswith(base + os.sep):
        raise ValueError(f"bad exe name: {exe_name!r}")
    return Path(target)


def write_version_file(version: str, path: Path, *, description: str, original_filename: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(version_info_text(version, description=description,
                                      original_filename=original_filename), encoding="utf-8")
    return path


def _version_file_args(version: str, name: str, description: str) -> list[str]:
    if sys.platform != "win32":
        return []
    target = write_version_file(version, version_file_path(f"{name}.exe"),
                                description=description, original_filename=f"{name}.exe")
    return ["--version-file", str(target)]


def build_x64_worker(version: str) -> Path:
    """``steam_worker_x64.exe``: only the background worker, for the Windows ARM64 build.

    Built on an x64 machine; the ARM64 build bundles it (``--x64-worker``).
    """
    name = X64_WORKER_NAME[:-4]
    cmd = [
        sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
        "--paths", str(ROOT / "src"),
        "--hidden-import", "steam_idle.worker",
        "--windowed",  # like the main .exe: no console window flashing up per game
        *_version_file_args(version, name, f"{PRODUCT} (x64 Steam helper for Windows ARM64)"),
        "--onefile", "--name", name,
        "--workpath", str(BUILD / "x64_worker"),
        "--specpath", str(BUILD / "spec"),
        "--distpath", str(DIST),
    ]
    if sys.platform == "win32":
        cmd += ["--icon", str(ICON_ICO)]
    for mod in EXCLUDES:
        cmd += ["--exclude-module", mod]
    subprocess.run([*cmd, str(WORKER_ENTRY)], cwd=ROOT, check=True)
    return DIST / X64_WORKER_NAME


def _pinned_sqlite() -> str:
    return json.loads((ROOT / "packaging" / "third_party" / "sqlite" / "VERSION.json").read_text(encoding="utf-8"))["version"]


def _use_newest_sqlite_dll() -> None:
    """v1.3.3 (Windows, CI only): swap the sqlite3.dll of the Python used for the build
    for the official DLL of the pinned newest SQLite (third_party/sqlite/VERSION.json),
    so PyInstaller packs that one. Local builds leave the developer's Python alone."""
    if not os.environ.get("CI"):
        print("SQLite: local build keeps Python's own sqlite3.dll")
        return
    sys.path.insert(0, str(ROOT / "packaging"))
    import sqlite_latest  # noqa: E402  (packaging helper)

    arch = "arm64" if host_arch()[0] == "arm64" else "x64"
    target = Path(sys.base_prefix) / "DLLs"
    dll = sqlite_latest.windows_dll(arch, target)
    print(f"SQLite: {dll} replaced by the official {arch} DLL of SQLite {_pinned_sqlite()}")


def build_portable(version: str) -> Path:
    name = f"SteamIdleAutomation-v{version}{windows_tag()}-Portable"
    cmd = [
        *_pyinstaller_common(version, windowed=True),
        *_version_file_args(version, name, f"{PRODUCT} (Portable)"),
        "--onefile",
        "--name", name,
        "--workpath", str(BUILD / "portable"),
        "--specpath", str(BUILD / "spec"),
        "--distpath", str(DIST),
        str(ENTRY),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    return DIST / f"{name}.exe"


# v1.5.5: the command line next to the program. The .exe is a window program; inside a
# batch file cmd.exe waits for it, so output and exit code arrive as from any other tool.
STEAM_IDLE_CMD = '@"%~dp0SteamIdleAutomation.exe" --cli %*\r\n@exit /b %ERRORLEVEL%\r\n'


def build_onedir(version: str, *, windowed: bool = True) -> Path:
    cmd = [
        *_pyinstaller_common(version, windowed=windowed, all_languages=not beside_the_program()),
        *_version_file_args(version, "SteamIdleAutomation", PRODUCT),
        "--onedir",
        "--name", "SteamIdleAutomation",
        "--workpath", str(BUILD / "onedir"),
        "--specpath", str(BUILD / "spec"),
        "--distpath", str(DIST),
        str(ENTRY),
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    if beside_the_program():
        languages.put_into(DIST / "SteamIdleAutomation" / "languages", set(languages.codes()))
    if sys.platform == "win32":
        (DIST / "SteamIdleAutomation" / "steam-idle.cmd").write_bytes(STEAM_IDLE_CMD.encode("ascii"))
    for folder in ("fonts", "licenses"):
        beside(DIST / "SteamIdleAutomation", folder)
    return DIST / "SteamIdleAutomation"


def beside(program: Path, name: str) -> None:
    """v3.6.1: the folder "fonts" lies in plain sight next to the program, not in ``_internal``; v4.1.9: "licenses" too."""
    inside, target = program / "_internal" / name, program / name
    if inside.is_dir():
        shutil.rmtree(target, ignore_errors=True)
        inside.replace(target)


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
        arch_define = ["/DArm64"] if windows_tag() else []
        subprocess.run([str(iscc), f"/DAppVersion={version}", *arch_define, str(ISS)], cwd=ROOT, check=True)
    finally:
        flag.unlink(missing_ok=True)
    return DIST / f"SteamIdleAutomation-v{version}{windows_tag()}-Setup.exe"


# -- macOS (Apple Silicon ARM64 / Intel) -------------------------------------

def build_macos_app(version: str) -> Path:
    app_bundle = DIST / "SteamIdleAutomation.app"
    if app_bundle.exists():
        shutil.rmtree(app_bundle)
    build_onedir(version, windowed=True)
    if not app_bundle.is_dir():
        raise FileNotFoundError(f"PyInstaller did not produce {app_bundle}")

    plist_path = app_bundle / "Contents" / "Info.plist"
    if plist_path.is_file():
        with plist_path.open("rb") as fh:
            info = plistlib.load(fh)
        info["CFBundleDisplayName"] = "Steam Idle Automation"
        info["CFBundleName"] = "Steam Idle Automation"
        info["CFBundleIdentifier"] = MACOS_BUNDLE_ID
        info["CFBundleShortVersionString"] = version
        info["CFBundleVersion"] = version
        info["NSHighResolutionCapable"] = True
        info["LSMinimumSystemVersion"] = "14.0"     # what Qt (PySide6) needs
        with plist_path.open("wb") as fh:
            plistlib.dump(info, fh)

    exe = app_bundle / "Contents" / "MacOS" / "SteamIdleAutomation"
    if shutil.which("lipo"):
        out = subprocess.check_output(["lipo", "-archs", str(exe)], text=True).strip()
        print(f"macOS executable architectures: {out}")

    # Apple Silicon requires at least an ad-hoc code signature to launch cleanly
    subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(app_bundle)], check=True)
    return app_bundle


def build_macos_dmg(version: str, app_bundle: Path) -> Path:
    arch, _ = host_arch()
    dmg_path = DIST / f"SteamIdleAutomation-v{version}-macos-{arch}.dmg"
    staging = BUILD / "dmg_staging"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True, exist_ok=True)

    # Use cp -a to preserve bundle symlinks and ad-hoc code signatures intact
    subprocess.run(["cp", "-a", str(app_bundle), str(staging / app_bundle.name)], check=True)
    os.symlink("/Applications", staging / "Applications")

    readme = (
        f"Steam Idle Automation v{version} (macOS {arch})\n"
        "==============================================\n\n"
        "1. Drag SteamIdleAutomation.app into the Applications folder.\n"
        "2. First launch (Gatekeeper): Because this open-source app is ad-hoc signed\n"
        "   without a paid Apple Developer certificate, macOS may block the first launch.\n"
        "   Either right-click the app -> Open, OR run once in Terminal:\n\n"
        "       xattr -cr /Applications/SteamIdleAutomation.app\n\n"
        "3. Local idling & achievements require the Steam desktop client plus at least\n"
        "   one installed macOS game shipping a Universal2/arm64 libsteam_api.dylib\n"
        "   (Steamworks SDK 1.52+). Free Packages and Web API features work standalone.\n"
    )
    (staging / "First Launch (macOS).txt").write_text(readme, encoding="utf-8", newline="\n")

    if dmg_path.exists():
        dmg_path.unlink()
    sys.path.insert(0, str(ROOT / "packaging"))
    from macos_setup import hdiutil_create  # noqa: E402  (v1.3.3: retries "Resource busy")

    hdiutil_create("-volname", f"Steam Idle Automation {version}", "-srcfolder", str(staging),
                   "-ov", "-format", "UDZO", str(dmg_path))
    return dmg_path


def build_macos_portable_zip(version: str, app_bundle: Path) -> Path:
    """Portable macOS edition: the ready ``.app`` plus a short how-to, zipped.

    ``ditto`` keeps the bundle's symlinks, permissions and ad-hoc signature, which
    a plain ``zip`` would break.
    """
    arch, _ = host_arch()
    name = f"SteamIdleAutomation-v{version}-macos-{arch}-Portable"
    zip_path = DIST / f"{name}.zip"
    staging = BUILD / "zip_staging" / name
    if staging.parent.exists():
        shutil.rmtree(staging.parent)
    staging.mkdir(parents=True)
    subprocess.run(["cp", "-a", str(app_bundle), str(staging / app_bundle.name)], check=True)
    (staging / "First Launch (macOS).txt").write_text(_macos_portable_readme(version, arch),
                                                      encoding="utf-8", newline="\n")
    if zip_path.exists():
        zip_path.unlink()
    subprocess.run(["ditto", "-c", "-k", "--sequesterRsrc", "--keepParent", str(staging), str(zip_path)],
                   check=True)
    return zip_path


def _macos_portable_readme(version: str, arch: str) -> str:
    return (
        f"Steam Idle Automation v{version} – Portable (macOS {arch})\n"
        "=====================================================\n\n"
        "Nothing to install: double-click SteamIdleAutomation.app.\n"
        "You can keep it anywhere (a USB stick, a folder of your own).\n\n"
        "First launch (Gatekeeper): this open-source app is ad-hoc signed without a paid\n"
        "Apple Developer certificate, so macOS may say it is from an unidentified developer.\n"
        "Right-click the app -> Open -> Open (only once). Or run once in Terminal:\n\n"
        "    xattr -cr /path/to/SteamIdleAutomation.app\n\n"
        "Settings and progress are kept in ~/Documents/Steam Idle Automation by default.\n"
        "Settings -> Data folder -> 'Next to program' keeps them next to the .app instead\n"
        "(run the xattr line above first, otherwise macOS starts the app from a hidden\n"
        "read-only copy).\n"
    )


# -- Linux (x86_64 & ARM64) --------------------------------------------------

def _linux_desktop_entry(exec_path: str, icon_name: str) -> str:
    return (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=Steam Idle Automation\n"
        "Comment=Idle your own Steam library, unlock achievements and claim free packages\n"
        f"Exec={exec_path}\n"
        f"Icon={icon_name}\n"
        "Terminal=false\n"
        "Categories=Game;Utility;\n"
        "StartupWMClass=SteamIdleAutomation\n"
    )


def build_linux_tarball(version: str, onedir: Path) -> Path:
    arch, _ = host_arch()
    pkg_name = f"SteamIdleAutomation-v{version}-linux-{arch}"
    tar_path = DIST / f"{pkg_name}.tar.gz"
    staging_root = BUILD / "linux_tar_staging"
    pkg_dir = staging_root / pkg_name
    if staging_root.exists():
        shutil.rmtree(staging_root)
    shutil.copytree(onedir, pkg_dir, symlinks=True)
    shutil.copy2(ICON_PNG, pkg_dir / "icon.png")

    desktop = _linux_desktop_entry("steam-idle-automation", "steam-idle-automation")
    (pkg_dir / "steam-idle-automation.desktop").write_text(desktop, encoding="utf-8", newline="\n")

    install_sh = """#!/usr/bin/env bash
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/steam-idle-automation"
BIN_DIR="$HOME/.local/bin"
APPS_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
ICON_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/256x256/apps"

# v3.6.5: languages and fonts somebody put into these folders are not part of the program and stay
KEEP="$APP_DIR.keep"
for d in languages fonts; do
  [ -d "$APP_DIR/$d" ] && mkdir -p "$KEEP/$d" && cp -a "$APP_DIR/$d/." "$KEEP/$d/"
done
rm -rf "$APP_DIR"
mkdir -p "$APP_DIR" "$BIN_DIR" "$APPS_DIR" "$ICON_DIR"
cp -a ${SIA_COPY_VERBOSE:+-v} "$SRC/." "$APP_DIR/"
if [ -d "$KEEP" ]; then
  (cd "$KEEP" && find . -type f) | while IFS= read -r f; do
    [ -e "$APP_DIR/$f" ] && continue
    mkdir -p "$APP_DIR/$(dirname "$f")" && cp -a "$KEEP/$f" "$APP_DIR/$f"
  done
  rm -rf "$KEEP"
fi
chmod +x "$APP_DIR/SteamIdleAutomation"
cat > "$BIN_DIR/steam-idle-automation" <<'EOF'
#!/usr/bin/env bash
exec "${XDG_DATA_HOME:-$HOME/.local/share}/steam-idle-automation/SteamIdleAutomation" "$@"
EOF
cat > "$BIN_DIR/steam-idle" <<'EOF'
#!/usr/bin/env bash
exec "${XDG_DATA_HOME:-$HOME/.local/share}/steam-idle-automation/SteamIdleAutomation" --cli "$@"
EOF
chmod +x "$BIN_DIR/steam-idle-automation" "$BIN_DIR/steam-idle"
cp "$SRC/icon.png" "$ICON_DIR/steam-idle-automation.png"
sed "s|^Exec=.*|Exec=$BIN_DIR/steam-idle-automation|" "$SRC/steam-idle-automation.desktop" > "$APPS_DIR/steam-idle-automation.desktop"
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$APPS_DIR" || true
echo "Installed Steam Idle Automation to $APP_DIR"
echo "Run via your application menu or: $BIN_DIR/steam-idle-automation"
echo "Command line and server mode: $BIN_DIR/steam-idle --help"
"""
    uninstall_sh = """#!/usr/bin/env bash
set -euo pipefail
APP_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/steam-idle-automation"
rm -rf "$APP_DIR"
rm -f "$HOME/.local/bin/steam-idle-automation" "$HOME/.local/bin/steam-idle"
rm -f "${XDG_DATA_HOME:-$HOME/.local/share}/applications/steam-idle-automation.desktop"
rm -f "${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/256x256/apps/steam-idle-automation.png"
DESK="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
rm -f "${DESK:-$HOME/Desktop}/steam-idle-automation.desktop" "$HOME/Desktop/steam-idle-automation.desktop"
echo "Uninstalled Steam Idle Automation (settings in ~/Documents/Steam Idle Automation were kept)."
"""
    for script_name, content in (("install.sh", install_sh), ("uninstall.sh", uninstall_sh)):
        p = pkg_dir / script_name
        p.write_text(content, encoding="utf-8", newline="\n")
        p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    with tarfile.open(tar_path, "w:gz") as tf:
        tf.add(pkg_dir, arcname=pkg_name)
    return tar_path


def find_appimagetool() -> Path | None:
    found = shutil.which("appimagetool") or shutil.which("appimagetool.AppImage")
    return Path(found) if found else None


APPRUN = """#!/bin/sh
# Starts the program that lives inside this AppImage.
HERE="$(dirname "$(readlink -f "$0")")"
exec "$HERE/usr/lib/steam-idle-automation/SteamIdleAutomation" "$@"
"""


def build_linux_appimage(version: str, onedir: Path) -> Path | None:
    """Portable Linux edition: one ``.AppImage`` file (chmod +x, double-click)."""
    tool = find_appimagetool()
    if tool is None:
        print("appimagetool not found (PATH) – skipping .AppImage build.")
        return None
    arch, _ = host_arch()
    appimage_arch = {"x86_64": "x86_64", "arm64": "aarch64"}.get(arch, arch)
    out = DIST / f"SteamIdleAutomation-v{version}-linux-{arch}-Portable.AppImage"
    appdir = BUILD / "SteamIdleAutomation.AppDir"
    if appdir.exists():
        shutil.rmtree(appdir)
    lib_dir = appdir / "usr" / "lib" / "steam-idle-automation"
    shutil.copytree(onedir, lib_dir, symlinks=True)
    apprun = appdir / "AppRun"
    apprun.write_text(APPRUN, encoding="utf-8", newline="\n")
    apprun.chmod(0o755)
    desktop = _linux_desktop_entry("SteamIdleAutomation", "steam-idle-automation")
    desktop = desktop.replace("Categories=Game;Utility;", "Categories=Game;")
    desktop += f"X-AppImage-Version={version}\n"
    (appdir / "steam-idle-automation.desktop").write_text(desktop, encoding="utf-8", newline="\n")
    shutil.copy2(ICON_PNG, appdir / "steam-idle-automation.png")
    shutil.copy2(ICON_PNG, appdir / ".DirIcon")
    icon_dir = appdir / "usr" / "share" / "icons" / "hicolor" / "256x256" / "apps"
    icon_dir.mkdir(parents=True)
    shutil.copy2(ICON_PNG, icon_dir / "steam-idle-automation.png")
    if out.exists():
        out.unlink()
    # appimagetool is itself an AppImage: extract-and-run works without FUSE (CI runners)
    env = dict(os.environ, ARCH=appimage_arch, APPIMAGE_EXTRACT_AND_RUN="1", VERSION=version)
    subprocess.run([str(tool), "--no-appstream", str(appdir), str(out)], check=True, env=env)
    out.chmod(out.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return out


def build_linux_deb(version: str, onedir: Path) -> Path | None:
    dpkg_deb = shutil.which("dpkg-deb")
    if not dpkg_deb:
        print("dpkg-deb not found – skipping .deb build.")
        return None
    _, deb_arch = host_arch()
    deb_path = DIST / f"SteamIdleAutomation-v{version}-linux-{deb_arch}.deb"
    staging = BUILD / "linux_deb_staging"
    if staging.exists():
        shutil.rmtree(staging)

    debian_dir = staging / "DEBIAN"
    opt_dir = staging / "opt" / "steam-idle-automation"
    bin_dir = staging / "usr" / "bin"
    apps_dir = staging / "usr" / "share" / "applications"
    icon_dir = staging / "usr" / "share" / "icons" / "hicolor" / "256x256" / "apps"

    debian_dir.mkdir(parents=True)
    shutil.copytree(onedir, opt_dir, symlinks=True)
    (opt_dir / "installed.flag").write_text("installed\n", encoding="utf-8", newline="\n")
    bin_dir.mkdir(parents=True)
    apps_dir.mkdir(parents=True)
    icon_dir.mkdir(parents=True)

    wrapper = bin_dir / "steam-idle-automation"
    wrapper.write_text(
        "#!/usr/bin/env bash\nexec /opt/steam-idle-automation/SteamIdleAutomation \"$@\"\n",
        encoding="utf-8", newline="\n",
    )
    wrapper.chmod(0o755)
    short = bin_dir / "steam-idle"  # v1.5.5: command line + server mode
    short.write_text("#!/usr/bin/env bash\nexec /opt/steam-idle-automation/SteamIdleAutomation --cli \"$@\"\n",
                     encoding="utf-8", newline="\n")
    short.chmod(0o755)
    (opt_dir / "SteamIdleAutomation").chmod(0o755)

    desktop = apps_dir / "steam-idle-automation.desktop"
    desktop.write_text(
        _linux_desktop_entry("/usr/bin/steam-idle-automation", "steam-idle-automation"),
        encoding="utf-8", newline="\n",
    )
    desktop.chmod(0o644)

    icon_dst = icon_dir / "steam-idle-automation.png"
    shutil.copy2(ICON_PNG, icon_dst)
    icon_dst.chmod(0o644)

    total_bytes = sum(p.stat().st_size for p in staging.rglob("*") if p.is_file() and not p.is_symlink())
    installed_kb = max(1, (total_bytes + 1023) // 1024)

    control = (
        "Package: steam-idle-automation\n"
        f"Version: {version}\n"
        "Section: utils\n"
        "Priority: optional\n"
        f"Architecture: {deb_arch}\n"
        f"Installed-Size: {installed_kb}\n"
        "Maintainer: Rheinwolf <https://github.com/Rheinwolf/steam-idle-automation>\n"
        "Homepage: https://github.com/Rheinwolf/steam-idle-automation\n"
        "Depends: libc6, libx11-6\n"
        "Description: Idle your own Steam library, unlock achievements & claim free packages\n"
        " Graphical desktop tool (Python + Qt) to accumulate Steam playtime,\n"
        " unlock achievements with configurable pacing/order, and claim free Steam packages.\n"
    )
    control_path = debian_dir / "control"
    control_path.write_text(control, encoding="utf-8", newline="\n")
    debian_dir.chmod(0o755)
    control_path.chmod(0o644)

    if deb_path.exists():
        deb_path.unlink()
    subprocess.run([dpkg_deb, "--build", "--root-owner-group", str(staging), str(deb_path)], check=True)
    return deb_path


# -- Smoke tests -------------------------------------------------------------

# The newest C library a Linux package may ask for: that of Ubuntu 24.04. v2.2.8 was built on a newer system and
# did not start on Ubuntu 24.04.
OLDEST_GLIBC = (2, 39)


def glibc_needed(data: bytes) -> tuple[int, int]:
    """The newest glibc version named in a program or library; (0, 0) for other files."""
    if not data.startswith(b"\x7fELF"):
        return (0, 0)
    return max(((int(a), int(b)) for a, b in re.findall(rb"GLIBC_(\d+)\.(\d+)", data)), default=(0, 0))


def check_glibc(folder: Path) -> None:
    """Stops the build when a file in it needs a newer Linux than the packages promise."""
    found = [(glibc_needed(f.read_bytes()), f) for f in sorted(folder.rglob("*")) if f.is_file() and not f.is_symlink()]
    if not any(need > (0, 0) for need, _f in found):
        raise RuntimeError(f"No Linux program found in {folder}")
    bad = [f"{f.relative_to(folder)} needs {need[0]}.{need[1]}" for need, f in found if need > OLDEST_GLIBC]
    if bad:
        raise RuntimeError(f"Built on a system that is too new (glibc over {OLDEST_GLIBC[0]}.{OLDEST_GLIBC[1]}): "
                           + ", ".join(bad[:5]))
    need = max(need for need, _f in found)
    print(f"Smoke test OK: runs on Linux with glibc {need[0]}.{need[1]} or newer")


def _smoke_worker_binary(label: str, exe: Path, extra_env: dict[str, str] | None = None,
                         *, mcp: bool = True) -> None:
    if not exe.is_file():
        raise FileNotFoundError(f"Expected built executable missing: {exe}")
    missing_lib = (
        r"C:\nonexistent\steam_api64.dll"
        if sys.platform == "win32"
        else ("/nonexistent/libsteam_api.dylib" if sys.platform == "darwin" else "/nonexistent/libsteam_api.so")
    )
    for mode, with_appid in (("direct", True), ("relaunch", False)):
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1", **(extra_env or {}))
        if with_appid:
            env["SteamAppId"] = "480"
            env["SteamGameId"] = "480"
        else:
            env.pop("SteamAppId", None)
            env.pop("SteamGameId", None)
        proc = subprocess.run(
            [str(exe), "--worker", "--appid", "480", "--minutes", "1", "--dll", missing_lib],
            env=env, capture_output=True, text=True, timeout=60,
        )
        if proc.returncode != 2 or "STATUS starting" not in proc.stdout or "STATUS error" not in proc.stdout:
            raise RuntimeError(
                f"Smoke test failed for {label} ({mode}): exit={proc.returncode}, "
                f"stdout={proc.stdout!r}, stderr={proc.stderr!r}"
            )
        print(f"Smoke test OK: {label} ({mode})")
    if mcp:
        _smoke_self_check(label, exe, extra_env)
        _smoke_qt_window(label, exe, extra_env)
        _smoke_mcp(label, exe, extra_env)
        _smoke_cli(label, exe, extra_env)
        _smoke_bare(label, exe, extra_env)


def _smoke_cli(label: str, exe: Path, extra_env: dict[str, str] | None = None) -> None:
    """v1.5.5: ``--cli`` prints and returns exit codes (also the windowed .exe, also through steam-idle.cmd),
    and the server mode starts and ends by itself. Steam is not there on a build machine."""
    env = dict(os.environ, **(extra_env or {}))

    def run(prefix: list[str], *args: str) -> tuple[int, str]:
        proc = subprocess.run([*prefix, *args], env=env, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", stdin=subprocess.DEVNULL, timeout=120)
        return proc.returncode, proc.stdout + proc.stderr

    starts = [[str(exe), "--cli"]]
    short = exe.parent / "steam-idle.cmd"
    if sys.platform == "win32" and exe.name == "SteamIdleAutomation.exe":
        starts.append(["cmd", "/c", str(short)])
    for prefix in starts:
        code, text = run(prefix, "version")
        if code != 0 or read_version() not in text:
            raise RuntimeError(f"Command line failed for {label} {prefix}: exit={code}, {text!r}")
        code, text = run(prefix, "status")
        if code != 3 or "not running" not in text:
            raise RuntimeError(f"Exit code of the command line is wrong for {label} {prefix}: exit={code}, {text!r}")
    if os.environ.get("CI"):  # writes a data folder, so not on a developer's machine
        code, text = run(starts[-1], "serve", "none", "--duration", "0.002", "--no-remote", "--no-ai")
        if code != 0 or "server mode" not in text or "Stopped." not in text:
            raise RuntimeError(f"Server mode failed for {label}: exit={code}, {text!r}")
    print(f"Smoke test OK: {label} (--cli)")


def _smoke_self_check(label: str, exe: Path, extra_env: dict[str, str] | None = None) -> None:
    """v1.3.2: the packaged window's imports + one steam_cache.db round trip (1.3.1 lacked sqlite3)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1", **(extra_env or {}))
    proc = subprocess.run([str(exe), "--self-check"], env=env, capture_output=True, text=True, timeout=120)
    if proc.returncode != 0 or "SELF-CHECK OK" not in proc.stdout:
        raise RuntimeError(f"Self-check failed for {label}: exit={proc.returncode}, "
                           f"stdout={proc.stdout!r}, stderr={proc.stderr!r}")
    if f"languages {len(languages.codes())}" not in proc.stdout:
        raise RuntimeError(f"{label} does not find all its languages: {proc.stdout.strip()!r}")
    if sys.platform == "win32" and os.environ.get("CI"):
        want = _pinned_sqlite()
        if f"sqlite {want}" not in proc.stdout:
            raise RuntimeError(f"{label} does not use SQLite {want}: {proc.stdout.strip()!r}")
    print(f"Smoke test OK: {label} (self-check: {proc.stdout.strip()})")


def _smoke_qt_window(label: str, exe: Path, extra_env: dict[str, str] | None = None, turns: int = 10) -> None:
    """Open the Qt window for a few seconds; fails when a GPU rendering library got loaded (overlays)."""
    import tempfile
    cmd = [str(exe), "--qt-smoke-test"]
    if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
        if not shutil.which("xvfb-run"):
            if os.environ.get("CI"):
                raise RuntimeError("xvfb-run is missing: the Qt window cannot be tested")
            print(f"Smoke test skipped: {label} (Qt window, no display)")
            return
        cmd = ["xvfb-run", "-a", *cmd]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        env = dict(os.environ, PYTHONIOENCODING="utf-8", **(extra_env or {}))
        env.update(dict.fromkeys(("HOME", "APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME"), tmp))  # an empty data folder
        for turn in range(turns if os.environ.get("CI") else 1):    # a crash does not come every time (v2.2.8: 10, was 3)
            proc = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  timeout=180)
            if proc.returncode != 0 or "QT-SMOKE gpu=none" not in proc.stdout or "QT-SMOKE closed" not in proc.stdout:
                raise RuntimeError(f"Qt window failed for {label} (start {turn + 1}): exit={proc.returncode}, "
                                   f"stdout={proc.stdout[-2000:]!r}, stderr={proc.stderr[-6000:]!r}")
    print(f"Smoke test OK: {label} (Qt window: {next(x for x in proc.stdout.splitlines() if 'QT-SMOKE' in x)})")


def _smoke_bare(label: str, exe: Path, extra_env: dict[str, str] | None = None) -> None:
    """v3.7.0: languages and fonts are optional. The window has to open with both folders empty, and with neither of them there."""
    folders = [exe.parent / name for name in ("languages", "fonts")]
    if not all(folder.is_dir() for folder in folders):      # one single file: they are inside
        return
    aside = [folder.with_name(folder.name + ".aside") for folder in folders]
    try:
        for folder, away in zip(folders, aside):
            _rename(folder, away)
        for state in ("empty", "missing"):
            for folder in folders:
                folder.mkdir() if state == "empty" else folder.rmdir()
            _smoke_qt_window(f"{label}, languages and fonts {state}", exe, extra_env, turns=2)
    finally:
        for folder, away in zip(folders, aside):
            if away.is_dir():
                shutil.rmtree(folder, ignore_errors=True)
                _rename(away, folder)


def _rename(old: Path, new: Path) -> None:
    """Windows: the virus scanner may still be looking at a folder that was just in use."""
    for turn in range(20):
        try:
            old.rename(new)
            return
        except OSError:
            if turn == 19:
                raise
            time.sleep(0.5)


def _smoke_mcp(label: str, exe: Path, extra_env: dict[str, str] | None = None) -> None:
    """``--mcp`` must answer MCP over stdin/stdout (also in the windowed .exe) and find the bundled manual."""
    import json
    import tempfile
    msgs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "smoke", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "get_help", "arguments": {"topic": "AI-Assistants"}}},
    ]
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, SIA_DATA_DIR=tmp, **(extra_env or {}))
        proc = subprocess.run([str(exe), "--mcp"], input="".join(json.dumps(m) + "\n" for m in msgs),
                              env=env, capture_output=True, text=True, encoding="utf-8", timeout=60)
    answers = [json.loads(x) for x in proc.stdout.splitlines() if x.strip()]
    ok = (len(answers) == 2 and answers[0].get("result", {}).get("serverInfo", {}).get("name") == "steam-idle-automation"
          and "MCP" in answers[1].get("result", {}).get("content", [{}])[0].get("text", ""))
    if not ok:
        raise RuntimeError(f"MCP smoke test failed for {label}: exit={proc.returncode}, "
                           f"stdout={proc.stdout[:2000]!r}, stderr={proc.stderr[:2000]!r}")
    print(f"Smoke test OK: {label} (--mcp)")


def _smoke_macos_zip(version: str, arch: str) -> None:
    """Unzips the portable ZIP like Finder would and runs the worker from it."""
    zip_path = DIST / f"SteamIdleAutomation-v{version}-macos-{arch}-Portable.zip"
    if not zip_path.is_file() or zip_path.stat().st_size < 100_000:
        raise RuntimeError(f"macOS portable ZIP missing or too small: {zip_path}")
    target = BUILD / "zip_check"
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    subprocess.run(["ditto", "-x", "-k", str(zip_path), str(target)], check=True)
    apps = list(target.glob("*/SteamIdleAutomation.app"))
    if len(apps) != 1:
        raise RuntimeError(f"macOS portable ZIP has no SteamIdleAutomation.app: {zip_path}")
    subprocess.run(["codesign", "--verify", "--deep", str(apps[0])], check=True)
    _smoke_worker_binary("macos-portable-zip", apps[0] / "Contents" / "MacOS" / "SteamIdleAutomation")


def smoke_test(version: str, portable: bool = True, installer: bool = True) -> None:
    """Verify packaged executables dispatch ``--worker`` and stream STATUS lines cleanly."""
    if sys.platform == "win32":
        if _X64_WORKER is not None:
            # runs in Windows' x64 emulation on the ARM64 build machine
            _smoke_worker_binary("x64-helper", _X64_WORKER, mcp=False)
        if portable:
            _smoke_worker_binary("portable", DIST / f"SteamIdleAutomation-v{version}{windows_tag()}-Portable.exe")
        if installer:
            _smoke_worker_binary("onedir", DIST / "SteamIdleAutomation" / "SteamIdleAutomation.exe")
    elif sys.platform == "darwin":
        _smoke_worker_binary("macos-app", DIST / "SteamIdleAutomation.app" / "Contents" / "MacOS" / "SteamIdleAutomation")
        arch, _ = host_arch()
        dmg = DIST / f"SteamIdleAutomation-v{version}-macos-{arch}.dmg"
        if installer:
            if not dmg.is_file() or dmg.stat().st_size < 100_000:
                raise RuntimeError(f"macOS DMG missing or too small: {dmg}")
            print(f"Smoke test OK: macos-dmg ({dmg.name})")
        if portable:
            _smoke_macos_zip(version, arch)
    else:
        check_glibc(DIST / "SteamIdleAutomation")
        _smoke_worker_binary("linux-onedir", DIST / "SteamIdleAutomation" / "SteamIdleAutomation")
        arch, deb_arch = host_arch()
        if portable:
            tar_path = DIST / f"SteamIdleAutomation-v{version}-linux-{arch}.tar.gz"
            with tarfile.open(tar_path, "r:gz") as tf:
                names = tf.getnames()
            if not any(n.endswith("/install.sh") for n in names) or not any(n.endswith("/SteamIdleAutomation") for n in names):
                raise RuntimeError(f"Linux tarball missing expected files: {tar_path}")
            print(f"Smoke test OK: linux-tarball ({tar_path.name})")
            appimage = DIST / f"SteamIdleAutomation-v{version}-linux-{arch}-Portable.AppImage"
            if appimage.is_file():
                _smoke_worker_binary("linux-appimage", appimage, {"APPIMAGE_EXTRACT_AND_RUN": "1"})
            elif os.environ.get("CI"):
                raise RuntimeError(f"Linux AppImage missing: {appimage}")
        if installer:
            deb_path = DIST / f"SteamIdleAutomation-v{version}-linux-{deb_arch}.deb"
            if deb_path.is_file() and shutil.which("dpkg-deb"):
                subprocess.run(["dpkg-deb", "--info", str(deb_path)], check=True, stdout=subprocess.DEVNULL)
                print(f"Smoke test OK: linux-deb ({deb_path.name})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build standalone Steam Idle Automation packages for the current OS.")
    parser.add_argument("--portable", action="store_true", help="Windows: portable .exe / macOS: .zip / Linux: .AppImage + .tar.gz")
    parser.add_argument("--installer", action="store_true", help="Windows: setup.exe / macOS: .dmg / Linux: .deb")
    parser.add_argument("--smoke-test", action="store_true", help="Smoke-test built executables after building")
    parser.add_argument("--version-file", nargs=2, metavar=("EXE_NAME", "DESCRIPTION"),
                        help="Only write build/version/<EXE_NAME>.txt (Windows version info for "
                             "PyInstaller --version-file), print its path and exit")
    parser.add_argument("--x64-worker-only", action="store_true",
                        help="Windows x64: only build dist/steam_worker_x64.exe (the helper the ARM64 build bundles)")
    parser.add_argument("--with-x64-worker", action="store_true",
                        help="Windows ARM64: bundle x64worker/steam_worker_x64.exe so workers can load the x64-only Steam DLL")
    args = parser.parse_args()
    global _X64_WORKER
    if args.with_x64_worker:
        if not X64_WORKER_DROP.is_file():
            parser.error(f"--with-x64-worker: {X64_WORKER_DROP} not found (build it with --x64-worker-only on x64)")
        _X64_WORKER = X64_WORKER_DROP
    if args.version_file:
        exe_name, description = args.version_file
        target = write_version_file(read_version(), version_file_path(exe_name),
                                    description=description, original_filename=os.path.basename(exe_name))
        print(target)
        return 0
    # v1.5.6: the bundled Claude extension carries the version it is built with
    subprocess.run([sys.executable, str(ROOT / "packaging" / "gen_mcp_files.py")], check=True)
    do_portable = args.portable or not args.installer
    do_installer = args.installer or not args.portable

    ensure_icons()
    version = read_version()
    DIST.mkdir(parents=True, exist_ok=True)
    if args.x64_worker_only:
        helper = build_x64_worker(version)
        if args.smoke_test:
            _smoke_worker_binary("x64-helper", helper, mcp=False)
        print(f"\nBuilt: {helper}")
        return 0
    if windows_tag() and _X64_WORKER is None and os.environ.get("CI"):
        raise SystemExit("Windows ARM64 build needs --with-x64-worker (Steam's DLL is x64-only)")
    outputs: list[Path] = []

    if sys.platform == "win32":
        _use_newest_sqlite_dll()
        if do_portable:
            outputs.append(build_portable(version))
        if do_installer:
            build_onedir(version, windowed=True)
            setup = build_installer(version, require_iscc=True)
            if setup is not None:
                outputs.append(setup)
    elif sys.platform == "darwin":
        app_bundle = build_macos_app(version)
        if do_portable:
            outputs.append(build_macos_portable_zip(version, app_bundle))
        if do_installer:
            outputs.append(build_macos_dmg(version, app_bundle))
    else:
        onedir = build_onedir(version, windowed=False)
        if do_portable:
            outputs.append(build_linux_tarball(version, onedir))
            appimage = build_linux_appimage(version, onedir)
            if appimage is not None:
                outputs.append(appimage)
        if do_installer:
            deb = build_linux_deb(version, onedir)
            if deb is not None:
                outputs.append(deb)

    if args.smoke_test:
        smoke_test(version, portable=do_portable, installer=do_installer)

    print("\nBuilt artifacts:")
    for path in outputs:
        if path.is_file():
            print(f"  {path}  ({path.stat().st_size / (1024 * 1024):.1f} MB)")
        else:
            print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
