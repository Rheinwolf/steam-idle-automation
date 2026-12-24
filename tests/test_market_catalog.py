"""Everything on the Steam market (v4.7.6): the walk, what it keeps, searching, and its place in the program. No network."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_manager as cm, cache_store, config as cfg, engine_market as em, market as mk, market_catalog as mc
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests import test_bundles_tab as windows

NAMES = {753: "Steam", 730: "Counter-Strike 2", 4920: "Natural \\u0026 Selection"}


def raw(name, cents=10, offers=5, kind="Thing"):
    return {"strHash": name, "eCurrency": 1, "cSellOrders": offers, "strMinSellSubtotal": f"${cents / 100:.2f}" if cents else "",
            "asset_description": {"name": name.split("-", 1)[-1], "type": kind}}


class Steam:
    """A market of three games; ``steam.fail`` = errors for the next questions."""

    def __init__(self):
        self.things = {753: [raw(f"440-Card {n:03}", 5 + n, kind="TF2 Trading Card") for n in range(230)],
                       730: [raw("Glove Case", 250, 900, "Base Grade Container"), raw("100% Real_Skin", 0, 0)],
                       4920: [raw("Helmet", 77)]}
        self.asked, self.prices, self.fail, self.lists = [], [], [], 0

    def _trouble(self):
        if self.fail and (code := self.fail.pop(0)):
            raise mk.MarketError(code)

    def _send(self, path, _query=None):
        self.lists += 1
        self._trouble()
        rows = ",".join(f'\\"{a}\\":{{\\"appid\\":{a},\\"name\\":\\"{n}\\",\\"img\\":1}}' for a, n in NAMES.items())
        rows += ',\\"42960\\":{\\"appid\\":42960,\\"name\\":\\"Only cards\\",\\"icon\\":1}'
        return f'<script>x("{rows}")</script>', path

    def _ask(self, _path, method, query):
        assert method == "Search" and query["count"] == 100
        self.asked.append((query["appid"], query["start"]))
        self._trouble()
        rows = self.things[query["appid"]]
        return {"results": rows[query["start"]:query["start"] + 100], "total_count": len(rows)}

    def price(self, key, currency):
        self.prices.append((key, currency))
        return mk.Price({1: 200, 3: 180}[currency], None, 1, time.time())


class RulesTest(unittest.TestCase):
    def test_options_have_the_defaults_of_the_settings(self):
        s = Settings()
        for key, value in mc.options_from(s).items():
            self.assertEqual(getattr(s, key), value, key)
        s.mkt_pause, s.mkt_scope, s.mkt_only = 0, "x", "730 , a, 440"
        got = mc.options_from(s)
        self.assertEqual((got["mkt_pause"], got["mkt_scope"], got["mkt_only"]), (3, "all", "440, 730"))

    def test_rows(self):
        for thing in (mc.Thing(753, "440-Heavy", "Heavy", "Card", 5, 6, 7, ((1, 2), (3, 4))), mc.Thing(730, "A-B", "Other")):
            self.assertEqual(mc.from_row(thing.app, thing.hash_name, json.loads(json.dumps(mc.to_row(thing)))), thing)
        self.assertEqual((thing.game_appid, mc.Thing(753, "440-Heavy", "").game_appid), (730, 440))
        for bad in (None, [], [0, "", 1, 2, 3], [0, "", 1, 2, 3, "x"], [0, "", True, 2, 3, []]):
            self.assertIsNone(mc.from_row(730, "x", bad))

    def test_only_changed_prices_are_added(self):
        def thing(price, day):
            return mc.Thing(730, "x", "x", "", price, 1, day)
        a = thing(10, 1)
        b = mc.renewed(a, thing(10, 2), 5)
        c = mc.renewed(b, thing(12, 3), 5)
        d = mc.renewed(c, thing(0, 4), 5)               # nobody offers it: the last price stays
        self.assertEqual((b.past, c.past, d.price), ((), ((2, 10),), 12))
        e = mc.renewed(mc.renewed(d, thing(13, 5), 1), thing(14, 6), 1)
        self.assertEqual(e.past, ((5, 13),))

    def test_answers(self):
        self.assertIsNone(mc.parse_thing(730, {**raw("x"), "eCurrency": 3}, 1))
        self.assertIsNone(mc.parse_thing(730, None, 1))
        self.assertEqual(mc.parse_thing(730, raw("x", 1234), 9).price, 1234)
        self.assertEqual(mc.parse_games(Steam()._send("")[0])[4920], "Natural & Selection")


class WalkTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.path = Path(tmp.name) / mc.CACHE_FILE
        self.steam, self.now, self.waits = Steam(), 20_000 * mc.DAY, []
        self.s = Settings(mkt_on=True)

    def catalog(self, **more):
        c = mc.MarketCatalog(lambda: self.path, self.s, client=self.steam, clock=lambda: self.now,
                             pause=lambda x: self.waits.append(x), currency=lambda: 3, **more)
        self.addCleanup(c.close)
        return c

    def walk(self, c, start=None):
        (start or c.start)()
        c._thread.join(20)
        self.assertFalse(c.running)
        return c.status

    def names(self, words="", app=0, order="name", limit=1000):
        return [x.name for x in mc.search(self.path, words, app, order, limit)[0]]

    def test_everything_once(self):
        c = self.catalog()
        st = self.walk(c)
        self.assertEqual(self.steam.asked, [(753, 0), (753, 100), (753, 200), (730, 0), (4920, 0)])
        self.assertEqual((st.state, st.things, st.games, st.open, st.full), (mc.IDLE, 233, 3, False, self.now))
        self.assertEqual(set(self.waits), {5})
        self.assertEqual((c.rate(3), c.rate(1), c.rate(5)), (0.9, 1.0, None))

    def test_says_which_game_it_is_at(self):
        c, seen = self.catalog(), []
        c._changed = lambda: c.status.state == mc.RUNNING and c.status.app and seen.append((c.status.app, c.status.nth, c.status.wanted))
        self.walk(c)
        self.assertEqual(seen[0][:2], (mk.STEAM_APP, 1))        # Steam itself comes first
        self.assertEqual([n for _app, n, _all in seen], sorted(n for _app, n, _all in seen))
        self.assertEqual(seen[-1][1], seen[-1][2])
        self.assertIn("Steam (Karten", em.state_text(Translator("de"), mc.Status(mc.RUNNING, True, "Steam", 5, 10, app=753, nth=1, wanted=3)))

    def test_search(self):
        self.walk(self.catalog())
        self.assertEqual(self.names("glove"), ["Glove Case"])
        self.assertEqual(self.names("case GLOVE"), ["Glove Case"])
        self.assertEqual(self.names("container"), ["Glove Case"])           # the type counts, too
        self.assertEqual(self.names("0% r"), ["100% Real_Skin"])
        self.assertEqual(self.names("%"), ["100% Real_Skin"])               # no wildcard
        self.assertEqual(self.names("glove", app=753), [])
        things, total = mc.search(self.path, "card", 753, "dear", 2)
        self.assertEqual(([x.price for x in things], total), ([234, 233], 230))
        self.assertEqual(self.names(order="cheap", limit=1), ["Card 000"])
        self.assertEqual(self.names(order="offers", limit=1), ["Glove Case"])
        self.assertEqual(self.names("%' OR 1=1 --"), [])

    def test_goes_on_where_it_stopped(self):
        c = self.catalog()
        c._pause = lambda _x: self.steam.asked and self.steam.asked[-1] == (753, 100) and c.halt()
        self.walk(c)
        self.assertTrue(c.status.open)
        self.assertEqual(c.status.things, 200)
        again = self.catalog()                                              # another start of the program
        self.now += mc.FIRST_DELAY + 1
        again.tick()
        again._thread.join(20)
        self.assertEqual(self.steam.asked[2:], [(753, 200), (730, 0), (4920, 0)])
        self.assertEqual(self.steam.lists, 1)                               # v4.8.0: at once at the saved place
        self.assertEqual(again.status.things, 233)

    def test_second_walk_deletes_nothing(self):
        c = self.catalog()
        self.walk(c)
        self.steam.things[730] = [raw("Glove Case", 300)]
        self.now += mc.DAY
        self.walk(c)
        case = mc.search(self.path, "glove")[0][0]
        self.assertEqual((case.price, case.past), (300, ((20_000, 250),)))
        self.assertEqual(self.names("real_skin"), ["100% Real_Skin"])
        self.assertEqual(c.status.things, 233)

    def test_due_by_itself_after_the_days(self):
        c = self.catalog()
        self.walk(c)
        count = len(self.steam.asked)
        for days, on, new in ((29, True, False), (2, False, False), (1, True, True)):
            self.now += days * mc.DAY
            self.s.mkt_auto, self.s.mkt_convert = on, False
            c.tick()
            if c._thread is not None:
                c._thread.join(20)
            self.assertEqual(len(self.steam.asked) > count, new, days)

    def test_too_many_requests(self):
        c = self.catalog()
        self.steam.fail = ["", "limit", "limit", ""]
        self.walk(c)
        self.assertEqual([x for x in self.waits if x > 60], [300, 600])     # doubles
        self.assertEqual(c.status.things, 233)

    def test_no_connection_gives_up_and_tries_again_later(self):
        c = self.catalog()
        self.steam.fail = ["offline"] * 5
        st = self.walk(c)
        self.assertEqual((st.state, st.open), (mc.WAITING, True))
        self.assertGreater(st.until, self.now)

    def test_an_empty_page_in_the_middle_is_not_the_end(self):
        c, real, empty = self.catalog(), self.steam._ask, [1]

        def ask(path, method, query):
            got = real(path, method, query)
            return {**got, "results": []} if query["start"] == 100 and empty and empty.pop() else got
        self.steam._ask = ask
        self.walk(c)
        self.assertEqual(c.status.things, 233)

    def test_waits_while_the_inventory_asks(self):
        busy = [True, True, False]
        c = self.catalog(busy=lambda: busy.pop(0) if busy else False)
        self.walk(c)
        self.assertEqual(self.waits[:2], [2.0, 2.0])

    def test_says_that_it_waits_and_that_it_goes_on(self):
        """v4.8.0: for hours it only said "Asking Steam which games have a market"."""
        busy, seen = [True, True, False], []
        c = self.catalog(busy=lambda: busy.pop(0) if busy else False)
        c._changed = lambda: seen.append((c.status.waits, c.status.state))
        self.steam.fail = ["", "limit", ""]
        self.walk(c)
        self.assertIn((True, mc.RUNNING), seen)
        self.assertFalse(c.status.waits)
        self.assertEqual(seen[seen.index((False, mc.RESTING)) + 1], (False, mc.RUNNING))     # after the rest, too
        de = Translator("de")
        self.assertEqual(em.state_text(de, mc.Status(mc.RUNNING, True, waits=True)), de("mc_st_waits"))

    def test_scope_and_games(self):
        for more, apps in ((dict(mkt_scope="steam"), {753}), (dict(mkt_scope="games"), {730, 4920}),
                           (dict(mkt_only="730"), {730}), (dict(mkt_skip="753, 730"), {4920})):
            self.setUp()
            for key, value in more.items():
                setattr(self.s, key, value)
            self.walk(self.catalog())
            self.assertEqual({a for a, _s in self.steam.asked}, apps)

    def test_a_deleted_cache_stays_empty(self):
        c = self.catalog()

        def delete(_seconds):
            if self.steam.asked[-1:] == [(753, 100)]:
                c.forget()
                cache_store.delete(self.path)
        c._pause = delete
        self.walk(c)
        self.assertEqual(self.names(), [])
        self.assertTrue(self.s.mkt_paused)

    def test_never_with_a_login(self):
        c = mc.MarketCatalog(lambda: self.path, self.s)
        self.assertIsInstance(c.client, mk.OpenMarket)
        self.assertIsNone(c.client.session)

    def test_no_login_and_no_compression(self):
        """Steam answered every question for gzip with "too many requests" (seen live on 24 Dec 2026)."""
        import io
        body = io.BytesIO(b'{"data": 5}')
        body.geturl = lambda: "u"
        with mock.patch.object(mk.urllib.request, "urlopen", return_value=body) as opened:
            self.assertEqual(mk.OpenMarket()._ask("/market/actions", "X"), 5)
        sent = {k.lower() for k in opened.call_args[0][0].headers}
        self.assertFalse(sent & {"cookie", "accept-encoding"})


class WordsTest(unittest.TestCase):
    def test_every_state_in_every_language(self):
        for lang in TEXTS:
            t = Translator(lang)
            for state in (mc.OFF, mc.IDLE, mc.RUNNING, mc.PAUSED, mc.RESTING, mc.WAITING):
                for game, error in (("Dota 2", ""), ("", "HTTP 500")):
                    st = mc.Status(state, True, game, 5, 10, 7200.0, 3, 4, 1.7e9, 0.0, error, 1.7e9)
                    for text in (em.state_text(t, st), em.stock_text(t, st)):
                        self.assertTrue(text and "mc_" not in text and "{" not in text, f"{lang} {state}: {text}")

    def test_buttons(self):
        s = Settings()

        def shown(**status):
            return {k for k, on in em.buttons(mc.Status(**status), s).items() if on}
        self.assertEqual(shown(), {"start"})
        s.mkt_on = True
        self.assertEqual(shown(state=mc.RESTING, open=True, things=3), {"pause", "delete"})
        self.assertEqual(shown(state=mc.IDLE, things=3), {"update", "pause", "delete"})
        s.mkt_paused = True
        self.assertEqual(shown(state=mc.PAUSED, open=True, things=3), {"go_on", "delete"})


class QtTest(windows.QtWindow):
    test_packs = test_marks_and_cart = None

    def setUp(self):
        super().setUp()
        self.engine = self.win.live.engine
        self.catalog, self.steam = self.engine.market, Steam()
        mock.patch.object(cfg, "save_settings", lambda *_a: None).start()
        self.catalog.client, self.catalog._pause = self.steam, lambda _seconds: None
        self.addCleanup(self.catalog.close)
        mock.patch.object(self.engine, "post", lambda fn: fn()).start()
        mock.patch.object(self.win.live, "call", lambda work, _o, done=lambda _r: None: done(work())).start()

    def finished(self):
        return self.catalog.status.state == mc.IDLE and self.catalog.status.full > 0

    def test_settings(self):
        self.engine.games, page = [], self.win.settings_page
        page.open("cache")
        group = page.group_page("cache")
        self.until(lambda: "market" in group.parts())
        part = group.parts()["market"]
        shown = lambda: {k for k, button in part.buttons.items() if not button.isHidden()}  # noqa: E731
        self.assertEqual(shown(), {"start"})
        part.buttons["start"].click()
        self.until(self.finished)
        part.tick()
        self.assertEqual(shown(), {"update", "pause", "delete"})
        self.assertIn("233", part.stock.text())
        with mock.patch("steam_idle.qt_ui.part_market.ask", return_value=True):
            part.delete()
        self.assertEqual(self.catalog.status.things, 0)

    def test_table_and_stop(self):
        e = self.engine
        self.assertEqual(e.refresh_cache(mc.DOC), e.t("mc_st_off"))
        self.assertIn(mc.DOC, cm.CACHES)
        self.assertIn(mc.DOC, e.cache_busy())
        self.win.settings.mkt_on = True
        self.assertEqual(e.refresh_cache(mc.DOC), "")
        e._stop_scans()
        self.assertTrue(self.catalog._stop.is_set())

    def test_view_and_history(self):
        page = self.win.inventory
        self.win.switchTo(page)
        page.set_view("market")
        view = page.market
        self.assertFalse(page.buttons.isVisible())
        view.run_btn.click()
        self.until(self.finished)
        view.search()
        self.until(lambda: len(view.list.model.rows()) == 233)
        view.words.setText("glove")
        self.until(lambda: len(view.list.model.rows()) == 1)
        thing = view.list.model.rows()[0]
        self.assertIn("≈ 2.25", view.price_text(thing))
        view.words.clear()
        view.game.setCurrentIndex(view.apps.index(4920))
        self.until(lambda: [x.name for x in view.list.model.rows()] == ["Helmet"])
        self.assertGreater(view.row_menu(thing).view.count(), 2)
        day = int(time.time() // mc.DAY)
        with mock.patch.object(mk.OpenMarket, "history", lambda _s, _key: {"ecurrency": 1, "prices": [
                {"time": (day - n) * mc.DAY, "price_median": 1 + n / 10, "purchases": n + 1} for n in range(50)]}):
            view.history(thing)
            dialog = page.prices
            self.until(lambda: len(dialog.history.days) == 50)
        dialog.pick(30)
        self.assertEqual(len(dialog.chart.points), 31)
        self.assertEqual(self.win.settings.inventory_chart_days, 30)
        self.assertIn("USD", dialog.numbers.text())
        self.assertFalse(dialog.chart.grab().isNull())
        self.assertEqual(dialog.chart.point_at(0), 0)
        dialog.reject()


if __name__ == "__main__":
    unittest.main()
