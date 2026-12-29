"""Savegame tab (v1.4.7): rows, search, filters, options, and the tab in the Tk app."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import save_browser as sb  # noqa: E402
from steam_idle import savegames as sg  # noqa: E402


def game(appid, name):
    return SimpleNamespace(appid=appid, name=name)


class SaveBrowserTests(unittest.TestCase):
    def setUp(self):
        self.games = [game(620, "Portal 2"), game(440, "Team Fortress 2"), game(70, "Half-Life")]
        self.saves = [sg.SaveSet(1, 620, Path("/x"), files=3, size=300, modified=200.0, name="Portal 2"),
                      sg.SaveSet(2, 620, Path("/y"), files=9, size=900, modified=100.0, name="Portal 2"),
                      sg.SaveSet(1, 999, Path("/z"), files=1, size=10, modified=300.0, name="")]
        self.backups = [SimpleNamespace(appid=620, created=10.0), SimpleNamespace(appid=620, created=50.0)]

    def test_rows_join_library_saves_and_backups(self):
        rows = sb.build_rows(self.games, self.saves, self.backups, names=lambda a: f"Name {a}")
        by = {r.appid: r for r in rows}
        self.assertEqual(set(by), {620, 440, 70, 999})
        self.assertEqual(by[620].files, 9)            # the set with the most files wins
        self.assertEqual((by[620].backups, by[620].last_backup), (2, 50.0))
        self.assertFalse(by[440].has_save)
        self.assertEqual(by[440].source, "")
        self.assertFalse(by[999].in_library)
        self.assertEqual(by[999].name, "Name 999")

    def test_extra_off_hides_games_outside_the_library(self):
        rows = sb.build_rows(self.games, self.saves, extra=False)
        self.assertNotIn(999, [r.appid for r in rows])

    def test_show_filter(self):
        self.assertEqual([r.appid for r in sb.build_rows(self.games, self.saves, show="with", sort="appid")],
                         [620, 999])
        self.assertEqual([r.appid for r in sb.build_rows(self.games, self.saves, show="without", sort="appid")],
                         [70, 440])
        self.assertEqual(len(sb.build_rows(self.games, self.saves, show="nonsense")), 4)

    def test_search_by_words_and_appid(self):
        self.assertEqual([r.appid for r in sb.build_rows(self.games, [], query="team  2")], [440])
        self.assertEqual([r.appid for r in sb.build_rows(self.games, [], query="PORTAL")], [620])
        self.assertEqual([r.appid for r in sb.build_rows(self.games, [], query="62")], [620])
        self.assertEqual(sb.build_rows(self.games, [], query="zelda"), [])

    def test_sorts(self):
        names = [r.name for r in sb.build_rows(self.games, [])]
        self.assertEqual(names, ["Half-Life", "Portal 2", "Team Fortress 2"])
        mod = [r.appid for r in sb.build_rows(self.games, self.saves, sort="modified")]
        self.assertEqual(mod[:2], [999, 620])
        size = [r.appid for r in sb.build_rows(self.games, self.saves, sort="size")]
        self.assertEqual(size[0], 620)

    def test_summary(self):
        rows = sb.build_rows(self.games, self.saves)
        self.assertEqual(sb.summary(rows), (4, 2, 910))

    def test_options_normalized(self):
        o = sb.options_from({"savetab_show": "x", "savetab_sort": "size", "savetab_double": "?",
                             "savetab_autoscan": 0})
        self.assertEqual(o["savetab_show"], "all")
        self.assertEqual(o["savetab_sort"], "size")
        self.assertEqual(o["savetab_double"], "edit")
        self.assertFalse(o["savetab_autoscan"])
        self.assertEqual(set(o), set(sb.DEFAULTS))
        from steam_idle.config import Settings
        s = Settings()
        for key, value in sb.DEFAULTS.items():
            self.assertEqual(getattr(s, key), value)

    def test_texts_in_every_language(self):
        from steam_idle.i18n import area
        TEXTS = area("save_editor").TEXTS
        keys = [k for k in TEXTS["en"] if k.startswith("svt_")]
        self.assertGreater(len(keys), 25)
        for lang, texts in TEXTS.items():
            for k in keys:
                self.assertTrue(texts.get(k), (lang, k))


if __name__ == "__main__":
    unittest.main()
