"""Wish prices for the games of the wishlist (v3.3.3): rules, file, messages, the desk and what a phone gets."""
import dataclasses
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, kept, price_target as pt, remote_wishes, wish_desk as wd, wish_prices as wp, wishlist
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.wishlist import WishItem

ME, OTHER = "76561197960287930", "76561197960287931"
DAY = 86400.0


def item(appid, cents, was=0, cut=0, **kw):
    text = lambda c: f"{c / 100:.2f}€".replace(".", ",")  # noqa: E731
    return WishItem(appid, kw.pop("name", f"Game {appid}"), cents, was or cents, cut, text(cents), text(was or cents), **kw)


def settings(**kw):
    return cfg.Settings(**{"language": "en", "steam_id": ME, "wishlist_check_hours": 6, "wishlist_country": "DE", **kw})


class RuleTest(unittest.TestCase):
    def why(self, it, wish=wp.Wish(), low=None, seen=None, fresh=False, now=100 * DAY, **kw):
        price = pt.StorePrice(it.final_cents, it.original_cents, lowest=low, seen=seen, seen_at=1.0, seen_since=kw.pop("since", 1.0), fetched=now)
        return wp.row_of(it, wp.Known(price, 0, fresh), wish, "DE", settings(**kw), now).why

    def test_the_rules_for_all_games(self):
        self.assertEqual(self.why(item(1, 500, 1000, 50)), wp.RULE)
        self.assertEqual(self.why(item(1, 600, 1000, 40)), "")
        self.assertEqual(self.why(item(1, 500, 1000, 50), wp_scope="own"), "")
        self.assertEqual(self.why(item(1, 500)), "")

    def test_a_wish_of_its_own_replaces_them(self):
        wish = wp.Wish(700, "EUR")
        self.assertEqual(self.why(item(1, 800, 1700, 53), wish), "")            # the general rule would say yes
        self.assertEqual(self.why(item(1, 700, 1000, 30), wish), wp.WISH)
        self.assertEqual(self.why(item(1, 650), wish), wp.WISH)                 # also without a sale
        self.assertEqual(self.why(item(1, 650), wp.Wish(700, "USD")), "")       # never compares two currencies
        self.assertEqual(self.why(item(1, 900, 1000, 10), wp.Wish(700, "EUR", 10)), wp.CUT)
        self.assertEqual(self.why(item(1, 100, 1000, 90), wp.Wish(700, "EUR", mute=True)), "")

    def test_the_lowest_price(self):
        sale = item(1, 800, 1000, 20)
        self.assertEqual(self.why(sale, low=800), "")
        self.assertEqual(self.why(sale, low=800, wp_low="match"), wp.LOW)
        self.assertEqual(self.why(sale, low=800, wp_low="new"), "")
        self.assertEqual(self.why(sale, low=800, fresh=True, wp_low="new"), wp.NEW)
        self.assertEqual(self.why(sale, low=799, wp_low="match"), "")
        self.assertEqual(self.why(sale, wp.Wish(low=True), low=800), wp.LOW)
        self.assertEqual(self.why(item(1, 800), low=800, wp_low="match"), "")   # its normal price is no news

    def test_a_low_the_program_saw_itself_needs_a_month(self):
        sale = item(1, 800, 1000, 20)
        self.assertEqual(self.why(sale, seen=800, since=90 * DAY, wp_low="match"), "")
        self.assertEqual(self.why(sale, seen=800, since=60 * DAY, wp_low="match"), wp.LOW)

    def test_free_and_unknown_prices(self):
        self.assertEqual(self.why(WishItem(1, "F2P", is_free=True), wp.Wish(700, "EUR")), "")
        self.assertEqual(self.why(WishItem(1, "Not out")), "")

    def test_options_are_checked(self):
        o = wp.options_from({"wp_low": "x", "wp_scope": 3, "wp_ends": 9999, "wp_phone": "yes"})
        self.assertEqual((o["wp_low"], o["wp_scope"], o["wp_ends"], o["wp_phone"]), ("off", "all", 168, True))


class BookTest(unittest.TestCase):
    def test_a_new_low_is_noticed_and_stays_one_while_the_sale_lasts(self):
        book = wp.Book()
        book.learn([item(1, 1000)], "DE", 0.0 + DAY)
        book.learn([item(1, 700, 1000, 30)], "DE", 5 * DAY)
        self.assertTrue(book.known[1].fresh)
        book.learn([item(1, 700, 1000, 30)], "DE", 6 * DAY)
        self.assertTrue(book.known[1].fresh)
        book.learn([item(1, 1000)], "DE", 9 * DAY)
        book.learn([item(1, 700, 1000, 30)], "DE", 20 * DAY)
        self.assertFalse(book.known[1].fresh)           # as low as before, not lower
        self.assertEqual(book.known[1].price.seen, 700)

    def test_no_answer_forgets_nothing_and_another_country_begins_again(self):
        book = wp.Book()
        book.learn([item(1, 700)], "DE", DAY)
        book.learn([WishItem(1)], "DE", 2 * DAY)
        self.assertEqual(book.known[1].price.seen, 700)
        book.learn([item(1, 900)], "FR", 3 * DAY)
        self.assertEqual(book.known[1].price.seen, 900)
        book.learn([item(2, 900)], "FR", 3 * DAY)       # no longer on the list
        self.assertEqual(set(book.known), {2})

    def test_isthereanydeal_once_a_week(self):
        book = wp.Book()
        book.learn([item(1, 900), item(2, 500)], "DE", 100 * DAY)
        self.assertEqual(book.ask_low(100 * DAY), [1, 2])
        book.lows([1, 2], {1: pt.Low(400, 5.0, "EUR"), 2: pt.Low(400, 5.0, "USD")}, 100 * DAY)
        self.assertEqual((book.known[1].price.lowest, book.known[2].price.lowest), (400, None))
        self.assertEqual(book.ask_low(103 * DAY), [])
        self.assertEqual(book.ask_low(109 * DAY), [1, 2])

    def test_told_once_and_again_when_it_gets_cheaper_or_comes_back(self):
        s, book = settings(), wp.Book()

        def rows(*items):
            return wp.rows_of(items, book, s, DAY)

        sale = rows(item(1, 500, 1000, 50))
        self.assertEqual(len(wp.new_deals(sale, {})), 1)
        self.assertEqual(wp.new_deals(sale, {1: 500}), [])
        self.assertEqual(wp.new_deals(rows(item(1, 550, 1100, 50)), {1: 500}), [])
        self.assertEqual(len(wp.new_deals(rows(item(1, 400, 1000, 60)), {1: 500})), 1)
        self.assertEqual(wp.still_told(rows(item(1, 1000)), {1: 500}), {})
        self.assertEqual(wp.still_told(rows(WishItem(1)), {1: 500}), {1: 500})      # Steam gave no answer

    def test_the_end_of_an_offer(self):
        rows = wp.rows_of([item(1, 500, 1000, 50, discount_end=10_000), item(2, 1000, discount_end=10_000)], wp.Book(), settings(), 0.0)
        self.assertEqual([r.appid for r in wp.ending(rows, {}, 3, 1000.0)], [1])
        self.assertEqual(wp.ending(rows, {}, 1, 1000.0), [])
        self.assertEqual(wp.ending(rows, {}, 0, 9000.0), [])
        self.assertEqual(wp.ending(rows, {1: 10_000}, 3, 1000.0), [])

    def test_the_file_and_two_folders(self):
        book = wp.Book(wishes={1: wp.Wish(999, "EUR", 40, True), 2: wp.Wish(mute=True)}, told={1: 5}, ends={1: 7})
        book.learn([item(1, 900)], "DE", DAY)
        with tempfile.TemporaryDirectory() as tmp:
            wp.save(Path(tmp) / wp.FILE, {ME: book})
            self.assertEqual(wp.load(Path(tmp) / wp.FILE), {ME: book})
            (Path(tmp) / "x.json").write_text('{"accounts": {"1": {"wishes": {"a": 1, "5": {"most": -3}}, "known": {"3": 4}}, "2": 7}}', encoding="utf-8")
            self.assertEqual(wp.load(Path(tmp) / "x.json"), {"1": wp.Book()})
        old = wp.Book("DE", {1: wp.Wish(100, "EUR"), 3: wp.Wish(cut=5)})
        for theirs, ours, newer in ((book, old, True), (old, book, False)):
            got = wp.books_from(wp.merge(wp.books_to({ME: theirs}), wp.books_to({ME: ours}), newer))
            self.assertEqual((got[ME].wishes[1].most, set(got[ME].wishes)), (999, {1, 2, 3}))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for name in ("DATA_DIR", "CACHE_DIR"):
            p = mock.patch.object(cfg, name, self.dir)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(cache_store.close_all)
        self.s, self.items, self.now, self.jobs = settings(), [item(5, 250, 1000, 75, name="Bargain")], 1_800_000_000.0, []
        self.logs, self.pc, self.phone, self.out, self.found, self.lows = [], [], [], [], [], {}
        for name, fn in (("fetch_wishlist", self.wish), ("fetch_prices", self.prices)):
            p = mock.patch.object(wishlist, name, fn)
            p.start()
            self.addCleanup(p.stop)
        self.gate = threading.Event()
        self.gate.set()
        self.desk = self.make()

    def make(self):
        return wd.WishDesk(lambda: self.s, lambda: Translator(self.s.language), log=self.logs.append, post=self.jobs.append, changed=lambda: None, found=self.found.append,
                           desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n), out=lambda *n: self.out.append(n),
                           lows=lambda ids, _s, _c: {a: self.lows[a] for a in ids if a in self.lows}, clock=lambda: self.now)

    def wish(self, *_a, **_k):
        self.gate.wait(5)
        return [WishItem(i.appid) for i in self.items] if self.items is not None else None

    def prices(self, *_a, **_k):
        return {i.appid: WishItem(**vars(i)) for i in self.items if i.final_cents is not None}

    def run_jobs(self, desk=None):
        desk, end = desk or self.desk, time.monotonic() + 5
        while (desk._thread is not None or self.jobs) and time.monotonic() < end:
            while self.jobs:
                self.jobs.pop(0)()
            time.sleep(0.005)
        self.assertIsNone(desk._thread)

    def look(self, manual=True):
        self.assertTrue(self.desk.start(manual))
        self.run_jobs()

    def test_each_offer_is_reported_once_on_every_way(self):
        self.look()
        self.look()
        self.assertEqual([len(r.deals) for r in self.found], [1, 0])
        self.assertEqual([len(x) for x in (self.pc, self.phone, self.out)], [1, 1, 1])
        self.assertIn("Bargain: 2,50€ (−75 %) instead of 10,00€", self.pc[0][1])
        self.assertIn("store.steampowered.com/app/5", self.phone[0][1])
        self.assertNotIn("Bargain", self.phone[0][2])
        self.items = [item(5, 200, 1000, 80, name="Bargain")]
        self.look()
        self.assertEqual(len(self.pc), 2)

    def test_without_the_automatic_look_only_the_log_speaks(self):
        self.s.wishlist_check_hours = 0
        self.look()
        self.assertEqual((self.pc, self.phone, self.out), ([], [], []))
        self.assertTrue(any("Bargain" in x for x in self.logs))

    def test_switched_off_ways_stay_silent(self):
        self.s.wp_desktop = self.s.wp_phone = False
        self.look()
        self.assertEqual((self.pc, self.phone, len(self.out)), ([], [], 1))

    def test_a_wish_is_kept_and_fits(self):
        self.items = [item(5, 900, name="Bargain")]
        self.look()
        self.assertFalse(self.desk.set_wish(77, wp.Wish(1)))
        self.assertTrue(self.desk.set_wish(5, wp.Wish(1000)))
        self.assertEqual((self.desk.view.rows[0].why, self.desk.view.rows[0].wish.currency), (wp.WISH, "EUR"))
        self.look()
        self.assertIn("your wish price of 10.00", self.pc[-1][1])
        again = self.make()
        again.wake()
        self.run_jobs(again)
        self.assertEqual((again.view.rows[0].wish.most, again.view.good), (1000, self.now))
        again.set_wish(5, wp.Wish())
        self.assertEqual(wp.load(self.dir / wp.FILE)[ME].wishes, {})

    def test_the_lowest_price_ever(self):
        self.s.itad_key, self.s.wp_low, self.lows = "k", "match", {5: pt.Low(300, 5.0, "EUR")}
        self.s.wishlist_min_discount = 0
        self.look()
        row = self.desk.view.rows[0]
        self.assertEqual((row.lowest, row.kind, row.why), (250, "ever", wp.LOW))
        self.assertIn("lowest price", self.pc[0][1])

    def test_when_it_looks_by_itself(self):
        self.desk.tick(0.0)
        self.desk.tick(61.0)                # first the list of the last time
        self.run_jobs()
        self.assertEqual(self.found, [])
        self.desk.tick(100.0)
        self.run_jobs()
        self.assertEqual(len(self.found), 1)
        self.now += 5 * 3600
        self.desk.tick(200.0)
        self.assertIsNone(self.desk._thread)
        self.now += 3601
        self.desk.tick(300.0)
        self.run_jobs()
        self.assertEqual(len(self.found), 2)

    def test_an_error_waits_and_keeps_the_list(self):
        self.look()
        good, self.items = self.items, None
        self.now += 7 * 3600
        self.look(False)
        self.assertEqual((self.desk.view.error, len(self.desk.view.rows)), (wd.NET, 1))
        self.desk.tick(0.0)
        self.desk.tick(100.0)
        self.assertIsNone(self.desk._thread)        # not again at once
        self.items, self.now = good, self.now + 3601
        self.desk.tick(200.0)
        self.run_jobs()
        self.assertEqual(self.desk.view.error, "")

    def test_no_prices_at_all_is_an_error(self):
        self.look()
        self.items = [WishItem(5)]
        self.look()
        self.assertEqual((self.desk.view.error, self.desk.view.rows[0].item.final_cents), (wd.NET, 250))

    def test_the_reminder_of_the_end(self):
        self.s.wp_ends = 24
        self.items = [item(5, 250, 1000, 75, name="Bargain", discount_end=int(self.now + 30 * 3600))]
        self.look()
        self.desk.tick(0.0)
        self.desk.tick(100.0)
        self.assertEqual(len(self.pc), 1)
        self.s.wishlist_check_hours, self.now = 100, self.now + 7 * 3600
        self.desk.tick(200.0)
        self.desk.tick(300.0)
        self.assertEqual(len(self.pc), 2)
        self.assertIn("the offer for 2,50€ (−75 %) ends", self.pc[1][1])

    def test_a_stopped_look_says_nothing_and_is_not_done(self):
        self.gate.clear()
        self.desk.start(False)
        self.desk.stop()
        self.gate.set()
        self.run_jobs()
        self.assertEqual((self.found, self.pc, self.desk.view.good), ([], [], 0.0))

    def test_another_account_sees_nothing_of_this_one(self):
        self.look()
        self.desk.set_wish(5, wp.Wish(1000))
        self.s.steam_id = OTHER
        self.desk.other_account()
        self.assertEqual(self.desk.view.rows, ())
        self.desk.wake()
        self.run_jobs()
        self.assertEqual(self.desk.view.rows, ())
        self.look()
        self.assertTrue(self.desk.view.rows[0].wish.empty)
        self.assertEqual(wp.load(self.dir / wp.FILE)[ME].wishes[5].most, 1000)

    def test_hidden_games_are_never_named(self):
        self.s.hidden_games = [5]
        self.look()
        self.assertEqual((self.pc, self.phone, self.out), ([], [], []))
        self.assertEqual(self.desk.rows("phone"), [])

    def test_the_update_reports_nothing_twice(self):
        (self.dir / wishlist.ALERTS_FILE).write_text('{"reported": {"5": 250}}', encoding="utf-8")
        self.look()
        self.assertEqual(self.pc, [])

    def test_what_a_phone_gets_and_may_do(self):
        self.items = [item(5, 250, 1000, 75, name="Bargain"), item(6, 900, name="Other"), WishItem(7, is_free=False)]
        self.look()
        self.assertEqual(self.desk.action("wish_set", {"appid": 6, "most": 500, "cut": 30, "low": True, "currency": "XXX"})["ok"], True)
        self.assertEqual(self.desk.action("wish_set", {"appid": 99, "most": 500})["ok"], False)
        self.assertEqual(self.desk.action("wish_set", {"appid": "6"})["ok"], False)
        self.assertEqual(self.desk.action("wish_buy", {})["ok"], False)
        got = remote_wishes.answer(self.desk, {})
        self.assertEqual((got["games"], got["sale"], got["fits"], got["own"], got["total"], got["currency"]), (3, 1, 1, 1, 3, "EUR"))
        own = remote_wishes.answer(self.desk, {"show": "own"})["items"]
        self.assertEqual([(x["appid"], x["most"], x["most_in"], x["wish_cut"], x["wish_low"]) for x in own], [(6, 500, "EUR", 30, True)])
        self.assertEqual([x["appid"] for x in remote_wishes.answer(self.desk, {"show": "fits"})["items"]], [5])
        self.assertEqual([x["name"] for x in remote_wishes.answer(self.desk, {"q": "oth"})["items"]], ["Other"])
        self.assertTrue(self.desk.action("wish_set", {"appid": 6})["ok"])
        self.assertEqual(remote_wishes.answer(self.desk, {"show": "own"})["items"], [])

    def test_every_language(self):
        rows = [wp.Row(item(1, 500, 1000, 50, discount_end=9), "EUR", 500, "ever", wish=wp.Wish(600, "EUR"), why=why) for why in wp.REASONS]
        for lang in LANGUAGE_NAMES:
            text = wd.message(Translator(lang), [(r, False) for r in rows] + [(rows[0], True)])
            self.assertNotIn("{", text)
            self.assertNotIn("wp_", text)


    # -- v3.3.6 ------------------------------------------------------------------------------------------
    def test_a_game_that_is_given_away_is_news(self):
        self.items = [item(5, 0, 1000, 100, name="Gift")]
        self.s.wishlist_min_discount, self.s.wishlist_max_price, self.s.wp_low = 0, 0, "new"
        self.look()
        self.assertEqual((len(self.pc), self.desk.view.fits), (1, 1))
        self.desk.set_wish(5, wp.Wish(low=True))
        self.assertEqual(self.desk.view.fits, 1)
        self.desk.set_wish(5, wp.Wish(most=300))
        self.assertEqual(self.desk.view.rows[0].why, wp.WISH)
        self.items = [item(5, 0, name="Free for all")]
        self.items[0].is_free = True
        self.look()
        self.assertEqual(self.desk.view.fits, 0)

    def test_the_next_person_does_not_wait_an_hour(self):
        self.look()
        self.gate.clear()
        self.assertTrue(self.desk.start(False))
        late = self.desk._thread
        self.desk.other_account()
        self.s.steam_id = "76561198000000099"
        self.gate.set()
        late.join(5)
        for second in range(0, 200, 20):
            self.desk.tick(1000.0 + second)
            self.run_jobs()
        self.assertEqual((self.desk._account, self.desk.view.good), ("76561198000000099", self.now))

    def test_another_country_is_reported_anew(self):
        self.s.wishlist_country = "DE"
        self.look()
        self.s.wishlist_country = "GB"
        self.items = [item(5, 260, 1000, 74, name="Bargain")]
        self.items[0].final_text = "£2.60"
        self.look()
        self.assertEqual(len(self.pc), 2)

    def test_a_low_from_long_ago_is_no_new_one(self):
        self.s.itad_key = "K"
        self.s.wishlist_min_discount, self.s.wishlist_max_price, self.s.wp_low = 0, 0, "new"
        self.items = [item(5, 1000, name="Bargain")]
        self.look()
        self.now += 40 * 86400
        self.items = [item(5, 250, 1000, 75, name="Bargain")]
        self.lows = {5: pt.Low(250, self.now - 300 * 86400, "EUR")}
        self.look()
        self.assertEqual(self.pc, [])

    def test_a_part_without_an_answer_is_asked_again(self):
        self.s.itad_key = "K"
        self.items = [item(a, 900) for a in range(1, 302)]
        self.lows, asked = {1: pt.Low(500, 1.0, "EUR")}, []
        inner = self.desk._lows
        self.desk._lows = lambda ids, s, c: asked.append(list(ids)) or inner(ids, s, c)
        self.look()
        self.look()
        self.assertEqual([len(x) for x in asked], [200, 101, 101])

    def test_a_wish_before_any_price_is_known(self):
        self.items = [WishItem(5, "Soon"), WishItem(6, "Later", 0, 0, 0, "", "", True)]
        self.look()
        self.assertTrue(self.desk.set_wish(5, wp.Wish(most=1000)))
        self.assertEqual(self.desk.view.rows[-1].wish.currency + self.desk.view.rows[0].wish.currency, "")
        self.items = [item(5, 900, 1000, 10, name="Soon")]
        self.items[0].final_text = "$9.00"
        self.look()
        self.assertEqual((self.desk.view.rows[0].wish.currency, self.desk.view.rows[0].why), ("USD", wp.WISH))

    def test_a_wish_without_a_currency_keeps_its_price_on_the_phone(self):
        """The phone fills in a price only in the currency of its page; an empty field would be saved as "no price"."""
        row = wp.Row(SimpleNamespace(appid=1, display_name="A", final_cents=None, final_text="", original_text="", on_sale=False, discount_pct=0, is_free=False,
                                     discount_end=0), wish=wp.Wish(500))
        self.assertEqual(remote_wishes._row(row, "USD")["most_in"], "USD")
        self.assertEqual(remote_wishes._row(dataclasses.replace(row, wish=wp.Wish(500, "EUR")), "USD")["most_in"], "EUR")


if __name__ == "__main__":
    unittest.main()
