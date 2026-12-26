"""v2.9.2: the own place day by day, and the next ones below the named players."""
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle import rank_hunter as rh, rank_places as rp
from steam_idle.i18n import TEXTS, Translator
from steam_idle.rank_words import Words
from test_rank_hunter import KEY, SID

DAY = 86400
T0 = 1798000000
BEST = [100000.0 - 700 * i for i in range(100)]     # the hundredth has 30,700 h


def look(day, hours, country):
    return rp.Look(T0 + day * DAY, hours, country * 20, country * 8, country)


class PlacesTest(unittest.TestCase):
    def test_next_places(self):
        for place, step in ((202410, 2000), (8685, 50), (740, 5), (99, 1), (2, 1)):
            self.assertEqual(rp.auto_step(place), step, place)
        self.assertEqual(rp.next_places(8685, 0, 3), [8650, 8600, 8550])
        self.assertEqual(rp.next_places(8685, 1, 3), [8684, 8683, 8682])
        self.assertEqual(rp.next_places(8700, 100, 2), [8600, 8500])        # the own place is not a goal
        self.assertEqual(rp.next_places(120, 50, 5), [100, 50, 1])
        self.assertEqual(rp.next_places(1, 0, 5), [])
        self.assertEqual(rp.next_places(8685, 0, 0), [])

    def test_gain_compares_with_the_right_day(self):
        now = look(10, 500, 8553)
        looks = [look(0, 100, 9000), look(3, 250, 8800), look(9, 460, 8685), look(9.9, 495, 8560), now]
        self.assertEqual(rp.gain(looks, now, "day", "country"), rp.Gain(132, look(9, 0, 1).at))
        self.assertEqual(rp.gain(looks, now, "week", "country"), rp.Gain(247, look(3, 0, 1).at))
        self.assertEqual(rp.gain(looks, now, "start", "world"), rp.Gain(447 * 20, T0))
        self.assertEqual(rp.gain([look(0, 1, 8000), now], now, "day", "country").places, -553)
        self.assertIsNone(rp.gain([look(9.9, 495, 8560), now], now, "day", "country"))      # the same day tells nothing
        self.assertIsNone(rp.gain([], now, "day", "country"))

    def test_looks_are_thinned_out(self):
        looks = []
        for i in range(30 * 4):
            looks = rp.add_look(looks, look(i / 4, 100 + i, 9000 - i))
        self.assertLess(len(looks), 30 + 4 * rp.FINE_DAYS + 2)
        self.assertEqual(looks[0], look(0, 100, 9000))
        self.assertEqual(rp.add_look(looks, rp.Look(looks[-1].at + 9, *[getattr(looks[-1], k) for k in ("hours", *rp.FIELDS)])), looks)

    def test_estimate_and_measured_climb(self):
        now = look(5, 10656, 8685)
        p = rp.places([now], now, "country", BEST, 700, "day", 0, 5)
        self.assertEqual((p.place, p.measured, p.gains), (8685, 0.0, {}))
        hours = [s.hours for s in p.spots]
        self.assertEqual([s.ahead for s in p.spots], [35, 85, 135, 185, 235])
        self.assertEqual(hours, sorted(hours))
        self.assertTrue(0 < hours[0] < 50)
        self.assertAlmostEqual(p.spots[0].days, hours[0] / 700)
        then = look(4, 9956, 8885)                                          # 700 h brought 200 places
        p = rp.places([then, now], now, "country", BEST, 1, "day", 0, 5)
        self.assertEqual((p.measured, p.gains["country"].places), (then.at, 200))
        self.assertAlmostEqual(p.spots[3].days, 185 / 200, delta=0.1)       # the same climb takes about as long again
        p = rp.places([then, now], now, "country", [], 1, "day", 0, 1)      # nobody named: straight on
        self.assertAlmostEqual(p.spots[0].hours, 35 * 3.5)

    def test_edges(self):
        self.assertIsNone(rp.places([], rp.Look(1, 5), "country", BEST, 1, "day", 0, 5))
        now = look(5, 40000, 88)                                            # among the named ones
        self.assertEqual(rp.places([now], now, "country", BEST, 0, "day", 0, 1).spots, (rp.Spot(87, 1, 0.0, None),))
        now = look(5, 30000, 130)
        p = rp.places([now], now, "country", BEST, 10, "day", 1, 40)
        self.assertTrue(all(s.hours <= 700 for s in p.spots if s.place >= 100))
        self.assertAlmostEqual(p.spots[-1].hours, BEST[89] - 30000)
        now = look(5, 0, 8685)
        self.assertEqual(rp.places([now], now, "country", BEST, 10, "day", 0, 1).spots, (rp.Spot(8650, 35, None, None),))

    def test_words(self):
        words = Words(Translator("de"))
        self.assertEqual(words.gain(None, str), "")
        self.assertIn("132", words.gain(rp.Gain(132, 5), str))
        self.assertIn("▼ 3", words.gain(rp.Gain(-3, 5), str))
        self.assertEqual(words.places(None, str), [])
        now = look(5, 10656, 8685)
        p = rp.places([now], now, "country", BEST, 700, "day", 0, 2)
        rows = words.places(p, lambda d: f"in {d}")
        self.assertEqual((len(rows), rows[1][0], rows[1][1], rows[1][4]), (3, "#8.650", "35", "in 0"))
        ladder = rh.Ladder(at=1, players=tuple(rh.Player(str(i), "x", h) for i, h in enumerate(BEST)))
        self.assertIn("100", words.places_note(p, ladder, str))
        self.assertTrue(words.places_note(p, None, str).startswith(TEXTS["de"]["rk_place_estimated"]))


class KeepTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / rh.FILE
        self.keeper = rh.Keeper(lambda: self.path)

    def test_history_starts_with_the_answer_of_an_older_version(self):
        self.keeper.save_ladder(SID, rh.Ladder(at=T0, hours=10, world=900, country=90))
        data = json.loads(self.path.read_text(encoding="utf-8"))
        del data[SID]["places"]
        self.path.write_text(json.dumps(data), encoding="utf-8")
        keeper = rh.Keeper(lambda: self.path)
        keeper.save_ladder(SID, rh.Ladder(at=T0 + DAY, hours=20, world=800, country=80))
        self.assertEqual(rh.Keeper(lambda: self.path).looks(SID), [rp.Look(T0, 10, 900, 0, 90), rp.Look(T0 + DAY, 20, 800, 0, 80)])
        keeper.save_ladder(SID, rh.Ladder(at=T0 + 2 * DAY))                 # an answer without a place is not a look
        self.assertEqual(len(keeper.looks(SID)), 2)

    def test_broken_rows_are_left_out(self):
        self.path.write_text(json.dumps({SID: {"places": {"x": [1, 2, 3, 4], "5": None, "6": [1], "7": [1, 2, 3, 4]}}}), encoding="utf-8")
        self.assertEqual(rh.Keeper(lambda: self.path).looks(SID), [rp.Look(7, 1, 2, 3, 4)])

    def test_refresh_only_every_four_hours_and_never_in_the_way(self):
        asked = []

        def refresh(path, _key):
            asked.append(path)
            raise rh.LadderError("throttled")

        def fetch(last_at):
            return rh.fetch_ladder(KEY, SID, "world", rh.Ladder(at=last_at) if last_at else None, lambda _p, _k: {}, T0, refresh)
        self.assertEqual(fetch(0).at, T0)
        fetch(T0 - 3600)
        self.assertEqual(asked, [f"/profile/{SID}/"])
        fetch(T0 - 5 * 3600)
        self.assertEqual(len(asked), 2)

    def test_report(self):
        opts = rh.normalize_options({"rank_ladder": True})
        ladder = rh.Ladder(at=T0, hours=10656, world=202410, country=8685, area="country",
                           players=tuple(rh.Player(str(i), "x", h) for i, h in enumerate(BEST)))
        pace = rh.Pace(700.0, "measured", 24)
        p = rh.report(15000, pace, opts, ladder=ladder).places
        self.assertEqual((p.area, len(p.spots), p.spots[0].place), ("country", 5, 8650))
        p = rh.report(15000, pace, {**opts, "rank_ladder_area": "world"}, ladder=ladder).places    # its list is not there yet
        self.assertEqual((p.area, p.spots[0].hours), ("world", None))
        self.assertEqual(rh.report(15000, pace, {**opts, "rank_places": False}, ladder=ladder).places.spots, ())
        self.assertIsNone(rh.report(15000, pace, rh.normalize_options({}), ladder=ladder).places)


if __name__ == "__main__":
    unittest.main()
