"""Keep both apps on the newest SQLite (v3.7.6).

The Flutter app compiles SQLite from the official amalgamation in ``third_party/sqlite``
(see the ``hooks`` section of flutter_preview/pubspec.yaml). Only ``VERSION.json`` is in
git: ``--fetch`` downloads ``sqlite3.c``/``sqlite3.h`` of the pinned version (SHA3-checked)
before every Flutter build, so code scanners do not report upstream SQLite code as ours. The Windows Python app
replaces the ``sqlite3.dll`` of the Python it is built with by the official DLL of the
same version. ``third_party/sqlite/VERSION.json`` pins that version and the SHA3-256 of
every file taken from sqlite.org, so every build is reproducible and checked.

    python packaging/sqlite_latest.py --check            # exit 1 if sqlite.org has a newer release
    python packaging/sqlite_latest.py --update           # pin the newest release + its hashes
    python packaging/sqlite_latest.py --fetch            # sqlite3.c/.h of the pinned version
    python packaging/sqlite_latest.py --windows-dll x64 DIR   # official sqlite3.dll of the pinned version
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "third_party" / "sqlite"
PINNED = VENDOR / "VERSION.json"
SITE = "https://sqlite.org/"
DOWNLOADS = SITE + "download.html"
WINDOWS_ARCHES = ("x64", "arm64")
_UA = {"User-Agent": "steam-idle-automation-build"}


def _get(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers=_UA)
    with urllib.request.urlopen(req, timeout=timeout) as res:  # noqa: S310 (fixed https host)
        return res.read()


def parse_downloads(html: str) -> dict:
    """The machine-readable ``PRODUCT,version,url,size,sha3`` lines of download.html."""
    files: dict[str, dict] = {}
    version = ""
    for line in html.splitlines():
        m = re.match(r"^PRODUCT,(\d+\.\d+\.\d+),([^,]+),(\d+),([0-9a-f]{64})$", line.strip())
        if not m:
            continue
        version = version or m.group(1)
        url = m.group(2)
        name = url.rsplit("/", 1)[-1]
        if name.startswith("sqlite-amalgamation-"):
            files["amalgamation"] = {"url": url, "sha3": m.group(4)}
        for arch in WINDOWS_ARCHES:
            if name.startswith(f"sqlite-dll-win-{arch}-"):
                files[f"dll-{arch}"] = {"url": url, "sha3": m.group(4)}
    if not version or "amalgamation" not in files:
        raise ValueError("sqlite.org download page has no PRODUCT lines")
    return {"version": version, "files": files}


def latest() -> dict:
    return parse_downloads(_get(DOWNLOADS).decode("utf-8", "replace"))


def pinned() -> dict:
    return json.loads(PINNED.read_text(encoding="utf-8"))


def _vtuple(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.split("."))


def _fetch_checked(entry: dict) -> bytes:
    data = _get(SITE + entry["url"], timeout=120)
    digest = hashlib.sha3_256(data).hexdigest()
    if digest != entry["sha3"]:
        raise ValueError(f"SHA3-256 mismatch for {entry['url']}: {digest}")
    return data


def _has_version(path: Path, version: str) -> bool:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return f'#define SQLITE_VERSION        "{version}"' in text


def fetch() -> str:
    """Put ``sqlite3.c`` and ``sqlite3.h`` of the pinned version into third_party/sqlite."""
    info = pinned()
    version = info["version"]
    if all(_has_version(VENDOR / n, version) for n in ("sqlite3.c", "sqlite3.h")):
        return version
    data = _fetch_checked(info["files"]["amalgamation"])
    VENDOR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for name in ("sqlite3.c", "sqlite3.h"):
            member = next(n for n in z.namelist() if n.endswith("/" + name))
            (VENDOR / name).write_bytes(z.read(member))
    if not _has_version(VENDOR / "sqlite3.c", version):
        raise ValueError(f"amalgamation is not SQLite {version}")
    return version


def update() -> str:
    info = latest()
    PINNED.write_text(json.dumps(info, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return fetch()


def windows_dll(arch: str, target: Path) -> Path:
    """Extract the official sqlite3.dll of the pinned version into ``target``."""
    entry = pinned()["files"][f"dll-{arch}"]
    with zipfile.ZipFile(io.BytesIO(_fetch_checked(entry))) as z:
        dll = z.read("sqlite3.dll")
    target.mkdir(parents=True, exist_ok=True)
    out = target / "sqlite3.dll"
    out.write_bytes(dll)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--windows-dll", nargs=2, metavar=("ARCH", "DIR"))
    args = ap.parse_args(argv)
    if args.update:
        print(f"third_party/sqlite: SQLite {update()}")
        return 0
    if args.fetch:
        print(f"third_party/sqlite: SQLite {fetch()} (sqlite3.c, sqlite3.h)")
        return 0
    if args.windows_dll:
        print(windows_dll(args.windows_dll[0], Path(args.windows_dll[1])))
        return 0
    have = pinned()["version"]
    if args.check:
        newest = latest()["version"]
        if _vtuple(newest) > _vtuple(have):
            print(f"::error::SQLite {newest} is out, third_party/sqlite has {have}. "
                  "Run: python packaging/sqlite_latest.py --update")
            return 1
        print(f"SQLite {have} is the newest release")
        return 0
    print(have)
    return 0


if __name__ == "__main__":
    sys.exit(main())
