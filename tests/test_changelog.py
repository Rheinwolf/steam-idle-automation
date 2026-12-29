"""v1.7.1: which version is offered while the newest one is still being built, and the change log window."""
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import cache_store, changelog as cl, update_tools, updater  # noqa: E402
from steam_idle.config import load_settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

SHARED = json.loads((ROOT / "tests/fixtures/shared/changelog.json").read_text(encoding="utf-8"))


def release(version, unfinished=False, published="", files=(), notes=""):
    return updater.ReleaseInfo(version=version, page_url="https://x", notes=notes, unfinished=unfinished,
                               published=published, assets={f: "https://x/" + f for f in files})


class ChooseTests(unittest.TestCase):
    def test_shared_cases(self):
        now = datetime.fromisoformat(SHARED["now"].replace("Z", "+00:00"))
        for case in SHARED["choose"]:
            with self.subTest(case["name"]):
                ready = {v for v, _u, has, _p in case["releases"] if has}
                found = updater.choose([release(v, u, p) for v, u, _h, p in case["releases"]], case["current"],
                                       lambda r: r.version in ready, case["mode"], now)
                self.assertEqual(found.offer and found.offer.version, case["offer"])
                self.assertEqual(found.building and found.building.version, case["building"])

    def test_a_file_for_this_copy(self):
        zip_only = release("1.6.8", files=["SteamIdleAutomation-v1.6.8-Python-Tkinter-windows-x64-Update.zip"])
        other = release("1.6.8", files=["SteamIdleAutomation-v1.6.8-Flutter-Dart-windows-x64-Update.zip"])
        with mock.patch.object(sys, "platform", "win32"), \
                mock.patch.object(updater, "is_windows_arm64_build", lambda: False), \
                mock.patch.object(update_tools.self_update, "detect_copy", lambda: SimpleNamespace(can_swap=True)):
            self.assertTrue(update_tools.has_file(zip_only))
            self.assertFalse(update_tools.has_file(other))
        with mock.patch.object(sys, "platform", "linux"):
            self.assertFalse(update_tools.has_file(zip_only))
            self.assertTrue(update_tools.has_file(release("1.6.8", files=["SteamIdleAutomation-v1.6.8-Linux-Setup.run"])))

    def test_broken_options_fall_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"update_unfinished": "x", "update_check_hours": 0, "update_pending_minutes": "a",
                                        "update_log_language": "../../etc", "update_log_others": 1}), encoding="utf-8")
            s = load_settings(path)
        self.assertEqual((s.update_unfinished, s.update_check_every, s.update_check_unit, s.update_pending_minutes, s.update_log_language,
                          s.update_log_others), ("previous", 1, "hours", 15, "", False))


class LogTests(unittest.TestCase):
    def test_shared_cases(self):
        for case in SHARED["build"]:
            with self.subTest(case["upto"]):
                got = cl.build(SHARED["files"], case["upto"], case["own"], case["others"], case["tests"])
                self.assertEqual([{"version": e.version, "date": e.date, "parts": [list(p) for p in e.parts]} for e in got],
                                 case["entries"])
        self.assertEqual([[k, [list(s) for s in spans]] for k, spans in cl.lines(SHARED["lines"]["text"])],
                         SHARED["lines"]["out"])

    def test_search_and_text(self):
        entries = cl.build(SHARED["files"], "1.6.9")
        self.assertEqual([e.version for e in entries if cl.matches(e, "EIGENES config")], ["1.6.7"])
        text = cl.markdown(entries[:3], "nothing here", Translator("de"))
        self.assertIn("## v1.6.9 · 2026-12-23", text)
        self.assertIn("nothing here", text)
        self.assertIn("### 🖥️ Desktop-App", text)

    def test_the_real_change_logs_read_the_same_in_every_language(self):
        def read(lang):
            return cl.build({k: (ROOT / cl.file_path(k, lang)).read_text(encoding="utf-8") for k in cl.FILES}, "999.0.0")
        english = [e.version for e in read("en")]
        self.assertGreater(len(english), 150)
        for lang in cl.LANGUAGES:
            entries = read(lang)
            self.assertEqual([e.version for e in entries], english, lang)
            for e in entries[:20]:
                self.assertNotIn("](CHANGELOG", " ".join(t for _k, t in e.parts), lang)


class LoadTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.asked = []
        self.missing = set()
        self.offline = False

    def opener(self, req, timeout):
        self.asked.append(req.full_url)
        if self.offline:
            raise urllib.error.URLError("offline")
        path = req.full_url.split("/v", 1)[1].split("/", 1)[1]
        if path in self.missing:
            raise urllib.error.HTTPError(req.full_url, 404, "no", None, None)
        kind = next(k for k, name in cl.FILES.items() if path.endswith("/" + name) or path == name)
        return io.BytesIO(SHARED["files"][kind].replace("Alt", f"Alt {path}").encode())

    def load(self, version="1.6.9", lang="de"):
        return cl.load(version, lang, self.dir / cl.CACHE_FILE, opener=self.opener)

    def test_loads_once_and_reads_the_tag_in_the_language(self):
        got = self.load()
        self.assertEqual(self.asked[0], "https://raw.githubusercontent.com/Rheinwolf/steam-idle-automation/"
                                        "v1.6.9/docs/i18n/de/CHANGELOG.md")
        self.assertEqual((set(got.files), got.english, got.offline), (set(cl.FILES), False, False))
        self.asked.clear()
        self.load()
        self.load("1.6.7")                      # an older version is in the newer files
        self.assertEqual(self.asked, [])
        self.load("1.7.0")
        self.assertEqual(len(self.asked), 4)

    def test_kept_before_anybody_opens_it(self):
        """v2.1.3: the whole log lies in the cache as soon as a version is known, and is shown from there."""
        self.assertIsNone(cl.stored({}, "1.6.9", "de", self.dir))
        self.offline = True
        cl.keep({}, "1.6.9", "de", self.dir, self.opener)
        self.offline = False
        cl.keep({}, "1.6.9", "de", self.dir, self.opener)       # offline does not count as done
        self.asked.clear()
        cl.keep({}, "1.6.9", "de", self.dir, self.opener)
        kept = cl.stored({}, "1.6.9", "de", self.dir)
        self.assertEqual(kept.entries, cl.read({}, "1.6.9", "de", self.dir, opener=self.opener).entries)
        self.assertEqual((self.asked, kept.offline), ([], False))
        self.assertEqual([p.name for p in self.dir.glob("*.json")], [])     # one database for every cache
        self.assertIn("changelog_cache", cache_store.info(self.dir))
        cache_store.expire(self.dir / cl.CACHE_FILE)            # "Refresh" in the cache table
        self.assertEqual(cl.stored({}, "1.6.9", "de", self.dir).entries, kept.entries)
        self.load()
        self.assertEqual(len(self.asked), 4)
        self.asked.clear()
        newer = cl.stored({}, "1.7.0", "de", self.dir, [release("1.7.0", notes="- News")])
        self.assertEqual(newer.entries[0].version, "1.7.0")
        self.assertEqual(self.asked, [])

    def test_the_file_of_older_versions_is_taken_over(self):
        old = self.dir / cl.CACHE_FILE
        old.write_text(json.dumps({"version": "1.6.9", "files": {
            cl.file_path(kind, "de"): text for kind, text in SHARED["files"].items()}}), encoding="utf-8")
        self.offline = True
        self.assertTrue(cl.read({}, "1.6.9", "de", self.dir, opener=self.opener).entries)
        self.assertEqual((self.asked, old.exists()), ([], False))

    def test_english_when_there_is_no_translation(self):
        self.missing = {"docs/i18n/de/CHANGELOG.md"}
        got = self.load()
        self.assertTrue(got.english)
        self.assertIn("Alt CHANGELOG.md", got.files["shared"])

    def test_offline_shows_the_last_files_and_the_release_texts(self):
        self.load("1.6.7")
        self.offline = True
        log = cl.read({}, "1.7.0", "de", self.dir, [release("1.7.1", notes="too new"), release("1.7.0", notes="- News"),
                                                    release("1.6.9", notes="ignored")], opener=self.opener)
        self.assertTrue(log.offline)
        by_version = {e.version: e for e in log.entries}
        self.assertNotIn("1.7.1", by_version)
        self.assertIn("1.6.7", by_version)
        fresh = cl.read({}, "1.7.0", "de", self.dir / "empty", [release("1.7.0", notes="- News")], opener=self.opener)
        self.assertEqual([e.version for e in fresh.entries], ["1.7.0"])
        self.assertTrue(fresh.english)
        self.assertIsNone(cl.stored({}, "1.7.0", "de", self.dir / "empty"))     # nothing half-loaded is kept

    def test_the_log_of_a_5_x_of_the_old_count_is_loaded_again(self):
        """v3.2.7: v5.4.0 became v3.0.2. Its cached log looked newer than every version of today and stayed for good."""
        old = {"version": "5.5.2", "fetched": 1, "files": {
            cl.file_path(kind, "de"): "## [1.6.9] - 2026-01-01\n\n- Old count\n" for kind in cl.FILES}}
        cache_store.save(self.dir / cl.CACHE_FILE, old)
        self.assertIsNone(cl.stored({}, "1.6.9", "de", self.dir))
        self.offline = True
        self.assertEqual(cl.read({}, "1.6.9", "de", self.dir, opener=self.opener).entries, [])
        self.offline = False
        self.assertNotIn("Old count", self.load().files["shared"])
        self.asked.clear()
        self.load()
        self.assertEqual(self.asked, [])

    def test_a_newer_log_of_today_stays_after_a_step_down(self):
        self.load("9.9.9")
        self.asked.clear()
        self.load()
        self.assertEqual(self.asked, [])

    def test_a_rebuild_replaces_the_kept_texts_only_when_the_new_ones_are_there(self):
        """v3.2.7: the button "Delete and rebuild"."""
        cache, name = self.dir / cl.CACHE_FILE, cl.file_path("shared", "de")
        self.load()
        kept = cache_store.load(cache, {})
        cache_store.save(cache, {**kept, "files": {**kept["files"], name: "## [1.6.9]\n\n- Wrong"}})
        other = self.dir / "beat_times.json"
        cache_store.save(other, {"1": 5})
        self.assertIn("Wrong", self.load().files["shared"])
        self.offline = True
        got = cl.load("1.6.9", "de", cache, self.opener, fresh=True)
        self.assertTrue(got.offline)
        self.assertIn("Wrong", got.files["shared"])
        self.assertIn("Wrong", cache_store.load(cache, {})["files"][name])
        self.offline, self.missing = False, {cl.file_path(k, l) for k in cl.FILES for l in ("de", "en")}
        self.assertTrue(cl.load("1.6.9", "de", cache, self.opener, fresh=True).offline)
        self.assertIn("Wrong", cache_store.load(cache, {})["files"][name])
        self.missing = set()
        self.assertNotIn("Wrong", cl.load("1.6.9", "de", cache, self.opener, fresh=True).files["shared"])
        self.assertNotIn("Wrong", self.load().files["shared"])
        self.assertEqual(cache_store.load(other, {}), {"1": 5})

    def test_a_tired_github_is_no_missing_translation(self):
        self.load()
        def tired(req, timeout):
            raise urllib.error.HTTPError(req.full_url, 503, "later", None, None)
        got = cl.load("1.7.0", "de", self.dir / cl.CACHE_FILE, tired)
        self.assertEqual((got.offline, got.english, set(got.files)), (True, False, set(cl.FILES)))

    def test_only_the_version_that_is_in_english_says_so(self):
        """v3.2.7: the hint stood under German text because some other version was only there in English."""
        log = cl.read({}, "1.7.0", "de", self.dir, [release("1.6.5", notes="- News")], opener=self.opener)
        self.assertEqual([e.version for e in log.entries if e.english], ["1.6.5"])
        self.assertFalse(any(e.english for e in cl.read({}, "1.7.0", "en", self.dir / "en", [release("1.6.5", notes="- News")],
                                                        opener=self.opener).entries))

    def test_own_language_for_the_log(self):
        cl.read({"update_log_language": "fr"}, "1.6.9", "de", self.dir, opener=self.opener)
        self.assertIn("/docs/i18n/fr/", self.asked[0])


if __name__ == "__main__":
    unittest.main()
