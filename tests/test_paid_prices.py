"""What was really paid (v3.3.0): Steam's page is read right, matched carefully and never counted twice."""
from __future__ import annotations

import io
import json
import tempfile
import threading
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, folder_merge, folder_move, i18n, outlets, paid_prices as pp, price_target as pt, remote_paid, remote_server
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.paid_desk import FIRST_SECONDS, NEWS_SECONDS, OTHER, RETRY, PaidDesk, cash, facts, per_hour_of_all

texts = i18n.area("paid")

ME, YOU = "76561197960287930", "76561197960287931"
OPTS = pp.options_from({})


def stamp(year: int, month: int, day: int) -> float:
    return datetime(year, month, day, 12, tzinfo=timezone.utc).timestamp()


def row(date: str, items: str, kind: str, total: str, trans: str = "", cell: str = "") -> str:
    click = f"onclick=\"location.href='https://help.steampowered.com/en/wizard/HelpWithMyPurchase?transid={trans}'\"" if trans else ""
    return (f'<tr class="wallet_table_row wallet_table_row_amt_change" {click}><td class="wht_date">{date}</td><td class="wht_items {cell}">{items}</td>'
            f'<td class="wht_type {cell}"><div>{kind}</div><div class="wth_payment">Visa ••12</div></td><td class="wht_total {cell}">{total}</td>'
            '<td class="wht_wallet_change wallet_column"></td><td class="wht_wallet_balance wallet_column">0,00€</td></tr>')


ROWS = "".join((
    row("20 Dec, 2026", "<div>Alpha™ Deluxe Edition</div>", "Purchase", "19,99€", "105"),
    row("3 Nov, 2025", "<div>Beta</div><div>Gamma &amp; Co</div>", "Purchase", '<div>30,00€</div><div class="wth_payment">Steam Wallet</div>', "104"),
    row("2 Nov, 2025", "<div>Delta</div>", "Refund", "5,00€", "103"),
    row("1 Nov, 2025", '<div><span class="wth_item_refunded">Delta</span></div>', "Purchase", "5,00€", "103"),
    row("9 Aug, 2025", "<div>Alpha - Soundtrack</div>", "Purchase", "4,--€", "102"),
    row("8 Aug, 2025", "<div>Beta</div>", "Gift Purchase", "1.010,50€", "101"),
    row("7 Aug, 2025", "Counter-Strike 2<br>Key", "In-Game Purchase", "2,49€"),
    row("6 Aug, 2025", "<div>3 Market Transactions</div>", "Market Transactions", "0,40€"),
    row("5 Aug, 2025", "<div>Purchased 20,00€ Wallet Credit</div>", "Purchase", "20,00€", "100"),
    row("4 Jan, 2020", "<div>Omega</div>", "Purchase", "$9.99", "99"),
))
CURSOR = {"wallet_txnid": "88", "timestamp_newest": 1, "balance": "0", "currency": 3}


def page(rows: str = ROWS, cursor: object = None) -> str:
    more = f"var g_historyCursor = {json.dumps(cursor)};" if cursor else ""
    return f'<script>var g_sessionID = "abc";{more}</script><table class="wallet_history_table"><thead><tr><th>Date</th></tr></thead><tbody>{rows}</tbody></table>'


class Web:
    """Steam's shop."""

    def __init__(self, *answers: str, final: str = pp.HISTORY_URL) -> None:
        self.answers, self.final, self.asked = list(answers), final, []

    def current_sessionid(self) -> str:
        return "jar"

    def open(self, request, timeout: float = 0):
        self.asked.append((request.full_url, (request.data or b"").decode()))
        out = io.BytesIO(self.answers.pop(0).encode())
        out.geturl = lambda: self.final       # type: ignore[attr-defined]
        return out


class PageTest(unittest.TestCase):
    def test_the_lines(self) -> None:
        buys, lines = pp.parse_rows(page())
        self.assertEqual(lines, 10)
        self.assertEqual([(b.id, b.kind, b.cents, b.currency, [(i.name, i.back) for i in b.items]) for b in buys], [
            ("105", "buy", 1999, "EUR", [("Alpha™ Deluxe Edition", False)]),
            ("104", "buy", 3000, "EUR", [("Beta", False), ("Gamma & Co", False)]),
            ("103:refund", "refund", 500, "EUR", [("Delta", True)]),
            ("103", "buy", 500, "EUR", [("Delta", True)]),
            ("102", "buy", 400, "EUR", [("Alpha - Soundtrack", False)]),
            ("101", "gift", 101050, "EUR", [("Beta", False)]),
            (buys[6].id, "ingame", 249, "EUR", [("Counter-Strike 2 Key", False)]),
            ("99", "buy", 999, "USD", [("Omega", False)])])
        self.assertEqual(buys[0].at, stamp(2026, 12, 20))

    def test_a_cell_marked_as_refunded(self) -> None:
        buys, _n = pp.parse_rows(page(row("Dec 1, 2026", "<div>A</div><div>B</div>", "Purchase", "3,00€", "1", "wht_refunded")))
        self.assertTrue(buys[0].all_back)

    def test_dates_and_amounts(self) -> None:
        self.assertEqual([pp.day_of(x) for x in ("Jul 12, 2024", "12 Jul, 2024", "31 Feb, 2024", "soon")], [stamp(2024, 7, 12)] * 2 + [0.0, 0.0])
        self.assertEqual([pp.amount_of(x) for x in ("1.234,56€", "$1,234.56", "¥ 1,200", "5,--€", "free")],
                         [(123456, "EUR"), (123456, "USD"), (120000, pp.amount_of("¥ 1,200")[1]), (500, "EUR"), None])

    def test_more_pages(self) -> None:
        web = Web(page(ROWS, CURSOR), json.dumps({"html": row("1 Jan, 2019", "<div>Old</div>", "Purchase", "1,00€", "9"), "cursor": None}))
        buys, full = pp.fetch(web, pause=lambda _s: None)
        self.assertEqual((len(buys), full, len(web.asked)), (9, True, 2))
        self.assertIn("cursor%5Bwallet_txnid%5D=88", web.asked[1][1])
        self.assertIn("sessionid=abc", web.asked[1][1])
        web = Web(page(ROWS, CURSOR))
        self.assertFalse(pp.fetch(web, {b.id for b in buys}, pause=lambda _s: None)[1])     # nothing new on the first page
        self.assertEqual(len(web.asked), 1)

    def test_errors(self) -> None:
        for web, code in ((Web("<html>", final="https://store.steampowered.com/login/?redir=x"), pp.LOGIN), (Web("<html>new design"), pp.PAGE)):
            with self.subTest(code), self.assertRaises(pp.HistoryError) as caught:
                pp.fetch(web)
            self.assertEqual(caught.exception.code, code)
        self.assertEqual(pp.fetch(Web(page(""))), ([], True))       # an account that never bought anything


class NamesTest(unittest.TestCase):
    def test_find(self) -> None:
        names = pp.Names({1: "Alpha", 2: "DOOM® Eternal", 3: "Twin", 4: "Twin", 5: "Skyrim Special Edition", 6: "Hades"}, {"some bundle": 0, "odd": 6})
        found = {n: names.find(n) for n in ("ALPHA™ Deluxe Edition", "Doom Eternal", "Twin", "Skyrim", "Skyrim Special Edition", "Some Bundle", "Odd", "Alpha Bundle", "Hades II")}
        self.assertEqual(found, {"ALPHA™ Deluxe Edition": 1, "Doom Eternal": 2, "Twin": None, "Skyrim": 5, "Skyrim Special Edition": 5, "Some Bundle": 0, "Odd": 6,
                                 "Alpha Bundle": None, "Hades II": None})
        self.assertEqual((names.base_of("Hades - Soundtrack"), names.base_of("Hades: Extra"), names.base_of("Hades II - Soundtrack")), (6, 6, None))

    def test_shares(self) -> None:
        self.assertEqual(pp.shares(1000, [3000, 1000]), [750, 250])
        self.assertEqual(pp.shares(1000, [3000, None, 1]), [333, 334, 333])
        self.assertEqual(sum(pp.shares(999, [7, 11, 13])), 999)


class RulesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.addCleanup(pp.set_known, {}, OPTS)
        self.buys = pp.parse_rows(page())[0]
        self.names = pp.Names({1: "Alpha", 2: "Beta", 3: "Gamma & Co", 4: "Delta"})

    def lines(self, **o) -> tuple[list, dict]:
        opts = pp.options_from(o)
        lines = pp.lines_of(self.buys, self.names, {2: 4000, 3: 2000}.get, opts)
        return lines, pp.prices_of(lines, "EUR", opts)

    def test_prices(self) -> None:
        lines, prices = self.lines()
        self.assertEqual({a: p[:2] for a, p in prices.items()}, {1: (1999, False), 2: (2000, True), 3: (1000, True)})      # Delta went back, the gift is not mine
        self.assertEqual([x.name for x in lines if x.extra], ["Alpha - Soundtrack"])
        self.assertEqual(self.lines(paid_split="even")[1][2][0], 1500)
        self.assertEqual(self.lines(paid_dlc=True)[1][1][0], 2399)

    def test_the_sum_knows_refunds_once(self) -> None:
        self.assertEqual(pp.total(self.buys, OPTS), pp.Sum("EUR", 1999 + 3000 + 400 + 101050 + 249, 500, ((2026, 1999), (2025, 104699)), (("USD", 999),)))
        few = pp.total(self.buys, pp.options_from({"paid_gifts": False, "paid_ingame": False}))
        self.assertEqual(few.spent, 5399)
        self.assertEqual(pp.total([b for b in self.buys if b.id != "103:refund"], OPTS).spent, pp.total(self.buys, OPTS).spent)

    def test_the_price_target_uses_them(self) -> None:
        store = pt.StorePrice(regular=5000, final=2500)
        pp.set_known({1: (1000, False, 5.0), 2: (0, False, 5.0)}, OPTS)
        self.assertEqual([pt.choose_price(a, store, own, "paid") for a, own in ((1, {}), (1, {1: 7.0}), (2, {}), (3, {}))], [10.0, 7.0, None, 50.0])
        self.assertEqual(pt.choose_price(1, store, {}, "regular"), 50.0)
        pp.set_known({}, pp.options_from({"paid_else": "none"}))
        self.assertIsNone(pt.choose_price(3, store, {}, "paid"))
        pp.set_known({}, pp.options_from({"paid_else": "current"}))
        self.assertEqual(pt.choose_price(3, store, {}, "paid"), 25.0)

    def test_the_refund_guard_gets_the_real_day(self) -> None:
        pp.set_known({1: (1, False, 5.0), 9: (1, False, 6.0)}, OPTS)
        self.assertEqual(pp.first_days({1: 100.0, 2: 200.0}), {1: 5.0, 2: 200.0})
        pp.set_known({1: (1, False, 5.0)}, pp.options_from({"paid_guard": False}))
        self.assertEqual(pp.first_days({1: 100.0}), {1: 100.0})

    def test_refund_until(self) -> None:
        at = stamp(2026, 12, 20)
        self.assertEqual([pp.refund_until(at, m, at + d * pp.DAY) for m, d in ((0, 1), (119, 13), (120, 1), (0, 14))], [at + 14 * pp.DAY] * 2 + [0.0, 0.0])

    def test_options(self) -> None:
        o = pp.options_from({"paid_on": "yes", "paid_days": 99, "paid_else": "x", "paid_tell": ["cheaper", "?"], "paid_cheaper": "5"})
        self.assertEqual((o["paid_on"], o["paid_days"], o["paid_else"], o["paid_tell"], o["paid_cheaper"]), (False, 30, "regular", ["cheaper"], 5))
        s = cfg.Settings()
        self.assertEqual({k: getattr(s, k) for k in OPTS}, OPTS)


class BookTest(unittest.TestCase):
    def test_file_and_news(self) -> None:
        buys = pp.parse_rows(page())[0]
        b = pp.Book()
        self.assertEqual((b.take(buys[1:], True, 5.0), b.take(buys[:3], False, 9.0), b.full, len(b.buys)), (7, 1, True, 8))
        b.assign("Some Bundle", 0)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / pp.FILE
            pp.save(path, {ME: b})
            self.assertEqual(pp.load(path)[ME], b)
            path.write_text("[]", encoding="utf-8")
            self.assertEqual(pp.load(path), {})
        self.assertEqual(pp.books_from({"accounts": {ME: {"buys": [1, {"kind": "x"}, {"kind": "buy", "items": [], "at": True}], "hand": 3}}})[ME], pp.Book())

    def test_two_folders(self) -> None:
        buys = pp.parse_rows(page())[0]
        a, b = pp.Book(9.0, False, buys[:2], {"x": 1}, ["n:1"]), pp.Book(5.0, True, buys[1:], {"x": 2, "y": 3}, ["n:2"])
        out = pp.books_from(pp.merge(pp.books_to({ME: a}), pp.books_to({ME: b, YOU: b}), True))
        self.assertEqual((len(out[ME].buys), out[ME].good, out[ME].full, out[ME].hand, out[ME].told, out[YOU] == b), (8, 9.0, True, {"x": 1, "y": 3}, ["n:1", "n:2"], True))
        self.assertIs(folder_merge.JSON_RULES[pp.FILE], pp.merge)
        self.assertIn("purchases", folder_move._DATA_JSON)


class DeskTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(pp.set_known, {}, OPTS)
        self.s = cfg.Settings(language="en", steam_id=ME, paid_on=True, price_source="paid")
        self.games = [Game(1, "Alpha", 60), Game(2, "Beta", 600), Game(3, "Gamma & Co", 0), Game(4, "Delta", 5)]
        self.now, self.login, self.asked, self.again = stamp(2026, 12, 21), ME, [], 0
        self.buys = pp.parse_rows(page())[0]
        self.store = {1: pt.StorePrice(regular=1999, final=999, currency="EUR"), 2: pt.StorePrice(regular=4000, final=4000), 3: pt.StorePrice(regular=2000, final=2000)}
        self.log, self.notes, self.broken = [], [], None
        self.desk = self.make()

    def make(self) -> PaidDesk:
        def history(_s, known, _stop):
            self.asked.append(set(known))
            if self.broken:
                raise self.broken
            return self.buys, True

        def again() -> None:
            self.again += 1

        return PaidDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, live=lambda: self.games, log=self.log.append, post=lambda fn: fn(),
                        changed=lambda: None, again=again, desktop=lambda title, text: self.notes.append(("pc", text)),
                        phone=lambda title, text, plain: self.notes.append(("phone", text, plain)), out=lambda *note: self.notes.append(("out", *note)),
                        history=history, prices=lambda _s, ids: {a: self.store[a] for a in ids if a in self.store}, login=lambda _s: self.login, clock=lambda: self.now)

    def wait(self) -> None:
        """Until the thread has ended: the desk lets go of it before it passes on the news."""
        end = time.monotonic() + 60
        while time.monotonic() < end:
            running = [t for t in threading.enumerate() if t.name == "paid-prices"]
            if not running:
                return
            running[0].join(5)
        self.fail("still running")

    def look(self) -> None:
        self.assertTrue(self.desk.start())
        self.wait()

    def test_a_look(self) -> None:
        with mock.patch.object(pt, "load_cache", return_value=self.store):
            self.look()
        v = self.desk.view
        self.assertEqual(({a: p[0] for a, p in v.prices.items()}, v.error, v.good, v.full, v.unknown), ({1: 1999, 2: 2000, 3: 1000}, "", self.now, True, 1))
        self.assertEqual(self.again, 1)
        rows = facts(v, self.desk.minutes(), self.now)
        self.assertEqual((rows[0].per_hour, rows[0].until > 0, rows[1].line.guess), (19.99, True, True))
        self.assertAlmostEqual(per_hour_of_all(v, self.desk.minutes()), (19.99 + 20) / 11)
        self.assertIn("1,067.08", cash(Translator("en"), 106708, "EUR"))
        self.assertEqual(self.make().learn(self.games, self.s), True)      # the next start knows it from the file
        self.assertEqual(pt._paid[0][1], 19.99)

    def test_news_come_once(self) -> None:
        self.look()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])        # half the price since yesterday
        self.assertIn("Alpha™ Deluxe Edition costs", self.notes[0][1])
        self.assertNotIn("Alpha", self.notes[1][2])
        self.notes.clear()
        self.look()
        self.assertEqual(self.notes, [])
        self.now = stamp(2027, 1, 2)
        self.look()
        self.assertIn("takes it back until 2027-01-03", self.notes[0][1])

    def test_no_news_when_off_played_or_hidden(self) -> None:
        self.s.paid_on = False
        self.look()
        self.s.paid_on, self.s.hidden_games = True, [1]
        self.look()
        self.assertEqual(self.notes, [])
        self.games[0] = Game(1, "Alpha", 121)
        self.s.hidden_games, self.now = [], stamp(2027, 1, 2)
        self.look()
        self.assertEqual(self.notes, [])

    def test_only_when_due(self) -> None:
        self.desk.tick(0)
        self.assertFalse(self.desk.running)
        for _ in range(3):
            self.desk.tick(FIRST_SECONDS + 1 + 60 * _)
            self.wait()
        self.assertEqual(len(self.asked), 1)
        self.now += NEWS_SECONDS + 1
        self.desk.tick(9000)
        self.wait()
        self.assertEqual(len(self.asked), 1)            # only the prices of today
        self.now += pp.DAY
        self.desk.tick(9100)
        self.wait()
        self.assertEqual(self.asked[1], {b.id for b in self.buys})
        self.s.paid_on, self.now = False, self.now + 9 * pp.DAY
        self.desk.tick(9200)
        self.assertEqual(len(self.asked), 2)

    def cut(self, start) -> None:
        """v3.3.2: "Stop everything" in the middle of a look."""
        def stopped(*_a):
            self.desk.stop()
            return self.store
        with mock.patch.object(self.desk, "_prices", stopped):
            start()
            self.wait()

    def test_a_look_that_was_stopped_comes_again_soon(self) -> None:
        self.desk.tick(0)
        self.desk.tick(300)                 # counts what is known
        self.wait()
        self.cut(lambda: self.desk.tick(400))
        self.assertEqual((len(self.asked), self.notes), (1, []))
        self.desk.tick(500)
        self.assertFalse(self.desk.running, "not at once")
        self.now += RETRY + 1
        self.desk.tick(600)
        self.wait()
        self.assertEqual((len(self.asked), [n[0] for n in self.notes]), (2, ["pc", "phone", "out"]), "the news of the first look are not lost")

    def test_news_of_a_stopped_look_are_told_later(self) -> None:
        self.cut(self.desk.start)
        self.assertEqual(self.notes, [])
        self.look()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])

    def test_errors_keep_the_list(self) -> None:
        self.look()
        self.broken = pp.HistoryError(pp.PAGE)
        self.look()
        self.assertEqual((self.desk.view.error, len(self.desk.view.lines)), (pp.PAGE, 8))
        self.login = YOU
        self.look()
        self.assertEqual((self.desk.view.error, len(self.asked)), (OTHER, 2))       # the purchases of somebody else are not even asked for
        self.login = ""
        self.look()
        self.assertEqual(self.desk.view.error, pp.LOGIN)

    def test_by_hand(self) -> None:
        self.look()
        self.desk.assign("Omega", 4)
        self.wait()
        self.assertEqual((self.desk.view.unknown, self.desk.by_hand("OMEGA")), (0, True))
        self.desk.assign("Omega", None)
        self.wait()
        self.assertEqual((self.desk.view.unknown, self.desk.by_hand("Omega")), (1, False))

    def test_another_account_sees_nothing(self) -> None:
        self.look()
        self.desk.other_account()
        self.assertEqual((self.desk.view.lines, dict(pt._paid[0])), ((), {}))
        self.s.steam_id = YOU
        self.desk.learn(self.games, self.s)
        self.assertEqual(self.desk.view.lines, ())

    def test_the_phone(self) -> None:
        self.look()
        self.s.hidden_games = [2]
        out = remote_paid.answer(self.desk, {})
        self.assertEqual((out["spent"], out["games"], out["unknown"], out["total"], out["refundable"], out["years"][0]), (106698, 3, 1, 7, 1, {"year": 2026, "cents": 1999}))
        self.assertNotIn("105", json.dumps(out["items"][0]["name"]))
        self.assertEqual(set(out["items"][0]) & {"id", "trans"}, set())
        self.assertEqual([r["name"] for r in remote_paid.answer(self.desk, {"show": "refund"})["items"]], ["Alpha™ Deluxe Edition"])
        self.assertEqual([r["name"] for r in remote_paid.answer(self.desk, {"show": "unknown"})["items"]], ["Omega"])
        self.assertEqual(remote_paid.answer(self.desk, {"q": "gam", "limit": "1"})["total"], 1)
        self.assertTrue(self.desk.action("paid_look")["ok"])
        self.wait()
        self.assertFalse(self.desk.action("paid_buy")["ok"])


class TextsTest(unittest.TestCase):
    def test_every_language(self) -> None:
        import re
        for lang in texts.LANGS:
            for key in texts.KEYS:
                self.assertTrue(texts.TEXTS[lang][key].strip(), (lang, key))
                self.assertEqual(set(re.findall(r"\{\w+\}", texts.TEXTS[lang][key])), set(re.findall(r"\{\w+\}", texts.TEXTS["en"][key])), (lang, key))
        self.assertEqual(i18n.TEXTS["de"]["paid_title"], "Bezahlte Preise")

    def test_known_everywhere(self) -> None:
        self.assertIn("paid", outlets.KINDS)
        self.assertIn("paid", cfg.Settings().out_discord_tell)
        self.assertTrue({"paid", "action:paid_look"} <= set(remote_server.CAPABILITIES))


if __name__ == "__main__":
    unittest.main()
