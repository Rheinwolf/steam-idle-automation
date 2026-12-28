"""v3.1.7: the Playtime page with the blocks of a plan, with real worker processes."""
from __future__ import annotations

import sys
import unittest
from unittest import mock

import test_qt_playlists as lists

from steam_idle import plans, playlists as pl


@unittest.skipUnless(lists.window.HAVE_QT and lists.window.CC and sys.platform != "win32", "needs PySide6 and a C compiler")
class QtPlanTest(unittest.TestCase):
    setUpClass = classmethod(lists.QtPlaylistTests.setUpClass.__func__)
    tearDownClass = classmethod(lists.QtPlaylistTests.tearDownClass.__func__)
    pump, on_engine, _close = lists.QtPlaylistTests.pump, lists.QtPlaylistTests.on_engine, lists.QtPlaylistTests._close
    running, wait_for, make = lists.QtPlaylistTests.running, lists.QtPlaylistTests.wait_for, lists.QtPlaylistTests.make

    def setUp(self) -> None:
        self.addCleanup(plans.forget)
        lists.QtPlaylistTests.setUp(self)
        plans.adopt(self.s)
        self.over = self.win.overview
        self.over._sync_mode_boxes()

    def pick(self, ident: str) -> None:
        i = self.over.what.findData(ident)
        self.assertGreaterEqual(i, 0, ident)
        self.over.what.setCurrentIndex(i)

    def choices(self) -> list[str]:
        return [self.over.what.itemData(i) for i in range(self.over.what.count())]

    def blocks(self) -> list[tuple]:
        return [(b["id"], b["games"], b["goal"]) for b in plans.active(self.s)["blocks"]]

    def test_build_a_plan_and_run_it(self) -> None:
        over, saved = self.over, self.blocks()
        self.assertEqual(self.choices()[:2], ["old", "new:mix"])
        self.assertTrue(over.order_pair.isHidden())
        self.pick("new:mix")                                    # opens the blocks, nothing is saved yet
        panel = over.panel
        self.assertEqual((panel.isHidden(), over.list_box.isHidden(), self.blocks()), (False, True, saved))
        self.assertEqual(over.what.currentData(), "plan1")
        key = "plan.plan1."
        rows = panel.rows()
        self.assertEqual((rows[key + "b1.low"].control.value(), rows[key + "b1.high"].control.value()), (36, 384))
        first, second = panel.blocks["b1"], panel.blocks["b2"]
        rows[key + "b1.goal"].control.setCurrentIndex([v for v, _k in rows[key + "b1.goal"].field.choices].index("hours"))
        rows = panel.rows()
        self.assertNotIn(key + "b1.low", rows)
        self.assertIsNot(panel.blocks["b1"], first)
        self.assertIs(panel.blocks["b2"], second)               # only what is another block is made anew
        rows[key + "b1.hours"].control.setValue(50)
        panel.add_btn.click()
        panel.finish()
        self.assertEqual(list(panel.blocks), ["b1", "b2", "b3"])
        panel.blocks["b3"].buttons["up"].click()
        panel.finish()
        panel.blocks["b2"].buttons["drop"].click()
        panel.finish()
        self.assertEqual(list(panel.blocks), ["b1", "b3"])
        self.assertEqual(self.blocks(), saved)
        panel.save_btn.click()
        self.assertEqual(([b[:2] for b in self.blocks()], panel.drafts, self.s.plan_active), ([("b1", "paid"), ("b3", "all")], {}, "plan1"))
        over.plan_btn.click()
        self.assertEqual((panel.isHidden(), over.list_box.isHidden()), (True, False))
        self.assertTrue(self.pump(10, lambda: over._order == ("b1", "b3")))
        self.assertIn("50 h", over.upper_head.text())
        self.win.live.start_mode("playtime")
        self.wait_for({480, 620, 400})
        self.win.live.stop_mode("playtime")
        self.wait_for(set())

    def test_choose_and_delete_plans(self) -> None:
        self.pick("new:touch")
        self.over.panel.save()
        self.over.panel.finish()
        self.assertEqual((self.s.plan_active, len(self.s.plans)), ("plan1", 2))
        self.pick("old")                                        # a saved one counts at once
        self.over.panel.finish()
        self.assertEqual((self.s.plan_active, self.over.panel.drafts), ("old", {}))
        self.over.panel.gone_btn.click()
        self.over.panel.discard()
        self.assertEqual(len(self.s.plans), 2)
        self.over.panel.gone_btn.click()
        self.over.panel.save()
        self.over.panel.finish()
        self.assertEqual((self.s.plan_active, len(self.s.plans)), ("plan1", 1))
        self.assertTrue(self.over.panel.gone_btn.isHidden())    # there is always one
        self.assertNotIn("old", self.choices())

    def test_a_dropped_new_plan_leaves_nothing_behind(self) -> None:
        panel = self.over._the_panel()
        self.pick("new:mix")
        panel.change("plan.plan1.b1.low", 9.0)
        self.pick("new:touch")
        self.assertEqual(panel.drafts, {"plan_active": "new:touch"})
        self.pick("old")
        self.assertEqual((panel.drafts, len(self.s.plans)), ({}, 1))

    def test_low_and_high_may_cross_while_typing(self) -> None:
        self.pick("new:mix")
        rows = self.over.panel.rows()
        rows["plan.plan1.b1.low"].control.setValue(500)
        self.assertEqual((rows["plan.plan1.b1.low"].control.value(), rows["plan.plan1.b1.high"].control.value()), (500, 384))
        self.assertIn("384", self.over.what.currentText())

    def test_roll_again(self) -> None:
        from steam_idle.qt_ui import plan_panel
        self.pick("new:mix")
        panel = self.over.panel
        panel.save()
        panel.finish()
        self.assertFalse(panel.roll_btn.isHidden())
        with mock.patch.object(plan_panel, "ask", return_value=False), mock.patch.object(plans, "roll_again") as roll:
            panel.roll()
            self.pump(0.3, lambda: roll.called)
            self.assertFalse(roll.called)
        with mock.patch.object(plan_panel, "ask", return_value=True), mock.patch.object(plans, "roll_again") as roll:
            panel.roll()
            self.assertTrue(self.pump(5, lambda: roll.called))

    def test_a_playlist_becomes_a_plan(self) -> None:
        from steam_idle.qt_ui import playlists_dialog as pd
        self.s.playlists = []
        dialog = pd.PlaylistsDialog(self.win)
        self.assertEqual((dialog.which.count(), dialog.shown, dialog.start_btn.isEnabled()), (0, "", False))   # paid, free … are blocks now
        self.assertTrue(dialog.both.isHidden())
        ident = self.make(480, 620)
        self.assertIn("new:list:" + ident, self.choices())
        dialog._show_new(ident)
        self.assertEqual(dialog.which.count(), 1)
        self.assertNotIn("▶", dialog.which.itemText(0))
        dialog._start()
        self.wait_for({480, 620})
        self.assertEqual(self.blocks(), [("b1", "list:" + ident, "list")])
        self.assertIn("▶", dialog.which.itemText(0))
        self.assertNotIn("new:list:" + ident, self.choices())
        with mock.patch.object(pd, "ask", return_value=True) as ask:
            dialog._delete()
        self.assertIn("stop", ask.call_args.args[1].lower())
        self.wait_for(set())
        self.assertEqual((self.s.playlists, self.blocks()), ([], [("b1", "list:" + ident, "list")]))       # never the whole library instead
        self.win.live.start_mode("playtime")
        self.pump(1, lambda: False)
        self.assertEqual(self.running(), set())
        dialog.done(0)

    def test_another_device_changes_the_plan(self) -> None:
        self.pick("new:mix")
        panel = self.over.panel
        panel.save()
        self.s.plans = [plans.clean_plan({**p, "name": "Night"}, p["id"]) if p["id"] == "plan1" else p for p in self.s.plans]
        self.over.sync_playlists()
        self.assertEqual(self.over.what.currentText(), "Night")
        self.assertEqual(panel.rows()["plan.plan1.name"].control.text(), "Night")


if __name__ == "__main__":
    unittest.main()
