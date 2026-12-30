"""The Steam Cloud (v3.5.3): Steam's two pages, the copies and their older versions, the file, the desk, messages and what a phone gets."""
import calendar
import io
import json
import os
import re
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from steam_idle import cache_store, cloud_desk as desk_, cloud_saves as cs, config as cfg, folder_merge, hidden_games, remote_cloud
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("cloud").TEXTS

ME, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
NOW = float(calendar.timegm((2026, 12, 29, 12, 0, 0)))
HOUR, DAY, MB = 3600.0, 86_400.0, 1024 * 1024
EN = Translator("en")
HEADER = '<a class="global_action_link" href="https://store.steampowered.com/login/?redir=x">login</a>'
SECRET = "sig=TOP-SECRET"


def options(**kw):
    return cs.options_from({"cl_free_mb": 0, **kw})


class Steam:
    """The two pages as Steam writes them, with a little dirt, and the place where the files are."""

    def __init__(self):
        self.games = {10: ["Alpha", {"save/one.sav": b"one", "save/two.sav": b"twotwo"}], 20: ["Beta & Söhne", {"%WinMyDocuments%|Beta/slot.dat": b"b" * 3000}]}
        self.dates, self.asked, self.fetched, self.code, self.login, self.per_page, self.broken = {}, [], [], 0, True, 50, {}

    def open(self, request, timeout=0):
        url = urlsplit(request.full_url)
        ask = {k: v[0] for k, v in parse_qs(url.query).items()}
        self.asked.append(int(ask.get("appid", 0)))
        if self.code:
            raise urllib.error.HTTPError(request.full_url, self.code, "no", {}, None)
        page = self.first() if url.path.endswith("remotestorage") else self.second(int(ask["appid"]), int(ask["index"]))
        out = io.BytesIO(f'<html>{"" if self.login else HEADER}<div id="main_content">{page}</div></html>'.encode())
        out.geturl = lambda: request.full_url if self.login else "https://store.steampowered.com/login/?redir=x"
        return out

    @staticmethod
    def size(n):
        return f"{n / MB:.2f} MB" if n >= MB else f"{n / 1024:.2f} KB" if n >= 1024 else f"{n} B"

    def first(self):
        rows = "".join(f'<tr><td>{name.replace("&", "&amp;")}</td><td> {len(files)}</td><td>{self.size(sum(map(len, files.values())))}</td>'
                       f'<td><a href="https://store.steampowered.com/account/remotestorageapp/?appid={a}">Show</a></td></tr>' for a, (name, files) in self.games.items())
        return f"<table><thead><tr><th>Game</th><th>#</th></tr></thead><tbody>{rows}</tbody></table>"

    def second(self, appid, index):
        files = list(self.games[appid][1].items())
        rows = ""
        for key, data in files[index:index + self.per_page]:
            root, _bar, name = key.rpartition("|")
            rows += (f"<tr><td>{root}</td><td> {name} </td><td>{self.size(len(data))}</td><td>{self.dates.get(key, '12 Jul, 2024 @ 3:45pm')}</td>"
                     f'<td><a href="https://cloud.example/{appid}/{name}?a=1&amp;{SECRET}">Download</a></td></tr>')
        more = f'<a href="https://store.steampowered.com/account/remotestorageapp/?appid={appid}&amp;index={index + self.per_page}">next &gt;&gt;</a>' if index + self.per_page < len(files) else ""
        return f"<table>{rows}</table>{more}"

    def file(self, url):
        assert SECRET in url and "&amp;" not in url
        appid, name = re.match(r"https://cloud\.example/(\d+)/(.+)\?", url).groups()
        self.fetched.append((int(appid), name))
        if name in self.broken:
            raise self.broken[name]
        data = next(d for k, d in self.games[int(appid)][1].items() if k.rpartition("|")[2] == name)
        out = io.BytesIO(data)
        out.headers = {"Content-Length": str(len(data))}
        return out


class PageTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = cs.options_from(dict(cl_on=1, cl_copy=True, cl_days=0, cl_keep=-1, cl_file_mb="x", cl_pause=float("nan"), cl_scope="odd", cl_tell=5, cl_games=[5, -1, True, "7", 5], cl_dir=3))
        self.assertEqual((o["cl_on"], o["cl_copy"], o["cl_days"], o["cl_keep"], o["cl_file_mb"], o["cl_pause"], o["cl_scope"], o["cl_tell"], o["cl_games"], o["cl_dir"]),
                         (True, True, 1, 0, 500, 1.0, "all", "trouble", [5], ""))
        self.assertEqual(cs.options_from(cfg.Settings()), cs.options_from({}))
        full = Path("/else").absolute()      # on Windows with its drive
        with mock.patch.object(cs, "documents", return_value=Path("/docs")):
            self.assertEqual([cs.target(cs.options_from({"cl_dir": d})) for d in ("", "Mine", str(full))], [Path("/docs/Steam-Cloud"), Path("/docs/Mine"), full])

    def test_the_two_pages(self):
        steam = Steam()
        self.assertEqual(cs.fetch_games(steam), [cs.CloudGame(10, "Alpha", 2, 9), cs.CloudGame(20, "Beta & Söhne", 1, int(2.93 * 1024))])
        files = cs.fetch_files(steam, 20, NOW)
        self.assertEqual([(f.root, f.name, f.at) for f in files], [("%WinMyDocuments%", "Beta/slot.dat", float(calendar.timegm((2024, 7, 12, 22, 45, 0))))])
        self.assertNotIn(SECRET, repr(files))
        steam.games[10][1] = {f"f{i}": b"x" for i in range(120)}
        rests = []
        self.assertEqual(len(cs.fetch_files(steam, 10, NOW, lambda: rests.append(1))), 120)
        self.assertEqual(len(rests), 2)                     # not before the first page
        self.assertIsNone(cs.fetch_files(steam, 10, NOW, lambda: True))

    def test_a_page_that_leads_to_itself_ends(self):
        steam = Steam()
        steam.second = lambda appid, index: '<table><tr><td></td><td>a</td><td>1 B</td><td>-</td><td><a href="https://x/a">D</a></td></tr></table><a href="?index=50">next &gt;&gt;</a>'
        self.assertEqual((len(cs.fetch_files(steam, 10, NOW)), len(steam.asked)), (1, 2))

    def test_what_is_wrong_with_a_page(self):
        def code(**kw):
            steam = Steam()
            for k, v in kw.items():
                setattr(steam, k, v)
            with self.assertRaises(cs.CloudError) as got:
                cs.fetch_games(steam)
            return got.exception.code
        self.assertEqual([code(login=False), code(code=429), code(code=403), code(code=500), code(first=lambda: '<a href="https://s/account/remotestorageapp/?appid=5">x</a>')],
                         [cs.LOGIN, cs.LIMIT, cs.LOGIN, cs.NET, cs.PAGE])
        steam = Steam()
        steam.games = {}
        self.assertEqual(cs.fetch_games(steam), [])         # an empty cloud is no error
        steam.open = lambda *_a, **_k: io.BytesIO(f'<div id="main_content">{HEADER}</div>'.encode())
        with self.assertRaises(cs.CloudError) as got:       # the page of a visitor, without being sent to the login
            cs.fetch_games(steam)
        self.assertEqual(got.exception.code, cs.LOGIN)
        steam.open = lambda *_a, **_k: io.BytesIO(b"<html>maintenance</html>")
        with self.assertRaises(cs.CloudError):
            cs.fetch_games(steam)

    def test_dates_and_sizes(self):
        def at(*t):
            return float(calendar.timegm((*t, 0)))
        for text, want in (("12 Jul, 2024 @ 3:45pm", at(2024, 7, 12, 22, 45)), ("Jul 12, 2024 @ 3:45pm", at(2024, 7, 12, 22, 45)), ("1 Jan, 2025 @ 12:05am", at(2025, 1, 1, 8, 5)),
                           ("10 Mar, 2024 @ 1:59am", at(2024, 3, 10, 9, 59)), ("10 Mar, 2024 @ 3:00am", at(2024, 3, 10, 10, 0)), ("3 Nov, 2024 @ 3:00am", at(2024, 11, 3, 11, 0)),
                           ("28 Dec @ 1:00pm", at(2026, 12, 28, 21, 0)), ("31 Dec @ 1:00pm", at(2025, 12, 31, 21, 0)), ("29 Feb @ 1:00pm", 0.0), ("31 Feb, 2024 @ 1:00pm", 0.0), ("gestern", 0.0), ("", 0.0)):
            self.assertEqual(cs.date_of(text, NOW), want, text)
        self.assertEqual([cs.size_of(x) for x in ("5 B", "1.5 KB", "2 MB", "1,024.5 KB", "1 GB", "nothing")], [5, 1536, 2 * MB, 1_049_088, 1024 * MB, 0])

    def test_names_of_files_stay_in_their_folder(self):
        def path(*names):
            return list(cs.places([cs.CloudFile("", n) for n in names]).values())
        self.assertEqual(path("../../etc/passwd"), ["_/_/etc/passwd"])
        self.assertEqual(path("C:\\Windows\\con.txt", "a/./b", "x:y?"), ["C_/Windows/_con.txt", "a/b", "x_y_"])
        self.assertEqual(path("_old/a", "_OLD"), ["_OLD_", "_old_/a"])
        self.assertEqual(path("Save.dat", "save.dat"), ["Save.dat", "save (2).dat"])
        self.assertEqual(path("///"), ["_"])
        long = path("ä" * 300 + ".save")[0]
        self.assertTrue(len(long.encode()) <= 180 and long.endswith(".save"))
        self.assertEqual(cs.places([cs.CloudFile("%Root%", "a/b")]), {"%Root%/a/b": "%Root%/a/b"})

    def test_odd_names_and_addresses(self):
        """v3.5.4: two blanks in a name are two, an address is read once and may hold anything."""
        steam = Steam()
        steam.second = lambda appid, index: ('<table><tr><td>\n  %Root% </td><td>\n\t My  save.dat \n</td><td>1 B</td><td>12 Jul, 2024 @ 3:45pm</td>'
                                             '<td><a href="https://x/Größe 1.dat?a=1&amp;copy=2&amp;sig=a%2Bb">D</a></td></tr></table>')
        [f] = cs.fetch_files(steam, 10, NOW)
        self.assertEqual((f.root, f.name, f.url), ("%Root%", "My  save.dat", "https://x/Gr%C3%B6%C3%9Fe%201.dat?a=1&copy=2&sig=a%2Bb"))
        self.assertEqual(len(set(p.casefold() for p in cs.places([cs.CloudFile("", "\u00e9.sav"), cs.CloudFile("", "e\u0301.sav")]).values())), 2)
        self.assertIn("(2)", "".join(cs.places([cs.CloudFile("", "\u00e9.sav"), cs.CloudFile("", "e\u0301.sav")]).values()))

    def test_half_a_page_is_no_page(self):
        steam = Steam()
        real = steam.open

        def short(*a, **k):
            out = real(*a, **k)
            out.headers = {"Content-Length": "999999"}
            return out
        steam.open = short
        with self.assertRaises(cs.CloudError) as got:
            cs.fetch_games(steam)
        self.assertEqual(got.exception.code, cs.NET)

    def test_long_paths_on_windows(self):
        deep = "C:\\" + "x" * 250
        with mock.patch.object(cs.os, "name", "nt"), mock.patch.object(cs.os.path, "abspath", lambda p: p):
            self.assertEqual([cs._long(p) for p in ("C:\\short", deep, "\\\\?\\" + deep, "\\\\server\\" + deep)],
                             ["C:\\short", "\\\\?\\" + deep, "\\\\?\\" + deep, "\\\\server\\" + deep])


class CopyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root, self.steam, self.book = Path(tmp.name).resolve() / "copies", Steam(), cs.Book()
        self.book.use(self.root)

    def run_copy(self, appid=10, now=NOW, o=None, **kw):
        out = cs.Result()
        game = next(g for g in cs.fetch_games(self.steam) if g.appid == appid)
        self.book.games[appid] = game
        whole = cs.copy_game(self.book, game, cs.fetch_files(self.steam, appid, now), o or options(), out, now=now, opener=self.steam.file, **kw)
        return whole, out

    def tree(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def change(self, data, date, key="save/one.sav"):
        self.steam.games[10][1][key], self.steam.dates[key] = data, date

    def test_first_all_then_only_what_changed(self):
        whole, out = self.run_copy()
        self.assertEqual((whole, out.done, out.size, self.tree()), (True, {10: 2}, 9, {"Alpha/save/one.sav": b"one", "Alpha/save/two.sav": b"twotwo"}))
        self.assertEqual((self.root / "Alpha/save/one.sav").stat().st_mtime, float(calendar.timegm((2024, 7, 12, 22, 45, 0))))
        whole, out = self.run_copy()
        self.assertEqual((whole, out.count, out.old, len(self.steam.fetched)), (True, 0, 2, 2))
        self.change(b"new", "13 Jul, 2024 @ 3:45pm")
        self.run_copy()
        old = time.strftime("%Y-%m-%d %H-%M-%S", time.localtime(calendar.timegm((2024, 7, 12, 22, 45, 0))))
        self.assertEqual(self.tree(), {"Alpha/save/one.sav": b"new", "Alpha/save/two.sav": b"twotwo", f"Alpha/_old/save/one.sav/{old}.sav": b"one"})

    def test_older_versions(self):
        for keep, left in ((2, [b"2", b"3"]), (0, [])):
            for i in range(5):
                self.change(str(i).encode(), f"{i + 1} Aug, 2024 @ 1:00pm")
                self.run_copy(o=options(cl_keep=keep))
            folder = str(self.root / "Alpha")
            self.assertEqual([Path(p).read_bytes() for p in cs.old_versions(folder, "save/one.sav")], left)
            self.assertEqual(self.tree()["Alpha/save/one.sav"], b"4")

    def test_a_file_of_the_person_is_never_lost(self):
        (self.root / "Alpha/save").mkdir(parents=True)
        (self.root / "Alpha/save/one.sav").write_bytes(b"mine")
        self.run_copy(o=options(cl_keep=0))
        self.assertIn(b"mine", self.tree().values())
        self.assertEqual(self.tree()["Alpha/save/one.sav"], b"one")

    def test_what_left_the_cloud_stays_here(self):
        self.run_copy()
        del self.steam.games[10][1]["save/one.sav"]
        self.run_copy()
        self.assertIn("Alpha/save/one.sav", self.tree())

    def test_too_large_files_wait_for_another_limit(self):
        self.steam.games[10][1]["big"] = b"x" * (2 * MB)
        o = options(cl_file_mb=1)
        whole, out = self.run_copy(o=o)
        self.assertEqual((whole, out.big, "Alpha/big" in self.tree(), self.book.due(self.book.games[10], o, NOW)), (True, 1, False, False))
        self.assertTrue(self.book.due(self.book.games[10], options(cl_file_mb=5), NOW))
        self.run_copy(o=options(cl_file_mb=5))
        self.assertIn("Alpha/big", self.tree())

    def test_troubles(self):
        self.steam.broken = {"save/one.sav": urllib.error.HTTPError(f"https://x/?{SECRET}", 404, SECRET, {}, None)}
        whole, out = self.run_copy()
        self.assertEqual((whole, out.done, out.problems, out.bad), (False, {10: 1}, ["Alpha: save/one.sav: HTTP 404"], {10}))
        self.assertTrue(self.book.due(self.book.games[10], options(), NOW))
        self.steam.broken = {"save/one.sav": urllib.error.HTTPError("x", 429, "", {}, None)}
        with self.assertRaises(cs.CloudError) as got:
            self.run_copy()
        self.assertEqual(got.exception.code, cs.LIMIT)
        self.assertFalse([p for p in self.root.rglob("*") if p.name.endswith(cs.PART)])

    def test_half_a_file_is_no_file(self):
        real = self.steam.file

        def short(url):
            out = real(url)
            out.headers = {"Content-Length": "99"}
            return out
        self.steam.file = short
        whole, out = self.run_copy()
        self.assertEqual((whole, len(out.problems), self.tree()), (False, 2, {}))

    def test_a_full_drive(self):
        whole, out = self.run_copy(o=options(cl_free_mb=100), free=lambda _p: 100 * MB)
        self.assertEqual((whole, out.full, self.tree()), (False, True, {}))
        self.assertTrue(self.run_copy(o=options(cl_free_mb=100), free=lambda _p: 101 * MB)[0])

    def test_stopped_in_the_middle(self):
        asked = []
        whole, out = self.run_copy(rest=lambda: asked.append(1) or True)
        self.assertEqual((whole, out.count, len(asked), self.book.copies[10].at), (False, 1, 1, 0.0))
        self.assertEqual(self.run_copy()[1].done, {10: 1})

    def test_what_is_due(self):
        self.run_copy()
        game, o = self.book.games[10], options()
        self.assertEqual([self.book.due(game, o, NOW + d * DAY) for d in (0, 13, 14, -1)], [False, False, True, True])
        self.assertTrue(self.book.due(cs.CloudGame(10, "Alpha", 3, game.size), o, NOW))
        (self.root / "Alpha/save/one.sav").unlink()
        self.assertTrue(self.book.due(game, o, NOW))
        self.run_copy()
        self.assertIn("Alpha/save/one.sav", self.tree())
        self.book.use(self.root / "elsewhere")
        self.assertTrue(self.book.due(game, o, NOW))

    def test_two_games_with_one_name(self):
        self.assertEqual([self.book.folder(a, n) for a, n in ((1, "Same"), (2, "same"), (1, "Renamed"), (3, "a/b"))][:3], ["Same", "same (2)", "Same"])

    def test_only_https(self):
        with self.assertRaises(urllib.error.URLError):
            cs.open_file("http://x/")
        with self.assertRaises(urllib.error.URLError):
            cs._Https().redirect_request(None, None, 302, "", {}, "http://x/")

    def test_two_accounts_with_one_game(self):
        """v3.5.4: the savegames of one account must not push those of the other out."""
        self.run_copy(o=options(cl_keep=0))
        mine, other = self.book, cs.Book()
        other.use(self.root)
        self.book = other
        for i in range(3):
            self.change(f"other {i}".encode(), f"{i + 1} Aug, 2024 @ 1:00pm")
            self.run_copy(o=options(cl_keep=0), account=OTHER, taken=set(mine.folders.values()))
        self.assertEqual({k: v for k, v in self.tree().items() if "one" in k}, {"Alpha/save/one.sav": b"one", f"Alpha ({OTHER})/save/one.sav": b"other 2"})
        long = cs.Book()
        names = [long.folder(a, "N" * 90, ME, taken) for a, taken in ((1, ()), (2, ()), (3, ("N" * 80,)))]
        self.assertEqual((len({n.casefold() for n in names}), max(map(len, names))), (3, 80))
        self.assertEqual(cs.book_from(json.loads(json.dumps(cs.book_to(long)))).folders, long.folders)       # the names are read again
        long.copies[1] = cs.Copy(NOW)
        self.assertEqual((long.folder(1, "Short", ME, (names[0].lower(),)), long.copies), ("Short", {}))     # shared until now: the next copy goes elsewhere

    def test_a_page_built_in_another_way_is_no_whole_copy(self):
        for left in (0, 50):
            with self.subTest(left=left):
                self.setUp()
                self.steam.games[10][1] = {f"f{i}": b"x" for i in range(60)}
                full = self.steam.second
                self.steam.second = lambda a, i, full=full, left=left: full(a, i).replace("next &gt;", "more &gt;") if left else "<p>something else</p>"
                whole, out = self.run_copy()
                self.assertEqual((whole, out.count, out.problems, self.book.copies[10].at), (False, left, [f"Alpha: {left}/60"], 0.0))
                self.assertFalse(cs.rows_of(self.book, options(), ())[0].fresh)

    def test_without_a_date_the_file_itself_tells(self):
        self.change(b"one", "?")
        self.run_copy()
        self.change(b"two", "?")
        whole, out = self.run_copy(now=NOW + 15 * DAY)
        self.assertEqual((whole, out.done, self.tree()["Alpha/save/one.sav"]), (True, {10: 1}, b"two"))

    def test_an_address_that_is_none(self):
        self.steam.broken = {"save/one.sav": ValueError(SECRET)}
        whole, out = self.run_copy()
        self.assertEqual((whole, out.done, out.problems), (False, {10: 1}, ["Alpha: save/one.sav: ValueError"]))

    def test_the_file_and_two_folders(self):
        self.run_copy()
        self.book.at = NOW
        back = cs.books_from(json.loads(json.dumps(cs.books_to({ME: self.book}))))[ME]
        self.assertEqual(back, self.book)
        self.assertNotIn(SECRET, json.dumps(cs.books_to({ME: self.book})))
        other = cs.Book(NOW + 5, {20: cs.CloudGame(20, "Beta", 1, 5)}, str(self.root), {20: "Beta"}, {20: cs.Copy(NOW + 5, 1, 5, 0, {"a": ("5|0", "a")})})
        got = cs.books_from(folder_merge.JSON_RULES[cs.FILE](cs.books_to({ME: self.book}), cs.books_to({ME: other, OTHER: other}), True))
        self.assertEqual((sorted(got), list(got[ME].games), sorted(got[ME].copies), got[ME].folders), ([ME, OTHER], [20], [10, 20], {10: "Alpha", 20: "Beta"}))
        for rubbish in (None, [], {"accounts": 5}, {"accounts": {ME: 5}}, {"accounts": {ME: {"games": {"x": 1, "5": []}, "folders": {"5": "../up", "6": 3}, "copies": {"5": {"files": {"a": 1}}, "6": 3}}}}):
            for book in cs.books_from(rubbish).values():
                self.assertEqual((book.games, book.folders), ({}, {}))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.home / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, cl_pause=0.5, cl_free_mb=0, cl_dir=str(self.home / "copies"), free_sessionid="x", steam_path=str(self.home / "nosteam"))
        self.now, self.jobs, self.logs, self.notes, self.steam, self.who, self.there = NOW, [], [], [], Steam(), ME, {10}
        for name, value in (("FILE_SECONDS", 0.0),):
            mock.patch.object(desk_, name, value).start()
        mock.patch.object(desk_, "find_steam_folder", lambda _p: None).start()
        self.addCleanup(mock.patch.stopall)
        self.desk = desk_.CloudDesk(lambda: self.s, lambda: Translator("en"), log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                                    desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                                    session=lambda _s: self.steam, login=lambda _s: self.who, owner=lambda _s: ME, there=lambda _s: self.there, opener=self.steam_file, clock=lambda: self.now)
        self.clock = 0.0

    def steam_file(self, url):
        return self.steam.file(url)

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def do(self, fn, *a):
        got = fn(*a)
        self.run_jobs()
        return got

    def tick(self, hours=0.0):
        self.clock += 300.0
        self.now += hours * HOUR
        self.desk.tick(self.clock)
        self.run_jobs()

    def files(self):
        root = self.home / "copies"
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())

    def rows(self, place=hidden_games.TOOLS):
        return [(r.name, r.count, r.fresh, r.installed) for r in self.desk.rows(place)]

    def test_a_look_costs_one_question(self):
        self.assertTrue(self.do(self.desk.start))
        self.assertEqual((self.steam.asked, self.rows(), self.desk.view.at), ([0], [("Beta & Söhne", 1, False, False), ("Alpha", 2, False, True)], NOW))
        self.assertEqual((self.files(), len(self.logs), self.notes), ([], 1, []))
        self.assertEqual(cs.load(cfg.DATA_DIR / cs.FILE)[ME].games[10].name, "Alpha")

    def test_copying(self):
        self.assertTrue(self.do(self.desk.copy))
        self.assertEqual((self.steam.asked, self.files()), ([0, 10, 20], ["Alpha/save/one.sav", "Alpha/save/two.sav", "Beta & Söhne/%WinMyDocuments%/Beta/slot.dat"]))
        self.assertEqual((self.desk.view.last.count, [r[2] for r in self.rows()], self.desk.view.running), (3, [True, True], ""))
        self.do(self.desk.copy)
        self.assertEqual((self.steam.asked[3:], len(self.steam.fetched)), ([0], 3))                 # nothing new: only the first page
        self.steam.games[10][1]["third"] = b"3"
        self.do(self.desk.copy)
        self.assertEqual((self.steam.asked[4:], len(self.steam.fetched)), ([0, 10], 4))
        self.assertEqual(self.desk.folder(10), self.home / "copies/Alpha")
        self.assertEqual([c for _f, c in self.desk.files(10)], [True] * 3)

    def test_which_games(self):
        self.s.cl_scope = "absent"
        self.do(self.desk.copy)
        self.assertEqual({a for a, _n in self.steam.fetched}, {20})
        self.do(self.desk.copy, [10])                       # asked for by name, whatever the options say
        self.assertEqual({a for a, _n in self.steam.fetched}, {10, 20})

    def test_a_hidden_game_gets_no_folder(self):
        self.s.hidden_games = [10]
        self.do(self.desk.copy)
        self.assertEqual({a for a, _n in self.steam.fetched}, {20})
        self.s.cl_hidden = True
        self.do(self.desk.copy)
        self.assertEqual({a for a, _n in self.steam.fetched}, {10, 20})

    def test_by_itself(self):
        self.desk.tick(0.0)
        self.assertIsNone(self.desk._thread)
        self.tick()                                         # first whose list it is, then the look
        self.tick()
        self.assertEqual((self.steam.asked, self.files()), ([0], []))
        self.tick(71)
        self.assertEqual(len(self.steam.asked), 1)
        self.tick(1)
        self.assertEqual(len(self.steam.asked), 2)
        self.s.cl_copy = True                               # switched on: now, not in three days
        self.desk.options_changed()
        self.tick()
        self.assertEqual((len(self.files()), self.notes), (3, []))
        self.s.cl_on = False
        self.tick(500)
        self.assertEqual(len(self.steam.asked), 5)

    def test_without_a_login_nobody_is_asked(self):
        self.who = ""
        self.desk.tick(0.0)
        self.tick()
        self.tick()
        self.assertEqual((self.steam.asked, self.desk.view.error), ([], ""))
        self.do(self.desk.start)
        self.assertEqual((self.desk.view.error, desk_.status_text(EN, self.desk)), (cs.LOGIN, EN("paid_err_login")))
        self.who = OTHER
        self.do(self.desk.start)
        self.assertEqual((self.desk.view.error, self.steam.asked), (desk_.OTHER, []))

    def test_messages(self):
        self.s.cl_copy, self.s.cl_tell = True, "all"
        self.desk.tick(0.0)
        self.tick()
        self.tick()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertIn("Alpha (2)", self.notes[0][2])
        self.assertNotIn("Alpha", self.notes[1][3])
        self.notes.clear()
        self.s.hidden_games, self.s.cl_hidden = [10], True
        self.steam.games[10][1]["third"] = b"3"
        self.tick(100)
        self.assertEqual((self.notes, len(self.files())), ([], 4))                                  # copied, but nobody hears its name
        self.s.cl_tell, self.steam.games[20][1]["Beta/x"] = "trouble", b"4"
        self.steam.broken = {"Beta/x": urllib.error.HTTPError(f"https://x/?{SECRET}", 404, "", {}, None)}
        self.tick(100)
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertIn("HTTP 404", self.notes[0][2])
        self.assertEqual(self.notes[1][2], EN("cl_plain_bad"))
        self.notes.clear()
        self.tick(4)
        self.assertEqual(self.notes, [])                    # said once
        self.assertNotIn(SECRET, "".join(self.logs))

    def test_a_problem_with_a_hidden_game_does_not_name_it(self):
        self.s.cl_copy, self.s.hidden_games, self.s.cl_hidden = True, [10], True
        self.steam.broken = {"save/one.sav": urllib.error.HTTPError("x", 404, "", {}, None)}
        self.desk.tick(0.0)
        self.tick()
        self.tick()
        self.assertEqual([n[2] for n in self.notes], [EN("cl_plain_bad")] * 3)

    def test_troubles(self):
        for code, want in ((500, cs.NET), (403, cs.LOGIN)):
            self.steam.code = code
            self.do(self.desk.start)
            self.assertEqual((self.desk.view.error, self.desk.view.at), (want, 0))
        self.steam.code = 429
        self.do(self.desk.start)
        self.assertEqual((self.desk.start(), self.desk.action("cloud_look", {})["ok"], self.desk.resting), (False, False, True))
        self.now, self.steam.code = self.now + desk_.REST, 0
        self.assertTrue(self.do(self.desk.start))
        self.assertEqual((self.desk.view.error, len(self.rows())), ("", 2))
        self.steam.games = {}
        self.do(self.desk.start)
        self.assertEqual((self.desk.view.error, len(self.rows())), (cs.PAGE, 2))                    # a cloud is not emptied over night

    def test_the_folder_must_not_be_steams_own(self):
        steam = self.home / "steam"
        with mock.patch.object(desk_, "find_steam_folder", lambda _p: steam):
            self.s.cl_dir = str(steam / "userdata" / "x")
            self.do(self.desk.copy)
        self.assertEqual((self.desk.view.error, self.steam.fetched, (steam / "userdata").exists()), (desk_.INSIDE, [], False))
        self.assertIn(str(steam), desk_.status_text(EN, self.desk))

    def test_a_folder_that_cannot_be_reached(self):
        (self.home / "file").write_text("x")
        self.s.cl_dir = str(self.home / "file" / "below")
        self.do(self.desk.copy)
        self.assertEqual((self.desk.view.error, self.steam.fetched), (desk_.FAILED, []))
        self.assertEqual(len(self.rows()), 2)               # Steam's list is known all the same

    def test_stopping(self):
        real = self.steam.file
        self.steam.file = lambda url: (self.desk.stop(), real(url))[1]
        self.do(self.desk.copy)
        self.assertEqual((self.files(), self.desk.view.error, self.desk.view.running), ([], "", ""))
        self.steam.file = real
        self.s.cl_copy = True
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.tick()
        self.assertEqual(self.files(), [])                  # stopped by hand: not again at once
        self.tick(4)
        self.assertEqual(len(self.files()), 3)

    def test_another_account(self):
        self.do(self.desk.start)
        self.steam.games = {30: ["Gamma", {"a": b"a"}]}
        self.s.steam_id = self.who = OTHER
        self.desk._owner = lambda _s: OTHER
        self.desk.options_changed()
        self.assertEqual(self.rows(), [])
        self.do(self.desk.start)
        self.assertEqual(([r[0] for r in self.rows()], sorted(cs.load(cfg.DATA_DIR / cs.FILE))), (["Gamma"], [ME, OTHER]))

    def test_an_answer_of_the_account_before_is_thrown_away(self):
        self.desk.start()
        self.desk.other_account()
        end = time.monotonic() + 10
        while not self.jobs and time.monotonic() < end:
            time.sleep(0.002)
        self.run_jobs()
        self.assertEqual((self.rows(), self.desk.view.error), ([], ""))

    def test_switched_off_while_it_copies_by_itself(self):
        """What the program does by itself ends with the option, what was asked for goes on."""
        for option in ("cl_on", "cl_copy"):
            for by_hand in (False, True):
                with self.subTest(option=option, by_hand=by_hand):
                    self.setUp()
                    self.s.cl_copy = True
                    self.desk.options_changed()
                    real = self.steam.file

                    def change(url, real=real, option=option):
                        setattr(self.s, option, False)
                        self.desk.options_changed()
                        return real(url)
                    self.steam.file = change
                    if by_hand:
                        self.do(self.desk.copy)
                    else:
                        self.desk.tick(0.0)
                        self.tick()
                        self.tick()
                    self.assertEqual(len(self.files()), 3 if by_hand else 0)
                    self.assertEqual((self.desk.view.running, self.desk.view.error), ("", ""))

    def test_a_slow_drive_does_not_hold_up_the_window(self):
        free, real = [], cs.save

        def save(*a):
            def ask():
                self.desk.rows(hidden_games.TOOLS)
                free.append(True)
            other = threading.Thread(target=ask)
            other.start()
            other.join(5)
            return real(*a)
        with mock.patch.object(cs, "save", save):
            self.do(self.desk.start)
        self.assertEqual((free, len(self.rows())), ([True], 2))

    def test_an_option_changed_during_a_look(self):
        real = self.steam.open

        def change(*a, **k):
            self.steam.open = real
            self.s.cl_copy = True
            self.desk.options_changed()
            return real(*a, **k)
        self.desk.tick(0.0)
        self.steam.open = change
        self.do(self.desk.start)
        self.assertEqual(self.files(), [])
        self.tick()
        self.assertEqual(len(self.files()), 3)

    def begin(self):
        """It copies by itself, and the first look is due."""
        self.s.cl_copy = True
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.tick()
        self.tick()

    def test_looking_at_the_list_does_not_put_off_the_copying(self):
        """v3.5.4: whoever opened the page every other day never got a copy."""
        self.begin()
        self.steam.games[10][1]["third"] = b"3"
        for _day in range(5):
            self.now += DAY
            self.do(self.desk.wake, True)
            self.tick()
        self.assertEqual(len(self.files()), 4)

    def test_what_was_broken_off_goes_on(self):
        """v3.5.4: after an error, a stop or the end of the program in the middle, not only in three days."""
        real = self.steam.file
        for how in ("limit", "stop", "quit"):
            with self.subTest(how=how):
                self.setUp()
                real = self.steam.file

                def file(url, how=how, real=real):
                    if "slot.dat" not in url:
                        return real(url)
                    if how == "limit":
                        raise urllib.error.HTTPError("x", 429, "", {}, None)
                    self.desk._stop.set() if how == "quit" else self.desk.stop()
                    return real(url)
                self.steam.file = file
                self.begin()
                self.assertEqual(len(self.files()), 2)
                self.steam.file = real
                if how == "quit":
                    self.desk = desk_.CloudDesk(lambda: self.s, lambda: EN, log=self.logs.append, post=self.jobs.append, changed=lambda: None, session=lambda _s: self.steam,
                                                login=lambda _s: self.who, owner=lambda _s: ME, there=lambda _s: self.there, opener=self.steam_file, clock=lambda: self.now)
                    self.clock = 0.0
                    self.desk.tick(0.0)
                    self.tick()
                self.tick(4)
                self.assertEqual(len(self.files()), 3)

    def test_one_page_steam_cannot_show(self):
        """v3.5.4: the smallest game comes first; with its page broken no other game was ever copied."""
        real = self.steam.second

        def second(appid, index):
            if appid == 10:
                raise urllib.error.HTTPError("x", 500, "", {}, None)
            return real(appid, index)
        self.steam.second = second
        self.do(self.desk.copy)
        self.assertEqual((self.files(), self.desk.view.last.problems, self.desk.view.error), (["Beta & Söhne/%WinMyDocuments%/Beta/slot.dat"], ("Alpha: HTTP 500",), ""))
        self.do(self.desk.copy, [10])
        self.assertEqual(self.desk.view.error, cs.NET)      # the only one: then it is simply an error
        self.steam.games.update({a: [f"G{a}", {"a": b"a"}] for a in range(30, 36)})
        self.steam.second = lambda _a, _i: (_ for _ in ()).throw(urllib.error.HTTPError("x", 500, "", {}, None))
        self.steam.asked.clear()
        self.do(self.desk.copy)
        self.assertEqual((len(self.steam.asked), self.desk.view.error), (4, cs.NET))                # the list and three games

    def test_two_accounts_share_the_folder(self):
        self.do(self.desk.copy)
        self.s.steam_id = self.who = OTHER
        self.desk._owner = lambda _s: OTHER
        self.desk.options_changed()
        self.steam.games[10][1]["save/one.sav"] = b"other"
        self.do(self.desk.copy)
        self.assertEqual([(self.home / "copies" / f / "save/one.sav").read_bytes() for f in ("Alpha", f"Alpha ({OTHER})")], [b"one", b"other"])

    def test_the_files_of_the_account_before_stay_away(self):
        self.do(self.desk.start)
        real = cs.fetch_files

        def fetch(*a, **k):
            got = real(*a, **k)
            self.desk.other_account()
            return got
        with mock.patch.object(cs, "fetch_files", fetch):
            self.desk.show(10)
            time.sleep(0.2)
        self.assertEqual(self.desk._files, {})

    def test_files_seen_before_are_forgotten_when_the_game_changes(self):
        self.do(self.desk.start)
        for appid in (10, 20):
            self.do(self.desk.show, appid)
        self.steam.games[10][1]["third"] = b"3"
        self.do(self.desk.start)
        self.assertEqual((self.desk.files(10), len(self.desk.files(20))), (None, 1))

    def test_a_drive_that_never_answers(self):
        """v3.5.4: it must not keep the PC on for ever, nor block everything after it."""
        gate = threading.Event()
        self.addCleanup(gate.set)
        real = self.steam.file
        self.steam.file = lambda url: (gate.wait(20), real(url))[1]
        self.desk.copy()
        end = time.monotonic() + 10
        while not self.steam.asked[1:] and time.monotonic() < end:
            time.sleep(0.002)
        time.sleep(0.05)
        self.assertTrue(self.desk.copying)
        old = self.desk._thread
        self.desk._alive -= desk_.STUCK + 1
        self.assertEqual((self.desk.copying, self.desk.running), (False, True))
        self.desk.tick(0.0)
        self.assertTrue(self.desk.running)                  # nobody has stopped it, perhaps it comes back
        self.desk.stop()
        self.desk.tick(1.0)
        self.assertFalse(self.desk.running)
        self.steam.file = real
        self.steam.games[30] = ["Gamma", {"a": b"a"}]
        self.do(self.desk.copy)
        gate.set()
        old.join(10)
        self.run_jobs()
        self.assertEqual((len(self.rows()), sorted(cs.load(cfg.DATA_DIR / cs.FILE)[ME].copies)), (3, [10, 20, 30]))     # the late one writes nothing over it

    def test_the_book_is_not_written_after_every_game(self):
        self.steam.games.update({a: [f"G{a}", {"a": b"a"}] for a in range(30, 38)})
        with mock.patch.object(cs, "save", wraps=cs.save) as save:
            self.do(self.desk.copy)
        self.assertLess(save.call_count, 6)
        self.assertEqual(len(cs.load(cfg.DATA_DIR / cs.FILE)[ME].copies), 10)

    def test_the_files_of_one_game(self):
        self.do(self.desk.start)
        self.assertIsNone(self.desk.files(10))
        self.assertTrue(self.do(self.desk.show, 10))
        self.assertEqual([(f.name, c) for f, c in self.desk.files(10)], [("save/one.sav", False), ("save/two.sav", False)])

    def test_gone_from_the_cloud(self):
        self.do(self.desk.copy)
        del self.steam.games[10]
        self.steam.games[30] = ["Gamma", {"a": b"a"}]
        self.do(self.desk.start)
        self.assertEqual([(r.name, r.gone) for r in self.desk.rows(hidden_games.TOOLS)], [("Beta & Söhne", False), ("Gamma", False), ("Alpha", True)])
        self.assertFalse(self.desk.action("cloud_save", {"appid": 10})["ok"])                       # there is nothing left to copy

    def test_the_phone(self):
        page = remote_cloud.answer(self.desk, {"open": "1"})
        self.assertTrue(page["running"])
        self.run_jobs()
        self.do(self.desk.copy, [10])
        self.s.hidden_games = [20]
        page = remote_cloud.answer(self.desk, {})
        self.assertEqual((page["running"], page["games"], page["files"], page["copied"], page["counts"]), (False, 1, 2, 1, {"all": 1, "open": 0, "absent": 0, "gone": 0}))
        self.assertEqual(page["items"], [{"appid": 10, "name": "Alpha", "files": 2, "size": "9 B", "copied": int(NOW), "fresh": True, "gone": False, "installed": True}])
        text = json.dumps(page)
        self.assertFalse([x for x in (str(self.home), "one.sav", SECRET, "Beta") if x in text])
        self.assertEqual(remote_cloud.answer(self.desk, {"show": "odd"})["show"], "all")
        self.assertEqual((self.desk.action("cloud_save", {"appid": 20})["ok"], self.desk.action("odd", {})["ok"], self.desk.action("cloud_stop", {})["ok"]), (False, False, True))
        self.assertTrue(self.desk.action("cloud_save", {"appid": 10})["ok"])
        self.assertFalse(self.desk.action("cloud_look", {})["ok"])
        self.run_jobs()

    def test_the_server_without_a_window(self):
        """The real engine, from the phone's question to the file in the folder."""
        from steam_idle.headless import Engine, Options
        self.addCleanup(cache_store.close_all)
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = self.s, [Game(10, "Alpha")]
        c = e.cloud
        c._session, c._login, c._owner, c._there, c._opener = (lambda _s: self.steam), (lambda _s: ME), (lambda _s: ME), (lambda _s: {10}), self.steam.file

        def finish():
            end = time.monotonic() + 20
            while (c._thread is not None or not e.events.empty()) and time.monotonic() < end:
                if e.events.empty():
                    time.sleep(0.002)
                else:
                    e.events.get()()
        self.assertTrue(e.remote_cloud({"open": "1"})["running"])
        finish()
        self.assertEqual((e.remote_cloud({})["games"], e.remote_cloud({})["error"]), (2, ""))
        self.assertTrue(e.remote_action("cloud_save", {})["ok"])
        finish()
        self.assertEqual((len(self.files()), e.remote_cloud({})["copied"]), (3, 2))
        for button in ("cloud:trophy_look", "cloud:cl_now"):
            self.assertIn(button, e.presses())


class TextTest(unittest.TestCase):
    def test_every_language_says_everything(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))

    def test_every_error_has_a_text(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for key in desk_.ERRORS.values():
                self.assertNotEqual(t(key), key)


if __name__ == "__main__":
    unittest.main()
