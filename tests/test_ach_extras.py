"""Achievement extras (v4.0.8): shared rules, reading from Steam, cache and the Qt windows."""
import datetime as dt
import importlib.util
import json
import os
import struct
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import ach_extras as ax, cache_manager as cm, cache_store, config as cfg
from steam_idle.config import Settings
from steam_idle.library import STEAMID64_BASE, Game

SHARED = json.loads((Path(__file__).parent / "fixtures/shared/ach_extras.json").read_text(encoding="utf-8"))
SID = str(STEAMID64_BASE + 77)
RATES = {"achievementpercentages": {"achievements": [{"name": "a", "percent": "80"}, {"name": "b", "percent": 10}]}}
OWN = {"playerstats": {"success": True, "achievements": [{"apiname": "a", "achieved": 1, "unlocktime": 1_700_000_000},
                                                          {"apiname": "b", "achieved": 0, "unlocktime": 0}]}}


def options(**kw):
    return ax.normalize_options({"ach_scan_delay_ms": 0, **kw})


def game(appid, got, total, name="", kind="game"):
    return Game(appid, name or f"G{appid}", achievements_unlocked=got, achievements_total=total, kind=kind)


class SharedRulesTest(unittest.TestCase):
    def test_options(self):
        self.assertEqual(SHARED["defaults"], ax.DEFAULTS)
        for case in SHARED["options"]:
            got = ax.normalize_options(case["in"])
            self.assertEqual({k: got[k] for k in case["out"]}, case["out"])
        self.assertEqual(ax.options_from(Settings()), ax.DEFAULTS)

    def test_rating(self):
        for case in SHARED["rate"]:
            c = ax.rate_game(1, "G", case["unlocked"], case["total"], case["rates"], case["own"],
                             ax.normalize_options(case["options"]), case["hours"])
            want = case["result"]
            if want is None:
                self.assertIsNone(c)
                continue
            for key, value in want.items():
                got = getattr(c, key)
                if isinstance(value, float):
                    self.assertAlmostEqual(got, value, 5, f"{key} in {case}")
                else:
                    self.assertEqual(got, value, f"{key} in {case}")

    def test_guides(self):
        for c in SHARED["guide"]:
            self.assertEqual(ax.guide_url(c["appid"], c["game"], c["achievement"], ax.normalize_options(c["options"])),
                             c["url"])

    def test_history(self):
        for c in SHARED["history"]:
            days = {dt.date.fromisoformat(k): v for k, v in c["days"].items()}
            h = ax.history(days, c["undated"], ax.normalize_options(c["options"]), dt.date.fromisoformat(c["today"]))
            self.assertEqual([[d.isoformat(), n] for d, n in h.bars], c["bars"])
            self.assertEqual(None if h.best is None else [h.best[0].isoformat(), h.best[1]], c["best"])
            for key in ("total", "everything", "active_days", "streak", "longest"):
                self.assertEqual(getattr(h, key), c[key], key)
        for amount, peak, log, share in SHARED["bar"]:
            self.assertAlmostEqual(ax.bar_share(amount, peak, log), share, 5)


class ListTest(unittest.TestCase):
    def setUp(self):
        self.cache = ax.ExtrasCache(None)
        self.cache.put_rates(1, {"a": 90.0, "b": 80.0}, 1)
        self.cache.put_rates(2, {"a": 90.0, "b": 1.0}, 1)
        self.cache.put_rates(3, {"a": 50.0, "b": 40.0, "c": 30.0}, 1)
        self.games = [game(2, 1, 2), game(1, 1, 2), game(3, 0, 3, kind="free"), game(4, 0, 5), game(5, 2, 2)]

    def ids(self, **kw):
        extra = {k: kw.pop(k) for k in ("excluded", "limited", "hours") if k in kw}
        return [c.appid for c in ax.quickest(self.games, self.cache, SID, options(**kw), **extra)]

    def test_order_and_filters(self):
        self.assertEqual(self.ids(), [1, 3, 2])                         # 4 has no rates yet, 5 is finished
        self.assertEqual(self.ids(ach_fast_sort="hours", hours={2: 3.0, 3: 9.0}), [2, 3, 1])
        self.assertEqual(self.ids(ach_fast_only_started=True), [1, 2])
        self.assertEqual(self.ids(ach_fast_free_games=False), [1, 2])
        self.assertEqual(self.ids(ach_fast_max_open=1), [1, 2])
        self.assertEqual(self.ids(ach_fast_min_rate=5), [1, 3])
        self.assertEqual(self.ids(ach_fast_min_progress=50), [1, 2])
        self.assertEqual(self.ids(excluded=[1], limited=[3]), [1, 3, 2])
        self.assertEqual(self.ids(excluded=[1], limited=[3], ach_fast_hide_excluded=True, ach_fast_hide_limited=True),
                         [2])

    def test_real_hours_come_from_the_playthrough_times(self):
        from steam_idle import beat_times as bt
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "CACHE_DIR", Path(tmp)):
            self.assertEqual(ax.known_hours(), {})
            bt.save_cache(Path(tmp) / bt.CACHE_FILE_NAME, {1: bt.BeatTime(5, 8, 12.5), 2: bt.BeatTime(main=3)})
            self.assertEqual(ax.known_hours(), {1: 12.5})
            cache_store.close_all()

    def test_days(self):
        noon = dt.datetime(2026, 1, 2, 12).timestamp()
        days, undated = ax.count_days({1: {"a": int(noon), "b": int(noon) + 60, "c": 0}, 2: {"a": 2 ** 62}})
        self.assertEqual((days, undated), ({dt.date(2026, 1, 2): 2}, 2))


class ScanTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)      # Windows deletes no open file
        self.dir = Path(tmp.name)
        self.path = self.dir / ax.CACHE_FILE
        self.asked = []

    def steam(self, url):
        self.asked.append(url)
        return OWN if "GetPlayerAchievements" in url else RATES

    def test_only_missing_things_are_asked(self):
        cache, games = ax.ExtrasCache(self.path), [game(1, 1, 2), game(2, 0, 2), game(3, 2, 2), game(4, 0, 0)]
        steps = []
        result = ax.scan(games, cache, SID, "K" * 32, None, options(), lambda *a: steps.append(a), get=self.steam)
        self.assertEqual((result.asked, result.failed, result.error), (3, 0, ""))
        self.assertEqual(len(self.asked), 4)                            # rates of 1 and 2, own times of 1 and 3
        self.assertEqual(steps[-1], (3, 3))
        again = ax.ExtrasCache(self.path)                               # everything survived on disk
        self.assertEqual(again.times_of(SID)[1], {"a": 1_700_000_000})
        self.assertEqual(again.times_of("1"), {})
        self.asked.clear()
        self.assertEqual(ax.scan(games, again, SID, "K" * 32, None, options(), get=self.steam).asked, 0)
        games[0] = game(1, 2, 3)                                          # one more: ask for the times, not the rates
        ax.scan(games, again, SID, "K" * 32, None, options(), get=self.steam)
        self.assertEqual(["GetPlayer" in u for u in self.asked], [True])

    def test_errors_never_show_the_key(self):
        with mock.patch("urllib.request.urlopen", side_effect=OSError("https://x/?key=SECRET")):
            with self.assertRaises(ax.SourceError) as caught:
                ax.fetch_own_times("SECRET", SID, 1)
        self.assertNotIn("SECRET", repr(caught.exception) + str(caught.exception.__context__ and caught.exception))
        self.assertTrue(caught.exception.__suppress_context__)

    def test_gives_up_after_many_failures(self):
        def broken(_url):
            raise ax.SourceError("private")
        games = [game(i, 1, 1) for i in range(1, 40)]
        result = ax.scan(games, ax.ExtrasCache(None), SID, "K" * 32, None,
                         options(ach_scan_parallel=1, ach_chart_source="web"), get=broken)
        self.assertEqual((result.error, result.failed), ("private", ax.GIVE_UP_AFTER))

    def test_steams_own_files(self):
        def sub(name, body):
            return b"\0" + name.encode() + b"\0" + body + b"\x08"

        def text(name, value):
            return b"\1" + name.encode() + b"\0" + value.encode() + b"\0"

        def num(name, value):
            return b"\2" + name.encode() + b"\0" + struct.pack("<I", value)
        schema = sub("9", sub("stats", sub("1", sub("bits", sub("0", text("name", "WIN")) + sub("1", text("name", "LOSE"))
                                                    + sub("2", text("name", "OLD")))))) + b"\x08"
        user = sub("cache", sub("1", num("data", 0b101) + sub("AchievementTimes", num("0", 1_700_000_000)))) + b"\x08"
        folder = self.dir / "appcache" / "stats"
        folder.mkdir(parents=True)
        (folder / "UserGameStatsSchema_9.bin").write_bytes(schema)
        (folder / "UserGameStats_77_9.bin").write_bytes(user)
        self.assertEqual(ax.read_local_times(self.dir, SID, 9), {"WIN": 1_700_000_000, "OLD": 0})
        self.assertIsNone(ax.read_local_times(self.dir, SID, 10))
        cache = ax.ExtrasCache(None)
        ax.scan([game(9, 2, 3)], cache, SID, "", self.dir, options(), get=self.steam)
        self.assertEqual(cache.times_of(SID)[9]["WIN"], 1_700_000_000)
        self.assertTrue(all("GetPlayer" not in u for u in self.asked))

    def test_a_deleted_cache_does_not_come_back(self):
        runner, gate = ax.Runner(lambda: self.path), threading.Event()

        def slow(_url):
            gate.wait(5)
            return RATES
        with mock.patch.object(ax, "_get_json", slow), \
                mock.patch.object(ax, "scan", lambda *a, _s=ax.scan: _s(*a, get=slow)):
            self.assertTrue(runner.start([game(1, 0, 2)], SID, "", None, options()))
            self.assertFalse(runner.start([], SID, "", None, options()))
            runner.cache()
            runner.forget()
            gate.set()
            end = time.monotonic() + 5
            while runner.running and time.monotonic() < end:
                time.sleep(0.01)
        self.assertFalse(runner.running)
        self.assertEqual(runner.cache().rates, {})

    def test_listed_in_the_cache_centre(self):
        doc = ax.CACHE_FILE[:-5]
        self.assertIn(doc, cm.CACHES)
        self.assertIn(doc, cm.ON_DEMAND)
        self.assertEqual(cm.ACTION[doc], cm.ACTION_EMPTY)


HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtExtrasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import extras_view, window as qw
        self.ev = extras_view
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)      # Windows deletes no open file
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.opened = []

        def at_once(_owner, work, done):
            done(work())
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _s: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(extras_view, "in_background", at_once),
                  mock.patch("webbrowser.open", self.opened.append)):
            p.start()
        self.addCleanup(mock.patch.stopall)
        from steam_idle.i18n import Translator
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, ach_scan_delay_ms=0), Translator("en"))
        self.win.resize(1280, 860)
        self.engine = self.win.live.engine
        self.engine.games = [game(1, 1, 2, "Near"), game(2, 0, 2, "Far"), game(3, 0, 4, "Unread")]
        self.win.show()

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def fill(self):
        cache = self.engine.extras.cache()
        now = time.time()
        cache.put_rates(1, {"a": 80.0, "b": 70.0}, now)
        cache.put_rates(2, {"a": 80.0, "b": 0.5}, now)
        cache.put_own(SID, 1, 1, {"a": int(now)}, now)

    def test_list(self):
        self.fill()
        d = self.ev.QuickestDialog(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.spin()
        self.assertEqual([c.name for c in d.table.model.rows()], ["Near", "Far"])
        self.assertIn("1 not read", d.status.text())
        self.assertTrue(d.table.table.isColumnHidden(7))                # nobody knows how long the games take
        d.started.setChecked(True)
        self.assertEqual([c.name for c in d.table.model.rows()], ["Near"])
        self.assertTrue(self.win.settings.ach_fast_only_started)
        d.sort_box.setCurrentIndex(2)
        self.assertEqual(self.win.settings.ach_fast_sort, "open")
        d.game_menu(d.table.model.rows()[0]).actions()[1].trigger()
        self.assertIn("/app/1/guides/", self.opened[0])

    def test_reading_from_the_dialog(self):
        def steam(url):
            return OWN if "GetPlayer" in url else RATES
        real = ax.scan
        with mock.patch.object(ax, "scan", lambda *a: real(*a, get=steam)):
            d = self.ev.QuickestDialog(self.win)
            self.addCleanup(lambda: d.closed or d.done(0))
            d.show()
            self.spin()
            self.assertEqual(d.table.model.rows(), [])
            d.reader.btn.click()
            end = time.monotonic() + 5
            while self.engine.extras.running and time.monotonic() < end:
                self.spin()
            d.reader.poll()
        self.assertEqual(len(d.table.model.rows()), 3)
        self.assertIn("3 games read", d.reader.note.text())
        self.assertIn("Read", d.reader.btn.text())

    def test_chart(self):
        self.fill()
        part = self.win.stats.unlocks
        part.refresh()
        self.assertEqual((len(part.chart.bars), part.chart.bars[-1][1]), (90, 1))
        self.assertIn("1 in this period", part.numbers.text())
        part.group_box.setCurrentIndex(2)
        self.assertEqual(self.win.settings.ach_chart_group, "month")
        self.assertLessEqual(len(part.chart.bars), 5)
        part.chart.resize(700, 230)
        self.assertFalse(part.chart.grab().isNull())
        self.assertEqual(part.chart.bar_at(10), -1)
        self.assertEqual(part.chart.bar_at(part.chart.width() - 1), len(part.chart.bars) - 1)


if __name__ == "__main__":
    unittest.main()
