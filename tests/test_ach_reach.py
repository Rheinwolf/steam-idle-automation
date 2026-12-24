"""v4.6.4: table "what is possible" in the Achievements tab: library, with every free package, all of Steam."""

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import ach_reach as ar  # noqa: E402
from steam_idle import catalog, config as cfg  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from steam_idle.i18n_ach_reach import KEYS  # noqa: E402
from steam_idle.library import KIND_FAMILY, Game  # noqa: E402

FIXTURE = Path(__file__).parent / "fixtures" / "shared" / "ach_reach.json"
HAVE_SCREEN = sys.platform in ("win32", "darwin") or bool(os.environ.get("DISPLAY"))
try:
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False


def dots(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def app(**k) -> catalog.CatalogApp:
    return catalog.CatalogApp(**{"name": "x", "kind": 0, "price": 500, "coming_soon": False,
                                 "details_at": time.time(), **k})


def wait_for(test: unittest.TestCase, ready, pump=lambda: None) -> None:
    end = time.monotonic() + 10
    while not ready():
        if time.monotonic() > end:
            test.fail("never ready")
        pump()
        time.sleep(0.01)


class SumTests(unittest.TestCase):
    def test_shared_cases(self) -> None:
        """The same file is checked by ``flutter_preview/test/ach_reach_test.dart``."""
        for case in json.loads(FIXTURE.read_text("utf-8"))["cases"]:
            with self.subTest(case["name"]):
                s = Settings(**case["settings"])
                o = ar.options_from(s)
                core = {int(a): catalog.CatalogApp(name="", achievements=e["ach"], kind=e["kind"], price=e["price"],
                                                   free=e["free"], package=e["package"], store_ach=e["store_ach"],
                                                   coming_soon=e["soon"]) for a, e in case["apps"].items()}
                statuses = {int(a): v for a, v in case["statuses"].items()}
                rest = ar.beyond({r[0] for r in case["rows"]}, [tuple(f) for f in case["free"]], core, statuses,
                                 gone=o["ach_table_gone"], only_games=o["ach_table_only_games"],
                                 complete=case["complete"])
                table = ar.table(Translator("de"), s, ar.own([tuple(r) for r in case["rows"]], statuses), rest,
                                 case["catalog"], dots, True)
                self.assertEqual([list(r) for r in (table.head, *table.rows)], case["table"])
                self.assertEqual(list(table.notes), case["notes"])

    def test_before_the_walk_is_done_no_false_zero(self) -> None:
        table = ar.table(Translator("en"), Settings(), ar.own([(1, 1, 2)], {}), None, ar.CATALOG_READY, str, False)
        self.assertEqual(set(table.rows[1][1:]) | set(table.rows[2][1:]), {"…"})
        self.assertEqual(table.notes, ())

    def test_texts_in_every_language(self) -> None:
        for lang, texts in TEXTS.items():
            for key in KEYS:
                self.assertTrue(texts.get(key), (lang, key))
                self.assertEqual(texts[key].count("{"), TEXTS["en"][key].count("{"), (lang, key))

    def test_options_are_kept_and_repaired(self) -> None:
        self.assertEqual(ar.options_from(SimpleNamespace(ach_table_on="no", ach_table_gone=True)),
                         {**ar.DEFAULTS, "ach_table_gone": True})
        for key, value in ar.DEFAULTS.items():
            self.assertIs(getattr(Settings(), key), value)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(ach_table_only_games=True, ach_table_have=False), path)
            back = load_settings(path)
        self.assertTrue(back.ach_table_only_games)
        self.assertFalse(back.ach_table_have)


class DeskTests(unittest.TestCase):
    def test_counts_in_the_background_and_only_when_needed(self) -> None:
        told, calls = [], []
        desk = ar.Desk(lambda: told.append(1))

        def work() -> ar.Beyond:
            calls.append(1)
            return ar.Beyond(gone_games=len(calls))

        self.assertIsNone(desk.get("a", work))
        wait_for(self, lambda: not desk._busy)
        self.assertEqual(desk.get("a", work).gone_games, 1)
        self.assertEqual((len(calls), len(told)), (1, 1))
        self.assertEqual(desk.get("b", work).gone_games, 1)      # the old answer until the new one is there
        wait_for(self, lambda: not desk._busy)
        self.assertEqual(desk.get("b", work).gone_games, 2)

    def test_an_error_does_not_end_it(self) -> None:
        desk = ar.Desk()
        desk.get("a", lambda: 1 / 0)
        wait_for(self, lambda: not desk._busy)
        self.assertIsNone(desk.rest)
        desk.get("b", ar.Beyond)
        wait_for(self, lambda: desk.rest is not None)


GAMES = [Game(10, "Half", achievements_total=10, achievements_unlocked=5),
         Game(20, "Not counted", achievements_total=20, achievements_unlocked=20),
         Game(30, "Borrowed", kind=KIND_FAMILY, achievements_total=500, achievements_unlocked=1)]


def small_catalog() -> catalog.SteamCatalog:
    cat = catalog.SteamCatalog(None)
    cat.apps.update({10: app(achievements=10), 40: app(achievements=100, free=True, price=-1),
                     50: app(achievements=1000), 60: app(achievements=7, kind=-1, price=-1)})
    cat.complete = True
    return cat


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicWindowTests(unittest.TestCase):
    def setUp(self) -> None:
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(Settings(language="en", debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        root.withdraw()
        apply_theme(root)
        self.app = App(root)
        self.addCleanup(self.app._finish_destroy)
        self.app.games = list(GAMES)
        self.app._profile_statuses = {10: "full", 20: "limited", 40: "full", 50: "full"}

    def lines(self) -> list[list[str]]:
        return [[str(c.cget("text")) for c in line] for line in self.app.ach_table.cells]

    def ready(self) -> None:
        wait_for(self, lambda: not self.app._reach._busy)
        self.app._render()

    def test_table_only_with_achievements_and_can_be_folded(self) -> None:
        app = self.app
        app._set_view_mode("playtime")
        self.assertFalse(app.ach_table.winfo_manager())
        app._set_view_mode("achievements")
        self.assertTrue(app.ach_table.winfo_manager())
        self.assertNotIn("free packages", app.overall_text.get())
        app.on_ach_table()
        self.assertFalse(app.ach_table.winfo_manager())
        self.assertFalse(load_settings(cfg.CONFIG_FILE).ach_table_on)
        app.on_ach_table()
        self.assertTrue(app.ach_table.winfo_manager())
        app._set_view_mode("playtime")
        self.assertFalse(app.ach_table.winfo_manager())

    def test_numbers_with_and_without_the_catalog(self) -> None:
        app = self.app
        app._set_view_mode("achievements")
        self.ready()
        lines = self.lines()
        self.assertEqual(lines[1], ["Library", "2", "30", "25 (83.3 %)", "10", "5 (50.0 %)"])   # nothing borrowed
        self.assertEqual(lines[3][1], Translator("en")("ar_off"))
        self.assertGreater(app.ach_table.cells[3][1].grid_info()["columnspan"], 1)
        app.settings.catalog_cache = True
        app._catalog = small_catalog()
        app._render()
        self.ready()
        lines = self.lines()
        self.assertEqual(lines[2][1:], ["3", "130", "25 (19.2 %)", "110", "5 (4.5 %)"])
        self.assertEqual(lines[3][1:], ["4", "1,130", "25 (2.2 %)", "1,110", "5 (0.5 %)"])
        self.assertEqual(app.ach_table.cells[3][1].grid_info()["columnspan"], 1)
        app.settings.ach_table_gone, app.settings.ach_table_games = True, False
        app._render()
        self.ready()
        self.assertEqual(self.lines()[3][1], "1,137")

    def test_the_settings_page_has_every_option(self) -> None:
        for key in ar.DEFAULTS:
            self.app.vars[key].set(not ar.DEFAULTS[key])
        s = Settings()
        self.app._read_reach_options(s)
        self.assertEqual(ar.options_from(s), {k: not v for k, v in ar.DEFAULTS.items()})


class NewWindowTests(unittest.TestCase):
    @unittest.skipUnless(HAVE_QT, "needs PySide6")
    def test_table_follows_the_answer(self) -> None:
        from PySide6.QtWidgets import QApplication
        QApplication.instance() or QApplication([])
        from steam_idle.qt_ui.ach_table import AchTable
        widget = AchTable()
        t = Translator("en")
        widget.show_table(ar.table(t, Settings(), ar.Sum(1, 2, 2), ar.Beyond(), ar.CATALOG_OFF, str, False))
        self.assertFalse(widget.isHidden())
        self.assertEqual(widget.cells[3][1].text(), t("ar_off"))
        self.assertEqual(len(widget.cells[3]), 2)
        full = ar.table(t, Settings(), ar.Sum(1, 2, 2), ar.Beyond(gone_games=1), ar.CATALOG_READY, str, False)
        widget.show_table(full)
        self.assertEqual([c.text() for c in widget.cells[3]], list(full.rows[2]))
        self.assertFalse(widget.notes.isHidden())
        widget.show_table(None)
        self.assertTrue(widget.isHidden())
        widget.deleteLater()

    def test_the_engine_makes_the_table(self) -> None:
        from steam_idle.engine_catalog import CatalogMixin

        class Engine(CatalogMixin):
            settings, t, games = Settings(catalog_cache=True), Translator("en"), []
            free = SimpleNamespace(known_apps=list)

        e = Engine()
        e._catalog_init()
        e.catalog, e.profile_cache = small_catalog(), object()
        view = SimpleNamespace(rows=[SimpleNamespace(appid=10, unlocked=5, total_achievements=10, kind="game")])
        e.achievement_table(view)
        wait_for(self, lambda: not e._reach._busy)
        self.assertEqual(e.achievement_table(view).rows[2][2], e._num(1110))
        e.settings.ach_table_on = False
        self.assertIsNone(e.achievement_table(view))


if __name__ == "__main__":
    unittest.main()
