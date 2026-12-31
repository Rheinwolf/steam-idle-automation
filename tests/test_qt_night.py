"""The game night (v3.6.7) in the window and in the settings, without asking Steam."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, friend_hours as fh, game_night as gn

from tests.test_friend_hours import ANNA, BEN, CARL, ME, Fake, played
from tests.test_game_night import APPS, OFFERS

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class NightWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import night_dialog, window
        self.nd, self.steam = night_dialog, Fake()
        self.steam.shelves[ME] = played(a10=5, a20=1, a40=2)
        self.steam.shelves[ANNA] = played(a10=1, a60=1)
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(night_dialog, "show", lambda _d: None),
                  mock.patch.object(night_dialog, "CHOSEN_MS", 5),
                  mock.patch.object(fh.Client, "_get", side_effect=AssertionError("asked Steam"))):
            p.start()
            self.addCleanup(p.stop)
        settings = cfg.Settings(language="en", steam_id=ME, api_key="key", fc_pause=0, pic_store_lists=False, pic_library=False)
        self.win = window.MainWindow(settings, Translator("en"))
        self.addCleanup(self.win.deleteLater)
        hours = self.win.live.engine.friends.desk = fh.Desk(cfg.CACHE_DIR / fh.DOC_FILE, ME, lambda: self.win.settings, client=self.steam)
        self.desk = self.win.live.engine.night.get()
        self.desk._load = lambda ids, *_a, **_kw: {a: APPS[a] for a in ids if a in APPS}
        self.desk._ask = lambda ids, *_a: {a: OFFERS[a] for a in ids if a in OFFERS}
        self.addCleanup(hours.stop)
        self.addCleanup(self.desk.stop)

    def open(self):
        dialog = self.nd.open_night(self.win)
        self.addCleanup(dialog.deleteLater)
        self.wait()
        return dialog

    def wait(self) -> None:
        calm = 0
        end = time.monotonic() + 8
        while time.monotonic() < end and calm < 60:
            self.app.processEvents()
            time.sleep(0.01)
            calm = 0 if self.desk.running else calm + 1

    def tick(self, d, name: str) -> None:
        from PySide6.QtCore import Qt
        item = next(d.people.item(i) for i in range(d.people.count()) if d.people.item(i).text().startswith(name))
        item.setCheckState(Qt.CheckState.Unchecked if item.checkState() == Qt.CheckState.Checked else Qt.CheckState.Checked)
        self.wait()

    def games(self, d) -> dict[int, str]:
        return {r.appid: d.state_text(r) for r in d.table.model.rows()}

    def test_the_first_look_shows_the_friends_and_asks_to_tick(self) -> None:
        d = self.open()
        self.assertEqual([d.people.item(i).text().split(" (")[0] for i in range(d.people.count())], ["Anna", "Ben", "Carl"])
        self.assertEqual((d.sums.text(), self.steam.asked), ("Tick at least one friend.", ["list", ME]))
        self.assertFalse(d.draw_btn.isEnabled())

    def test_ticking_reads_and_shows_who_lacks_what(self) -> None:
        d = self.open()
        self.tick(d, "Anna")
        self.assertEqual(self.win.settings.ng_people, [ANNA])
        self.assertEqual(self.games(d), {10: "Everyone has it", 20: "One copy is enough", 40: "Missing: Anna", 60: "Missing: me"})
        self.assertIn("Everyone has it: 1.", d.sums.text())
        prices = {r.appid: d.price_text(r) for r in d.rows}
        self.assertTrue(prices[60].startswith("40") and "50" in prices[60], prices)
        self.assertEqual(prices[10], "")
        d.set_option("ng_show", gn.BUY)
        self.assertEqual(set(self.games(d)), {40, 60})
        d.search.setText("six")
        self.assertEqual(set(self.games(d)), {60})
        self.tick(d, "Anna")
        self.assertEqual((self.win.settings.ng_people, self.games(d)), ([], {}))

    def test_private_friends_are_named(self) -> None:
        self.win.settings.ng_people = [ANNA, BEN, CARL]
        d = self.open()
        self.assertIn("Ben", d.unknown.text())
        self.assertIn(10, self.games(d))
        self.assertFalse(d.unknown.isHidden())

    def test_groups(self) -> None:
        self.win.settings.ng_people = [ANNA]
        d = self.open()
        self.assertFalse(d.forget_btn.isEnabled())
        self.win.settings.ng_groups = gn.with_group([], "Sofa", [BEN])
        d.fill()
        d.groups.setCurrentIndex(1)
        d._group_picked(1)
        self.wait()
        self.assertEqual((self.win.settings.ng_people, d.current_group()), ([BEN], "Sofa"))
        d.forget_group()
        self.assertEqual((self.win.settings.ng_groups, d.groups.count()), ([], 1))

    def test_former_friends_take_nobodys_place(self) -> None:
        """v3.7.0: they counted for the limit without being seen, and their groups could not be ticked any more."""
        gone = [str(int(ME) + 1000 + i) for i in range(gn.MOST_PEOPLE)]
        self.win.settings.ng_groups = [{"name": "Gang", "ids": [ANNA, gone[0]]}]
        self.win.settings.ng_people = [*gone]
        d = self.open()
        with mock.patch.object(self.nd, "tell") as tell:
            self.tick(d, "Anna")
            self.tick(d, "Ben")
            tell.assert_not_called()
        self.assertEqual(set(self.win.settings.ng_people) - set(gone), {ANNA, BEN})
        self.tick(d, "Ben")
        self.assertEqual(d.current_group(), "Gang")

    def test_draw_copy_and_skip(self) -> None:
        self.win.settings.ng_people = [ANNA]
        self.win.settings.ng_show = "all"
        d = self.open()
        d.draw()
        self.assertEqual(d.drawn.text(), "Tonight: Ten. Everyone has it")
        with mock.patch.object(self.nd, "tell"):
            d.copy()
        self.assertEqual(self.app.clipboard().text().splitlines(), ["Game night with Anna:", "• Ten"])
        d.skip(10)
        self.assertEqual((self.win.settings.ng_skip, self.games(d)), ("10", {}))

    def test_without_a_key_nothing_is_asked(self) -> None:
        self.win.settings.api_key = ""
        with mock.patch.object(self.nd, "tell"):
            d = self.nd.open_night(self.win)
        self.wait()
        self.assertEqual(self.steam.asked, [])
        if d is not None:
            d.deleteLater()

    def test_the_settings_offer_every_choice(self) -> None:
        from steam_idle.qt_ui import settings_fields as sf
        keys = {g.key: {f.key for s in g.sections for f in s.items if hasattr(f, "key")} for g in sf.GROUPS}
        self.assertEqual(set(gn.DEFAULTS) - {"ng_people", "ng_groups", "ng_hours"}, {k for k in keys["friends"] if k.startswith("ng_")})
        self.assertIn("ng_hours", keys["cache"])
        self.assertTrue(any("remote_night" in k for k in keys.values()))
        self.win.open_settings("friends")
        self.app.processEvents()


if __name__ == "__main__":
    unittest.main()
