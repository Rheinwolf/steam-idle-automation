"""A pretend GitHub for the test of the Android updater (v4.9.0, packaging/android_tour.sh).

    python mobile/tool/fake_github.py --port 18791 --version 99.0.0 --apk app-release.apk

Answers /releases like GitHub's API with one finished release and serves its file. Listens only on this computer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=18791)
    a.add_argument("--version", required=True)
    a.add_argument("--apk", type=Path, required=True)
    args = a.parse_args()
    apk = args.apk.read_bytes()
    name = f"SteamIdleAutomation-v{args.version}-Android.apk"

    class Web(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/releases":
                body = json.dumps([{"tag_name": f"v{args.version}", "prerelease": False, "draft": False, "assets": [{
                    "name": name, "size": len(apk), "digest": "sha256:" + hashlib.sha256(apk).hexdigest(),
                    "browser_download_url": f"http://{self.headers['Host']}/{name}"}]}]).encode()
            elif self.path == f"/{name}":
                body = apk
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    print(f"pretend GitHub with v{args.version} on port {args.port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", args.port), Web).serve_forever()


if __name__ == "__main__":
    main()
