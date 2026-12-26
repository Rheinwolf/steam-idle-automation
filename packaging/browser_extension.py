"""Packs the browser extension (integrations/browser-extension) for the release page.

    python packaging/browser_extension.py          # SteamIdleAutomation-vX.Y.Z-Browser-Extension.zip in the project folder

One ZIP with the folders ``chrome`` and ``firefox``: the same files that the program puts on the PC
(``steam_idle.browser_link``). Only the standard library is needed.
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from steam_idle import browser_link  # noqa: E402


def build(folder: Path, version: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"SteamIdleAutomation-v{version}-Browser-Extension.zip"
    readme = (browser_link.source_dir() / "README.md").read_bytes().replace(b"\r\n", b"\n")
    parts = {f"{kind}/{name}": data for kind in browser_link.KINDS for name, data in browser_link.files(kind, version).items()}
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
        for name, data in {"README.md": readme, **parts}.items():
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data)
    return target


if __name__ == "__main__":
    print(build(ROOT, (ROOT / "VERSION").read_text(encoding="utf-8").strip()))
