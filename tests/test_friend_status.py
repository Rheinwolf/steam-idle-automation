"""Invisible to the Steam friends while games idle (v3.2.9): when it hides, what comes back, and what Steam is asked."""
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, friend_status as fs, pc_power, remote_server, remote_settings, scheduler, steam_state, steamclient, worker
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.i18n import area

LANGS, TEXTS = (area("invisible").LANGS, area("invisible").TEXTS)

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
CODES = {"offline": 0, "online": 1, "busy": 2, "away": 3, "trade": 5, "invisible": 7}


class FakeSteam:
    """A Steam client with one signed-in person."""

    def __init__(self, code=1):
        self.code, self.state, self.links, self.deaf, self.mute, self.broken = code, steam_state.OK, [], False, False, False

    def read(self):
        return (None if self.mute or self.state != steam_state.OK else self.code), self.state

    def send(self, status):
        if self.broken:
            raise OSError("no steam.exe")
        self.links.append(status)
        if not self.deaf:
            self.code = CODES[status]


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / fs.FILE_NAME
        self.steam, self.now, self.hour, self.account = FakeSteam(), 1000.0, 12, "1"
        self.work, self.playing, self.ready, self.log, self.notes = {}, False, True, [], []
        self.s = Settings(inv_on=True)
        self.desk = self.new()

    def new(self, spawn=lambda fn: fn()):
        return fs.InvisibleDesk(lambda: self.s, lambda: Translator("en"), book=fs.Book(self.path), work=lambda: self.work,
                                read=self.steam.read, send=self.steam.send, account=lambda: self.account, playing=lambda: self.playing,
                                ready=lambda: self.ready, log=self.log.append, desktop=lambda _t, x: self.notes.append(x),
                                clock=lambda: self.now, hour=lambda: self.hour, sleep=lambda _s: None, spawn=spawn)

    def go(self, seconds=1, **work):
        if work:
            self.work = {k: v for k, v in work.items() if v}
        for _n in range(seconds):
            self.now += 1
            self.desk.tick(self.now)
        return self.desk.view.phase

    def written(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["accounts"] if self.path.exists() else {}


class Hiding(Base):
    def test_hides_before_the_first_game_and_comes_back(self):
        self.go()
        self.assertFalse(self.steam.links)
        self.assertTrue(self.desk.hold("playtime"))
        self.go()                                   # nothing runs yet, but somebody wants to start
        self.assertEqual((self.desk.view.phase, self.desk.view.before, self.desk.view.sure, self.steam.links), (fs.HIDDEN, "online", True, ["invisible"]))
        self.assertFalse(self.desk.hold("playtime"))
        self.assertEqual(self.written()["1"]["before"], "online")
        self.go(30, playtime=pc_power.BUSY)
        self.assertEqual(self.go(playtime=""), fs.BACK)
        self.go(58)
        self.assertEqual(self.steam.links, ["invisible"])
        self.go(3)
        self.assertEqual((self.desk.view.phase, self.steam.links, self.written()), (fs.IDLE, ["invisible", "online"], {}))
        self.assertIn("Your Steam status is back: Online.", self.log)
        self.assertFalse(self.notes)                # only trouble is worth a message

    def test_off_is_off(self):
        self.s.inv_on = False
        self.assertFalse(self.desk.hold("playtime"))
        self.go(5, playtime=pc_power.BUSY)
        self.assertEqual((self.steam.links, self.path.exists()), ([], False))

    def test_switched_off_meanwhile_comes_back_at_once(self):
        self.go(3, playtime=pc_power.BUSY)
        self.s.inv_on = False
        self.go()
        self.assertEqual(self.steam.links, ["invisible", "online"])

    def test_the_next_game_within_the_delay_keeps_it(self):
        self.go(3, cards=pc_power.BUSY)
        self.go(20, cards="")
        self.assertEqual(self.desk.view.phase, fs.BACK)
        self.assertTrue(self.desk.hold("cards"))
        self.go()
        self.assertEqual((self.desk.view.phase, self.steam.links), (fs.HIDDEN, ["invisible"]))

    def test_every_old_status_comes_back(self):
        for code, name in ((1, "online"), (2, "busy"), (3, "online"), (4, "online"), (5, "trade")):
            self.steam.code, self.steam.links = code, []
            self.s.inv_delay = 0
            self.desk = self.new()
            self.go(2, playtime=pc_power.BUSY)
            self.go(3, playtime="")
            self.assertEqual(self.steam.links, ["invisible", name], code)

    def test_who_was_hidden_before_stays_hidden(self):
        for code in (7, 0):
            self.steam.code, self.steam.links, self.s.inv_delay = code, [], 0
            self.desk = self.new()
            self.assertEqual(self.go(2, playtime=pc_power.BUSY), fs.HIDDEN)
            self.assertEqual(self.go(3, playtime=""), fs.IDLE)
            self.assertEqual((self.steam.links, self.steam.code, self.written()), ([], code, {}))

    def test_a_status_changed_by_hand_stays(self):
        self.s.inv_delay = 0
        self.go(3, playtime=pc_power.BUSY)
        self.steam.code = 2
        self.go(3, playtime="")
        self.assertEqual((self.steam.code, self.steam.links), (2, ["invisible"]))
        self.s.inv_respect = False
        self.steam.code = 1
        self.go(3, playtime=pc_power.BUSY)
        self.steam.code = 2
        self.go(3, playtime="")
        self.assertEqual(self.steam.code, 1)

    def test_fixed_status_afterwards(self):
        for after, end in (("away", 3), ("nothing", 7)):
            self.steam.code, self.s.inv_after, self.s.inv_delay = 1, after, 0
            self.go(3, playtime=pc_power.BUSY)
            self.go(3, playtime="")
            self.assertEqual((self.steam.code, self.written()), (end, {}), after)

    def test_what_counts_as_idling(self):
        self.s.inv_parts = ["playtime"]
        self.go(3, achievements=pc_power.BUSY, cards=pc_power.BUSY)
        self.assertFalse(self.desk.hold("cards"))
        self.go(3, playtime=pc_power.STANDBY)
        self.go(3, playtime=pc_power.SCHEDULE)
        self.assertFalse(self.steam.links)
        self.go(3, playtime=pc_power.PAUSED)
        self.assertEqual(self.steam.links, ["invisible"])
        self.s.inv_paused, self.s.inv_delay = False, 0
        self.go(3)
        self.assertEqual(self.steam.links, ["invisible", "online"])
        self.go(3, playtime=pc_power.TEST)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)

    def test_own_game_and_hours(self):
        self.go(3, playtime=pc_power.BUSY)
        self.playing = True
        self.go(9)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)
        self.s.inv_own = True
        self.go(9)
        self.assertEqual((self.desk.view.phase, self.steam.code), (fs.IDLE, 1))
        self.assertFalse(self.desk.hold("playtime"))
        self.playing = False
        self.go(9)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)
        self.s.inv_window, self.s.inv_from, self.s.inv_to = True, 22, 6
        self.go(3)
        self.assertEqual(self.steam.code, 1)
        self.hour = 23
        self.go(3)
        self.assertEqual(self.steam.code, 7)

    def test_shown_on_request_until_the_run_is_over(self):
        self.go(3, playtime=pc_power.BUSY)
        self.assertTrue(self.desk.action("inv_show")["ok"])
        self.go(2)
        self.assertEqual((self.steam.code, self.desk.view.skip, self.desk.hold("playtime")), (1, True, False))
        self.assertTrue(self.desk.action("inv_hide")["ok"])
        self.go(2)
        self.assertEqual(self.steam.code, 7)
        self.desk.skip()
        self.go(3, playtime="")
        self.assertFalse(self.desk.view.skip)
        self.assertFalse(self.desk.action("inv_what")["ok"])
        self.s.inv_on = False
        self.assertFalse(self.desk.action("inv_show")["ok"])


class Trouble(Base):
    def test_unknown_status_hides_nothing(self):
        self.steam.mute = True
        self.go(3, playtime=pc_power.BUSY)
        self.assertEqual((self.desk.view.phase, self.desk.view.why, self.steam.links, self.written()), (fs.FAILED, fs.WHY_UNKNOWN, [], {}))
        self.assertFalse(self.desk.hold("playtime"))        # the games go on
        self.go(200)
        self.assertEqual(len(self.notes), 1)                # said once
        self.s.inv_after = "online"
        self.desk.options_changed()
        self.go()
        self.assertEqual((self.desk.view.phase, self.desk.view.sure, self.steam.code), (fs.HIDDEN, False, 7))
        self.assertIn("(Steam does not confirm it.)", self.desk.state_text())

    def test_refused_and_without_steam_program(self):
        self.steam.deaf = True
        self.go(2, playtime=pc_power.BUSY)
        self.assertEqual((self.desk.view.why, self.written()), (fs.WHY_REFUSED, {}))
        self.steam.deaf = False
        self.go(60)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)
        self.desk, self.steam.broken, self.steam.code = self.new(), True, 1
        self.path.unlink()
        self.desk = self.new()
        self.go(2)
        self.assertEqual((self.desk.view.why, self.written()), (fs.WHY_OPEN, {}))

    def test_strict_holds_the_games(self):
        self.steam.deaf = True
        self.go(2, playtime=pc_power.BUSY)
        self.assertFalse(self.desk.hold("playtime"))
        self.s.inv_strict = True
        self.assertTrue(self.desk.hold("playtime"))
        self.now += 5000
        self.assertTrue(self.desk.hold("playtime"))

    def test_a_silent_steam_holds_twelve_seconds_at_most(self):
        waiting = []
        self.desk = self.new(spawn=waiting.append)
        self.assertTrue(self.desk.hold("playtime"))
        self.go(5)
        self.assertEqual((len(waiting), self.desk.hold("playtime")), (1, True))
        self.go(8)
        self.assertFalse(self.desk.hold("playtime"))

    def test_waiting_can_be_called_off(self):
        self.assertFalse(self.desk.wait("cards", lambda: True))
        self.go(2, cards=pc_power.BUSY)
        self.assertTrue(self.desk.wait("cards"))

    def test_steam_away_or_offline(self):
        self.ready = False
        self.go(5, playtime=pc_power.BUSY)
        self.assertEqual((self.steam.links, self.desk.hold("playtime")), ([], False))       # the link would start Steam
        self.ready, self.steam.state = True, steam_state.LOGGED_OUT                         # offline mode: nobody sees anything
        self.go(3)
        self.assertEqual((self.desk.view.phase, self.steam.links, self.desk.hold("playtime")), (fs.IDLE, [], False))
        self.steam.state = steam_state.OK
        self.go(20)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)

    def test_steam_restarted_and_forgot(self):
        self.steam.code = 2
        self.go(3, playtime=pc_power.BUSY)
        self.ready = False
        self.go(5)
        self.ready, self.steam.code = True, 1
        self.go(2)
        self.assertEqual((self.steam.code, self.written()["1"]["before"]), (7, "busy"))     # still what it was at the start

    def test_a_crash_is_made_good_at_the_next_start(self):
        self.go(3, playtime=pc_power.BUSY)
        self.work, self.s.inv_delay = {}, 0
        self.desk = self.new()
        self.go(3)
        self.assertEqual((self.steam.code, self.written(), self.desk.view.phase), (1, {}, fs.IDLE))

    def test_an_update_carries_on(self):
        self.steam.code = 2
        self.go(3, playtime=pc_power.BUSY)
        self.desk.close(update=True)
        self.assertEqual(self.steam.code, 7)
        self.desk = self.new()
        self.assertEqual(self.go(3), fs.HIDDEN)
        self.assertEqual((self.steam.links, self.desk.view.before), (["invisible"], "busy"))

    def test_the_end_of_the_program(self):
        self.go(3, playtime=pc_power.BUSY)
        self.desk.close()
        self.assertEqual((self.steam.code, self.written(), self.desk.hold("playtime")), (1, {}, False))
        self.desk = self.new()
        self.desk.close()
        self.assertEqual(self.steam.links, ["invisible", "online"])

    def test_the_end_waits_for_a_change_that_runs(self):
        jobs = []
        self.desk = self.new(spawn=jobs.append)
        self.go(playtime=pc_power.BUSY)
        thread = threading.Thread(target=self.desk.close)
        thread.start()
        jobs[0]()
        thread.join(10)
        self.assertEqual((self.steam.links, self.written()), (["invisible", "online"], {}))

    def test_another_account_is_left_alone(self):
        self.go(3, playtime=pc_power.BUSY)
        self.account, self.steam.code = "2", 2
        self.ready = False
        self.go(1, playtime="")
        self.ready, self.s.inv_delay = True, 0
        self.go(3)
        self.assertEqual((self.steam.code, self.desk.view.phase, list(self.written())), (2, fs.IDLE, ["1"]))
        self.account, self.steam.code, self.ready = "1", 7, False       # back again, still invisible
        self.go()
        self.ready = True
        self.go(3)
        self.assertEqual((self.steam.code, self.written()), (1, {}))

    def test_account_switch_does_not_wait(self):
        self.go(3, playtime=pc_power.BUSY)
        self.work = {"playtime": pc_power.ENDING}
        self.desk.tick(self.now + 1, leaving=True)
        self.assertEqual(self.steam.code, 7)
        self.work = {}
        self.desk.tick(self.now + 2, leaving=True)
        self.assertEqual(self.steam.code, 1)

    def test_account_switch_waits_for_the_old_status(self):
        """v3.3.2: Steam was closed before the link had been sent, so friends saw the person as invisible for good."""
        jobs = []
        self.desk = self.new(spawn=jobs.append)

        def step(seconds=1):
            self.now += seconds
            self.desk.tick(self.now, leaving=True)

        self.assertFalse(self.desk.returning())
        self.go(playtime=pc_power.BUSY)
        jobs.pop()()
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)
        self.work = {}
        self.assertTrue(self.desk.returning())
        step()
        self.assertTrue(self.desk.returning())
        jobs.pop()()
        self.assertEqual((self.steam.code, self.desk.returning()), (1, False))
        self.go(playtime=pc_power.BUSY)
        jobs.pop()()
        self.work = {}
        self.assertTrue(self.desk.returning())
        step(fs.LEAVE_SECONDS + 1)
        self.assertFalse(self.desk.returning(), "a Steam that says nothing must not stop the switch")
        self.ready = False
        self.go()
        self.assertFalse(self.desk.returning())

    def test_what_will_not_come_back_is_said(self):
        self.s.inv_delay = 0
        self.go(3, playtime=pc_power.BUSY)
        self.steam.deaf = True
        self.go(200, playtime="")
        self.assertEqual((self.desk.view.phase, self.desk.view.why, len(self.notes)), (fs.FAILED, fs.WHY_STUCK, 1))
        self.assertIn("Online", self.desk.state_text())
        self.steam.deaf, self.steam.code = False, 1
        self.go(3, playtime=pc_power.BUSY)
        self.assertEqual(self.desk.view.phase, fs.HIDDEN)

    def test_broken_note(self):
        self.s.inv_delay = 0
        for text in ("", "{", "[]", '{"accounts": []}', '{"accounts": {"1": 3}}', '{"accounts": {"1": {"set": "x"}}}'):
            self.path.write_text(text, encoding="utf-8")
            self.desk = self.new()
            self.go(3)
            self.assertEqual((self.steam.links, self.desk.view.phase), ([], fs.IDLE), text)


class Settled(unittest.TestCase):
    def test_options(self):
        fresh = Settings()
        for key, value in fs.options_from({}).items():
            self.assertEqual(getattr(fresh, key), value, key)
        o = fs.options_from({"inv_on": "yes", "inv_delay": 99999, "inv_from": None, "inv_status": "online", "inv_parts": ["cards", "x"], "inv_tell": []})
        self.assertEqual((o["inv_on"], o["inv_delay"], o["inv_from"], o["inv_status"], o["inv_parts"], o["inv_tell"]), (False, 3600, 8, "invisible", ["cards"], "trouble"))

    def test_texts(self):
        for lang in LANGS:
            self.assertEqual(TEXTS[lang].keys(), TEXTS["en"].keys())
            self.assertTrue(all(TEXTS[lang].values()), lang)

    def test_phone(self):
        self.assertLessEqual({"action:inv_show", "action:inv_hide"}, set(remote_server.CAPABILITIES))
        self.assertEqual(remote_settings.BUTTONS["invisible"], ("inv_show", "inv_hide"))

    def test_gate_of_the_scheduler(self):
        s = scheduler.Scheduler([scheduler.Game(10, "A")], Settings(), set(), log=lambda _x: None, on_change=lambda *_a: None, dll="x")
        s.hold = lambda: True
        with mock.patch.object(scheduler, "Job") as job:
            s._fill()
            self.assertEqual((job.called, len(s.pending)), (False, 1))
            s.hold = lambda: False
            s._fill()
            self.assertTrue(job.called)


class Asking(unittest.TestCase):
    def test_worker_prints_the_status(self):
        for args, wanted in ((["--persona"], True), (["--probe"], False)):
            session = mock.Mock(persona_state=mock.Mock(return_value=7), logged_on=mock.Mock(return_value=True))
            out = io.StringIO()
            with mock.patch.object(worker, "SteamClientSession", return_value=session), mock.patch.object(worker, "find_dll"), \
                    mock.patch.dict(os.environ), contextlib.redirect_stdout(out):
                os.environ.pop("SteamAppId", None)
                self.assertEqual(worker.probe(worker.parse_args(["--appid", "480", *args])), worker.EXIT_OK)
            self.assertEqual("persona 7" in out.getvalue(), wanted)

    def test_answer_is_read(self):
        def run(text, code=0):
            done = mock.Mock(returncode=code, stdout=text.encode())
            with mock.patch.object(steam_state, "find_steamclient", return_value=Path("x")), \
                    mock.patch.object(steam_state.subprocess, "run", return_value=done) as call:
                answer = steam_state.persona()
            self.assertIn("--persona", call.call_args[0][0])
            self.assertNotIn("SteamAppId", call.call_args[1]["env"])        # or a game would show up
            return answer
        self.assertEqual(run("[0] STATUS persona 7\n[0] STATUS probe ok\n"), (7, steam_state.OK))
        self.assertEqual(run("[0] persona: Steam refused\n[0] STATUS probe ok\n"), (None, steam_state.OK))
        self.assertEqual(run("ConnectToGlobalUser: nobody", 3), (None, steam_state.LOGGED_OUT))
        with mock.patch.object(steam_state, "find_steamclient", return_value=None):
            self.assertEqual(steam_state.persona(), (None, steam_state.NO_LIBRARY))

    def test_interface(self):
        session = steamclient.SteamClientSession.__new__(steamclient.SteamClientSession)
        session.initialized, session._client, session._user, session._pipe = True, 1, 2, 3
        asked = []

        def friends(_client, _user, _pipe, version):
            asked.append(version)
            return 0 if version == b"SteamFriends017" else 99
        with mock.patch.object(session, "_client_fn", return_value=friends) as fn, \
                mock.patch.object(steamclient, "_vtable_fn", return_value=lambda _ptr: 3) as slot:
            self.assertEqual(session.persona_state(), 3)
        self.assertEqual((fn.call_args[0][0], slot.call_args[0][:2], len(asked)), ("GetISteamFriends", (99, 2), 2))
        session.initialized = False
        with self.assertRaises(steamclient.SteamworksError):
            session.persona_state()


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class Window(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def test_settings_and_engine(self):
        from steam_idle import remote_details
        from steam_idle.qt_ui import part_invisible, window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)     # Windows: the cache may still be open
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        with mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None):
            win = qw.MainWindow(Settings(language="en", inv_on=True), Translator("en"))
            self.addCleanup(win.deleteLater)
            engine = win.live.engine
            win.live.post = lambda fn: fn()
            part = part_invisible.InvisibleState(mock.Mock(win=win, t=win.t, s=win.live.engine.settings), win)
            part.sync()
            self.assertEqual((part.state.text()[:6], part.show_btn.isHidden(), part.hide_btn.isHidden()), ("Ready:", True, True))
            engine.invisible._show(phase=fs.HIDDEN, status="invisible", sure=True)
            part.sync()
            self.assertEqual((part.state.text(), part.show_btn.isHidden()), ("Hidden from your friends. Steam status: Invisible.", False))
            part.show_btn.click()
            self.assertTrue(engine.invisible.view.skip)
            part.sync()
            self.assertEqual((part.show_btn.isHidden(), part.hide_btn.isHidden()), (True, False))
            block = remote_details.overview(engine.remote_snapshot())["invisible"]
            self.assertEqual((block["on"], block["phase"], block["status"], block["skip"], block["left"]), (True, "hidden", "invisible", True, 0))
            json.dumps(block)
            self.assertTrue(engine.remote_action("inv_hide", {})["ok"])
            self.assertFalse(engine.invisible.view.skip)
            runner = mock.Mock(fixed_seconds=None)
            with mock.patch.object(engine, "_apply_pauses"), mock.patch.object(engine.invisible, "hold", return_value=True) as hold:
                engine._run("playtime", runner)
                self.assertTrue(runner.hold())
                hold.assert_called_once_with("playtime")
            engine.runners.clear()


if __name__ == "__main__":
    unittest.main()
