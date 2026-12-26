"""The total playtime with up to 20 decimals (v5.1.4). The phone apps read the same file."""
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle import config, rank_digits as rd
from steam_idle.i18n import Translator
from steam_idle.rank_words import Words

SHARED = json.loads((Path(__file__).parent / "fixtures" / "shared" / "rank_digits.json").read_text(encoding="utf-8"))


class DigitsTest(unittest.TestCase):
    def test_shared_cases(self):
        for c in SHARED["cases"]:
            with self.subTest(c):
                ns = rd.nanoseconds(c["hours"], c["running"], c["seconds"])
                self.assertEqual(ns, c["ns"])
                self.assertEqual(rd.split(ns, c["decimals"], lambda: SHARED["made_up"]), (c["whole"], c["clock"], c["small"]))
                self.assertEqual(rd.fraction(ns, c["decimals"]), c["fraction"])

    def test_units_follow_the_decimals(self):
        self.assertEqual([rd.groups(n) for n in (0, 3, 4, 6, 7, 9, 10, 13, 16, 19, 20)], [0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 6])

    def test_the_show_stands_still_when_nothing_runs(self):
        self.assertEqual(rd.made_up(0)(), 0)
        self.assertTrue(all(0 <= rd.made_up(1)() < 1000 for _ in range(50)))

    def test_words(self):
        report = type("R", (), {"total": 17231.35})()
        w = Words(Translator("de"))
        self.assertEqual(w.total(report, 0, 5), ("17.231,350 h", ""))
        w.decimals = 4
        self.assertEqual(w.total(report, 1, 4.318), ("17.231 h · 21 min · 04 s", "318 ms"))
        w.split = False
        self.assertEqual(w.total(report, 0, 0), ("17.231,3500 h", ""))
        w.decimals = 20
        self.assertEqual(w.total(report, 0, 0), ("17.231,35000000000000000000 h", ""))

    def test_the_old_setting_moves_along(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            for saved, expected in (({"stats_float_decimals": 5}, 5), ({"stats_float_decimals": 2}, 3), ({}, 3),
                                    ({"stats_float_decimals": 5, "rank_decimals": 0}, 0)):
                path.write_text(json.dumps(saved), encoding="utf-8")
                self.assertEqual(config.load_settings(path).rank_decimals, expected, saved)


if __name__ == "__main__":
    unittest.main()
