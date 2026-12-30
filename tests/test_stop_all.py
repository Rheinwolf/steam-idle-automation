"""v1.9.7: one button stops everything, the other also ends the program."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from steam_idle import stop_all as sa
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.i18n import TEXTS
from steam_idle.i18n import area

LANGS, _ROWS = (area("stop_all").LANGS, area("stop_all").rows)

ROOT = Path(__file__).resolve().parent.parent
CC = shutil.which("gcc") or shutil.which("cc")
SHARED = json.loads((ROOT / "tests/fixtures/shared/stop_all.json").read_text(encoding="utf-8"))
FULL = sa.normalize_options({})


class RuleTests(unittest.TestCase):
    def test_shared_cases(self) -> None:
        self.assertEqual(FULL, SHARED["defaults"])
        for case in SHARED["normalize"]:
            self.assertEqual(sa.normalize_options(case["in"]), {**SHARED["defaults"], **case["out"]}, case["in"])

    def test_settings_have_the_same_defaults_and_survive_the_file(self) -> None:
        self.assertEqual(sa.options_from(Settings()), FULL)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(stop_all_hold="minutes", stop_all_parts=["scans", "free", "x"],
                                   stop_quit_wait_seconds=500), path)
            got = load_settings(path)
        self.assertEqual((got.stop_all_hold, got.stop_all_parts, got.stop_quit_wait_seconds),
                         ("minutes", ["free", "scans"], 120))

    def test_when_to_ask(self) -> None:
        self.assertEqual([sa.must_ask(w, r) for w in sa.ASKS for r in (False, True)],
                         [False, False, False, True, True, True])

    def test_rest_until_something_is_started_by_hand(self) -> None:
        hold = sa.Hold()
        hold.begin(["playtime", "free"], FULL, 100.0)
        self.assertTrue(hold.blocks("free"))
        self.assertFalse(hold.blocks("cards"))
        self.assertFalse(hold.over(10**9))
        self.assertFalse(hold.by_hand("cards"))
        self.assertTrue(hold.by_hand("playtime"))
        self.assertFalse(hold.active)

    def test_rest_for_minutes_and_no_rest(self) -> None:
        hold = sa.Hold()
        hold.begin(sa.PARTS, {**FULL, "stop_all_hold": "minutes", "stop_all_hold_minutes": 2}, 100.0)
        self.assertFalse(hold.over(219.0))
        self.assertTrue(hold.over(220.0))
        self.assertFalse(hold.over(221.0))      # told once
        hold.begin(sa.PARTS, {**FULL, "stop_all_hold": "none"}, 100.0)
        self.assertFalse(hold.active)

    def test_rest_goes_along_into_a_new_version(self) -> None:
        for mode, until in (("manual", float("inf")), ("minutes", 1000.0 + 3500.0)):
            hold, fresh = sa.Hold(), sa.Hold()
            hold.begin(["cards"], {**FULL, "stop_all_hold": mode}, 0.0)
            note = json.loads(json.dumps(hold.note(100.0)))
            self.assertTrue(fresh.restore(note, 1000.0))
            self.assertEqual((fresh.parts, fresh.until), (frozenset(["cards"]), until))
        for bad in (None, 5, {}, {"parts": "x", "seconds": 1}, {"parts": ["cards"], "seconds": "x"},
                    {"parts": ["cards"], "seconds": float("nan")}):
            self.assertFalse(sa.Hold().restore(bad, 0.0))

    def test_every_text_in_every_language(self) -> None:
        for key, row in _ROWS.items():
            self.assertEqual(len(row), len(LANGS), key)
            fields = {name for name in ("{n}", "{time}", "{parts}") if name in row[0]}
            for lang, text in zip(LANGS, row):
                self.assertTrue(text.strip(), (key, lang))
                self.assertEqual({f for f in ("{n}", "{time}", "{parts}") if f in text}, fields, (key, lang))
                self.assertEqual(TEXTS[lang][key], text)


if __name__ == "__main__":
    unittest.main()
