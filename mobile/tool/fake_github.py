"""A pretend GitHub for the test of the Android updater (v2.5.2, packaging/android_tour.sh).

    python mobile/tool/fake_github.py --port 18791 99.0.0=app-release.apk 2.7.2=old.apk

Answers /releases and /releases/tags/v… like GitHub's API with finished releases, serves their files and, under /main/,
the change logs of this folder (v2.7.5). Listens only on this computer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=18791)
    a.add_argument("apks", nargs="+", metavar="VERSION=APK")
    args = a.parse_args()
    files = {f"/main/{p.relative_to(ROOT).as_posix()}": p.read_bytes() for where in ("", "docs/", "docs/i18n/*/") for p in ROOT.glob(where + "CHANGELOG*.md")}
    releases = {}
    apks = {str(p): p for p in (ROOT / "mobile/android-native").rglob("*.apk")}  # it serves no other files
    for version, path in (x.split("=", 1) for x in args.apks):
        name = f"SteamIdleAutomation-v{version}-Android.apk"
        apk = apks[os.path.abspath(path)].read_bytes()
        files[f"/{name}"] = apk
        releases[version] = {"tag_name": f"v{version}", "prerelease": False, "draft": False, "assets": [{
            "name": name, "size": len(apk), "digest": "sha256:" + hashlib.sha256(apk).hexdigest(), "browser_download_url": f"/{name}"}]}

    class Web(BaseHTTPRequestHandler):
        def answer(self) -> bytes | None:
            if self.path in files:
                return files[self.path]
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
