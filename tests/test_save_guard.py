"""Savegames that are backed up by themselves (v3.3.4): when, what stays, the desk and what a phone gets."""
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, remote_saves, save_guard as sg, save_guard_desk as gd, save_tools, savegames
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.savegames import TAG_AUTO, TAG_BEFORE_RESTORE, TAG_MANUAL, Backup

from test_qt_saves import Manifest, make_steam

DAY = 86400.0


def options(**kw):
    return sg.options_from({"asv_on": True, **kw})


class RuleTest(unittest.TestCase):
    def test_options_are_checked(self):
        o = sg.options_from({"asv_on": 1, "asv_wait": 1, "asv_keep": "x", "asv_days": 99999, "asv_scope": "some", "asv_tell": [], "asv_games": [3, "4", True, -1, 3]})
        self.assertEqual((o["asv_on"], o["asv_wait"], o["asv_keep"], o["asv_days"], o["asv_scope"], o["asv_tell"], o["asv_games"]),
                         (False, 5, 5, 3650, "all", "trouble", [3]))
        self.assertEqual(sg.options_from(cfg.Settings()), sg.options_from({}))
        self.assertFalse(cfg.Settings().asv_on)

    def test_which_games(self):
        self.assertTrue(sg.wanted(options(), 1))
        self.assertEqual([sg.wanted(options(asv_scope="only", asv_games=[1]), a) for a in (1, 2)], [True, False])
        self.assertEqual([sg.wanted(options(asv_scope="except", asv_games=[1]), a) for a in (1, 2)], [False, True])

    def test_after_the_game_and_after_the_wait(self):
        w, o = sg.Watch(), options(asv_wait=20)
        self.assertEqual(w.look(0, {1}, o), set())
        self.assertEqual(w.look(100, set(), o), set())
        self.assertEqual(w.look(119, set(), o), set())
        self.assertEqual(w.look(120, set(), o), {1})
        self.assertEqual(w.take(), {1})
        self.assertEqual(w.look(200, set(), o), set())

    def test_started_again_within_the_wait(self):
        w, o = sg.Watch(), options(asv_wait=20)
        w.look(0, {1}, o)
        w.look(100, set(), o)
        self.assertEqual(w.look(110, {1}, o), set())
        self.assertEqual(w.look(130, {1}, o), set())
        w.look(140, set(), o)
        self.assertEqual(w.look(160, set(), o), {1})

    def test_short_games_the_start_and_in_between(self):
        w, o = sg.Watch(), options(asv_min=5, asv_wait=5)
        w.look(0, {1}, o)
        w.look(200, set(), o)
        self.assertEqual(w.look(300, set(), o), set())
        w, o = sg.Watch(), options(asv_start=True, asv_every=10)
        self.assertEqual(w.look(0, {1}, o), {1})
        w.take()
        self.assertEqual(w.look(599, {1}, o), set())
        self.assertEqual(w.look(600, {1}, o), {1})
        w.take()
        self.assertEqual(w.look(601, {1}, o), set())

    def files(self, *ages, tag=TAG_AUTO, appid=1, size=0):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = []
        for i, age in enumerate(ages):
            path = Path(tmp.name) / f"{i}.zip"
            path.write_bytes(b"x" * size)
            out.append(Backup(path, appid, 1000 * DAY - age * DAY, 1, size, tag, "G"))
        return out

    def test_the_newest_always_stays(self):
        old = self.files(50, 40, 3)
        self.assertEqual({b.path for b in sg.surplus(old, options(asv_days=10), 1000 * DAY)}, {old[0].path, old[1].path})
        self.assertEqual(sg.surplus(self.files(500), options(asv_days=10), 1000 * DAY), [])
        self.assertEqual(sg.surplus(self.files(50, 40, tag=TAG_MANUAL) + self.files(90, 80, tag=TAG_BEFORE_RESTORE), options(asv_days=1, asv_total_mb=1), 1000 * DAY), [])

    def test_the_room_for_all_goes_from_the_oldest(self):
        old = self.files(5, 4, 3, 2, size=sg.MB)
        self.assertEqual([b.path for b in sg.surplus(old, options(asv_total_mb=2), 1000 * DAY)], [old[0].path, old[1].path])
        self.assertEqual(len(sg.surplus(old, options(asv_total_mb=3, asv_days=4), 1000 * DAY)), 1)

    def test_cleaning_removes_what_a_crash_left(self):
        old = self.files(5, 4)
        fresh, stale = (old[0].path.parent / n for n in ("a.part", "b.part"))
        for p in (fresh, stale):
            p.write_text("x")
        os.utime(stale, (1, 1))
        os.utime(fresh, (1000 * DAY, 1000 * DAY))
        left = sg.clean(old[0].path.parent, old, options(asv_days=1), 1000 * DAY)
        self.assertEqual([b.path for b in left], [old[1].path])
        self.assertEqual((fresh.exists(), stale.exists(), old[0].path.exists()), (True, False, False))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam = make_steam(self.root / "steam")
        self.zips = self.root / "zips"
        self.file = self.steam / "userdata/7/100/remote/slot.json"
        self.s = cfg.Settings(language="en", savegame_dir=str(self.zips), steam_id=str(savegames.STEAMID64_BASE + 7), asv_on=True, asv_tell="all")
        self.lines, self.jobs, self.pc, self.phone, self.out, self.playing, self.now = [], [], [], [], [], set(), 1_700_000_000.0
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None,
                                      games=[SimpleNamespace(appid=100, name="Alpha")], ludusavi_manifest=Manifest)
        for where, name, value in ((save_tools, "find_steam_folder", lambda _p: self.steam), (save_tools, "library_folders", lambda _p: [self.steam]),
                                   (gd, "can_watch", lambda: True), (remote_saves, "can_watch", lambda: True)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        stamps = iter(range(1_700_000_000, 1_800_000_000, 60))      # every backup gets a second of its own
        real = savegames.backup
        p = mock.patch.object(savegames, "backup", lambda *a, **k: real(*a, **{**k, "now": next(stamps)}))
        p.start()
        self.addCleanup(p.stop)
        self.desk = gd.GuardDesk(self.engine, lambda: self.playing, log=self.lines.append, post=self.jobs.append, changed=lambda: None,
                                 desktop=lambda *a: self.pc.append(a), phone=lambda *a: self.phone.append(a), out=lambda *a: self.out.append(a), clock=lambda: self.now)

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            if self.jobs:
                self.jobs.pop(0)()
            else:
                time.sleep(0.005)
        self.assertIsNone(self.desk._thread)

    def play(self, *appids, at=0.0):
        self.playing = set(appids)
        self.desk.tick(at)
        self.playing = set()
        self.desk.tick(at + 100)
        self.desk.tick(at + 130)
        self.run_jobs()

    def tags(self, appid=100):
        return [b.tag for b in savegames.list_backups(self.zips, appid)]

    def test_after_playing_only_that_game_is_backed_up(self):
        self.play(100)
        self.assertEqual((self.tags(), self.tags(447020)), ([TAG_AUTO], []))
        self.assertEqual(self.pc, [("Back up savegames automatically", "Savegames backed up: Alpha")])
        self.assertEqual((len(self.phone), len(self.out)), (1, 1))
        self.assertNotIn("Alpha", self.phone[0][2])
        self.assertEqual((self.desk.view.last.done, [r.name for r in self.desk.view.rows]), (1, ["Alpha"]))

    def test_nothing_new_makes_no_new_file(self):
        self.play(100)
        os.utime(self.file, (5, 5))                 # a new date alone is no change
        self.play(100, at=1000)
        self.assertEqual((len(self.tags()), self.desk.view.last.same, len(self.pc)), (1, 1, 1))
        self.file.write_text('{"gold": 6, "name": "Tobi", "hard": false}', encoding="utf-8")     # same length
        self.play(100, at=2000)
        self.assertEqual(len(self.tags()), 2)
        (self.file.parent / "new.dat").write_text("x")
        self.play(100, at=3000)
        self.assertEqual(len(self.tags()), 3)

    def test_manual_backups_are_never_touched(self):
        self.s.savegame_keep, self.s.asv_keep = 1, 2
        self.assertTrue(self.desk.start([100]))
        self.run_jobs()
        for i in range(4):
            self.file.write_text(str(i), encoding="utf-8")
            self.play(100, at=1000 * (i + 1))
        self.assertEqual(self.tags(), [TAG_AUTO, TAG_AUTO, TAG_MANUAL])

    def test_off_means_off(self):
        self.s.asv_on = False
        self.play(100)
        self.assertEqual((self.tags(), self.desk.watch.playing), ([], {}))

    def test_by_hand_everything_that_changed(self):
        self.s.asv_on = False
        self.desk.start()
        self.run_jobs()
        self.assertEqual((self.tags(), self.tags(447020), self.pc), ([TAG_MANUAL], [TAG_MANUAL], []))
        self.desk.start()
        self.run_jobs()
        self.assertEqual((self.desk.view.last.done, self.desk.view.last.same), (0, 2))

    def test_too_big_is_a_problem_and_said(self):
        self.s.asv_tell = "trouble"
        self.s.savegame_ludusavi_max_files = 1
        self.play(100)
        self.assertEqual(self.tags(), [])
        self.assertIn("Alpha", self.pc[0][1])
        self.assertEqual(self.desk.view.last.bad, (100,))

    def test_hidden_games_are_never_named(self):
        self.s.hidden_games = [100]
        self.play(100)
        self.assertEqual((self.tags(), self.pc, self.phone, self.out), ([TAG_AUTO], [], [], []))
        self.assertEqual(remote_saves.answer(self.desk, {})["items"], [])
        self.s.savegame_ludusavi_max_files = 1
        self.file.write_text("other", encoding="utf-8")
        self.play(100, at=1000)
        self.assertEqual(len(self.pc), 1)
        self.assertNotIn("Alpha", self.pc[0][1] + self.phone[0][1] + self.out[0][1])

    def test_no_savegames_is_said_once(self):
        self.play(999)
        self.play(999, at=1000)
        self.assertEqual(sum("App 999" in x for x in self.lines), 1)
        self.assertEqual(self.pc, [])

    def test_no_steam_and_a_broken_folder(self):
        with mock.patch.object(save_tools, "find_steam_folder", lambda _p: None):
            self.desk.start()
            self.run_jobs()
        self.assertEqual(self.desk.view.error, gd.NO_STEAM)
        with mock.patch.object(savegames, "list_backups", side_effect=OSError("drive gone")):
            self.desk.wake()
            self.run_jobs()
        self.assertEqual((self.desk.view.error, self.desk.view.detail), (gd.FAILED, "drive gone"))
        self.assertIn("drive gone", gd.status_text(Translator("en"), self.desk.view, True, str))
        self.desk.wake()
        self.run_jobs()
        self.assertEqual(self.desk.view.error, "")

    def test_another_account_takes_no_game_along(self):
        self.playing = {100}
        self.desk.tick(0)
        self.desk.other_account()
        self.playing = set()
        self.desk.tick(100)
        self.desk.tick(200)
        self.assertIsNone(self.desk._thread)
        self.assertEqual(self.tags(), [])

    def test_while_the_account_changes_it_waits(self):
        self.desk.blocked = lambda: True
        self.play(100)
        self.assertEqual((self.tags(), self.desk.start()), ([], False))
        self.desk.blocked = lambda: False
        self.desk.tick(500)
        self.run_jobs()
        self.assertEqual(self.tags(), [TAG_AUTO])

    def test_quitting_finishes_the_file(self):
        self.desk.start()
        self.desk.close()
        self.assertFalse(self.desk._thread.is_alive())
        self.assertEqual(list(self.zips.rglob("*.part")), [])

    def test_what_a_phone_gets_and_may_do(self):
        self.assertFalse(remote_saves.answer(self.desk, {})["loaded"])
        self.run_jobs()                              # the question itself had the list read
        self.play(100)
        self.assertTrue(self.desk.action("saves_one", {"appid": 447020})["ok"])
        self.run_jobs()
        for bad in ({"appid": "100"}, {"appid": True}, {}, {"appid": -1}):
            self.assertFalse(self.desk.action("saves_one", bad)["ok"])
        self.assertFalse(self.desk.action("saves_restore", {"appid": 100})["ok"])
        got = remote_saves.answer(self.desk, {})
        self.assertEqual((got["on"], got["loaded"], got["games"], got["auto"], got["hand"], got["total"]), (True, True, 2, 1, 1, 2))
        self.assertEqual([x["appid"] for x in remote_saves.answer(self.desk, {"show": "auto"})["items"]], [100])
        self.assertEqual([x["appid"] for x in remote_saves.answer(self.desk, {"show": "hand"})["items"]], [447020])
        self.assertEqual([x["name"] for x in remote_saves.answer(self.desk, {"q": "alp"})["items"]], ["Alpha"])
        self.assertNotIn(str(self.root), repr(got))             # no path of the PC
        self.assertEqual(set(got["items"][0]["copies"][0]), {"at", "tag", "files", "size"})

    def test_every_language(self):
        self.play(100)
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for view in (self.desk.view, gd.View(playing=(100,), error=gd.FAILED, detail="x"), gd.View(running=True, error="", last=gd.Last(1.0, 1, problems=("a",))),
                         gd.View(error=gd.NO_STEAM)):
                text = gd.status_text(t, view, True, str)
                self.assertNotIn("{", text)
                self.assertNotIn("asv_", text)


    # -- v3.3.6 ------------------------------------------------------------------------------------------
    def test_two_accounts_do_not_push_out_each_other(self):
        self.s.asv_keep = 1
        other = self.steam / "userdata/8/100/remote/slot.json"
        other.parent.mkdir(parents=True)
        other.write_text("of the sister", encoding="utf-8")
        self.play(100)
        self.s.steam_id = str(savegames.STEAMID64_BASE + 8)
        self.desk.other_account()
        self.play(100, at=1000)
        self.assertEqual({b.account for b in savegames.list_backups(self.zips, 100)}, {7, 8})
        self.s.steam_id = str(savegames.STEAMID64_BASE + 7)
        self.desk.other_account()
        self.play(100, at=2000)
        self.assertEqual((len(self.tags()), self.desk.view.last.same), (2, 1))     # compared with the own one, not with the newest

    def test_taken_off_the_list_while_it_runs_is_not_its_end(self):
        self.playing = {100}
        self.desk.tick(0)
        self.s.asv_scope, self.s.asv_games = "except", [100]
        self.desk.tick(100)
        self.desk.tick(200)
        self.assertIsNone(self.desk._thread)
        self.assertEqual(self.tags(), [])

    def test_switched_off_in_the_wait(self):
        self.playing = {100}
        self.desk.tick(0)
        self.playing = set()
        self.desk.tick(100)
        self.assertTrue(self.desk.pending)
        self.s.asv_on = False
        self.desk.options_changed()
        self.desk.tick(101)
        self.assertFalse(self.desk.pending)

    def test_one_game_that_fails_does_not_stop_the_others(self):
        self.s.asv_on = False
        real = savegames.backup

        def pack(save, *a, **k):
            if save.appid == 100:
                raise ValueError("strange name")
            return real(save, *a, **k)
        with mock.patch.object(savegames, "backup", pack):
            self.desk.start()
            self.run_jobs()
        self.assertEqual((self.tags(), self.tags(447020), self.desk.view.error, len(self.desk.view.last.problems)), ([], [TAG_MANUAL], "", 1))

    def test_stop_everything_ends_only_a_run_by_hand(self):
        gate, inside = threading.Event(), threading.Event()
        real = savegames.backup

        def slow(*a, **k):
            inside.set()
            gate.wait(10)
            return real(*a, **k)
        with mock.patch.object(savegames, "backup", slow):
            self.desk.start()
            self.assertTrue(inside.wait(10) and self.desk.by_hand and self.desk.pending)
            self.desk.stop()
            gate.set()
            self.run_jobs()
            self.assertEqual(self.desk.view.last.done, 1)       # the file is finished, the next game does not begin
            self.file.write_text("new", encoding="utf-8")
            self.desk._begin({100, 447020}, TAG_AUTO)
            self.assertFalse(self.desk.by_hand)
            self.desk.stop()
            self.run_jobs()
        self.assertFalse(self.desk._stop.is_set())

    def test_without_the_database_complete_ones_stay(self):
        """The database was there, then it got lost: only the cloud folder is found."""
        self.s.asv_keep = 1
        with mock.patch.object(save_tools.SaveTools, "_places", lambda *_a, **_k: []):
            self.play(100)
        for i in (1, 2):
            self.file.write_text(f"part {i}", encoding="utf-8")
            self.play(100, at=1000 * i)
        self.assertEqual([b.partial for b in savegames.list_backups(self.zips, 100)], [True, False])

    def test_nothing_is_backed_up_into_a_folder_that_is_being_moved(self):
        from steam_idle import folder_desk, folder_move
        later, went, gate = [], [], threading.Event()
        self.desk.start()
        self.run_jobs()
        self.file.write_text("played", encoding="utf-8")
        desk = folder_desk.Desk(lambda: self.s, lambda _s: None, later.append)
        desk.target(folder_move.SAVES, str(self.root / "new"))
        real = folder_move.Mover.copy
        with mock.patch.object(folder_move.Mover, "copy", lambda *a, **k: gate.wait(5) and real(*a, **k)):
            desk.start(desk.plan(), went.append)
            self.assertFalse(self.desk.start())
            self.play(100)
            self.assertTrue(self.desk.pending)                  # not forgotten, and the PC stays on for it
            gate.set()
            end = time.monotonic() + 10
            while not later and time.monotonic() < end:
                time.sleep(0.01)
        later.pop()()
        self.assertNotIsInstance(went[0], Exception)
        self.file.write_text("further", encoding="utf-8")
        self.desk.tick(300)
        self.run_jobs()
        self.assertEqual(sorted(b.tag for b in savegames.list_backups(self.root / "new", 100)), [TAG_AUTO, TAG_MANUAL])
        self.assertEqual(self.tags(), [])


if __name__ == "__main__":
    unittest.main()
