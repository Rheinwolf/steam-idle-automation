"""Free games at Epic, GOG and Prime Gaming (v2.6.4), without asking a store."""
from __future__ import annotations

import datetime as dt
import json
import tempfile
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, folder_merge, folder_move, giveaways as gw, i18n, outlets
from steam_idle.giveaway_desk import GiveawayDesk, message, until_text
from steam_idle.i18n import Translator

texts = i18n.area("giveaways")


def at(text: str) -> float:
    return dt.datetime.fromisoformat(text).replace(tzinfo=dt.timezone.utc).timestamp()


NOW = at("2026-12-25 09:00")


def promo(start: str, end: str, percent: int = 0) -> dict:
    return {"promotionalOffers": [{"startDate": start, "endDate": end, "discountSetting": {
        "discountType": "PERCENTAGE", "discountPercentage": percent}}]}


def epic(*rows: dict) -> str:
    return json.dumps({"data": {"Catalog": {"searchStore": {"elements": list(rows)}}}})


SEA = {"title": "Sea of Stars: Sunset Edition", "id": "b515", "offerType": "OTHERS", "offerMappings": [],
       "productSlug": "sea-of-stars-sunset-edition-c9cf97", "urlSlug": "holidaysale-mysterygame9-2026", "catalogNs": {"mappings": []},
       "promotions": {"promotionalOffers": [promo("2026-12-24T16:00:00.000Z", "2026-12-25T16:00:00.000Z")], "upcomingPromotionalOffers": []}}
MYSTERY = {"title": "Mystery Game 10", "id": "b147", "offerType": "OTHERS", "productSlug": "[]", "urlSlug": "holidaysale-mysterygame10",
           "catalogNs": {"mappings": []}, "offerMappings": [],
           "promotions": {"promotionalOffers": [], "upcomingPromotionalOffers": [promo("2026-12-25T16:00:00.000Z", "2026-12-26T16:00:00.000Z")]}}
SALE = {"title": "Only cheaper", "id": "c1", "offerType": "BASE_GAME", "productSlug": "x",
        "promotions": {"promotionalOffers": [promo("2026-12-24T16:00:00.000Z", "2026-12-30T16:00:00.000Z", 50)]}}
SKIN = {"title": "A hat", "id": "d1", "offerType": "ADD_ON", "catalogNs": {"mappings": [{"pageSlug": "hat-1"}]},
        "promotions": {"promotionalOffers": [promo("2026-12-24T16:00:00.000Z", "2026-12-30T16:00:00.000Z")]}}
NOTHING = {"title": "Nothing", "id": "e1", "promotions": None}
GOG_NONE = json.dumps({"sections": [{"sectionId": "1", "sectionType": "CUSTOM_SECTION"}]})
GOG_SOME = json.dumps({"sections": [{"sectionId": "ab-12", "sectionType": "GIVEAWAY_SECTION"}]})
GOG_GAME = json.dumps({"properties": {"endDate": "2026-12-27T14:00:00+00:00", "product": {"title": "Old Game", "slug": "old_game"}}})


def prime(*lines: str, head: str = "PC:") -> str:
    items = "".join(f'<li class="a"><p><span>{x}</span></p></li>' for x in lines)
    return (f"<html><h2>Update</h2><h3>Cloud</h3><ul><li>Streamed Game (December 1, Cloud)</li></ul><h2><span><b>{head}</b></span></h2>"
            f"<p>In addition</p><ul>{items}</ul><h3>Other</h3><li>Deutsch (DE)</li></html>")


DECEMBER = prime("Bloodshed (December 3, Epic Games Store)", "<i>Rock &amp; Roll</i> (December 31, GOG Code)", "English (US)")
OPTIONS = gw.options_from({})


class Sources:
    """The web: address part -> page or error."""

    def __init__(self, **pages) -> None:
        self.pages = {"freeGames": epic(SEA, MYSTERY, SALE, SKIN, NOTHING), "2f?": GOG_NONE, "sections/": GOG_GAME,
                      "luna-december-2026": DECEMBER, **pages}
        self.asked: list[str] = []

    def __call__(self, url: str) -> str:
        self.asked.append(url)
        for part, page in self.pages.items():
            if part in url:
                if isinstance(page, Exception):
                    raise page
                return page
        raise gw.Missing


class ReadTests(unittest.TestCase):
    def test_epic(self):
        found = {g.name: g for g in gw.parse_epic(epic(SEA, MYSTERY, SALE, SKIN, NOTHING))}
        self.assertEqual(set(found), {SEA["title"], "Mystery Game 10", "A hat"})
        sea = found[SEA["title"]]
        self.assertEqual((sea.start, sea.end), (at("2026-12-24 16:00"), at("2026-12-25 16:00")))
        self.assertEqual(sea.url, "https://store.epicgames.com/p/sea-of-stars-sunset-edition-c9cf97")
        self.assertEqual(found["Mystery Game 10"].url, gw.EPIC_PAGE)
        self.assertTrue(found["A hat"].extra)
        self.assertEqual(found["A hat"].url, "https://store.epicgames.com/p/hat-1")

    def test_epic_addresses(self):
        self.assertEqual(gw._epic_url({"productSlug": "abc/home", "offerType": "BUNDLE"}), "https://store.epicgames.com/bundles/abc")
        for odd in ("../evil", "a b", "", None, "x?y=1"):
            self.assertEqual(gw._epic_url({"productSlug": odd}), gw.EPIC_PAGE)

    def test_changed_pages_are_noticed(self):
        for text in ("<html>", "[]", "{}", '{"data": null}'):
            with self.assertRaises(gw.SourceError) as caught:
                gw.parse_epic(text)
            self.assertEqual(caught.exception.code, gw.CHANGED)
        with self.assertRaises(gw.SourceError):
            gw.gog_section("{}")
        with self.assertRaises(gw.SourceError):
            gw.parse_gog('{"properties": {}}', NOW)
        with self.assertRaises(gw.SourceError):
            gw.parse_prime("<h2>PC</h2><li>Something without a date</li>", 2026, 12)

    def test_gog(self):
        self.assertEqual(gw.look(gw.GOG, OPTIONS, "DE", NOW, get=Sources()), [])
        web = Sources(**{"2f?": GOG_SOME})
        (game,) = gw.look(gw.GOG, OPTIONS, "DE", NOW, get=web)
        self.assertEqual((game.name, game.end, game.url), ("Old Game", at("2026-12-27 14:00"), gw.GOG_PAGE))
        self.assertIn("/sections/ab-12?", web.asked[1])
        self.assertEqual(gw.parse_gog(GOG_GAME, at("2026-12-28 00:00")), [])

    def test_prime(self):
        first, second = gw.parse_prime(DECEMBER, 2026, 12)
        self.assertEqual((first.name, first.start, first.end, first.via), ("Bloodshed", at("2026-12-03 18:00"), 0.0, "Epic Games Store"))
        self.assertEqual((second.name, second.via), ("Rock & Roll", "GOG Code"))
        short = gw.parse_prime(prime("Brigador: Up-Armored (Jan. 15, GOG)", "Late (Dec. 30, GOG)", head="PC"), 2026, 1)
        self.assertEqual([g.start for g in short], [at("2026-01-15 18:00"), at("2025-12-30 18:00")])

    def test_prime_months(self):
        web = Sources(**{"luna-november-2026": prime("Clem (November 24, Epic Games Store)")})
        have = gw.look(gw.PRIME, OPTIONS, "DE", NOW, get=web)
        self.assertEqual({g.name for g in have}, {"Bloodshed", "Rock & Roll", "Clem"})
        web.asked.clear()
        self.assertEqual(len(gw.look(gw.PRIME, OPTIONS, "DE", NOW, have, web)), 3)
        self.assertEqual(len(web.asked), 1)                 # November is known by now
        early = at("2027-01-02 09:00")
        self.assertEqual(len(gw.look(gw.PRIME, OPTIONS, "DE", early, get=web)), 3)      # January is not out yet
        with self.assertRaises(gw.SourceError):
            gw.look(gw.PRIME, OPTIONS, "DE", at("2027-01-12 09:00"), get=web)

    def test_only_the_known_hosts(self):
        for url in ("http://sections.gog.com/x", "https://evil.example/x", "file:///etc/passwd"):
            with mock.patch.object(urllib.request, "build_opener", side_effect=AssertionError), self.assertRaises(gw.SourceError):
                gw.fetch(url)
        with self.assertRaises(urllib.error.HTTPError):
            gw._SameHosts().redirect_request(None, None, 302, "", {}, "https://evil.example/")

    def test_errors_of_the_web(self):
        def answer(exc):
            opener = mock.Mock()
            opener.open.side_effect = exc
            return mock.patch.object(urllib.request, "build_opener", return_value=opener)
        url = gw.EPIC_LIST.format(country="DE")
        for exc, code in ((urllib.error.HTTPError(url, 429, "", {}, None), gw.BUSY), (urllib.error.URLError("x"), gw.NET),
                          (TimeoutError(), gw.NET)):
            with answer(exc), self.assertRaises(gw.SourceError) as caught:
                gw.fetch(url)
            self.assertEqual(caught.exception.code, code)
        with answer(urllib.error.HTTPError(url, 404, "", {}, None)), self.assertRaises(gw.Missing):
            gw.fetch(url)


class OptionTests(unittest.TestCase):
    def test_defaults_match_the_settings(self):
        s = cfg.Settings()
        for key, value in OPTIONS.items():
            self.assertEqual(getattr(s, key), value, key)

    def test_nonsense(self):
        o = gw.options_from({"gw_on": "yes", "gw_hours": 9999, "gw_prime_days": "x", "gw_stores": ["gog", "ea"], "gw_tell": 3,
                             "gw_country": "deu"})
        self.assertEqual((o["gw_on"], o["gw_hours"], o["gw_prime_days"], o["gw_stores"], o["gw_tell"], o["gw_country"]),
                         (True, 168, 34, ["gog"], ["new"], ""))
        self.assertEqual(gw.options_from({"gw_tell": []})["gw_tell"], [])

    def test_texts(self):
        self.assertEqual(set(texts.TEXTS), set(i18n.TEXTS))
        for lang, own in texts.TEXTS.items():
            t = Translator(lang)
            for key in own:
                self.assertTrue(t(key, n=1, soon=1, name="N", date="D", store="S"), (lang, key))
        for code in (gw.NET, gw.BUSY, gw.CHANGED):
            self.assertIn("gw_err_" + code, texts.KEYS)

    def test_neighbours(self):
        self.assertIn("giveaway", outlets.DEFAULT_KINDS)
        self.assertIn("giveaway", cfg.Settings().out_discord_tell)
        self.assertTrue(folder_move._DATA_FILE.fullmatch(gw.STATE_FILE))
        both = folder_merge.merge_json(gw.STATE_FILE, {"stores": {"a": 1}, "done": {"x": 1.0}, "told": {"x": {"new": 1.0}}},
                                       {"stores": {"b": 1}, "done": {"y": 2.0}, "told": {}}, True)
        self.assertEqual(both, {"stores": {"b": 1}, "done": {"x": 1.0, "y": 2.0}, "told": {"x": {"new": 1.0}}})


class DeskTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        self.folder = Path(tmp.name)
        cfg.set_data_dir(self.folder)
        self.s, self.web, self.now = cfg.Settings(gw_country="DE"), Sources(), NOW
        self.logs: list[str] = []
        self.pc: list[tuple] = []
        self.phone: list[tuple] = []
        self.out: list[tuple] = []
        self.ticks = 0.0
        self.desk = self.make()

    def make(self) -> GiveawayDesk:
        self.jobs: list = []
        return GiveawayDesk(lambda: self.s, lambda: Translator("en"), log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                            desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n), out=lambda *n: self.out.append(n),
                            get=self.web, clock=lambda: self.now)

    def turn(self) -> None:
        """One minute of the program, together with the thread that asks the stores."""
        self.ticks += 60
        self.desk.tick(self.ticks)
        if self.desk._thread is not None:
            self.desk._thread.join(10)
        while self.jobs:
            self.jobs.pop(0)()

    def names(self, state: str = gw.NOW) -> list[str]:
        return [r.gift.name for r in self.desk.view.rows if r.state == state]

    def test_first_look(self):
        self.turn()
        self.assertEqual(self.web.asked, [])        # not in the first seconds of the program
        self.turn()
        self.assertEqual(self.names(), ["Sea of Stars: Sunset Edition", "Bloodshed"])
        self.assertEqual(self.names(gw.SOON), ["Mystery Game 10", "Rock & Roll"])
        self.assertEqual(self.desk.view.open, 2)
        self.assertEqual(len(self.pc), 1)
        self.assertNotIn("https://", self.pc[0][1])
        self.assertIn("https://store.epicgames.com/p/sea-of-stars-sunset-edition-c9cf97", self.phone[0][1])
        self.assertIn("Bloodshed: free, end not stated", self.phone[0][1])
        self.assertIn(gw.PRIME_PAGE, self.out[0][1])
        self.assertNotIn("Sea", self.out[0][2])     # the version without names
        asked = len(self.web.asked)
        self.turn()
        self.assertEqual((len(self.pc), len(self.web.asked)), (1, asked))      # neither told nor asked twice
        self.now += 6 * 3600 - 1800                 # still the same games, a new start of the program
        self.desk = self.make()
        self.turn(), self.turn()
        self.assertEqual(len(self.pc), 1)

    def test_an_announced_game_starts(self):
        self.turn(), self.turn()
        self.now = at("2026-12-25 16:01")
        self.turn()
        self.assertEqual(self.names(), ["Bloodshed"])       # what is in the wrapping is not known yet
        self.assertIn("Mystery Game 10", self.names(gw.SOON))
        real = {**MYSTERY, "title": "Real Name", "productSlug": "real",
                "promotions": {"promotionalOffers": [promo("2026-12-25T16:00:00.000Z", "2026-12-26T16:00:00.000Z")]}}
        self.web.pages["freeGames"] = epic(real)
        self.now = at("2026-12-25 16:04")
        self.turn()
        self.assertEqual(self.names(), ["Real Name", "Bloodshed"])
        self.assertIn("Real Name", self.pc[-1][1])
        self.assertNotIn("Mystery", "".join(x for n in self.pc for x in n))

    def test_a_prime_day_needs_no_look(self):
        self.s.gw_stores = ["prime"]
        self.turn(), self.turn()
        self.assertEqual(len(self.pc), 1)
        self.now = at("2026-12-31 18:01")
        self.desk.memory().checked["prime"] = self.now
        self.web.asked.clear()
        self.turn()
        self.assertEqual((self.web.asked, self.pc[-1][1]), ([], "Prime Gaming:\n• Rock & Roll: free, end not stated"))

    def test_ending_and_next(self):
        self.s.gw_tell, self.s.gw_stores, self.s.gw_end_hours = ["ending", "next"], ["epic"], 6
        self.turn(), self.turn()
        self.assertEqual(self.pc[-1][1].count("•"), 1)
        self.assertIn("Mystery Game 10: free from", self.pc[-1][1])
        self.now = at("2026-12-25 10:30")
        self.turn()
        self.assertIn("ends soon", self.pc[-1][1])
        self.assertTrue(self.desk.view.rows[0].ending)
        self.turn()
        self.assertEqual(len(self.pc), 2)

    def test_done_is_never_told(self):
        self.s.gw_tell = ["new", "ending"]
        self.turn(), self.turn()
        key = self.desk.view.rows[0].gift.key
        self.desk.mark([key], True)
        self.assertEqual(self.desk.view.open, 1)
        self.now = at("2026-12-25 12:00")
        self.turn()
        self.assertEqual(len(self.pc), 1)
        self.desk = self.make()
        self.turn()
        self.assertTrue(self.desk.view.rows[0].done)
        self.desk.mark([key], False)
        self.assertFalse(self.desk.view.rows[0].done)

    def test_one_store_fails(self):
        self.turn(), self.turn()
        self.web.pages["freeGames"] = gw.SourceError(gw.NET)
        self.web.pages["2f?"] = "<html>"
        self.now = at("2026-12-25 15:05")
        self.turn()
        self.assertIn("Sea of Stars: Sunset Edition", self.names())     # the last list stays
        self.assertEqual(self.desk.view.errors, (("epic", "net"), ("gog", "changed")))
        logged = len(self.logs)
        self.now += 1800
        self.web.asked.clear()
        self.turn()
        self.assertEqual(self.web.asked, [])
        self.now += 1900
        self.turn()
        self.assertEqual(len([u for u in self.web.asked if "freeGames" in u]), 1)      # an hour later again
        self.assertEqual(len(self.logs), logged)                                       # and said only once
        self.assertEqual(self.names(), ["Bloodshed"])       # over is over, also without an answer

    def test_off(self):
        self.s.gw_on = False
        self.turn(), self.turn()
        self.assertEqual((self.web.asked, self.pc), ([], []))
        self.assertTrue(self.desk.start())          # by hand it still works
        self.desk._thread.join(10)
        self.jobs.pop(0)()
        self.assertEqual(self.desk.view.open, 2)
        self.assertIn("2 free now, 2 announced", self.logs[-1])

    def test_choices(self):
        self.s.gw_extras, self.s.gw_upcoming, self.s.gw_stores = True, False, ["epic"]
        self.s.gw_desktop = self.s.gw_phone = False
        self.turn(), self.turn()
        self.assertEqual(self.names(), ["Sea of Stars: Sunset Edition", "A hat"])
        self.assertEqual(self.names(gw.SOON), [])
        self.assertEqual((self.pc, self.phone, len(self.out)), ([], [], 1))
        self.assertTrue(all("freeGames" in u and "country=DE" in u for u in self.web.asked))

    def test_damaged_file(self):
        (self.folder / gw.STATE_FILE).write_text(json.dumps(
            {"stores": {"epic": {"gifts": [{"key": "epic:1", "name": "X", "url": "https://evil.example"}, 5], "checked": "x"}, "gog": 7},
             "told": [1], "done": {"a": "b"}}), encoding="utf-8")
        m = gw.Memory(self.folder / gw.STATE_FILE)
        self.assertEqual(m.gifts["epic"][0].url, gw.EPIC_PAGE)

    def test_long_message(self):
        news = [(gw.NEW, gw.Gift(f"prime:{i}", gw.PRIME, f"Game {i}", 1.0)) for i in range(20)]
        text = message(Translator("en"), news, False)
        self.assertEqual(len(text.splitlines()), 10)
        self.assertIn("and 12 more", text)

    def test_until(self):
        t = Translator("en")
        g = gw.Gift("prime:1", gw.PRIME, "G", NOW)
        self.assertEqual(until_text(t, gw.Row(g, gw.NOW)), "end not stated")
        self.assertEqual(until_text(t, gw.Row(g, gw.SOON)), "from 2026-12-25")


if __name__ == "__main__":
    unittest.main()
