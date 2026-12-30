"""v3.4.2: the pages "Make room", "Play diary" and "What do I play today?" subtract the idling in the same way."""
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, dice_desk, diary_desk as dd, game_dice as gd, library, phones as ph, play_diary as pd, play_history, rank_engine, remote_server as rs, room_desk as rd, \
    room_guard as rg
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE
from steam_idle.storage import InstalledApp

DAY, HOUR = 86400, 3600
NOW = 1_800_000_000
SID = str(STEAMID64_BASE + 7)


def history(idle=(), ach=()):
    return play_history.History({"idle": dict(idle), "ach": dict(ach)})


def snapshot(appid=0, start=0.0, elapsed=0.0, completed=None):
    return SimpleNamespace(completed=completed or {}, running=[SimpleNamespace(appid=appid, start_hours=start, elapsed=elapsed)] if appid else [])


def room_item(game, h, now=NOW, played=0, seen=0, last=0):
    return rg.item_of(InstalledApp(game.appid, game.name, Path("/lib"), "x", 5, last), "D", game, played, h, False, now, seen)


class SameNumbersTest(unittest.TestCase):
    def test_three_pages_say_the_same(self):
        spans = [(0, 1), (0, 29), (0, 30), (0, 89), (0, 90), (0, 91), (0, 150), (0, 5000 * 60), (7, 7)]
        for minutes in (0, 1, 2, 3, 600):
            for span in spans:
                h, game = history(idle={1: [span]}, ach={1: [(span[0] + 20, span[1] + 11)]}), Game(1, "A", minutes)
                room, dice = room_item(game, h).minutes, gd.own_play([game], {}, h, NOW)[0][0].playtime_minutes
                diary = next((g.own for g in pd.owned([game], h)), 0)
                self.assertEqual((room, dice), (diary, diary), (minutes, span))
                self.assertGreaterEqual(room, 0)


class LiveHoursTest(unittest.TestCase):
    """Steam's hours are as old as the last load of the library, the history is not."""

    def test_what_was_idled_since_is_added_before_it_is_taken_off(self):
        engine = SimpleNamespace(games=[Game(1, "Runs", 600, recent_minutes=100), Game(2, "Ended", 60), Game(3, "Unlocks", 0), Game(4, "Quiet", 9)], _session_hours={2: 3.0},
                                 runners={"playtime": SimpleNamespace(snapshot=lambda: snapshot(1, 10.0, 2 * HOUR)), "achievements": SimpleNamespace(snapshot=lambda: snapshot(3, 0.0, HOUR))})
        now = rank_engine.played_now(engine)
        self.assertEqual([(g.playtime_minutes, g.recent_minutes) for g in now], [(720, 220), (180, 120), (60, 60), (9, 0)])
        self.assertEqual([g.playtime_minutes for g in engine.games], [600, 60, 0, 9])
        h = history({1: [(NOW - 2 * HOUR, NOW)], 2: [(NOW - 5 * HOUR, NOW - 3 * HOUR)]}, {3: [(NOW - HOUR, NOW)]})
        self.assertEqual([g.own for g in sorted(pd.owned(now, h), key=lambda g: g.appid)], [600, 60, 0, 9])
        self.assertTrue(room_item(now[0], h).lately)            # 100 real minutes in the last two weeks are still there

    def test_nothing_ran_and_a_program_that_is_not_ready(self):
        games = [Game(1, "A", 5)]
        self.assertEqual(rank_engine.played_now(SimpleNamespace(games=games)), games)
        self.assertEqual(rank_engine.played_now(SimpleNamespace(games=None, _session_hours={1: 9}, runners={})), [])


class DesksTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.steam, self.jobs, now = self.root / "steam", [], time.time()
        apps = self.steam / "steamapps"
        (apps / "common" / "Alpha").mkdir(parents=True)
        (apps / "appmanifest_10.acf").write_text(
            f'"AppState"\n{{\n "appid" "10"\n "name" "Alpha"\n "StateFlags" "4"\n "installdir" "Alpha"\n "SizeOnDisk" "{60 * rg.GIGA}"\n "LastPlayed" "{int(now)}"\n}}\n', encoding="utf-8")
        s = cfg.Settings(language="en", steam_id=SID, steam_path=str(self.steam))
        self.engine = SimpleNamespace(settings=s, t=Translator("en"), log=print, catalog=None, games=[Game(10, "Alpha", 600)], save_guard=None, _session_hours={10: 12.0}, runners={})
        self.engine.diary = self.diary = dd.DiaryDesk(self.engine, lambda: (), log=print, post=self.jobs.append, changed=lambda: None)
        self.room = rd.RoomDesk(self.engine, log=print, post=self.jobs.append, changed=lambda: None)
        # two hours were idled just now, and the recorder has not written them yet
        recorder = play_history.Recorder(lambda: cfg.DATA_DIR, lambda: SID)
        recorder._docs = {play_history.year_of(now): {"accounts": {SID: {"idle": {f"{int(now) - 2 * HOUR}-10": int(now)}}}, "names": {}}}
        for where, name, value in ((self.room.tools, "steam", lambda: self.steam), (play_history, "_recorder", recorder), (rd.play_detect, "running_appids", lambda: set())):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)

    def finish(self):
        end = time.monotonic() + 20
        while (self.room._thread is not None or self.diary._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def test_the_room_knows_the_last_minutes(self):
        self.room.start()
        self.finish()
        item = self.room.view.items[0]
        self.assertEqual((item.minutes, item.idled, item.played, item.lately), (600, True, 0, False))
        self.diary.start()
        self.finish()
        self.assertEqual((self.diary.view.library[0].total, self.diary.view.library[0].own), (720, 600))

    def test_the_dice_knows_them_too(self):
        desk = dice_desk.Desk(self.engine.settings, self.engine.t, rank_engine.played_now(self.engine), lambda: None)
        desk.load()
        self.assertEqual(desk._real[0][0].playtime_minutes, 600)

    def test_a_game_played_by_hand_and_idled_afterwards_is_not_suggested(self):
        end = int(time.time()) - 5 * DAY
        pd.save(cfg.DATA_DIR / pd.FILE_NAME, {"accounts": {SID: {"since": 1, "runs": {f"{end - HOUR}-10": end}, "told": {}}}, "names": {}}, 0, end)
        self.diary._read()
        self.room.start()
        self.finish()
        item = self.room.view.items[0]
        self.assertEqual((item.played, item.idled), (end, False))
        self.assertEqual(rg.why_keep(item, self.room.options, time.time()), rg.RECENT)
        self.engine.settings.room_real = False              # then Steam is believed, whatever it says
        self.room.start()
        self.finish()
        self.assertGreater(self.room.view.items[0].played, end)

    def test_one_library_by_two_names_counts_once(self):
        link = self.root / "link"
        try:
            link.symlink_to(self.steam, target_is_directory=True)
        except OSError:
            self.skipTest("no links here")
        other = self.root / "other"
        (other / "steamapps").mkdir(parents=True)
        (self.steam / "steamapps" / "libraryfolders.vdf").write_text(
            f'"libraryfolders"\n{{\n "0" {{ "path" "{link.as_posix()}" }}\n "1" {{ "path" "{other.as_posix()}" }}\n}}\n', encoding="utf-8")
        self.assertEqual(library.library_folders(self.steam), [self.steam, other])


class ButtonsTest(unittest.TestCase):
    def test_who_may_not_see_a_page_may_not_press_its_buttons(self):
        from tests.test_remote_server import call, free_port
        done, settings = [], cfg.Settings()
        bridge = SimpleNamespace(remote_status=lambda: {}, remote_action=lambda action, _body: done.append(action) or {"ok": True})
        server, code = rs.RemoteServer(bridge, version="0"), "ABCD2345"
        server.start(free_port(), code, host="127.0.0.1")
        self.addCleanup(server.stop)
        pages = {"room_keep": "room", "diary_look": "diary", "trophy_look": "trophies", "trophy_stop": "trophies", "saves_all": "saves", "shots_save": "shots", "level_look": "level", "check_look": "check", "paid_look": "paid", "wish_look": "wishes"}
        for action, page in pages.items():
            with mock.patch.object(type(server), "may_" + page, lambda _self, _who: False):
                self.assertEqual(call(server.port, "POST", "/api/v1/action", code, {"action": action})[0], 403, action)
            with mock.patch.object(type(server), "may_" + page, lambda _self, _who: True):
                self.assertEqual(call(server.port, "POST", "/api/v1/action", code, {"action": action})[0], 200, action)
        self.assertEqual(done, list(pages))
        self.assertEqual(ph.rights_from(settings)["remote_room"], "all")


if __name__ == "__main__":
    unittest.main()
