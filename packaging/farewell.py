"""The last version of a retired PC program as a release of its own (v4.7.0, Tobias' wish).

    GH_TOKEN=… GH_REPO=owner/name python3 packaging/farewell.py classic 4.6.9
    GH_TOKEN=… GH_REPO=owner/name python3 packaging/farewell.py flutter 4.7.0

Takes the finished Portable ZIPs of that version, keeps only the one program in them, adds a note (and a starter
for the classic window) and puts them on a release whose tag has no version number: ``last-classic-window`` and
``last-flutter-pc-app``. The tag points to the commit of that version, so its source stays easy to find. Nothing
is built again. A tag without a number is skipped by every updater, change log window and downgrade list, and the
release never becomes "Latest". Running it again replaces files and text.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

PLATFORMS = ("Windows-x64", "Windows-arm64", "Linux-x86_64", "Linux-arm64", "macOS")
NOTE = "READ ME FIRST.txt"


@dataclass(frozen=True)
class Farewell:
    tag: str
    part: str       # how its files are named inside the Portable ZIPs
    short: str      # …-<short>-<platform>.zip
    name: str
    german: str
    why: str
    why_german: str


PROGRAMS = {
    "classic": Farewell(
        "last-classic-window", "Python-Tkinter", "Classic-Window", "classic window (Tkinter)",
        "klassischen Fensters (Tkinter)",
        "From v4.7.0 on the PC program has one window only, the new one (Qt).",
        "Ab v4.7.0 hat das PC-Programm nur noch ein Fenster, das neue (Qt)."),
    "flutter": Farewell(
        "last-flutter-pc-app", "Flutter-Dart", "Flutter-PC-App", "Flutter program for the PC",
        "Flutter-Programms für den PC",
        "After it there is one PC program only, the one with the Qt window. The phone apps go on.",
        "Danach gibt es nur noch ein PC-Programm, das mit dem Qt-Fenster. Die Handy-Apps gibt es weiter."),
}

STARTERS = {
    "Windows": ("Start classic window.bat",
                '@echo off\r\ncd /d "%~dp0"\r\nfor %%f in (*Python-Tkinter*.exe) do start "" "%%f" --classic\r\n'),
    "Linux": ("start-classic-window.sh",
              '#!/bin/sh\ncd "$(dirname "$0")" || exit 1\nexec ./*Python-Tkinter*.AppImage --classic\n'),
    "macOS": ("Start classic window.command",
              '#!/bin/sh\ncd "$(dirname "$0")/Python-Tkinter" || exit 1\nexec open ./*.app --args --classic\n'),
}


def starter(program: str, platform: str) -> tuple[str, str]:
    """Name and content of the starter; empty for Flutter, whose program is simply opened."""
    return STARTERS[platform.split("-")[0]] if program == "classic" else ("", "")


def file_note(program: str, version: str, platform: str) -> str:
    """The text file next to the program, in English and German."""
    p, (start, _text) = PROGRAMS[program], starter(program, platform)
    english = [f"LAST VERSION of the {p.name}: v{version}", "", p.why,
               "There will be no updates and no fixes for this copy. It is kept so that the last state stays documented.", ""]
    german = [f"LETZTE VERSION des {p.german}: v{version}", "", p.why_german,
              "Für diese Kopie gibt es keine Updates und keine Korrekturen mehr. Sie bleibt als letzter Stand erhalten.", ""]
    if start:
        english.append(f'- Open it with "{start}". The program file alone opens the new window.')
        german.append(f'- Öffne es mit "{start}". Die Programmdatei allein öffnet das neue Fenster.')
        english.append("- If it offers an update, choose to skip it: the update brings the new window.")
        german.append("- Bietet es ein Update an, überspringe es: Das Update bringt das neue Fenster.")
    english.append("- Close the current program first. Both use the same settings folder.")
    german.append("- Beende vorher das aktuelle Programm. Beide nutzen denselben Einstellungsordner.")
    return "\r\n".join([*english, "", "-" * 60, "", *german, ""])


def release_notes(program: str, version: str, repo: str, sha: str, platforms: list[str]) -> str:
    p = PROGRAMS[program]
    rows = [f"| {x.replace('-', ' ')} | [{asset(program, version, x)}](https://github.com/{repo}/releases/download/"
            f"{p.tag}/{asset(program, version, x)}) |" for x in platforms]
    lines = [
        "> [!IMPORTANT]", f"> **This is the last version of the {p.name}: v{version}.** {p.why} "
        "There will be no updates and no fixes for it.", "",
        f"This page keeps the last built state, so it stays documented. For daily use take the "
        f"[newest version](https://github.com/{repo}/releases/latest).", "",
        "| Platform | File |", "|---|---|", *rows, "", "**Good to know**", ""]
    if program == "classic":
        lines += ["- Unzip it anywhere and open it with the file **Start classic window** (Linux: "
                  "`start-classic-window.sh`). The program file alone opens the new window.",
                  "- If it offers an update, skip it: the update brings the new window."]
    else:
        lines += ["- Unzip it anywhere and open the program, nothing is installed.",
                  "- It does not offer versions that no longer contain the Flutter program."]
    if program == "classic" and "Linux-x86_64" in platforms and version == "4.6.9":
        lines += ["- Linux x86_64: this file starts only on very new systems (glibc 2.43 or newer, such as Ubuntu "
                  "26.04), because it was built on one. The ARM64 file needs glibc 2.39."]
    lines += ["- Close the current program first: both use the same settings folder.",
              f"- Source code of exactly this state: [`{sha[:12]}`](https://github.com/{repo}/tree/v{version}), "
              f"the same as [v{version}](https://github.com/{repo}/releases/tag/v{version}). The two \"Source code\" "
              "files that GitHub adds below by itself can be of a later state."]
    return "\n".join(lines) + "\n"


def asset(program: str, version: str, platform: str) -> str:
    return f"SteamIdleAutomation-v{version}-Last-{PROGRAMS[program].short}-{platform}.zip"


def pack(program: str, version: str, platform: str, portable: Path, out: Path) -> Path:
    """Only one program out of a Portable ZIP, with the note (and the starter) next to it."""
    target = out / asset(program, version, platform)
    with tempfile.TemporaryDirectory() as tmp:
        # unzip/zip instead of zipfile: they keep the links inside a Mac app and the executable marks
        subprocess.run(["unzip", "-q", str(portable), "-d", tmp], check=True)
        (inside,) = Path(tmp).iterdir()
        top = inside.rename(inside.with_name(target.stem))
        for entry in list(top.iterdir()):
            if PROGRAMS[program].part not in entry.name:
                shutil.rmtree(entry) if entry.is_dir() else entry.unlink()
        if not any(top.iterdir()):
            raise SystemExit(f"{portable.name} holds no {PROGRAMS[program].part}")
        (top / NOTE).write_text(file_note(program, version, platform), encoding="utf-8-sig", newline="")
        name, text = starter(program, platform)
        if name:
            (top / name).write_text(text, encoding="utf-8", newline="")
            (top / name).chmod(0o755)
        target.unlink(missing_ok=True)
        subprocess.run(["zip", "-q", "-r", "-y", str(target.resolve()), top.name], cwd=tmp, check=True)
    return target


def _gh(*args: str) -> str:
    done = subprocess.run(["gh", *args], capture_output=True, text=True)
    if done.returncode:
        raise GhError(f"gh {' '.join(args[:3])}: {done.stderr.strip() or done.returncode}")
    return done.stdout


class GhError(RuntimeError):
    """What the gh program says when a call fails."""


def main(program: str, version: str) -> None:
    repo, p = os.environ["GH_REPO"], PROGRAMS[program]
    source = json.loads(_gh("api", f"repos/{repo}/releases/tags/v{version}"))
    if source["prerelease"]:
        raise SystemExit(f"v{version} is not finished yet")
    sha = json.loads(_gh("api", f"repos/{repo}/commits/v{version}"))["sha"]
    names = {a["name"] for a in source["assets"]}
    ready = [x for x in PLATFORMS if f"SteamIdleAutomation-v{version}-{x}-Portable.zip" in names]
    if not {"Windows-x64", "Linux-x86_64"} <= set(ready):
        raise SystemExit(f"v{version} lacks Portable ZIPs, only there: {ready}")
    out = Path("farewell")
    out.mkdir(exist_ok=True)
    files = []
    for platform in ready:
        portable = f"SteamIdleAutomation-v{version}-{platform}-Portable.zip"
        _gh("release", "download", f"v{version}", "--repo", repo, "--pattern", portable, "--dir", str(out), "--clobber")
        files.append(pack(program, version, platform, out / portable, out))
        (out / portable).unlink()
        print(files[-1].name, files[-1].stat().st_size)
    notes = out / "notes.md"
    notes.write_text(release_notes(program, version, repo, sha, ready), encoding="utf-8")
    title = f"Last version of the {p.name} (v{version})"
    if subprocess.run(["gh", "release", "view", p.tag, "--repo", repo], capture_output=True).returncode:
        create = ("release", "create", p.tag, "--repo", repo, "--latest=false", "--title", title, "--notes-file", str(notes))
        try:
            _gh(*create, "--target", sha)
        except GhError as why:   # the workflow's own key may not tag an older commit whose workflow files differ from main
            print(f"no tag on {sha[:12]} ({why}), so it goes on main")
            _gh(*create)
    else:
        _gh("release", "edit", p.tag, "--repo", repo, "--title", title, "--notes-file", str(notes))
    _gh("release", "upload", p.tag, "--repo", repo, "--clobber", *map(str, files))
    if json.loads(_gh("api", f"repos/{repo}/releases/latest"))["tag_name"] == p.tag:
        raise SystemExit(f"{p.tag} must not be the latest release")
    print(f"https://github.com/{repo}/releases/tag/{p.tag}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in PROGRAMS:
        raise SystemExit("usage: farewell.py classic|flutter <version>")
    main(sys.argv[1], ".".join(str(int(x)) for x in sys.argv[2].lstrip("v").split(".")))   # numbers only
