"""Room on full drives (v3.4.0): the rules, the desk and what a phone gets. Every Steam folder and every drive is made up."""
import json
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, folder_move, remote_room, room_desk as rd, room_guard as rg, storage
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS, Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

GIGA, DAY = rg.GIGA, rg.DAY
NOW = time.time()


def options(**kw):
    return rg.options_from({"room_on": True, "room_rest": 0, "room_fresh": 0, "room_min_mb": 0, **kw})


def item(appid, gb, days=0, **kw):
    return rg.Item(appid, kw.pop("name", f"G{appid}"), round(gb * GIGA), "D", f"/d/steamapps/common/{appid}", NOW - days * DAY if days else 0, **kw)


def place(free=10, total=1000, path="D", label="D:"):
    return rg.Place(path, label, total * GIGA, free * GIGA, ("/d",))


def history(**spans):
    return SimpleNamespace(runs={"idle": {int(k[1:]): v for k, v in spans.items()}, "ach": {}})


def plan(items, o, **kw):
    return rg.plan(place(**kw), items, 0, o, NOW)


class RuleTest(unittest.TestCase):
    def test_options_are_checked(self):
        bad = rg.options_from({"room_on": "yes", "room_gb": "x", "room_percent": 500, "room_goal": float("inf"), "room_mode": [], "room_order": "best",
                               "room_never": [5, "6", True, -1, 5], "room_skip": None})
        self.assertEqual((bad["room_on"], bad["room_gb"], bad["room_percent"], bad["room_goal"], bad["room_mode"], bad["room_order"], bad["room_never"], bad["room_skip"]),
                         (False, 50, 90, 100, "gb", "mix", [5], ""))
        usual = {k: v for k, v in vars(cfg.Settings()).items() if k.startswith("room_")}
        self.assertEqual(usual, rg.options_from(cfg.Settings()))
        self.assertEqual(usual, rg.options_from({}))        # both files name the same usual values

    def test_two_libraries_on_one_drive_share_it(self):
        def usage(p):
            if p.name == "gone":
                raise OSError("not ready")
            return 100, 60, 40
        got = rg.places([Path("/m/a/one"), Path("/m/a/two"), Path("/x/a/lib"), Path("/x/gone")], usage, lambda p: p.parent)
        self.assertEqual([(p.label, p.free, len(p.libraries)) for p in got], [("a", 40, 2), ("a (2)", 40, 1)])

    def test_when_a_drive_is_nearly_full(self):
        self.assertTrue(rg.is_low(place(49), options()))
        self.assertFalse(rg.is_low(place(50), options()))
        self.assertTrue(rg.is_low(place(90), options(room_mode="percent")))
        self.assertFalse(rg.is_low(place(100), options(room_mode="percent")))
        self.assertFalse(rg.is_low(rg.Place("D", "D"), options()))            # a drive without a size says nothing
        small = place(30, 32)
        self.assertFalse(rg.is_low(small, options(room_gb=500)))              # never more than nine tenths of it
        self.assertEqual(rg.goal_of(small, options(room_goal=500)), round(small.total * 0.9))
        self.assertEqual(rg.goal_of(place(), options(room_goal=10, room_gb=80)), 80 * GIGA)

    def test_drives_to_leave_alone(self):
        for text in ("D", " d: ; X", "/d", "/d/"):
            # Windows does not tell "d:" from "D:"
            self.assertEqual(rg.skipped(place(), options(room_skip=text)), text != " d: ; X" or os.path.normcase("D") == "d", text)
        self.assertFalse(rg.skipped(place(), options()))

    def test_idling_is_not_playing(self):
        app = storage.InstalledApp(7, "Alpha", Path("/d"), "a", GIGA, last_played=int(NOW - 2 * DAY))
        spans = [(NOW - 2 * DAY - 7200, NOW - 2 * DAY)]
        game = Game(7, "Alpha", 180, recent_minutes=120)
        got = rg.item_of(app, "D", game, 0, history(a7=spans), False, NOW)
        self.assertEqual((got.played, got.minutes, got.lately, got.idled), (0, 60, False, True))
        real = int(NOW - 400 * DAY)
        self.assertEqual(rg.item_of(app, "D", game, real, history(a7=spans), False, NOW).played, real)
        believed = rg.item_of(app, "D", game, 0, None, False, NOW)
        self.assertEqual((believed.played, believed.minutes, believed.lately, believed.idled), (app.last_played, 180, True, False))
        self.assertEqual(rg.item_of(app, "D", None, 0, None, False, NOW).minutes, None)

    def test_why_a_game_stays(self):
        o = rg.options_from({"room_never": [4], "room_hours": 50})
        for want, g in ((rg.TOOL, item(228980, 5)), (rg.TOOL, item(9, 5, name="Proton 9.0")), (rg.RUNNING, item(1, 5, running=True)), (rg.UPDATING, item(1, 5, updating=True)),
                        (rg.NEVER, item(4, 5)), (rg.RECENT, item(1, 5, 89)), (rg.RECENT, item(1, 5, 500, lately=True)), (rg.FRESH, item(1, 5, updated=NOW - 3 * DAY)),
                        (rg.MANY, item(1, 5, 100, minutes=3000)), (rg.SMALL, item(1, 0.5, 100)), ("", item(1, 5, 100)), ("", item(1, 5, 100, updated=NOW))):
            self.assertEqual(rg.why_keep(g, o, NOW), want, g)
        self.assertEqual(rg.why_keep(item(1, 0), options(), NOW), rg.SMALL)   # nothing on the disk frees nothing

    def test_the_order(self):
        games = [item(1, 10, 1000, minutes=600), item(2, 80, 100, minutes=30), item(3, 100, 5, minutes=900), item(4, 20, minutes=None)]
        want = {"mix": [4, 1, 2, 3], "old": [4, 1, 2, 3], "size": [3, 2, 4, 1], "hours": [2, 1, 3, 4]}
        for order, ids in want.items():
            self.assertEqual([g.appid for g in sorted(games, key=lambda g: rg.rank(g, order, NOW))], ids, order)
        self.assertEqual([rg.rest_days(g, NOW) for g in (item(1, 1), item(1, 1, idled=True), item(1, 1, idled=True, minutes=90), item(1, 1, 9999), item(1, 1, 5, lately=True))],
                         [1095, 1095, 365, 1095, 0])

    def test_only_as_many_as_needed(self):
        games = [item(1, 5, 900), item(2, 40, 800), item(3, 60, 700), item(4, 30, 600)]
        p = plan(games, options(room_order="old"))              # 90 GB are missing: 5 + 40 + 60 would do, 40 + 60 as well
        self.assertEqual(([g.appid for g in p.picks], p.gain, p.enough, p.need), ([2, 3], 100 * GIGA, True, 90 * GIGA))
        self.assertEqual([g.appid for g in p.items], [2, 3, 1, 4])
        short = plan(games[:1], options())
        self.assertEqual((len(short.picks), short.enough), (1, False))
        fine = plan(games, options(), free=100)
        self.assertEqual((fine.picks, fine.need, fine.low), ((), 0, False))

    def test_what_steam_forgot_counts_first(self):
        games = [item(1, 60, 900), item(2, 60, 800)]
        self.assertEqual(len(rg.plan(place(), games, 40 * GIGA, options(), NOW).picks), 1)
        off = rg.plan(place(), games, 40 * GIGA, options(room_leftovers=False), NOW)
        self.assertEqual((len(off.picks), off.left), (2, 0))

    def test_said_once_and_again_after_days(self):
        o, low = options(), place(10)
        news, notes = rg.due([low], {}, o, NOW)
        self.assertEqual((news, notes), ([low], {}))
        told = {"D": NOW}
        self.assertEqual(rg.due([low], told, o, NOW + 6 * DAY)[0], [])
        self.assertEqual(rg.due([low], told, o, NOW + 7 * DAY)[0], [low])
        self.assertEqual(rg.due([low], told, options(room_again=0), NOW + 999 * DAY)[0], [])
        self.assertEqual(rg.due([place(51)], told, o, NOW), ([], told))       # hardly above the limit is not fine yet
        self.assertEqual(rg.due([place(56)], told, o, NOW), ([], {}))
        self.assertEqual(rg.due([], told, o, NOW), ([], told))                # not plugged in
        self.assertEqual(rg.due([low], {}, options(room_skip="D:"), NOW)[0], [])
        self.assertEqual(rg.due([low], {"D": NOW + 90 * DAY}, o, NOW)[0], [low])      # a clock that was wrong

    def test_a_broken_note_is_no_trouble(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / rg.FILE_NAME
            rg.save(path, {"D": 5.0})
            self.assertEqual(rg.load(path), {"D": 5.0})
            path.write_text('{"told": {"D": "x", "E": true, "F": 3}}', encoding="utf-8")
            self.assertEqual(rg.load(path), {"F": 3.0})
            path.write_text('{"told": []}', encoding="utf-8")
            self.assertEqual(rg.load(path), {})


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.steam, self.free = self.root / "steam", 10
        for appid, name, gb in ((10, "Alpha", 60), (20, "Beta", 50), (30, "Gamma", 2)):
            self.install(appid, name, gb)
        self.s = cfg.Settings(language="en", steam_id=str(STEAMID64_BASE + 7), room_on=True)
        self.jobs, self.said, self.lines, self.changes, self.is_blocked = [], [], [], [], False
        self.guard = SimpleNamespace(view=SimpleNamespace(loaded=True, rows=[SimpleNamespace(appid=20, last=5.0)]), wake=lambda: self.said.append("wake"))
        engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None, games=[Game(10, "Alpha", 60), Game(20, "Beta", 6000)], save_guard=self.guard)
        self.desk = rd.RoomDesk(engine, log=self.lines.append, post=self.jobs.append, changed=lambda: self.changes.append(1),
                                store=lambda ids: setattr(self.s, "room_never", ids), desktop=lambda *a: self.said.append(("pc", *a)),
                                phone=lambda *a: self.said.append(("phone", *a)), out=lambda *a: self.said.append(("out", *a)), blocked=lambda: self.is_blocked)
        for where, name, value in ((self.desk.tools, "steam", lambda: self.steam), (rd.play_detect, "running_appids", lambda: set()),
                                   (rd.rg, "places", lambda libs: (rg.Place("D", "D:", 1000 * GIGA, self.free * GIGA, tuple(map(str, libs))),))):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)

    def install(self, appid, name, gb):
        apps = self.steam / "steamapps"
        (apps / "common" / name).mkdir(parents=True, exist_ok=True)
        (apps / f"appmanifest_{appid}.acf").write_text(
            f'"AppState"\n{{\n "appid" "{appid}"\n "name" "{name}"\n "StateFlags" "4"\n "installdir" "{name}"\n "SizeOnDisk" "{gb * GIGA}"\n "LastPlayed" "{int(NOW - 200 * DAY)}"\n}}\n', encoding="utf-8")

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def by_hand(self):
        self.assertTrue(self.desk.start())
        self.run_jobs()

    def test_a_full_drive_is_said_once(self):
        self.desk.tick(1000)
        self.assertIsNone(self.desk._thread)                    # Steam and the library come first
        self.desk.tick(1000 + rd.START_SECONDS)
        self.run_jobs()
        text = "D: has only 10.0 GB left. This could go: Alpha (60.0 GB), Beta (50.0 GB)."
        self.assertEqual([x[0] for x in self.said], ["pc", "phone", "out"])
        self.assertTrue(all(x[2] == text for x in self.said), self.said)
        self.assertNotIn(str(self.root), json.dumps(self.said))
        self.assertEqual(rg.load(cfg.DATA_DIR / rg.FILE_NAME).keys(), {"D"})
        self.desk.tick(99_999)
        self.run_jobs()
        self.assertEqual(len(self.said), 3)
        self.free = 500
        self.desk.tick(199_999)
        self.run_jobs()
        self.assertEqual(rg.load(cfg.DATA_DIR / rg.FILE_NAME), {})

    def test_room_enough_reads_no_game(self):
        self.free = 500
        self.desk._first = False
        with mock.patch.object(storage, "scan", side_effect=AssertionError):
            self.desk.tick(0)
            self.run_jobs()
        self.assertEqual((self.said, self.desk.view.loaded, self.desk.view.error, len(self.desk.view.places)), ([], False, "", 1))

    def test_messages_can_be_switched_off_and_hidden_games_are_not_named(self):
        self.s.room_desktop = self.s.room_phone = False
        self.s.hidden_games = [10]
        self.desk._first = False
        self.desk.tick(0)
        self.run_jobs()
        self.assertEqual([x[0] for x in self.said], ["out"])
        self.assertNotIn("Alpha", self.said[0][2] + "".join(self.lines))
        self.assertIn("Beta", self.said[0][2])
        self.assertNotIn("Alpha", json.dumps(remote_room.answer(self.desk, {"show": "all"})))
        self.assertFalse(self.desk.action("room_keep", {"appid": 10, "on": True})["ok"])

    def test_off_means_off_but_the_button_works(self):
        self.s.room_on = False
        self.desk.tick(0)
        self.desk.tick(100_000)
        self.assertIsNone(self.desk._thread)
        self.by_hand()
        self.assertEqual((len(self.desk.view.items), self.said), (3, []))
        self.assertFalse((cfg.DATA_DIR / rg.FILE_NAME).exists())

    def test_an_option_that_is_typed_counts_when_it_rests(self):
        self.desk.options_changed()
        self.desk._first, self.desk._next = False, 1e9
        self.s.room_gb = 5
        self.desk.options_changed()
        self.desk.tick(50)
        self.assertIsNone(self.desk._thread)
        self.desk.tick(50 + rd.SETTLE_SECONDS)
        self.assertIsNotNone(self.desk._thread)
        self.run_jobs()
        self.assertEqual(self.said, [])

    def test_it_waits_while_a_folder_moves_or_the_account_changes(self):
        self.desk._first = False
        self.is_blocked = True
        self.desk.tick(0)
        self.assertFalse(self.desk.start())
        self.is_blocked = False
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.desk.tick(100_000)
        self.assertFalse(self.desk.action("room_look", {})["ok"])
        self.assertIsNone(self.desk._thread)

    def test_the_button_during_a_look_in_the_background(self):
        self.s.room_gb = 1                                      # nothing to say, so no game is read
        self.desk._first = False
        self.desk.tick(0)
        self.assertTrue(self.desk.start())
        self.assertTrue(self.desk.view.running)
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded and not self.desk.view.running)

    def test_stop_and_another_account(self):
        (self.steam / "steamapps/shadercache/999").mkdir(parents=True)
        go, there = threading.Event(), threading.Event()

        def slow(_path):
            there.set()
            go.wait(10)
            return 0
        real = storage.scan
        with mock.patch.object(storage, "scan", lambda steam, size_of: real(steam, size_of=lambda p: (slow(p), size_of(p))[1])):
            self.desk.start()
            there.wait(10)
            self.assertTrue(self.desk.running)
            self.assertFalse(self.desk.start())
            self.desk.stop()
            go.set()
            self.run_jobs()
            self.assertEqual((self.desk.view.loaded, self.desk.view.running), (False, False))
        self.by_hand()
        self.assertTrue(self.desk.view.loaded)
        self.desk.start()
        self.desk.other_account()
        self.assertEqual(self.desk.view, rd.View())
        while self.jobs:
            self.jobs.pop(0)()
        self.assertEqual(self.desk.view, rd.View())

    def test_trouble(self):
        with mock.patch.object(self.desk.tools, "steam", side_effect=rd.NoSteam):
            self.by_hand()
        self.assertEqual(self.desk.view.error, rd.NO_STEAM)
        with mock.patch.object(storage, "scan", side_effect=OSError("pulled out")):
            self.by_hand()
        text = rd.status_text(Translator("en"), self.desk.view, self.desk.plans("tools"), self.desk.options)
        self.assertEqual(text, "The drives could not be read: pulled out")

    def test_a_stop_is_not_undone_by_a_phone_that_keeps_asking(self):
        wall = [NOW]
        self.desk._clock = lambda: wall[0]
        self.desk.stop()
        for _ in range(3):
            got = remote_room.answer(self.desk, {})
            self.run_jobs()
        self.assertEqual((got["loaded"], got["running"], got["error"]), (False, False, "stopped"))
        self.assertTrue(self.desk.action("room_look", {})["ok"])        # by hand at once
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)
        self.desk.view = rd.View()
        self.desk.stop()
        wall[0] += rd.RETRY
        remote_room.answer(self.desk, {})
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_an_old_list_is_read_again(self):
        wall = [NOW]
        self.desk._clock = lambda: wall[0]
        self.by_hand()
        (self.steam / "steamapps/appmanifest_10.acf").unlink()
        remote_room.answer(self.desk, {})
        self.run_jobs()
        self.assertEqual(len(self.desk.view.items), 3)
        wall[0] += rd.STALE_SECONDS + 1
        remote_room.answer(self.desk, {})
        self.run_jobs()
        self.assertEqual(len(self.desk.view.items), 2)

    def test_a_game_that_goes_while_the_list_is_read(self):
        self.desk.start()
        self.desk.reread()
        (self.steam / "steamapps/appmanifest_10.acf").unlink()
        self.run_jobs()
        self.assertEqual(len(self.desk.view.items), 2)

    def test_switched_off_during_the_look_says_nothing(self):
        self.desk._first = False
        self.desk.tick(0)
        self.s.room_on = False
        self.run_jobs()
        self.assertEqual(self.said, [])

    def test_never_suggest(self):
        self.by_hand()
        self.assertTrue(self.desk.action("room_keep", {"appid": 10, "on": True})["ok"])
        self.assertEqual(self.s.room_never, [10])
        self.assertEqual([g.appid for g in self.desk.plans("tools")[0].picks], [20, 30])
        self.desk.keep([10, 20], False)
        self.assertEqual(self.s.room_never, [])
        for body in ({}, {"appid": 10}, {"appid": True, "on": True}, {"appid": 99, "on": True}, {"appid": 10, "on": 1}):
            self.assertFalse(self.desk.action("room_keep", body)["ok"], body)
        self.assertFalse(self.desk.action("room_delete", {"appid": 10})["ok"])

    def test_what_a_phone_gets(self):
        first = remote_room.answer(self.desk, {})
        self.assertEqual((first["loaded"], first["drives"], first["items"]), (False, [], []))
        self.run_jobs()
        got = remote_room.answer(self.desk, {})
        self.assertEqual(([x["name"] for x in got["items"]], got["counts"]), (["Alpha", "Beta"], {"picks": 2, "could": 3, "all": 3}))
        self.assertEqual((got["drives"][0]["name"], got["drives"][0]["need"], got["drives"][0]["low"]), ("D:", 90 * GIGA, True))
        self.assertEqual([x["backup"] for x in got["items"]], [0, 5])
        self.assertEqual([x["minutes"] for x in remote_room.answer(self.desk, {"show": "all"})["items"]], [60, 6000, -1])
        self.assertEqual(remote_room.answer(self.desk, {"drive": "X"})["items"], [])
        self.assertEqual([x["name"] for x in remote_room.answer(self.desk, {"show": "all", "q": "gam"})["items"]], ["Gamma"])
        self.assertNotIn(str(self.root), json.dumps(got))
        self.guard.view.loaded = False
        self.assertEqual(remote_room.answer(self.desk, {})["items"][0]["backup"], -1)
        self.run_jobs()
        self.assertEqual(self.said, ["wake"])
        self.s.room_skip = "D:"
        self.assertEqual(remote_room.answer(self.desk, {})["drives"], [])

    def test_every_language(self):
        self.by_hand()
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for o in ({}, {"room_goal": 1000}, {"room_goal": 1, "room_gb": 1}):
                for key, value in o.items():
                    setattr(self.s, key, value)
                for p in self.desk.plans("tools"):
                    text = rd.plan_text(t, p) + rd.message(t, p) + "".join(rd.state_text(t, g) for g in p.items)
                    self.assertNotIn("room_", text)
                    self.assertNotIn("{", text)
            for keep in rg.KEEPS:
                self.assertIn("room_keep_" + keep, TEXTS[lang])


if __name__ == "__main__":
    unittest.main()
