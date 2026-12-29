"""Writes the text of a GitHub release (v1.5.1, before: a shell step in release.yml).

    python3 packaging/release_notes.py <version> <owner/name>
    python3 packaging/release_notes.py --building <version> <owner/name>
    python3 packaging/release_notes.py --finished < text
    python3 packaging/release_notes.py --links <version> <owner/name> < release.json

First what is new: the changes everybody gets, then, only if there are any, those of the desktop app
alone and of the phone app alone. A line under every heading says for which devices it is. Below that
a table with the downloads: the platform on the left, on the right one box for the Setup and one for the
Portable, each with links and a short description (v1.5.6; GitHub needs HTML for the tall platform cell).
New tests are no news for users, so they stand folded away at the very end.

Mac and iPhone files are built after the release (mac-files.yml). Until then their
boxes say "later"; ``--links`` turns them into links once the files are there.

A version is on the release page before its files are (v2.1.7, announce_release.sh):
``--building`` puts a note about that on top, ``--finished`` takes it away again.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# heading of the section, change log; installed updaters look for the words in the comments (GitHub hides them)
SHARED = ("## ✨ What's new <!-- in both programs -->", "CHANGELOG.md")
OWN = (("## 🖥️ Only in the desktop app <!-- python -->", "CHANGELOG-Python.md"),
       ("## 📱 Only in the phone app", "CHANGELOG-Mobile.md"))
COMPUTER = "🖥️ Windows, Linux, macOS"
PHONES = "📱 Android, iPhone"
NOTHING_NEW = "No individual changes."
_TESTS_RE = re.compile(r"^- \*\*Tests:\*\* *(.*)\n?", re.M)
_UNZIP = "unzip it anywhere and start the program in it, nothing is installed"
# platform, [(box, [(label, file)], description)]; packaging/pack_portables.sh makes the Portable ZIPs
DOWNLOADS = (
    ("🪟&nbsp;<b>Windows</b><br>(x64&nbsp;+&nbsp;ARM64)", [
        ("📦 Setup", [("Windows Setup (.exe)", "Windows-Setup.exe")],
         "animated Setup; it picks x64 or ARM64 by itself and shows what gets updated (from which version to which)"),
        ("🎒 Portable", [("x64 (.zip)", "Windows-x64-Portable.zip"), ("ARM64 (.zip)", "Windows-arm64-Portable.zip")],
         _UNZIP)]),
    ("🐧&nbsp;<b>Linux</b><br>(x86_64&nbsp;+&nbsp;ARM64)", [
        ("📦 Setup", [("Linux Setup (.run)", "Linux-Setup.run")],
         "animated Setup; it picks x86_64 or ARM64 by itself and shows what gets updated; start it with <code>sh file.run</code> (or make it executable and "
         "double-click), without a desktop it asks in the terminal"),
        ("🎒 Portable", [("x86_64 (.zip)", "Linux-x86_64-Portable.zip"), ("ARM64 (.zip)", "Linux-arm64-Portable.zip")],
         _UNZIP)]),
    ("🍏&nbsp;<b>macOS</b><br>(Apple&nbsp;Silicon)", [
        ("📦 Setup", [("macOS Setup (.dmg)", "macOS-Setup.dmg")],
         "disk image: drag the program into <i>Applications</i>"),
        ("🎒 Portable", [("macOS Portable (.zip)", "macOS-Portable.zip")], _UNZIP)]),
    ("📱&nbsp;<b>Android</b><br>(phone&nbsp;app)", [
        ("📱 App", [("Android app (.apk)", "Android.apk")], "remote control for the desktop app")]),
    ("📲&nbsp;<b>iPhone</b><br>(phone&nbsp;app)", [
        ("📲 App", [("iPhone app (.ipa)", "iOS-unsigned.ipa")],
         "remote control for the desktop app: native, Liquid Glass on iOS 26 (runs from iOS 17); unsigned, "
         "install it with Sideloadly")]),
    ("🎮&nbsp;<b>Steam&nbsp;Deck</b>", [
        ("🧩 Plugin", [("Steam Deck plugin (.zip)", "Steam-Deck.zip")],
         "shows in Game Mode what the desktop app is doing; needs Decky Loader: do not unzip it, choose it in Decky "
         "under <i>Developer → Install plugin from ZIP file</i>")]),
    ("🌐&nbsp;<b>Browser</b>", [
        ("🧩 Extension", [("Browser extension (.zip)", "Browser-Extension.zip")],
         "shows on Steam's pages how far a game is, and starts or stops it; for Chrome, Edge, Brave, Opera, Vivaldi and "
         "Firefox. The desktop app has it already: <i>Settings → Browser extension</i>")]),
    ("🤖&nbsp;<b>Claude</b>", [
        ("🧩 Extension", [("Claude extension (.mcpb)", "Claude-Extension.mcpb")],
         "connects the Claude app with the program: open the file, click <i>Install</i>, then press "
         "<i>Connect Claude</i> under <i>Settings → AI assistants</i>")]),
)
# built after the release by mac-files.yml
LATER = ("macOS-Setup.dmg", "macOS-Portable.zip", "iOS-unsigned.ipa")
LATER_BOX = "<kbd>⏳ {label} (later)</kbd><!-- {name} -->"
_LATER_RE = re.compile(r"<kbd>⏳ ([^<]*) \(later\)</kbd><!-- (\S+) -->")

BUILDING = ("<!-- building -->\n> [!NOTE]\n> ⏳ **The files are still being built.** The downloads appear here one after the "
            "other; until then their links lead nowhere. When this note is gone, the version is finished and the "
            "program offers it as an update by itself.\n<!-- /building -->\n\n")
_BUILDING_RE = re.compile(r"<!-- building -->.*?<!-- /building -->\s*", re.S)


def finished(body: str) -> str:
    """The same text without the note that the files are still being built."""
    return _BUILDING_RE.sub("", body.replace("\r\n", "\n"))


def section(log: str, version: str) -> str:
    """The text under ``## [version]`` of a change log."""
    match = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", log, re.M | re.S)
    return match.group(1).strip() if match else ""


def own_changes(text: str) -> str:
    """Without the "No individual changes" line; new tests count as changes. Empty if nothing is left."""
    lines = [line for line in text.splitlines() if not line.startswith("No individual changes")]
    return "\n".join(lines).strip()


def split_tests(text: str) -> tuple[str, list[str]]:
    """The changes without their "Tests" lines, and what those lines say."""
    return _TESTS_RE.sub("", text).strip(), _TESTS_RE.findall(text)


def devices(title: str, text: str) -> str:
    """For which devices a shared change is, judged by the words of its title and its text."""
    if re.match(r"iPhone\b(?! and)", title):
        return "📱 iPhone"
    if re.match(r"Android\b(?! and)", title):
        return "📱 Android"
    phone_only = re.match(r"(Phone app|Android and iPhone)\b", title) or (
        re.search(r"\bphone( app)?( too)?$", title) and not re.search(r"\bon the PC\b", title))
    if phone_only:
        return PHONES
    return f"{COMPUTER} · {PHONES}" if re.search(r"\b(phones?|Android|iPhone)\b", text) else COMPUTER


def with_devices(text: str, only: str = "") -> str:
    """A line with the devices under every ``### `` heading; ``only`` if they are known."""
    parts = re.split(r"^### (.*)\n", text, flags=re.M)
    out = [parts[0].strip()]
    if out[0]:       # changes without a heading of their own
        out.insert(0, f"**For:** {only or devices('', out[0])}")
    for heading, changes in zip(parts[1::2], parts[2::2]):
        title = heading.partition(" – ")[2] or heading
        out.append(f"### {heading}\n**For:** {only or devices(title, changes)}\n\n{changes.strip()}")
    return "\n\n".join(part for part in out if part)


def box(version: str, repo: str, label: str, name: str) -> str:
    """A link as HTML: Markdown links do not work inside an HTML table."""
    return (f'<a href="https://github.com/{repo}/releases/download/'
            f'v{version}/SteamIdleAutomation-v{version}-{name}">{label}</a>')


def add_links(body: str, version: str, repo: str, assets: set[str]) -> str:
    """The same text, with a link in every "later" box whose file is on the release by now."""
    def link(match: re.Match) -> str:
        label, name = match.groups()
        there = f"SteamIdleAutomation-v{version}-{name}" in assets
        return box(version, repo, label, name) if there else match.group(0)

    return _LATER_RE.sub(link, body)


def downloads(version: str, repo: str) -> str:
    rows = ["<table>", "<tr><th>Platform</th><th>File</th></tr>"]
    for platform, boxes in DOWNLOADS:
        for i, (title, files, text) in enumerate(boxes):
            tall = f' rowspan="{len(boxes)}"' if len(boxes) > 1 else ""
            left = f"<td{tall}>{platform}</td>" if i == 0 else ""
            links = " · ".join(LATER_BOX.format(label=label, name=name) if name in LATER
                               else box(version, repo, label, name) for label, name in files)
            rows.append(f"<tr>{left}<td><b>{title}:</b> {links} – {text}</td></tr>")
    rows += ["</table>", "", "<sub>Mac and iPhone files follow after the release. You don't need the "
             "<code>…-Update.zip</code> files, the built-in updater uses them.</sub>"]
    return "\n".join(rows)


def build(version: str, repo: str, root: Path = ROOT) -> str:
    def read(name: str) -> tuple[str, list[str]]:
        text = section((root / name).read_text(encoding="utf-8"), version)
        text = text.replace("](CHANGELOG.md)", f"](https://github.com/{repo}/blob/main/CHANGELOG.md)")
        return split_tests(own_changes(text))

    shared, tests = read(SHARED[1])
    parts = [SHARED[0], with_devices(shared)] if shared else []
    for (heading, name), only in zip(OWN, (COMPUTER, PHONES)):
        text, more = read(name)
        tests += more
        if text:
            parts += [heading, with_devices(text, only)]
        elif heading == OWN[0][0] and not shared:
            parts += [heading, NOTHING_NEW]      # without this section installed updaters show the whole page
    parts += ["## ⬇️ Downloads", downloads(version, repo)]
    if tests:
        parts += ["<details><summary>🧪 For developers: new tests</summary>", "\n".join(f"- {line}" for line in tests),
                  "</details>"]
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "--links":
        release = json.loads(sys.stdin.buffer.read())
        names = {asset["name"] for asset in release["assets"] if asset.get("state", "uploaded") == "uploaded"}
        print(add_links(release["body"] or "", sys.argv[2], sys.argv[3], names), end="")
    elif sys.argv[1] == "--building":
        print(BUILDING + build(sys.argv[2], sys.argv[3]), end="")
    elif sys.argv[1] == "--finished":
        print(finished(sys.stdin.buffer.read().decode("utf-8")), end="")
    else:
        print(build(sys.argv[1], sys.argv[2]), end="")
