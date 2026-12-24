"""The price history of the whole market (v4.8.2): the list, the run, its breaks, the file, its place in the program. No network."""
import json
import sqlite3
import tempfile
import time
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

from steam_idle import (cache_manager as cm, cache_store, config as cfg, engine_market_history as emh, folder_merge, inventory as inv,
                        market as mk, market_catalog as mc, market_history as mh, price_history as ph)
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests import test_bundles_tab as windows

DAY = mh.DAY
TODAY = 20_000


def fill(folder, things, full=True):
    """A market catalog: {app: {name: (price, offers)}}."""
    path = Path(folder) / mc.CACHE_FILE
    count = sum(len(x) for x in things.values())
    parts = {mc.part_of(app): {n: mc.to_row(mc.Thing(app, n, n, "", p, o, TODAY)) for n, (p, o) in rows.items()}
             for app, rows in things.items()}
    cache_store.delete(path)
    cache_store.write_rows(path, {mc.GAMES: {str(a): [f"Game {a}", len(x), 1] for a, x in things.items()}, **parts}, None,
                           {"version": 1, "things": count, "full": TODAY * DAY if full else 0})
    return path


class Steam:
    def __init__(self):
        self.asked, self.fail = [], []

    def history(self, key):
        self.asked.append(key)
        if self.fail and (code := self.fail.pop(0)):
            raise mk.MarketError(code)
        if key.endswith("Nothing"):
            return {"ecurrency": 1, "prices": []}
        return {"ecurrency": 1, "prices": [{"time": (TODAY - n) * DAY, "price_median": 1 + n / 100, "purchases": 2}
                                           for n in range(100)]}


class Files(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = Path(tmp.name)
        self.now, self.waits, self.steam = TODAY * DAY + 100.0, [], Steam()
        self.s = Settings(mh_on=True)
        self.own, self.busy = [], ""
        fill(self.dir, {753: {"440-Card": (5, 10), "440-Nothing": (0, 0)}, 730: {"Case": (250, 900), "Knife": (90_000, 3)}})

    def loader(self, **more):
        m = mh.MarketHistory(lambda: self.dir, self.s, own=lambda: self.own, client=self.steam, clock=lambda: self.now,
                             pause=self.waits.append, busy=lambda: self.busy, **more)
        self.addCleanup(m.close)
        return m

    def run_it(self, m, start=None):
        (start or m.start)()
        m._thread.join(20)
        self.assertFalse(m.running)
        return m.status


class RulesTest(Files):
    def test_options_have_the_defaults_of_the_settings(self):
        s = Settings()
        for key, value in mh.options_from(s).items():
            self.assertEqual(getattr(s, key), value, key)
        self.assertFalse(s.mh_on)
        s.mh_pause, s.mh_scope, s.mh_days, s.mh_only = 0, "x", 31, "730 , a, 440"
        got = mh.options_from(s)
        self.assertEqual((got["mh_pause"], got["mh_scope"], got["mh_days"], got["mh_only"]), (3, "all", 0, "440, 730"))

    def test_what_is_wanted(self):
        def wanted(own=(), **more):
            opts = mh.options_from(Settings(**more))
            pick = mh.picker(opts, frozenset(own))
            return {n for a, n, p, o in mh.listed(self.dir / mc.CACHE_FILE) if pick(a, n, p, o)}
        everything = {"440-Card", "440-Nothing", "Case", "Knife"}
        self.assertEqual(wanted(), everything)
        self.assertEqual(wanted(mh_scope="steam"), {"440-Card", "440-Nothing"})
        self.assertEqual(wanted(mh_scope="games"), {"Case", "Knife"})
        self.assertEqual(wanted(["440-Card"], mh_scope="own"), {"440-Card"})
        self.assertEqual(wanted(mh_min_offers=5), {"440-Card", "Case"})
        self.assertEqual(wanted(["440-Nothing"], mh_min_price=2.5), {"Case", "Knife", "440-Nothing"})
        self.assertEqual(wanted(mh_skip="730"), {"440-Card", "440-Nothing"})

    def test_estimate(self):
        path, opts = self.dir / mc.CACHE_FILE, mh.options_from(Settings())
        e = mh.estimate(path, opts)
        self.assertEqual((e.things, e.guess, e.size), (4, False, 4 * mh.BYTES_EACH))
        self.assertAlmostEqual(e.seconds, 4 * 8.3)
        fill(self.dir, {730: {"Case": (250, 900)}}, full=False)
        e = mh.estimate(path, opts)
        self.assertEqual((e.things, e.guess), (mc.GUESS_THINGS, True))
        self.assertEqual(mh.estimate(path, {**opts, "mh_scope": "own"}, ["1-a", "1-b"]).things, 2)

    def test_packed_days_come_back(self):
        days = ((3, 100, 1), (4, 90, 0), (900, 1, 70_000))
        self.assertEqual(mh.unpack(mh.pack(days)), days)
        for bad in (b"", b"x", None, mh.zlib.compress(b"[1]"), mh.zlib.compress(b'["a",1,2]')):
            self.assertEqual(mh.unpack(bad), ())

    def test_market_prices_go_on_where_the_history_ends(self):
        old = ph.History(1, ((10, 100, 5), (20, 110, 3)), 20.0 * DAY)
        thing = mc.Thing(730, "x", "x", "", 130, 1, 30, ((15, 1), (25, 120)))
        got = mh.with_walks(old, thing)
        self.assertEqual(got.days, ((10, 100, 5), (20, 110, 3), (25, 120, 0), (30, 130, 0)))
        self.assertEqual(got.time, 30.0 * DAY)
        self.assertIs(mh.with_walks(old, None), old)
        euros = replace(old, currency=3)
        self.assertIs(mh.with_walks(euros, thing), euros)
        self.assertIsNotNone(ph.shorten(got).last)                  # prices without sales are no division by zero
        self.assertEqual(ph.change(((10, 200, 0), (40, 100, 0)), 30, 40), -50)
        self.assertEqual(mh.look(self.dir, "730:Case"), ph.History())       # one price of a walk is no history


class RunTest(Files):
    def test_everything_once_and_then_never_again(self):
        m = self.loader()
        st = self.run_it(m)
        self.assertEqual((st.state, st.total, st.done, st.kept), (mh.IDLE, 4, 4, 3))
        self.assertEqual(self.steam.asked, ["730:Case", "440-Card", "730:Knife", "440-Nothing"])     # most offers first
        self.assertEqual(set(self.waits), {8})
        self.assertEqual(len(mh.look(self.dir, "730:Case").days), 100)
        self.assertEqual(m.archive.months([(730, "Case"), (753, "440-Nothing"), (1, "x")]), {(730, "Case"): -23})
        self.now += 400 * DAY
        self.run_it(m)
        self.assertEqual(len(self.steam.asked), 4)
        self.s.mh_days = 90
        self.run_it(m)
        self.assertEqual(len(self.steam.asked), 8)

    def test_own_things_first_even_if_the_market_does_not_know_them(self):
        self.own = ["570-Mine", "730:Knife"]
        self.run_it(self.loader())
        self.assertEqual(set(self.steam.asked[:2]), set(self.own))
        self.assertEqual(len(self.steam.asked), 5)

    def test_goes_on_after_a_restart(self):
        m = self.loader()
        m._pause = lambda _x: m.halt() if len(self.steam.asked) == 2 else None
        self.run_it(m)
        m.close()
        again = self.loader()
        again._retry_at = 0
        self.run_it(again, again.tick)
        self.assertEqual(len(self.steam.asked), 4)
        self.assertEqual(len(set(self.steam.asked)), 4)
        self.assertEqual(again.status.done, 4)

    def test_waits_for_the_inventory_and_the_market(self):
        for who in (mh.BUSY_INVENTORY, mh.BUSY_MARKET):
            m, seen = self.loader(), []
            self.busy = who

            def pause(seconds):
                seen.append((seconds, m.status.waits, len(self.steam.asked)))
                self.busy = ""
            m._pause = pause
            asked = len(self.steam.asked)
            self.run_it(m)
            self.assertEqual(seen[0], (2.0, who, asked))

    def test_too_many_requests_make_it_slower_for_good(self):
        m = self.loader()
        self.steam.fail = ["", "limit", "limit"]
        self.run_it(m)
        self.assertEqual([x for x in self.waits if x > 60], [300, 600])
        self.assertAlmostEqual(self.waits[-1], 8 * 1.25 ** 2)
        self.assertEqual(m.status.done, 4)
        self.assertAlmostEqual(float(m.archive.meta()["extra"]), 1.562, 2)      # the next start knows it
        self.s.mh_adapt = False
        self.assertEqual(m._gap(m.options()), 8)

    def test_one_odd_answer_is_the_thing_many_are_steam(self):
        self.steam.fail = ["http", "http"]
        self.assertEqual(self.run_it(self.loader()).done, 4)
        fill(self.dir, {730: {f"N{i}": (1, 1) for i in range(20)}})
        self.steam.fail = ["http"] * 100
        m = self.loader()
        st = self.run_it(m)
        self.assertEqual((st.state, bool(st.error)), (mh.WAITING, True))
        self.assertLess(m.archive.counts(1)[1], 20)

    def test_no_connection(self):
        self.steam.fail = ["offline"] * 5
        st = self.run_it(self.loader())
        self.assertEqual((st.state, st.done), (mh.WAITING, 0))
        self.assertGreater(st.until, self.now)

    def test_no_list_no_room_and_full(self):
        cache_store.delete(self.dir / mc.CACHE_FILE)
        self.assertEqual(self.run_it(self.loader()).waits, mh.NO_LIST)
        fill(self.dir, {730: {"Case": (1, 1)}})
        self.assertEqual(self.run_it(self.loader(free=lambda _p: 1)).waits, mh.NO_ROOM)
        with mock.patch.object(mh, "GB", 1):
            self.assertEqual(self.run_it(self.loader(free=lambda _p: 1 << 60)).waits, mh.FULL)
        self.assertEqual(self.steam.asked, [])

    def test_off_paused_held_and_deleted(self):
        m = self.loader()
        self.s.mh_on = False
        m.tick()
        self.assertFalse(m.running)
        self.s.mh_on, m.held, m._retry_at = True, True, 0
        m.tick()
        self.assertFalse(m.running)
        self.run_it(m)
        m.pause()
        self.assertTrue(self.s.mh_paused)
        self.assertEqual(m.status.state, mh.PAUSED)
        self.assertEqual(m.overview()["rows"], 3)
        m.delete()
        self.assertFalse((self.dir / mh.FILE_NAME).exists())
        self.assertEqual((m.overview(), m.status.kept), ({}, 0))

    def test_only_so_many_days(self):
        self.s.mh_keep_days = 30
        self.run_it(self.loader())
        self.assertEqual(len(mh.look(self.dir, "730:Case").days), 30)

    def test_a_broken_file_does_not_hurt(self):
        (self.dir / mh.FILE_NAME).write_bytes(b"no database at all" * 100)
        m = self.loader()
        st = self.run_it(m)
        self.assertEqual((st.state, bool(st.error)), (mh.WAITING, True))
        self.assertEqual((m.overview(), mh.look(self.dir, "730:Case")), ({}, ph.History()))

    def test_never_with_a_login(self):
        m = mh.MarketHistory(lambda: self.dir, self.s)
        self.assertIsInstance(m.client, mk.OpenMarket)
        self.assertIsNone(m.client.session)


class MergeTest(Files):
    def test_the_newer_answer_counts(self):
        a, b = mh.Archive(self.dir / "a"), mh.Archive(self.dir / "b")
        self.addCleanup(a.close)
        self.addCleanup(b.close)

        def note(archive, name, at, price):
            archive.put_list([(730, name, 1, 1)], frozenset(), "s")
            number = archive._read("SELECT id FROM things WHERE name=?", (name,))[0][0]
            archive.put(number, ph.History(1, ((1, price, 1),) if price else (), float(at)))
        note(a, "both", 100, 5)
        note(a, "kept", 300, 6)
        note(b, "new", 100, 7)
        note(b, "both", 200, 8)
        note(b, "kept", 400, 0)             # an empty answer does not replace anything
        for x in (a, b):
            x.close()
        folder_merge.merge_histories(a.path, b.path)
        self.assertEqual([a.get("730:" + n).days[0][1] for n in ("both", "kept", "new")], [8, 6, 7])
        self.assertNotIn("sign", a.meta())


class UpdateRulesTest(Files):
    def test_seven_days_unless_somebody_chose(self):
        file = self.dir / "config.json"
        for saved, want in (({}, 7), ({"mkt_days": 30}, 7), ({"mkt_days": 14}, 14),
                            ({"mkt_days": 30, "mkt_week_default": True}, 30)):
            file.write_text(json.dumps(saved), "utf-8")
            with mock.patch.object(cfg, "CONFIG_FILE", file):
                self.assertEqual(cfg.load_settings().mkt_days, want, saved)

    def test_only_the_offered_intervals(self):
        self.assertEqual([mc.options_from(Settings(mkt_days=n))["mkt_days"] for n in (0, 1, 4, 8, 29, 999)], [1, 1, 3, 7, 30, 365])
        self.assertEqual([inv.options_from({"inventory_update_days": n})["inventory_update_days"] for n in (0, 1, 4, 8, 99)],
                         [0, 1, 3, 7, 90])

    def test_the_price_of_an_interval(self):
        t = Translator("en")
        self.assertIn("14.0 GB", emh.market_traffic(t, Settings(mkt_days=1)))
        self.assertTrue(emh.market_heavy(Settings(mkt_days=1)))
        self.assertFalse(emh.market_heavy(Settings(mkt_days=1, mkt_auto=False)))
        self.assertIn("14.0 GB", emh.market_daily_ask(t))


class WordsTest(unittest.TestCase):
    def test_every_state_in_every_language(self):
        states = [dict(state=s) for s in (mh.OFF, mh.IDLE, mh.PAUSED, mh.RESTING)] + [dict(state=mh.WAITING, error="HTTP 500")]
        states += [dict(state=mh.WAITING, waits=w) for w in (mh.LISTING, mh.BUSY_INVENTORY, mh.BUSY_MARKET, mh.NO_LIST, mh.FULL, mh.NO_ROOM)]
        states += [dict(state=mh.RUNNING, name="x", seconds=n) for n in (0, 1e6)] + [dict(state=mh.IDLE, done=9, total=9)]
        for lang in TEXTS:
            t = Translator(lang)
            texts = [emh.state_text(t, mh.Status(**{"done": 3, "total": 9, "until": 1e9, **s})) for s in states]
            texts += [emh.stock_text(t, mh.Status(kept=3, size=5000)), emh.estimate_text(t, mh.Estimate(5, 1e6, 10 ** 9, True)),
                      emh.market_daily_ask(t), emh.market_traffic(t, Settings()), emh.market_traffic(t, Settings(mkt_auto=False))]
            for text in texts:
                self.assertTrue(text and "mh_" not in text and "mkt_" not in text and "mc_" not in text and "{" not in text, f"{lang}: {text}")


class QtTest(windows.QtWindow):
    test_packs = test_marks_and_cart = None

    def setUp(self):
        super().setUp()
        self.engine = self.win.live.engine
        self.loader, self.steam = self.engine.market_history, Steam()
        mock.patch.object(cfg, "save_settings", lambda *_a: None).start()
        self.loader.client, self.loader._pause = self.steam, lambda _seconds: None
        self.addCleanup(self.loader.close)
        mock.patch.object(self.engine, "post", lambda fn: fn()).start()
        mock.patch.object(self.win.live, "call", lambda work, _o, done=lambda _r: None: done(work())).start()
        self.market = mock.patch.object(self.engine, "start_market").start()        # would ask Steam
        fill(cfg.CACHE_DIR, {730: {"Case": (250, 900), "Knife": (90_000, 3)}})
        self.engine.games, self.page = [], self.win.settings_page
        self.page.open("cache")
        self.group = self.page.group_page("cache")
        self.until(lambda: "market_history" in self.group.parts())
        self.part = self.group.parts()["market_history"]

    def answer(self, yes):
        asked = []
        mock.patch("steam_idle.qt_ui.part_market_history.ask", lambda _w, text, *_a: asked.append(text) or yes).start()
        mock.patch("steam_idle.qt_ui.settings_page.ask", lambda _w, text, *_a: asked.append(text) or yes).start()
        return asked

    def test_says_what_it_takes_before_it_starts(self):
        s, asked = self.win.settings, self.answer(False)
        self.page.change("mh_on", True)
        self.assertFalse(s.mh_on)
        self.assertIn("2 ", asked[0])
        self.assertEqual(self.steam.asked, [])
        self.answer(True)
        self.assertFalse(self.part.start_btn.isHidden())
        self.part.start_btn.click()
        self.assertTrue(s.mh_on)
        self.market.assert_called()             # without its list there is nothing to ask for
        self.until(lambda: self.loader.status.done == 2 and not self.loader.running)
        self.part.tick()
        self.assertTrue(self.part.start_btn.isHidden())
        self.assertFalse(self.part.delete_btn.isHidden())
        self.assertIn("2", self.part.stock.text())
        self.part.delete()
        self.assertEqual((self.loader.status.kept, s.mh_on), (0, False))

    def test_the_whole_market_every_day_only_after_a_warning(self):
        asked = self.answer(False)
        self.page.change("mkt_days", 1)
        self.assertEqual((self.win.settings.mkt_days, len(asked)), (7, 1))
        self.assertIn("GB", asked[0])
        self.answer(True)
        self.page.change("mkt_days", 1)
        self.assertEqual(self.win.settings.mkt_days, 1)
        self.page.change("mkt_days", 14)
        self.assertEqual(self.win.settings.mkt_days, 14)

    def test_table_stop_and_waiting(self):
        e = self.engine
        self.assertIn(cm.HISTORY, cm.TABLE)
        self.assertEqual(e.refresh_cache(cm.HISTORY), e.t("mc_st_off"))
        self.assertIn(cm.HISTORY, e.cache_busy())
        e._stop_scans()
        self.assertTrue(self.loader._stop.is_set())
        with mock.patch.object(type(e.market), "running", True):
            self.assertEqual(e._history_waits(), mh.BUSY_MARKET)
        self.assertEqual(e._history_waits(), "")

    def test_market_view_shows_the_month(self):
        self.loader._clock = lambda: TODAY * DAY + 100.0
        self.answer(True)
        self.part.start_btn.click()
        self.until(lambda: self.loader.status.done == 2 and not self.loader.running)
        page = self.win.inventory
        self.win.switchTo(page)
        page.set_view("market")
        page.market.search()
        self.until(lambda: page.market.months)
        self.assertEqual(page.market.months[730, "Case"], -23)
        with mock.patch.object(ph, "fetch", side_effect=mk.MarketError("offline")):
            page.show_history("730:Case", "Case")
            self.until(lambda: len(page.prices.history.days) >= 100)
        page.prices.reject()


if __name__ == "__main__":
    unittest.main()
