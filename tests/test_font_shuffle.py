"""Another font every now and then (v3.6.6): when, which one, and what is remembered. No window here."""
import json
import random
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, font_files as ff, font_shuffle as fsh, font_store as fs, folder_merge  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS  # noqa: E402

LATIN = ("basic", "latin", "latin_ext")


def font(name, source=fs.BUNDLED, kind=fs.SANS, scripts=LATIN, files=()):
    return fs.Font(name, source, kind, scripts=scripts, files=tuple(map(Path, files)))


def options(**values):
    return fsh.options_from(Settings(font_shuffle=True, **values))


def empty(**values):
    return {"last": 0.0, "now": {}, "files": [], "language": "en", "seen": [], **values}


class SettingsTest(unittest.TestCase):
    def test_off_unless_somebody_wants_it(self):
        usual = fsh.options_from(Settings())
        self.assertFalse(usual["font_shuffle"])
        self.assertEqual({k: getattr(Settings(), k) for k in usual}, usual)

    def test_nonsense_becomes_the_usual(self):
        usual = fsh.options_from({})
        for bad in (None, "x", [], {}, -5.5, float("nan"), float("inf"), True, [None, 3, {}]):
            with self.subTest(bad=bad):
                got = fsh.options_from({k: bad for k in usual})
                self.assertTrue(1 <= got["font_shuffle_every"] <= 999)
                self.assertIn(got["font_shuffle_unit"], fsh.UNITS)
                self.assertIsInstance(got["font_sample"], str)
                self.assertTrue(set(got["font_shuffle_kinds"]) <= set(fs.KINDS))

    def test_survives_the_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"font_shuffle": True, "font_shuffle_every": 5000, "font_shuffle_unit": "years",
                                        "font_favourites": ["Lora", "Lora", 7, ""], "font_sample": "a\nb" + "x" * 900}), encoding="utf-8")
            got = cfg.load_settings(path)
        self.assertEqual((got.font_shuffle, got.font_shuffle_every, got.font_shuffle_unit, got.font_favourites),
                         (True, 999, "days", ["Lora"]))
        self.assertEqual((got.font_sample[:3], len(got.font_sample)), ("abx", fsh.SAMPLE))


class WhenTest(unittest.TestCase):
    def test_every_unit(self):
        at = datetime(2026, 1, 31, 12, 0).timestamp()
        for unit, seconds in fsh.SECONDS.items():
            self.assertEqual(fsh.next_at(at, 3, unit) - at, 3 * seconds)
        for every, day in ((1, datetime(2026, 2, 28, 12, 0)), (2, datetime(2026, 3, 31, 12, 0)), (12, datetime(2027, 1, 31, 12, 0))):
            self.assertEqual(fsh.next_at(at, every, "months"), day.timestamp())

    def test_waits_from_the_last_change_also_over_a_restart(self):
        state = empty(last=1_000_000.0, now={fs.TEXT: "Lora"})
        self.assertEqual(fsh.wait(state, options(), 1_000_000 + 3600), 86_400 - 3600)
        self.assertEqual(fsh.wait(state, options(), 1_000_000 + 40 * 86_400), 0)        # off for weeks: one change, not forty

    def test_first_time_and_a_clock_that_was_wrong(self):
        self.assertEqual(fsh.wait(empty(), options(), 5e8), 0)
        self.assertEqual(fsh.wait(empty(last=9e8, now={fs.TEXT: "Lora"}), options(), 5e8), 0)


class WhichTest(unittest.TestCase):
    def setUp(self):
        self.fonts = [font("Lora", kind=fs.SERIF), font("Inter"), font("Own", fs.OWN, files=["/x/own.ttf"]), font("System", fs.INSTALLED),
                      font("Loaded", fs.LOADED), font("Cloud", fs.WEB), font("Code", kind=fs.MONO), font("Runes", scripts=("greek",)),
                      font(fs.GAP_FONTS[0])]

    def names(self, **values):
        return {f.family for f in fsh.pool(self.fonts, options(**values), "en")}

    def test_sources(self):
        self.assertEqual(self.names(), {"Lora", "Inter", "Loaded", "Code"})
        self.assertEqual(self.names(font_shuffle_from="pc"), {"Own", "System"})
        self.assertEqual(self.names(font_shuffle_from="all"), {"Lora", "Inter", "Loaded", "Code", "Own", "System"})
        self.assertEqual(self.names(font_shuffle_from="favourites", font_favourites=["own", "Runes", "Cloud"]), {"Own"})

    def test_kinds_and_none_ticked_means_all(self):
        self.assertEqual(self.names(font_shuffle_kinds=["serif"]), {"Lora"})
        self.assertEqual(self.names(font_shuffle_kinds=[]), self.names())

    def test_nobody_twice_before_all_had_a_turn(self):
        rng, state, got = random.Random(4), empty(), []
        for _ in range(12):
            state = fsh.draw(self.fonts, options(), "en", state, lambda _f: True, rng)
            got.append(state["now"][fs.TEXT])
        for i in range(0, 12, 4):
            self.assertEqual(len(set(got[i:i + 4])), 4, got)
        self.assertTrue(all(a != b for a, b in zip(got, got[1:])), got)

    def test_without_fairness_still_never_the_same_again(self):
        rng, state, before = random.Random(1), empty(), ""
        for _ in range(60):
            state = fsh.draw(self.fonts, options(font_shuffle_fair=False), "en", state, lambda _f: True, rng)
            self.assertNotEqual(state["now"][fs.TEXT], before)
            before = state["now"][fs.TEXT]
        self.assertEqual(state["seen"], [])

    def test_the_only_font_stays(self):
        state = fsh.draw([font("Lora")], options(), "en", empty(now={fs.TEXT: "Lora"}, seen=["Lora"]), lambda _f: True)
        self.assertEqual(state["now"][fs.TEXT], "Lora")

    def test_the_first_draw_is_never_ones_own_font(self):
        for seed in range(30):
            for parts, role in (("one", fs.TEXT), ("titles", fs.TITLE)):
                state = fsh.draw(self.fonts, options(font_shuffle_parts=parts), "en", empty(), lambda _f: True, random.Random(seed), own={role: "Inter"})
                self.assertNotEqual(state["now"][role], "Inter")
        only = fsh.draw([font("Lora")], options(), "en", empty(), lambda _f: True, own={fs.TEXT: "Lora"})
        self.assertEqual(only["now"][fs.TEXT], "Lora")

    def test_parts(self):
        one = fsh.draw(self.fonts, options(), "en", empty(), lambda _f: True)["now"]
        self.assertEqual((set(one), len(set(one.values()))), ({fs.TEXT, fs.TITLE, fs.LIST}, 1))
        self.assertEqual(set(fsh.draw(self.fonts, options(font_shuffle_parts="titles"), "en", empty(), lambda _f: True)["now"]), {fs.TITLE})
        mixed = fsh.draw(self.fonts, options(font_shuffle_parts="mixed"), "en", empty(), lambda _f: True)["now"]
        self.assertEqual((set(mixed), len(set(mixed.values())), mixed[fs.FIXED]), (set(fs.ROLES), 4, "Code"))

    def test_one_that_cannot_write_is_passed_over(self):
        state = fsh.draw(self.fonts, options(), "en", empty(), lambda f: f.family == "Inter")
        self.assertEqual(state["now"][fs.TEXT], "Inter")
        self.assertIsNone(fsh.draw(self.fonts, options(), "en", empty(), lambda _f: False))
        self.assertIsNone(fsh.draw([], options(), "en", empty(), lambda _f: True))

    def test_files_of_an_own_font_are_remembered(self):
        state = fsh.draw(self.fonts, options(font_shuffle_from="pc"), "en", empty(), lambda f: f.source == fs.OWN)
        self.assertEqual(state["files"], [str(Path("/x/own.ttf"))])

    def test_what_comes_along_is_enough_for_every_language(self):
        """Otherwise the switch would do nothing for somebody. Where the package has too few, the fonts of the PC join in."""
        here = [f for f in fs.catalogue() if f.source == fs.BUNDLED]
        for language in LANGUAGE_NAMES:
            with self.subTest(language=language):
                few = len(fsh.pool(here, options(), language)) < fsh.ENOUGH
                self.assertFalse(few and set(ff.needs(language)) <= {"basic", "latin", "latin_ext", "cyrillic", "cyrillic_ext"})
                system = font("System", fs.INSTALLED, fs.OTHER, ff.needs(language))
                self.assertEqual("System" in [f.family for f in fsh.pool([*here, system], options(), language)], few)


class FileTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.on = Settings(font_shuffle=True)

    def test_there_again_after_a_restart(self):
        state = empty(last=5e8, now={fs.TEXT: "Lora"}, seen=["Lora"])
        fsh.save(state, self.dir)
        self.assertEqual(fsh.current(self.on, "en", self.dir), state)
        self.assertIsNone(fsh.current(Settings(), "en", self.dir))          # off
        self.assertIsNone(fsh.current(self.on, "ja", self.dir))             # drawn for another language

    def test_a_broken_file_means_ones_own_fonts(self):
        for text in ("", "{", "[]", '{"now": 3}', '{"now": {"qt_font": 5}, "last": "x", "seen": 1, "files": {}, "language": "en"}',
                     '{"now": {"qt_accent": "Lora"}, "language": "en"}'):
            with self.subTest(text=text):
                (self.dir / fsh.FILE).write_text(text, encoding="utf-8")
                self.assertIsNone(fsh.current(self.on, "en", self.dir))

    def test_two_folders_become_one(self):
        rule = folder_merge.JSON_RULES[fsh.FILE]
        self.assertEqual((rule({"a": 1}, {"b": 2}, True), rule({"a": 1}, {"b": 2}, False)), ({"b": 2}, {"a": 1}))


class LettersTest(unittest.TestCase):
    def test_every_language_has_its_own(self):
        for language, own in (("de", "äöüßÄÖÜ"), ("pl", "ąęłż"), ("ru", "жщы"), ("ar", "عغ"), ("hi", "कि्"), ("ja", "設定"), ("tr", "ğış")):
            with self.subTest(language=language):
                got = fsh.letters(TEXTS[language])
                self.assertEqual([c for c in own + "aZ09" if c not in got], [])
                self.assertFalse(any(c.isspace() for c in got))

    def test_the_letters_to_look_at(self):
        self.assertTrue(fsh.alphabet("äß").startswith("AaBb") and fsh.alphabet("äß").endswith("äß"))
        self.assertTrue(fsh.alphabet("жщ").startswith("жщ Aa"))
        for language in LANGUAGE_NAMES:
            text = fsh.alphabet(fsh.letters(TEXTS[language]))
            self.assertTrue(30 < len(text) <= fsh.SAMPLE and text.isprintable(), text)


if __name__ == "__main__":
    unittest.main()
