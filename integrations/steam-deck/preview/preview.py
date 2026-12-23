"""Tries the plugin without a Steam Deck: real main.py + real dist/index.js + real remote server with made-up games.

    npm run preview && python3 preview/preview.py       # then open http://127.0.0.1:8900/?lang=german

The pretend PC listens on 127.0.0.1:8765 with the code TESTTEST. Steam's own controls are only imitated.
"""
import asyncio
import json
import logging
import os
import socket
import sys
import tempfile
import threading
import types
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent
ROOT = PLUGIN.parent.parent
sys.path[:0] = [str(PLUGIN), str(ROOT / "mobile" / "tool"), str(ROOT / "src")]
FILES = {"/": (HERE / "index.html", "text/html"), "/steam.js": (HERE / "out" / "steam.js", "text/javascript"),
         "/dist/index.js": (PLUGIN / "dist" / "index.js", "text/javascript")}
events: list = []


async def emit(*args):
    events.append(args)


work = Path(tempfile.mkdtemp(prefix="sia_deck_preview_"))
sys.modules["decky"] = types.SimpleNamespace(DECKY_PLUGIN_SETTINGS_DIR=str(work / "settings"), emit=emit,
                                             DECKY_PLUGIN_VERSION=(ROOT / "VERSION").read_text().strip(),
                                             logger=logging.getLogger("deck"))
import fake_pc  # noqa: E402
import main  # noqa: E402
from sia_deck import remote  # noqa: E402
from steam_idle.remote_server import RemoteServer  # noqa: E402
from steam_idle.remote_tls import CertStore  # noqa: E402

socket.gethostname = lambda: "GAMING-PC"
plugin = main.Plugin()
loop = asyncio.new_event_loop()
bridge = fake_pc.FakeBridge()
server = RemoteServer(bridge, version=(ROOT / "VERSION").read_text().strip())
real_broadcast = remote.broadcast
remote.broadcast = lambda port, wait=1.0, targets=(): real_broadcast(port, wait, ("127.0.0.1",))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_args):
        pass

    def _send(self, raw: bytes, kind: str):
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        hit = FILES.get(self.path.split("?")[0])
        if hit is None:
            self.send_error(404)
        else:
            self._send(hit[0].read_bytes(), hit[1])

    def do_POST(self):
        name, *args = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        result = None
        if name != "poll":
            result = asyncio.run_coroutine_threadsafe(getattr(plugin, name)(*args), loop).result(60)
        out, events[:] = list(events), []
        self._send(json.dumps({"result": result, "events": out}).encode(), "application/json")


def start(port: int = 8900) -> None:
    server.start(8765, "TESTTEST", host="127.0.0.1", tls=CertStore(work / "certs").create("GAMING-PC"),
                 pair_secret="preview-secret-0123456789-abcdef")
    threading.Thread(target=loop.run_forever, daemon=True).start()
    asyncio.run_coroutine_threadsafe(plugin._main(), loop).result()
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    print("http://127.0.0.1:8900/   PC: 127.0.0.1:8765   code: TESTTEST", flush=True)
    os.chdir(work)
    start()
