"""The watch list of the market and its price alarm (v4.9.9): rules, file, worker, quiet hours, messages, the pages. No network."""
import re
import tempfile
import time
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

from steam_idle import (config as cfg, engine_market_watch as emw, folder_merge, folder_move, market as mk, market_history as mh,
                        market_watch as mw, outlets, phone_push)
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests import test_bundles_tab as windows

KEY, CARD = mk.market_key(730, "Glove Case"), mk.market_key(753, "440-Scout")
NOON = time.mktime((2026, 12, 25, 12, 0, 0, 0, 0, -1))


def price(cents, sold=50, median=None):
    return mk.Price(lowest=cents, median=cents if median is None else median, volume=sold)


class Steam:
    """Only answers questions. Whoever tries to buy or sell gets an AttributeError."""
    __slots__ = ("asked", "prices", "fail")

    def __init__(self):
        self.asked, self.prices, self.fail = [], {}, []

    def price(self, key, currency):
        self.asked.append((key, currency))
        if self.fail and (code := self.fail.pop(0)):
            raise mk.MarketError(code)
        return self.prices.get(key, price(500))


class Rules(unittest.TestCase):
    def setUp(self):
        self.opts = mw.options_from(Settings())
        self.e = mw.Entry(KEY, "Glove Case", days=0)

    def feed(self, entry, *cents, step=3600.0, **more):
        """The kinds that rang, look by look."""
        opts, rang, now = {**self.opts, **more}, [], NOON
        for c in cents:
            entry, alarms = mw.judge(entry, c if isinstance(c, mk.Price) else price(c), opts, now)
            rang.append([a.kind for a in alarms])
            now += step
        self.entry = entry
        return rang

    def test_wish_price_rings_once_and_again_after_it_went_back(self):
        e = replace(self.e, below=400)
        self.assertEqual(self.feed(e, 500, 400, 399, 405, 398, 420, 400), [[], ["below"], [], [], [], [], ["below"]])
        e = replace(self.e, above=600)
        self.assertEqual(self.feed(e, 500, 600, 601, 590, 610, 580, 600), [[], ["above"], [], [], [], [], ["above"]])

    def test_further_steps_and_reminders(self):
        e = replace(self.e, below=400)
        self.assertEqual(self.feed(e, 400, 370, 360, 330, 324), [["below"], [], ["below"], [], ["below"]])
        self.assertEqual(self.feed(e, 400, 200, mw_more=0), [["below"], []])
        self.assertEqual(self.feed(e, 400, 400, 400, mw_repeat_hours=2), [["below"], [], ["below"]])

    def test_change_in_percent(self):
        self.assertEqual(self.feed(replace(self.e, drop=10), 500, 451, 450), [[], [], ["drop"]])
        self.assertEqual(self.feed(replace(self.e, rise=10), 500, 549, 550), [[], [], ["rise"]])
        # within a day: what was dear long ago does not count any more
        e = replace(self.e, drop=10, days=1)
        self.assertEqual(self.feed(e, 1000, 940, 890, step=20 * 3600.0), [[], [], []])
        self.assertEqual(self.feed(e, 1000, 940, 890, step=3600.0), [[], [], ["drop"]])

    def test_small_prices_are_not_rounded_into_an_alarm(self):
        self.assertEqual(self.feed(replace(self.e, drop=10), 5, 5, 4), [[], [], ["drop"]])

    def test_wish_price_says_more_than_the_change(self):
        self.assertEqual(self.feed(replace(self.e, drop=10, below=450), 500, 440), [[], ["below"]])

    def test_confirm_sold_source_once(self):
        e = replace(self.e, below=400)
        self.assertEqual(self.feed(e, 400, 500, 400, 400, mw_confirm=2), [[], [], [], ["below"]])
        self.assertEqual(self.feed(e, price(300, 3), price(300, 10), mw_min_sold=10), [[], ["below"]])
        self.assertEqual(self.feed(e, price(300, median=500), price(500, median=300), mw_source="median"), [[], ["below"]])
        self.assertEqual(self.feed(e, mk.Price(lowest=None, median=300, volume=1)), [[]])
        self.feed(replace(e, once=True), 400)
        self.assertFalse(self.entry.on)
        self.assertFalse(self.entry.armed)

    def test_points_stay_few(self):
        points = ()
        for hour in range(24 * 200):
            points = mw.add_point(points, 100 + hour % 7, NOON + hour * 3600)
        self.assertLess(len(points), 24 * 3 + mw.KEEP_DAYS + 5)
        self.assertEqual(list(points), sorted(points))

    def test_links_and_names(self):
        for text in ("https://steamcommunity.com/market/listings/730/Glove%20Case?l=german", "steamcommunity.com/market/listings/730/Glove Case"[:55]):
            self.assertEqual(mw.key_from_link(text).split(" ")[0], KEY.split(" ")[0])
        self.assertEqual(mw.key_from_link("https://steamcommunity.com/market/listings/730/Glove%20Case#x"), KEY)
        for text in ("", None, "https://example.com/market/listings/730/x", "https://steamcommunity.com/market/search?q=x"):
            self.assertEqual(mw.key_from_link(text), "")
        self.assertEqual((mw.plain_name(CARD), mw.game_of(CARD), mw.game_of(KEY)), ("Scout", 440, 730))

    def test_options_and_broken_entries(self):
        s = Settings()
        for key in mw.LIMITS:
            setattr(s, key, "nonsense")
        for key in mw.CHOICES:
            setattr(s, key, "nonsense")
        self.assertEqual(mw.options_from(s), mw.options_from(Settings()))
        self.assertEqual({k: getattr(Settings(), k) for k in (*mw.LIMITS, *mw.SWITCHES, *mw.CHOICES)}, mw.options_from(Settings()))
        for raw in (None, 3, [], {}, {"key": 5}, {"key": " "}):
            self.assertIsNone(mw.entry_from(raw))
        odd = mw.entry_from({"key": KEY, "below": -4, "days": 8, "currency": 9999, "points": [[1, 2], ["a", 1, 2], [5, 6, 7]],
                             "fired": {"below": [1], "x": [1, 2]}, "minutes": "x", "on": None})
        self.assertEqual((odd.below, odd.days, odd.currency, odd.points, odd.fired, odd.name), (0, 7, 3, ((5, 6, 7),), {}, "Glove Case"))
        self.assertIsNone(mw.alarm_from({"key": KEY}))

    def test_quiet_hours_over_midnight(self):
        o = {"mw_quiet": True, "mw_quiet_from": 22, "mw_quiet_to": 8}
        self.assertEqual([h for h in range(24) if mw.quiet_at(o, h)], [*range(8), 22, 23])
        self.assertFalse(mw.quiet_at({**o, "mw_quiet_to": 22}, 22))
        self.assertFalse(mw.quiet_at({**o, "mw_quiet": False}, 23))


class Worker(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir, self.now, self.waits, self.steam = Path(tmp.name), NOON, [], Steam()
        self.s, self.told, self.busy = Settings(), [], []
        self.w = self.watch()

    def watch(self):
        def pause(seconds):
            self.waits.append(seconds)
            self.now += seconds
        w = mw.Watch(lambda: self.dir, self.s, tell=self.told.append, busy=lambda: self.busy.pop(0) if self.busy else "",
                     client=self.steam, clock=lambda: self.now, pause=pause)
        self.addCleanup(w.close)
        return w

    def run_once(self, w=None):
        w = w or self.w
        w.tick()
        if w._thread is not None:
            w._thread.join(10)
            self.assertFalse(w.running)

    def later(self, minutes):
        self.now += minutes * 60

    def test_waits_after_the_start_then_keeps_its_interval(self):
        self.w.put([mw.Entry(KEY, below=400)])
        self.run_once()
        self.assertEqual(self.steam.asked, [])
        self.later(1)
        self.run_once()
        self.assertEqual(self.steam.asked, [(KEY, 3)])
        self.later(29)
        self.run_once()
        self.assertEqual(len(self.steam.asked), 1)
        self.later(1)
        self.run_once()
        self.assertEqual(len(self.steam.asked), 2)
        self.assertEqual((self.w.status.state, self.w.status.armed), (mw.IDLE, 1))
        self.assertEqual(self.w.status.until, self.now + 1800)

    def test_own_interval_pause_and_order(self):
        self.later(1)
        self.w.put([mw.Entry(KEY, below=1, minutes=600), mw.Entry(CARD, below=1), mw.Entry("730/off", below=1, on=False), mw.Entry("730/none")])
        self.run_once()
        self.assertEqual([k for k, _c in self.steam.asked], [KEY, CARD])
        self.assertEqual(self.waits, [8])
        self.later(31)
        self.run_once()
        self.assertEqual([k for k, _c in self.steam.asked[2:]], [CARD])

    def test_alarm_is_told_kept_and_survives_a_restart(self):
        self.later(1)
        self.w.put([mw.Entry(KEY, "Glove Case", below=600)])
        self.run_once()
        self.assertEqual([[a.kind for a in x] for x in self.told], [["below"]])
        again = self.watch()
        self.assertEqual([a.price for a in again.recent()], [500])
        self.assertEqual(again.entries(), self.w.entries())
        self.later(60)
        self.run_once(again)
        self.assertEqual(len(self.steam.asked), 2)
        self.assertEqual(len(self.told), 1)
        again.clear_log()
        self.assertEqual(self.watch().recent(), [])

    def test_quiet_hours_keep_or_drop(self):
        self.s.mw_quiet, self.s.mw_quiet_from, self.s.mw_quiet_to = True, 11, 14
        self.later(1)
        self.w.put([mw.Entry(KEY, below=600)])
        self.run_once()
        self.assertEqual((self.told, self.w.status.held), ([], 1))
        other = self.watch()            # a restart in the middle of it
        self.later(121)
        self.run_once(other)
        self.assertEqual(len(self.told), 1)
        self.assertEqual(other.status.held, 0)
        self.s.mw_quiet_do, self.s.mw_quiet_to = "drop", 23
        other.put([mw.Entry(CARD, below=600)])
        self.run_once(other)
        self.later(700)
        self.run_once(other)
        self.assertEqual(len(self.told), 1)
        self.assertEqual(len(other.recent()), 2)

    def test_too_many_requests_rests_longer_each_time(self):
        self.later(1)
        self.steam.fail = ["limit", "limit"]
        self.w.put([mw.Entry(KEY, below=1)])
        self.run_once()
        self.assertEqual(self.waits, [300, 600])
        self.assertEqual(len(self.steam.asked), 3)
        self.assertGreater(self.w._extra, 1.5)

    def test_no_line_waits_and_does_not_ask_the_rest(self):
        self.later(1)
        self.steam.fail = ["offline"]
        self.w.put([mw.Entry(KEY, below=1), mw.Entry(CARD, below=1)])
        self.run_once()
        self.assertEqual((len(self.steam.asked), self.w.status.state, self.w.status.waits), (1, mw.WAITING, mw.NO_NET))
        self.run_once()
        self.assertEqual(len(self.steam.asked), 1)
        self.later(6)
        self.run_once()
        self.assertEqual(len(self.steam.asked), 3)

    def test_others_go_first(self):
        self.later(1)
        self.busy = [mw.BUSY_INVENTORY, mw.BUSY_LINE]
        self.w.put([mw.Entry(KEY, below=1)])
        self.run_once()
        self.assertEqual((self.waits, len(self.steam.asked)), ([2.0, 2.0], 1))

    def test_off_by_hand_and_everything_stopped(self):
        self.later(1)
        self.s.mw_on = False
        self.w.put([mw.Entry(KEY, below=1)])
        self.run_once()
        self.assertEqual((self.steam.asked, self.w.status.state), ([], mw.OFF))
        self.w.look_now()
        self.w._thread.join(10)
        self.assertEqual(len(self.steam.asked), 1)
        self.s.mw_on = self.w.held = True
        self.later(60)
        self.run_once()
        self.assertEqual(len(self.steam.asked), 1)

    def test_edit_remove_count_from_now_and_full(self):
        self.later(1)
        self.assertEqual(self.w.put([self.w.fresh(KEY)]), 1)
        self.run_once()
        self.w.edit(KEY, below=300)
        e = self.w.get(KEY)
        self.assertEqual((e.below, e.price, e.drop, e.days), (300, 500, 10, 7))
        self.steam.prices[KEY] = price(700)
        self.later(31)
        self.run_once()
        self.w.count_from_now([KEY])
        self.assertEqual((self.w.get(KEY).base, emw.change_of(self.w.get(KEY), self.now)), (700, 0))
        self.w.edit(KEY, currency=1)
        self.assertEqual((self.w.get(KEY).price, self.w.get(KEY).points), (0, ()))
        self.w.remove([KEY])
        self.assertEqual((self.w.entries(), self.watch().entries()), ([], []))
        with mock.patch.object(mw, "MOST", 2):
            self.assertEqual(self.w.put(mw.Entry(f"730/{n}") for n in range(5)), 2)

    def test_log_stays_short(self):
        self.s.mw_log_most, self.s.mw_more = 3, 0
        self.later(1)
        self.w.put(mw.Entry(f"730/{n}", below=600) for n in range(6))
        self.run_once()
        self.assertEqual([a.key for a in self.w.recent()], ["730/5", "730/4", "730/3"])


class Words(unittest.TestCase):
    def test_every_state_and_message_in_every_language(self):
        alarms = [mw.Alarm(KEY, "Glove Case", k, 400, 500, 3, NOON) for k in mw.KINDS]
        entry = mw.Entry(KEY, "Glove Case", below=400, above=900, drop=10, rise=20, price=500, base=400, days=0)
        states = [dict(state=s) for s in (mw.OFF, mw.EMPTY, mw.IDLE, mw.RUNNING, mw.RESTING)]
        states += [dict(state=mw.WAITING, waits=w) for w in (mw.BUSY_INVENTORY, mw.BUSY_LINE, mw.NO_NET)]
        keys = [k for k in TEXTS["en"] if k.startswith("mw_")]
        for lang in TEXTS:
            t = Translator(lang)
            for key in keys:
                self.assertIn(key, TEXTS[lang])
            for a in alarms:
                text = emw.alarm_text(t, a)
                self.assertIn("Glove Case", text)
                self.assertNotRegex(text, r"[{}]")
            title, text = emw.message(t, alarms * 4, late=True)
            self.assertEqual(len(text.split("\n")), emw.LINES + 1)
            self.assertNotRegex(title + text, r"[{}]")
            seen = {emw.state_text(t, mw.Status(until=NOON, armed=3, held=2, name="X", total=3, **more)) for more in states}
            self.assertEqual(len(seen), len(states))
            self.assertNotRegex(" ".join(seen), r"[{}]|mw_|mh_|mc_")
            self.assertNotRegex(emw.rules_text(t, entry) + emw.pace_text(t, Settings(), 500), r"[{}]|mw_")
        self.assertEqual(emw.change_of(entry), 25)

    def test_nothing_here_can_trade(self):
        root = Path(mw.__file__).parent
        for name in ("market_watch.py", "engine_market_watch.py", "qt_ui/watch_view.py", "qt_ui/part_market_watch.py"):
            code = (root / name).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\.(sell|buy|cancel|confirm|order)\w*\(|sellitem|createbuyorder|buylisting", code), name)

    def test_file_is_known_everywhere(self):
        self.assertIn(mw.FILE_NAME, cfg.DATA_FILES)
        self.assertIn("market_watch", folder_move._DATA_JSON)
        a = {"items": [{"key": "1", "below": 5}, {"key": "2"}], "alarms": [{"time": 5}], "held": []}
        b = {"items": [{"key": "1", "below": 9}, {"key": "3"}], "alarms": [{"time": 2}, {"time": 5}], "held": [{"time": 1}]}
        out = folder_merge.JSON_RULES[mw.FILE_NAME](a, b, True)
        self.assertEqual({e["key"]: e.get("below") for e in out["items"]}, {"1": 9, "2": None, "3": None})
        self.assertEqual([x["time"] for x in out["alarms"]], [2, 5])
        self.assertEqual(len(out["held"]), 1)
        self.assertIn("price", phone_push.TAGS)
        self.assertIn("price", outlets.DEFAULT_KINDS)


class QtTest(windows.QtWindow):
    test_packs = test_marks_and_cart = None

    def setUp(self):
        super().setUp()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        mock.patch.object(cfg, "DATA_DIR", Path(folder.name)).start()
        self.engine = self.win.live.engine
        self.watch, self.steam = self.engine.market_watch, Steam()
        self.watch.client, self.watch._pause = self.steam, lambda _seconds: None
        self.addCleanup(self.watch.close)
        mock.patch.object(cfg, "save_settings", lambda *_a: None).start()
        mock.patch.object(self.engine, "post", lambda fn: fn()).start()
        self.watch._path, self.watch._entries = None, {}
        self.watch.alarms.clear()
        self.page = self.win.inventory
        self.page.set_view("watch")
        self.view = self.page.watch

    def dialog(self, **values):
        """The page of one alarm is answered with "save"."""
        def run(box):
            for key, value in values.items():
                box.boxes[key].setValue(value)
            return True
        mock.patch("steam_idle.qt_ui.watch_view.AlarmDialog.exec", run).start()

    def test_add_edit_and_remove(self):
        self.dialog(below=4.5)
        self.view.add([(KEY, "Glove Case", "CS2")])
        e = self.watch.get(KEY)
        self.assertEqual((e.below, e.drop, e.days, e.game), (450, 10, 7, "CS2"))
        self.until(lambda: not self.watch.running and self.steam.asked)
        self.view.refresh()
        self.assertEqual(len(self.view.list.model.rows()), 1)
        self.assertTrue(self.view.past.isHidden())
        self.dialog(below=6.0)
        self.view.edit([self.watch.get(KEY)])
        self.view.look_now([KEY])
        self.until(lambda: self.watch.recent())
        self.view.refresh()
        self.assertFalse(self.view.past.isHidden())
        self.assertEqual(self.view._state_of(self.watch.get(KEY)), "rang")
        self.assertGreaterEqual(len(self.view.row_menu(self.watch.get(KEY)).actions()), 8)
        mock.patch("steam_idle.qt_ui.watch_view.ask", lambda *_a: True).start()
        self.view.remove([self.watch.get(KEY)])
        self.assertEqual(self.watch.entries(), [])

    def test_several_start_with_the_same_rules(self):
        mock.patch("steam_idle.qt_ui.watch_view.AlarmDialog.exec", lambda _b: self.fail("no page for several")).start()
        self.view.add([(KEY, "", ""), (CARD, "", ""), ("", "x", "")])
        self.assertEqual({e.key: e.drop for e in self.watch.entries()}, {KEY: 10, CARD: 10})
        self.until(lambda: not self.watch.running)
        self.watch.edit(KEY, below=123)
        self.dialog(drop=25)
        self.view.edit(self.watch.entries())
        self.assertEqual({(e.key, e.drop, e.below) for e in self.watch.entries()}, {(KEY, 25, 123), (CARD, 25, 0)})

    def test_message_reaches_screen_and_phone_as_chosen(self):
        s, sent, shown = self.win.settings, [], []
        mock.patch.object(self.engine.phone_push, "send", lambda kind, title, text, **_k: sent.append((kind, text))).start()
        mock.patch.object(self.engine, "_emit", lambda kind, data=None: shown.append(kind)).start()
        alarm = mw.Alarm(KEY, "Glove Case", mw.BELOW, 400, 450, 3, time.time())
        out = mock.patch.object(self.engine.outlets, "send").start()
        s.push_names = True
        self.engine._watch_tell([alarm])
        self.assertIn("Glove Case", sent[0][1])
        self.assertIn("desktop_note", shown)
        s.push_names = False
        self.engine._watch_tell([alarm])
        self.assertNotIn("Glove Case", sent[1][1])
        s.mw_desktop = s.mw_phone = False
        shown.clear()
        self.engine._watch_tell([alarm])
        self.assertEqual((len(sent), "desktop_note" in shown), (2, False))
        self.assertEqual(out.call_count, 3)                 # Discord and the like decide for themselves
        kind, _title, text, plain = out.call_args[0]
        self.assertEqual((kind, "Glove Case" in text, "Glove Case" in plain), ("price", True, False))

    def test_settings_page_and_order_with_the_big_run(self):
        page = self.win.settings_page
        page.open("watch")
        self.until(lambda: "market_watch" in page.group_page("watch").parts())
        part = page.group_page("watch").parts()["market_watch"]
        self.assertTrue(part.state.text())
        self.assertFalse(part.look_btn.isEnabled())         # nothing on the list
        part.open_list()
        self.assertEqual(self.page.view, "watch")
        self.watch.status = mw.Status(state=mw.RUNNING)
        with mock.patch.object(self.engine, "_inventory_busy", lambda: False):
            self.assertEqual(self.engine._history_waits(), mh.BUSY_WATCH)
            self.watch.status = mw.Status()
            self.engine.market_history.status = mh.Status(state=mh.RESTING, until=time.time() + 60)
            self.assertEqual(self.engine._watch_waits(), mw.BUSY_LINE)


if __name__ == "__main__":
    unittest.main()
