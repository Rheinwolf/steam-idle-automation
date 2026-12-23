"""v4.1.4: which version is offered while the newest one is still being built, and the change log window."""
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
from steam_idle.config import Settings, load_settings  # noqa: E402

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
        zip_only = release("4.1.1", files=["SteamIdleAutomation-v4.1.1-Python-Tkinter-windows-x64-Update.zip"])
        other = release("4.1.1", files=["SteamIdleAutomation-v4.1.1-Flutter-Dart-windows-x64-Update.zip"])
        with mock.patch.object(sys, "platform", "win32"), \
                mock.patch.object(updater, "is_windows_arm64_build", lambda: False), \
                mock.patch.object(update_tools.self_update, "detect_copy", lambda: SimpleNamespace(can_swap=True)):
            self.assertTrue(update_tools.has_file(zip_only))
            self.assertFalse(update_tools.has_file(other))
        with mock.patch.object(sys, "platform", "linux"):
            self.assertFalse(update_tools.has_file(zip_only))
            self.assertTrue(update_tools.has_file(release("4.1.1", files=["SteamIdleAutomation-v4.1.1-Linux-Setup.run"])))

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
        entries = cl.build(SHARED["files"], "4.1.2")
        self.assertEqual([e.version for e in entries if cl.matches(e, "EIGENES config")], ["4.1.0"])
        text = cl.markdown(entries[:3], "nothing here")
        self.assertIn("## v4.1.2 · 2026-12-23", text)
        self.assertIn("nothing here", text)
        self.assertIn("### 🐍 Python", text)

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

    def load(self, version="4.1.2", lang="de"):
        return cl.load(version, lang, self.dir / cl.CACHE_FILE, opener=self.opener)

    def test_loads_once_and_reads_the_tag_in_the_language(self):
        got = self.load()
        self.assertEqual(self.asked[0], "https://raw.githubusercontent.com/Rheinwolf/steam-idle-automation/"
                                        "v4.1.2/docs/i18n/de/CHANGELOG.md")
        self.assertEqual((set(got.files), got.english, got.offline), (set(cl.FILES), False, False))
        self.asked.clear()
        self.load()
        self.load("4.1.0")                      # an older version is in the newer files
        self.assertEqual(self.asked, [])
        self.load("4.1.3")
        self.assertEqual(len(self.asked), 4)

    def test_kept_before_anybody_opens_it(self):
        """v4.5.6: the whole log lies in the cache as soon as a version is known, and is shown from there."""
        self.assertIsNone(cl.stored({}, "4.1.2", "de", self.dir))
        self.offline = True
        cl.keep({}, "4.1.2", "de", self.dir, self.opener)
        self.offline = False
        cl.keep({}, "4.1.2", "de", self.dir, self.opener)       # offline does not count as done
        self.asked.clear()
        cl.keep({}, "4.1.2", "de", self.dir, self.opener)
        kept = cl.stored({}, "4.1.2", "de", self.dir)
        self.assertEqual(kept.entries, cl.read({}, "4.1.2", "de", self.dir, opener=self.opener).entries)
        self.assertEqual((self.asked, kept.offline), ([], False))
        self.assertEqual([p.name for p in self.dir.glob("*.json")], [])     # one database for every cache
        self.assertIn("changelog_cache", cache_store.info(self.dir))
        cache_store.expire(self.dir / cl.CACHE_FILE)            # "Refresh" in the cache table
        self.assertEqual(cl.stored({}, "4.1.2", "de", self.dir).entries, kept.entries)
        self.load()
        self.assertEqual(len(self.asked), 4)
        self.asked.clear()
        newer = cl.stored({}, "4.1.3", "de", self.dir, [release("4.1.3", notes="- News")])
        self.assertEqual(newer.entries[0].version, "4.1.3")
        self.assertEqual(self.asked, [])

    def test_the_file_of_older_versions_is_taken_over(self):
        old = self.dir / cl.CACHE_FILE
        old.write_text(json.dumps({"version": "4.1.2", "files": {
            cl.file_path(kind, "de"): text for kind, text in SHARED["files"].items()}}), encoding="utf-8")
        self.offline = True
        self.assertTrue(cl.read({}, "4.1.2", "de", self.dir, opener=self.opener).entries)
        self.assertEqual((self.asked, old.exists()), ([], False))

    def test_english_when_there_is_no_translation(self):
        self.missing = {"docs/i18n/de/CHANGELOG.md"}
        got = self.load()
        self.assertTrue(got.english)
        self.assertIn("Alt CHANGELOG.md", got.files["shared"])

    def test_offline_shows_the_last_files_and_the_release_texts(self):
        self.load("4.1.0")
        self.offline = True
        log = cl.read({}, "4.1.3", "de", self.dir, [release("4.1.4", notes="too new"), release("4.1.3", notes="- News"),
                                                    release("4.1.2", notes="ignored")], opener=self.opener)
        self.assertTrue(log.offline)
        by_version = {e.version: e for e in log.entries}
        self.assertNotIn("4.1.4", by_version)
        self.assertIn("4.1.0", by_version)
        fresh = cl.read({}, "4.1.3", "de", self.dir / "empty", [release("4.1.3", notes="- News")], opener=self.opener)
        self.assertEqual([e.version for e in fresh.entries], ["4.1.3"])
        self.assertTrue(fresh.english)
        self.assertIsNone(cl.stored({}, "4.1.3", "de", self.dir / "empty"))     # nothing half-loaded is kept

    def test_own_language_for_the_log(self):
        cl.read({"update_log_language": "fr"}, "4.1.2", "de", self.dir, opener=self.opener)
        self.assertIn("/docs/i18n/fr/", self.asked[0])


class ClassicWindowTest(unittest.TestCase):
    def test_versions_search_and_text(self):
        import queue
        import tkinter as tk
        from steam_idle import __version__, changelog_ui
        from steam_idle.i18n import Translator
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        self.addCleanup(root.destroy)
        root.withdraw()
        log = cl.Log([cl.Entry(v, "2026-12-22", (("shared", f"- **Text** {v}"),))
                      for v in ("9.9.9", "9.9.8", __version__, "1.0.0")], offline=True)
        jobs = queue.Queue()
        with mock.patch.object(cl, "read", lambda *_a: log):
            view = changelog_ui.ChangelogFrame(root, Translator("en"), Settings(), "9.9.9", (), jobs.put,
                                               dict.fromkeys(("field", "text", "accent", "panel"), "#808080"))
            jobs.get(timeout=10)()
        text = lambda: view.text.get("1.0", "end")  # noqa: E731
        self.assertEqual(view.list.size(), 5)
        self.assertIn("• Text 9.9.8", text())
        self.assertNotIn("1.0.0", text())
        self.assertIn("could not be loaded completely", view.note.cget("text"))
        view.search.set("1.0.0")
        self.assertIn("• Text 1.0.0", text())
        view.search.set("nowhere")
        self.assertIn("Nothing found", text())


if __name__ == "__main__":
    unittest.main()
