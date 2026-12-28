"""Screenshots that are copied by themselves (v3.3.8): the rules, the desk and what a phone gets. Every Steam folder is made up."""
import base64
import errno
import json
import os
import shutil
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, folder_move, media_library as ml, media_tools, remote_shots, shot_guard as sg, shot_guard_desk as sd
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.savegames import STEAMID64_BASE

from test_media_library import LONG, make_steam

NAMES = {"220": "Half-Life 2", LONG: "My Emulator"}
OLD = 1_600_000_000


def options(**kw):
    return sg.options_from({"ssg_on": True, "ssg_free_mb": 0, **kw})


def name(game):
    return NAMES.get(game, f"App {game}")


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam, self.out = make_steam(self.root / "steam"), self.root / "out"
        for p in (self.steam / "userdata").rglob("*.*"):
            os.utime(p, (OLD, OLD))

    def shots(self):
        return ml.scan_shots(self.steam, 7).shots

    def copies(self):
        return sorted(p.relative_to(self.out).as_posix() for p in self.out.rglob("*") if p.is_file())

    def before(self):
        return {str(p): (p.read_bytes(), p.stat().st_mtime) for p in (self.steam / "userdata").rglob("*") if p.is_file()}

    def add(self, file, data=b"new", game="220", age=100.0):
        path = self.steam / "userdata/7/760/remote" / game / "screenshots" / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        os.utime(path, (time.time() - age, time.time() - age))
        return path


class RuleTest(Base):
    def copy(self, book=None, **kw):
        book = book or sg.Book()
        book.use(self.out)
        todo, _fresh = sg.todo(self.shots(), book, options(**kw), (), time.time())
        return book, sg.copy_all(todo, book, name, options(**kw))

    def test_options_are_checked(self):
        o = sg.options_from({"ssg_on": 1, "ssg_wait": 1, "ssg_every": "x", "ssg_free_mb": -5, "ssg_scope": "some", "ssg_layout": [], "ssg_games": [3, "4", True, -1, 3], "ssg_dir": 7})
        self.assertEqual((o["ssg_on"], o["ssg_wait"], o["ssg_every"], o["ssg_free_mb"], o["ssg_scope"], o["ssg_layout"], o["ssg_games"], o["ssg_dir"]),
                         (False, 5, 60, 0, "all", "game", [3], ""))
        self.assertEqual(sg.options_from(cfg.Settings()), sg.options_from({}))
        self.assertFalse(cfg.Settings().ssg_on)
        self.assertEqual(cfg.Settings().remote_shot_pics, "off")

    def test_readable_names_one_folder_per_game_and_steam_untouched(self):
        before = self.before()
        book, got = self.copy()
        self.assertEqual((got.count, got.problems, got.size), (4, [], 470))
        self.assertEqual(self.copies(), ["Half-Life 2/Half-Life 2 2025-01-01 00-00-00.png", "Half-Life 2/Half-Life 2 2026-01-02 03-04-05.jpg",
                                         "Half-Life 2/Half-Life 2 2026-01-02 03-04-06.jpg", "My Emulator/My Emulator 2024-01-01 00-00-00.jpg"])
        self.assertEqual(self.before(), before)
        self.assertEqual(self.copy(book)[1].count, 0)

    def test_every_order_of_folders(self):
        shot = next(s for s in self.shots() if s.path.name == "20260102030405_1.jpg")
        want = {"game": "G/", "game_year": "G/2026/", "year_game": "2026/G/", "month": "2026-01/", "flat": ""}
        for layout, folder in want.items():
            self.assertEqual(sg.place(shot, "G", options(ssg_layout=layout)), folder + "G 2026-01-02 03-04-05.jpg")
        self.assertEqual(sg.place(shot, "G", options(ssg_readable=False)), "G/20260102030405_1.jpg")

    def test_nothing_at_the_target_is_replaced(self):
        mine = self.out / "Half-Life 2/Half-Life 2 2026-01-02 03-04-05.jpg"
        mine.parent.mkdir(parents=True)
        mine.write_bytes(b"my own")
        _book, got = self.copy()
        self.assertEqual((got.count, mine.read_bytes()), (4, b"my own"))
        self.assertIn("Half-Life 2/Half-Life 2 2026-01-02 03-04-05 (2).jpg", self.copies())

    def test_a_lost_book_makes_no_doubles(self):
        self.copy()
        before = self.copies()
        _book, got = self.copy()
        self.assertEqual((got.count, got.same, self.copies()), (0, 4, before))

    def test_a_deleted_copy_only_comes_back_when_asked(self):
        book, _got = self.copy()
        (self.out / self.copies()[0]).unlink()
        self.assertEqual(self.copy(book)[1].count, 0)
        self.assertEqual(book.forget_missing(map(sg.key_of, self.shots())), 1)
        self.assertEqual(self.copy(book)[1].count, 1)

    def test_which_ones(self):
        book, now = sg.Book(since=1767323045.5), time.time()

        def files(hidden=(), **kw):
            return [s.path.name for s in sg.todo(self.shots(), book, options(**kw), hidden, now)[0]]
        self.assertEqual(len(files()), 4)
        self.assertEqual(files(ssg_past=False), ["20260102030406_1.jpg"])
        self.assertEqual(files(ssg_scope="only", ssg_games=[int(LONG)]), ["20240101000000_1.jpg"])
        self.assertEqual(files(ssg_scope="except", ssg_games=[220]), ["20240101000000_1.jpg"])
        self.assertEqual(files(hidden=[220]), ["20240101000000_1.jpg"])
        self.assertEqual(len(files(hidden=[220], ssg_hidden=True)), 4)

    def test_a_picture_still_being_written_waits(self):
        self.add("20260505050505_1.jpg", age=0.5)
        todo, fresh = sg.todo(self.shots(), sg.Book(), options(), (), time.time())
        self.assertEqual((len(todo), fresh), (4, 1))

    def test_a_full_drive_stops_before_it_is_full(self):
        book = sg.Book(root=str(self.out))
        got = sg.copy_all(sg.todo(self.shots(), book, options(), (), time.time())[0], book, name, options(ssg_free_mb=1), free=lambda _p: sg.MB + 60)
        self.assertEqual((got.full, got.count, len(self.copies())), (True, 1, 1))       # 20 bytes fit, the next 50 do not

    def test_a_copy_that_breaks_off_leaves_no_half_file(self):
        with mock.patch.object(sg, "_same", return_value=False):
            book, got = self.copy()
        self.assertEqual((got.count, len(got.problems), self.copies(), book.files), (0, 4, [], {}))

    def test_a_file_that_comes_up_in_between_stays(self):
        """v3.3.9: a cloud service puts its file there while ours is being written."""
        theirs = self.out / "Half-Life 2/Half-Life 2 2026-01-02 03-04-05.jpg"
        real = sg.filecmp.clear_cache

        def meanwhile():
            if os.path.exists(f"{theirs}{sg.PART}") and not theirs.exists():
                theirs.write_bytes(b"theirs")
            real()
        for link in (os.link, mock.Mock(side_effect=OSError(errno.EPERM, "no hard links here"))):
            with mock.patch.object(sg.filecmp, "clear_cache", meanwhile), mock.patch.object(sg.os, "link", link):
                _book, got = self.copy()
            self.assertEqual((got.count, got.problems, theirs.read_bytes()), (4, [], b"theirs"))
            self.assertEqual([p for p in self.copies() if sg.PART in p], [])
            shutil.rmtree(self.out)

    def test_an_unfinished_copy_of_somebody_else_is_not_written_to(self):
        """v3.3.9: not even if it is a link that leads to a picture of Steam."""
        before = self.before()
        folder = self.out / "Half-Life 2"
        folder.mkdir(parents=True)
        original = next(s.path for s in self.shots() if s.path.name == "20260102030406_1.jpg")
        link = folder / ("Half-Life 2 2026-01-02 03-04-05.jpg" + sg.PART)
        try:
            link.symlink_to(original)
        except OSError:
            self.skipTest("Windows only lets administrators make links")
        other = folder / ("Half-Life 2 2026-01-02 03-04-06.jpg" + sg.PART)
        other.write_bytes(b"of another PC")
        self.assertEqual(self.copy()[1].count, 4)
        self.assertEqual(self.before(), before)
        self.assertEqual((link.is_symlink(), other.read_bytes()), (True, b"of another PC"))

    def test_what_a_crash_left_behind_goes(self):
        left = self.out / "My Emulator" / ("My Emulator 2024-01-01 00-00-00.jpg" + sg.PART)
        left.parent.mkdir(parents=True)
        left.write_bytes(b"half")
        with mock.patch.object(sg, "STALE", -1.0):
            self.copy()
        self.assertEqual([p for p in self.copies() if sg.PART in p], [])

    def test_bad_pictures_do_not_hold_up_the_others(self):
        """v3.3.9: three pictures nobody can read were the oldest ones, and nothing newer was ever copied."""
        self.add("20270101000000_1.jpg", game=LONG)
        real = sg.copy_one

        def one(shot, *a):
            if shot.game == "220":
                raise OSError("unreadable")
            return real(shot, *a)
        with mock.patch.object(sg, "copy_one", one):
            _book, got = self.copy()
        self.assertEqual((got.count, len(got.problems), got.bad), (2, 3, {"220"}))

    def test_a_drive_that_is_full_all_the_same(self):
        for keep in (0, 1):
            with mock.patch.object(sg, "copy_one", side_effect=OSError(errno.ENOSPC, "No space left on device")):
                _book, got = self.copy(ssg_free_mb=keep)
            self.assertEqual((got.full, got.problems), (True, []))
        self.assertIn("is full", sd.error_text(Translator("en"), sd.FULL, "", options(ssg_free_mb=0)))
        self.assertIn("5 MB", sd.error_text(Translator("en"), sd.FULL, "", options(ssg_free_mb=5)))

    def test_where_the_copies_go(self):
        with mock.patch.object(sg, "pictures_folder", lambda: self.root / "Pictures"):
            self.assertEqual(sg.target(options(ssg_dir="")), self.root / "Pictures" / sg.FOLDER)
            self.assertEqual(sg.target(options(ssg_dir="my shots")), self.root / "Pictures/my shots")     # not where the program was started
            somebody = sg.target(options(ssg_dir="~nobody-of-that-name/x"))
            self.assertEqual((somebody.is_absolute(), somebody.name), (True, "x"))
        self.assertEqual(sg.target(options(ssg_dir=str(self.out))), self.out)

    def test_the_folder_of_steam_is_seen_whatever_it_is_called(self):
        real = os.path.samefile
        with mock.patch.object(sg.os.path, "samefile", lambda a, b: real(str(a).replace("STEAM", "steam"), b)):     # as a Mac answers
            self.assertTrue(sg.within(Path(str(self.steam).replace("steam", "STEAM")) / "userdata/7/new", self.steam / "userdata"))
        self.assertFalse(sg.within(self.out, self.steam / "userdata"))

    def test_folders_keep_their_name(self):
        book = sg.Book()
        self.assertEqual(book.folder("1", "App 1"), "App 1")
        self.assertEqual(book.folder("1", "Doom: Eternal"), ml.safe_name("Doom: Eternal"))
        self.assertEqual(book.folder("1", "Renamed"), ml.safe_name("Doom: Eternal"))
        self.assertEqual(book.folder("2", "DOOM: eternal"), ml.safe_name("DOOM: eternal") + " (2)")
        self.assertNotIn("/", book.folder("3", "../../etc"))

    def test_the_book_is_read_back_and_merged(self):
        book, _got = self.copy()
        file = self.root / "book.json"
        sg.save(file, book)
        self.assertEqual(sg.load(file), book)
        self.assertEqual(sg.book_from({"files": {"a": 1, "b": "x"}, "since": True, "root": 5}), sg.Book(files={"b": "x"}))
        a, b = sg.book_to(sg.Book("r", 5, {"x": "1"}, {})), sg.book_to(sg.Book("r", 3, {"y": "2"}, {}))
        self.assertEqual(sg.merge(a, b, True), {"version": 1, "root": "r", "since": 3, "folders": {}, "files": {"x": "1", "y": "2"}})
        self.assertEqual(sg.merge(a, sg.book_to(sg.Book("other", 3)), False)["root"], "r")

    def test_the_rows_count_what_steam_no_longer_has(self):
        book, _got = self.copy()
        next(s for s in self.shots() if s.path.suffix == ".png").path.unlink()
        rows = {r.game: r for r in sg.rows_of(self.shots(), book, name, (7,))}
        self.assertEqual((rows["220"].shots, rows["220"].saved, rows["220"].kept), (2, 2, 1))
        book.files["8/440/20250101000000_1.jpg"] = "x"
        self.assertNotIn("440", {r.game for r in sg.rows_of(self.shots(), book, name, (7,))})


class DeskTest(Base):
    def setUp(self):
        super().setUp()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=str(STEAMID64_BASE + 7), ssg_on=True, ssg_dir=str(self.out), ssg_free_mb=0, ssg_tell="all")
        self.lines, self.jobs, self.pc, self.phone, self.sent, self.playing = [], [], [], [], [], set()
        engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None, games=[SimpleNamespace(appid=220, name="Half-Life 2")])
        for where, what, value in ((media_tools, "find_steam_folder", lambda _p: self.steam), (sd, "can_watch", lambda: True)):
            p = mock.patch.object(where, what, value)
            p.start()
            self.addCleanup(p.stop)
        self.desk = sd.ShotDesk(engine, lambda: self.playing, log=self.lines.append, post=self.jobs.append, changed=lambda: None,
                                desktop=lambda *a: self.pc.append(a), phone=lambda *a: self.phone.append(a), out=lambda *a: self.sent.append(a))

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def by_hand(self, again=False):
        self.assertTrue(self.desk.start(again))
        self.run_jobs()

    def test_after_the_start_then_after_playing(self):
        self.desk.tick(0)
        self.desk.tick(sd.START_SECONDS - 1)
        self.assertIsNone(self.desk._thread)
        self.desk.tick(sd.START_SECONDS + 10)
        self.run_jobs()
        self.assertEqual(len(self.copies()), 4)
        self.assertEqual(self.pc[0][1], "Screenshots copied: Half-Life 2 (3), " + self.desk.tools.namer()(LONG) + " (1)")
        self.assertNotIn("Half-Life", self.phone[0][2])
        self.add("20260505050505_1.jpg")
        self.playing = {220}
        self.desk.tick(100)
        self.playing = set()
        self.desk.tick(200)
        self.assertTrue(self.desk.pending)
        self.desk.tick(215)
        self.run_jobs()
        self.assertEqual((len(self.copies()), self.desk.view.last.done, self.desk.pending), (5, 1, False))

    def test_the_regular_look(self):
        self.s.ssg_play, self.s.ssg_start, self.s.ssg_every = False, False, 10
        self.desk.tick(0)
        self.desk.tick(599)
        self.assertIsNone(self.desk._thread)
        self.desk.tick(700)
        self.run_jobs()
        self.assertEqual(len(self.copies()), 4)

    def test_off_means_off_but_the_button_works(self):
        self.s.ssg_on = False
        self.desk.tick(0)
        self.desk.tick(5000)
        self.assertIsNone(self.desk._thread)
        self.by_hand()
        self.assertEqual((len(self.copies()), self.pc), (4, []))
        self.assertIn("Copied: 4", sd.status_text(Translator("en"), self.desk.view, self.desk.options))

    def test_nothing_new_says_nothing(self):
        self.by_hand()
        self.lines.clear()
        self.desk._first = False
        self.desk.options_changed()
        self.desk.tick(1000)
        self.assertIsNotNone(self.desk._thread)
        self.run_jobs()
        self.assertEqual((self.lines, self.pc, self.desk.view.last.done), ([], [], 4))

    def test_again(self):
        self.by_hand()
        (self.out / self.copies()[0]).unlink()
        self.by_hand()
        self.assertEqual(len(self.copies()), 3)
        self.by_hand(again=True)
        self.assertEqual(len(self.copies()), 4)

    def test_again_without_the_drive_forgets_nothing(self):
        self.by_hand()
        book = sg.load(self.desk._book())
        self.out.rename(self.root / "pulled out")
        self.out.write_text("")
        self.by_hand(again=True)
        self.assertEqual(self.desk.view.error, sd.FAILED)
        self.assertEqual(sg.load(self.desk._book()), book)
        self.out.unlink()
        (self.root / "pulled out").rename(self.out)
        gone = next(s for s in self.shots() if s.path.suffix == ".png")
        gone.path.unlink()
        (self.out / book.files[sg.key_of(gone)]).rename(self.root / "moved.png")
        self.by_hand(again=True)
        self.assertIn(sg.key_of(gone), sg.load(self.desk._book()).files)         # it cannot be made again anyway

    def test_the_pc_stays_on_for_a_picture_that_is_still_being_written(self):
        self.desk._first = False
        self.add("20260505050505_1.jpg", age=0.5)
        self.desk.tick(100)
        self.run_jobs()
        self.assertEqual((len(self.copies()), self.desk.pending), (4, True))
        self.add("20260505050505_1.jpg")
        self.desk.tick(200)
        self.run_jobs()
        self.assertEqual((len(self.copies()), self.desk.pending), (5, False))

    def test_a_list_that_could_not_be_read_does_not_swallow_the_report(self):
        self.s.ssg_tell = "trouble"
        with mock.patch.object(media_tools, "find_steam_folder", lambda _p: None):
            self.desk.wake()
            self.run_jobs()
            self.assertEqual(self.pc, [])
            self.desk._first = False
            self.desk.tick(100)
            self.run_jobs()
        self.assertEqual((self.desk.view.error, len(self.pc)), (sd.NO_STEAM, 1))

    def test_never_into_steams_own_folder(self):
        self.s.ssg_dir = str(self.steam / "userdata/7/760/remote")
        before = self.before()
        self.by_hand()
        self.assertEqual((self.desk.view.error, self.before()), (sd.INSIDE, before))

    def test_trouble_is_said_once_and_without_paths(self):
        self.s.ssg_tell = "trouble"
        self.out.write_text("a file, not a folder")
        for at in (100, 2000, 4000):
            self.desk._due, self.desk._first = 0.0, False
            self.desk.tick(at)
            self.run_jobs()
        self.assertEqual((self.desk.view.error, len(self.pc), len(self.phone)), (sd.FAILED, 1, 1))
        self.assertNotIn(str(self.root), self.phone[0][1] + self.phone[0][2] + self.sent[0][1])
        self.assertGreaterEqual(self.desk._due, 4000 + sd.RETRY)

    def test_no_steam_and_no_account(self):
        with mock.patch.object(media_tools, "find_steam_folder", lambda _p: None):
            self.by_hand()
        self.assertEqual(self.desk.view.error, sd.NO_STEAM)
        with mock.patch.object(media_tools.MediaTools, "account", lambda *_a: 0):
            self.by_hand()
        self.assertEqual((self.desk.view.error, self.out.exists()), (sd.NO_ACCOUNT, False))

    def test_only_the_own_account_unless_wanted(self):
        other = self.steam / "userdata/8/760/remote/220/screenshots/20230101000000_1.jpg"
        other.parent.mkdir(parents=True)
        other.write_bytes(b"sister")
        os.utime(other, (OLD, OLD))
        self.by_hand()
        self.assertEqual(len(self.copies()), 4)
        self.s.ssg_accounts = True
        self.by_hand()
        self.assertEqual(len(self.copies()), 5)

    def test_hidden_games(self):
        self.s.hidden_games = [220]
        self.by_hand()
        self.assertEqual(len(self.copies()), 1)
        self.s.ssg_hidden = True
        self.desk._first = False
        self.desk.options_changed()
        self.desk.tick(1000)
        self.assertIsNotNone(self.desk._thread)
        self.run_jobs()
        self.assertEqual((len(self.copies()), self.pc, self.phone, self.sent), (4, [], [], []))
        self.assertNotIn("Half-Life", repr(remote_shots.answer(self.desk, {}, True)))
        self.assertEqual(remote_shots.answer(self.desk, {"game": "220"}, True)["items"], [])

    def test_it_waits_while_a_folder_moves_or_the_account_changes(self):
        folder_move.MOVING.set()
        try:
            self.assertFalse(self.desk.start())
            self.desk._first = False
            self.desk.tick(100)
            self.assertIsNone(self.desk._thread)
        finally:
            folder_move.MOVING.clear()
        self.desk.blocked = lambda: True
        self.assertFalse(self.desk.start())
        self.desk.blocked = lambda: False
        self.desk.tick(200)
        self.run_jobs()
        self.assertEqual(len(self.copies()), 4)

    def test_another_account_and_stop_and_quit(self):
        gate, inside, real = threading.Event(), threading.Event(), sg.copy_one

        def slow(*a):
            inside.set()
            gate.wait(10)
            return real(*a)
        with mock.patch.object(sg, "copy_one", slow):
            self.desk.start()
            self.assertTrue(inside.wait(10) and self.desk.by_hand and self.desk.pending)
            self.desk.stop()
            gate.set()
            self.run_jobs()
            self.assertEqual(len(self.copies()), 1)         # the picture is finished, the next one does not begin
            self.desk.start()
            self.desk.close()
            self.assertFalse(self.desk._thread.is_alive())
        self.desk.other_account()
        self.run_jobs()
        self.assertEqual((self.desk.view, self.desk.shots), (sd.View(), ()))
        self.assertEqual([p for p in self.copies() if p.endswith(sg.PART)], [])
        self.assertEqual(len(json.loads((self.root / "data" / sg.FILE_NAME).read_text())["files"]), len(self.copies()))

    def test_what_a_phone_gets(self):
        self.assertFalse(remote_shots.answer(self.desk, {}, False)["loaded"])
        self.run_jobs()                                     # the question itself had the folders read
        self.assertFalse(self.out.exists())
        got = remote_shots.answer(self.desk, {"show": "open"}, False)
        self.assertEqual((got["games"], got["shots"], got["saved"], got["open"], got["total"]), (2, 4, 0, 2, 2))
        self.assertIn(LONG, [x["game"] for x in got["items"]])
        self.assertTrue(self.desk.action("shots_save")["ok"])
        self.run_jobs()
        got = remote_shots.answer(self.desk, {"show": "saved"}, False)
        self.assertEqual((got["saved"], got["last"]["done"], got["total"]), (4, 4, 2))
        self.assertNotIn(str(self.root), repr(got))
        self.assertFalse(self.desk.action("shots_delete")["ok"])

    def test_small_pictures_only_when_allowed(self):
        self.by_hand()
        without, with_ = (remote_shots.answer(self.desk, {"game": "220"}, p) for p in (False, True))
        self.assertEqual([x["pic"] for x in without["items"]], ["", "", ""])
        self.assertEqual([base64.b64decode(x["pic"]) for x in with_["items"]], [b"t"] * 3)
        self.assertEqual((with_["items"][0]["up"], with_["items"][0]["saved"], with_["total"]), (True, True, 3))
        self.assertEqual(remote_shots.answer(self.desk, {"game": "220", "offset": "2"}, True)["items"], with_["items"][2:])
        for bad in ({"game": "../../x"}, {"game": "220", "offset": "x"}, {"game": "220", "offset": "-4"}):
            remote_shots.answer(self.desk, bad, True)
        thumb = next(s for s in self.desk.shots if s.thumb and s.game == "220").thumb
        thumb.write_bytes(b"x" * (sd.THUMB_MAX + 1))
        self.assertEqual(sum(bool(x["pic"]) for x in remote_shots.answer(self.desk, {"game": "220"}, True)["items"]), 2)

    def test_every_language(self):
        self.by_hand()
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for error in ("", *sd.ERRORS):
                for on in ({}, {"ssg_play": False, "ssg_every": 0}, {"ssg_play": False, "ssg_every": 0, "ssg_start": False}):
                    view = sd.View(rows=self.desk.view.rows, loaded=True, last=sd.Last(1.0, 1, 2, problems=("a",)), error=error, detail="x")
                    text = sd.status_text(t, view, options(**on))
                    self.assertNotIn("{", text)
                    self.assertNotIn("ssg_", text)


if __name__ == "__main__":
    unittest.main()
