"""v3.2.8: what went wrong where the versions 3.1.8 to 3.2.7 meet. Steam is never asked."""
import importlib.util
import os
import sys
import tempfile
import threading
import unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests"), str(ROOT)]

from steam_idle import (config as cfg, friend_achievements as fa, friend_hours as fh, game_news as gn, hidden_games as hg, i18n,  # noqa: E402
                        remote_settings as rs)
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.pc_power import SALE, SHUTDOWN, TEST  # noqa: E402

from tests import (test_engine_accounts as accounts, test_friend_achievements as friends, test_game_news_desk as news, test_hidden_games as hidden,  # noqa: E402
                   test_pc_power as power, test_perfect_games as perfect, test_remote_settings as line, test_sale_pace as sale)

i18n_sale_pace = i18n.area("sale_pace")

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ANNA, ME = friends.ANNA, friends.ME


class Sale(sale.SaleTest):
    def test_the_time_left_stands_still_while_it_is_held(self):
        desk, _client, _s = self.ready(market_sell_pause=10.0)
        left, steps = [], []

        def sleep(_seconds):
            steps.append(1)
            desk.hold(3 < len(steps) < 60)
            left.append(desk.sale_state()["left"])
        desk._sleep = sleep
        self.sell(desk)
        self.assertGreater(len(left), 60)
        self.assertGreaterEqual(min(left[:55]), 10, "the pause before the third piece is still to come")
        self.assertEqual(left, sorted(left, reverse=True))


class Friends(friends.DeskTests):
    def test_without_playtime_every_game_is_asked_again(self):
        self.people.shelves[ANNA] = {10: fh.Played(0), 20: fh.Played(0)}
        self.read()
        self.assertEqual(self.desk.hours.book.shelf(ANNA).state, fh.NO_HOURS)
        self.now += 73 * 3600
        self.steam.have[ANNA] = {10: 9, 20: 1}
        self.assertEqual(self.read()[1], (ANNA, [10, 20]))
        self.assertEqual(self.desk.book.sheet(ANNA).count(10), 9)

    def test_an_empty_answer_is_not_no_achievements(self):
        self.read()
        real = self.steam.counts
        self.steam.counts = lambda sid, ids: {} if sid == ANNA else real(sid, ids)
        self.read(True)
        self.assertEqual((self.desk.book.sheet(ANNA).state, self.desk.book.sheet(ANNA).count(10)), (fa.ERROR, 7))

    def test_a_reading_in_between_does_not_break_the_open_page(self):
        real = self.steam.unlocked

        def unlocked(sid, appid):
            self.desk._kept = {}        # what a reading that starts just now does
            return real(sid, appid)
        self.steam.unlocked = unlocked
        self.steam.single = {(ANNA, 10): {"A": 1}}
        got = self.desk.look(10, ANNA, "english")
        self.assertEqual((got.error, got.theirs), ("", {"A": 1}))


class News(news.DeskTests):
    def test_messages_do_not_name_hidden_games(self):
        self.desk.tick(0.0)
        self.round()
        self.settings.hidden_games, self.settings.hide_places, self.settings.gn_notify = [1], ["tools", "phone"], "all"
        self.steam[1].insert(0, news.raw("8", "Secret", self.now))
        self.steam[2].insert(0, news.raw("9", "Update 2", self.now))
        self.round(48)
        self.round(400)         # what is never played is asked less often
        self.assertEqual(sorted(kind for kind, *_ in self.told), ["out", "pc", "phone"])
        self.assertNotIn("Alpha", str(self.told))
        self.assertIn("Beta", str(self.told))

    def test_hidden_games_stay_out_before_the_library_is_there(self):
        self.desk.tick(0.0)
        self.round()
        self.settings.hidden_games, self.games = [1], []
        self.assertEqual([i["id"] for i in self.desk.answer()["items"]], ["2"])

    def test_an_old_post_can_be_unread_among_thousands(self):
        self.desk.tick(0.0)
        self.round()
        book, marks = self.desk._here()
        one = book.shelves[1].posts[0]
        many = tuple(replace(one, gid=str(n), date=int(news.NOW - 30 * news.DAY) - n) for n in range(100, 300 + gn.READ_MAX))
        book.shelves[1] = replace(book.shelves[1], posts=many)
        self.desk.read_all()
        self.assertEqual(self.desk.unread(), 0)
        old = book.shelves[1].posts[-1]
        self.desk.set_read([old], False)
        self.assertEqual((marks.is_read(old), sum(not marks.is_read(p) for p in book.shelves[1].posts)), (False, 1))
        again = gn.Marks(cfg.DATA_DIR / gn.STATE_FILE)
        self.assertFalse(again.is_read(old))
        self.desk.set_read([old], True)
        self.assertTrue(marks.is_read(old))


class Perfect(perfect.DeskTest):
    def test_messages_and_numbers_leave_hidden_games_out(self):
        self.look()
        self.settings.hidden_games, self.settings.hide_places = [1], ["tools"]
        self.steam = {1: (10, 14), 2: (5, 9)}
        self.assertEqual(self.look(), ["log", "phone", "out"])
        self.assertEqual([self.desk.open_for(p) for p in (hg.TOOLS, hg.PHONE)], [1, 2])

    def test_an_answer_for_the_account_before_is_dropped(self):
        self.look()
        self.steam, self.now = {1: (10, 14), 2: (5, 9)}, self.now + 13 * 3600
        real, self.said = self.desk._ask, []

        def ask(s, ids):
            self.desk.other_account()
            return real(s, ids)
        self.desk._ask = ask
        self.run_thread(self.desk.start)
        self.assertEqual((self.freed, [k for k, *_ in self.said if k != "log"]), ([], []))


class Hidden(hidden.EngineTest):
    def test_all_games_also_when_they_do_not_count(self):
        e = self.engine
        e.settings.hidden_games, e.settings.hide_sums = [10], False
        self.assertEqual(self.ids(flt=hg.EVERY), [10, 20, 30])
        self.assertIn(10, {r.appid for r in e._views(True)[0].rows})
        self.assertNotIn(10, {r.appid for r in e._views()[0].rows})

    def test_the_cards_hear_of_it_too(self):
        e = self.engine
        e._extras_options = mock.Mock()
        self.do("game_hide", appid=10)
        e._extras_options.assert_not_called()
        e.settings.hide_alone = True
        self.do("game_hide", appid=20)
        e._extras_options.assert_called_once_with({"hide_alone"})


class Refused(line.LineTest):
    def test_an_action_during_a_change_of_account(self):
        def action(_name, _body):
            raise rs.Refused(409, "busy", "Changing the account")
        self.p.bridge.remote_action = action
        status, got = line.Phone(self.p, "Steer").ask("POST", "action", {"action": "sale_pace", "seconds": 9})
        self.assertEqual((status, got["ok"], got["code"]), (409, False, "busy"))


class Switch(accounts.Base):
    def test_a_sale_ends_before_the_account_changes(self):
        e = self.make()
        busy, stopped = [True], []
        e.stop_tools = {"inventory": (lambda: stopped.append(1), lambda: busy[0]), "dice": (lambda: stopped.append("no"), lambda: True)}
        e.perfect.other_account = mock.Mock()
        e.paid.other_account = mock.Mock()
        e.wishes.other_account = mock.Mock()
        e.save_guard.other_account = mock.Mock()
        e.level.other_account = mock.Mock()
        e.steam_check.other_account = mock.Mock()
        e.shot_guard.other_account = mock.Mock()
        e.room.other_account = mock.Mock()
        e.diary.other_account = mock.Mock()
        e.trophies.other_account = mock.Mock()
        e.pile.other_account = mock.Mock()
        e.downloads.other_account = mock.Mock()
        e.gone.other_account = mock.Mock()
        e.addons.other_account = mock.Mock()
        e.launch.other_account = mock.Mock()
        e.players.other_account = mock.Mock()
        e.cloud.other_account = mock.Mock()
        e.mods.other_account = mock.Mock()
        e.jotter.other_account = mock.Mock()
        e.shops.other_account = mock.Mock()
        e.switch_account(accounts.B, lists_only=True)
        for _ in range(5):
            e.step()
        self.assertEqual((e.settings.steam_id, set(stopped)), (accounts.A, {1}))
        busy[0] = False
        e.until_free()
        self.assertEqual(e.settings.steam_id, accounts.B)
        e.perfect.other_account.assert_called()

    def test_also_when_another_app_changes_it(self):
        self.store.set_active(accounts.A)
        e = self.make()
        busy, halt = [True], threading.Event()
        e.stop_tools = {"inventory": (halt.set, lambda: busy[0])}
        self.store.swap(accounts.A, accounts.B)
        e._check_account(100.0)
        self.assertTrue(halt.is_set())
        self.assertEqual(e.settings.steam_id, accounts.A)
        busy[0] = False
        e._check_account(111.0)
        self.assertEqual(e.settings.steam_id, accounts.B)


class Power(power.Base):
    def setUp(self) -> None:
        super().setUp()
        self.s.after_action = SHUTDOWN

    def test_a_sale_is_never_cut_off_and_the_end_is_not_forgotten(self):
        self.finish()
        self.work = {SALE: TEST}
        self.run_for(400)
        self.assertEqual((self.power.did, self.power.held[0]), ([], True))
        self.work = {}
        self.run_for(400)
        self.assertEqual(self.power.did, [SHUTDOWN])

    def test_a_sale_alone_switches_nothing_off(self):
        self.work = {SALE: TEST}
        self.run_for(5)
        self.work = {}
        self.run_for(400)
        self.assertEqual(self.power.did, [])


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class Window(unittest.TestCase):
    def test_a_sale_counts_as_work(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.market_desk import MarketDesk
        from steam_idle.qt_ui import window as qw
        app = QApplication.instance() or QApplication([])
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        with mock.patch.object(qw.MainWindow, "_begin", lambda _self: None):
            win = qw.MainWindow(cfg.Settings(language="en"), Translator("en"))
        self.addCleanup(win.deleteLater)
        live = win.live
        self.assertEqual((live.busy(), live.tied_up(), live.engine._power_work()), (False, False, {}))
        desk = SimpleNamespace(busy="load", PACED=MarketDesk.PACED)
        with mock.patch.object(live.engine, "sale_desk", lambda: desk):
            self.assertFalse(live.busy())
            desk.busy = "sell"
            self.assertEqual((live.busy(), live.tied_up(), live.engine._power_work()), (True, True, {SALE: TEST}))
            self.assertEqual(live.quit_question(), i18n_sale_pace.rows["sp_quit"][0])
            with mock.patch.object(live, "playing", lambda: True):
                self.assertEqual(live.quit_question(), live.engine.t("confirm_quit"))
        app.processEvents()


# the classes above borrow the set-up of these; their own tests already run in their files
for _cls in (Sale, Friends, News, Perfect, Hidden, Refused, Power):
    for _name in dir(_cls):
        if _name.startswith("test_") and _name not in vars(_cls):
            setattr(_cls, _name, None)


if __name__ == "__main__":
    unittest.main()
