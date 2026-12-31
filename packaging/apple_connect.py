"""v2.0.6: talks to App Store Connect and AltStore PAL for the iPhone app (guide: docs/APPLE.md).

  apple_connect.py has-build <version>        exit 0 when this version is already uploaded
  apple_connect.py look                       what Apple knows about the app right now
  apple_connect.py submit <version>           hands ONE version to Apple for notarization (started by a person)
  apple_connect.py site <version>             fetches the finished package and writes the AltStore source to site/

The keys come from APPLE_API_KEY_ID, APPLE_API_ISSUER_ID and APPLE_API_KEY_P8. Contracts, contact details and
the first set-up stay with the person who owns the Apple account; this script never accepts or invents them.
"""
from __future__ import annotations

import base64
import io
import json
import os
import re
import shutil
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
APPLE = "https://api.appstoreconnect.apple.com"
ALTSTORE = "https://api.altstore.io"
BUNDLE = "io.github.rheinwolf.steamidle.remote"
REPO = "https://github.com/rheinwolf/steam-idle-automation"
SITE = "https://rheinwolf.github.io/steam-idle-automation"
EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY", "READY_FOR_REVIEW"}
OPEN_SUBMISSION = "READY_FOR_REVIEW,WAITING_FOR_REVIEW,IN_REVIEW,UNRESOLVED_ISSUES"
MAX_PACKAGE = 500 * 1024 * 1024

ABOUT = ("Remote control for the free, open source program Steam Idle Automation on your own PC. "
         "The program makes Steam count playtime without anyone playing, can unlock achievements and can claim free games. "
         "This app shows what the program is doing and starts or stops it.\n\n"
         "Steam's rules do not allow this kind of automation. Steam can restrict your account. You use it at your own risk.\n\n"
         "Not an official product of Valve. Steam is a trademark of Valve Corporation.")
ABOUT_DE = ("Fernbedienung für das kostenlose, quelloffene Programm Steam Idle Automation auf deinem eigenen PC. "
            "Das Programm lässt Steam Spielzeit zählen, ohne dass jemand spielt, kann Errungenschaften freischalten und "
            "Gratis-Spiele abholen. Diese App zeigt, was das Programm gerade tut, und startet oder stoppt es.\n\n"
            "Steams Regeln erlauben solche Automatik nicht. Steam kann dein Konto einschränken. Du benutzt sie auf eigene Gefahr.\n\n"
            "Kein offizielles Produkt von Valve. Steam ist eine Marke der Valve Corporation.")
REVIEW_NOTES = f"""What the app does, plainly: it is the remote control for a free, open source Windows, Mac and Linux program \
({REPO}) that the user runs on their own PC. That program makes Steam count playtime for games nobody is playing, can unlock Steam \
achievements and can claim free games. Steam's rules do not allow this, and the app says so (gear symbol > About). \
The app is not made or endorsed by Valve and says that too.

How to try it without the PC program: tap "Try the demo" on the start screen, or gear symbol > About > "Try the demo". \
The demo answers every page with invented games and is marked "Demo" at the top the whole time. Nothing is sent to Steam or to a PC. \
No account and no sign-in are needed.

With a real PC the app pairs by scanning a QR code shown by the PC program (camera) and talks to it directly in the home network \
(local network permission). There is no server of ours, no tracking, no advertising and nothing to buy."""


class AppleError(RuntimeError):
    """An answer the person has to read; [code] is the HTTP status."""

    def __init__(self, text: str, code: int = 0) -> None:
        super().__init__(text)
        self.code = code


def token(key_id: str, issuer: str, p8: str, now: int | None = None) -> str:
    """The signed ticket Apple wants with every request (ES256, valid for 15 minutes)."""
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature

    def b64(raw: bytes) -> str:
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    now = int(time.time()) if now is None else now
    head = {"alg": "ES256", "kid": key_id, "typ": "JWT"}
    body = {"iss": issuer, "iat": now, "exp": now + 900, "aud": "appstoreconnect-v1"}
    text = b64(json.dumps(head).encode()) + "." + b64(json.dumps(body).encode())
    key = serialization.load_pem_private_key(p8.strip().encode() + b"\n", None)
    r, s = decode_dss_signature(key.sign(text.encode(), ec.ECDSA(hashes.SHA256())))  # type: ignore[union-attr,call-arg]
    return text + "." + b64(r.to_bytes(32, "big") + s.to_bytes(32, "big"))


def http(method: str, url: str, headers: dict[str, str], body: bytes | None) -> tuple[int, bytes]:
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as answer:
            data = answer.read(MAX_PACKAGE + 1)
            if len(data) > MAX_PACKAGE:
                raise AppleError("The answer is too big.")
            return answer.status, data
    except urllib.error.HTTPError as e:
        return e.code, e.read()


class Connect:
    def __init__(self, ticket=None, send=http, sleep=time.sleep) -> None:
        self.ticket = ticket or (lambda: token(os.environ["APPLE_API_KEY_ID"].strip(), os.environ["APPLE_API_ISSUER_ID"].strip(),
                                               os.environ["APPLE_API_KEY_P8"]))
        self.send, self.sleep = send, sleep

    def call(self, method: str, path: str, data: dict | None = None, **query: str) -> dict:
        url = APPLE + path + ("?" + urllib.parse.urlencode(query) if query else "")
        body = json.dumps({"data": data}).encode() if data is not None else None
        code, raw = self.send(method, url, {"Authorization": f"Bearer {self.ticket()}", "Content-Type": "application/json"}, body)
        answer = json.loads(raw) if raw.strip() else {}
        if code >= 400:
            errors = answer.get("errors") or [{"title": f"HTTP {code}"}]
            raise AppleError("; ".join(f"{e.get('title', '')} {e.get('detail', '')}".strip() for e in errors), code)
        return answer

    # -- reading ------------------------------------------------------------------------------------
    def app(self) -> dict:
        found = [a for a in self.call("GET", "/v1/apps", **{"filter[bundleId]": BUNDLE})["data"]
                 if a["attributes"]["bundleId"] == BUNDLE]  # Apple's filter also finds longer names
        if not found:
            raise AppleError("App Store Connect does not know the app yet: create it there first (docs/APPLE.md).")
        return found[0]

    def build(self, app: str, version: str) -> dict | None:
        found = self.call("GET", "/v1/builds", **{"filter[app]": app, "filter[preReleaseVersion.version]": version,
                                                  "sort": "-uploadedDate", "limit": "1"})["data"]
        return found[0] if found else None

    def ready_build(self, app: str, version: str, tries: int = 40) -> dict:
        """Apple checks an upload for some minutes before it can be used."""
        for left in range(tries, 0, -1):
            build = self.build(app, version)
            if not build:
                raise AppleError(f"No upload of {version} at Apple yet. Run the TestFlight upload first.")
            state = build["attributes"]["processingState"]
            if state == "VALID":
                return build
            if state != "PROCESSING":
                raise AppleError(f"Apple refused the upload of {version} ({state}).")
            if left > 1:
                self.sleep(30)
        raise AppleError(f"Apple is still checking the upload of {version}. Try again later.")

    def versions(self, app: str, **query: str) -> list[dict]:
        return self.call("GET", f"/v1/apps/{app}/appStoreVersions", **{"filter[platform]": "IOS", "limit": "20", **query})["data"]

    # -- handing one version to Apple ---------------------------------------------------------------
    def submit(self, version: str, news: str) -> str:
        app = self.app()["id"]
        build = self.ready_build(app, version)["id"]
        waiting = self.call("GET", "/v1/reviewSubmissions", **{"filter[app]": app, "filter[platform]": "IOS",
                                                               "filter[state]": OPEN_SUBMISSION})["data"]
        busy = [s for s in waiting if s["attributes"]["state"] != "READY_FOR_REVIEW"]
        if busy:
            raise AppleError(f"Apple is still looking at another version ({busy[0]['attributes']['state']}).")
        target = self._version(app, version)
        self.call("PATCH", f"/v1/appStoreVersions/{target}/relationships/build", {"type": "builds", "id": build})
        self._texts(target, news)
        self._notes(target)
        if waiting:
            draft = waiting[0]["id"]
        else:
            draft = self.call("POST", "/v1/reviewSubmissions", {
                "type": "reviewSubmissions", "attributes": {"platform": "IOS"},
                "relationships": {"app": {"data": {"type": "apps", "id": app}}}})["data"]["id"]
        try:
            self.call("POST", "/v1/reviewSubmissionItems", {"type": "reviewSubmissionItems", "relationships": {
                "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": draft}},
                "appStoreVersion": {"data": {"type": "appStoreVersions", "id": target}}}})
        except AppleError as e:
            if not waiting or e.code != 409:  # 409 with an old draft: the version is already in it
                raise
        self.call("PATCH", f"/v1/reviewSubmissions/{draft}", {"type": "reviewSubmissions", "id": draft, "attributes": {"submitted": True}})
        return target

    def _version(self, app: str, version: str) -> str:
        """The entry of this version, always with the review type "notarization" (never the App Store)."""
        wanted = {"versionString": version, "reviewType": "NOTARIZATION", "releaseType": "AFTER_APPROVAL"}
        known = self.versions(app)
        same = [v for v in known if v["attributes"]["versionString"] == version]
        if same and same[0]["attributes"]["appVersionState"] not in EDITABLE:
            raise AppleError(f"{version} is already with Apple ({same[0]['attributes']['appVersionState']}).")
        draft = same or [v for v in known if v["attributes"]["appVersionState"] in EDITABLE]
        if draft:
            self.call("PATCH", f"/v1/appStoreVersions/{draft[0]['id']}", {"type": "appStoreVersions", "id": draft[0]["id"], "attributes": wanted})
            return draft[0]["id"]
        return self.call("POST", "/v1/appStoreVersions", {
            "type": "appStoreVersions", "attributes": {"platform": "IOS", **wanted},
            "relationships": {"app": {"data": {"type": "apps", "id": app}}}})["data"]["id"]

    def _texts(self, version: str, news: str) -> None:
        for loc in self.call("GET", f"/v1/appStoreVersions/{version}/appStoreVersionLocalizations")["data"]:
            german = loc["attributes"]["locale"].startswith("de")
            texts = {"description": ABOUT_DE if german else ABOUT, "supportUrl": REPO + "/blob/main/SUPPORT.md"}
            entry = {"type": "appStoreVersionLocalizations", "id": loc["id"]}
            path = f"/v1/appStoreVersionLocalizations/{loc['id']}"
            try:
                self.call("PATCH", path, {**entry, "attributes": {**texts, "whatsNew": news}})
            except AppleError as e:
                if e.code != 409:
                    raise
                self.call("PATCH", path, {**entry, "attributes": texts})  # the very first version has no "What's new"

    def _notes(self, version: str) -> None:
        texts = {"notes": REVIEW_NOTES, "demoAccountRequired": False}
        try:
            detail = self.call("GET", f"/v1/appStoreVersions/{version}/appStoreReviewDetail").get("data")
        except AppleError as e:
            if e.code != 404:
                raise
            detail = None
        if detail:
            self.call("PATCH", f"/v1/appStoreReviewDetails/{detail['id']}", {"type": "appStoreReviewDetails", "id": detail["id"], "attributes": texts})
        else:
            self.call("POST", "/v1/appStoreReviewDetails", {"type": "appStoreReviewDetails", "attributes": texts, "relationships": {
                "appStoreVersion": {"data": {"type": "appStoreVersions", "id": version}}}})
            detail = {"attributes": {}}
        if not detail["attributes"].get("contactEmail"):
            raise AppleError("Your contact details for Apple's reviewers are missing. Enter them once in App Store Connect "
                             "(the version page, App Review Information), then start this again. Nothing was submitted.")

    # -- the finished package -------------------------------------------------------------------------
    def package(self, version: str, tries: int = 20) -> tuple[str, bytes]:
        """Apple's id of the app and the package that AltStore prepared for it."""
        app = self.app()["id"]
        found = self.versions(app, **{"filter[versionString]": version})
        if not found:
            raise AppleError(f"{version} was never submitted to Apple.")
        try:
            adp = (self.call("GET", f"/v1/appStoreVersions/{found[0]['id']}/alternativeDistributionPackage").get("data") or {}).get("id")
        except AppleError as e:
            if e.code != 404:
                raise
            adp = None
        if not adp:
            raise AppleError(f"No package for {version} yet: Apple's state is {found[0]['attributes']['appVersionState']}.")
        asked = False
        for left in range(tries, 0, -1):
            code, raw = self.send("GET", f"{ALTSTORE}/adps/{urllib.parse.quote(adp, safe='')}", {}, None)
            answer = json.loads(raw) if code < 400 and raw.strip() else {}
            url = str(answer.get("downloadURL") or "")
            if url:
                if not url.startswith("https://"):
                    raise AppleError("AltStore named a download without encryption.")
                code, data = self.send("GET", url, {}, None)
                if code >= 400:
                    raise AppleError(f"The download from AltStore failed (HTTP {code}).")
                return app, data
            if not asked:  # not told by Apple yet: ask AltStore to prepare it
                self.send("POST", f"{ALTSTORE}/adps", {"Content-Type": "application/json"}, json.dumps({"adpID": adp}).encode())
                asked = True
            if left > 1:
                self.sleep(30)
        raise AppleError("AltStore is still preparing the package. Try again later.")


def unpack(data: bytes, target: Path) -> Path:
    """Unpacks the package byte for byte (Apple signs manifest.json) and returns the manifest."""
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        files = [i for i in z.infolist() if not i.is_dir() and not i.filename.startswith("__MACOSX/")]
        if sum(i.file_size for i in files) > MAX_PACKAGE:
            raise AppleError("The package is too big.")
        for i in files:
            path = PurePosixPath(i.filename)
            if path.is_absolute() or ".." in path.parts or "\\" in i.filename:
                raise AppleError(f"Suspicious name in the package: {i.filename}")
            out = target.joinpath(*path.parts)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(z.read(i))
    manifests = sorted(target.rglob("manifest.json"), key=lambda p: len(p.parts))
    if not manifests:
        raise AppleError("The package has no manifest.json.")
    return manifests[0]


def news(version: str, text: str | None = None) -> str:
    """What changed in the phone app, from its English change log, without Markdown."""
    text = (ROOT / "docs" / "CHANGELOG-Mobile.md").read_text(encoding="utf-8") if text is None else text
    part = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    lines = [re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line).replace("**", "").replace("`", "") for line in (part[1] if part else "").splitlines()]
    out = "\n".join(re.sub(r"^#+ ", "", re.sub(r"^- ", "• ", line)) for line in lines if line.strip())
    return out[:3900] or "Same version number as the PC program."


def rights(root: Path = ROOT) -> dict:
    """The rights AltStore shows; they must match the app exactly, so they are read from its files."""
    import plistlib
    app = root / "mobile" / "ios-native"
    info = plistlib.loads((app / "SIARemote/Resources/Info.plist").read_bytes())
    entitlements: set[str] = set()
    for path in app.rglob("*.entitlements"):
        if "build" not in path.relative_to(app).parts:
            entitlements |= set(plistlib.loads(path.read_bytes()))
    return {"entitlements": sorted(entitlements), "privacy": {k: v for k, v in sorted(info.items()) if k.endswith("UsageDescription")}}


def source(version: str, app_id: str, manifest: str, size: int, developer: str, when: str, shots: dict[str, list[dict]]) -> dict:
    a, b, c = (int(x) for x in version.split("."))
    icon = f"{SITE}/icon.png"
    return {
        "name": "SIA: Remote Control", "subtitle": "The remote control for Steam Idle Automation",
        "description": "The iPhone app of the free, open source program Steam Idle Automation. Not an official product of Valve.",
        "iconURL": icon, "website": REPO, "tintColor": "#5AA9FF",
        "apps": [{
            "name": "SIA: Remote Control", "bundleIdentifier": BUNDLE, "marketplaceID": app_id, "developerName": developer,
            "subtitle": "Shows and controls Steam Idle Automation on your PC", "localizedDescription": ABOUT,
            "iconURL": icon, "tintColor": "#5AA9FF", "category": "utilities", "screenshots": shots,
            "versions": [{"version": version, "buildVersion": str(a * 10000 + b * 100 + c), "date": when,
                          "localizedDescription": news(version), "downloadURL": f"{SITE}/{manifest}", "size": size, "minOSVersion": "17.0"}],
            "appPermissions": rights(),
        }],
        "news": [],
    }


def site(connect: Connect, version: str, out: Path, developer: str) -> None:
    app_id, data = connect.package(version)
    shutil.rmtree(out, ignore_errors=True)
    folder = out / "adp" / version
    folder.mkdir(parents=True)
    manifest = unpack(data, folder)
    pictures = ROOT / "docs" / "altstore"
    shots: dict[str, list[dict]] = {"iphone": [], "ipad": []}
    for picture in sorted(pictures.glob("*.png")):
        shutil.copyfile(picture, out / picture.name)
        width, height = struct.unpack(">II", picture.read_bytes()[16:24])  # AltStore wants the size of every iPad picture
        shots[picture.name.split("-")[0]].append({"imageURL": f"{SITE}/{picture.name}", "width": width, "height": height})
    icon = ROOT / "mobile/ios-native/SIARemote/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png"
    shutil.copyfile(icon, out / "icon.png")
    size = max(p.stat().st_size for p in folder.rglob("*") if p.is_file())  # the biggest variant of the app
    when = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    body = source(version, app_id, urllib.parse.quote(manifest.relative_to(out).as_posix()), size, developer, when, shots)
    (out / "altstore.json").write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    link = f"https://altstore.io/source/{SITE.removeprefix('https://')}/altstore.json?app={BUNDLE}"
    (out / "index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        "<title>SIA: Remote Control</title><body style=\"font:17px system-ui;max-width:34em;margin:3em auto;padding:0 1em\">"
        '<img src="icon.png" width="96" alt="" style="border-radius:22px"><h1>SIA: Remote Control</h1>'
        + "".join(f"<p>{p}</p>" for p in ABOUT.split("\n\n"))
        + f'<p><a href="{link}">Add to AltStore PAL</a></p><p>Source address: <code>{SITE}/altstore.json</code></p>'
        + f'<p><a href="{REPO}/blob/main/docs/PRIVACY-iPhone.md">Privacy policy</a> · <a href="{REPO}">Source code</a></p></body></html>\n',
        encoding="utf-8")


def clean_version(text: str) -> str:
    """"2.0.6" built again from its three numbers, or "" when it is anything else."""
    parts = text.split(".")
    if len(parts) != 3 or not all(p.isascii() and p.isdigit() and len(p) <= 3 for p in parts):
        return ""
    return ".".join(str(int(p)) for p in parts)


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("has-build", "look", "submit", "site"):
        print(__doc__)
        return 2
    version = clean_version(argv[1]) if len(argv) > 1 else ""
    if argv[0] != "look" and not version:
        print("::error::version must look like 2.0.6")
        return 2
    connect = Connect()
    try:
        if argv[0] == "has-build":
            build = connect.build(connect.app()["id"], version)
            print("already uploaded" if build else "not uploaded yet")
            return 0 if build else 1
        if argv[0] == "look":
            app = connect.app()
            print(app["attributes"]["name"], app["id"])
            for v in connect.versions(app["id"]):
                x = v["attributes"]
                print(f"{x['versionString']}: {x['appVersionState']} ({x.get('reviewType')})")
        elif argv[0] == "submit":
            connect.submit(version, news(version))
            print(f"{version} is with Apple now. Apple sends a mail with the result.")
        else:
            developer = os.environ.get("APPLE_DEVELOPER_NAME", "").strip() or "Rheinwolf"
            site(connect, version, ROOT / "site", developer)
            print(f"ready: {SITE}/altstore.json")
    except AppleError as e:
        print(f"::error::{e}")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
