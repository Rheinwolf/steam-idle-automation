"""v3.6.0: languages as single files: which one is used, fetching a missing one, removing one, and updates."""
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

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "packaging"), str(ROOT / "src")]

import languages  # noqa: E402
from steam_idle import folder_move, i18n, language_files as lf, language_store as store, remote_settings, self_update  # noqa: E402

SOURCE = ROOT / "languages"


class BuiltProgram(unittest.TestCase):
    """The three folders of a built program: English inside, English and German beside it, nothing fetched yet."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.inside, self.program, self.data = (self.tmp / name for name in ("inside", "program", "data"))
        for folder in (self.inside, self.program, self.data):
            folder.mkdir()
        for folder, code in ((self.inside, "en"), (self.program, "en"), (self.program, "de")):
            shutil.copy(SOURCE / f"{code}.json", folder)
        (self.inside / "offers.json").write_text(languages.offers(store.__version__), encoding="utf-8")
        for name, folder in (("bundled_dir", self.inside), ("program_dir", self.program), ("data_dir", self.data)):
            patch = mock.patch.object(lf, name, return_value=folder)
            patch.start()
            self.addCleanup(patch.stop)
        self.forget()
        self.addCleanup(self.forget)
        self.asked = []

    @staticmethod
    def forget():
        """As after a restart."""
        lf._state = None
        lf.skipped.clear()
        i18n.MISSED.clear()
        i18n.TEXTS._flat.clear()

    def put(self, folder, file, texts=None, /, **about):
        path = folder / file
        path.write_text(json.dumps({"about": about, "texts": {"a": texts or {}}}, ensure_ascii=False), encoding="utf-8")
        self.forget()
        return path

    def web(self, change=lambda data: data):
        def opener(request, timeout):
            self.asked.append(request.full_url)
            data = (SOURCE / request.full_url.rsplit("/", 1)[-1]).read_bytes().replace(b"\r\n", b"\n")     # as in a release; git on Windows writes CRLF
            return io.BytesIO(change(data))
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
        self.forget()
        self.assertEqual(i18n.Translator("de")("language_restart"), i18n.Translator("en")("language_restart"))

    def test_a_fetched_file_goes_when_the_program_has_one(self):
        """"fr.json" in the data folder: fetched by v3.6.0 to v3.6.4, whose files did not know their locales."""
        for name in ("fr.json", "fr.fetched.json"):
            self.put(self.data, name, {"language_restart": "fetched"}, code="fr", name="Français", english="French")
            self.assertEqual((i18n.Translator("fr")("language_restart"), store.place("fr")), ("fetched", store.FETCHED))
            shutil.copy(SOURCE / "fr.json", self.program)
            self.forget()
            self.assertNotEqual(i18n.Translator("fr")("language_restart"), "fetched")
            store.tidy()
            self.assertFalse((self.data / name).exists())
            (self.program / "fr.json").unlink()

    def test_beside_a_portable_program_nothing_is_spare(self):
        """The data lies next to the program there, and tidying up would delete every language."""
        with mock.patch.object(lf, "data_dir", return_value=self.program):
            self.forget()
            store.tidy()
            self.assertEqual(sorted(p.name for p in self.program.iterdir()), ["de.json", "en.json"])

    def test_a_damaged_file_gives_way_to_a_good_one(self):
        for code in ("en", "de"):
            (self.program / f"{code}.json").write_text("{", encoding="utf-8")
        self.forget()
        self.assertEqual(i18n.Translator("en")("lang_title"), json.loads(
            (SOURCE / "en.json").read_text(encoding="utf-8"))["texts"]["languages"]["lang_title"])      # the one inside
        self.assertEqual(i18n.Translator("de").language, "en")
        self.assertFalse(lf.available("de"))
        store.fetch("de", self.web())
        self.assertEqual((i18n.Translator("de").language, store.place("de")), ("de", store.FETCHED))
        shutil.copy(SOURCE / "de.json", self.program)           # an update repairs it
        self.forget()
        self.assertEqual(store.place("de"), store.PROGRAM)

    def test_a_removed_language_is_spoken_until_the_restart(self):
        t = i18n.Translator("de")
        want = t("lang_title")
        store.remove("de", "en")
        self.assertEqual(t("lang_title"), want)
        self.assertNotEqual(t("lang_title"), i18n.Translator("en")("lang_title"))


class OnlyTheFoldersTest(BuiltProgram):
    """v3.6.5: what is in the folders is what there is, nothing complains, and the program always starts."""

    def test_a_file_more_is_a_language_more(self):
        self.put(self.program, "tlh.json", {"lang_title": "Hol"}, name="tlhIngan Hol", english="Klingon", locales=["tlh"], decimal_comma=True)
        self.put(self.data, "is.json", {"lang_title": "Tungumál"}, name="Íslenska", right_to_left=True, steam="icelandic")
        self.assertEqual(lf.installed(), ["en", "de", "tlh", "is"])
        self.assertEqual((i18n.LANGUAGE_NAMES["tlh"], lf.catalog()["tlh"].english, i18n.steam_language("tlh")), ("tlhIngan Hol", "Klingon", "english"))
        self.assertEqual((lf.catalog()["is"].english, i18n.steam_language("is"), i18n.right_to_left("is")), ("Íslenska", "icelandic", True))
        self.assertTrue(i18n.decimal_comma("tlh"))
        self.assertEqual(i18n.language_from_locale("is_IS.UTF-8"), "is")
        t = i18n.Translator("tlh")
        self.assertEqual((t.language, t("lang_title")), ("tlh", "Hol"))
        self.assertEqual(t("lang_remove"), i18n.Translator("en")("lang_remove"))        # what it lacks is English
        self.assertEqual((store.place("tlh"), store.place("is")), (store.OWN, store.OWN))
        (self.program / "tlh.json").unlink()
        self.forget()
        self.assertNotIn("tlh", i18n.LANGUAGE_NAMES)
        self.assertEqual(i18n.LANGUAGE_NAMES["tlh"], "tlh")

    def test_a_file_that_says_nothing_about_itself(self):
        (self.data / "xx.json").write_text('\ufeff{"texts": {"a": {"lang_title": "X"}}}', encoding="utf-8")
        self.forget()
        self.assertEqual((i18n.LANGUAGE_NAMES["xx"], i18n.Translator("xx")("lang_title")), ("xx", "X"))
        self.put(self.data, "yy.json", {"lang_title": "Y"}, name=7, locales="yy", right_to_left="no", steam=None, extra="z" * 9000)
        self.assertEqual((i18n.LANGUAGE_NAMES["yy"], i18n.right_to_left("yy"), i18n.steam_language("yy")), ("yy", False, "english"))

    def test_names_are_forgiving_and_never_the_same_twice(self):
        self.put(self.data, "PT_br.json", {"lang_title": "Meu"}, name="Português meu")
        self.put(self.data, "aa.json", {}, name="Deutsch")
        self.assertIn("pt-BR", lf.installed())
        self.assertEqual({i18n.LANGUAGE_NAMES["aa"], i18n.LANGUAGE_NAMES["de"]}, {"Deutsch (aa)", "Deutsch (de)"})

    def test_rubbish_is_skipped_and_only_the_log_hears_of_it(self):
        for name, data in (("aa.json", b""), ("bb.json", b"[]"), ("cc.json", b'{"texts": 3}'), ("dd.json", b"\xff\xfe\x00}"),
                           ("what is this.json", b"{}"), ("ee.json", b'{"about": {"name": "E"}, "texts": {"a": {"b": "c"'), ("note.txt", b"hello"),
                           ("catalog.json", b"old"), ("checklist.json", b"old"), ("ff.json", b"[" * 100_000 + b"}")):
            (self.data / name).write_bytes(data)
        (self.data / "gg.json").mkdir()
        self.put(self.data, "hh.json", {"a": 5}, name="H")
        self.assertEqual(lf.installed(), ["en", "de", "hh"])
        self.assertEqual(i18n.Translator("hh").language, "en")           # that one shows only when it is read
        self.assertEqual(lf.installed(), ["en", "de"])
        self.assertEqual({Path(p).name for p in lf.skipped},
                         {"aa.json", "bb.json", "cc.json", "dd.json", "what is this.json", "ee.json", "ff.json", "gg.json", "hh.json"})
        lines, news = [], []
        store.LanguageDesk(lambda: SimpleNamespace(language="de", language_autofetch=True), changed=lambda *n: news.append(n), log=lines.append).tick(1)
        self.assertEqual((len(lines), news), (9, []))

    def test_without_english_another_language_speaks(self):
        (self.program / "en.json").unlink()
        (self.inside / "en.json").unlink()
        self.forget()
        for wish in ("fr", "", "nonsense", "en"):
            t = i18n.Translator(wish)
            self.assertEqual((t.language, t("lang_title")), ("de", "Sprachen des Programms"))
        self.assertEqual(t("no_such_text"), "no_such_text")
        self.assertEqual(i18n.TEXTS["en"], {})

    def test_without_any_file_the_program_still_starts(self):
        for folder in (self.program, self.inside, self.data):
            shutil.rmtree(folder)
        self.forget()
        self.assertEqual((lf.installed(), list(i18n.LANGUAGE_NAMES), lf.offers()), ([], [], {}))
        t = i18n.Translator("de")
        self.assertEqual((t("lang_title"), t("lang_done", name="x"), i18n.detect_language()), ("lang_title", "lang_done", "en"))
        self.assertEqual((i18n.steam_language("de"), i18n.right_to_left("ar"), i18n.phone_language("de", "")), ("english", False, ""))
        store.LanguageDesk(lambda: SimpleNamespace(language="de", language_autofetch=True), changed=mock.Mock()).tick(1)

    def test_without_the_list_of_offers_the_folders_are_enough(self):
        (self.inside / "offers.json").write_text("{", encoding="utf-8")
        self.forget()
        self.assertEqual(list(i18n.LANGUAGE_NAMES), ["en", "de"])
        self.assertEqual(i18n.language_from_locale("German_Germany"), "de")
        self.refused(store.MISSING, self.web())

    def test_a_wrong_placeholder_is_no_crash(self):
        for wrong in ("{nmae}", "{", "{name.x}", "{name[x]}", "{0}", "{name:y}"):
            self.put(self.data, "tlh.json", {"lang_done": wrong, "lang_title": "Hol"}, name="Hol")
            t = i18n.Translator("tlh")
            self.assertEqual((t("lang_title"), t("lang_done", name="X")), ("Hol", i18n.Translator("en")("lang_done", name="X")), wrong)

    def test_one_s_own_texts_lie_on_top(self):
        full = i18n.Translator("de")("lang_remove")
        self.put(self.data, "de.own.json", {"lang_title": "Meine Sprachen"})
        t = i18n.Translator("de")
        self.assertEqual((t("lang_title"), t("lang_remove"), i18n.LANGUAGE_NAMES["de"]), ("Meine Sprachen", full, "Deutsch"))
        self.assertTrue(i18n.decimal_comma("de"))
        with self.assertRaises(store.StoreError) as caught:
            store.remove("de", "en")
        self.assertEqual(caught.exception.reason, store.OWN)
        self.assertTrue((self.data / "de.own.json").exists() and (self.program / "de.json").exists())

    def test_one_s_own_file_in_the_data_folder_is_never_renewed_or_tidied(self):
        path = self.put(self.data, "fr.json", {"lang_title": "Mes langues"}, name="Français", locales=["fr"])
        self.assertEqual((store.place("fr"), store.outdated("fr")), (store.OWN, False))
        shutil.copy(SOURCE / "fr.json", self.program)
        self.forget()
        store.tidy()
        self.assertTrue(path.exists())
        self.assertEqual(i18n.Translator("fr")("lang_title"), "Mes langues")

    def test_a_changed_file_of_the_program_survives_the_update(self):
        self.assertEqual(store.rescue(), [])
        path = self.program / "de.json"
        path.write_text(path.read_text("utf-8").replace("Sprachen des Programms", "Zungen des Programms"), "utf-8")
        self.forget()
        self.assertEqual(store.rescue(), ["de"])
        shutil.copy(SOURCE / "de.json", self.program)               # the update
        self.forget()
        self.assertEqual(i18n.Translator("de")("lang_title"), "Zungen des Programms")
        self.assertEqual(store.rescue(), [])
        with mock.patch.object(store, "__version__", "0.0.1"):      # an update is being put in place: these are not one's own changes
            path.write_text("{}", "utf-8")
            self.assertEqual(store.rescue(), [])

    def test_the_settings_offer_what_is_there(self):
        from steam_idle.qt_ui import settings_fields as sf
        self.put(self.data, "sv.json", {}, name="Svenska")
        field = next(f for g in sf.GROUPS for s in g.sections for f in s.items if getattr(f, "key", "") == "language")
        self.assertIn("sv", [value for value, _key in field.choices])
        self.assertEqual(sf.choice_text(i18n.Translator("en"), "@sv"), "Svenska")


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
        self.put(self.data, "fr.json", {"language_restart": "vieux"}, code="fr", name="Français", english="French")
        self.assertEqual(i18n.Translator("fr")("language_restart"), "vieux")          # better than English until then
        desk = self.desk("fr")
        desk.tick(100)
        self.wait(desk, 1)
        self.assertNotEqual(i18n.Translator("fr")("language_restart"), "vieux")
        self.assertEqual([p.name for p in self.data.iterdir()], ["fr.fetched.json"])
        self.assertFalse(store.outdated("fr"))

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

    def test_trouble_is_only_told_when_somebody_asked(self):
        log = []
        desk = self.desk("fr", opener=self.offline)
        desk.log = log.append
        for round_ in range(3):
            desk.tick(100 + round_ * 2 * store.RETRY_SECONDS)
            self.wait(desk, round_ + 1)
        self.assertEqual([reason for _code, reason in self.news], [store.KNOWN] * 3)
        self.assertEqual(len(log), 1, "and once in the log")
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
        self.assertEqual(self.news, [("fr", store.KNOWN)])


class MoveTest(BuiltProgram):
    def test_fetched_languages_move_with_the_data(self):
        home = self.tmp / "home"
        (home / "languages").mkdir(parents=True)
        for name in ("fr.fetched.json", "pt-BR.json", "pt-BR.own.json", "klingon.json", "notes.txt"):
            (home / "languages" / name).write_text("{}")
        found = [Path(rel).as_posix() for rel in folder_move.files_of(folder_move.DATA, home)]
        self.assertEqual(found, ["languages/fr.fetched.json", "languages/klingon.json", "languages/pt-BR.json", "languages/pt-BR.own.json"])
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
