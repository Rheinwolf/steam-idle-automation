"""v3.5.0: Steam's launch options, the rules and the work in the background."""
from __future__ import annotations

import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, cleanup, config as cfg, folder_merge, folder_move, launch_desk as ld, launch_options as lo, remote_launch
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("launch").TEXTS

FILE = '''"UserLocalConfigStore"
{
\t"friends"
\t{
\t\t"apps"
\t\t{
\t\t\t"10"
\t\t\t{
\t\t\t\t"LaunchOptions"\t\t"not this one"
\t\t\t}
\t\t}
\t\t"77"\t\t{\t"name"\t"J\\"rgen {"\t}
\t}
\t"Software"
\t{
\t\t"Valve"
\t\t{
\t\t\t"Steam"
\t\t\t{
\t\t\t\t"apps"
\t\t\t\t{
\t\t\t\t\t"10"
\t\t\t\t\t{
\t\t\t\t\t\t"LastPlayed"\t\t"1700000000"
\t\t\t\t\t\t"LaunchOptions"\t\t"-novid +exec \\"my cfg\\" C:\\\\x"
\t\t\t\t\t\t"cloud"
\t\t\t\t\t\t{
\t\t\t\t\t\t\t"launchoptions"\t\t"wrong"
\t\t\t\t\t\t}
\t\t\t\t\t}
\t\t\t\t\t"20"
\t\t\t\t\t{
\t\t\t\t\t\t"Playtime"\t\t"5"
\t\t\t\t\t}
\t\t\t\t\t"30"
\t\t\t\t\t{
\t\t\t\t\t\t"launchoptions"\t\t""
\t\t\t\t\t}
\t\t\t\t}
\t\t\t\t"SteamDefaultDialog"\t\t"#app_games"
\t\t\t}
\t\t}
\t}
}
'''
TEN = '-novid +exec "my cfg" C:\\x'


class SteamsFile(unittest.TestCase):
    def test_read(self):
        self.assertEqual(lo.read(FILE), {10: TEN})
        self.assertEqual(lo.read("\ufeff" + FILE.replace("\n", "\r\n")), {10: TEN})

    def test_only_the_one_line_changes(self):
        for nl in ("\n", "\r\n"):
            text = FILE.replace("\n", nl)
            new = lo.edit(text, {10: '-w "1 2" \\'})
            self.assertEqual([(a, b) for a, b in zip(text.split(nl), new.split(nl)) if a != b],
                             [('\t\t\t\t\t\t"LaunchOptions"\t\t"-novid +exec \\"my cfg\\" C:\\\\x"', '\t\t\t\t\t\t"LaunchOptions"\t\t"-w \\"1 2\\" \\\\"')])
            self.assertEqual(lo.read(new), {10: '-w "1 2" \\'})
            self.assertEqual(new.count("\n"), new.count(nl))

    def test_take_away_and_back_again(self):
        new = lo.edit(FILE, {10: ""})
        self.assertEqual(len(FILE.splitlines()) - len(new.splitlines()), 1)
        self.assertEqual(lo.read(new), {})
        self.assertEqual(lo.read(lo.edit(new, {10: TEN})), {10: TEN})

    def test_new_line_and_new_game(self):
        new = lo.edit(FILE, {20: "-a", 30: "-b", 999: "-c", 998: "", 10: "-d"})
        self.assertEqual(lo.read(new), {10: "-d", 20: "-a", 30: "-b", 999: "-c"})
        self.assertNotIn("998", new)
        self.assertIn('\t\t\t\t\t"999"\n\t\t\t\t\t{\n\t\t\t\t\t\t"LaunchOptions"\t\t"-c"\n\t\t\t\t\t}\n\t\t\t\t}\n', new)
        self.assertIn('"LaunchOptions"\t\t"not this one"', new)

    def test_all_on_one_line(self):
        text = '"UserLocalConfigStore"{"Software"{"Valve"{"Steam"{"apps"{"5"{"LaunchOptions" "x" "a" "1"}}}}}}'
        self.assertEqual(lo.read(lo.edit(text, {5: "", 6: "y"})), {6: "y"})
        self.assertIn('"a" "1"', lo.edit(text, {5: ""}))

    def test_a_broken_file_is_refused(self):
        for text in ("", "{", FILE[:-3], FILE + "}", FILE.replace('"apps"\n\t\t\t\t{', '"other"\n\t\t\t\t{'), '"a" "b"'):
            with self.assertRaises(lo.LaunchError):
                lo.read(text)


class Writing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = lo.config_path(self.root, 77)
        self.path.parent.mkdir(parents=True)
        self.raw = FILE.encode() + b"// \xff\xfe\n"
        self.path.write_bytes(self.raw)
        self.copies = self.root / "b"

    def test_write_keeps_a_copy_and_strange_bytes(self):
        self.assertEqual(lo.write_file(self.path, {10: "-x", 20: "é"}, self.copies, 5), {10: TEN, 20: ""})
        self.assertIn(b"// \xff\xfe\n", self.path.read_bytes())
        self.assertEqual(lo.read_file(self.path), {10: "-x", 20: "é"})
        self.assertEqual([p.read_bytes() for p in self.copies.iterdir()], [self.raw])
        self.assertEqual(os.listdir(self.path.parent), ["localconfig.vdf"])

    def test_nothing_to_do_writes_nothing(self):
        lo.write_file(self.path, {10: TEN, 20: ""}, self.copies, 5)
        self.assertFalse(self.copies.exists())
        self.assertEqual(self.path.read_bytes(), self.raw)

    def test_the_oldest_copies_go(self):
        for n in range(6):
            lo.write_file(self.path, {10: f"-{n}"}, self.copies, 3, 1_700_000_000)
        self.assertEqual(len(list(self.copies.iterdir())), 3)
        newest = max(self.copies.iterdir(), key=lambda p: p.stat().st_mtime_ns)
        self.assertEqual(lo.read_file(newest), {10: "-4"})

    def test_a_failure_leaves_the_file_alone(self):
        with mock.patch("steam_idle.launch_options.os.replace", side_effect=PermissionError):
            with self.assertRaises(lo.LaunchError) as got:
                lo.write_file(self.path, {10: "-x"}, self.copies, 3)
        self.assertEqual(got.exception.code, lo.WRITE)
        self.assertEqual(self.path.read_bytes(), self.raw)
        self.assertEqual(os.listdir(self.path.parent), ["localconfig.vdf"])
        with self.assertRaises(lo.LaunchError) as got:
            lo.write_file(self.root / "no", {10: "-x"}, self.copies, 3)
        self.assertEqual(got.exception.code, lo.NOFILE)


class Words(unittest.TestCase):
    def test_hints(self):
        self.assertEqual(lo.hints("", "linux"), ())
        self.assertEqual(lo.hints('-novid +exec "a b" +set x 1 +set y 1', "win32"), ())
        self.assertEqual(lo.hints('-a "b', "linux"), (lo.QUOTE,))
        self.assertEqual(lo.hints("-novid -x -NOVID", "linux"), (lo.TWICE,))
        self.assertEqual(lo.hints("PROTON_LOG=1", "linux"), (lo.LONELY,))
        self.assertEqual(lo.hints("gamemoderun %COMMAND%", "linux"), (lo.LONELY,))
        self.assertEqual(lo.hints("gamemoderun %command%", "linux"), ())
        self.assertEqual(lo.hints("gamemoderun %command%", "win32"), (lo.LINUX,))
        self.assertEqual(lo.hints("+connect example.org -console", "win32"), ())

    def test_mask(self):
        for text, want in (("-novid +password geheim -x", "-novid +password •••• -x"), ('+rcon_password "a b" -x', "+rcon_password •••• -x"),
                           ("-login me secret -x", "-login •••• •••• -x"), ("API_TOKEN=abc %command%", "API_TOKEN=•••• %command%"), ("+sv_setsteamaccount ABC", "+sv_setsteamaccount ••••"),
                           ("-password=abc", "-password=••••"), ("-key 123", "-key ••••"), ("-token -novid", "-token -novid"), ("-novid -keyboard us", "-novid -keyboard us")):
            self.assertEqual(lo.mask(text), want)

    def test_change(self):
        for old, how, text, want in (
                ("-a", lo.SET, " -b\n-c ", "-b -c"), ("-a", lo.SET, "", ""), ("-a", lo.ADD, "", "-a"), ("", lo.ADD, "-a", "-a"), ("-a -b", lo.ADD, "-B", "-a -b"), ("-a", lo.ADD, "-b 1", "-a -b 1"),
                ("-a", lo.ADD, "gamemoderun %command%", "gamemoderun %command% -a"), ("mangohud %command% -a", lo.ADD, "gamemoderun %command% -b", "gamemoderun mangohud %command% -a -b"),
                ("gamemoderun %command%", lo.ADD, "gamemoderun %command%", "gamemoderun %command%"),
                ("-a 1 -b -A 1", lo.REMOVE, "-a 1", "-b"), ("-ab", lo.REMOVE, "-a", "-ab"), ("gamemoderun mangohud %command% -a", lo.REMOVE, "gamemoderun %command%", "mangohud %command% -a"),
                ("gamemoderun %command% -a", lo.REMOVE, "gamemoderun %command%", "-a"), ("gamemoderun %command%", lo.REMOVE, "gamemoderun", "")):
            self.assertEqual(lo.change(old, how, text), want, (old, how, text))

    def test_mask_leaves_no_way_around(self):
        """v3.5.1: a phone sees none of these."""
        for text in ("+connect 192.0.2.7;password hunter2", "+sv_password 'my hunter2 pw' -x", "-password=-hunter2", '-password="a\\"b hunter2" -x', '+password a" hunter2" -x', "-cdkey hunter2", "--password hunter2",
                     "https://me:hunter2@example.org/ -a", "-url=https://example.org/?token=hunter2", "-AUTH_PASSWORD=hunter2 -AUTH_TYPE=x", "-auth hunter2", "+login me 'a hunter2'"):
            self.assertNotIn("hunter2", lo.mask(text), text)
        for text in ("-novid -keyboard us -hotkeys on +exec a.cfg", "steam://run/440 -authority 3", "PROTON_LOG=1 gamemoderun %command% -token"):
            self.assertEqual(lo.mask(text), text)

    def test_variables_stay_in_front(self):
        """v3.5.1: "gamemoderun PROTON_LOG=1 %command%" starts no game."""
        for old, text, want in (("PROTON_LOG=1 %command%", "gamemoderun %command%", "PROTON_LOG=1 gamemoderun %command%"), ("mangohud %command% -a", "A=1 B=2 %command% -b", "A=1 B=2 mangohud %command% -a -b"),
                                ("A=1 mangohud %command%", "A=1 B=2 gamemoderun %command%", "A=1 B=2 gamemoderun mangohud %command%")):
            self.assertEqual(lo.change(old, lo.ADD, text), want)

    def test_only_what_is_missing_is_added(self):
        """v3.5.1: a template left words twice, and the program itself called that a slip."""
        for old, how, text, want in (("-novid", lo.ADD, "-novid -nojoy", "-novid -nojoy"), ("-h 720", lo.ADD, "-w 1280 -h 720", "-h 720 -w 1280"), ("+set x -5", lo.ADD, "+set y -5", "+set x -5 +set y -5"),
                                     ("-nojoy -a -novid", lo.REMOVE, "-novid -nojoy", "-a"), ("-x  -y", lo.REMOVE, "-z", "-x  -y"), ("%command% -a", lo.REMOVE, "-z", "%command% -a")):
            self.assertEqual(lo.change(old, how, text), want, (old, how, text))
        self.assertEqual(lo.hints("gamescope -f -- %command% -f", "linux"), ())
        self.assertEqual(lo.hints("gamescope -f -f -- %command%", "linux"), (lo.TWICE,))

    def test_options(self):
        o = lo.options_from(Settings())
        self.assertEqual({k: getattr(Settings(), k) for k in o}, o)
        bad = lo.options_from({"lo_on": 1, "lo_minutes": "x", "lo_wait": 9999, "lo_keep": float("inf"), "lo_order": [], "lo_templates": [" -a\n", "-a", 5, ""]})
        self.assertEqual((bad["lo_on"], bad["lo_minutes"], bad["lo_wait"], bad["lo_keep"], bad["lo_order"], bad["lo_templates"]), (True, 60, 120, 365, "name", ["-a"]))


class Notes(unittest.TestCase):
    def test_what_others_change(self):
        book = lo.Book()
        self.assertEqual(lo.notice(book, {1: "-a", 2: "-b"}, 100), [])          # the first look is no news
        book.planned = {1: "-x", 2: ""}
        found = lo.notice(book, {1: "-x"}, 200)
        self.assertEqual(found, [lo.Change(200, 1, "-a", "-x", lo.OUTSIDE), lo.Change(200, 2, "-b", "", lo.OUTSIDE)])
        self.assertEqual(book.planned, {})
        self.assertEqual(lo.missing(book), {2: "-b"})
        lo.written(book, {2: ""}, {2: "-b"}, 300)
        self.assertEqual((lo.missing(book), book.last), ({}, {1: "-x", 2: "-b"}))
        lo.prune(book, 1, 200 + 86_400 + 1)
        self.assertEqual([c.at for c in book.history], [300])

    def test_lost_together(self):
        def gone(*ids):
            return [lo.Change(1, a, "-a", "", lo.OUTSIDE) for a in ids]
        self.assertEqual(lo.lost_together(gone(1, 2), {3: "x"}), [])            # somebody has tidied up
        self.assertEqual(len(lo.lost_together(gone(1, 2, 3), {4: "x"})), 3)
        self.assertEqual(len(lo.lost_together(gone(1), {})), 1)

    def test_a_change_of_mind_while_writing(self):
        book = lo.Book(1, {}, {1: "-new"})
        lo.written(book, {}, {1: "-old"}, 5)
        self.assertEqual(book.planned, {1: "-new"})

    def test_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path, book = Path(tmp) / lo.FILE_NAME, lo.Book(5, {1: "é"}, {2: ""}, [lo.Change(4, 1, "", "é")])
            lo.save(path, "77", book)
            lo.save(path, "78", lo.Book(6))
            self.assertEqual(lo.load(path), {"77": book, "78": lo.Book(6)})
        self.assertEqual(lo.books_from({"accounts": {"x": {}, "7": {"at": -1, "last": {"a": "b", "3": 4}, "planned": [], "history": [[1, 2], [1, 2, "", "", "who"]]}}}), {"7": lo.Book()})

    def test_merge(self):
        a, b = lo.Book(9, {1: "-a"}, {}, [lo.Change(1, 1, "", "-a")]), lo.Book(5, {1: "-z"}, {1: "-a", 2: "-p"}, [lo.Change(1, 1, "", "-a"), lo.Change(3, 2, "-q", "")])
        for one, two, newer in ((a, b, True), (b, a, False)):
            got = lo.books_from(json.loads(json.dumps(lo.merge(lo.books_to({"7": one}), lo.books_to({"7": two}), newer))))["7"]
            self.assertEqual((got.last, got.planned, [c.at for c in got.history]), ({1: "-a"}, {2: "-p"}, [1, 3]))


class Desk(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root, old = Path(tmp.name), cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.steam = self.root / "Steam"
        for account in (7, 8):
            path = lo.config_path(self.steam, account)
            path.parent.mkdir(parents=True)
            path.write_text(FILE, encoding="utf-8")
        self.path = lo.config_path(self.steam, 7)
        (self.steam / "steamapps").mkdir()
        self.s = Settings(language="en", steam_id=str(STEAMID64_BASE + 7), steam_path=str(self.steam), lo_wait=0)
        self.jobs, self.lines, self.said, self.changes = [], [], [], []
        self.is_blocked, self.is_closed, self.wall, self.clock = False, False, 1.75e9, 1000.0
        games = [Game(10, "Alpha", 600), Game(20, "Beta", 60), Game(30, "Gamma")]
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), games=games)
        find = mock.patch("steam_idle.save_tools.find_steam_folder", lambda path: Path(path) if path else None)
        find.start()
        self.addCleanup(find.stop)
        self.desk = self.make()

    def make(self):
        return ld.LaunchDesk(self.engine, log=self.lines.append, post=self.jobs.append, changed=lambda: self.changes.append(1), desktop=lambda *a: self.said.append(a),
                             blocked=lambda: self.is_blocked, closed=lambda: self.is_closed, clock=lambda: self.wall, platform="linux")

    def run_jobs(self):
        end = time.monotonic() + 10
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def read(self):
        self.wall += 100
        self.assertTrue(self.desk.start())
        self.run_jobs()

    def ticks(self, seconds):
        for _ in range(int(seconds)):
            self.clock += 1
            self.wall += 1
            self.desk.tick(self.clock)
            self.run_jobs()

    def test_it_looks_by_itself(self):
        self.ticks(80)
        self.assertEqual(self.desk.view.looked, 0)
        self.ticks(20)
        self.assertEqual(dict(self.desk.view.options), {10: TEN})
        looked = self.desk.view.looked
        self.ticks(120)
        self.assertEqual(self.desk.view.looked, looked)
        self.s.lo_minutes = 5
        self.ticks(300)
        self.assertGreater(self.desk.view.looked, looked)

    def test_switched_off(self):
        self.s.lo_on = False
        self.ticks(400)
        self.assertEqual(self.desk.view.looked, 0)
        self.desk.wake()                    # somebody opens the page
        self.run_jobs()
        self.assertTrue(self.desk.view.looked)

    def test_a_change_waits_for_steam(self):
        self.read()
        raw = self.path.read_bytes()
        self.desk.change([10, 20], lo.ADD, "-windowed")
        self.assertEqual(dict(self.desk.view.planned), {10: TEN + " -windowed", 20: "-windowed"})
        self.ticks(200)
        self.assertEqual((self.path.read_bytes(), self.desk.view.error), (raw, ""))
        again = self.make()                 # the program was closed in between
        self.desk, self.is_closed = again, True
        again.start()
        self.run_jobs()
        self.assertEqual(len(again.view.planned), 2)
        self.ticks(200)
        self.assertEqual(lo.read_file(self.path), {10: TEN + " -windowed", 20: "-windowed"})
        self.assertEqual((dict(again.view.planned), [c.who for c in again.view.history]), ({}, ["here", "here"]))
        self.assertIn("Alpha, Beta", self.lines[-1])
        self.assertEqual(len(list((cfg.DATA_DIR / lo.BACKUPS).iterdir())), 1)
        self.assertEqual(self.said, [])

    def test_without_the_library(self):
        """v3.5.1: offline there may be no list of games yet; what was written was not noted then, and the page read for ever."""
        self.read()
        self.desk.plan({10: "-x"})
        self.engine.games, self.is_closed = None, True
        self.desk.write()
        self.run_jobs()
        self.assertEqual((lo.read_file(self.path), dict(self.desk.view.planned), self.desk.view.running), ({10: "-x"}, {}, False))
        self.assertEqual(lo.load(cfg.DATA_DIR / lo.FILE_NAME)["7"].last, {10: "-x"})
        self.assertIn("App 10", self.lines[-1])

    def test_it_goes_on_looking_while_a_change_waits(self):
        """v3.5.1: Steam can run for days, and what was changed there was not seen until it was closed."""
        self.read()
        self.desk.plan({20: "-x"})
        self.path.write_text(lo.edit(FILE, {30: "-other"}), encoding="utf-8")
        self.s.lo_minutes = 5
        self.ticks(420)
        self.assertEqual((self.desk.view.options.get(30), dict(self.desk.view.planned)), ("-other", {20: "-x"}))

    def test_by_hand(self):
        self.s.lo_auto, self.is_closed = False, True
        self.read()
        self.desk.plan({30: " -a\n"})
        self.ticks(200)
        self.assertEqual(lo.read_file(self.path), {10: TEN})
        self.is_closed = False
        self.assertTrue(self.desk.write())
        self.run_jobs()
        self.assertEqual(self.desk.view.error, lo.RUNNING)
        self.assertIn("still running", ld.state_text(self.engine.t, self.desk))
        self.is_closed = True
        self.desk.write()
        self.run_jobs()
        self.assertEqual((lo.read_file(self.path), self.desk.view.error), ({10: TEN, 30: "-a"}, ""))
        self.assertFalse(self.desk.write())

    def test_nothing_is_written_during_an_account_switch(self):
        self.read()
        self.is_closed = self.is_blocked = True
        self.desk.plan({10: ""})
        self.ticks(100)
        self.assertFalse(self.desk.write())
        self.assertEqual(lo.read_file(self.path), {10: TEN})

    def test_another_account_gets_nothing_of_this_one(self):
        self.read()
        self.desk.plan({10: "-mine"})
        self.is_closed = True
        self.desk.closed = lambda: (self.s.__setattr__("steam_id", str(STEAMID64_BASE + 8)), True)[1]     # while it is written
        self.desk.write()
        self.run_jobs()
        self.desk.options_changed()
        self.assertEqual(self.desk.view, ld.View())
        self.desk.start()
        self.run_jobs()
        self.assertEqual((dict(self.desk.view.planned), lo.read_file(lo.config_path(self.steam, 8))), ({}, {10: TEN}))

    def test_lost_and_brought_back(self):
        self.read()
        self.path.write_text(lo.edit(FILE, {10: ""}), encoding="utf-8")
        self.read()
        self.assertEqual(dict(self.desk.view.lost), {10: TEN})
        self.assertEqual(len(self.said), 1)
        self.assertIn("Alpha", self.said[0][1])
        self.desk.bring_back()
        self.assertEqual(dict(self.desk.view.lost), {})
        self.is_closed = True
        self.ticks(120)
        self.assertEqual(lo.read_file(self.path), {10: TEN})
        self.desk.plan({10: self.desk.view.history[-1].old})            # and undone again
        self.ticks(30)
        self.assertEqual(lo.read_file(self.path), {})

    def test_errors(self):
        self.path.write_text("{", encoding="utf-8")
        self.read()
        self.assertEqual(self.desk.view.error, lo.CHANGED_FILE)
        self.path.unlink()
        self.read()
        self.assertEqual(self.desk.view.error, lo.NOFILE)
        self.s.steam_path = ""
        self.desk.options_changed()
        self.read()
        self.assertEqual(self.desk.view.error, ld.NOSTEAM)
        for code in (lo.NOFILE, lo.CHANGED_FILE, lo.WRITE, lo.RUNNING, ld.NOSTEAM, ld.NOACCOUNT):
            self.assertNotIn("lo_err", ld.err_text(self.engine.t, code))

    def test_a_change_before_the_first_look(self):
        self.desk.plan({20: "-early"})
        self.run_jobs()
        self.assertEqual(dict(self.desk.view.planned), {20: "-early"})
        self.desk.drop()
        self.assertEqual(dict(self.desk.view.planned), {})

    def test_the_rows(self):
        self.path.write_text(lo.edit(FILE, {999: "-tool", 30: "PROTON_LOG=1"}), encoding="utf-8")
        self.read()
        self.assertEqual([(r.name, r.text) for r in self.desk.rows("tools")], [("Alpha", TEN), ("Beta", ""), ("Gamma", "PROTON_LOG=1")])
        self.assertIn("1 more", ld.sum_text(self.engine.t, self.desk, self.desk.rows("tools")))
        self.assertEqual([r.hints for r in self.desk.rows("tools")], [(), (), (lo.LONELY,)])
        self.s.lo_tools, self.s.lo_order, self.s.lo_hints, self.s.hidden_games = True, lo.HOURS, False, [20]
        self.assertEqual([(r.appid, r.hints) for r in self.desk.rows("tools")], [(10, ()), (999, ()), (30, ())])

    def test_the_phone(self):
        self.path.write_text(lo.edit(FILE, {10: "+password geheim"}), encoding="utf-8")
        self.read()
        self.desk.plan({20: "-login me geheim"})
        got = remote_launch.answer(self.desk, {})
        self.assertEqual((got["show"], got["games"], got["using"], got["auto"], got["counts"], got["total"]), ("set", 3, 1, True, {"set": 2, "planned": 1, "odd": 0}, 2))
        self.assertNotIn("geheim", json.dumps(got))
        self.assertEqual([(r["name"], r["text"], r["planned"]) for r in got["items"]], [("Alpha", "+password ••••", None), ("Beta", "", "-login •••• ••••")])
        self.assertEqual([r["name"] for r in remote_launch.answer(self.desk, {"show": "planned"})["items"]], ["Beta"])
        self.assertEqual(self.desk.action("launch_look")["ok"], True)
        self.run_jobs()
        for name in ("launch_set", "launch_write", "launch_"):
            self.assertFalse(self.desk.action(name)["ok"])

    def test_the_log_names_no_options(self):
        self.read()
        self.desk.plan({10: "+password geheim"})
        self.is_closed = True
        self.ticks(120)
        self.assertEqual(lo.read_file(self.path), {10: "+password geheim"})
        self.assertNotIn("geheim", "".join(self.lines))

    def test_the_server_without_a_window(self):
        """The real engine, from the phone's question to the line in Steam's file."""
        from steam_idle.headless import Engine, Options
        self.addCleanup(cache_store.close_all)
        self.s.remote_launch = True
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = self.s, self.engine.games
        e.launch.closed = lambda: True

        def finish():
            end = time.monotonic() + 10
            while (e.launch._thread is not None or not e.events.empty()) and time.monotonic() < end:
                if e.events.empty():
                    time.sleep(0.002)
                else:
                    e.events.get()()
        self.assertTrue(e.remote_launch({"open": "1"})["running"])
        finish()
        page = e.remote_launch({"show": "with"})
        self.assertEqual((page["error"], page["games"], page["using"], [r["text"] for r in page["items"]]), ("", 3, 1, [TEN]))
        e.launch.plan({20: "-windowed"})
        self.assertTrue(e.launch.write())
        finish()
        self.assertEqual(lo.read_file(self.path), {10: TEN, 20: "-windowed"})
        self.assertTrue(e.remote_action("launch_look", {})["ok"])
        finish()


class SteamClosed(unittest.TestCase):
    def test_not_knowing_is_not_closed(self):
        run = "steam_idle.cleanup.subprocess.run"
        for code, want in ((0, False), (1, True), (2, False)):
            with mock.patch("steam_idle.cleanup.sys.platform", "linux"), mock.patch(run, return_value=SimpleNamespace(returncode=code)):
                self.assertEqual(cleanup.steam_is_closed(), want)
        with mock.patch("steam_idle.cleanup.sys.platform", "linux"), mock.patch(run, side_effect=FileNotFoundError):
            self.assertFalse(cleanup.steam_is_closed())
        for out, want in (("svchost.exe\nSteam.exe\n", False), ("svchost.exe\nsteamwebhelper.exe\n", True), ("", False)):
            with mock.patch("steam_idle.cleanup.sys.platform", "win32"), mock.patch("steam_idle.cleanup.subprocess.check_output", return_value=out):
                self.assertEqual(cleanup.steam_is_closed(), want)


class Together(unittest.TestCase):
    def test_the_folder_knows_the_files(self):
        self.assertIn("launch_options", folder_move._DATA_JSON)
        self.assertIn(lo.BACKUPS, folder_move._DATA_DIRS)
        self.assertIs(folder_merge.JSON_RULES[lo.FILE_NAME], lo.merge)

    def test_texts(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual("%command%" in text, "%command%" in TEXTS["en"][key], (lang, key))
                if lang != "en" and len(text) > 25:
                    self.assertNotEqual(text, TEXTS["en"][key], (lang, key))


if __name__ == "__main__":
    unittest.main()
