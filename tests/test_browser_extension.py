"""The browser extension itself (v2.7.8): manifests, texts, permissions, and its logic in Node."""
from __future__ import annotations

import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))
import browser_extension  # noqa: E402
import browser_l10n  # noqa: E402
from steam_idle import browser_link as bl  # noqa: E402
from steam_idle.i18n import TEXTS  # noqa: E402

SOURCE = ROOT / "integrations" / "browser-extension"
SCRIPTS = sorted(SOURCE.rglob("*.js"))


class FilesTest(unittest.TestCase):
    def manifests(self):
        return {kind: json.loads(bl.files(kind, "2.7.8")["manifest.json"]) for kind in bl.KINDS}

    def test_each_browser_gets_its_manifest(self):
        both = self.manifests()
        self.assertEqual({m["version"] for m in both.values()}, {"2.7.8"})
        self.assertEqual(both["chrome"]["background"], {"service_worker": "background.js", "type": "module"})
        self.assertNotIn("browser_specific_settings", both["chrome"])
        self.assertEqual(both["firefox"]["background"], {"scripts": ["background.js"], "type": "module"})
        self.assertNotIn("minimum_chrome_version", both["firefox"])
        self.assertEqual(both["firefox"]["browser_specific_settings"]["gecko"]["data_collection_permissions"], {"required": ["none"]})

    def test_asks_for_no_more_than_it_needs(self):
        for m in self.manifests().values():
            self.assertEqual(m["permissions"], ["storage", "alarms"])
            self.assertEqual(m["host_permissions"], ["http://127.0.0.1/*"])
            self.assertEqual(m["content_scripts"][0]["matches"], ["https://store.steampowered.com/*", "https://steamcommunity.com/*"])
            rules = m["content_security_policy"]["extension_pages"]
            self.assertIn("connect-src http://127.0.0.1:*;", rules)      # and nothing else
            self.assertTrue(rules.startswith("default-src 'none'"))
            self.assertNotIn("upgrade-insecure-requests", rules)
            self.assertNotIn("web_accessible_resources", m)

    def test_every_named_file_is_there(self):
        files = bl.files("chrome", "2.7.8")
        m = json.loads(files["manifest.json"])
        named = [*m["icons"].values(), *m["action"]["default_icon"].values(), m["action"]["default_popup"], m["options_ui"]["page"],
                 m["background"]["service_worker"], *m["content_scripts"][0]["js"], *m["content_scripts"][0]["css"]]
        self.assertEqual([n for n in named if n not in files], [])
        for size, name in m["icons"].items():
            self.assertEqual(struct.unpack(">II", files[name][16:24]), (int(size), int(size)), name)
        for page in SOURCE.rglob("*.html"):
            html = page.read_text(encoding="utf-8")
            for ref in re.findall(r'(?:src|href)="([^"]+)"', html):
                self.assertTrue((page.parent / ref).is_file(), f"{page.name}: {ref}")
            self.assertNotRegex(html, r"<script(?![^>]*src=)|\son\w+=|style=", "inline code does not run in an extension")

    def test_talks_to_this_pc_only_and_reads_no_secrets(self):
        for path in SCRIPTS:
            code = path.read_text(encoding="utf-8")
            self.assertNotRegex(code, r"document\.cookie|\.cookies\b|innerHTML|outerHTML|insertAdjacentHTML|\beval\(|new Function|localStorage", path.name)
            self.assertEqual(code.count("fetch("), 1 if path.name == "background.js" else 0, path.name)
            self.assertNotIn("XMLHttpRequest", code)
        for name in ("page.js", "market.js"):
            page = (SOURCE / "content" / name).read_text(encoding="utf-8")
            self.assertNotRegex(page, r"siab_|Authorization|\.storage\b|8767", name)
            self.assertEqual(page.count('addEventListener("click", (event) => { if (event.isTrusted)'), 1, name)
        page = (SOURCE / "content" / "page.js").read_text(encoding="utf-8")
        self.assertIn('mode: "closed"', page)

    def test_every_value_follows_a_page_that_changes(self):
        """v3.7.0: Steam's pages load more without a new address; the inventory and the badges were left out."""
        page = (SOURCE / "content" / "page.js").read_text(encoding="utf-8")
        line = next(row for row in page.splitlines() if "look(true);" in row and "if (settings" in row)
        self.assertEqual(set(re.findall(r"settings\.(\w+)", line)), {"lists", "marketSigns", "market", "inventory", "cards"})

    def test_zip_for_the_release(self):
        with tempfile.TemporaryDirectory() as folder:
            one = browser_extension.build(Path(folder) / "a", "2.7.8")
            two = browser_extension.build(Path(folder) / "b", "2.7.8")
            self.assertEqual(one.name, "SteamIdleAutomation-v2.7.8-Browser-Extension.zip")
            self.assertEqual(one.read_bytes(), two.read_bytes())
            with zipfile.ZipFile(one) as z:
                self.assertEqual({n.split("/")[0] for n in z.namelist()}, {"README.md", "chrome", "firefox"})
                self.assertEqual(json.loads(z.read("firefox/manifest.json"))["version"], "2.7.8")

    def test_the_program_brings_it_along(self):
        self.assertIn("browser-extension", (ROOT / "packaging" / "build.py").read_text(encoding="utf-8"))


class TextsTest(unittest.TestCase):
    def test_all_languages_written_and_complete(self):
        spoken = {p.stem for p in (ROOT / "mobile" / "shared" / "strings").glob("*.tsv")}     # a new language comes to the program first
        self.assertEqual({lang.replace("_", "-") for lang in browser_l10n.TEXTS}, spoken & set(TEXTS))
        self.assertEqual({p.name for p in (SOURCE / "_locales").iterdir()}, set(browser_l10n.in_browsers()))
        self.assertEqual((SOURCE / "lib" / "dialects.js").read_bytes().replace(b"\r\n", b"\n"), browser_l10n.dialects())
        for lang in browser_l10n.in_browsers():
            raw = (SOURCE / "_locales" / lang / "messages.json").read_bytes().replace(b"\r\n", b"\n")
            self.assertEqual(raw, browser_l10n.messages(lang), f"{lang}: run python packaging/browser_l10n.py")
            words = {k: v["message"] for k, v in json.loads(raw).items()}
            self.assertTrue(all(words.values()), lang)
            self.assertLessEqual(len(words["desc"]), 132, f"{lang}: the browsers allow 132 characters")
            self.assertIn("$1", words["connected"])

    def test_every_used_text_exists_and_none_is_left_over(self):
        code = "\n".join(p.read_text(encoding="utf-8") for p in [*SCRIPTS, *SOURCE.rglob("*.html"), SOURCE / "manifest.json"])
        for key in re.findall(r'\bt\("([a-z_]+)"', code) + re.findall(r'data-t="(\w+)"', code):
            self.assertIn(key, ["dir", *browser_l10n.KEYS])
        self.assertEqual([k for k in browser_l10n.KEYS if not re.search(rf'["_]{k}["_]', code)], [])


NODE_TEST = """
import assert from "node:assert/strict";
import { DEFAULTS, badgeOf, cleanSettings, errorText, isNewer, parseCode } from "./core.mjs";
assert.deepEqual(parseCode(" 8767:siab_abcdefghijklmnopqrst\\n"), { port: 8767, key: "siab_abcdefghijklmnopqrst" });
for (const bad of ["", null, "8767", "80:siab_abcdefghijklmnopqrst", "99999:siab_abcdefghijklmnopqrst", "8767:sia_abcdefghijklmnopqrst",
                   "8767:siab_abc", "8767:siab_abcdefghijklmnop/../x"]) assert.equal(parseCode(bad), null, String(bad));
assert.deepEqual(cleanSettings(undefined), DEFAULTS);
assert.deepEqual(cleanSettings({ store: "yes", place: "moon", refresh: 1, badge: "off", extra: 1 }), { ...DEFAULTS, refresh: 5, badge: "off" });
assert.equal(cleanSettings({ refresh: NaN }).refresh, 15);
assert.equal(cleanSettings({ refresh: 99999 }).refresh, 600);
assert.deepEqual([-1, 7.4, 500, "x", null].map((n) => cleanSettings({ priceNear: n }).priceNear), [0, 7, 100, 5, 5]);
assert.deepEqual([-1, 0.129, 5000, "x", null].map((n) => cleanSettings({ marketFrom: n }).marketFrom), [0, 0.13, 1000, 0, 0]);
assert.deepEqual(["price", "net", "all"].map((n) => cleanSettings({ marketAmount: n }).marketAmount), ["price", "net", "net"]);
assert.ok(isNewer("5.1.10", "2.8.1") && isNewer("6.0.0", "5.9.9"));
for (const [a, b] of [["2.7.8", "2.7.8"], ["2.7.7", "2.7.8"], ["", "2.7.8"], [undefined, "2.7.8"], ["5.2", "2.7.8"]]) assert.ok(!isNewer(a, b), a);
const status = { active: [{}, {}], playtime: { total: 12345, done: 45 } };
assert.deepEqual(["running", "open", "off"].map((w) => badgeOf(status, w)), ["2", "12k", ""]);
assert.deepEqual(["bar", "de", "xx"].map((d) => cleanSettings({ dialect: d }).dialect), ["bar", "", ""]);
assert.equal(badgeOf(null, "running"), "");
assert.equal(errorText("key"), "e_key");
assert.equal(errorText("whatever"), "e_failed");
"""


@unittest.skipUnless(shutil.which("node"), "node not installed")
class LogicTest(unittest.TestCase):
    def test_core(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.mjs"
            for name in ("core", "dialects"):
                text = (SOURCE / "lib" / f"{name}.js").read_text(encoding="utf-8").replace("./dialects.js", "./dialects.mjs")
                (Path(folder) / f"{name}.mjs").write_text(text, encoding="utf-8")      # .mjs: every Node knows it is a module
            path.write_text(NODE_TEST, encoding="utf-8")
            done = subprocess.run(["node", str(path)], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)


if __name__ == "__main__":
    unittest.main()
