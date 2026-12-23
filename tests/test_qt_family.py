"""The Steam family in both PC windows: owner column, settings page, loading and the classic form."""
import gc
import importlib.util
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import test_family as base
from steam_idle import cache_store, config as cfg, family as fam, headless
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import KIND_FAMILY, Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
if HAVE_QT:
    import test_qt_tools as tools
FX, ME, NOW = base.FX, base.ME, base.NOW


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtFamilyTest(unittest.TestCase):
    if HAVE_QT:      # the window of test_qt_tools without its tests
        setUpClass = classmethod(lambda cls: tools.QtToolsTest.setUpClass.__func__(cls))
        setUp, tearDown, spin = (getattr(tools.QtToolsTest, n) for n in ("setUp", "tearDown", "spin"))

    def family(self, **options):
        for key, value in options.items():
            setattr(self.s, key, value)
        self.addCleanup(base.Clean._reset)
        fam.set_current(fam.MEMBER, base.share())
        self.engine.games = [base.game(a) for a in (10, 20, 30)]
        fam.update_held(self.engine.games, self.s, NOW)

    def show(self):
        from steam_idle.progress import build_view
        page = self.win.overview
        page.model.set_rows(build_view(self.engine.games, self.s, set(), None, {}, False).rows)
        page._show_extra_columns()
        return page

    def test_overview(self):
        from steam_idle.qt_ui.models import COL_KIND, COL_OWNER, COL_STATE
        page = self.show()
        self.assertTrue(page.table.isColumnHidden(COL_OWNER))
        self.assertTrue(page.kind_boxes[KIND_FAMILY].isHidden(), "no family, no box")
        self.family(family_idle=True)
        page = self.show()
        self.assertFalse(page.table.isColumnHidden(COL_OWNER))
        self.assertFalse(page.kind_boxes[KIND_FAMILY].isHidden())
        rows = {r.appid: r for r in page.model.rows()}
        self.assertEqual([page.model.text(rows[a], COL_OWNER) for a in (10, 20, 30)], ["", "Anna", "Anna"])
        self.assertEqual(page.model.text(rows[20], COL_KIND), self.t("kind_family"))
        self.assertEqual(page.model.text(rows[30], COL_STATE), self.t("fam_hold_in_use"))
        page.column_search.box(COL_OWNER).setText("anna")
        page.apply_search()
        self.assertEqual({r.appid for r in page.model.rows()}, {20, 30})
        self.s.family_owner_column = False
        page._show_extra_columns()
        page.apply_search()
        self.assertEqual(len(page.model.rows()), 3, "a hidden column does not filter")
        page.kind_boxes[KIND_FAMILY].setChecked(False)
        page.apply_search()
        self.assertEqual({r.appid for r in page.model.rows()}, {10})
        self.assertFalse(self.s.include_family)

    def test_settings_page(self):
        self.family()
        self.win.open_settings("family")
        self.spin()
        part = self.win.settings_page.pages["family"].parts()["family"]
        self.assertEqual(part.table.rowCount(), 4)
        self.assertEqual(part.table.item(0, 0).text(), "Me (you)")
        self.assertIn("4 members", part.state.text())
        self.assertIn("My private game", part.unshared.text())
        with mock.patch.object(self.win.live, "post", lambda job: job()), \
                mock.patch.object(self.engine, "reload_family") as again:
            part.refresh.click()
        again.assert_called_once()
        fam.set_current(fam.NONE, None)
        part.tick()
        self.assertTrue(part.table.isHidden())
        self.assertIn("no Steam family", part.state.text())

    def test_options_count_at_once(self):
        self.family(family_idle=True)
        with mock.patch.object(self.engine, "_load_library") as load, \
                mock.patch.object(self.engine, "_retarget") as retarget:
            self.s.family_idle = False
            self.engine.options_changed({"family_idle"})
            self.assertEqual(fam.held(20), "off")
            retarget.assert_called_once()
            load.assert_not_called()
            self.engine.options_changed({"family_show_all"})
            load.assert_called_once()


class EngineTest(base.Clean):
    def test_loading_reads_the_family_and_applies_the_rules(self):
        gc.collect()        # Tk windows of earlier tests must not be freed inside the loading thread
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)      # Windows keeps an open database from being deleted
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        s = Settings(language="en", steam_id=ME, free_steam_login_secure=base.LOGIN)
        with mock.patch.object(cfg, "load_settings", return_value=s):
            engine = headless.Engine()
        engine.t = Translator("en")
        steam, lines = base.FakeSteam(), []
        engine._family_reader, engine.log = steam.reader(), lambda text, *_a: lines.append(text)

        def library(*_a, family=None, **_k):
            return family(ME, [Game(10, "Mine alone", 5)], {10})

        def load(start):
            start()
            end = time.monotonic() + 20
            while engine.loading and time.monotonic() < end:
                while not engine.events.empty():
                    engine.events.get()()
                time.sleep(0.01)

        with mock.patch.object(headless, "fetch_library", library):
            load(lambda: engine._load_library(None))
            self.assertEqual({g.appid for g in engine.games if g.kind == KIND_FAMILY}, {20, 30, 40, 50, 110})
            self.assertEqual(fam.held(20), "off")
            self.assertTrue(any("5 borrowed games" in line for line in lines), lines)
            asked = len(steam.asked)
            with mock.patch.object(fam.time, "time", return_value=NOW + 60):
                load(lambda: engine._load_library(None, silent=True))
                self.assertEqual(len(steam.asked), asked, "the saved answer is still good")
                load(engine.reload_family)
                self.assertEqual(len(steam.asked), 2 * asked)


class ClassicTest(base.Clean):
    def test_form(self):
        try:
            import tkinter as tk
            from tkinter import ttk
            root = tk.Tk()
        except Exception as exc:  # noqa: BLE001 - no Tk or no screen
            self.skipTest(str(exc))
        # Free Tk here: Tcl ends the whole process (Tcl_AsyncDelete) when the garbage collector
        # does it later inside a thread of another test.
        self.addCleanup(gc.collect)
        self.addCleanup(root.destroy)
        from steam_idle.family_ui import FamilyMixin
        from steam_idle.progress import ROW_FILTERED

        class Window(FamilyMixin):
            ROW_KEYS = {ROW_FILTERED: "row_filtered"}

            def __init__(self) -> None:
                self.t, self.settings, self.vars, self._settings_groups = Translator("en"), Settings(), {}, {}
                self.games = [base.game(a) for a in (10, 20)]
                self.playtime_scheduler = self.ach_scheduler = None
                self.lines, self.fed, self.loads = [], 0, []
                self._append = self.lines.append
                self._build_family_group(ttk.Frame(root))

            def _render(self) -> None:
                pass

            def _feed_active_schedulers(self, _games) -> None:
                self.fed += 1

            def _load_library(self, _then, **kw) -> None:
                self.loads.append(kw)

        w = Window()
        fam.set_current(fam.MEMBER, base.share())
        w._family_rules(w.games, True)
        self.assertEqual(len(w._family_tree.get_children()), 4)
        self.assertIn("4 members", w.vars["family_state"].get())
        self.assertEqual(len(w.lines), 1)
        w._family_apply()
        self.assertEqual((w.fed, w.loads), (0, []), "nothing changed")
        for key, value in (("family_idle", True), ("family_quiet_days", "nonsense"), ("family_max_parallel", "99"),
                           ("family_skip_members", "Ben, Anna")):
            w.vars[key].set(value)
        w._family_apply()
        s = w.settings
        self.assertEqual((s.family_idle, s.family_quiet_days, s.family_max_parallel, s.family_skip_members),
                         (True, 14, 32, ["Ben", "Anna"]))
        self.assertEqual((w.fed, w.loads, fam.held(20)), (1, [], "member"))
        w.vars["family_show_all"].set(False)
        w._family_apply()
        self.assertEqual(w.loads, [{"force": True, "silent": True}])
        row = mock.Mock(appid=20, kind=KIND_FAMILY, state=ROW_FILTERED, detail="member")
        self.assertEqual(w._row_state(row), w.t("fam_hold_member"))
        self.assertTrue(w._kind_label(row).endswith("Anna"))
        s.family_owner_column = False
        self.assertEqual(w._kind_label(row), w.t("kind_family"))


if __name__ == "__main__":
    unittest.main()
