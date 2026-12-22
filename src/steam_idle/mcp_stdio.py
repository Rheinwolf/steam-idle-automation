"""AI assistants: the small bridge an AI app starts itself (MCP over stdio).

Most desktop AI apps (Claude Desktop, Cursor, LM Studio, Gemini CLI, Codex …)
start an MCP server as a program and talk to it through stdin/stdout. This is
that program::

    SteamIdleAutomation.exe --mcp            (packaged)
    python -m steam_idle.mcp_stdio            (from source, PYTHONPATH=src)

It does not control anything itself: every message goes to the running
program's endpoint ``http://127.0.0.1:<ai_port>/mcp`` with the AI key. Port and
key are read from ``config.json`` in the data folder at every message, so the AI
app needs no key in its own settings and a *New key* or a port change works
without touching it. When the program is not running (or AI access is off),
it still answers – with a clear "please start the program" message instead of a
broken connection.

Only ``ai_enabled``, ``ai_port`` and ``ai_key`` are read from the config file.
"""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, BinaryIO, Optional

from . import __version__, mcp_core, secret_box

TIMEOUT = 30.0


def _inside(path: str, base: str) -> Optional[str]:
    """The real path of ``path`` if it lies inside ``base`` (after resolving links), else None."""
    real = os.path.realpath(path)
    root = os.path.realpath(base).rstrip(os.sep)
    if real.startswith(root + os.sep):
        return real
    return None


def data_dir() -> Path:
    """The program's data folder. ``SIA_DATA_DIR`` (build smoke test, tests) is only honoured
    for a folder inside the system temp folder."""
    override = os.environ.get("SIA_DATA_DIR", "").strip()
    if override:
        safe = _inside(override, tempfile.gettempdir())
        if safe:
            return Path(safe)
    from . import config as cfg
    return cfg.resolve_data_dir()        # this process may live longer than the folder it started with


def config_file(folder: Optional[Path] = None) -> Optional[Path]:
    """``config.json`` in the data folder; None if a link points it somewhere else."""
    base = os.fspath(folder or data_dir())
    safe = _inside(os.path.join(base, "config.json"), base)
    return Path(safe) if safe else None


def read_connection(folder: Optional[Path] = None) -> tuple[bool, int, str]:
    """(enabled, port, key) from config.json; (False, default, "") when unreadable."""
    from .ai_server import DEFAULT_PORT
    path = config_file(folder)
    if path is None:
        return False, DEFAULT_PORT, ""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, DEFAULT_PORT, ""
    if not isinstance(data, dict):
        return False, DEFAULT_PORT, ""
    try:
        port = max(1024, min(int(data.get("ai_port") or DEFAULT_PORT), 65535))
    except (TypeError, ValueError):
        port = DEFAULT_PORT
    key, _ok = secret_box.open_value(data.get("ai_key") or "")  # v3.6.5: sealed with the Windows login
    return data.get("ai_enabled") is True, port, key


class Proxy:
    def __init__(self, folder: Optional[Path] = None) -> None:
        self.folder = folder
        self.offline = mcp_core.McpCore(None, version=__version__, docs=mcp_core.docs_dir())

    def forward(self, payload: Any) -> Any:
        enabled, port, key = read_connection(self.folder)
        if enabled and key:
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/mcp", data=json.dumps(payload).encode("utf-8"), method="POST",
                headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                         "Authorization": f"Bearer {key}", **mcp_core.request_headers(payload)})
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # never via a proxy
            try:
                with opener.open(req, timeout=TIMEOUT) as res:
                    raw = res.read()
                    return json.loads(raw.decode("utf-8")) if raw.strip() else None
            except urllib.error.HTTPError as err:
                if err.code == 202:
                    return None
                if err.code in (401, 429):
                    return self._fallback(payload, "Steam Idle Automation refused the AI key (it changed, or "
                                                   "too many wrong tries). Restart this AI app; if it keeps "
                                                   "happening, use 'Connect' in Settings -> AI assistants again.")
                if err.code in (400, 404):  # 2026-07-28: protocol errors come with their own status
                    try:
                        answer = json.loads(err.read().decode("utf-8"))
                    except (OSError, ValueError):
                        answer = None
                    if isinstance(answer, dict) and answer.get("jsonrpc") == "2.0":
                        return answer
            except (OSError, ValueError):
                pass
        return self._fallback(payload, mcp_core.APP_OFFLINE)

    def _fallback(self, payload: Any, message: str) -> Any:
        self.offline.offline_message = message
        return self.offline.handle_payload(payload)


def _binary_stdio() -> tuple[BinaryIO, BinaryIO]:
    """stdin/stdout as bytes – also in the windowed .exe, where ``sys.stdin`` is None
    although the AI app passed pipes (Windows hands them over as standard handles)."""
    inp = getattr(sys.stdin, "buffer", None)
    out = getattr(sys.stdout, "buffer", None)
    if (inp is None or out is None) and sys.platform == "win32":
        import ctypes
        import msvcrt
        k32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        if inp is None:
            h = k32.GetStdHandle(-10)
            inp = os.fdopen(msvcrt.open_osfhandle(h, os.O_RDONLY | os.O_BINARY), "rb", buffering=0)
        if out is None:
            h = k32.GetStdHandle(-11)
            out = os.fdopen(msvcrt.open_osfhandle(h, os.O_WRONLY | os.O_BINARY), "wb", buffering=0)
    if inp is None or out is None:
        raise SystemExit("no stdin/stdout")
    return inp, out  # type: ignore[return-value]


def serve(inp: BinaryIO, out: BinaryIO, proxy: Optional[Proxy] = None) -> None:
    proxy = proxy or Proxy()
    for raw in iter(inp.readline, b""):
        line = raw.strip()
        if not line:
            continue
        try:
            payload = json.loads(line.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            answer: Any = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            answer = proxy.forward(payload)
        if answer is not None:
            out.write(json.dumps(answer, ensure_ascii=False).encode("utf-8") + b"\n")
            out.flush()


def _load_everything(proxy: Proxy) -> None:
    """v3.9.3: import everything this bridge will ever need right at the start.

    The AI app keeps it running for days, so an update may swap the program
    files underneath it. A packaged program reads its modules from its own
    .exe: one imported only after the swap would come from the wrong file.
    """
    import encodings.idna  # noqa: F401  (urllib)
    import importlib
    for name in ("steam_idle.config", "steam_idle.ai_server", "steam_idle.key_vault",
                 "cryptography.exceptions", "cryptography.hazmat.primitives.ciphers.aead"):
        try:
            importlib.import_module(name)
        except ImportError:  # source start without "cryptography"
            pass
    try:
        read_connection(proxy.folder)
        for method in ("tools/list", "resources/list", "prompts/list"):
            proxy.offline.handle_payload({"jsonrpc": "2.0", "id": 0, "method": method})
    except Exception:  # noqa: BLE001 - only a warm-up, the real answer reports its own problems
        pass


def main() -> int:
    inp, out = _binary_stdio()
    # Anything else that prints must not end up in the protocol stream.
    sys.stdout = sys.stderr if sys.stderr is not None else io.StringIO()
    proxy = Proxy()
    _load_everything(proxy)
    try:
        serve(inp, out, proxy)
    except (KeyboardInterrupt, BrokenPipeError):
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
