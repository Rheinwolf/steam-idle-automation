"""Savegame tab (v3.9.0): rows, search, filters, options, and the tab in the Tk app."""
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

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
        from steam_idle.i18n_save_editor import TEXTS
        keys = [k for k in TEXTS["en"] if k.startswith("svt_")]
        self.assertGreater(len(keys), 25)
        for lang, texts in TEXTS.items():
            for k in keys:
                self.assertTrue(texts.get(k), (lang, k))


class SaveTabWindowTests(unittest.TestCase):
    def test_tab_scans_filters_and_opens_editor(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import time
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from test_savegames import ACC, make_steam

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                steam = make_steam(Path(tmp))
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       steam_id=str(sg.STEAMID64_BASE + ACC), savegame_ludusavi=False),
                              cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    from steam_idle.library import Game
                    app.games = [Game(620, "Portal 2"), Game(440, "Team Fortress 2")]
                    with mock.patch("steam_idle.library.find_steam_folder", lambda *a, **k: steam), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(app_mod.ludusavi.Manifest, "update", lambda *a, **k: None):
                        app.tabs.select(app.savetab_tab)
                        app._on_tab_changed()
                        end = time.monotonic() + 5
                        while time.monotonic() < end and not app._savetab_scanned:
                            root.update()
                            time.sleep(0.02)
                        self.assertTrue(app._savetab_scanned)
                        tree = app.savetab_tree
                        self.assertEqual(set(tree.get_children()), {"620", "440"})
                        app.savetab_show.set(app._savetab_show_labels["with"])
                        app._savetab_options_changed()
                        self.assertEqual(tree.get_children(), ("620",))
                        self.assertEqual(app.settings.savetab_show, "with")
                        app.savetab_show.set(app._savetab_show_labels["all"])
                        app._savetab_options_changed()
                        app.savetab_query.set("team")
                        self.assertEqual(tree.get_children(), ("440",))
                        app._savetab_action("edit")      # no save → message, no editor
                        self.assertIn("Team Fortress 2", app.savetab_status.get())
                        app.savetab_query.set("")
                        tree.selection_set("620")
                        opened = []
                        with mock.patch.object(app, "_open_save_editor", lambda parent, save=None, **k: opened.append(save)):
                            app._savetab_action("edit")
                        self.assertEqual([s.appid for s in opened], [620])
                        app._savetab_action("backup")
                        end = time.monotonic() + 5
                        while time.monotonic() < end and not app._savetab_backups:
                            root.update()
                            time.sleep(0.02)
                        self.assertEqual(len(sg.list_backups(cfg.DATA_DIR / "savegames")), 1)
                        self.assertTrue(tree.set("620", "backups").startswith("1 ·"))
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
