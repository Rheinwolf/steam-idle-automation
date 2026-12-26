"""A pretend GitHub for the test of the Android updater (v4.9.0, packaging/android_tour.sh).

    python mobile/tool/fake_github.py --port 18791 99.0.0=app-release.apk 5.1.0=old.apk

Answers /releases and /releases/tags/v… like GitHub's API with finished releases, serves their files and, under /main/,
the change logs of this folder (v5.1.3). Listens only on this computer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOGS = re.compile(r"/main/((?:docs/i18n/[A-Za-z-]+/)?CHANGELOG(?:-[A-Za-z]+)?\.md)")


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=18791)
    a.add_argument("apks", nargs="+", metavar="VERSION=APK")
    args = a.parse_args()
    files, releases = {}, {}
    for version, path in (x.split("=", 1) for x in args.apks):
        name = f"SteamIdleAutomation-v{version}-Android.apk"
        files[f"/{name}"] = apk = Path(path).read_bytes()
        releases[version] = {"tag_name": f"v{version}", "prerelease": False, "draft": False, "assets": [{
            "name": name, "size": len(apk), "digest": "sha256:" + hashlib.sha256(apk).hexdigest(), "browser_download_url": f"/{name}"}]}

    class Web(BaseHTTPRequestHandler):
        def answer(self) -> bytes | None:
            if self.path in files:
                return files[self.path]
            if log := LOGS.fullmatch(self.path):
                file = ROOT / log[1]
                return file.read_bytes() if file.is_file() else None
            found = list(releases.values()) if self.path == "/releases" else releases.get(self.path.removeprefix("/releases/tags/v"))
            return None if found is None else json.dumps(found).replace('_url": "/', f'_url": "http://{self.headers["Host"]}/').encode()

        def do_GET(self) -> None:
            body = self.answer()
            if body is None:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    print(f"pretend GitHub with {', '.join('v' + v for v in releases)} on port {args.port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", args.port), Web).serve_forever()


if __name__ == "__main__":
    main()
