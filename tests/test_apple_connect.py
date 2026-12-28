"""v2.0.6: the way to TestFlight and AltStore PAL, against a pretend Apple (nothing leaves the computer)."""

import base64
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLOWS = ROOT / ".github" / "workflows"
IOS = ROOT / "mobile" / "ios-native" / "SIARemote"
sys.path.insert(0, str(ROOT / "packaging"))
import apple_connect as ac  # noqa: E402


class FakeApple:
    """Answers like App Store Connect and AltStore and remembers every request that changes something."""

    def __init__(self, **over) -> None:
        self.changes: list[tuple[str, str, dict]] = []
        self.states = list(over.get("builds", ["VALID"]))
        self.versions = over.get("versions", [])
        self.submissions = over.get("submissions", [])
        self.contact = over.get("contact", "someone@example.com")
        self.first = over.get("first", False)
        self.waits = over.get("waits", 0)
        self.package = over.get("package", b"")
        self.url = over.get("url", "https://cdn.example/adp.zip")

    def __call__(self, method, url, headers, body):
        path = url.replace(ac.APPLE, "")
        data = json.loads(body) if body else {}
        if url.startswith(ac.ALTSTORE):
            if method == "POST":
                self.changes.append((method, url, data))
                return 200, b"{}"
            self.waits -= 1
            return 200, json.dumps({"status": "processing"} if self.waits >= 0 else {"downloadURL": self.url}).encode()
        if url == self.url:
            assert "Authorization" not in headers
            return 200, self.package
        assert headers["Authorization"] == "Bearer T"
        if method != "GET":
            self.changes.append((method, path, data.get("data", {})))
            if self.first and "whatsNew" in json.dumps(data):
                return 409, json.dumps({"errors": [{"title": "whatsNew cannot be edited"}]}).encode()
            return 200, json.dumps({"data": {"id": "new"}}).encode()
        if path.startswith("/v1/apps?"):
            return self.ok([{"id": "77", "attributes": {"bundleId": ac.BUNDLE + ".widgets", "name": "x"}},
                            {"id": "42", "attributes": {"bundleId": ac.BUNDLE, "name": "SIA: Remote Control"}}])
        if path.startswith("/v1/builds"):
            if not self.states:
                return self.ok([])
            state = self.states.pop(0) if len(self.states) > 1 else self.states[0]
            return self.ok([{"id": "B", "attributes": {"processingState": state}}])
        if path.startswith("/v1/apps/42/appStoreVersions"):
            return self.ok([{"id": f"V{i}", "attributes": {"versionString": v, "appVersionState": s}} for i, (v, s) in enumerate(self.versions)])
        if path.startswith("/v1/reviewSubmissions"):
            return self.ok([{"id": "S0", "attributes": {"state": s}} for s in self.submissions])
        if path.endswith("/appStoreVersionLocalizations"):
            return self.ok([{"id": "L1", "attributes": {"locale": "de-DE"}}, {"id": "L2", "attributes": {"locale": "en-US"}}])
        if path.endswith("/appStoreReviewDetail"):
            return self.ok({"id": "R", "attributes": {"contactEmail": self.contact}})
        if path.endswith("/alternativeDistributionPackage"):
            return self.ok({"id": "ADP"})
        raise AssertionError(path)

    @staticmethod
    def ok(data):
        return 200, json.dumps({"data": data}).encode()

    def sent(self):
        return [d for m, p, d in self.changes if d.get("attributes", {}).get("submitted")]


def connect(apple):
    return ac.Connect(ticket=lambda: "T", send=apple, sleep=lambda s: None)


class SubmitTest(unittest.TestCase):
    def test_new_version_goes_to_notarization_never_to_the_app_store(self) -> None:
        apple = FakeApple(builds=["PROCESSING", "VALID"], versions=[("2.0.5", "READY_FOR_DISTRIBUTION")])
        connect(apple).submit("2.0.6", "news")
        created = next(d for m, p, d in apple.changes if p == "/v1/appStoreVersions")
        self.assertEqual(created["attributes"]["reviewType"], "NOTARIZATION")
        self.assertEqual(created["relationships"]["app"]["data"]["id"], "42")
        self.assertEqual(len(apple.sent()), 1)
        self.assertEqual(apple.changes[-1][2], apple.sent()[0])  # submitting is the very last step
        texts = {p[-2:]: d["attributes"]["description"] for m, p, d in apple.changes if "Localizations/" in p}
        self.assertIn("Kein offizielles Produkt", texts["L1"])
        self.assertIn("Not an official product", texts["L2"])

    def test_a_refused_version_is_used_again(self) -> None:
        apple = FakeApple(versions=[("2.0.5", "REJECTED")])
        self.assertEqual(connect(apple).submit("2.0.6", "news"), "V0")
        change = next(d for m, p, d in apple.changes if p == "/v1/appStoreVersions/V0")
        self.assertEqual(change["attributes"], {"versionString": "2.0.6", "reviewType": "NOTARIZATION", "releaseType": "AFTER_APPROVAL"})

    def test_first_version_has_no_news(self) -> None:
        apple = FakeApple(first=True)
        connect(apple).submit("2.0.6", "news")
        self.assertEqual(len(apple.sent()), 1)

    def test_nothing_is_submitted_when_something_is_missing(self) -> None:
        for case, words in ((FakeApple(contact=""), "contact details"), (FakeApple(builds=[]), "No upload"),
                            (FakeApple(builds=["INVALID"]), "refused"), (FakeApple(builds=["PROCESSING"]), "still checking"),
                            (FakeApple(submissions=["IN_REVIEW"]), "still looking"),
                            (FakeApple(versions=[("2.0.6", "WAITING_FOR_REVIEW")]), "already with Apple")):
            with self.subTest(words), self.assertRaisesRegex(ac.AppleError, words):
                connect(case).submit("2.0.6", "news")
            self.assertEqual(case.sent(), [])

    def test_reviewers_are_told_the_truth(self) -> None:
        for words in ("count playtime for games nobody is playing", "unlock Steam achievements", "rules do not allow this", "Try the demo", "not made or endorsed by Valve"):
            self.assertIn(words, ac.REVIEW_NOTES)
        self.assertLessEqual(len(ac.REVIEW_NOTES), 4000)
        for text in (ac.ABOUT, ac.ABOUT_DE):
            self.assertIn("Valve", text)
            self.assertLessEqual(len(text), 4000)

    def test_ticket_is_signed_like_apple_wants_it(self) -> None:
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import ec
        from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
        key = ec.generate_private_key(ec.SECP256R1())
        pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
        head, body, sig = ac.token("KID", "ISS", f"\n{pem}  ", now=1000).split(".")

        def raw(x):
            return base64.urlsafe_b64decode(x + "=" * (-len(x) % 4))
        self.assertEqual(json.loads(raw(head)), {"alg": "ES256", "kid": "KID", "typ": "JWT"})
        self.assertEqual(json.loads(raw(body)), {"iss": "ISS", "iat": 1000, "exp": 1900, "aud": "appstoreconnect-v1"})
        s = raw(sig)
        self.assertEqual(len(s), 64)
        key.public_key().verify(encode_dss_signature(int.from_bytes(s[:32], "big"), int.from_bytes(s[32:], "big")),
                                f"{head}.{body}".encode(), ec.ECDSA(hashes.SHA256()))


class PackageTest(unittest.TestCase):
    def test_website_has_the_untouched_package_and_a_matching_source(self) -> None:
        manifest = b'{"b":1,  "a":2}\n'
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w") as z:
            z.writestr("pkg/manifest.json", manifest)
            z.writestr("pkg/variant/a", b"x" * 10)
            z.writestr("pkg/variant/b", b"x" * 30)
        apple = FakeApple(versions=[("2.0.6", "READY_FOR_DISTRIBUTION")], waits=2, package=out.getvalue())
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / "site"
            ac.site(connect(apple), "2.0.6", site, "Dev")
            data = json.loads((site / "altstore.json").read_text(encoding="utf-8"))
            app = data["apps"][0]
            self.assertEqual((site / "adp/2.0.6/pkg/manifest.json").read_bytes(), manifest)
            self.assertEqual(app["versions"][0]["downloadURL"], ac.SITE + "/adp/2.0.6/pkg/manifest.json")
            self.assertEqual((app["versions"][0]["size"], app["versions"][0]["buildVersion"]), (30, "20006"))
            self.assertEqual((app["marketplaceID"], app["bundleIdentifier"]), ("42", ac.BUNDLE))
            self.assertIn("NSCameraUsageDescription", app["appPermissions"]["privacy"])
            self.assertTrue((site / "icon.png").is_file())
            # sizes Apple takes: iPhone 6.3 inch and iPad 13 inch
            for kind, size in (("iphone", (1206, 2622)), ("ipad", (2064, 2752))):
                self.assertTrue(app["screenshots"][kind])
                for shot in app["screenshots"][kind]:
                    self.assertEqual((shot["width"], shot["height"]), size)
                    self.assertTrue((site / shot["imageURL"].rsplit("/", 1)[1]).is_file())
            self.assertIn("https://altstore.io/source/rheinwolf.github.io/", (site / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(apple.changes), 1)  # AltStore is asked to prepare it once

    def test_names_that_leave_the_folder_are_refused(self) -> None:
        for name in ("../x", "/etc/x", "a/../../x", "a\\..\\x"):
            out = io.BytesIO()
            with zipfile.ZipFile(out, "w") as z:
                z.writestr("manifest.json", "{}")
                z.writestr(zipfile.ZipInfo(name), "bad")
            with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ac.AppleError, msg=name):
                ac.unpack(out.getvalue(), Path(tmp) / "in")

    def test_download_without_encryption_is_refused(self) -> None:
        with self.assertRaisesRegex(ac.AppleError, "encryption"):
            connect(FakeApple(versions=[("2.0.6", "READY_FOR_DISTRIBUTION")], url="http://cdn.example/a")).package("2.0.6")

    def test_news_come_from_the_change_log(self) -> None:
        log = "# x\n\n## [1.2.3] – 2026\n\n### Added – Y\n- **Bold:** text [link](a.md)\n\n## [1.2.2] – 2026\n- old\n"
        self.assertEqual(ac.news("1.2.3", log), "Added – Y\n• Bold: text link")
        self.assertIn("Same version", ac.news("9.9.9", log))


class SetupTest(unittest.TestCase):
    def test_keys_reach_only_the_two_apple_jobs(self) -> None:
        for path in FLOWS.glob("*.yml"):
            text = path.read_text(encoding="utf-8")
            jobs = re.split(r"^  (?=[a-z][\w-]*:$)", text[text.index("\njobs:"):], flags=re.M)
            for job in jobs:
                if "secrets.APPLE_" in job:
                    self.assertIn((path.name, job.split(":")[0]), {("mac-files.yml", "testflight"), ("altstore.yml", "apple")})
                    self.assertIn("vars.APPLE_TEAM_ID != ''", job)
                    self.assertIn("environment: apple", job)

    def test_only_a_person_starts_the_submission(self) -> None:
        text = (FLOWS / "altstore.yml").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^  ([a-z_]+):", text[text.index("\non:"):text.index("\npermissions:")], re.M), ["workflow_dispatch"])
        self.assertIn("default: look", text)
        for block in re.findall(r"run: \|\n((?:          .*\n|\n)*)", text):
            self.assertNotIn("${{", block)
        for path in list(FLOWS.glob("*.yml")) + [ROOT / "packaging/retry_macs.py"]:
            if path.name != "altstore.yml":
                self.assertNotIn("altstore.yml", path.read_text(encoding="utf-8"))

    def test_upload_never_holds_up_the_other_files(self) -> None:
        text = (FLOWS / "mac-files.yml").read_text(encoding="utf-8")
        job = text[text.index("\n  testflight:"):text.index("\n  finish:")]
        self.assertIn("continue-on-error: true", job)
        self.assertNotIn("testflight", re.search(r"needs: \[(mac-files.*)\]", text).group(1))

    def test_app_says_what_it_is(self) -> None:
        import plistlib
        info = plistlib.loads((IOS / "Resources/Info.plist").read_bytes())
        self.assertEqual(info["CFBundleDisplayName"], "SIA Remote")
        self.assertIs(info["MKSellsDigitalGoods"], False)
        widgets = plistlib.loads((IOS.parent / "Widgets/Info.plist").read_bytes())
        self.assertEqual(widgets["CFBundleDisplayName"], "SIA Remote")
        privacy = plistlib.loads((IOS / "Resources/PrivacyInfo.xcprivacy").read_bytes())
        self.assertIs(privacy["NSPrivacyTracking"], False)
        swift = "\n".join(p.read_text(encoding="utf-8") for p in IOS.rglob("*.swift"))
        used = "UserDefaults" in swift or "@AppStorage" in swift
        named = "NSPrivacyAccessedAPICategoryUserDefaults" in json.dumps(privacy)
        self.assertEqual(used, named, "Apple wants a reason in PrivacyInfo.xcprivacy for UserDefaults")

    def test_demo_knows_every_request_of_the_app(self) -> None:
        api = (IOS / "Core/API.swift").read_text(encoding="utf-8")
        demo = (IOS / "Core/Demo.swift").read_text(encoding="utf-8")
        for path in set(re.findall(r'call\("(?:GET|POST)", "([a-z_]+)', api)) - {"pairing", "push", "steam_login", "relay", "settings"}:  # only when pairing / with push / with a letter box / while the PC is signed out of Steam / with a PC that says "settings"
            self.assertIn(f'case "{path}"', demo)
        self.assertNotIn('"push"', demo)
        self.assertNotIn('"settings"', demo)  # the demo never says that it can, so the app never asks

    @unittest.skipIf(sys.platform == "win32", "bash script")
    def test_build_script_is_valid_and_wants_its_keys(self) -> None:
        script = ROOT / "packaging/build_ios_signed.sh"
        self.assertEqual(subprocess.run(["bash", "-n", str(script)]).returncode, 0)
        done = subprocess.run(["bash", str(script), "2.0.6"], env={"PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("APPLE_TEAM_ID", done.stderr)


class VersionTest(unittest.TestCase):
    def test_only_real_versions(self):
        self.assertEqual(ac.clean_version("2.0.6"), "2.0.6")
        for bad in ("", "4.4", "v2.0.6", "2.0.6/..", "../4.4", "4.4.9999", "4.4.²"):
            self.assertEqual(ac.clean_version(bad), "", bad)
            self.assertEqual(ac.main(["submit", bad]), 2)


if __name__ == "__main__":
    unittest.main()
