"""macOS packages of the Flutter edition and the macOS combo Setup (v3.6.9).

Runs on a Mac (GitHub's macos-latest, Apple Silicon) after
``flutter build macos`` and the Python ``build.py``:

* ``flutter-app``: puts the ``steam_worker`` helper into the Flutter ``.app``
  (next to the program, where it looks for it), signs the bundle again ad hoc
  (adding a file breaks the signature Flutter gave it) and zips it as
  ``…-Flutter-Dart-macos-arm64-Portable.zip``.
* ``setup``: ONE ``…-macOS-Setup.dmg`` with both programs and a link to
  *Applications* – drag the one(s) you want there. A drag onto an older copy
  replaces it, which is the Mac way of updating.
"""
from __future__ import annotations

import argparse
import os
import shutil
import stat
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FLUTTER_APP = "SteamIdleAutomation-Flutter.app"
PYTHON_APP = "SteamIdleAutomation.app"

README = """Steam Idle Automation {version} for macOS (Apple Silicon)

Drag the program(s) you want into "Applications":

  • {python_app}           – Python-Tkinter edition
  • {flutter_app}   – Flutter-Dart edition

Both can be installed side by side; they share your settings in
~/Documents/Steam Idle Automation. Dragging onto an older copy updates it.

First start: right-click the app → Open (the apps are not signed by Apple),
or in Terminal:  xattr -cr /Applications/<app name>
"""


def run(*cmd: str) -> None:
    print("+", " ".join(cmd))
    subprocess.run(list(cmd), check=True)


def hdiutil_create(*args: str) -> None:
    """``hdiutil create`` with retries: GitHub's Mac runners sometimes answer
    "Resource busy" while Spotlight or XProtect still read the fresh files (v3.7.6)."""
    import time

    for attempt in range(1, 5):
        print("+ hdiutil create", " ".join(args), f"(attempt {attempt})")
        if subprocess.run(["hdiutil", "create", *args]).returncode == 0:
            return
        time.sleep(10 * attempt)
    raise subprocess.CalledProcessError(1, ["hdiutil", "create", *args])


def ditto_zip(src: Path, out: Path) -> None:
    if out.exists():
        out.unlink()
    run("ditto", "-c", "-k", "--sequesterRsrc", "--keepParent", str(src), str(out))


def flutter_app(version: str, app: Path, worker: Path, out_dir: Path) -> Path:
    """Adds the worker, re-signs ad hoc and zips the Flutter app as Portable."""
    macos = app / "Contents" / "MacOS"
    if not macos.is_dir():
        raise SystemExit(f"not an app bundle: {app}")
    shutil.copy2(worker, macos / "steam_worker")
    target = macos / "steam_worker"
    # copy2 keeps the build's mode; only make sure the owner may run it.
    target.chmod(target.stat().st_mode | stat.S_IXUSR)
    run("codesign", "--force", "--deep", "--sign", "-", str(app))
    run("codesign", "--verify", "--deep", "--strict", str(app))
    name = f"SteamIdleAutomation-v{version}-Flutter-Dart-macos-arm64-Portable"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / name
        stage.mkdir()
        run("ditto", str(app), str(stage / FLUTTER_APP))
        (stage / "README.txt").write_text(
            "Start SteamIdleAutomation-Flutter.app (first time: right-click → Open).\n", encoding="utf-8")
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / f"{name}.zip"
        ditto_zip(stage, out)
    return out


def setup_dmg(version: str, python_app: Path, flutter_app_path: Path, out_dir: Path) -> Path:
    """Both apps plus an Applications link in one compressed disk image."""
    for a in (python_app, flutter_app_path):
        if not (a / "Contents" / "Info.plist").is_file():
            raise SystemExit(f"not an app bundle: {a}")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"SteamIdleAutomation-v{version}-macOS-Setup.dmg"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "Steam Idle Automation"
        stage.mkdir()
        run("ditto", str(python_app), str(stage / PYTHON_APP))
        run("ditto", str(flutter_app_path), str(stage / FLUTTER_APP))
        os.symlink("/Applications", stage / "Applications")
        (stage / "README.txt").write_text(
            README.format(version=version, python_app=PYTHON_APP, flutter_app=FLUTTER_APP), encoding="utf-8")
        if out.exists():
            out.unlink()
        hdiutil_create("-volname", f"Steam Idle Automation {version}", "-srcfolder", str(stage),
            "-ov", "-format", "UDZO", str(out))
    run("hdiutil", "verify", str(out))
    return out


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("flutter-app")
    f.add_argument("--version", required=True)
    f.add_argument("--app", required=True, type=Path)
    f.add_argument("--worker", required=True, type=Path)
    f.add_argument("--out", default=ROOT / "dist", type=Path)
    s = sub.add_parser("setup")
    s.add_argument("--version", required=True)
    s.add_argument("--python-app", required=True, type=Path)
    s.add_argument("--flutter-app", required=True, type=Path)
    s.add_argument("--out", default=ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    if a.cmd == "flutter-app":
        print(flutter_app(a.version, a.app, a.worker, a.out))
    else:
        print(setup_dmg(a.version, a.python_app, a.flutter_app, a.out))


if __name__ == "__main__":
    main()
