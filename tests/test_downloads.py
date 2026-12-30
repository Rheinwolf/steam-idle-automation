"""Steam's downloads (v3.4.6): the rules, the desk and what a phone gets. Every game and every byte is made up."""
import datetime as dt
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, downloads as dl, downloads_desk as dk, folder_merge, folder_move, pc_power, play_detect, remote_downloads
from steam_idle.i18n import LANGUAGE_NAMES, Translator

GB, HOUR, DAY = 1024 ** 3, 3600, 86400
NOW = int(dt.datetime(2026, 6, 17, 20).timestamp())
IDLE, QUEUED, BEGUN = 4, 4 | 2 | 8, 4 | 2 | 1024


def options(**kw):
    return dl.options_from(kw)


def app(appid=1, flags=BEGUN, need=10 * GB, have=0, name="", **kw):
    return dl.App(appid, name or f"Game {appid}", flags, need, have, **kw)


def item(appid=1, state=dl.WAITING, need=10 * GB, have=0, **kw):
    return dl.Item(appid, f"Game {appid}", state, need, have, **kw)


def manifest(appid, name, flags=IDLE, need=0, have=0, updated=0, **more):
    values = {"appid": appid, "name": name, "StateFlags": flags, "BytesToDownload": need, "BytesDownloaded": have, "LastUpdated": updated, **more}
    return '"AppState"\n{\n' + "".join(f'\t"{k}"\t\t"{v}"\n' for k, v in values.items()) + '\t"UserConfig"\n\t{\n\t\t"name"\t\t"other"\n\t}\n}\n'


class RuleTest(unittest.TestCase):
    def test_options_are_checked(self):
        bad = options(dl_on="yes", dl_every="x", dl_calm=1, dl_yield_max=float("inf"), dl_tell=["all"], dl_power="always", dl_never=[5, "6", True, -1, 5])
        self.assertEqual([bad[k] for k in ("dl_on", "dl_every", "dl_calm", "dl_yield_max", "dl_tell", "dl_power", "dl_never")], [True, 15, 10, 120, "none", "wait", [5]])
        usual = {k: v for k, v in vars(cfg.Settings()).items() if k.startswith("dl_")}
        self.assertEqual(usual, options())                  # both files name the same usual values

    def test_a_manifest(self):
        a = dl.parse_app(manifest(10, 'The \\"Best\\" Game', 1026, 500, 200, 7, BytesToStage=900, BytesStaged=30, ScheduledAutoUpdate=99))
        self.assertEqual(a, dl.App(10, 'The "Best" Game', 1026, 500, 200, 900, 30, 7, 99))
        self.assertTrue(a.open)
        self.assertFalse(dl.parse_app(manifest(10, "A")).open)
        self.assertEqual(dl.parse_app('"appid" "10" "StateFlags" "-5"'), dl.App(10, "App 10"))
        for bad in ("", "\0\0\0", '"appid" "x"', '"name" "A"'):
            self.assertIsNone(dl.parse_app(bad))

    def test_the_settings_of_steam(self):
        text = '"AllowDownloadsDuringGameplay" "0"\n"DownloadThrottleKbps" "8000"\n"AutoUpdateWindowEnabled" "1"\n"AutoUpdateWindowStart" "2"\n"AutoUpdateWindowEnd" "6"'
        self.assertEqual(dl.parse_rules(text), dl.Rules(False, (2, 6), 8000))
        self.assertEqual(dl.parse_rules(text.replace('Enabled" "1', 'Enabled" "0').replace('Gameplay" "0', 'Gameplay" "1')), dl.Rules(True, None, 8000))
        self.assertEqual(dl.parse_rules('"ConnectCache" { "a" "b" }'), dl.Rules())

    def test_the_speed(self):
        def line(at, rate):
            return f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(at))}] Current download rate: {rate} Mbps\n"
        self.assertEqual(dl.last_rate(line(NOW - 40, 8) + line(NOW - 10, 80) + "[x] something else\n", NOW), 10_000_000)
        self.assertEqual(dl.last_rate(line(NOW, "0.000"), NOW), 0)
        for old in ("", line(NOW - 61, 80), line(NOW + 60, 80), line(NOW, "1.2.3"), "[2026-99-99 00:00:00] Current download rate: 5 Mbps"):
            self.assertIsNone(dl.last_rate(old, NOW), old)

    def test_from_begin_to_end(self):
        w, seen = dl.Watch(), {1: 5}
        def look(at, *apps, rate=None):
            return w.step(apps, rate, NOW + at, seen, False)
        self.assertEqual([x.state for x in look(0, app(have=0), app(2, QUEUED))[0]], ["running", "waiting"])
        first = look(10, app(have=GB), app(2, QUEUED))[0][0]
        self.assertEqual((first.state, first.speed, first.share, first.left), ("running", GB / 10, 10, 9 * GB))
        self.assertEqual(look(20, app(have=2 * GB), rate=5e6)[0][0].speed, 5e6)             # Steam's own word counts more
        self.assertEqual(look(150, app(have=2 * GB))[0][0].state, "waiting")                # nothing new for more than two minutes
        self.assertEqual(look(160, app(have=10 * GB))[0][0].state, "unpacking")
        items, done, changed = look(170, app(flags=IDLE, have=10 * GB, updated=NOW + 169))
        self.assertEqual((items, changed, seen, w.marks), ([], True, {1: NOW + 169}, {}))
        self.assertEqual([(d.appid, d.size, d.got, d.install, d.secs) for d in done], [(1, 10 * GB, 10 * GB, False, 40)])
        self.assertEqual(look(180, app(flags=IDLE, have=10 * GB, updated=NOW + 169))[1:], ([], False))

    def test_paused_and_cancelled(self):
        w = dl.Watch()
        w.step([app(have=GB)], None, NOW, {}, False)
        self.assertEqual(w.step([app(flags=4 | 2 | 512, have=GB)], None, NOW + 40, {}, False)[0][0].state, "paused")
        self.assertEqual(w.step([], None, NOW + 50, {}, False), ([], [], False))
        self.assertEqual(w.marks, {})

    def test_what_was_finished_while_nobody_looked(self):
        done = dl.App(1, "A", IDLE, 5, 5, updated=100)
        w, seen = dl.Watch(), {}
        self.assertEqual((w.step([done], None, NOW, seen, True)[1:], seen), (([], True), {1: 100}))       # the first look ever
        _items, new, _c = w.step([dl.App(1, "A", IDLE, 7, 7, updated=200), dl.App(2, "B", IDLE, 9, 9, updated=300), dl.App(3, "C", IDLE, 9, 9, updated=50)], None, NOW, seen, False)
        self.assertEqual([(d.appid, d.at, d.size, d.install, d.secs) for d in new], [(1, 200, 7, False, 0), (2, 300, 9, True, 0)])        # 3 came with an old drive
        self.assertEqual(seen, {1: 200, 2: 300, 3: 50})

    def test_loaded_between_two_looks(self):
        w, seen = dl.Watch(), {1: 5}
        old, new = app(flags=IDLE, need=0, updated=5), app(flags=IDLE, need=GB, have=GB, updated=NOW + 30)
        w.step([old], None, NOW, seen, False)
        self.assertEqual([(d.got, d.secs, d.speed) for d in w.step([new], None, NOW + 60, seen, False)[1]], [(GB, 0, 0)])
        self.assertEqual([d.got for d in dl.Watch().step([new], None, NOW + 60, {1: 5}, False)[1]], [0])        # nobody was watching

    def test_nothing_loads_for_hours_after_the_clock_was_put_back(self):
        w = dl.Watch()
        w.step([app(have=GB)], None, NOW, {}, False)
        self.assertEqual(w.step([app(have=GB)], None, NOW - 5 * HOUR, {}, False)[0][0].state, "waiting")
        self.assertEqual(w.step([app(have=2 * GB)], None, NOW - 5 * HOUR + 15, {}, False)[0][0].state, "running")

    def test_a_game_in_two_libraries_counts_once(self):
        self.assertEqual(len(dl.Watch().step([app(), app(flags=IDLE, updated=5)], None, NOW, {}, False)[0]), 1)

    def test_held_back(self):
        def states(items, rules=dl.Rules(), busy=True):
            return [x.state for x in dl.held(items, rules, busy, NOW)]
        self.assertEqual(states([item(), item(2, dl.PAUSED), item(3, planned=NOW + 9)]), ["held", "paused", "waiting"])
        self.assertEqual(states([item()], busy=False), ["waiting"])
        self.assertEqual(states([item()], dl.Rules(True)), ["waiting"])
        self.assertEqual(states([item(), item(2, dl.RUNNING)]), ["waiting", "running"])
        self.assertEqual(states([item(), item(2, install=True)], dl.Rules(None, (2, 6))), ["waiting", "held"])        # it is 8 pm

    def test_the_sums(self):
        s = dl.sums([item(1, dl.RUNNING, 10, 4, speed=2.0), item(2, need=10), item(3, dl.PAUSED, 10)])
        self.assertEqual((s.games, s.need, s.have, s.left, s.seconds, s.states["paused"]), (3, 30, 4, 16, 8.0, 1))
        self.assertEqual(dl.sums([]).seconds, -1)
        self.assertEqual([x.appid for x in dl.in_order([item(1, dl.PAUSED), item(3), item(2), item(4, dl.RUNNING)])], [4, 2, 3, 1])
        self.assertEqual(item(need=0).share, -1)

    def test_words_for_numbers(self):
        self.assertEqual([dl.size_text(n) for n in (0, 1023, 2048, 5 * 1024 ** 2, 1.5 * GB, 3 * 1024 ** 4)], ["0 B", "1023 B", "2 KB", "5.0 MB", "1.5 GB", "3072.0 GB"])
        self.assertEqual([dl.speed_text(n, u) for n, u in ((0, "bytes"), (1024 ** 2, "bytes"), (1_000_000, "bits"), (12_500_000, "bits"))], ["", "1.0 MB/s", "8.0 Mbit/s", "100 Mbit/s"])

    def test_the_chart(self):
        today = dt.date.fromtimestamp(NOW)
        got = dl.bars([dl.Done(1, "A", NOW, GB), dl.Done(2, "B", NOW - DAY, GB), dl.Done(3, "C", NOW - 99 * DAY, GB)], today)
        self.assertEqual((len(got), got[-1], got[-2][1], sum(n for _d, n in got)), (30, (today, 1024), 1024, 2048))
        self.assertEqual(dl.bars([], today), [])

    def test_tools_and_exceptions(self):
        self.assertFalse(dl.counts(item(228980), options()))
        self.assertFalse(dl.counts(dl.Item(5, "Proton Experimental", "waiting"), options()))
        self.assertTrue(dl.counts(dl.Item(5, "Proton Experimental", "waiting"), options(dl_tools=True)))
        self.assertFalse(dl.counts(item(7), options(dl_never=[7])))


class WayTest(unittest.TestCase):
    def setUp(self):
        self.way, self.o, self.held = dl.Way(), options(dl_yield=True, dl_held_after=10, dl_yield_max=60), [item(1, dl.HELD)]

    def step(self, minute, items=None, moved=0.0, own=False):
        return self.way.step(self.held if items is None else items, self.o, NOW + minute * 60, moved, own)

    def test_it_waits_and_steps_aside(self):
        self.assertEqual([self.step(m) for m in (0, 5, 9)], ["", "", ""])
        self.assertEqual(self.step(10), "begin")
        self.assertEqual(self.step(20, [item(1, dl.RUNNING)], NOW + 20 * 60), "")
        self.assertEqual(self.step(21, [], NOW + 20 * 60), "done")
        self.assertFalse(self.way.on)

    def test_a_short_wait_does_not_count(self):
        self.step(0)
        self.step(9, [item()])
        self.assertEqual((self.step(12), self.step(21), self.step(22)), ("", "", "begin"))

    def test_too_long(self):
        self.step(0)
        self.step(10)
        run = [item(1, dl.RUNNING)]
        self.assertEqual((self.step(69, run, NOW + 69 * 60), self.step(70, run, NOW + 70 * 60)), ("", "late"))
        self.assertEqual((self.step(80), self.step(200)), ("", ""))                    # not again for the same game
        self.assertEqual(self.step(201, [*self.held, item(2, dl.HELD)]), "begin")

    def test_no_use(self):
        self.step(0)
        self.step(10)
        self.assertEqual((self.step(24, [item()]), self.step(26, [item()])), ("", "useless"))
        self.step(30)
        self.assertEqual(self.step(90), "")
        self.step(91, [])                                                               # it came after all
        self.step(92)
        self.assertEqual(self.step(103), "begin")

    def test_not_while_somebody_plays_and_only_at_these_hours(self):
        self.step(0)
        self.assertEqual(self.step(15, own=True), "")
        self.o.update(dl_yield_from=2, dl_yield_to=6)
        self.assertEqual(self.step(16), "")
        self.o.update(dl_yield_from=20, dl_yield_to=6)
        self.assertEqual(self.step(17), "begin")

    def test_by_hand(self):
        self.o["dl_yield"] = False
        self.assertEqual((self.step(0), self.step(60)), ("", ""))
        self.way.begin(self.o, NOW + 61 * 60, True)
        self.assertEqual(self.step(62), "")
        self.o["dl_yield"] = True
        self.way.by_hand = False
        self.o["dl_yield"] = False                                                      # switched off meanwhile
        self.assertEqual(self.step(63), "late")

    def test_a_tool_that_does_not_count_loads_meanwhile(self):
        self.way.begin(self.o, NOW)
        self.assertEqual(self.way.step([item()], self.o, NOW + 20 * 60, 0.0, False, NOW + 19 * 60), "")
        self.assertEqual(self.way.step([], self.o, NOW + 21 * 60, 0.0, False, NOW + 21 * 60), "done")      # nobody steps aside for the tool itself

    def test_the_clock_was_put_back(self):
        self.way.begin(self.o, NOW + 5 * HOUR)
        self.assertEqual(self.step(0), "late")


class FileTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / dl.FILE_NAME

    def test_there_and_back(self):
        a, b = dl.Done(1, "A", NOW, 5, True, 9, 5), dl.Done(2, "B", NOW - 40 * DAY, 7)
        self.assertIsNone(dl.load(self.path)["seen"])
        self.assertEqual(dl.save(self.path, {1: NOW}, [b, a], options(), NOW), (a, b))
        self.assertEqual(dl.load(self.path), {"seen": {1: NOW}, "done": [a, b]})
        self.assertEqual(dl.save(self.path, {2: 5}, [], options(dl_keep=30), NOW), (a,))
        self.assertEqual(dl.load(self.path)["seen"], {1: NOW, 2: 5})
        dl.forget(self.path)
        self.assertEqual(dl.load(self.path), {"seen": {1: NOW, 2: 5}, "done": []})

    def test_a_broken_file_is_no_trouble(self):
        for bad in ([], {"seen": 5, "done": 5}, {"done": [5, {}, {"appid": 1}, {"appid": True, "name": "A", "at": 5}, {"appid": 1, "name": "A", "at": -5}]}):
            self.assertEqual(dl.clean(bad), {"seen": None, "done": []})
        self.assertEqual(dl.clean({"seen": {"1": 5, "x": 5, "2": "5", "٣": 5}})["seen"], {1: 5})
        self.path.write_text("{oh no", encoding="utf-8")
        self.assertEqual(dl.load(self.path), {"seen": None, "done": []})

    def test_two_folders(self):
        a = {"seen": {"1": 5, "2": 9}, "done": [{"appid": 1, "name": "A", "at": 5, "size": 3}]}
        b = {"seen": {"1": 7}, "done": [{"appid": 1, "name": "A", "at": 5, "size": 3, "secs": 4, "got": 3}, {"appid": 1, "name": "A", "at": 7, "size": 1}]}
        got = dl.combine(a, b)
        self.assertEqual(got, dl.combine(b, a))
        self.assertEqual((got["seen"], [(d["at"], d.get("secs", 0)) for d in got["done"]]), ({"1": 7, "2": 9}, [(7, 0), (5, 4)]))
        self.assertNotIn("seen", dl.combine({}, {}))
        self.assertIn(dl.FILE_NAME, folder_merge.JSON_RULES)


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        self.addCleanup(cfg.set_data_dir, old)
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.steam = Path(tmp.name) / "Steam"
        for name in ("steamapps", "config", "logs"):
            (self.steam / name).mkdir(parents=True)
        self.file = cfg.DATA_DIR / dl.FILE_NAME
        self.s = cfg.Settings(language="en", hidden_games=[])
        self.jobs, self.said, self.lines, self.changes, self.paused = [], [], [], [], []
        self.is_blocked, self.mine, self.running, self.wall, self.clock = False, {10}, {10}, float(NOW), 1000.0
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append)
        for where, name, value in ((play_detect, "running_appids", lambda *_a: set(self.running)), (play_detect, "env_disabled", lambda: False)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.desk = self.make()

    def make(self):
        desk = dk.DownloadsDesk(self.engine, log=self.lines.append, post=self.jobs.append, changed=lambda: self.changes.append(1),
                                ours=lambda: () if self.desk.way.on else self.mine, pauses=lambda: self.paused.append(self.desk.way.on),
                                desktop=lambda *a: self.said.append(("pc", *a)), phone=lambda *a: self.said.append(("phone", *a)),
                                out=lambda *a: self.said.append(("out", *a)), blocked=lambda: self.is_blocked, clock=lambda: self.wall)
        desk.tools = SimpleNamespace(steam=lambda: self.steam)
        return desk

    def game(self, appid, name="", flags=IDLE, need=0, have=0, updated=0, **more):
        (self.steam / "steamapps" / f"appmanifest_{appid}.acf").write_text(manifest(appid, name or f"Game {appid}", flags, need, have, updated, **more), encoding="utf-8")

    def rate(self, mbps):
        (self.steam / "logs" / "content_log.txt").write_text(f"[{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.wall))}] Current download rate: {mbps} Mbps\n", encoding="utf-8")

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def look(self, later=15.0):
        self.wall += later
        self.desk.start()
        self.run_jobs()
        return [(x.name, x.state) for x in self.desk.items("tools")]

    def test_it_looks_by_itself(self):
        self.game(1, "Alpha", QUEUED, 5 * GB)
        self.desk.tick(0)
        self.desk.tick(19)
        self.assertIsNone(self.desk._thread)                # Steam comes first
        for at, runs in ((20, True), (30, False), (35, True)):
            self.desk.tick(at)
            self.assertEqual(self.desk._thread is not None, runs, at)
            self.run_jobs()
        self.game(1, "Alpha")
        for at in (50, 65):
            self.desk.tick(at)
            self.run_jobs()
        self.desk.tick(100)
        self.assertIsNone(self.desk._thread)                # nothing open: only once a minute
        self.assertEqual(self.lines, [])

    def test_loading_and_finished(self):
        self.s.dl_tell = "each"
        self.game(1, "Alpha", BEGUN, 5 * GB, updated=NOW - DAY)
        self.look()
        self.game(1, "Alpha", BEGUN, 5 * GB, 2 * GB, updated=NOW - DAY)
        self.rate(800)
        self.assertEqual(self.look(10), [("Alpha", "running")])
        self.assertIn("Open: 1 · 2.0 GB of 5.0 GB · 95.4 MB/s · still", dk.sum_text(self.engine.t, self.desk, self.desk.items("tools")))
        self.game(1, "Alpha", IDLE, 5 * GB, 5 * GB, NOW + 30)
        self.assertEqual(self.look(), [])
        self.assertEqual([x[0] for x in self.said], ["pc", "phone", "out"])
        self.assertEqual((self.said[0][2], self.said[1][3]), ("Alpha is loaded (5.0 GB).", "There is news about Steam's downloads."))
        d = self.desk.done("tools")[0]
        self.assertEqual((d.name, d.size, d.install, d.secs), ("Alpha", 5 * GB, False, 25))
        self.assertEqual([x.name for x in dl.load(self.file)["done"]], ["Alpha"])
        self.desk = self.make()
        self.look()
        self.assertEqual((len(self.said), len(self.desk.done("tools"))), (3, 1))

    def finish(self, *appids):
        for a in appids:
            self.game(a, flags=IDLE, need=GB, have=GB, updated=int(self.wall))

    def test_once_when_everything_is_there(self):
        self.s.dl_tell = "all"
        for a in (1, 2, 3):
            self.game(a, flags=BEGUN, need=GB)
        self.game(4, flags=4 | 2 | 512, need=GB)            # paused by hand: nobody waits for it
        self.look()
        self.finish(1, 2)
        self.look()
        self.assertEqual(self.said, [])
        self.finish(3)
        with mock.patch.object(dk.hidden_games, "gone", lambda _s, place: {2} if place == "phone" else set()):
            self.look()
        self.assertIn("Game 1, Game 2, Game 3 (3.0 GB)", self.said[0][2])
        self.assertIn("Game 1, Game 3 (2.0 GB)", self.said[1][2])

    def test_only_big_ones(self):
        self.s.dl_tell, self.s.dl_min_mb = "each", 2000
        self.game(1, flags=BEGUN, need=GB)
        self.look()
        self.finish(1)
        self.look()
        self.assertEqual((self.said, len(self.lines)), ([], 1))

    def test_idling_makes_way(self):
        self.s.dl_yield, self.s.dl_held, self.s.dl_held_after = True, True, 5
        self.game(1, "Alpha", QUEUED, GB)
        self.assertEqual(self.look(), [("Alpha", "held")])
        self.assertIn("Steam waits because something is running.", dk.status_text(self.engine.t, self.desk, self.desk.items("tools")))
        self.assertEqual(self.desk.power(), "")             # the idling decides for itself
        self.look(300)
        self.assertEqual((self.desk.view.way, self.paused), (True, [True]))
        self.assertIn("Idling makes way. Until", dk.status_text(self.engine.t, self.desk, []))
        self.running = set()
        self.assertEqual(self.look(), [("Alpha", "waiting")])
        self.game(1, "Alpha", BEGUN, GB, GB // 2)
        self.assertEqual((self.look(), self.desk.power()), ([("Alpha", "running")], pc_power.TEST))
        self.finish(1)
        self.look(40)
        self.assertEqual((self.desk.view.way, self.paused, self.said), (False, [True, False], []))

    def test_a_drive_that_does_not_answer_does_not_hold_the_idling_for_ever(self):
        self.game(1, flags=QUEUED, need=GB)
        self.look()
        self.desk.make_way(True)
        gate = threading.Event()
        self.addCleanup(gate.set)
        with mock.patch.object(self.desk, "_work", side_effect=lambda *_a: gate.wait(20)):
            self.desk.start()
            self.wall += 119 * 60
            self.desk.tick(5000)
            self.assertTrue(self.desk.way.on)
            self.wall += 60
            self.desk.tick(5001)
        self.assertEqual((self.desk.way.on, self.desk.view.way, self.paused), (False, False, [True, False]))

    def test_a_tool_is_loading_so_nothing_is_held_back(self):
        self.s.dl_yield, self.s.dl_held_after = True, 1
        self.game(1, "Alpha", QUEUED, GB)
        for n in range(4):
            self.game(2, "Proton 9", BEGUN, GB, n * 1000)
            self.assertEqual(self.look(60), [("Alpha", "waiting")])
        self.assertEqual((self.desk.view.way, self.paused), (False, []))

    def test_an_update_for_tonight_holds_nobody_up(self):
        (self.steam / "config" / "config.vdf").write_text('"AutoUpdateWindowEnabled" "1"\n"AutoUpdateWindowStart" "2"\n"AutoUpdateWindowEnd" "6"', encoding="utf-8")
        self.s.dl_yield, self.s.dl_held_after = True, 1
        self.game(1, "New", 2, GB)                          # is installed, Steam loads it at any time
        self.game(2, "Update", 4 | 2, GB)
        self.look()
        self.look(120)
        self.assertTrue(self.desk.view.way)
        self.game(1, "New", 2 | 1024, GB, 5)
        self.look()
        self.finish(1)
        self.look(40)
        self.assertEqual((self.desk.view.way, [x.name for x in self.desk.items("tools")]), (False, ["Update"]))

    def test_steam_may_load_anyway(self):
        (self.steam / "config" / "config.vdf").write_text('"AllowDownloadsDuringGameplay" "1"', encoding="utf-8")
        self.game(1, flags=QUEUED, need=GB)
        self.assertEqual(self.look()[0][1], "waiting")
        self.assertIn("may load while a game runs", dk.status_text(self.engine.t, self.desk, []))

    def test_somebody_plays(self):
        self.s.dl_yield, self.s.dl_held_after, self.s.dl_held = True, 1, True
        self.running, self.mine = {99}, set()
        self.game(1, flags=QUEUED, need=GB)
        self.assertEqual(self.look()[0][1], "held")
        self.look(120)
        self.look(120)
        self.assertEqual((self.desk.view.way, [x[0] for x in self.said]), (False, ["pc", "phone", "out"]))         # said once

    def test_by_hand_and_back(self):
        self.game(1, flags=QUEUED, need=GB)
        self.look()
        for body in ({}, {"on": 1}, {"on": "yes"}):
            self.assertFalse(self.desk.action("down_way", body)["ok"])
        self.assertFalse(self.desk.action("down_burn", {})["ok"])
        self.assertTrue(self.desk.action("down_way", {"on": True})["ok"])
        self.assertTrue(self.desk.view.way)
        self.desk.make_way(True)
        self.assertTrue(self.desk.action("down_way", {"on": False})["ok"])
        self.assertEqual((self.desk.view.way, self.paused), (False, [True, False]))
        self.s.dl_on = False
        self.assertFalse(self.desk.action("down_way", {"on": True})["ok"])

    def test_the_pc_stays_awake(self):
        self.mine = self.running = set()
        self.game(1, flags=BEGUN, need=GB)
        self.look()
        self.game(1, flags=BEGUN, need=GB, have=5)
        self.look()
        self.assertEqual(self.desk.power(), pc_power.TEST)
        self.s.dl_power = "alone"
        self.assertEqual(self.desk.power(), pc_power.BUSY)
        self.s.dl_power = "off"
        self.assertEqual(self.desk.power(), "")
        self.s.dl_power = "wait"
        self.look(200)
        self.wall += 200
        self.assertEqual(self.desk.power(), "")             # nothing comes any more
        self.finish(1)
        self.look()
        self.assertEqual(self.desk.power(), "")

    def test_switched_off(self):
        self.game(1, flags=QUEUED, need=GB)
        self.look()
        self.desk.make_way(True)
        self.s.dl_on = False
        for at in (0, 100):
            self.desk.tick(at)
        self.assertEqual((self.desk.view.way, self.desk.items("tools"), self.paused, self.desk._thread), (False, [], [True, False], None))

    def test_a_look_by_hand_while_it_is_switched_off(self):
        self.s.dl_on, self.s.dl_yield, self.s.dl_held_after = False, True, 1
        self.game(1, "Alpha", QUEUED, GB)
        self.look()
        for at in (0, 100, 200):
            self.desk.tick(at)
        self.assertEqual(self.look(300), [("Alpha", "held")])       # stays on the page
        self.assertEqual((self.desk.view.way, self.paused, self.desk.power()), (False, [], ""))

    def test_no_steam_and_a_broken_one(self):
        self.game(1, flags=QUEUED, need=GB)
        self.look()
        self.desk.make_way(True)
        for exc, error in ((dk.NoSteam(), "nosteam"), (OSError("x"), "failed")):
            with mock.patch.object(self.desk, "_work", side_effect=exc):
                self.look()
            self.assertEqual((self.desk.view.error, self.desk.view.way, self.desk.view.items), (error, False, ()))
            self.assertTrue(dk.status_text(self.engine.t, self.desk, []))
        self.assertEqual((len(self.look()), self.desk.view.error), (1, ""))

    def test_steam_writes_at_this_moment(self):
        self.game(1, "Alpha", QUEUED, GB)
        self.look()
        (self.steam / "steamapps" / "appmanifest_1.acf").write_text("", encoding="utf-8")
        self.assertEqual(self.look(), [("Alpha", "held")])

    def test_only_changed_files_are_read(self):
        self.game(1)
        self.look()
        with mock.patch.object(dl, "parse_app", side_effect=AssertionError):
            self.look()
        self.assertEqual(self.desk.view.error, "")

    def test_a_locked_file_is_left_alone(self):
        """v3.6.2: what can be read is the old backup, and what was finished meanwhile goes along with the next one."""
        self.game(1, flags=BEGUN, need=GB)
        self.look()
        self.finish(1)
        path = cfg.DATA_DIR / dl.FILE_NAME
        before = path.read_text() if path.exists() else ""
        def locked(path, **_k):
            dl.safe_store._last_status[dl.safe_store._key(path)] = dl.safe_store.STATUS_LOCKED
            return {}
        with mock.patch.object(dl.safe_store, "read_json", locked):
            self.look()
            self.desk.forget()
        self.assertEqual((path.read_text() if path.exists() else "", len(self.desk.done("tools"))), (before, 1))
        self.game(2, flags=BEGUN, need=GB)
        self.look()
        self.finish(2)
        self.look()
        self.assertEqual({d.appid for d in dl.load(path)["done"]}, {1, 2})

    def test_a_disk_that_is_full(self):
        self.game(1, flags=BEGUN, need=GB)
        self.look()
        self.finish(1)
        with mock.patch.object(dl.safe_store, "atomic_write_json", side_effect=OSError("full")):
            self.look()
            self.desk.forget()
        self.assertEqual(len(self.desk.done("tools")), 1)
        self.desk.forget()
        self.assertEqual((self.desk.done("tools"), self.look()), ([], []))
        self.assertEqual(self.desk.done("tools"), [])

    def test_it_waits_while_a_folder_moves_or_the_account_changes(self):
        self.is_blocked = True
        self.assertFalse(self.desk.start())
        self.assertFalse(self.desk.action("down_look", {})["ok"])
        self.is_blocked = False
        self.game(1, flags=QUEUED, need=GB)
        self.desk.start()
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.run_jobs()
        self.assertFalse(self.file.exists())
        self.assertFalse(self.desk.view.loaded)

    def test_another_account(self):
        self.game(1, flags=BEGUN, need=GB)
        self.look()
        self.finish(1)
        self.look()
        self.desk.make_way(True)
        self.desk.other_account()
        self.assertEqual((self.desk.way.on, len(self.desk.done("tools"))), (False, 1))

    def test_an_option_counts_at_once(self):
        self.game(1, "Proton 9", QUEUED, GB)
        self.assertEqual(self.look(), [])
        self.desk.options_changed()
        self.changes.clear()
        self.s.dl_tools = True
        self.desk.options_changed()
        self.desk.options_changed()
        self.assertEqual((len(self.changes), self.desk._next), (1, 0))
        self.assertEqual(len(self.look()), 1)

    def test_the_first_option_after_the_start_counts_too(self):
        self.s.dl_tools = True
        self.desk.options_changed()
        self.assertEqual(len(self.changes), 1)

    def test_a_shorter_list_at_once(self):
        dl.save(self.file, {1: 5}, [dl.Done(1, "A", NOW - 40 * DAY, 5), dl.Done(1, "A", NOW, 5)], options(), NOW)
        self.look()
        self.s.dl_keep = 30
        self.desk.options_changed()
        self.assertEqual(len(self.desk.done("tools")), 1)

    def test_another_folder_has_its_own_list(self):
        dl.save(self.file, {1: 5}, [dl.Done(1, "A", NOW, 5)], options(), NOW)
        self.look()
        cfg.set_data_dir(cfg.DATA_DIR.parent / "other")
        dl.save(cfg.DATA_DIR / dl.FILE_NAME, {2: 5}, [dl.Done(2, "B", NOW, 5)], options(), NOW)
        self.look()
        self.assertEqual([d.name for d in self.desk.done("tools")], ["B"])

    def test_emptied_while_the_first_look_is_under_way(self):
        dl.save(self.file, {1: 5}, [dl.Done(1, "A", NOW, 5)], options(), NOW)
        self.desk.start()
        while not self.jobs:
            time.sleep(0.002)                               # it has read the old list
        self.desk.forget()
        self.run_jobs()
        self.look()
        self.assertEqual(self.desk.done("tools"), [])

    def test_what_a_phone_gets(self):
        (self.steam / "config" / "config.vdf").write_text('"RefreshToken" "secret"\n"DownloadThrottleKbps" "8000"', encoding="utf-8")
        self.game(1, "Alpha", QUEUED, GB)
        self.game(2, "Beta", BEGUN, GB)
        self.look()
        self.finish(2)
        self.look()
        with mock.patch.object(self.desk, "wake"):
            got = remote_downloads.answer(self.desk, {})
        self.assertEqual(got["open"], [{"appid": 1, "name": "Alpha", "state": "held", "need": GB, "have": 0, "share": 0, "install": False, "planned": 0}])
        self.assertEqual((got["on"], got["way"], got["allow"], got["hours"], got["limit"], got["unit"]), (True, False, None, None, 1_000_000, "bytes"))
        self.assertEqual((got["sums"], got["all"]), ({"games": 1, "need": GB, "have": 0, "speed": 0, "seconds": -1}, {"games": 1, "size": GB, "name": "Game 2", "big": GB}))
        self.assertEqual([x["name"] for x in got["items"]], ["Game 2"])
        for secret in ("secret", str(self.steam), str(cfg.DATA_DIR)):
            self.assertNotIn(secret, json.dumps(got))
        with mock.patch.object(dk.hidden_games, "gone", lambda _s, _p: {1, 2}):
            got = remote_downloads.answer(self.desk, {})
        self.assertEqual((got["open"], got["items"], got["all"]["games"]), ([], [], 0))
        self.run_jobs()

    def test_every_language(self):
        self.game(1, flags=QUEUED, need=GB)
        self.game(2, flags=BEGUN, need=GB)
        (self.steam / "config" / "config.vdf").write_text('"DownloadThrottleKbps" "8000"\n"AutoUpdateWindowEnabled" "1"\n"AutoUpdateWindowStart" "2"\n"AutoUpdateWindowEnd" "6"', encoding="utf-8")
        self.look()
        self.finish(2)
        self.look()
        items = self.desk.items("tools")
        for lang in LANGUAGE_NAMES:
            t = self.engine.t = Translator(lang)
            text = "\n".join([dk.sum_text(t, self.desk, items), dk.sum_text(t, self.desk, []), dk.status_text(t, self.desk, items), dk.done_text(t, self.desk.done("tools")),
                              self.desk._held_text(items, "tools"), self.desk._all_text(self.desk.done("tools"), "tools")])
            self.assertNotIn("{", text, lang)
            self.assertNotIn("dl_", text, lang)


if __name__ == "__main__":
    unittest.main()
