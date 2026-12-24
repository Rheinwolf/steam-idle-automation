"""The macOS Setup (v3.6.9): ONE ``…-macOS-Setup.dmg`` with the program and a link to
*Applications*. Dragging the program there installs it; a drag onto an older copy
replaces it, which is the Mac way of updating.

Runs on a Mac (GitHub's macos-latest, Apple Silicon) after ``build.py``.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYTHON_APP = "SteamIdleAutomation.app"

README = """Steam Idle Automation {version} for macOS (Apple Silicon)

Drag {python_app} into "Applications". Dragging it onto an older copy
updates it; your settings stay in ~/Documents/Steam Idle Automation.

First start: right-click the app → Open (the app is not signed by Apple),
or in Terminal:  xattr -cr /Applications/{python_app}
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


def setup_dmg(version: str, python_app: Path, out_dir: Path) -> Path:
    """The app plus an Applications link in one compressed disk image."""
    if not (python_app / "Contents" / "Info.plist").is_file():
        raise SystemExit(f"not an app bundle: {python_app}")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"SteamIdleAutomation-v{version}-macOS-Setup.dmg"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "Steam Idle Automation"
        stage.mkdir()
        run("ditto", str(python_app), str(stage / PYTHON_APP))
        os.symlink("/Applications", stage / "Applications")
        (stage / "README.txt").write_text(
            README.format(version=version, python_app=PYTHON_APP), encoding="utf-8")
        if out.exists():
            out.unlink()
        hdiutil_create("-volname", f"Steam Idle Automation {version}", "-srcfolder", str(stage),
            "-ov", "-format", "UDZO", str(out))
    run("hdiutil", "verify", str(out))
    return out


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", required=True)
    p.add_argument("--python-app", required=True, type=Path)
    p.add_argument("--out", default=ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    print(setup_dmg(a.version, a.python_app, a.out))


if __name__ == "__main__":
    main()
