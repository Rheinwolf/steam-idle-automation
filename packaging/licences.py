"""Puts the folder ``licenses`` of a finished program together (v4.1.9): every part in it, with its version and its licence text.

    python packaging/licences.py folder        writes it into ``folder``, to look at it

The list is not kept by hand: it follows the packages of ``requirements*.txt`` and what those need, and takes the licence files
out of the installed packages. So the texts always belong to the version that is packed. ``build.py`` adds the folder to the program.
"""
from __future__ import annotations

import re
import shutil
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/Rheinwolf/steam-idle-automation"
REQUIREMENTS = ("requirements.txt", "requirements-qt.txt")
# The build stops without these: the finished program may not be passed on without them.
NEEDED = ("pyside6-fluent-widgets", "pysidesix-frameless-window", "cryptography")
LGPL_FROM, GPL_FROM = "pysidesix-frameless-window", "pyside6-fluent-widgets"
IS_LICENCE = re.compile(r"(licen[cs]e|copying|notice)", re.I)

HEAD = """Steam Idle Automation {version} - licences
=========================================

The source code of Steam Idle Automation is under the MIT license (LICENSE.txt).

This finished program also contains PySide6-Fluent-Widgets, which is under the GNU General Public License,
version 3. The program as a whole is therefore passed on under the GPL version 3 (GPL-3.0.txt).
There is no warranty. You may use, change and pass it on under the terms of that license.

Source code of exactly this version:
    {repo}/tree/v{version}

Qt and PySide6 are under the GNU Lesser General Public License, version 3 (LGPL-3.0.txt). They lie in the
program as libraries of their own and can be replaced. Their source code: https://code.qt.io
Parts of other authors inside Qt: https://doc.qt.io/qt-6/licenses-used-in-qt.html

Steam Idle Automation is not an official product of Valve. Steam is a trademark of Valve Corporation.


What is inside
--------------
"""
TAIL = """
Python {python}: PSF License, folder "python"
    https://www.python.org - parts of other authors inside Python: https://docs.python.org/3/license.html
OpenSSL: Apache License 2.0, text in the folder "openssl"
    https://www.openssl.org
SQLite: public domain
    https://www.sqlite.org/copyright.html
qrcodegen: MIT, folder "qrcodegen"
    https://www.nayuki.io/page/qr-code-generator-library
Fonts: every font has its own licence next to it in the folder "fonts" of the program
"""


def plain_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def wanted_here(requirement: str) -> str:
    """The name in a line such as ``pywin32 ; platform_system == "Windows"``, or "" when it is meant for another system or an extra."""
    line = requirement.split(" #")[0].strip()
    if not line or line.startswith("#"):
        return ""
    name = re.match(r"[A-Za-z0-9._-]+", line)
    condition = line.partition(";")[2]
    if not name or "extra" in condition:
        return ""
    try:
        metadata.version(name[0])       # not installed = not needed on this system, and so not in the program
    except metadata.PackageNotFoundError:
        return ""
    return plain_name(name[0])


def parts() -> dict[str, metadata.Distribution]:
    """The installed packages the program is made of. PyObjC comes with one package per framework of macOS; two of them are used."""
    lines = [line for file in REQUIREMENTS for line in (ROOT / "packaging" / file).read_text(encoding="utf-8").splitlines()]
    found: dict[str, metadata.Distribution] = {}
    while lines:
        name = wanted_here(lines.pop())
        if not name or name in found or name.startswith("pyobjc-framework-") and name not in ("pyobjc-framework-cocoa", "pyobjc-framework-quartz"):
            continue
        found[name] = metadata.distribution(name)
        lines += found[name].requires or []
    return dict(sorted(found.items()))


def licence_files(dist: metadata.Distribution) -> list[Path]:
    """The licence texts among the package's own notes (``…dist-info``). On Windows, PySide6 brings only the text of Qt's
    paid licence. It does not apply here (LGPL, text at the top of the folder) and would say the opposite."""
    return sorted(Path(str(dist.locate_file(f))) for f in dist.files or []
                  if ".dist-info" in f.parts[0] and f.suffix != ".py" and "Commercial" not in f.name and any(IS_LICENCE.search(p) for p in f.parts[1:]))


def licence_name(dist: metadata.Distribution) -> str:
    info = dist.metadata
    named = info.get("License-Expression") or info.get("License") or ""
    if not named or "\n" in named or len(named) > 80:
        named = next((c.rpartition(" :: ")[2] for c in info.get_all("Classifier") or [] if c.startswith("License ::")), "see its page")
    return named


def home_of(dist: metadata.Distribution) -> str:
    info = dist.metadata
    links = [x.partition(",")[2].strip() for x in info.get_all("Project-URL") or []]
    return info.get("Home-page") or next(iter(links), "") or f"https://pypi.org/project/{info['Name']}/"


def python_licence() -> Path:
    places = (Path(sys.base_prefix) / "LICENSE.txt", Path(sysconfig.get_path("stdlib")) / "LICENSE.txt")
    found = next((p for p in places if p.is_file()), None)
    if found is None:
        raise SystemExit("The licence of Python is missing: " + ", ".join(map(str, places)))
    return found


def write(folder: Path, version: str) -> Path:
    """Everything into ``folder``, which is emptied first."""
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    found = parts()
    texts = {name: licence_files(dist) for name, dist in found.items()}
    without = [name for name in NEEDED if not texts.get(name)]
    if without:
        raise SystemExit("No licence text found for: " + ", ".join(without))
    shutil.copyfile(ROOT / "LICENSE", folder / "LICENSE.txt")
    shutil.copyfile(texts[GPL_FROM][0], folder / "GPL-3.0.txt")
    shutil.copyfile(texts[LGPL_FROM][0], folder / "LGPL-3.0.txt")
    rows = []
    for name, dist in found.items():
        for file in texts[name]:
            target = folder / name / "-".join(file.parts[file.parts.index(next(p for p in file.parts if p.endswith(".dist-info"))) + 1:]).removeprefix("licenses-")
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(file, target if target.suffix in (".txt", ".md") else target.with_name(target.name + ".txt"))
        if name != "qrcodegen":
            rows.append(f"{dist.metadata['Name']} {dist.version}: {licence_name(dist)}{f', folder {chr(34)}{name}{chr(34)}' if texts[name] else ''}\n    {home_of(dist)}\n")
    for name, file in (("python", python_licence()), ("qrcodegen", ROOT / "packaging" / "third_party" / "qrcodegen" / "LICENSE.md"),
                       ("openssl", next(f for f in texts["cryptography"] if "APACHE" in f.name))):
        (folder / name).mkdir(exist_ok=True)
        shutil.copyfile(file, folder / name / ("LICENSE.md" if file.suffix == ".md" else "LICENSE.txt"))
    overview = HEAD.format(version=version, repo=REPO) + "".join(rows) + TAIL.format(python=sys.version.split()[0])
    (folder / "README.txt").write_text(overview, encoding="utf-8", newline="\n")
    return folder


if __name__ == "__main__":
    print(write(Path(sys.argv[1]), (ROOT / "VERSION").read_text(encoding="utf-8").strip()))
