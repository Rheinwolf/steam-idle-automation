"""The catch-up calculator for the playtime ranking of one game."""
import sys
import unittest
from pathlib import Path

from steam_idle import chase
from steam_idle.config import Settings

ROOT = Path(__file__).resolve().parent.parent
DAY = 86400
NOW = 1_798_000_000
ME, FRIEND = "76561198000000001", "76561198000000002"
OPTS = chase.options_from({})


def rival(hours, name="", log=None, **more):
    return {"name": name, "id": "", "day": None, "weeks": None, "log": log or [[NOW, hours]], **more}


class TypingTest(unittest.TestCase):
    def test_hours_in_every_spelling(self):
        for text, hours in (("17.268", 17268), ("17,268 h", 17268), ("17 268", 17268), ("17268", 17268), ("17.268,5", 17268.5), ("17,268.25", 17268.25),
                            ("12,5", 12.5), ("17k", 17000), ("1.5k", 1500), ("1.234.567", None), ("999.999", 999999)):
            self.assertEqual(chase.hours_of(text), hours, text)
        for text in ("", "abc", "0", "-5", "1.2.3", "12345678901", "h", "1e5", "１２"):
            self.assertIsNone(chase.hours_of(text), text)

    def test_links_to_profiles(self):
        for text, want in ((FRIEND, FRIEND), (f"https://steamcommunity.com/profiles/{FRIEND}/", FRIEND), (f"https://steamladder.com/profile/{FRIEND}/", FRIEND),
                           (f"https://steamladder.com/de/profile/{FRIEND}", FRIEND), ("https://steamcommunity.com/id/gabe_n-1/games", "gabe_n-1"),
                           ("https://steamcommunity.com/profiles/123", ""), ("https://example.org/id/x1", ""), ("gabe", "")):
            self.assertEqual(chase.profile_of(text), want, text)

    def test_several_at_once(self):
        good, bad = chase.parse(f"Place 1 = 17.268; 13666\n Friend = https://steamcommunity.com/id/some1 ;; what?; {FRIEND}")
        self.assertEqual(good, [chase.Entry("Place 1", 17268.0), chase.Entry("", 13666.0), chase.Entry("Friend", None, "some1"), chase.Entry("", None, FRIEND)])
        self.assertEqual(bad, ["what?"])

    def test_a_link_with_an_equals_sign(self):
        """v3.1.9: copied out of the browser with the language at its end."""
        link = "https://steamcommunity.com/id/some1?l=german"
        self.assertEqual(chase.parse(f"{link}; Friend = {link}; https://steamcommunity.com/profiles/{FRIEND}/?xml=1"),
                         ([chase.Entry("", None, "some1"), chase.Entry("Friend", None, "some1"), chase.Entry("", None, FRIEND)], []))


class ReadingsTest(unittest.TestCase):
    def test_the_same_name_gets_another_reading(self):
        rows = chase.noted([], {"name": "Place 1", "hours": 100.0}, NOW)
        rows = chase.noted(rows, {"name": "place 1", "hours": 148.0}, NOW + 4 * DAY)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["log"], [[NOW, 100.0], [NOW + 4 * DAY, 148.0]])
        self.assertEqual(chase.speed_of(rows[0]), (12.0, "measured"))

    def test_bare_numbers_stay_apart_and_do_not_double(self):
        rows = []
        for hours in (100.0, 200.0, 100.0):
            rows = chase.noted(rows, {"name": "", "hours": hours}, NOW)
        self.assertEqual([r["log"][-1][1] for r in rows], [100.0, 200.0])

    def test_a_profile_is_known_by_its_number(self):
        rows = chase.noted([], {"name": "A", "id": FRIEND, "hours": 10.0, "weeks": 3.0}, NOW)
        rows = chase.noted(rows, {"name": "", "id": FRIEND, "hours": 11.0, "weeks": 4.0}, NOW + 60)
        self.assertEqual((len(rows), rows[0]["name"], rows[0]["weeks"]), (1, "A", 4.0))
        self.assertEqual(len(chase.noted(rows, {"name": "A", "id": ME, "hours": 11.0}, NOW)), 2)

    def test_no_speed_out_of_minutes(self):
        log = []
        for minute in range(5):
            log = chase.add_reading(log, NOW + 60 * minute, 100 + minute)
        self.assertEqual(log, [[NOW, 100], [NOW + 240, 104]])
        self.assertEqual(chase.measured(log), (None, 0.0))
        self.assertEqual(chase.measured([[NOW, 100.0]])[0], None)

    def test_a_speed_is_possible(self):
        self.assertEqual(chase.measured([[NOW, 100], [NOW + DAY, 900]])[0], 24.0)
        self.assertEqual(chase.measured([[NOW, 100], [NOW + DAY, 50]])[0], 0.0)
        old = [[NOW - 90 * DAY, 0], [NOW, 100], [NOW + 10 * DAY, 150]]
        self.assertEqual(chase.measured(old)[0], 5.0)      # only the last month counts

    def test_which_source_counts(self):
        two_days, ten_days = [[NOW, 100], [NOW + 2 * DAY, 120]], [[NOW, 100], [NOW + 10 * DAY, 150]]
        self.assertEqual(chase.speed_of(rival(0, log=two_days, weeks=3.0)), (3.0, "weeks"))
        self.assertEqual(chase.speed_of(rival(0, log=ten_days, weeks=3.0)), (5.0, "measured"))
        self.assertEqual(chase.speed_of(rival(0, log=ten_days, weeks=3.0, day=0.0)), (0.0, "own"))
        self.assertEqual(chase.speed_of(rival(5)), (None, ""))


class CatchTest(unittest.TestCase):
    def test_first_place_in_buckshot_roulette(self):
        """The question this was built for: 1,200 hours against 17,268."""
        line, = chase.lines([rival(17268, "Place 1", day=6.0)], 1200, 24, {**OPTS, "chase_lead": 0}, NOW)
        self.assertAlmostEqual(line.outcomes["still"].days, 16068 / 24)
        self.assertAlmostEqual(line.outcomes["same"].days, 16068 / 18)
        self.assertEqual(line.outcomes["nonstop"], chase.Outcome(chase.KEEPS))
        self.assertEqual(line.gap, 16068)

    def test_never(self):
        self.assertEqual(chase.catch(10, 5, 100, 6).kind, chase.GROWS)
        self.assertEqual(chase.catch(10, 0, 100, 0).kind, chase.KEEPS)
        self.assertEqual(chase.catch(10, 24, 100, None).kind, chase.UNKNOWN)

    def test_the_lead(self):
        self.assertEqual(chase.catch(100, 24, 100, 0, 0).kind, chase.PASSED)
        self.assertEqual(chase.catch(100, 24, 100, 0, 12), chase.Outcome(chase.REACHED, 0.5))

    def test_an_old_reading_moved_on(self):
        line, = chase.lines([rival(1000, day=12.0)], 1000, 24, {**OPTS, "chase_lead": 0}, NOW + 10 * DAY)
        self.assertEqual(line.outcomes["still"].kind, chase.PASSED)
        self.assertAlmostEqual(line.outcomes["same"].days, 120 / 12)

    def test_order(self):
        rows = [rival(100, "a", day=23.0), rival(300, "b", day=0.0), rival(200, "c")]
        self.assertEqual([x.name for x in chase.lines(rows, 50, 24, OPTS, NOW)], ["b", "c", "a"])
        self.assertEqual([x.name for x in chase.lines(rows, 50, 24, {**OPTS, "chase_sort": "soon"}, NOW)], ["c", "b", "a"])

    def test_my_own_pace(self):
        self.assertEqual(chase.own_pace(OPTS, 0), 24)
        self.assertEqual(chase.own_pace({**OPTS, "chase_pace": "weeks"}, 14 * 60 * 5), 5)
        self.assertEqual(chase.own_pace({**OPTS, "chase_pace": "weeks"}, 99999), 24)
        self.assertEqual(chase.own_pace({**OPTS, "chase_pace": "own", "chase_pace_hours": 8}, 0), 8)


class SavedTest(unittest.TestCase):
    def test_settings_have_the_same_defaults(self):
        self.assertEqual(chase.options_from(Settings()), {**chase.DEFAULTS, "chase_rivals": {}})

    def test_broken_values(self):
        got = chase.options_from({"chase_pace": "warp", "chase_pace_hours": 99, "chase_lead": "x", "chase_still": 1, "chase_refresh_hours": float("nan"),
                                  "chase_rivals": {"10": [rival(5), "no", {"log": []}, {"log": [[NOW, float("inf")], [NOW, True], [NOW]]}], "x": [rival(5)], "11": None}})
        self.assertEqual((got["chase_pace"], got["chase_pace_hours"], got["chase_lead"], got["chase_still"], got["chase_refresh_hours"]), ("nonstop", 24, 1, True, 12))
        self.assertEqual(got["chase_rivals"], {"10": [rival(5.0)]})

    def test_due(self):
        rows = [rival(5, id=FRIEND), rival(6)]
        self.assertEqual(chase.due(rows, OPTS, NOW + 3600), [])
        self.assertEqual(chase.due(rows, OPTS, NOW + 13 * 3600), rows[:1])
        self.assertEqual(chase.due(rows, {**OPTS, "chase_refresh_hours": 0}, NOW + 99 * DAY), [])


class SteamTest(unittest.TestCase):
    def ask(self, *answers, profile=FRIEND, key="k"):
        self.sent, left = [], list(answers)

        def get(url, params):
            self.sent.append((url, dict(params)))
            return left.pop(0)
        return chase.ask_steam(key, profile, 10, get)

    def code(self, *answers, **more):
        with self.assertRaises(chase.NoAnswer) as caught:
            self.ask(*answers, **more)
        return caught.exception.code

    def test_hours_and_pace(self):
        got = self.ask({"game_count": 1, "games": [{"appid": 10, "playtime_forever": 6000, "playtime_2weeks": 1680}]})
        self.assertEqual(got, {"id": FRIEND, "hours": 100.0, "weeks": 2.0})
        self.assertEqual(self.sent[0][1]["appids_filter[0]"], 10)

    def test_a_custom_name(self):
        got = self.ask({"steamid": FRIEND, "success": 1}, {"games": [{"appid": 10, "playtime_forever": 60}]}, profile="some1")
        self.assertEqual((got["id"], got["weeks"]), (FRIEND, 0.0))

    def test_what_goes_wrong(self):
        self.assertEqual(self.code(key=" "), "key")
        self.assertEqual(self.code({"success": 42}, profile="nobody"), "name")
        self.assertEqual(self.code({}), "hidden")
        self.assertEqual(self.code({"game_count": 0}), "game")
        self.assertEqual(self.code({"game_count": 1, "games": [{"appid": 10, "playtime_forever": 0}]}), "hidden")


class TextsTest(unittest.TestCase):
    def test_the_phones_have_the_same_words(self):
        sys.path.insert(0, str(ROOT / "packaging"))
        self.addCleanup(sys.path.remove, str(ROOT / "packaging"))
        import chase_l10n
        for path in chase_l10n.PHONE.glob("*.tsv"):
            have = path.read_text(encoding="utf-8").splitlines()
            self.assertEqual([row for row in chase_l10n.rows(path.stem) if row not in have], [], path.name)


if __name__ == "__main__":
    unittest.main()
