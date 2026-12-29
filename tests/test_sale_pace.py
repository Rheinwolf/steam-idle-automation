"""The pace of a sale (v3.2.5): pauses, breaks, waiting for confirmations, Pause and what the phones may do. Steam is never asked."""
import re
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

from steam_idle import cache_store, i18n_sale_pace, market as mk, sale_pace as sp
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests.test_inventory import make_desk

ROOT = Path(__file__).resolve().parent.parent


def opts(**more):
    return mk.options_from({f"market_sell_{k}": v for k, v in more.items()})


def line(name, price, game="G"):
    return SimpleNamespace(price=price, item=SimpleNamespace(name=name, game=game))


class RulesTest(unittest.TestCase):
    def test_limits(self):
        self.assertEqual({k: v for k, v in opts(pause=1, block=-3, rest=9999, waiting="x", order="?").items() if k.startswith("market_sell_")
                          and k != "market_sell_enabled"},
                         {"market_sell_pause": 2.0, "market_sell_block": 0, "market_sell_rest": 1440, "market_sell_waiting": 0,
                          "market_sell_order": "list"})
        self.assertEqual((opts()["market_sell_pause"], opts(pause=99999)["market_sell_pause"]), (10.0, 3600.0))

    def test_whole_time_is_the_sum_of_the_gaps(self):
        for o in (opts(pause=10), opts(pause=10, block=3, rest=2), opts(pause=300, block=2, rest=1), opts(pause=7, block=4, rest=0)):
            for pieces in range(0, 14):
                for number in range(1, 14):
                    want = sum(sp.gap(n, o) for n in range(number, pieces))
                    self.assertAlmostEqual(sp.seconds(pieces, o, number), want, msg=f"{o['market_sell_block']} {pieces} {number}")
        self.assertEqual(sp.seconds(340, opts(pause=10)), 3390)

    def test_order(self):
        rows = [line("a", 5, "Z"), line("b", 9, "a"), line("c", 1, "Z"), line("d", 9, "Z")]
        got = {o: "".join(x.item.name for x in sp.ordered(rows, o)) for o in sp.ORDERS}
        self.assertEqual(got, {"list": "abcd", "dear": "bdac", "cheap": "cabd", "game": "bdac"})

    def test_words(self):
        t = Translator("en")
        self.assertEqual([sp.span(t, s) for s in (0, 61, 3600, 7500)], ["1 min", "2 min", "1 h 0 min", "2 h 5 min"])
        self.assertEqual([sp.clock(s) for s in (0, 6.2, 61, 3720)], ["0:00", "0:07", "1:01", "1:02:00"])
        state = {"done": 3, "total": 9, "held": False, "why": "pause", "next": 7, "left": 57, "open": None, "limit": 0}
        self.assertEqual(sp.words(t, state), "3 of 9 listed · next one in 0:07 · about 1 min left")
        self.assertIn("paused", sp.words(t, {**state, "held": True}))
        self.assertIn("8 listings to confirm", sp.words(t, {**state, "why": "full", "open": 8, "limit": 5}))

    def test_texts(self):
        for key, row in i18n_sale_pace._ROWS.items():
            self.assertEqual(len(row), 17, key)
            for text in row:
                self.assertEqual(sorted(re.findall(r"\{\w+\}", text)), sorted(re.findall(r"\{\w+\}", row[0])), (key, text))

    def test_the_phone_files_have_the_same_words(self):
        sys.path.insert(0, str(ROOT / "packaging"))
        import sale_l10n
        for lang in sale_l10n.LANGS:
            lines = (sale_l10n.STRINGS / f"{lang}.tsv").read_text(encoding="utf-8").splitlines()
            self.assertEqual([x for x in lines if x.startswith("sp_")], sale_l10n.lines(lang), "run packaging/sale_l10n.py")


class SaleTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = tmp.name

    def ready(self, **options):
        """A desk with a confirmed plan of three pieces and no waits so far."""
        desk, client, s = make_desk(self.dir, market_sell_enabled=True, **options)
        desk.load()
        desk.join()
        for i in desk.items:
            if i.marketable:
                desk.book.put(i.market_key, desk.currency, mk.Price(50, 50, 10, time.time()))
        desk.prepare([i for i in desk.items if i.market_key == "730:Glove Case"])
        desk.join()
        desk.waits.clear()
        self.plan = desk.take_plan()
        self.assertEqual(self.plan.pieces, 3)
        return desk, client, s

    def sell(self, desk):
        self.assertTrue(desk.sell(self.plan, confirmed=True))
        desk.join()

    @staticmethod
    def sold(client):
        return [x[1] for x in client.sent if x[0] == "sell"]

    def test_pause_and_break(self):
        desk, client, _s = self.ready(market_sell_pause=10.0, market_sell_block=2, market_sell_rest=1)
        self.sell(desk)
        self.assertEqual((sum(desk.waits), max(desk.waits)), (70, 1))       # one pause, one break; none before the first
        self.assertEqual(self.sold(client), ["901", "902", "903"])
        self.assertIsNone(desk.sale_state())

    def test_a_new_speed_counts_at_once(self):
        desk, _client, s = self.ready(market_sell_pause=3600.0)

        def sleep(seconds):
            desk.waits.append(seconds)
            s.market_sell_pause = 5.0
        desk._sleep = sleep
        self.sell(desk)
        self.assertEqual(sum(desk.waits), 10)

    def test_waits_for_confirmations_and_never_confirms(self):
        desk, client, _s = self.ready(market_sell_pause=2.0, market_sell_waiting=2)
        answers, seen = [1, 2, 2, 0], []

        def unconfirmed():
            client.sent.append(("unconfirmed",))
            return answers.pop(0)
        client.unconfirmed = unconfirmed

        def sleep(seconds):
            desk.waits.append(seconds)
            state = desk.sale_state()
            seen.append((state["why"], state["open"], len(self.sold(client))))
        desk._sleep = sleep
        self.sell(desk)
        self.assertEqual(self.sold(client), ["901", "902", "903"])
        self.assertIn(("full", 2, 1), seen)
        self.assertEqual(sum(desk.waits), 2 + 60 + 2)       # two looks 30 s apart said "still two"
        self.assertEqual({x[0] for x in client.sent} - {"inventory", "price"}, {"sell", "unconfirmed"})

    def test_stops_when_steam_does_not_say_how_many_wait(self):
        for code, asked in (("unknown", sp.CHECK_FAILS), ("login", 1)):
            with self.subTest(code):
                desk, client, _s = self.ready(market_sell_waiting=1)
                tries = []

                def unconfirmed(code=code, tries=tries):
                    tries.append(1)
                    raise mk.MarketError(code)
                client.unconfirmed = unconfirmed
                self.sell(desk)
                self.assertEqual((len(tries), self.sold(client)), (asked, []))
                self.assertIn("did not say how many", desk.status)

    def test_hold_go_on_and_stop(self):
        desk, client, _s = self.ready(market_sell_pause=2.0)
        self.assertFalse(desk.hold())       # nothing runs
        held, go_on = threading.Event(), threading.Event()

        def sleep(_seconds):
            if not go_on.is_set():
                desk.hold()
                held.set()
                go_on.wait(10)
        desk._sleep = sleep
        desk.sell(self.plan, confirmed=True)
        self.assertTrue(held.wait(10))
        state = desk.sale_state()
        self.assertEqual((state["held"], state["done"], state["total"], len(self.sold(client))), (True, 1, 3, 1))
        desk.hold(False)
        go_on.set()
        desk.join()
        self.assertEqual(self.sold(client), ["901", "902", "903"])

        desk, client, _s = self.ready()
        desk._sleep = lambda _x: (desk.hold(), desk.stop())     # also a held sale can be stopped
        self.sell(desk)
        self.assertEqual(self.sold(client), ["901"])
        self.assertIn("1 of 3", desk.status)

    def test_the_count_comes_from_the_unconfirmed_part(self):
        asked = []

        class Client(mk.MarketClient):
            def _ask(self, *args, **kw):
                asked.append((args, kw))
                return {"eResult": 1, "cTotal": 17, "rgItems": []}
        self.assertEqual(Client(None, 1, lambda *_a: None).unconfirmed(), 17)
        self.assertEqual((asked[0][0][-1]["category"], asked[0][1]), ("pendingconfirmation", {}))


class PhoneTest(unittest.TestCase):
    """What a phone may do with a running sale; the Qt engine without its window."""

    def setUp(self):
        try:
            from steam_idle.qt_ui import live
        except ImportError:
            self.skipTest("needs PySide6")
        self.said, self.set = [], []
        self.state = {"held": False}
        desk = SimpleNamespace(sale_state=lambda: self.state, stop=lambda: self.said.append("stop"), hold=self.said.append)
        self.engine = SimpleNamespace(sale_desk=lambda: desk, t=Translator("en"), remote_set=lambda k, v: self.set.append((k, v)))
        self.act = lambda name, **body: live.QtEngine._sale_action(self.engine, name, body)

    def test_actions(self):
        for name in ("sale_hold", "sale_go_on", "sale_stop"):
            self.assertTrue(self.act(name)["ok"])
        self.assertEqual(self.said, [True, False, "stop"])
        self.assertTrue(self.act("sale_pace", seconds=15)["ok"])
        for wrong in (None, "9", True, 1, 9999, float("nan")):
            self.assertFalse(self.act("sale_pace", seconds=wrong)["ok"], wrong)
        self.assertEqual(self.set, [("market_sell_pause", 15.0)])

    def test_no_phone_starts_one(self):
        self.assertFalse(self.act("sale_start")["ok"])
        self.state = None
        for name in ("sale_hold", "sale_go_on", "sale_stop", "sale_pace"):
            self.assertEqual(self.act(name, seconds=9), {"ok": False, "error": "No sale is running."})
        self.assertEqual((self.said, self.set), ([], []))


if __name__ == "__main__":
    unittest.main()
