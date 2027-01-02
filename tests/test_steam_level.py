"""The Steam level and the cheapest way to the next one (v3.3.5): sums, the file, the desk and what a phone gets."""
import dataclasses
import io
import json
import re
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace

from steam_idle import cache_store, card_buy as cb, card_farming as cf, config as cfg, hidden_games, market as mk, remote_level, steam_level as sl, steam_level_desk as ld
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area

from test_card_buy import ME, Fake

TEXTS = area("steam_level").TEXTS

DAY = 86400.0
NOW = 1_800_000_000.0


def options(**kw):
    return sl.options_from(kw)


def payload(xp=17_340, level=57):
    return {"response": {"player_xp": xp, "player_level": level, "badges": [
        {"badgeid": 1, "level": 5, "xp": 250, "scarcity": 9_000_000},
        {"badgeid": 1, "appid": 10, "level": 5, "xp": 500, "scarcity": 7000, "border_color": 0},
        {"badgeid": 1, "appid": 20, "level": 1, "xp": 100, "scarcity": 300, "border_color": 1},
        {"badgeid": 1, "appid": 30, "level": 2, "xp": 200, "scarcity": 800}, "rubbish"]}}


class SumTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = options(lv_on=1, lv_goal="x", lv_own=99999, lv_badge=0, lv_sets="a", lv_budget=float("nan"), lv_step="1.239", lv_tell=[])
        self.assertEqual((o["lv_on"], o["lv_goal"], o["lv_own"], o["lv_badge"], o["lv_sets"], o["lv_budget"], o["lv_step"], o["lv_tell"]),
                         (False, "next", 5000, 1, 10, 0.0, 1.24, "up"))
        self.assertEqual(sl.options_from(cfg.Settings()), options())
        self.assertFalse(cfg.Settings().lv_on)

    def test_levels_as_steam_counts_them(self):
        # the numbers of Steam's own FAQ: 100 XP each up to level 10, then 200, then 300
        self.assertEqual([sl.xp_for(n) for n in (0, 1, 10, 11, 20, 21, 30, 50, 100)], [0, 100, 1000, 1200, 3000, 3300, 6000, 15000, 55000])
        for level in (*range(0, 131), 999, 5000):
            self.assertEqual((sl.level_at(sl.xp_for(level)), sl.level_at(sl.xp_for(level + 1) - 1)), (level, level))
        self.assertEqual((sl.booster_at(30), sl.booster_at(50), sl.friends_at(10), sl.showcases_at(57)), (60, 100, 50, 5))

    def test_goals(self):
        self.assertEqual([sl.goal_from(57, options(lv_goal=g, lv_own=80)) for g in sl.GOALS], [58, 60, 80])
        self.assertEqual(sl.goal_from(60, options(lv_goal="ten")), 70)
        self.assertEqual([sl.goal_from(57, options(), w) for w in (65, 999_999)], [65, sl.TOP])

    def test_the_answer_of_steam(self):
        got = sl.parse_badges(payload())
        self.assertEqual((got.level, got.xp, got.badges, got.cards_xp, got.foil_xp, got.other_xp), (57, 17_340, 4, 700, 100, 16_540))
        self.assertEqual((got.rare, got.rare_people, got.rare_level), (20, 300, 1))
        self.assertEqual(sl.parse_badges(payload(), {20}).rare, 30)
        for closed in ({}, {"response": {}}, [], None):
            with self.assertRaises(sl.LevelError) as error:
                sl.parse_badges(closed)
            self.assertEqual(error.exception.code, sl.PRIVATE)
        self.assertEqual(sl.parse_badges({"response": {"player_xp": "1200", "badges": None}}).level, 11)

    def test_errors_never_carry_the_key(self):
        def fail(exc):
            def opener(_request, timeout):
                raise exc
            return opener

        def answer(text):
            return lambda _request, timeout: io.BytesIO(text)
        for opener, code in ((fail(urllib.error.HTTPError("https://x/?key=SECRET", 403, "no", None, None)), "key"),
                             (fail(urllib.error.HTTPError("https://x/?key=SECRET", 500, "no", None, None)), "net"), (fail(TimeoutError()), "net"),
                             (answer(b"<html>"), "net"), (answer(b'{"response":{}}'), "private")):
            with self.assertRaises(sl.LevelError) as error:
                sl.fetch("SECRET", ME, opener=opener)
            self.assertEqual((error.exception.code, error.exception.__cause__), (code, None))
        self.assertEqual(sl.fetch(" k ", ME, opener=answer(json.dumps(payload()).encode())).level, 57)

    def test_pace(self):
        book = sl.Book()
        for n, xp in ((40, 100), (20, 1000), (10, 1500), (0, 2000)):
            book.learn(sl.Standing(sl.level_at(xp), xp), NOW - n * DAY)
        self.assertEqual(book.gained(NOW), (1000, 20))
        self.assertEqual(book.reached_on(20, NOW), sl.day(NOW + 20 * DAY))      # 1000 XP more at 50 a day
        self.assertEqual(book.reached_on(5, NOW), "")
        self.assertEqual(sl.Book().gained(NOW), (0, 0))
        young = sl.Book()
        young.learn(sl.Standing(1, 100), NOW - DAY)
        young.learn(sl.Standing(2, 200), NOW)
        self.assertEqual(young.reached_on(20, NOW), "")         # one day is no pace

    def test_file_and_two_folders(self):
        a, b = sl.Book(), sl.Book(told=9)
        a.learn(sl.Standing(3, 300), NOW - DAY)
        b.learn(sl.Standing(4, 400), NOW)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / sl.FILE
            sl.save(path, {ME: a})
            self.assertEqual(sl.load(path), {ME: a})
            path.write_text('{"accounts": {"x": 5, "y": {"at": "no", "now": [], "days": {"2026-99-99": 3, "2026-01-02": "7"}}}}', encoding="utf-8")
            self.assertEqual(sl.load(path)["y"].days, {"2026-01-02": 7})
        for newer in (True, False):
            both = sl.books_from(sl.merge(sl.books_to({ME: a}), sl.books_to({ME: b, "2": b}), newer))
            self.assertEqual((both[ME].now.xp, both[ME].told, sorted(both[ME].days.values()), "2" in both), (400, 9, [300, 400], True))

    def test_all_languages_have_all_texts(self):
        marks = {k: set(re.findall(r"\{(\w+)\}", v)) for k, v in TEXTS["en"].items()}
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual({k: set(re.findall(r"\{(\w+)\}", v)) for k, v in texts.items()}, marks, lang)


class Sets(unittest.TestCase):
    """Ten: 5 of 10 cards, level 0. Twenty: level 3, one card twice and one missing. Everything costs 10 cents, the fourth piece 15."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.steam, self.s, self.now = Fake(), cfg.Settings(language="en", steam_id=ME, api_key="K" * 32), NOW
        self.desk = cb.Desk(Path(tmp.name) / "buy.db", self.steam, lambda: self.s, lambda: [], lambda: self.now)
        self.desk._pause = lambda _seconds: None
        self.addCleanup(self.desk.stop)
        self.desk.load()
        self.desk.join()

    def ask(self, *keys, level=5):
        self.assertTrue(self.desk.ask_prices(keys, level))
        self.desk.join()

    def plan(self, goal=10, xp=0, gone=(), skip=(), **kw):
        return sl.make_plan(sl.Standing(sl.level_at(xp), xp), goal, self.desk, options(lv_skip_drops=False, **kw), gone, skip)


class PlanTest(Sets):
    def test_nothing_asked_yet(self):
        plan = self.plan()
        self.assertEqual((plan.need, plan.steps, plan.short, plan.unpriced), (10, 0, 10, ("20", "30", "10")))
        self.assertEqual(self.plan(lv_foil=True).unpriced, ("20", "30", "10", "10f"))
        self.assertEqual(sl.make_plan(sl.Standing(), 3, None, options()).short, 3)

    def test_the_cheapest_steps_come_first(self):
        self.ask("10", "20")
        plan = self.plan()
        # Twenty: 10 for level 4, 10 for level 5 (the other card is there twice). Ten: 50, 100, 100, then the dearer pieces
        self.assertEqual([(x.key, x.count, x.pieces) for x in plan.lines], [("20", 2, 2), ("10", 5, 45)])
        self.assertEqual((plan.lines[0].cost, plan.steps, plan.short), (20, 7, 3))
        one = self.plan(goal=1)
        self.assertEqual([(x.key, x.count, x.cost) for x in one.lines], [("20", 1, 10)])
        self.assertEqual((one.reaches, one.cost, one.lines[0].current), (1, 10, True))

    def test_the_way_is_the_cheapest_of_all(self):
        self.ask("10", "20")
        row = self.desk.book.sets
        price = {k: [0] + [sum(self.desk.book.offers[c.hash_name].cost(max(0, n - c.owned)) or 0 for c in row[k].cards if n > c.owned) for n in range(1, 6 - row[k].level)]
                 for k in ("10", "20")}
        for need in range(1, 8):
            best = min(a + b for i, a in enumerate(price["10"]) for j, b in enumerate(price["20"]) if i + j == need)
            self.assertEqual(self.plan(goal=need).cost, best, need)

    def test_limits_and_filters(self):
        self.ask("10", "20")
        self.assertEqual([(x.key, x.count) for x in self.plan(lv_step=0.10).lines], [("20", 2)])
        held = self.plan(lv_budget=0.75)
        self.assertEqual((held.cost, held.held, held.steps), (70, True, 3))
        self.assertFalse(self.plan(lv_budget=0.75, goal=2).held)
        self.assertEqual([x.key for x in self.plan(gone={20}).lines], ["10"])
        self.assertEqual([x.key for x in self.plan(skip={20}).lines], ["10"])
        self.assertEqual([(x.key, x.count) for x in self.plan(lv_badge=1).lines], [("10", 1)])
        self.assertEqual([x.key for x in sl.make_plan(sl.Standing(), 9, self.desk, options()).lines], ["10"])       # Twenty still drops cards

    def test_a_short_list_says_why(self):
        self.assertEqual(self.plan().why, (("foil", 1),))               # nothing was asked yet: those sets are "unpriced"
        self.assertEqual(self.plan(goal=0).why, ())
        self.ask("10", "20")
        self.assertEqual(self.plan(lv_step=0.05).why, (("foil", 1), ("dear", 2)))
        self.assertEqual(self.plan(skip={10}).why, (("skipped", 2),))
        self.assertEqual(self.plan(gone={10, 20, 30}).why, ())          # hidden games are never mentioned
        self.assertEqual(self.plan(lv_badge=3, lv_foil=True).why, (("level", 1),))
        self.assertEqual(self.plan(lv_budget=0.75).why, ())             # the price limit has its own words
        drops = sl.make_plan(sl.Standing(), 10, self.desk, options())
        self.assertEqual(drops.why, (("drops", 1), ("foil", 1)))
        self.desk.book.sets["20"] = dataclasses.replace(self.desk.book.sets["20"], cards=(cb.Card("Gone", 0, "", True),))
        self.assertIn(("sale", 1), self.plan().why)

    def test_a_full_set_costs_nothing(self):
        self.steam.list.append(mk.Badge(50, "Full", False, 0, 5, 5, ready=True))
        self.desk.load()
        self.desk.join()
        plan = self.plan(goal=2, gone=(), lv_step=0.01)
        self.assertEqual([(x.key, x.count, x.cost) for x in plan.lines], [("50", 1, 0)])
        self.assertEqual((plan.free, sl.basket(self.desk, plan.lines)), (1, []))

    def test_what_goes_on_steams_page(self):
        self.ask("10", "20")
        plan = self.plan(goal=4)
        rows = sl.basket(self.desk, plan.lines)
        pages = self.desk.pages(rows)
        self.assertEqual((sum(p.pieces for p in pages), sum(p.cost for p in pages)), (plan.pieces, plan.cost))
        self.now += 90 * DAY
        self.assertFalse(any(x.current for x in self.plan(goal=4).lines))


class DeskTest(Sets):
    def setUp(self):
        super().setUp()
        self.jobs, self.said, self.logged, self.shown = [], [], [], 0
        self.result = sl.Standing(5, 550, 3, 300, 100, 10, 42)
        seat = SimpleNamespace(get=lambda: self.desk, stop=self.desk.stop)

        def fetch(_key, _account, _gone):
            if isinstance(self.result, Exception):
                raise self.result
            return self.result

        self.level = ld.LevelDesk(lambda: self.s, lambda: Translator("en"), seat, log=self.logged.append, post=self.jobs.append, changed=lambda: setattr(self, "shown", self.shown + 1),
                                  desktop=lambda _t, x: self.said.append(("pc", x)), phone=lambda _t, x, _p: self.said.append(("phone", x)),
                                  out=lambda _t, x, _p: self.said.append(("out", x)), name=lambda a: f"Game {a}", owner=lambda s: s.steam_id,
                                  fetch=fetch, clock=lambda: self.now)

    def work(self):
        """Lets the thread finish and does what it hands back."""
        while self.level._thread is not None:
            self.level._thread.join(5)
            while self.jobs:
                self.jobs.pop(0)()

    def look(self):
        self.assertTrue(self.level.start())
        self.work()

    def test_what_more_xp_would_do(self):
        """v4.0.1: the list of missing cards asks for it."""
        self.assertIsNone(self.level.with_more(hidden_games.TOOLS, 500), "not asked yet")
        self.level.soon()
        self.jobs.pop(0)()
        self.work()
        now = self.level.with_more(hidden_games.TOOLS, 500)
        self.assertEqual(now, {"level": 5, "xp": 550, "next": 6, "left": 50, "badges": 1, "cost": None, "reaches": 10})
        self.s = dataclasses.replace(self.s, lv_skip_drops=False)
        self.ask("10", "20")
        plan = self.level.plan(hidden_games.TOOLS, 6)
        self.assertEqual((self.level.with_more(hidden_games.TOOLS, 0)["cost"], plan.short), (plan.cost, 0))
        self.steam.steamid = self.desk.me = "76561198000000009"
        self.assertIsNone(self.level.with_more(hidden_games.TOOLS, 500), "somebody else's cards")

    def test_off_by_default(self):
        for second in range(0, 1000, 10):
            self.level.tick(second)
        self.assertIsNone(self.level._thread)

    def test_looks_by_itself_and_says_a_new_level_once(self):
        self.s = dataclasses.replace(self.s, lv_on=True)
        self.level.tick(0)
        self.level.tick(100)            # whose account it is
        self.work()
        self.level.tick(200)
        self.work()
        self.assertEqual((self.level.view.now.level, self.said), (5, []))       # the first look is no news
        self.level.tick(300)
        self.assertIsNone(self.level._thread)
        self.now += 12 * 3600 + 1
        self.result = sl.Standing(7, 700)
        self.level.tick(400)
        self.work()
        self.assertEqual(self.said, [(w, "You are level 7 now (+2).") for w in ("pc", "phone", "out")])
        self.look()
        self.assertEqual(len(self.said), 3)

    def test_the_own_goal(self):
        self.s = dataclasses.replace(self.s, lv_goal="own", lv_own=7, lv_tell="goal", lv_phone=False)
        self.look()
        for level in (6, 8, 9):
            self.result = sl.Standing(level, sl.xp_for(level))
            self.look()
        self.assertEqual(self.said, [("pc", "Your goal is reached: level 8!"), ("out", "Your goal is reached: level 8!")])

    def test_errors(self):
        self.s = dataclasses.replace(self.s, api_key="")
        self.look()
        self.assertEqual(self.level.view.error, ld.NO_KEY)
        self.s = dataclasses.replace(self.s, api_key="K", steam_id="")
        self.look()
        self.assertEqual(self.level.view.error, ld.NO_ID)
        self.s = dataclasses.replace(self.s, steam_id=ME)
        self.result = sl.LevelError(sl.PRIVATE)
        self.look()
        self.assertEqual(self.level.view.error, ld.PRIVATE)
        self.result = ValueError("key=SECRET")
        self.look()
        self.assertEqual(self.level.view.error, ld.NET)
        self.assertNotIn("SECRET", "".join(self.logged))
        for code, key in ld.ERRORS.items():
            self.assertNotEqual(Translator("de")(key), key, code)

    def test_another_account_gets_its_own_book(self):
        self.look()
        self.level.other_account()
        self.assertEqual(self.level.view, ld.View())
        self.s = dataclasses.replace(self.s, steam_id="76561198000000002")
        self.level.wake()
        self.work()
        self.assertEqual(self.level.view.at, 0)
        self.assertEqual(list(sl.load(cfg.DATA_DIR / sl.FILE)), [ME])

    def test_a_late_answer_of_the_old_account_is_thrown_away(self):
        gate = threading.Event()
        inner = self.level._fetch
        self.level._fetch = lambda *a: gate.wait(5) and inner(*a)
        self.level.start()
        thread = self.level._thread
        self.level.other_account()
        gate.set()
        thread.join(5)
        while self.jobs:
            self.jobs.pop(0)()
        self.assertEqual(self.level.view.at, 0)

    def test_prices_are_read_for_the_next_sets_only(self):
        self.s = dataclasses.replace(self.s, lv_sets=1, lv_skip_drops=False, lv_goal="own", lv_own=20)
        self.look()
        self.steam.asked.clear()
        self.assertTrue(self.level.ask_prices(hidden_games.TOOLS))
        self.desk.join()
        self.assertEqual({k for k in self.steam.asked if k.isdigit()}, {"20"})
        self.assertEqual(self.level.plan(hidden_games.TOOLS).unpriced, ("30", "10"))

    def test_the_phone(self):
        self.look()
        self.s = dataclasses.replace(self.s, lv_skip_drops=False)
        self.ask("20")
        got = remote_level.answer(self.level, {"goal": "7"})
        self.assertEqual((got["level"], got["xp"], got["into"], got["span"], got["goal"], got["need"], got["steps"], got["short"], got["cost"], got["reaches"]),
                         (5, 550, 50, 100, 7, 2, 2, 0, 20, 7))
        self.assertEqual((got["rare"], got["rare_people"], got["currency"], got["total"], got["login"]), ("Game 10", 42, "EUR", 1, True))
        self.assertEqual(got["items"], [{"key": "20", "appid": 20, "name": "Twenty", "foil": False, "level": 3, "more": 2, "cost": 20, "pieces": 2, "current": True}])
        self.assertEqual(remote_level.answer(self.level, {"goal": "-3"})["goal"], 6)
        self.assertNotIn(ME, json.dumps(got))
        self.s = dataclasses.replace(self.s, hidden_games=[10, 20])
        hidden = remote_level.answer(self.level, {"goal": "7"})
        self.assertEqual((hidden["rare"], hidden["rare_people"], hidden["items"]), ("", 0, []))

    def test_the_badge_of_an_event_gets_its_name_from_steams_page(self):
        self.look()
        self.level.name = lambda appid: f"App {appid}"
        self.assertEqual(self.level.rare(hidden_games.TOOLS), "")       # better no line than a bare number
        self.steam.badge_names = {10: "Winter Sale"}
        self.desk.load()
        self.desk.join()
        self.assertEqual(self.level.rare(hidden_games.TOOLS), "Winter Sale")
        self.assertEqual(cb.Book(self.desk.book.path, ME).names, {10: "Winter Sale"})
        self.assertEqual(remote_level.answer(self.level, {})["rare"], "Winter Sale")

    def test_the_phone_hears_why_the_list_is_short(self):
        self.look()
        self.assertEqual(remote_level.answer(self.level, {"goal": "20"})["out"], {"drops": 1, "foil": 1})
        self.assertEqual(remote_level.answer(self.level, {"goal": "5"})["out"], {})

    def test_the_first_answer_says_that_steam_is_asked(self):
        first = remote_level.answer(self.level, {"open": "1"})
        self.assertEqual((first["at"], first["running"]), (0, True))        # else the phone would look again a minute later
        self.assertFalse(remote_level.answer(self.level, {})["running"])
        self.jobs.pop(0)()                  # the program's thread gets to it
        self.work()
        self.assertEqual((remote_level.answer(self.level, {"open": "1"})["running"], remote_level.answer(self.level, {})["level"]), (False, 5))
        self.now += ld.YOUNG + 1
        self.assertTrue(remote_level.answer(self.level, {"open": "1"})["running"])

    def test_no_other_setting_lifts_a_stop(self):
        self.s = dataclasses.replace(self.s, lv_on=True)
        self.level.options_changed()
        self.level.tick(0.0)
        self.level._loaded = True
        self.level._thread, self.level._asking = threading.current_thread(), True
        self.level.stop()
        self.level._thread = None
        for change in ({"language": "de"}, {"lv_hours": 9}):
            self.s = dataclasses.replace(self.s, **change)
            self.level.options_changed()
            self.level.tick(9999.0)
            self.assertIsNone(self.level._thread)
        self.now += ld.RETRY
        self.level.tick(19999.0)
        self.assertIsNotNone(self.level._thread)
        self.work()

    def test_orders_of_the_phone(self):
        self.assertTrue(self.level.action("level_look", {})["ok"])
        self.work()
        self.assertTrue(self.level.action("level_prices", {"goal": 12})["ok"])
        self.desk.join()
        self.assertTrue(self.level.action("level_stop", {})["ok"])
        self.assertFalse(self.level.action("level_x", {})["ok"])

    def test_the_badges_of_somebody_else_do_not_count(self):
        """Signed in at Steam's website is another account than the one whose level is shown."""
        self.s = dataclasses.replace(self.s, lv_skip_drops=False, steam_id="76561198000000002")
        self.ask("20")
        self.look()
        self.assertEqual(self.level.plan(hidden_games.TOOLS, 7).lines, ())
        self.assertFalse(self.level.ask_prices(hidden_games.TOOLS))
        got = remote_level.answer(self.level, {"goal": "7"})
        self.assertEqual((got["level"], got["login"], got["items"]), (5, False, []))
        self.assertFalse(self.level.action("level_prices", {})["ok"])
        self.s = dataclasses.replace(self.s, steam_id=ME)
        self.look()
        self.assertEqual([x.badge.key for x in self.level.plan(hidden_games.TOOLS, 7).lines], ["20"])

    def test_the_old_level_goes_when_the_new_account_cannot_be_asked(self):
        self.look()
        self.s = dataclasses.replace(self.s, steam_id="76561198000000002")
        self.result = sl.LevelError(sl.NET)
        self.look()
        self.assertEqual((self.level.view.at, self.level.view.now.level, self.level.view.error), (0, 0, ld.NET))

    def test_a_stopped_look_does_not_come_back_at_once(self):
        self.s = dataclasses.replace(self.s, lv_on=True)
        self.level.wake()
        self.work()
        gate, asked, inner = threading.Event(), [], self.level._fetch
        self.level._fetch = lambda *a: asked.append(1) or gate.wait(5) and inner(*a)
        self.level.tick(0)
        self.level.tick(ld.FIRST_SECONDS + 1)
        self.level.stop()
        gate.set()
        self.work()
        for second in range(200, 1000, 10):
            self.level.tick(second)
            self.work()
        self.assertEqual((len(asked), self.level.view.at), (1, 0))
        self.now += ld.RETRY + 1
        self.level.tick(1001)
        self.level.tick(1100)
        self.work()
        self.assertEqual(self.level.view.now.level, 5)

    def test_a_phone_that_asks_for_prices_that_are_all_there(self):
        self.s = dataclasses.replace(self.s, lv_skip_drops=False)
        self.look()
        self.ask("10", "20", "30")
        self.assertEqual(self.level.plan(hidden_games.PHONE).unpriced, ())
        self.assertTrue(self.level.action("level_prices", {})["ok"])
        self.desk.join()

    def test_a_goal_with_thousands_of_digits(self):
        self.look()
        self.assertEqual(remote_level.answer(self.level, {"goal": "9" * 5000})["goal"], sl.TOP)


if __name__ == "__main__":
    unittest.main()
