"""v2.0.8: playlists and "paid games only" in the Qt window, with real worker processes."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_qt_stop_all as window  # noqa: E402 - its real window with a stand-in for Steam

from steam_idle import playlists as pl, price_target, steam_state  # noqa: E402
from steam_idle.library import Game  # noqa: E402


def window_order():
    from PySide6.QtCore import Qt
    return Qt.SortOrder.DescendingOrder


@unittest.skipUnless(window.HAVE_QT and window.CC and sys.platform != "win32", "needs PySide6 and a C compiler")
class QtPlaylistTests(unittest.TestCase):
    setUpClass = classmethod(window.QtStopTests.setUpClass.__func__)
    tearDownClass = classmethod(window.QtStopTests.tearDownClass.__func__)
    pump, on_engine, _close = window.QtStopTests.pump, window.QtStopTests.on_engine, window.QtStopTests._close

    def setUp(self) -> None:
        library = [Game(480, "Space", 540), Game(570, "Free one", 5400, kind="free"), Game(730, "Shooter", 30000, kind="free"),
                   Game(620, "Portal", 1200), Game(400, "Gone from the store", 180)]
        store = {480: price_target.StorePrice(999, 999), 620: price_target.StorePrice(999, 1999), 400: price_target.StorePrice()}
        for name, value in (("steam_idle.headless.fetch_library", lambda *a, **k: list(library)),
                            ("steam_idle.headless.price_target.refresh_prices", lambda *a, **k: store)):
            p = mock.patch(name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(pl.set_paid, None)
        self.addCleanup(pl.set_groups, None)
        window.QtStopTests.setUp(self)
        self.s.excluded, self.s.watch_for_new_games = [730], False
        self.s.hours_per_game = self.s.skip_above_hours = 0.0
        self.engine._library_file, self.engine.steam = (lambda: self.dll), list(steam_state.READY)[0]
        self.win.live.load(False, silent=True)
        self.assertTrue(self.pump(10, lambda: self.engine.games is not None and not self.engine.loading))

    def running(self) -> set[int]:
        run = self.engine.runners.get("playtime")
        return {j.appid for j in run.snapshot().running} if run is not None else set()

    def wait_for(self, want: set[int]) -> None:
        self.assertTrue(self.pump(30, lambda: self.running() == want), (self.running(), want))

    def make(self, *games: int) -> str:
        from steam_idle.qt_ui import playlists_dialog as pd
        with mock.patch.object(pd, "ask_name", lambda _w, _s: "Favourites"):
            return pd.create(self.win, games)

    def test_the_delete_key_takes_a_game_out(self) -> None:
        """v3.8.5, like in the window of before v2.2.8."""
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        from steam_idle.qt_ui import playlists_dialog as pd
        ident = self.make(620, 570)
        page = pd.open_playlists(self.win)
        page.shown = ident
        page.refresh()
        self.pump(0.3)
        self.win.activateWindow()
        page.mine.table.setFocus()
        page.mine.table.selectRow(0)
        self.pump(0.3)
        QTest.keyClick(page.mine.table, Qt.Key.Key_Delete)
        self.assertTrue(self.pump(3, lambda: len(page.mine.model.rows()) == 1))

    def test_one_button_starts_the_list_until_stopped(self) -> None:
        from steam_idle.qt_ui import playlists_dialog as pd
        ident = self.make(620, 730, 570)
        page = pd.open_playlists(self.win)
        page.shown = ident
        page.refresh()
        self.assertEqual([r.state for r in page.mine.model.rows()], ["ok", "excluded", "ok"])
        page.start_btn.click()
        self.wait_for({620, 570})
        self.assertEqual({j.seconds for j in self.engine.runners["playtime"].jobs}, {0})
        self.assertIn("Favourites", self.win.overview.what.currentText())
        self.assertEqual((self.win.overview.slots.value(), self.win.overview.slots.isEnabled()), (32, False))
        self.assertTrue(self.pump(10, lambda: page.mine.model.rows()[0].state == "running"))
        page.mine.select(lambda r: r.appid == 570)
        page._remove()                                  # changes count at once
        page.query.setText("space")
        self.pump(10, lambda: len(page.found.model.rows()) == 1)     # the search waits a moment, a busy PC longer
        self.assertEqual([g.appid for g in page.found.model.rows()], [480])
        page.found.activated.emit(page.found.model.rows()[0])
        self.wait_for({620, 480})
        self.win.stopper.items["stop"].clicked.emit(True)       # the big button ends a playlist as well
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))
        self.assertEqual(self.engine.done, set())
        page.close()

    def test_paid_games_only_and_back(self) -> None:
        box = self.win.overview.what
        box.setCurrentIndex(box.findData(pl.PAID))
        self.win.flush()
        self.win.overview.toggle_run("playtime")
        self.wait_for({480, 620})
        self.assertTrue(self.win.overview.slots.isEnabled())
        box.setCurrentIndex(0)
        self.win.flush()
        self.wait_for({480, 620, 400, 570})
        self.win.live.stop_mode("playtime")
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))

    def choose(self, ident: str) -> None:
        box = self.win.overview.what
        box.setCurrentIndex(box.findData(ident))
        self.win.flush()

    def shown(self) -> list[list[int]]:
        return [[r.appid for r in m.rows()] for m in self.win.overview.models()]

    def test_two_tables_one_above_the_other(self) -> None:
        page = self.win.overview
        self.win.resize(1280, 900)
        self.win.show()
        self.assertIsNone(page.lower)
        self.choose(pl.FREE_FIRST)
        self.assertTrue(self.pump(10, lambda: page.lower is not None and page.lower.isVisible()))
        self.assertEqual([set(ids) for ids in self.shown()], [{570, 730}, {480, 620, 400}])
        self.assertIn("(2)", page.upper_head.text())
        self.assertIn("(3)", page.lower.head.text())
        top, low = page.tables()
        self.pump(1, lambda: False)
        self.assertGreater(low.mapToGlobal(low.rect().topLeft()).y(), top.mapToGlobal(top.rect().bottomLeft()).y())
        self.assertEqual([top.columnWidth(c) for c in range(top.model().columnCount())],
                         [low.columnWidth(c) for c in range(low.model().columnCount())])
        page.search.setText("space")                    # one search, one sorting, one mark for both
        page.apply_search()
        self.assertEqual(self.shown(), [[], [480]])
        page.search.setText("")
        page.apply_search()
        top.horizontalHeader().setSortIndicator(1, window_order())
        self.assertEqual(self.shown(), [[730, 570], [480, 620, 400]])
        top.horizontalHeader().setSortIndicator(-1, window_order())
        top.selectRow(0)
        low.selectRow(1)
        self.assertEqual((top.selectionModel().hasSelection(), low.selectionModel().hasSelection()), (False, True))
        self.choose(pl.PAID_FIRST)
        self.assertTrue(self.pump(10, lambda: set(self.shown()[0]) == {480, 620, 400}))
        page.set_mode("achievements")
        self.pump(2, lambda: not page.lower.isVisible())
        self.assertFalse(page.lower.isVisible() or page.upper_head.isVisible())
        page.set_mode("playtime")
        self.assertTrue(self.pump(5, lambda: page.lower.isVisible()))
        self.choose("")
        self.assertTrue(self.pump(10, lambda: not page.lower.isVisible() and len(self.shown()[0]) == 5))

    def test_first_the_free_games_then_the_others(self) -> None:
        self.s.hours_per_game = 0.001                   # 3.6 seconds each
        self.s.excluded = []
        self.choose(pl.FREE_FIRST)
        self.win.overview.toggle_run("playtime")
        self.wait_for({570, 730})
        self.wait_for({480, 620, 400})
        self.win.live.stop_mode("playtime")
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))

    def test_options_of_the_two_tables(self) -> None:
        from steam_idle.qt_ui import playlists_dialog as pd
        page = pd.open_playlists(self.win)
        page.shown = pl.PAID_FIRST
        page.refresh()
        self.assertTrue(page.start_btn.isEnabled() and page.both.isHidden() and not page.fill.isHidden())
        page.fill.box.setChecked(True)
        page.unknown.setCurrentIndex(pl.GROUPS.index("skip"))
        self.assertFalse(self.s.playlist_split["fill"])         # v3.1.6: waits for "Save"
        page.save_btn.click()
        self.assertEqual((self.s.playlist_split["fill"], self.s.playlist_split["unknown"]), (True, "skip"))
        page.shown = pl.FREE
        page.refresh()
        self.assertTrue(page.fill.isHidden() and not page.groups_pair.isHidden())
        page.close()

    def test_every_game_for_a_few_minutes(self) -> None:
        from steam_idle.progress import ROW_OPEN, Row
        from steam_idle.qt_ui import playlists_dialog, rows
        dialog = playlists_dialog.open_playlists(self.win)
        self.addCleanup(dialog.done, 0)
        dialog.which.setCurrentIndex(dialog.which.findData(pl.TOUCH))
        self.assertTrue(dialog.goal_pair.isHidden() and not dialog.touch_pairs[0].isHidden())
        dialog.minutes.setValue(7)
        dialog.extra.setValue(2)
        self.assertEqual((self.s.touch_minutes, dialog.save_btn.isEnabled()), (5, True))
        dialog.save_btn.click()
        self.assertFalse(dialog.save_btn.isEnabled())
        self.assertEqual((self.s.touch_minutes, self.s.touch_extra_minutes, self.s.touch_games), (7, 2, "all"))
        self.assertTrue(dialog.groups_pair.isHidden())
        dialog.touched.setCurrentIndex(list(pl.TOUCH_GAMES).index("free_first"))
        self.assertFalse(dialog.groups_pair.isHidden())         # follows what is chosen, saved or not
        dialog.save_btn.click()
        self.assertEqual(self.s.touch_games, "free_first")
        row = Row(1, "X", "game", ROW_OPEN, 2 / 60, 0.4, target=5 / 60)
        self.assertEqual(rows.progress_text(row, achievements=False), "2 / 5 min")

    def test_a_click_counts_nothing_and_saving_begins_anew(self) -> None:
        """v3.1.6: with 5,000 games every click on the minutes froze the window, and so did all news of the engine."""
        from steam_idle.qt_ui import playlists_dialog as pd
        self.s.excluded, self.s.touch_minutes = [], 600
        self.choose(pl.TOUCH)
        page = pd.open_playlists(self.win)
        page.start_btn.click()
        self.wait_for({480, 400})                       # the others have ten hours already
        run = self.engine.runners["playtime"]
        first = {j.game.appid: j for j in run.jobs}
        with mock.patch.object(pd, "select_games", wraps=pd.select_games) as count:
            for minutes in range(599, 589, -1):
                page.minutes.setValue(minutes)
            self.pump(1.5, lambda: False)
            for _ in range(5):
                page._news(None)
            self.assertEqual((count.call_count, self.s.touch_minutes), (0, 600))
            self.assertEqual({j.game.appid: j for j in run.jobs}, first)
            self.assertIn("stops all running games", page.status.text())
            with mock.patch.object(run, "retarget", wraps=run.retarget) as retarget:
                page.save_btn.click()
                self.assertEqual(self.s.touch_minutes, 590)
                self.assertTrue(self.pump(25, lambda: self.running() == {480, 400} and not {id(j) for j in run.jobs} & {id(j) for j in first.values()}))
                self.assertEqual(retarget.call_count, 1)
        with mock.patch.object(pd, "ask", return_value=False) as ask:
            page.minutes.setValue(1)
            page.which.setCurrentIndex(page.which.findData(pl.PAID))        # asks, and "no" forgets it
            self.assertEqual((ask.call_count, self.s.touch_minutes, page.dirty), (1, 590, False))
            page.done(0)
            self.assertEqual(ask.call_count, 1)
        self.win.live.stop_mode("playtime")
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))

    def test_a_view_begins_with_the_chosen_list(self) -> None:
        win, page = self.win, self.win.overview
        self.assertEqual(page.model.tab, "all")
        win.set_option("list_start_tab", "open")
        win.show_mode("achievements")
        self.assertEqual((page.model.tab, page.tabs.currentRouteKey()), ("open", "open"))
        win.show_mode("playtime")
        self.assertEqual((page.model.tab, page.tabs.currentRouteKey()), ("open", "open"))
        page.set_tab("done")
        win.show_mode("playtime")                       # already there: what was clicked stays
        self.assertEqual(page.model.tab, "done")
        win.open_page("free")
        self.assertEqual(win.pages.made("free").tab, "waiting")
        win.show_mode("playtime")
        self.assertEqual(page.model.tab, "open")
        win.set_option("list_start_when", "start")
        page.set_tab("done")
        win.show_mode("achievements")
        win.show_mode("playtime")
        self.assertEqual(page.model.tab, "done")

    def test_deleting_the_running_list_stops_it(self) -> None:
        from steam_idle.qt_ui import playlists_dialog as pd
        ident = self.make(480)
        page = pd.open_playlists(self.win)
        page.shown = ident
        page.refresh()
        page._start()
        self.wait_for({480})
        asked = []
        with mock.patch.object(pd, "ask", lambda _w, text, _t="": not asked.append(text)):
            page._delete()
        self.win.flush()
        self.assertIn("running right now", asked[0])
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))
        self.assertEqual((self.s.playlists, self.s.playlist_active), ([], ""))
        page.close()

    def test_options_and_menu(self) -> None:
        from steam_idle.qt_ui import playlists_dialog as pd
        ident = self.make()
        page = pd.open_playlists(self.win)
        page.shown = ident
        page.refresh()
        page.goal.setCurrentIndex(pl.GOALS.index("each"))
        page.hours.setValue(2.5)
        page.order.setCurrentIndex(1)
        page.save_btn.click()
        p = self.s.playlists[0]
        self.assertEqual((p["goal"], p["hours"], p["order"], p["games"]), ("each", 2.5, "app", []))
        page._fill()
        self.assertEqual(self.s.playlists[0]["games"], [570, 620, 480, 400])        # most played, nothing excluded
        page.mine.select(lambda r: r.appid == 480)
        page._move(-1)
        page._move(-1)
        self.assertEqual(self.s.playlists[0]["games"], [480, 570, 620, 400])
        menu = pd.menu(self.win, self.win, 480)
        self.assertEqual([a.text() for a in menu.actions()][0], "Favourites (4)")
        menu.actions()[0].trigger()
        self.assertEqual(self.s.playlists[0]["games"], [570, 620, 400])
        page.close()


if __name__ == "__main__":
    unittest.main()
