"""The comparison of achievements in the window and in the settings (v3.2.6), without asking Steam."""
from __future__ import annotations

import time
import unittest
from unittest import mock

from steam_idle import config as cfg, friend_achievements as fa, friend_hours as fh

from tests import test_qt_friends as base
from tests.test_friend_achievements import FakeStats
from tests.test_friend_hours import ANNA, BEN, CARL, ME, played


@unittest.skipUnless(base.HAVE_QT and base.HAVE_SCREEN, "needs PySide6 and a screen")
class FriendAchievementsWindowTests(unittest.TestCase):
    setUpClass = base.FriendsWindowTests.__dict__["setUpClass"]

    def setUp(self) -> None:
        base.FriendsWindowTests.setUp(self)
        from steam_idle.qt_ui import friend_ach_dialog
        self.ad, self.stats, self.shown = friend_ach_dialog, FakeStats(), []
        self.steam.shelves[ANNA] = played(a10=20, a20=3)
        self.stats.have[ME] = {10: 3, 20: 2}
        self.stats.single = {(ME, 10): {"A": 5}, (ANNA, 10): {"A": 1, "B": 86400}}
        p = mock.patch.object(friend_ach_dialog, "show", self.shown.append)
        p.start()
        self.addCleanup(p.stop)
        self.win.settings.fa_pause = 0
        self.ach = self.win.live.engine.friend_ach.desk = fa.Desk(cfg.CACHE_DIR / fa.DOC_FILE, self.desk, lambda: self.win.settings,
                                                                  client=self.stats)
        self.addCleanup(self.ach.stop)

    def open(self):
        dialog = self.ad.open_friend_achievements(self.win)
        self.addCleanup(dialog.deleteLater)
        self.wait()
        return dialog

    def wait(self, until=None) -> None:
        end = time.monotonic() + 5
        while time.monotonic() < end and (self.ach.running or until and not until()):
            self.app.processEvents()
            time.sleep(0.005)
        end = time.monotonic() + 0.4
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)

    def game(self, page, row):
        page.open_game(row)
        dialog = self.shown[-1]
        self.addCleanup(dialog.deleteLater)
        self.wait(lambda: dialog.answer is not None)
        return dialog

    def test_opens_reads_and_ranks(self):
        d = self.open()
        self.assertEqual([(r.name, r.place, r.unlocked) for r in d.people.model.rows()],
                         [("Anna", 1, 8), ("You", 2, 5), ("Ben", 0, 0), ("Carl", 0, 0)])
        self.assertIn("Anna (+3)", d.line.text())
        self.assertFalse(d.stop_btn.isEnabled())
        asked = len(self.stats.asked)
        d.on_close()
        self.open()
        self.assertEqual(len(self.stats.asked), asked, "still fresh")

    def test_opening_may_leave_steam_alone(self):
        self.win.settings.fa_open = False
        d = self.open()
        self.assertEqual((self.steam.asked, self.stats.asked, d.people.model.rows()[:1]), ([], [], []))
        self.assertEqual(d.status.text(), self.win.t("fc_never"))

    def test_one_friend_and_game_by_game(self):
        d = self.open()
        d.people.activated.emit(d.people.model.rows()[0])
        self.assertEqual((d.view, d.friend), (fh.TOGETHER, ANNA))
        self.assertEqual([(g.appid, g.ahead) for g in d.shared.model.rows()], [(10, 4), (20, -1)])
        self.assertEqual(d.shared.model.columns[2].title, "Anna")
        d.which.setCurrentIndex(fa.SHOWS.index(fa.MINE))
        self.assertEqual((self.win.settings.fa_show, [g.appid for g in d.shared.model.rows()]), ("mine", [20]))
        d.who.setCurrentIndex(d.who.findData(CARL))
        self.assertEqual(d.shared.model.rows(), [])
        self.assertIn("Carl", d.line.text())
        d.set_view(fh.GAMES)
        self.assertEqual([(g.appid, g.place, g.best) for g in d.games.model.rows()], [(10, 2, "Anna"), (20, 1, "Anna")])
        self.assertFalse(d.which.isVisibleTo(d) or d.by.isVisibleTo(d))
        self.assertTrue(d.started.isVisibleTo(d))

    def test_hidden_games_have_no_line(self):
        self.win.settings.hidden_games = [10]            # v3.2.2; the ranking still counts them
        d = self.open()
        self.assertEqual(d.people.model.rows()[0].unlocked, 8)
        d.people.activated.emit(d.people.model.rows()[0])
        self.assertEqual([g.appid for g in d.shared.model.rows()], [20])
        d.set_view(fh.GAMES)
        self.assertEqual([g.appid for g in d.games.model.rows()], [20])

    def test_measure_is_kept(self):
        d = self.open()
        d.by.setCurrentIndex(fa.MEASURES.index(fa.AVERAGE))
        self.assertEqual(self.win.settings.fa_by, "average")
        self.assertIn(" %)", d.line.text())
        self.assertEqual(self.win.settings.fc_by, "total", "the hours keep their own")

    def test_one_game_in_full(self):
        d = self.open()
        d.set_view(fh.GAMES)
        g = self.game(d, d.games.model.rows()[0])
        self.assertEqual(g.friend, ANNA)
        self.assertEqual([(r.what.title, r.group) for r in g.table.model.rows()], [("Second", fa.THEIRS), ("First", fa.BOTH)])
        self.assertEqual(g.line.text(), self.win.t("fa_line_game", a=1, b=2, total=2, name="Anna", both=1))
        g.has.setCurrentIndex(fa.PICKS.index(fa.BOTH))
        self.assertEqual([r.what.title for r in g.table.model.rows()], ["First"])

    def test_text_of_hidden_achievements_only_on_wish(self):
        d = self.open()
        self.stats.achievements = lambda *_a: [fa.Achievement("B", "Second", "The butler did it", True), fa.Achievement("A", "First", "x", True)]
        d.set_view(fh.GAMES)
        g = self.game(d, d.games.model.rows()[0])
        texts = [g._text(r) for r in g.table.model.rows()]
        self.assertEqual(texts, [self.win.t("achv_hidden"), "x"])
        self.win.settings.fa_secret = True
        self.assertEqual(g._text(g.table.model.rows()[0]), "The butler did it")

    def test_a_game_steam_does_not_tell(self):
        from steam_idle.market import MarketError
        d = self.open()
        d.set_view(fh.GAMES)
        self.stats.fail = {ME: MarketError("limit")}
        g = self.game(d, d.games.model.rows()[0])
        self.assertEqual((g.line.text(), g.table.model.rows()), (self.win.t("mk_err_limit"), []))

    def test_another_account_gets_its_own_desk(self):
        self.open()
        self.win.settings.steam_id = BEN
        self.assertEqual(self.ad.desk_of(self.win).me, BEN)
        self.win.settings.steam_id = ""
        self.assertIsNone(self.ad.desk_of(self.win))

    def test_settings_page_and_button(self):
        from steam_idle.qt_ui import settings_fields as sf
        keys = {g.key: {f.key for s in g.sections for f in s.items if hasattr(f, "key")} for g in sf.GROUPS}
        self.assertEqual(set(fa.DEFAULTS) - {"fa_hours"}, {k for k in keys["friends"] if k.startswith("fa_")})
        self.assertIn("fa_hours", keys["cache"])
        self.win.open_settings("friends")
        self.app.processEvents()


if __name__ == "__main__":
    unittest.main()
