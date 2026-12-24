"""Everything that repeats the MCP interface of ``steam_idle.mcp_core``, made from that one source:

* ``integrations/claude-plugin/server/offline.json`` – what the Claude plugin answers while the program is closed
* ``steam-idle.mcpb`` (Claude Desktop extension = the plugin folder's manifest, icon and server as a ZIP)

``python packaging/gen_mcp_files.py`` writes them, ``--check`` only compares (CI, tests/test_mcp_plugin.py).
The extension carries the program's version (VERSION). ``--check`` ignores an older version number, so a new
release needs no commit for it: the builds and the release make fresh files (``--mcpb`` = only that one,
as ``SteamIdleAutomation-v<version>-Claude-Extension.mcpb`` in the main folder, for the release page).
"""
from __future__ import annotations

import io
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import mcp_core  # noqa: E402

PLUGIN = ROOT / "integrations" / "claude-plugin"
OFFLINE = PLUGIN / "server" / "offline.json"
ICON = PLUGIN / "icon.png"
MCPB_FILES = ("manifest.json", "icon.png", "server/index.js", "server/offline.json")
MCPB_TARGETS = (ROOT / "assets" / "steam-idle.mcpb",)

NOT_CONNECTED = ("Steam Idle Automation has not opened the door for Claude yet. Ask the user to start the program, "
                 "turn on Settings -> AI assistants -> 'Allow AI assistants' and click 'Connect Claude' there. "
                 "No restart of Claude is needed afterwards.")
WRONG_KEY = ("Steam Idle Automation refused the key (it changed, or too many wrong tries). Ask the user to click "
             "'Connect Claude' in Settings -> AI assistants again.")


def program_version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def offline_json(version: str) -> bytes:
    data = {
        "bridgeVersion": version,
        "serverInfo": {"name": mcp_core.SERVER_NAME, "title": "Steam Idle Automation", "version": version},
        "protocolVersions": list(mcp_core.PROTOCOL_VERSIONS),
        "modernVersions": list(mcp_core.MODERN_VERSIONS),
        "instructions": mcp_core.INSTRUCTIONS,
        "about": mcp_core.ABOUT,
        "appOffline": mcp_core.APP_OFFLINE,
        "notConnected": NOT_CONNECTED,
        "wrongKey": WRONG_KEY,
        "tools": mcp_core.TOOLS,
        "prompts": mcp_core.PROMPTS,
    }
    return (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def mcpb(offline: bytes, version: str) -> bytes:
    """The extension file; stored without compression and with a fixed date, so it is the same on every PC."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for name in MCPB_FILES:
            raw = offline if name == "server/offline.json" else (PLUGIN / name).read_bytes()
            if not name.endswith(".png"):
                raw = raw.replace(b"\r\n", b"\n")  # Windows checkout
            if name == "manifest.json":
                manifest = {**json.loads(raw), "version": version}
                raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o644 << 16
            z.writestr(info, raw)
    return buf.getvalue()


def outputs(version: str) -> dict[Path, bytes]:
    offline = offline_json(version)
    bundle = mcpb(offline, version)
    return {OFFLINE: offline, **{t: bundle for t in MCPB_TARGETS}}


def stale() -> list[str]:
    try:
        version = str(json.loads(OFFLINE.read_text(encoding="utf-8"))["bridgeVersion"])
    except (OSError, ValueError, KeyError):
        version = program_version()
    out = []
    for path, want in outputs(version).items():
        have = path.read_bytes() if path.is_file() else b""
        if path.suffix != ".mcpb":
            have = have.replace(b"\r\n", b"\n")
        if have != want:
            out.append(path.relative_to(ROOT).as_posix())
    return out


def main() -> int:
    if "--check" in sys.argv[1:]:
        old = stale()
        for name in old:
            print(f"out of date: {name} – run python packaging/gen_mcp_files.py")
        return 1 if old else 0
    if "--mcpb" in sys.argv[1:]:
        version = program_version()
        target = ROOT / f"SteamIdleAutomation-v{version}-Claude-Extension.mcpb"
        target.write_bytes(mcpb(offline_json(version), version))
        print(target.name)
        return 0
    for path, raw in outputs(program_version()).items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        print(f"{path.relative_to(ROOT).as_posix()}  {len(raw)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
