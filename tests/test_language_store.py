"""v3.6.0: languages as single files: which one is used, fetching a missing one, removing one, and updates."""
import hashlib
import http.client
import io
import json
import shutil
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import folder_move, i18n, language_files as lf, language_store as store, remote_settings, self_update

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "languages"


class BuiltProgram(unittest.TestCase):
    """The three folders of a built program: English inside, English and German beside it, nothing fetched yet."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.inside, self.program, self.data = (self.tmp / name for name in ("inside", "program", "data"))
        for folder in (self.inside, self.program, self.data):
            folder.mkdir()
        shutil.copy(SOURCE / "catalog.json", self.inside)
        for folder, code in ((self.inside, "en"), (self.program, "en"), (self.program, "de")):
            shutil.copy(SOURCE / f"{code}.json", folder)
        files = {path.stem: self.stamp(path.read_bytes()) for path in SOURCE.glob("*.json") if path.stem != "catalog"}
        (self.inside / "checklist.json").write_text(json.dumps({"version": "x", "files": files}), encoding="utf-8")
        for name, folder in (("bundled_dir", self.inside), ("program_dir", self.program), ("data_dir", self.data)):
            patch = mock.patch.object(lf, name, return_value=folder)
            patch.start()
            self.addCleanup(patch.stop)
        self.forget()
        self.addCleanup(self.forget)
        self.asked = []

    @staticmethod
    def stamp(data):
        return {"sha256": hashlib.sha256(data).hexdigest(), "size": len(data)}

    @staticmethod
    def forget():
        lf.checklist.cache_clear()
        i18n.MISSED.clear()
        for code in i18n.LANGUAGE_NAMES:
            i18n.TEXTS.forget(code)

    def web(self, change=lambda data: data):
        def opener(request, timeout):
            self.asked.append(request.full_url)
            return io.BytesIO(change((SOURCE / request.full_url.rsplit("/", 1)[-1]).read_bytes()))
        return opener

    def refused(self, reason, opener, code="fr"):
        with self.assertRaises(store.StoreError) as caught:
            store.fetch(code, opener)
        self.assertEqual(caught.exception.reason, reason)
        self.assertEqual([p.name for p in self.data.iterdir()], [])


class FilesTest(BuiltProgram):
    def test_only_what_is_there(self):
        self.assertEqual(lf.installed(), ["en", "de"])
        self.assertEqual(set(i18n.TEXTS), {"en", "de"})
        self.assertGreater(len(i18n.LANGUAGE_NAMES), 16)           # the settings still offer all of them
        self.assertEqual(i18n.Translator("fr").language, "en")      # English steps in
        self.assertEqual(i18n.Translator("de").language, "de")

    def test_a_damaged_file_does_not_stop_the_program(self):
        (self.program / "de.json").write_text('{"texts": {"a"', encoding="utf-8")
        self.assertEqual(i18n.Translator("de")("language_restart"), i18n.Translator("en")("language_restart"))

    def test_the_file_beside_the_program_wins(self):
        for folder, text in ((self.program, "beside"), (self.data, "fetched")):
            (folder / "fr.json").write_text(json.dumps({"texts": {"a": {"language_restart": text}}}), encoding="utf-8")
        self.assertEqual(i18n.Translator("fr")("language_restart"), "beside")
        store.tidy()
        self.assertFalse((self.data / "fr.json").exists())

    def test_beside_a_portable_program_nothing_is_spare(self):
        """The data lies next to the program there, and tidying up would delete every language."""
        with mock.patch.object(lf, "data_dir", return_value=self.program):
            store.tidy()
            self.assertEqual(sorted(p.name for p in self.program.iterdir()), ["de.json", "en.json"])

    def test_a_damaged_file_gives_way_to_a_good_one(self):
        for code in ("en", "de"):
            (self.program / f"{code}.json").write_text("{", encoding="utf-8")
        self.assertEqual(i18n.Translator("en")("lang_title"), json.loads(
            (SOURCE / "en.json").read_text(encoding="utf-8"))["texts"]["languages"]["lang_title"])      # the one inside
        self.assertEqual(i18n.Translator("de").language, "en")
        self.assertFalse(lf.available("de"))
        store.fetch("de", self.web())
        self.assertEqual((i18n.Translator("de").language, store.place("de")), ("de", store.FETCHED))
        shutil.copy(SOURCE / "de.json", self.program)           # an update repairs it
        self.assertEqual(store.place("de"), store.PROGRAM)

    def test_a_removed_language_is_spoken_until_the_restart(self):
        t = i18n.Translator("de")
        want = t("lang_title")
        store.remove("de", "en")
        self.assertEqual(t("lang_title"), want)
        self.assertNotEqual(t("lang_title"), i18n.Translator("en")("lang_title"))


class FetchTest(BuiltProgram):
    def test_a_language_comes_from_the_release_of_this_version(self):
        store.fetch("fr", self.web())
        self.assertEqual(self.asked, [store.RAW_URL.format(version=store.__version__, code="fr")])
        self.assertIn(f"/v{store.__version__}/languages/fr.json", self.asked[0])
        self.assertEqual(i18n.Translator("fr").language, "fr")
        self.assertEqual((store.place("fr"), store.place("de"), store.place("en"), store.place("ja")),
                         (store.FETCHED, store.PROGRAM, store.RESERVE, store.NONE))
        self.assertGreater(store.size("ja"), 100_000)

    def test_nothing_else_gets_in(self):
        self.refused(store.DAMAGED, self.web(lambda data: data.replace(b"a", b"b", 1)))
        self.refused(store.DAMAGED, self.web(lambda data: data + b" "))
        self.refused(store.MISSING, self.web(), code="../en")

        def broken(error):
            def opener(_request, timeout):
                raise error
            return opener
        self.refused(store.MISSING, broken(urllib.error.HTTPError("u", 404, "", {}, None)))
        self.refused(store.OFFLINE, broken(urllib.error.HTTPError("u", 503, "", {}, None)))
        self.refused(store.OFFLINE, broken(TimeoutError()))
        self.refused(store.OFFLINE, broken(http.client.BadStatusLine("what?")))

    def test_remove(self):
        store.fetch("fr", self.web())
        for code, setting in (("en", "de"), ("de", "de"), ("ja", "de")):
            with self.assertRaises(store.StoreError):
                store.remove(code, setting)
        store.remove("fr", "de")
        store.remove("de", "en")
        self.assertEqual(lf.installed(), ["en"])


class DeskTest(BuiltProgram):
    def desk(self, language="de", autofetch=True, opener=None):
        self.news = []
        self.settings = SimpleNamespace(language=language, language_autofetch=autofetch)
        return store.LanguageDesk(lambda: self.settings, changed=lambda *row: self.news.append(row), opener=opener or self.web())

    def wait(self, desk, count):
        until = time.monotonic() + 10
        while (desk.busy or len(self.news) < count) and time.monotonic() < until:
            time.sleep(0.01)
        self.assertEqual(len(self.news), count)

    def test_the_chosen_language_and_the_one_of_a_phone(self):
        desk = self.desk("fr")
        self.assertEqual(i18n.phone_language("ja", "de"), "de")
        self.assertEqual(i18n.phone_language("de", "en"), "de")
        desk.tick(100)
        self.wait(desk, 2)
        self.assertEqual(sorted(self.news), [("fr", ""), ("ja", "")])
        self.assertEqual(i18n.phone_language("ja", "de"), "ja")
        desk.tick(100 + store.RETRY_SECONDS)
        self.assertEqual(len(self.asked), 2)

    def test_a_language_left_out_in_the_setup_stays_out(self):
        with mock.patch.object(i18n, "detect_language", return_value="fr"):
            desk = self.desk("")
            self.assertEqual(desk.wanted(), [])

    def test_switched_off_only_an_order_counts(self):
        desk = self.desk("fr", autofetch=False)
        desk.tick(100)
        self.assertEqual(self.asked, [])
        desk.chosen()
        self.wait(desk, 1)
        self.assertTrue(lf.available("fr"))

    def test_after_an_update_a_fetched_file_is_renewed(self):
        old = json.dumps({"texts": {"a": {"language_restart": "vieux"}}})
        (self.data / "fr.json").write_text(old, encoding="utf-8")
        self.assertEqual(i18n.Translator("fr")("language_restart"), "vieux")          # better than English until then
        desk = self.desk("fr")
        desk.tick(100)
        self.wait(desk, 1)
        self.assertNotEqual(i18n.Translator("fr")("language_restart"), "vieux")

    def offline(self, _request, timeout):
        self.asked.append(1)
        raise TimeoutError()

    def test_a_phone_that_asks_all_the_time_does_not_make_the_pc_do_so(self):
        desk = self.desk("de", opener=self.offline)
        for second in range(5):
            i18n.phone_language("fr", "de")
            desk.tick(100 + second)
            self.wait(desk, 1)
        self.assertEqual(len(self.asked), 1)
        i18n.phone_language("fr", "de")
        desk.tick(200 + store.RETRY_SECONDS)
        self.wait(desk, 2)

    def test_the_same_trouble_is_told_once_unless_somebody_asked(self):
        desk = self.desk("fr", opener=self.offline)
        for round_ in range(3):
            desk.tick(100 + round_ * 2 * store.RETRY_SECONDS)
            self.wait(desk, round_ + 1)
        self.assertEqual([reason for _code, reason in self.news], [store.OFFLINE, store.KNOWN, store.KNOWN])
        desk.chosen()
        self.wait(desk, 4)
        self.assertEqual(self.news[-1], ("fr", store.OFFLINE))

    def test_one_broken_answer_does_not_block_the_next_language(self):
        good = self.web()

        def opener(request, timeout):
            if "fr.json" in request.full_url:
                raise RuntimeError("no idea")
            return good(request, timeout)
        desk = self.desk("de", opener=opener)
        desk.fetch(["fr", "ja"])
        self.wait(desk, 2)
        self.assertEqual((desk.busy, lf.available("ja")), (set(), True))

    def test_a_file_that_does_not_exist_is_asked_for_once(self):
        def gone(_request, timeout):
            self.asked.append(1)
            raise urllib.error.HTTPError("u", 404, "", {}, None)
        desk = self.desk("fr", opener=gone)
        for now in (100, 100 + 2 * store.RETRY_SECONDS):
            desk.tick(now)
            self.wait(desk, 1)
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(self.news, [("fr", store.MISSING)])


class MoveTest(BuiltProgram):
    def test_fetched_languages_move_with_the_data(self):
        home = self.tmp / "home"
        (home / "languages").mkdir(parents=True)
        for name in ("fr.json", "pt-BR.json", "notes.txt"):
            (home / "languages" / name).write_text("{}")
        found = [Path(rel).as_posix() for rel in folder_move.files_of(folder_move.DATA, home)]
        self.assertEqual(found, ["languages/fr.json", "languages/pt-BR.json"])
        with mock.patch.object(lf, "program_dir", return_value=home / "languages"):         # portable: they belong to the program
            self.assertEqual(list(folder_move.files_of(folder_move.DATA, home)), [])


class UpdateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def update(self, *here):
        folder, new = self.tmp / "prog", self.tmp / "new"
        for base, codes in ((folder, here), (new, ("en", "de", "fr"))):
            base.mkdir()
            (base / "app.exe").write_text(base.name)
            if codes:
                (base / "languages").mkdir()
            for code in codes:
                (base / "languages" / f"{code}.json").write_text(base.name)
        self_update.swap_tree(new, folder)
        return {p.stem: p.read_text() for p in (folder / "languages").glob("*.json")}

    def test_an_update_keeps_the_choice(self):
        self.assertEqual(self.update("en", "de"), {"en": "new", "de": "new"})

    def test_the_first_update_brings_all(self):
        self.assertEqual(self.update(), {"en": "new", "de": "new", "fr": "new"})


class PhoneTest(unittest.TestCase):
    def test_the_way_to_the_languages_is_told_on_the_phone(self):
        self.assertIn("languages", remote_settings.HERE_ONLY)


if __name__ == "__main__":
    sys.exit(unittest.main())
