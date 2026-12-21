"""Writes the text of a GitHub release (v3.9.4, before: a shell step in release.yml).

    python3 packaging/release_notes.py <version> <owner/name>

On top one row per platform with two boxes, "Setup" and "Portable". Below it the
changes both programs share, then a section per program – only if it has changes
of its own. "No individual changes" and lists of new tests are left out; they stay
in the change logs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTRO = ("Two separate programs in one release – the classic **Python/Tkinter** and the modern **Flutter/Dart** "
         "program. Every Setup and every Portable ZIP holds both: use the one you like, or both side by side.")
# heading of the section, change log; the built-in updaters look for these headings
SHARED = ("## ✨ What's new in both programs", "CHANGELOG.md")
OWN = (("## 🐍 Python/Tkinter", "CHANGELOG-Python.md"),
       ("## 🎯 Flutter/Dart", "CHANGELOG-Flutter.md"),
       ("## 📱 Phone app (Android + iPhone)", "CHANGELOG-Mobile.md"))
# platform, [(label, file)] for Setup, the same for Portable; packaging/pack_portables.sh makes the ZIPs
DOWNLOADS = (
    ("🪟 **Windows**", [("Setup", "Windows-Setup.exe")],
     [("x64", "Windows-x64-Portable.zip"), ("ARM64", "Windows-arm64-Portable.zip")]),
    ("🤖 **Claude** (AI plugin)", [("Extension", "Claude-Extension.mcpb")], []),
    ("🐧 **Linux**", [("x86_64", "Linux-x86_64-Setup.run"), ("ARM64", "Linux-arm64-Setup.run")],
     [("x86_64", "Linux-x86_64-Portable.zip"), ("ARM64", "Linux-arm64-Portable.zip")]),
    ("🍏 **macOS** (Apple Silicon)", [("Setup", "macOS-Setup.dmg")], [("Portable", "macOS-Portable.zip")]),
    ("📱 **Android** (remote control)", [("App", "Android.apk")], []),
    ("📲 **iPhone** (remote control)", [("App", "iOS-unsigned.ipa")], []),
)


def section(log: str, version: str) -> str:
    """The text under ``## [version]`` of a change log."""
    match = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", log, re.M | re.S)
    return match.group(1).strip() if match else ""


def own_changes(text: str) -> str:
    """Without the "No individual changes" line and the test list; empty if nothing is left."""
    lines = [line for line in text.splitlines()
             if not line.startswith("No individual changes") and not re.match(r"[-*] \*\*Tests:\*\*", line)]
    return "\n".join(lines).strip()


def downloads(version: str, repo: str) -> str:
    base = f"https://github.com/{repo}/releases/download/v{version}/SteamIdleAutomation-v{version}-"

    def boxes(files: list[tuple[str, str]]) -> str:
        return " ".join(f"[<kbd>⬇️ {label}</kbd>]({base}{name})" for label, name in files) or "–"

    rows = ["| Platform | 📦 Setup | 🎒 Portable |", "|---|---|---|"]
    rows += [f"| {platform} | {boxes(setup)} | {boxes(portable)} |" for platform, setup, portable in DOWNLOADS]
    rows += ["", "<sub>**Windows Setup** picks x64 or ARM64 by itself. **Portable:** unzip and start, nothing is installed. "
             "**Linux Setup:** start it with <code>sh file.run</code>. **iPhone:** unsigned, install with Sideloadly. "
             "**Claude:** open the file with the Claude app, then click *Connect Claude* in the program. "
             "Mac and iPhone files can arrive later than the rest. You don't need the <code>…-Update.zip</code> files, "
             "the built-in updater uses them.</sub>"]
    return "\n".join(rows)


def build(version: str, repo: str, root: Path = ROOT) -> str:
    def read(name: str) -> str:
        text = section((root / name).read_text(encoding="utf-8"), version)
        text = re.sub(r"^### ", "#### ", text, flags=re.M)
        return text.replace("](CHANGELOG.md)", f"](https://github.com/{repo}/blob/main/CHANGELOG.md)")

    parts = [INTRO, "## ⬇️ Downloads", downloads(version, repo)]
    for (heading, name), text in [(SHARED, read(SHARED[1]))] + [(own, own_changes(read(own[1]))) for own in OWN]:
        if text:
            parts += [heading, text]
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(build(sys.argv[1], sys.argv[2]), end="")
