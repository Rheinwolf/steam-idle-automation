"""v2.9.2: the own place day by day, and the next ones below the named players."""
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle import rank_hunter as rh, rank_list, rank_places as rp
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
        now = look(5, 10656, 8685)
        p = rp.places([now], now, "country", BEST, 700, "day", 0, 2)
        ladder = rh.Ladder(at=1, players=tuple(rh.Player(str(i), "x", h) for i, h in enumerate(BEST)))
        self.assertIn("100", words.places_note(p, ladder, str))
        self.assertTrue(words.places_note(p, None, str).startswith(TEXTS["de"]["rk_place_estimated"]))


class ListTest(unittest.TestCase):
    """v3.0.1: places and goals in one list."""

    def report(self, total=10656.0, own=10656.0, place=8685, limit=None, best=BEST, **opts):
        ladder = rh.Ladder(at=T0, hours=own, country=place, area="country", players=tuple(rh.Player(str(i), f"P{i + 1}", h) for i, h in enumerate(best)))
        opts = rh.normalize_options({"rank_ladder": True, "rank_goals": "20000; 40000; Friend = 90000", "rank_ladder_rows": 2,
                                     "rank_place_step": 1000, "rank_place_rows": 9, **opts})
        return rh.report(total, rh.Pace(700.0, "measured", 24), opts, limit, ladder=ladder)

    def test_every_row_has_its_place_and_its_hours(self):
        rows = rank_list.rows(self.report())
        self.assertEqual([x.hours for x in rows], sorted(x.hours for x in rows))
        places = [x.place for x in rows]
        self.assertEqual(places, sorted(places, reverse=True))              # more hours, better place
        self.assertTrue(all(x.place and x.ahead == 8685 - x.place for x in rows))
        self.assertEqual(sum(x.place == 1 for x in rows if not x.goal), 1)  # the first place is not there twice
        for x in rows:
            self.assertAlmostEqual(x.hours - 10656, x.missing)
            self.assertAlmostEqual(x.days, x.missing / 700)
        goal = next(x for x in rows if x.hours == 40000)
        self.assertEqual(goal.place, 1 + sum(h > 40000 for h in BEST))
        self.assertEqual([x.player for x in rows if x.player][:2], ["P100", "P99"])

    def test_line_read_both_ways(self):
        p = self.report().places
        for spot in p.spots:
            if spot.place > 100:
                self.assertAlmostEqual(p.place_after(spot.hours), spot.place, delta=1)
        now, then = look(5, 14550, 1742), look(4, 13900, 1790)              # a climb that took more than the line says
        spots = rp.places([then, now], now, "country", BEST, 700, "day", 100, 17).spots
        hours = [x.hours for x in spots]
        self.assertEqual(hours, sorted(set(hours)))                         # every place takes more than the one below it
        self.assertEqual(rp.Places("world", 5, {}).place_after(10), 0)

    def test_the_ladder_knows_fewer_hours(self):
        rows = rank_list.rows(self.report(total=15430.0))
        places = [x.place for x in rows]
        self.assertEqual(places, sorted(places, reverse=True))
        self.assertTrue(all(x.missing > 0 for x in rows))

    def test_without_places_and_without_names(self):
        plain = rh.report(100, rh.Pace(0.0), rh.normalize_options({"rank_goals": "200"}), limit=150)
        board = Words(Translator("de")).list(plain, str)
        self.assertEqual((board.head[0], board.lines, board.beyond, board.hours), ("Stunden", (("200 h", "100 h", TEXTS["de"]["rk_never"], "–"),), {0}, 0))
        rows = rank_list.rows(self.report(best=()))
        self.assertEqual({(x.place, x.hours) for x in rows if x.goal}, {(0, 20000.0), (0, 40000.0), (0, 90000.0)})
        self.assertIsNone(rows[-1].hours)                                   # nothing to calculate with: at the end
        self.assertEqual(Words(Translator("de")).list(rh.report(100, rh.Pace(), rh.normalize_options({"rank_goals": ""})), str).lines, ())

    def test_text(self):
        board = Words(Translator("de")).list(self.report(limit=50000), lambda d: f"in {d}")
        self.assertEqual(board.head[:3], ("Platz", "Stunden", "Plätze bis dahin"))
        line = next(x for x in board.lines if x[1] == "20.000 h")
        self.assertRegex(line[0], r"^≈ #[\d.]+$")
        self.assertEqual((line[3], line[5]), ("9.344 h", "in 13"))
        self.assertIn("Friend (90.000 h)", [x[1] for x in board.lines])
        self.assertIn("#100  P100", [x[0] for x in board.lines])
        self.assertEqual({board.lines[i][1] for i in board.goals}, {"20.000 h", "40.000 h", "Friend (90.000 h)"})
        self.assertTrue(board.beyond)
        self.assertNotIn(board.lines.index(line), board.beyond)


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

    def test_a_refused_refresh_is_never_in_the_way(self):
        asked = []

        def refresh(path, _key):
            asked.append(path)
            raise rh.LadderError("throttled")

        self.assertEqual(rh.fetch_ladder(KEY, SID, "world", None, lambda _p, _k: {}, T0, refresh).at, T0)
        self.assertEqual(asked, [f"/profile/{SID}/"])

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
