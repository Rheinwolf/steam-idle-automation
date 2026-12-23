"""Packs the Decky plugin (integrations/steam-deck) as the ZIP that Decky Loader installs.

    python packaging/steam_deck.py [output folder]     # …/SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip
    python packaging/steam_deck.py --stamp             # after `npm run build`: notes what dist/ was built from

Only the standard library is needed: the built ``dist/index.js`` is in the repository. ``dist/source.sha256``
holds the checksum of the sources, so a test notices when somebody forgets to build again.
"""
from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "integrations" / "steam-deck"
STAMP = PLUGIN / "dist" / "source.sha256"
FOLDER = "steam-idle-automation"        # Decky wants exactly one folder at the top of the ZIP
FILES = ("plugin.json", "package.json", "main.py", "README.md", "LICENSE", "dist/index.js")


def _text(path: Path) -> bytes:
    """The same bytes on every system, whatever line ends Git checked out."""
    return path.read_bytes().replace(b"\r\n", b"\n")


def source_hash() -> str:
    """Everything that ends up in dist/index.js."""
    files = sorted((PLUGIN / "src").rglob("*"), key=lambda p: p.relative_to(PLUGIN).as_posix())
    files = [p for p in files if p.is_file()] + [PLUGIN / n for n in ("package-lock.json", "plugin.json",
                                                                      "rollup.config.js", "tsconfig.json")]
    digest = hashlib.sha256()
    for path in files:
        digest.update(path.relative_to(PLUGIN).as_posix().encode() + b"\0" + _text(path) + b"\0")
    return digest.hexdigest()


def contents(version: str) -> dict[str, bytes]:
    names = [*FILES, *(p.relative_to(PLUGIN).as_posix() for p in sorted((PLUGIN / "py_modules").rglob("*.py")))]
    out = {name: _text(PLUGIN / name) for name in names}
    package = json.loads(out["package.json"])
    package["version"] = version            # Decky shows this number
    out["package.json"] = (json.dumps(package, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    return out


def build(folder: Path, version: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"SteamIdleAutomation-v{version}-Steam-Deck.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in contents(version).items():
            info = zipfile.ZipInfo(f"{FOLDER}/{name}", (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data)
    return target


def main(argv: list[str]) -> int:
    if argv == ["--stamp"]:
        STAMP.write_text(source_hash() + "\n", encoding="ascii", newline="\n")
        return 0
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    print(build(Path(argv[0]) if argv else ROOT / "dist", version))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
