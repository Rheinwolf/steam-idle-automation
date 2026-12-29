"""v3.5.8: programs that start and end with the games. The programs are made up, only ``RealProcesses`` starts harmless ones of its own."""
from __future__ import annotations

import dataclasses
import json
import os
import re
import stat
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import (cache_store, companion_desk as cd, companion_run as run, companions as cp, config as cfg, folder_merge, folder_move,
                        i18n, remote_companions)
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game

i18n_companions = i18n.area("companions")

NOW = 1_798_000_000
LINUX = sys.platform.startswith("linux")


class Rules(unittest.TestCase):
    def test_options(self):
        usual = cp.options_from({})
        self.assertEqual(usual, cp.options_from(Settings()))
        self.assertEqual((usual["comp_on"], usual["comp_tell"], usual["comp_phone"], usual["comp_linger"]), (True, "trouble", False, 15))
        odd = cp.options_from({"comp_on": 1, "comp_tell": ["x"], "comp_linger": "9999", "comp_grace": float("nan"), "comp_keep": -4, "comp_never": [5, 0, True, "x", 5, -1]})
        self.assertEqual((odd["comp_on"], odd["comp_tell"], odd["comp_linger"], odd["comp_grace"], odd["comp_keep"], odd["comp_never"]), (True, "trouble", 600, 10, 0, [5]))

    def test_names(self):
        for file, name, link, process in ((r"C:\Program Files\obs\obs64.exe", "obs64", False, "obs64.exe"), ("/usr/bin/obs", "obs", False, "obs"), ("discord://", "discord", True, ""),
                                          (r"D:\x\Discord.lnk", "Discord", False, ""), ("/a/start.sh", "start", False, ""), ("mailto:x", "mailto", True, "")):
            p = cp.program_from({"file": file})
            self.assertEqual((p.name, p.link, cp.process_of(p)), (name, link, process), file)
        p = cp.program_from({"file": ' "C:\\a\\b.exe" ', "name": " My\nprogram ", "process": r"C:\x\real.exe", "wait": 9999, "end": "explode", "when": 3, "on": "no", "games": [5, 5, True, 0]})
        self.assertEqual((p.file, p.name, cp.process_of(p), p.wait, p.end, p.when, p.on, p.games), (r"C:\a\b.exe", "Myprogram", "real.exe", 600, "close", "start", True, (5,)))

    def test_bad_files(self):
        for file, bad in (("", True), ("obs.exe", True), ("../x", True), (r"C:\x.exe", False), ("/usr/bin/x", False), ("steam://run/5", False)):
            self.assertEqual(bool(cp.bad_file(cp.Program(file=file))), bad, file)

    def test_which_game(self):
        every, only = cp.Program(never=(5,)), cp.Program(games=(7, 9))
        self.assertEqual([cp.wanted_by(every, g) for g in ((), (5,), (5, 8), (9, 3))], [0, 0, 8, 3])
        self.assertEqual([cp.wanted_by(only, g) for g in ((), (5,), (9, 7))], [0, 0, 7])
        self.assertEqual((cp.with_game(every, 5, True).never, cp.with_game(every, 6, False).never), ((), (5, 6)))
        self.assertEqual((cp.with_game(only, 5, True).games, cp.with_game(only, 7, False).games), ((5, 7, 9), (9,)))

    def test_a_strange_file_does_no_harm(self):
        for junk in (None, [], "x", {"programs": 3, "runs": [], "past": {}}):
            self.assertEqual(cp.clean(junk), {"programs": {}, "runs": {}, "past": []})
        doc = cp.clean({"programs": {"../x": {"file": "/a"}, "abcdef": {"file": "/a", "at": -3}, "abcdee": {"at": 5}, "abcded": []},
                        "runs": {"pc": [{"id": "a", "pids": [[1, "x"], [5, ""], [6, "s"], ["7", "s"]]}, {"id": 5}], "b": 3}, "past": [{"at": 5, "what": "sung"}, {"at": 5, "what": "closed"}, 3]})
        self.assertEqual((sorted(doc["programs"]), doc["programs"]["abcdee"]), (["abcded", "abcdee", "abcdef"], {"at": 5}))
        self.assertEqual(doc["runs"], {"pc": [{"id": "a", "pids": ((6, "s"),), "game": 0, "at": 0}]})
        self.assertEqual(doc["past"], [{"at": 5, "name": "", "game": 0, "what": "closed"}])

    def test_the_later_change_counts(self):
        def doc(**programs):
            return {"programs": {k: {"at": at, "file": file} if file else {"at": at} for k, (at, file) in programs.items()}}
        a, b = doc(aaaaaa=(5, "/old"), bbbbbb=(9, "/a"), cccccc=(4, "/gone")), doc(aaaaaa=(6, "/new"), bbbbbb=(8, "/b"), cccccc=(5, ""))
        for got in (cp.combine(a, b), cp.combine(b, a), cp.combine(a, b, newer=False)):
            self.assertEqual({k: v.get("file") for k, v in got["programs"].items()}, {"aaaaaa": "/new", "bbbbbb": "/a", "cccccc": None})
        self.assertIs(folder_merge.JSON_RULES["companions.json"], cp.combine)
        one = {"past": [{"at": 5, "name": "x", "game": 1, "what": "closed"}]}
        self.assertEqual(len(cp.combine(one, one)["past"]), 1)

    def test_every_language(self):
        self.assertEqual(set(i18n_companions.TEXTS), set(LANGUAGE_NAMES))
        for lang, texts in i18n_companions.TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(sorted(re.findall(r"\{\w+\}", text)), sorted(re.findall(r"\{\w+\}", i18n_companions.TEXTS["en"][key])), (lang, key))
            for what in cp.WHATS:
                self.assertIn("comp_what_" + what, texts)


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.now, self.playing, self.logs, self.notes, self.pushes, self.jobs = float(NOW), set(), [], [], [], []
        self.engine = SimpleNamespace(settings=Settings(), games=[Game(10, "Alpha"), Game(20, "Beta"), Game(30, "Gamma")], t=Translator("en"))
        # the made-up programs of this PC
        self.procs, self.born, self.launched, self.closed, self.fails, self.stubborn = {}, 100, [], [], {}, set()
        for name, fn in (("launch", self._launch), ("born", lambda pid: (pid, "s") if pid in self.procs else None), ("called", self._called), ("close", self._close),
                         ("alive", lambda pids: [p for p in pids if p[0] in self.procs]), ("there", lambda p: self.fails.get(p.name, "")), ("FIND_SECONDS", 0.0)):
            mock.patch.object(run, name, fn).start()
        mock.patch.object(cd, "can_watch", lambda: True).start()
        mock.patch.object(remote_companions, "can_watch", lambda: True).start()
        self.desk = self.new()

    def new(self):
        return cd.CompanionDesk(self.engine, lambda: self.playing, log=self.logs.append, post=lambda fn: fn(), changed=lambda: None, clock=lambda: self.now,
                                desktop=lambda *a: self.notes.append(a), phone=lambda *a: self.pushes.append(a), thread=self.jobs.append)

    def _launch(self, p):
        if bad := self.fails.get(p.name):
            raise run.CannotStart(bad)
        self.launched.append(p.name)
        self.born += 1
        self.procs[self.born] = cp.process_of(p)
        return 0 if p.link else self.born

    def _called(self, name):
        return {pid for pid, n in self.procs.items() if name and n == name}

    def _close(self, pids, grace, force):
        mine = [p for p, _s in pids if p in self.procs]
        if not mine:
            return ""
        self.closed.append((mine, force))
        if self.stubborn & set(mine) and not force:
            return cp.STAYS
        for p in mine:
            del self.procs[p]
        return cp.FORCED if self.stubborn & set(mine) else cp.CLOSED

    def work(self):
        while self.jobs:
            self.jobs.pop(0)()

    def go(self, seconds, *playing, desk=None):
        """So many seconds with these games."""
        self.playing = set(playing) if None not in playing else None
        for _ in range(seconds):
            self.now += 1
            (desk or self.desk).tick(self.now)
            self.work()

    def add(self, name="OBS", **more):
        key = self.desk.put("", cp.Program(name=name, file=more.pop("file", f"/bin/{name}"), **more))
        self.work()
        return key

    def what(self):
        return [x.what for x in self.desk.past]


class Desk(Base):
    def test_with_the_game(self):
        self.add()
        self.go(10)
        self.go(10, 10)
        self.assertEqual((self.launched, self.desk.rows()[0].state), (["OBS"], cp.RUNNING))
        self.go(12)
        self.assertEqual(self.closed, [])               # the game may have crashed
        self.go(20)
        self.assertEqual((len(self.closed), self.procs, self.what()), (1, {}, ["started", "closed"]))
        self.go(10, 20)
        self.assertEqual(self.launched, ["OBS", "OBS"])
        self.assertEqual(self.notes, [])                # only when something goes wrong
        self.assertTrue(all("/bin" not in x for x in self.logs), self.logs)

    def test_from_one_game_to_the_next(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.go(8)
        self.go(30, 20)
        self.assertEqual((self.launched, self.closed), (["OBS"], []))

    def test_only_its_games(self):
        self.add(games=(10,))
        self.add("Mods", never=(10,))
        self.go(5)
        self.go(10, 10)
        self.assertEqual(self.launched, ["OBS"])
        self.go(10, 20)
        self.assertEqual(self.launched, ["OBS", "Mods"])
        self.engine.settings.comp_never = [30]
        self.go(40)
        self.go(10, 30)
        self.assertEqual(self.launched, ["OBS", "Mods"])

    def test_wait_and_change_of_mind(self):
        self.add(wait=30)
        self.go(5)
        self.go(10, 10)
        self.assertEqual((self.launched, self.desk.rows()[0].state), ([], cp.WAITING))
        self.go(60)                                     # the game was over before its turn
        self.assertEqual(self.launched, [])
        self.go(40, 10)
        self.assertEqual(self.launched, ["OBS"])

    def test_after_the_game(self):
        self.add(when=cp.STOP, wait=5)
        self.go(5)
        self.go(10, 10)
        self.assertEqual(self.launched, [])
        self.go(50)
        self.assertEqual((self.launched, self.closed), (["OBS"], []))
        self.go(60)
        self.assertEqual((self.launched, self.closed), (["OBS"], []))       # once, and it stays

    def test_what_ran_before_is_no_news(self):
        self.playing = {10}
        self.add()
        self.go(20, 10)
        self.assertEqual(self.launched, [])
        self.go(30)
        self.go(10, 10)
        self.assertEqual(self.launched, ["OBS"])

    def test_added_in_the_middle_of_a_game(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.add("Late")
        self.go(20, 10)
        self.assertEqual(self.launched, ["OBS"])

    def test_leave_and_force(self):
        self.add("Stay", end=cp.LEAVE)
        self.add("Rude", end=cp.FORCE)
        self.add("Deaf")
        self.go(5)
        self.go(10, 10)
        self.stubborn = set(self.procs)
        self.go(40)
        self.assertEqual(sorted(self.procs.values()), ["Deaf", "Stay"])
        self.assertEqual(sorted(self.what()), ["forced", "started", "started", "started", "stays"])
        self.assertEqual(self.notes, [("Programs for your games", "Deaf: did not want to close")])
        self.assertTrue(all(r.state == cp.READY for r in self.desk.rows()))

    def test_running_already(self):
        self.procs[5] = "OBS"
        self.add()
        self.go(5)
        self.go(10, 10)
        self.go(40)
        self.assertEqual((self.launched, self.closed, self.what()), ([], [], ["there"]))

    def test_the_person_closed_it(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.procs.clear()
        self.go(10, 10)
        self.assertEqual((self.desk.rows()[0].state, self.launched), (cp.READY, ["OBS"]))       # and it does not come back
        self.go(40)
        self.assertEqual(self.closed, [])

    def test_it_cannot_start(self):
        self.engine.settings.comp_phone = True
        self.add("Good")
        key = self.add("Bad")
        self.fails["Bad"] = cp.DENIED
        self.go(5)
        self.go(10, 10)
        self.assertEqual(self.launched, ["Good"])
        row = next(r for r in self.desk.rows() if r.id == key)
        self.assertEqual((row.state, row.trouble), (cp.FAILED, cp.DENIED))
        self.assertEqual((len(self.notes), len(self.pushes)), (1, 1))
        self.assertNotIn("Bad", self.pushes[0][2])      # without details nothing is named

    def test_nobody_can_say(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.go(100, None)
        self.assertEqual(self.closed, [])
        with mock.patch.object(cd, "can_watch", lambda: False):
            self.go(20, 20)
        self.assertEqual(self.launched, ["OBS"])

    def test_off(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.engine.settings.comp_on = False
        self.desk.options_changed()
        self.go(40)
        self.assertEqual(len(self.closed), 1)           # what is open is still closed
        self.go(10, 10)
        self.assertEqual((self.launched, self.desk.rows()[0].state), (["OBS"], cp.OFF))

    def test_by_hand(self):
        key = self.add()
        self.desk.start_now(key)
        self.work()
        self.go(5)
        self.go(10, 10)
        self.go(60)
        self.assertEqual((self.launched, self.closed), (["OBS"], []))
        self.desk.end_now(key)
        self.work()
        self.assertEqual((len(self.closed), self.what()), (1, ["started", "closed"]))

    def test_closed_while_it_is_still_looked_for(self):
        key = self.add()
        self.desk.start_now(key)
        self.desk.end_now(key)                          # the thread has not even begun
        self.go(6)
        self.assertEqual((self.procs, self.what()), ({}, ["started", "closed"]))

    def test_a_link(self):
        self.add("Chat", file="discord://")
        self.go(5)
        self.go(10, 10)
        self.go(40)
        self.assertEqual((self.launched, self.closed, self.desk.rows()[0].state), (["Chat"], [], cp.READY))

    def test_a_restart_in_the_middle(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.desk.close()
        self.assertEqual(self.closed, [])
        again = self.new()
        self.go(10, 10, desk=again)
        self.assertEqual((self.launched, again.rows()[0].state), (["OBS"], cp.RUNNING))
        self.go(40, desk=again)
        self.assertEqual((len(self.closed), self.procs), (1, {}))
        self.assertEqual(cp.load(self.desk._path())["runs"], {})

    def test_over_while_the_program_was_closed(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.desk.close()
        again = self.new()
        self.go(40, desk=again)
        self.assertEqual(len(self.closed), 1)

    def test_the_other_pc_is_left_alone(self):
        key = self.add()
        doc = cp.load(self.desk._path())
        doc["runs"]["other"] = [{"id": key, "pids": [[1234, "s"]], "game": 10, "at": 5}]
        self.desk._path().write_text(json.dumps(doc))
        self.go(5)
        self.go(10, 10)
        self.go(40)
        self.assertEqual(list(cp.load(self.desk._path())["runs"]), ["other"])

    def test_two_pcs_with_one_folder(self):
        key, other = self.add(), self.new()
        other.wake()
        other.put(key, dataclasses.replace(other.view[key], name="Renamed"))
        other.put("", cp.Program(name="Second", file="/bin/second"))
        self.now += 60
        self.desk.wake()
        self.assertEqual(sorted(p.name for p in self.desk.view.values()), ["Renamed", "Second"])
        self.desk.remove(key)
        self.now += 60
        other.wake()
        self.assertEqual([p.name for p in other.view.values()], ["Second"])

    def test_changed_on_the_other_pc_a_moment_ago(self):
        key, other = self.add(), self.new()
        other.wake()
        self.now += 2
        other.put(key, dataclasses.replace(other.view[key], args="--new"))
        self.now += 2
        self.desk.set_on(key, False)                    # nobody has looked at the list in between
        self.desk.set_game(key, 20, False)
        p = self.desk.view[key]
        self.assertEqual((p.args, p.on, p.never), ("--new", False, (20,)))

    def test_a_locked_file_is_not_replaced_by_its_backup(self):
        self.add()
        before = self.desk._path().read_bytes()
        with mock.patch.object(cp.safe_store, "last_status", lambda _p: cp.safe_store.STATUS_LOCKED):
            self.add("Second")
            self.assertEqual((self.desk._path().read_bytes(), len(self.desk.view)), (before, 2))
        self.go(5)
        self.assertEqual(len(cp.load(self.desk._path())["programs"]), 2)

    def test_deleted_while_it_runs(self):
        key = self.add()
        self.go(5)
        self.go(10, 10)
        self.desk.remove(key)
        self.go(40)
        self.assertEqual((self.closed, len(self.procs), self.desk.rows()), ([], 1, []))

    def test_a_full_disk_loses_nothing(self):
        with mock.patch.object(cp.safe_store, "atomic_write_json", side_effect=OSError("full")):
            self.add()
            self.assertEqual(len(self.desk.rows()), 1)
        self.go(10)
        self.assertEqual(len(cp.load(self.desk._path())["programs"]), 1)

    def test_the_folder_is_moving(self):
        self.add()
        self.go(5)
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.go(20, 10)
        self.assertEqual(self.launched, [])
        self.assertIn("companions", Path(folder_move.__file__).read_text(encoding="utf-8"))

    def test_too_many(self):
        self.assertTrue(all(self.desk.put("", cp.Program(name=str(i), file="/x")) for i in range(cp.PROGRAMS_MAX)))
        self.assertEqual(self.desk.put("", cp.Program(name="x", file="/x")), "")

    # -- v3.6.2: found while looking for mistakes ----------------------------------------------------
    def test_the_next_game_comes_while_it_is_closing(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        self.go(12)
        self.now += 60                                  # the game has long been over, now the program is asked to close
        self.desk.tick(self.now)
        self.assertEqual(len(self.jobs), 1)             # … and takes its time
        self.now, self.playing = self.now + 10, {20}
        self.desk.tick(self.now)
        self.assertEqual(self.launched, ["OBS"])
        self.work()
        self.go(12, 20)
        self.assertEqual((self.launched, len(self.closed), self.desk.rows()[0].state), (["OBS", "OBS"], 1, cp.RUNNING))

    def test_a_change_on_the_other_pc_counts_without_the_list(self):
        key = self.add()
        self.go(5)
        other = self.new()
        other._pc = "other"
        other._mine()
        self.now += 5
        other.set_on(key, False)
        self.go(20, 10)
        self.assertEqual((self.launched, self.desk.view[key].on), ([], False))

    def test_the_past_stays_empty(self):
        self.add()
        self.go(5)
        self.go(10, 10)
        other = self.new()
        other._pc = "other"
        other._mine()
        self.assertEqual(len(other._doc["past"]), 1)
        self.desk.clear_past()
        self.assertEqual(self.desk.past, ())
        self.now += 5
        other._note("", 0, cp.CLOSED)                   # it still has the old line in memory
        self.desk._fresh()
        self.desk._publish()
        self.assertEqual(self.what(), ["closed"])
        self.assertEqual(cp.combine({"past": [{"at": 5, "name": "x", "game": 1, "what": "closed"}]}, {"cleared": 6}), {"programs": {}, "runs": {}, "past": [], "cleared": 6})
        self.assertNotIn("cleared", cp.clean({"cleared": 1 << 40}))         # a clock that ran ahead

    def test_the_page_does_not_switch_it_on_again(self):
        key = self.add()
        seen = self.desk.view[key]
        self.desk.action("comp_set", {"id": key, "on": False})
        self.assertEqual(self.desk.edit(key, dataclasses.replace(seen, name="Studio")), key)
        self.assertEqual((self.desk.view[key].name, self.desk.view[key].on), ("Studio", False))

    def test_back_again_although_the_clock_was_put_back(self):
        key = self.add()
        p = self.desk.view[key]
        self.now += 5000
        self.desk.remove(key)
        self.now -= 5000
        self.desk.put(key, p)
        self.assertEqual(sorted(self.new_view()), [key])

    def new_view(self):
        desk = self.new()
        desk._mine()
        return desk.view

    def test_an_error_nobody_expected(self):
        self.add()
        self.go(5)
        with mock.patch.object(run, "launch", side_effect=RuntimeError("odd")):
            self.go(10, 10)
        self.assertEqual((self.what(), self.desk._busy, self.desk.rows()[0].state), (["broken"], {}, cp.FAILED))
        self.go(40)
        self.go(10, 10)
        with mock.patch.object(run, "close", side_effect=RuntimeError("odd")):
            self.go(40)
        self.assertEqual((self.what()[-2:], self.desk._busy), (["started", "stays"], {}))

    def test_no_thread_left(self):
        self.add()
        self.go(5)
        self.desk._thread = mock.Mock(side_effect=RuntimeError("can't start new thread"))
        self.go(10, 10)
        self.assertEqual((self.what(), self.desk._busy), (["broken"], {}))

    def test_history(self):
        self.engine.settings.comp_keep = 3
        self.add()
        for _ in range(3):
            self.go(5)
            self.go(10, 10)
            self.go(40)
        self.assertEqual(self.what(), ["closed", "started", "closed"])
        self.engine.settings.hidden_games = [10]
        self.assertEqual(self.desk.history("tools"), [])
        self.engine.settings.hidden_games = []
        self.assertEqual(self.desk.history("tools")[0][1], "Alpha")
        self.desk.clear_past()
        self.assertEqual((self.desk.past, cp.load(self.desk._path())["past"]), ((), []))
        self.engine.settings.comp_keep = 0
        self.go(10, 10)
        self.assertEqual(self.desk.past, ())

    def test_a_missing_file_shows_at_once(self):
        self.fails["OBS"] = cp.MISSING
        self.add()
        self.assertEqual(self.desk.rows()[0].trouble, cp.MISSING)
        self.fails.clear()
        self.now += 60
        self.desk.wake()
        self.work()
        self.assertEqual(self.desk.rows()[0].state, cp.READY)

    def test_games_not_loaded(self):
        self.engine.games = None
        self.add(games=(10,))
        self.go(5)
        self.go(10, 10)
        self.assertEqual(self.launched, ["OBS"])
        self.assertEqual(remote_companions.answer(self.desk)["items"][0]["games"], ["App 10"])

    def test_the_phone(self):
        key = self.add(games=(10, 20), args="--secret", folder="/home/me")
        self.engine.settings.hidden_games = [20]
        self.go(5)
        self.go(10, 10)
        page = remote_companions.answer(self.desk)
        self.assertEqual(page["items"], [{"id": key, "name": "OBS", "on": True, "state": "running", "trouble": "", "scope": "only", "games": ["Alpha"], "more": 0, "when": "start",
                                          "wait": 0, "end": "close"}])
        self.assertEqual((page["past"][0]["what"], page["past"][0]["game"]), ("started", "Alpha"))
        for secret in ("/bin", "secret", "/home", "Beta"):
            self.assertNotIn(secret, json.dumps(page))
        self.assertTrue(self.desk.action("comp_set", {"id": key, "on": False})["ok"])
        self.assertFalse(self.desk.view[key].on)
        for action, body in (("comp_set", {"id": "nope", "on": True}), ("comp_set", {"id": key, "on": "yes"}), ("comp_set", {"id": [], "on": True}), ("comp_start", {"id": key, "on": True})):
            self.assertFalse(self.desk.action(action, body)["ok"])

    def test_the_whole_answer_is_small(self):
        for i in range(cp.PROGRAMS_MAX):
            self.desk.put("", cp.Program(name="界" * 60, file="/x", games=tuple(range(1, 400))))
        self.engine.games = [Game(i, "界" * 120) for i in range(1, 400)]
        self.assertLess(len(json.dumps(remote_companions.answer(self.desk)).encode()), 900_000)


@unittest.skipUnless(LINUX, "processes of Linux")
class RealProcesses(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def script(self, name, text):
        path = self.root / name
        path.write_text("#!/bin/sh\n" + text)
        path.chmod(path.stat().st_mode | stat.S_IXUSR)
        return cp.program_from({"file": str(path)})

    def started(self, p):
        pid = run.launch(p)
        me = run.born(pid)
        self.assertIsNotNone(me)
        self.addCleanup(run.close, [me], 0, True)
        time.sleep(0.3)
        return me

    def test_start_and_close_with_its_children(self):
        p = dataclasses.replace(self.script("good.sh", 'echo "$1|$2" > out.txt; sleep 60 & echo $! > child.txt; wait\n'), args='"a b" $HOME')
        me = self.started(p)
        self.assertEqual((self.root / "out.txt").read_text(), "a b|$HOME\n")            # no shell in between
        child = int((self.root / "child.txt").read_text())
        self.assertEqual(run.close([me], 5, False), cp.CLOSED)
        time.sleep(0.3)
        self.assertFalse(run.alive([(child, run.handoff.pid_created(child) or "gone")]))
        self.assertEqual(run.close([me], 5, False), "")

    def test_one_that_does_not_listen(self):
        me = self.started(self.script("deaf.sh", "trap '' TERM; while :; do sleep 0.2; done\n"))
        self.assertEqual(run.close([me], 0.6, False), cp.STAYS)
        self.assertEqual(run.close([me], 0.3, True), cp.FORCED)

    def test_a_number_that_was_given_out_again(self):
        me = self.started(self.script("x.sh", "exec sleep 60\n"))
        self.assertEqual(run.close([(me[0], "another time")], 1, True), "")
        self.assertEqual(run.alive([me]), [me])

    def test_why_not(self):
        plain = self.root / "folder"
        plain.mkdir()
        odd = self.script("ok.sh", "exit 0\n")
        for p, what in ((cp.Program(file="/nowhere/x"), cp.MISSING), (cp.Program(file="x"), cp.MISSING), (cp.Program(file=str(plain)), cp.MISSING),
                        (dataclasses.replace(odd, folder="/nowhere"), cp.MISSING), (dataclasses.replace(odd, args='"open'), cp.ARGS)):
            with self.assertRaises(run.CannotStart) as got:
                run.launch(p)
            self.assertEqual(str(got.exception), what)

    def test_a_starter_on_the_desktop(self):
        """Many desktops mark them as programs, and none of them can be run."""
        path, seen = self.root / "x.desktop", []
        path.write_text("[Desktop Entry]\nType=Application\n")
        path.chmod(0o755)
        with mock.patch.object(run.subprocess, "Popen", side_effect=lambda command, **_k: seen.append(command) or SimpleNamespace(pid=5, wait=lambda: 0)):
            self.assertEqual(run.launch(cp.Program(file=str(path))), 0)
        self.assertEqual(seen, [["gio", "launch", str(path)]])

    def test_a_script_without_a_first_line(self):
        path = self.root / "plain.sh"
        path.write_text('echo "$1" > out.txt; sleep 60\n')
        path.chmod(0o755)
        me = self.started(cp.Program(file=str(path), args="hello"))
        self.assertEqual((self.root / "out.txt").read_text(), "hello\n")
        self.assertEqual(run.close([me], 5, False), cp.CLOSED)

    def test_the_helper_is_missing(self):
        """The file is there, so nobody is told that it is not."""
        path = self.root / "notes.txt"
        path.write_text("x")
        with mock.patch.object(run.subprocess, "Popen", side_effect=FileNotFoundError(2, "xdg-open")), self.assertRaises(run.CannotStart) as got:
            run.launch(cp.Program(file=str(path)))
        self.assertEqual(str(got.exception), cp.BROKEN)

    def test_find_by_name(self):
        me = self.started(cp.Program(file=os.path.realpath("/bin/sleep"), args="60"))
        name = os.path.basename(os.path.realpath("/bin/sleep"))
        self.assertIn(me[0], run.called(name.upper()))
        self.assertEqual(run.called(""), set())
        self.assertTrue(cp.same_name("Discord.exe", "discord"))
        self.assertFalse(cp.same_name(".exe", ""))
        self.assertIsInstance(run.running_now(), list)


class WithoutAWindow(unittest.TestCase):
    def test_the_server(self):
        """The real engine: a program is added, the phone sees it and switches it off, the self-destruction leaves it alone."""
        from steam_idle.headless import Engine, Options
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = Settings(language="en", hidden_games=[]), None
        launched, notes = [], []
        e._emit = lambda kind, value: notes.append(kind)
        e.companions._thread = lambda work: work()

        def finish():
            while not e.events.empty():
                e.events.get()()
        key = e.companions.put("", cp.Program(name="OBS", file="/bin/obs", process="nobody-is-called-that"))
        with mock.patch.object(cd, "can_watch", lambda: True), mock.patch.object(run, "launch", lambda p: launched.append(p.name) or 0), \
                mock.patch.object(run, "FIND_SECONDS", 0), mock.patch.object(e._companion_games, "foreign", side_effect=[set(), {10}, {10}]):
            e.companions.tick(100.0)
            with mock.patch.object(type(e), "boom_phase", "running"):
                e.companions.tick(200.0)
            self.assertEqual(launched, [])
            e.companions.tick(300.0)
            finish()
        self.assertEqual(launched, ["OBS"])
        self.assertIn("companions", notes)
        self.assertEqual([x["name"] for x in e.remote_companions()["items"]], ["OBS"])
        self.assertTrue(e.remote_action("comp_set", {"id": key, "on": False})["ok"])
        finish()
        self.assertFalse(e.remote_companions()["items"][0]["on"])
        e.companions.options_changed()
        e.companions.close()


if __name__ == "__main__":
    unittest.main()
