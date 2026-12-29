"""The macOS Setup (v1.2.6): ONE ``…-macOS-Setup.dmg`` with the program and a link to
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

import languages

PYTHON_APP = "SteamIdleAutomation.app"


def readme(version: str) -> str:
    """The README of the image: every language of the program below each other, English first (v3.6.3)."""
    names = {row["code"]: row["name"] for row in languages.catalog()}
    parts = [f"--- {names[code]} ---\n\n" + languages.load(code)[languages.SETUP_AREA]["setup_mac_readme"].format(app=PYTHON_APP)
             for code in languages.setup_codes()]
    return "\n\n\n".join([f"Steam Idle Automation {version} · macOS (Apple Silicon)", *parts]) + "\n"


def run(*cmd: str) -> None:
    print("+", " ".join(cmd))
    subprocess.run(list(cmd), check=True)


def hdiutil_create(*args: str) -> None:
    """``hdiutil create`` with retries: GitHub's Mac runners sometimes answer
    "Resource busy" while Spotlight or XProtect still read the fresh files (v1.3.3)."""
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
            readme(version), encoding="utf-8-sig")  # with a mark, TextEdit would guess wrong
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
    p.add_argument("--out", default=languages.ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    print(setup_dmg(a.version, a.python_app, a.out))


if __name__ == "__main__":
    main()
