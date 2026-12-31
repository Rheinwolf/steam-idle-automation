"""Writes the text of a GitHub release (v1.5.1, before: a shell step in release.yml).

    python3 packaging/release_notes.py <version> <owner/name>
    python3 packaging/release_notes.py --building <version> <owner/name>
    python3 packaging/release_notes.py --finished < text
    python3 packaging/release_notes.py --links <version> <owner/name> < release.json

First what is new, in two blocks: the desktop app and the phone app. A change for both stands in each block
with what is true there, one short line per point and the new tests last; a block without changes says so. Below that a table with
the downloads: the platform on the left, on the right one box for the Setup and one for the Portable, each with
links and a short description (v1.5.6; GitHub needs HTML for the tall platform cell). The full wording is
folded away at the very end.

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
SHARED, DESKTOP_LOG, PHONE_LOG = "CHANGELOG.md", "docs/CHANGELOG-Python.md", "docs/CHANGELOG-Mobile.md"
# installed updaters look for the words in the comments (GitHub hides them) and show the whole page without them
DESKTOP = "## 🖥️ Desktop app (Windows, Linux, macOS) <!-- python -->"
PHONE = "## 📱 Phone app (Android, iPhone)"
PHONE_ONLY = PHONE + " <!-- in both programs -->"
NOTHING_NEW = "No individual changes."
_TESTS_RE = re.compile(r"^- \*\*Tests:\*\* *(.*)\n?", re.M)
_ON_PHONE_RE = re.compile(r"- \*\*(Android|iPhone|On the phone|On Android|On the iPhone|(The )?[Pp]hone apps?)\b")
_PHONE_RE = re.compile(r"\b(phones?|Android|iPhone)\b")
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


def entries(text: str) -> list[tuple[str, list[str]]]:
    """``(heading, points)`` of every ``### `` part; a point keeps the lines that belong to it."""
    parts = re.split(r"^### (.*)\n", text.strip() + "\n", flags=re.M)
    found = [("", parts[0])] + list(zip(parts[1::2], parts[2::2]))
    return [(heading, [p.strip() for p in re.split(r"^(?=- )", part, flags=re.M) if p.strip()])
            for heading, part in found if part.strip()]


def only_phone(title: str) -> bool:
    """Whether a shared change is one of the phone app alone, judged by the words of its title."""
    return bool(re.match(r"(Phone app|Android|iPhone)\b", title) or
                re.search(r"\bphone( app)?( too)?$", title) and not re.search(r"\bon the PC\b", title))


def for_each(shared: list[tuple[str, list[str]]]) -> tuple[list, list]:
    """The shared changes for the desktop app, and for the phone app."""
    desktop, phone = [], []
    for heading, points in shared:
        if only_phone(heading.partition(" – ")[2] or heading):
            phone.append((heading, points))
            continue
        there = [p for p in points if _ON_PHONE_RE.match(p)]
        here = [p for p in points if p not in there]
        there = there or [about_phone(p) for p in points if _PHONE_RE.search(p)]
        if here:
            desktop.append((heading, here))
        if there:
            phone.append((heading, there))
    return desktop, phone


def sentences(line: str) -> tuple[str, list[str]]:
    """The bold words a point starts with, and its sentences; brackets, quotes and marks are never cut in half."""
    lead = re.match(r"- (\*\*.+?\*\*:? *)?", line).end() if line.startswith("- ") else 0
    found, text = [], ""
    for part in re.split(r"(?<=[.!?])(?<!e\.g\.)(?<!i\.e\.) +(?=[A-Z“\"*`])", line[lead:]):
        text = f"{text} {part}".strip()
        if (text.count("(") == text.count(")") and text.count("“") == text.count("”")
                and not any(text.count(mark) % 2 for mark in "*`\"")):
            found.append(text)
            text = ""
    return line[:lead], found + ([text] if text else [])


def about_phone(point: str) -> str:
    """A point about both programs, for the phone: from the first sentence on that speaks of it."""
    lead, found = sentences(point.splitlines()[0])
    at = next((i for i, sentence in enumerate(found) if _PHONE_RE.search(sentence)), 0)
    return lead + " ".join(found[at:])


def short(point: str) -> str:
    """The first sentence of a point; one more if that says too little, or if only the next one says what is better now."""
    lead, found = sentences(point.splitlines()[0])
    size = 1
    while size < len(found) and (len(" ".join(found[:size])) < 40 or found[size].startswith("Now ")):
        size += 1
    return lead + " ".join(found[:size])


def block(heading: str, changes: list[tuple[str, list[str]]], tests: list[str]) -> list[str]:
    """One block of the page: headings, short points and, after an empty line, the new tests."""
    out = [heading]
    for title, points in changes or [("", [NOTHING_NEW])]:
        out.append((f"### {title}\n" if title else "") + "\n".join(map(short, points)))
    return out + ([f"🧪 **Tests:** {', '.join(line.rstrip('.') for line in tests)}"] if tests else [])


def page(shared: str, desktop: str, phone: str, table: list[str]) -> str:
    """The whole text; the first three are the parts of the change logs, ``table`` is what stands under Downloads."""
    texts, tests = zip(*(split_tests(own_changes(text)) for text in (shared, desktop, phone)))
    here, there = for_each(entries(texts[0]))
    here, there = here + entries(texts[1]), there + entries(texts[2])
    parts = block(DESKTOP, here, tests[0] + tests[1]) + block(PHONE if here else PHONE_ONLY, there, tests[2])
    parts += ["## ⬇️ Downloads", *table]
    full = [text for text in texts if text]
    if full:
        parts += ["<details><summary>📖 Everything in detail</summary>", *full, "</details>"]
    return "\n\n".join(parts) + "\n"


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
    def read(name: str) -> str:
        text = section((root / name).read_text(encoding="utf-8"), version)
        return re.sub(r"\]\((\.\./)?CHANGELOG\.md\)", f"](https://github.com/{repo}/blob/main/CHANGELOG.md)", text)

    return page(read(SHARED), read(DESKTOP_LOG), read(PHONE_LOG), [downloads(version, repo)])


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
