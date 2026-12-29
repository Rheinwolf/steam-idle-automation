"""Mods from the Steam Workshop (v3.5.9): rules, copies, the desk, the phone. Steam and its folders are made up."""
import errno
import json
import os
import re
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, folder_merge, folder_move, hidden_games, media_library as ml, mod_desk as desk_, mod_watch as mw, remote_mods, safe_store
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("mods").TEXTS

ME = str(STEAMID64_BASE + 7)
NOW = 1_760_000_000.0
HOUR, DAY = 3600.0, 86400.0
EN = Translator("en")
WIRE, PAC, SKIN, HERO = "160250458", "104691717", "557962238", "9001"
PC = "0123456789ab"


def options(**kw):
    return mw.options_from(kw)


def said(title="", latest=NOW - 100 * DAY, subs=5, gone=False):
    return {"title": title, "latest": int(latest), "subs": subs, "gone": gone}


GONE = said("", 0, 0, True)


def book_of(**facts):
    return mw.Book(at=NOW, seen=NOW, mods={k.strip("_"): f for k, f in facts.items()})


def fact(appid=10, title="Wire", **kw):
    return mw.Fact(appid, title, **{"latest": 100, "have": 100, "mark": "100", "size": 3, "asked": NOW - DAY, **kw})


class OptionsTest(unittest.TestCase):
    def test_nothing_strange_gets_in(self):
        o = options(mods_on="yes", mods_hours=9999, mods_sure=-3, mods_keep="x", mods_tell="shout", mods_scope=[], mods_skip=[5, "6", True, -1, 5], mods_games=None, mods_dir=7)
        self.assertEqual((o["mods_on"], o["mods_hours"], o["mods_sure"], o["mods_keep"], o["mods_tell"], o["mods_scope"], o["mods_skip"], o["mods_games"], o["mods_dir"]), (True, 336, 0, 1, "none", "all", [5], [], ""))
        self.assertEqual(options(), mw.options_from(cfg.Settings()))
        self.assertEqual({k for k in vars(cfg.Settings()) if k.startswith("mods_")}, set(options()))
        self.assertFalse(options()["mods_copy"])

    def test_where_the_copies_go(self):
        self.assertEqual(mw.target(options()), mw.documents() / "Steam-Workshop")
        self.assertEqual(mw.target(options(mods_dir="mods")), mw.documents() / "mods")
        here = Path(tempfile.gettempdir()).resolve()
        self.assertEqual(mw.target(options(mods_dir=str(here))), here)

    def test_a_pc_is_not_named(self):
        one = mw.place_id(Path("/s"), "TOBI-PC")
        self.assertRegex(one, r"^[0-9a-f]{12}$")
        self.assertEqual(one, mw.place_id(Path("/s"), "tobi-pc"))
        self.assertNotEqual(one, mw.place_id(Path("/s"), "other"))


class BookTest(unittest.TestCase):
    def here(self, item, appid=10, have=100, folder=Path("/x"), size=3):
        return mw.Here(item, appid, folder, size, have, str(have) if have else "m1-3")

    def test_first_look_then_an_update(self):
        b, o = mw.Book(), options()
        b.look({WIRE: self.here(WIRE)}, NOW)
        self.assertEqual(mw.state_of(b.mods[WIRE], o, NOW), mw.UNKNOWN)
        self.assertEqual(b.learn({WIRE: said("Wire", 100)}, o, NOW), [])
        self.assertEqual(mw.state_of(b.mods[WIRE], o, NOW), mw.OK)
        news = b.learn({WIRE: said("Wire", NOW)}, o, NOW + 5)
        self.assertEqual(news, [mw.News(WIRE, 10, "update", "Wire")])
        self.assertEqual(mw.state_of(b.mods[WIRE], o, NOW + 5), mw.WAITS)            # Steam has not brought it yet
        self.assertEqual(b.learn({WIRE: said("Wire", NOW)}, o, NOW + 9), [])          # once is enough
        b.look({WIRE: self.here(WIRE, have=int(NOW))}, NOW + 10)
        self.assertEqual(mw.state_of(b.mods[WIRE], o, NOW + 10), mw.FRESH)
        self.assertEqual(mw.state_of(b.mods[WIRE], o, NOW + 15 * DAY), mw.OK)

    def test_gone_needs_a_second_look(self):
        b, o = book_of(**{"_1": fact()}), options()
        self.assertEqual(b.learn({"1": GONE}, o, NOW), [])
        self.assertEqual((mw.state_of(b.mods["1"], o, NOW), b.mods["1"].sure, b.mods["1"].title), (mw.GONE, False, "Wire"))
        self.assertFalse(b.again(o, NOW + 5 * HOUR))
        self.assertTrue(b.again(o, NOW + 6 * HOUR))
        self.assertEqual(b.learn({"1": GONE}, o, NOW + 6 * HOUR), [mw.News("1", 10, "gone", "Wire")])
        self.assertEqual(b.learn({"1": GONE}, o, NOW + 7 * HOUR), [])
        b.learn({"1": said("Wire", 100)}, o, NOW + 8 * HOUR)                             # it is back
        self.assertEqual((b.mods["1"].gone_at, b.mods["1"].sure), (0.0, False))
        self.assertEqual(b.learn({"1": GONE}, options(mods_sure=0), NOW + 9 * HOUR), [mw.News("1", 10, "gone", "Wire")])

    def test_what_was_gone_before_is_no_news(self):
        b = mw.Book()
        b.look({"1": self.here("1")}, NOW)
        self.assertEqual(b.learn({"1": GONE}, options(), NOW), [])
        self.assertTrue(b.mods["1"].sure)
        self.assertEqual(b.learn({"1": GONE}, options(), NOW + DAY), [])

    def test_steam_has_a_bad_day(self):
        b = book_of(_1=fact(), _2=fact(), _3=fact())
        before = dict(b.mods)
        self.assertIsNone(b.learn({k: GONE for k in "123"}, options(), NOW))
        self.assertEqual((b.mods, b.at), (before, NOW))
        self.assertEqual(b.learn({"1": GONE, "2": GONE, "3": said("x", 100)}, options(), NOW), [])
        self.assertEqual(sum(bool(f.gone_at) for f in b.mods.values()), 2)

    def test_one_author_deletes_everything(self):
        """v3.6.2: that many at once are not believed at first, but not doubted for ever either."""
        b, all_gone = book_of(_1=fact(), _2=fact(), _3=fact()), {k: GONE for k in "123"}
        self.assertIsNone(b.learn(all_gone, options(), NOW))
        b = mw.book_from(json.loads(json.dumps(mw.book_to(b))))             # the program was started again
        self.assertIsNone(b.learn(all_gone, options(), NOW + 23 * HOUR))
        self.assertEqual([n.kind for n in b.learn(all_gone, options(), NOW + DAY)], ["gone"] * 3)
        self.assertEqual((b.doubt, {f.gone_at for f in b.mods.values()}), (0.0, {NOW}))
        b = book_of(_1=fact(), _2=fact(), _3=fact())
        self.assertIsNone(b.learn(all_gone, options(), NOW))
        b.learn({k: said("x", 100) for k in "123"}, options(), NOW + HOUR)
        self.assertIsNone(b.learn(all_gone, options(), NOW + 2 * DAY))      # another bad day begins anew

    def test_a_folder_that_cannot_be_read(self):
        def newest(_folder):
            raise PermissionError(errno.EACCES, "no")
        got = mw.here([ml.WorkshopItem(10, "1", Path("/x"), 3)], newest)
        self.assertEqual(got["1"].mark, "")

    def test_the_list_could_not_be_read(self):
        b = book_of(_1=fact())
        b.look({"1": self.here("1", have=0)}, NOW)
        self.assertEqual((b.mods["1"].have, b.mods["1"].mark), (100, "100"))

    def test_given_up_or_only_unplugged(self):
        b = book_of(_1=fact(), _2=fact(copy=mw.Copy(NOW, "100", "G/W [2]", 3)))
        b.look({}, NOW, whole=False)
        self.assertTrue(b.mods["1"].files)
        b.look({}, NOW, whole=False, games=(20,))
        self.assertTrue(b.mods["1"].files)
        b.look({}, NOW + 1, whole=False, games=(10,))                                 # the drive of its game is there
        self.assertEqual(b.ask(), ["1", "2"])                                          # one last question: was it taken down?
        b.learn({"1": said("Wire", 100), "2": said("W", 100)}, options(), NOW + 2)
        b.tidy(NOW + 2)
        self.assertEqual((list(b.mods), mw.state_of(b.mods["2"], options(), NOW)), (["2"], mw.LEFT))
        b = book_of(_1=fact())
        b.look({}, NOW + 1)
        b.learn({"1": GONE}, options(), NOW + 2)
        b.tidy(NOW + 2)
        self.assertIn("1", b.mods)
        b.learn({"1": GONE}, options(), NOW + 200 * DAY)
        b.tidy(NOW + 200 * DAY)
        self.assertEqual(b.mods, {})

    def test_two_libraries(self):
        lib = Path("/a"), Path("/b")
        items = [ml.WorkshopItem(10, "1", lib[0], 0, 100, ml.W_MISSING), ml.WorkshopItem(10, "1", lib[1], 5, 90), ml.WorkshopItem(10, "2", lib[0], 7, 0, ml.W_UNLISTED), ml.WorkshopItem(10, "3", lib[0], 0, 100, ml.W_MISSING)]
        got = mw.here(items, newest=lambda _p: 44)
        self.assertEqual((got["1"].folder, got["1"].have, got["2"].mark, got["3"].folder), (items[1].folder, 90, "m44-7", None))
        self.assertEqual(mw.here(items[1::-1], newest=lambda _p: 1)["1"].folder, items[1].folder)

    def test_rows(self):
        b = book_of(_1=fact(title="b"), _2=fact(title="a", gone_at=NOW), _3=fact(20, "c", latest=int(NOW)), _4=fact(30, "d"), _5=fact(title="e", listed=False, files=False))
        rows = mw.rows_of(b, options(mods_skip=[30]), lambda a: f"G{a}", {20: int(NOW - DAY), 10: 50}, NOW)
        self.assertEqual([(r.item, r.state, r.since) for r in rows], [("2", "gone", False), ("3", "waits", True), ("1", "ok", True)])
        for order, wanted in (("name", "213"), ("game", "213"), ("size", "213"), ("changed", "231")):
            self.assertEqual("".join(r.item for r in mw.rows_of(b, options(mods_skip=[30], mods_order=order), lambda a: f"G{a}", {}, NOW)), wanted, order)
        self.assertEqual([r.item for r in mw.rows_of(b, options(), lambda a: "", {}, NOW, {10})], ["3", "4"])
        self.assertIn("?id=3", rows[1].url)


class FileTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "data" / mw.FILE

    def test_round_trip(self):
        b = book_of(_1=fact(copy=mw.Copy(NOW, "100", "Garry's Mod/Wire [1]", 3)), _2=fact(files=False, listed=False, gone_at=NOW, sure=True, subs=4))
        b.root, b.through = "/copies", NOW
        self.assertTrue(mw.save(self.path, PC, b))
        self.assertEqual(mw.load(self.path)[PC], b)
        other = "ba9876543210"
        mw.save(self.path, other, book_of(_7=fact()))
        self.assertEqual(set(mw.load(self.path)), {PC, other})

    def test_rubbish(self):
        for raw in (None, [], {"pcs": 3}, {"pcs": {"x": {}}}, {"pcs": {PC: []}}, {"pcs": {PC: {"mods": {"a": {}, "1": None, "2": {"app": -1}, "3": {"app": 5, "copy": {"path": "../x"}, "title": 4, "size": "no"}}}}}):
            for b in mw.books_from(raw).values():
                self.assertTrue(set(b.mods) <= {"3"})
                self.assertTrue(all(f.copy is None and f.title == "" for f in b.mods.values()))
        for bad in ("a", "a/b/c", "../b", "a/..", "a/b:c", "/b", "C:\\x/b", 5):
            self.assertFalse(mw._path_ok(bad), bad)

    def test_a_locked_file_is_left_alone(self):
        mw.save(self.path, PC, book_of(_1=fact()))
        with mock.patch.object(safe_store, "last_status", lambda _p: safe_store.STATUS_LOCKED):
            self.assertFalse(mw.save(self.path, PC, book_of(_2=fact())))
        self.assertEqual(set(mw.load(self.path)[PC].mods), {"1"})

    def test_two_folders_become_one(self):
        copy = mw.Copy(NOW, "100", "G/W [1]", 3)
        a, b = book_of(_1=fact()), book_of(_1=fact(copy=copy), _2=fact(copy=copy))
        a.seen, a.root, b.root = NOW + 5, "/c", "/c"
        got = mw.books_from(mw.merge(mw.books_to({PC: a}), mw.books_to({PC: b, "ba9876543210": b}), True))
        self.assertEqual((got[PC].mods["1"].copy, got[PC].mods["2"].listed, got[PC].through, set(got)), (copy, False, 0.0, {PC, "ba9876543210"}))
        b.root = "/other"
        got = mw.books_from(mw.merge(mw.books_to({PC: a}), mw.books_to({PC: b}), True))
        self.assertIsNone(got[PC].mods["1"].copy)
        self.assertIs(folder_merge.JSON_RULES["mod_watch.json"], mw.merge)

    def test_the_file_moves_along(self):
        self.assertIn('"mod_watch"', Path(folder_move.__file__).read_text(encoding="utf-8"))


class CopyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.root = self.home / "copies"
        self.o = options(mods_free_mb=0)
        self.b = mw.Book()
        self.b.use(self.root)

    def mod(self, item="1", files=None, have=100, title="Wire: tools", appid=10):
        folder = self.home / "steam" / item
        for name, data in (files or {"a.lua": b"one", "sub/b.txt": b"two!"}).items():
            f = folder / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            os.utime(f, (NOW - 100, NOW - 100))
        h = mw.Here(item, appid, folder, sum(len(x) for x in (files or {"": b"onetwo!"}).values()), have, str(have))
        self.b.look({item: h}, NOW, whole=False)
        if not self.b.mods[item].title:
            self.b.learn({item: said(title, have)}, self.o, NOW)
        return h

    def run_all(self, *todo, **kw):
        return mw.copy_all(self.b, todo, lambda a: "Garry's Mod", self.o, now=kw.pop("now", NOW), **kw)

    def files(self, root=None):
        root = root or self.root
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())

    def test_a_copy(self):
        h = self.mod()
        self.assertTrue(mw.wanted(self.b, "1", self.o, ()))
        got, whole = self.run_all(h)
        self.assertEqual((got.count, got.size, whole), (1, 7, True))
        rel = self.b.mods["1"].copy.path
        self.assertRegex(rel, r"^Garry's Mod/Wire.* tools \[1\]$")
        self.assertEqual(self.files(), [f"{rel}/a.lua", f"{rel}/sub/b.txt"])
        self.assertEqual(int((self.root / rel / "a.lua").stat().st_mtime), int(NOW - 100))
        self.assertEqual((mw.copy_state(self.b.mods["1"]), mw.wanted(self.b, "1", self.o, ())), (mw.GOOD_COPY, False))
        got, _w = self.run_all(h)
        self.assertEqual((got.count, got.same), (0, 1))

    def test_another_version_keeps_the_old_one(self):
        self.run_all(self.mod())
        for i, data in enumerate((b"v2", b"v3!", b"v4!!"), 1):
            h = self.mod(files={"a.lua": data}, have=100 + i)
            self.assertEqual(mw.copy_state(self.b.mods["1"]), mw.OLD_COPY)
            got, _w = self.run_all(h, now=NOW + i * DAY)
            self.assertEqual(got.count, 1)
        rel = self.b.mods["1"].copy.path
        self.assertEqual((self.root / rel / "a.lua").read_bytes(), b"v4!!")
        old = mw.older(self.root, rel, "1")
        self.assertEqual(len(old), 1)
        self.assertEqual(Path(old[0], "a.lua").read_bytes(), b"v3!")
        self.o["mods_keep"] = 0
        self.run_all(self.mod(files={"a.lua": b"v5!!!"}, have=110), now=NOW + 9 * DAY)
        self.assertEqual(mw.older(self.root, rel, "1"), [])

    def test_a_thrown_away_copy_comes_back(self):
        import shutil
        h = self.mod()
        self.run_all(h)
        shutil.rmtree(self.root / self.b.mods["1"].copy.path)
        self.assertTrue(mw.wanted(self.b, "1", self.o, ()))
        self.assertEqual(self.run_all(h)[0].count, 1)

    def test_what_lies_there_already_is_recognised(self):
        h = self.mod()
        self.run_all(h)
        self.b.use(self.home / "x")
        self.assertIsNone(self.b.mods["1"].copy)
        self.b.use(self.root)
        got, _w = self.run_all(h)
        self.assertEqual((got.count, got.same, mw.copy_state(self.b.mods["1"])), (0, 1, mw.GOOD_COPY))

    def test_who_is_copied(self):
        self.mod()
        for o, hidden, wanted in ((dict(), (), True), (dict(mods_skip=[10]), (), False), (dict(), {10}, False), (dict(mods_gone_only=True), (), False), (dict(mods_scope="only"), (), False),
                                  (dict(mods_scope="only", mods_games=[10]), (), True), (dict(mods_scope="except", mods_games=[10]), (), False), (dict(mods_scope="except"), (), True)):
            self.assertEqual(mw.wanted(self.b, "1", options(**o), hidden), wanted, o)

    def test_the_vanished_ones_first(self):
        todo = [self.mod("1"), self.mod("2", {"a": b"x"}), self.mod("3", {"a": b"x" * 50})]
        self.b.learn({"3": GONE}, self.o, NOW)
        got, _w = self.run_all(*todo)
        self.assertEqual(got.done, ["3", "2", "1"])

    def test_too_big_no_room_or_empty(self):
        h = self.mod()
        self.o["mods_item_mb"] = 0
        self.assertEqual(self.run_all(h)[0].big, 1)
        self.o.update(mods_item_mb=5, mods_free_mb=5)
        got, whole = self.run_all(h, free=lambda _p: 5 * mw.MB + 6)
        self.assertEqual((got.full, whole, self.files()), (True, False, []))
        self.assertTrue(self.run_all(h, free=lambda _p: 5 * mw.MB + 7)[1])
        (self.home / "steam/8").mkdir()
        empty = mw.Here("8", 10, self.home / "steam/8", 0, 100, "100")
        self.b.look({"8": empty}, NOW, whole=False)
        self.assertEqual(self.run_all(empty)[0].busy, 1)

    def test_a_large_one_that_has_vanished_leaves_room_for_the_others(self):
        todo = [self.mod("1", {"a": b"x" * 50}), self.mod("2", {"a": b"x" * 5}), self.mod("3", {"a": b"x" * 6}), self.mod("4", {"a": b"x" * 60})]
        self.b.learn({"1": GONE, "2": GONE}, self.o, NOW)
        self.o["mods_free_mb"] = 1
        got, whole = self.run_all(*todo, free=lambda _p: mw.MB + 20)
        self.assertEqual((got.full, whole, got.done), (True, False, ["2", "3"]))

    def test_stopped_halfway(self):
        h, calls = self.mod(), []
        got, whole = self.run_all(h, stopped=lambda: calls.append(1) or len(calls) > 2)
        self.assertEqual((got.count, whole, self.files()), (0, False, []))
        self.assertFalse(any(p.name.endswith(mw.PART) for p in self.root.rglob("*")))

    def test_steam_writes_meanwhile(self):
        h, real = self.mod(), mw._write

        def write(source, to, stopped):
            got = real(source, to, stopped)
            Path(source).write_bytes(b"other version")
            return got
        with mock.patch.object(mw, "_write", write):
            got, _w = self.run_all(h)
        self.assertEqual((got.busy, got.count, self.files(), self.b.mods["1"].copy), (1, 0, [], None))

    def test_steam_takes_it_away_meanwhile(self):
        import shutil
        h, real = self.mod(), mw._write

        def write(source, to, stopped):
            got = real(source, to, stopped)
            shutil.rmtree(h.folder)
            return got
        with mock.patch.object(mw, "_write", write):
            got, _w = self.run_all(h)
        self.assertEqual((got.busy, got.problems, self.files()), (1, [], []))

    def test_a_broken_mod_does_not_hold_up_the_others(self):
        todo, real = [self.mod(str(i), {"a": b"x" * i}) for i in range(1, 7)], mw.copy_mod

        def broken(bad):
            def fn(book, h, *a, **kw):
                if h.item in bad:
                    raise PermissionError(errno.EACCES, "no", str(self.home))
                return real(book, h, *a, **kw)
            return fn
        with mock.patch.object(mw, "copy_mod", broken({"1", "2"})):
            got, whole = self.run_all(*todo)
        self.assertEqual((got.count, len(got.problems), whole, got.bad), (4, 2, True, {10}))
        self.assertNotIn(str(self.home), "".join(got.problems))
        with mock.patch.object(mw, "copy_mod", broken(set("123456"))), mock.patch.object(mw, "_takes", lambda _root: False):
            got, whole = self.run_all(*todo)
        self.assertEqual((len(got.problems), whole), (3, False))            # it is the drive
        with mock.patch.object(mw, "copy_mod", broken({"1", "2", "3"})):
            got, whole = self.run_all(*todo)
        self.assertEqual((len(got.problems), whole, got.same), (3, True, 3))       # v3.6.2: it is the mods
        self.assertFalse([p for p in self.root.iterdir() if p.is_file()])
        with mock.patch.object(mw, "copy_mod", side_effect=OSError(errno.ENOSPC, "full")):
            self.assertTrue(self.run_all(*todo)[0].full)

    @unittest.skipIf(sys.platform == "win32", "links need rights there")
    def test_no_link_is_followed(self):
        h = self.mod()
        (self.home / "secret").mkdir()
        (self.home / "secret/key.txt").write_text("k")
        os.symlink(self.home / "secret", h.folder / "way")
        os.symlink(self.home / "secret/key.txt", h.folder / "key.txt")
        self.run_all(h)
        self.assertFalse(any("key" in f for f in self.files()))

    def test_names(self):
        self.assertEqual(mw.folder_of("A/B", 10, "../../x", "5").count("/"), 1)
        self.assertTrue(mw._path_ok(mw.folder_of("CON", 10, "a" * 300 + "🎮", "5")))
        self.assertLess(len(mw.folder_of("G", 1, "🎮" * 90, "5").encode()), 200)
        self.assertTrue(mw._path_ok(mw.folder_of("", 10, "", "5")))


class Steam:
    """Two games with mods, and what Steam's server says."""

    def __init__(self, home):
        self.home, self.asked, self.error = home, [], None
        self.says = {WIRE: said("Wire", 100), PAC: said("PAC3", 100), SKIN: said("Skin", 100), HERO: said("Hero", 100)}
        self.have = {10: {WIRE: 100, PAC: 100}, 20: {SKIN: 100, HERO: 100}}
        self.write()

    def write(self):
        import shutil
        apps = self.home / "steamapps"
        (self.home / "config").mkdir(parents=True, exist_ok=True)
        (apps / "workshop").mkdir(parents=True, exist_ok=True)
        (apps / "libraryfolders.vdf").write_text('"libraryfolders"\n{\n}\n', encoding="utf-8")
        for app, name in ((10, "Alpha"), (20, "Beta")):
            (apps / f"appmanifest_{app}.acf").write_text(f'"AppState"\n{{\n"appid" "{app}"\n"name" "{name}"\n"installdir" "{name}"\n"StateFlags" "4"\n"LastPlayed" "50"\n}}\n', encoding="utf-8")
            rows = "".join(f'"{i}"\n{{\n"size" "3"\n"timeupdated" "{v}"\n}}\n' for i, v in self.have[app].items())
            (apps / "workshop" / f"appworkshop_{app}.acf").write_text(f'"AppWorkshop"\n{{\n"appid" "{app}"\n"WorkshopItemsInstalled"\n{{\n{rows}}}\n}}\n', encoding="utf-8")
            place = apps / "workshop/content" / str(app)
            for there in place.iterdir() if place.is_dir() else ():
                if there.name not in self.have[app]:
                    shutil.rmtree(there)
            for i, v in self.have[app].items():
                (place / i).mkdir(parents=True, exist_ok=True)
                (place / i / "mod.bin").write_text(str(v), encoding="utf-8")

    def web(self, url, form):
        ids = [v for k, v in form.items() if k.startswith("publishedfileids")]
        self.asked.append(len(ids))
        if self.error is not None:
            raise self.error
        rows = [{"publishedfileid": i, "result": 9} if self.says[i]["gone"] else {"publishedfileid": i, "result": 1, "title": self.says[i]["title"], "time_updated": self.says[i]["latest"], "subscriptions": 5} for i in ids if i in self.says]
        return {"response": {"publishedfiledetails": rows}}


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.home / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.steam = Steam(self.home / "steam")
        self.s = cfg.Settings(language="en", steam_id=ME, mods_free_mb=0, mods_dir=str(self.home / "copies"), steam_path=str(self.home / "steam"))
        self.now, self.jobs, self.logs, self.notes, self.busy = NOW, [], [], [], False
        mock.patch.object(desk_, "PAUSE", 0.0).start()
        self.addCleanup(mock.patch.stopall)
        self.desk = self.make()
        self.clock = 0.0

    def make(self, host="one"):
        return desk_.ModDesk(lambda: self.s, lambda: EN, lambda: [Game(10, "Alpha")], log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                             desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                             blocked=lambda: self.busy, web=self.steam.web, host=host, clock=lambda: self.now)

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

    def states(self, place=hidden_games.TOOLS):
        return {r.name: r.state for r in self.desk.rows(place)}

    # -- v3.6.2: found while looking for mistakes ----------------------------------------------------
    def test_a_drive_that_is_not_plugged_in(self):
        """Its mods have not been given up; one whose copy nobody has must not vanish from the list."""
        self.do(self.desk.start)
        (self.home / "steam/steamapps/libraryfolders.vdf").write_text(f'"libraryfolders"\n{{\n"1"\n{{\n"path" "{(self.home / "usb").as_posix()}"\n}}\n}}\n', encoding="utf-8")
        for f in ("appmanifest_20.acf", "workshop/appworkshop_20.acf"):
            (self.home / "steam/steamapps" / f).unlink()
        import shutil
        shutil.rmtree(self.home / "steam/steamapps/workshop/content/20")
        self.now += DAY
        self.do(self.desk.start)
        self.assertEqual(set(self.states()), {"Wire", "PAC3", "Skin", "Hero"})

    def test_a_locked_file_is_written_later(self):
        self.desk.tick(0.0)
        with mock.patch.object(mw, "save", lambda *_a: False):
            self.do(self.desk.start)
        self.assertEqual(self.make().rows(hidden_games.TOOLS), [])
        self.tick()
        self.desk._saver.join(10)
        self.assertEqual((len(self.steam.asked), len(self.make().rows(hidden_games.TOOLS))), (1, 4))
        with mock.patch.object(mw, "save", side_effect=OSError("full")):
            self.now += DAY
            self.do(self.desk.start)
        self.desk.close()
        self.assertEqual(self.make()._book().at, int(self.now))

    def test_a_mod_that_cannot_be_copied_costs_no_question(self):
        self.s.mods_copy, real = True, mw.copy_mod

        def broken(book, h, *a, **kw):
            if h.item == WIRE:
                raise PermissionError(errno.EACCES, "no")
            return real(book, h, *a, **kw)
        self.desk.tick(0.0)
        with mock.patch.object(mw, "copy_mod", broken):
            for _ in range(5):
                self.tick(1.1)
        self.assertEqual((len(self.steam.asked), len(self.files()), len(self.desk.view.last.problems)), (1, 3, 1))
        self.tick(1.1)
        self.assertEqual((len(self.steam.asked), len(self.files())), (1, 4))

    def test_steam_leaves_out_the_one_that_is_waited_for(self):
        self.do(self.desk.start)
        self.steam.says[SKIN] = GONE
        self.now += DAY
        self.do(self.desk.start)
        del self.steam.says[SKIN]
        self.tick()
        self.tick(6)
        asked = len(self.steam.asked)
        for _ in range(5):
            self.tick()
        self.assertEqual(len(self.steam.asked), asked)

    def test_steam_comes_later(self):
        self.s.steam_path = ""
        with mock.patch.object(desk_, "find_steam_folder", lambda _p: None):
            desk = self.make()
            desk.tick(0.0)
            self.assertEqual(desk.rows(hidden_games.TOOLS), [])
        self.s.steam_path = str(self.home / "steam")
        desk._seen = desk._now()
        self.desk = desk
        self.do(desk.start)
        self.assertEqual((len(desk.rows(hidden_games.TOOLS)), len(self.make().rows(hidden_games.TOOLS))), (4, 4))

    def test_a_phone_that_names_a_mod_oddly(self):
        self.do(self.desk.start)
        for item in (int(WIRE), None, [WIRE]):
            self.assertFalse(self.desk.action("mods_save", {"item": item})["ok"], item)
        self.assertEqual((self.desk.running, self.files()), (False, []))

    def test_a_look(self):
        self.assertEqual(self.desk.waking, True)
        self.assertTrue(self.do(self.desk.start))
        self.assertEqual((self.steam.asked, self.states(), self.desk.view.at), ([4], dict.fromkeys(("Wire", "PAC3", "Skin", "Hero"), "ok"), NOW))
        self.assertEqual((self.files(), self.notes, len(self.logs)), ([], [], 1))
        self.assertIn("4", self.logs[0])
        self.assertFalse(self.desk.waking)
        self.assertEqual({r.game for r in self.desk.rows(hidden_games.TOOLS)}, {"Alpha", "Beta"})
        self.assertEqual(self.desk.folder(WIRE).name, WIRE)
        again = self.make()
        again.tick(0.0)
        self.assertEqual((again.view.at, len(again.rows(hidden_games.TOOLS))), (NOW, 4))
        self.assertEqual(self.make("another pc").rows(hidden_games.TOOLS), [])

    def test_a_hundred_per_question(self):
        self.steam.have[10] = {str(i): 100 for i in range(1, 251)}
        self.steam.says.update({str(i): said(f"m{i}", 100) for i in range(1, 251)})
        self.steam.write()
        self.do(self.desk.start)
        self.assertEqual(self.steam.asked, [100, 100, 52])

    def test_by_itself(self):
        self.desk.tick(0.0)
        self.assertIsNone(self.desk._thread)
        self.tick()
        self.assertEqual((len(self.steam.asked), self.files()), (1, []))
        self.tick(11)
        self.assertEqual(len(self.steam.asked), 1)
        self.tick(1)
        self.assertEqual(len(self.steam.asked), 2)
        self.s.mods_copy = True                             # switched on: now, not in twelve hours
        self.desk.options_changed()
        self.tick()
        self.assertEqual((len(self.files()), self.notes), (4, []))
        asked = len(self.steam.asked)
        self.tick()
        self.assertEqual(len(self.steam.asked), asked)      # everything is through
        self.s.mods_on = False
        self.desk.options_changed()
        self.tick(500)
        self.assertEqual(len(self.steam.asked), asked)

    def test_messages(self):
        self.s.mods_tell = "both"
        self.do(self.desk.start)
        self.steam.says[WIRE] = said("Wire", 200)
        self.steam.says[SKIN] = GONE
        self.now += DAY
        self.do(self.desk.start)
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertIn("Wire", self.notes[0][2])
        self.assertNotIn("Wire", self.notes[1][3])                       # the locked screen
        self.assertEqual(self.states()["Wire"], "waits")
        self.notes.clear()
        self.tick()                                          # the clock of the ticks starts
        self.tick(6)                                         # its second look comes by itself, before the twelve hours
        self.assertIn("Skin", self.notes[0][2])
        self.assertEqual(self.states()["Skin"], "gone")
        self.notes.clear()
        self.s.mods_tell = "gone"
        self.steam.says[WIRE] = said("Wire", 300)
        self.now += DAY
        self.do(self.desk.start)
        self.assertEqual(self.notes, [])

    def test_no_message_names_a_hidden_game(self):
        self.s.mods_tell, self.s.hidden_games = "both", [10]
        self.do(self.desk.start)
        self.steam.says[WIRE] = said("Wire", 200)
        self.now += DAY
        self.do(self.desk.start)
        self.assertEqual(self.notes, [])
        self.assertEqual(set(self.states()), {"Skin", "Hero"})
        self.assertNotIn("Wire", "".join(self.logs))
        self.do(self.desk.copy)
        self.assertEqual({f.split("/")[0] for f in self.files()}, {"Beta"})
        self.s.mods_hidden = True
        self.do(self.desk.copy)
        self.assertEqual(len(self.files()), 4)

    def test_steam_takes_a_mod_away(self):
        """The whole point: gone in the Workshop, gone from the PC, still in the folder."""
        self.do(self.desk.copy)
        self.steam.says[HERO] = GONE
        del self.steam.have[20][HERO]
        self.steam.write()
        for _ in range(2):
            self.now += DAY
            self.do(self.desk.start)
        row = next(r for r in self.desk.rows(hidden_games.TOOLS) if r.item == HERO)
        self.assertEqual((row.state, row.sure, row.files, row.copy), ("gone", True, False, mw.GOOD_COPY))
        self.assertTrue((self.desk.copy_folder(HERO) / "mod.bin").is_file())
        self.assertIsNone(self.desk.folder(HERO))
        self.assertEqual(desk_.state_text(EN, row), EN("mods_state_lost"))

    def test_one_mod_needs_no_answer_of_steam(self):
        self.steam.error = OSError("down")
        self.assertTrue(self.do(self.desk.copy, [WIRE]))
        self.assertEqual((self.steam.asked, len(self.files()), self.desk.view.error, self.desk.view.last.done), ([], 1, "", ((WIRE, 10),)))

    def test_errors(self):
        for error, code in ((urllib.error.HTTPError("u", 429, "", {}, None), "limit"), (urllib.error.HTTPError("u", 500, "", {}, None), "net"), (OSError("x"), "net"), (ValueError("x"), "page")):
            self.steam.error, self.now = error, self.now + DAY
            self.do(self.desk.start)
            self.assertEqual((self.desk.view.error, self.desk.view.at), (code, 0))
            self.assertTrue(desk_.status_text(EN, self.desk))
            self.assertEqual(self.do(self.desk.start), code != "limit")
        self.steam.error = None
        with mock.patch.object(self.steam, "says", {}):
            self.do(self.desk.start)
        self.assertEqual(self.desk.view.error, "page")
        self.desk._read = mock.Mock(side_effect=RuntimeError("/home/tobi"))
        self.do(self.desk.start)
        self.assertEqual((self.desk.view.error, "tobi" in "".join(self.logs)), ("failed", False))
        self.desk._read = lambda _s: desk_.Disk(None)
        self.do(self.desk.start)
        self.assertEqual(self.desk.view.error, "nosteam")

    def test_an_error_is_not_asked_again_every_30_seconds(self):
        self.steam.error = OSError("x")
        self.desk.tick(0.0)
        self.tick()
        self.tick()
        self.tick()
        self.assertEqual(len(self.steam.asked), 1)
        self.steam.error = None
        self.tick(1)
        self.assertEqual((len(self.steam.asked), self.desk.view.error), (2, ""))

    def test_everything_gone_at_once(self):
        self.do(self.desk.start)
        self.steam.says = dict.fromkeys(self.steam.says, GONE)
        self.now += DAY
        self.do(self.desk.start)
        self.assertEqual((self.desk.view.error, set(self.states().values())), ("doubt", {"ok"}))

    def test_never_into_steams_own_folder(self):
        self.s.mods_dir = str(self.home / "steam/steamapps/workshop/x")
        self.do(self.desk.copy)
        self.assertEqual((self.desk.view.error, (self.home / "steam/steamapps/workshop/x").exists()), ("inside", False))

    def test_a_target_that_cannot_be_reached(self):
        (self.home / "file").write_text("x")
        self.s.mods_dir, self.s.mods_copy, self.s.mods_tell = str(self.home / "file/below"), True, "gone"
        self.desk.tick(0.0)
        self.tick()
        self.assertEqual(self.desk.view.error, "failed")
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertNotIn(str(self.home), "".join(self.notes[1][1:] + self.notes[2][1:]))
        self.tick(1)
        self.assertEqual(len(self.notes), 3)                 # said once

    def test_stop(self):
        real = self.steam.web

        def web(url, form):
            self.desk.stop()
            return real(url, form)
        self.desk._web = web
        self.do(self.desk.copy)
        self.assertEqual((self.files(), self.desk.view.error, self.desk.view.running), ([], "", ""))
        self.desk._web = real
        self.desk.tick(0.0)
        self.tick()
        self.assertEqual(len(self.steam.asked), 1)          # it was stopped by hand: not at once again
        self.tick(1)
        self.assertEqual(len(self.steam.asked), 2)

    def test_an_option_that_changes_on_the_way(self):
        self.s.mods_copy = True
        self.desk.tick(0.0)
        real = self.steam.web

        def web(url, form):
            self.s.mods_copy = False
            self.desk.options_changed()
            return real(url, form)
        self.desk._web = web
        self.clock += 300
        self.desk.tick(self.clock)
        self.run_jobs()
        self.assertEqual(self.states()["Wire"], "ok")
        self.s.mods_dir = str(self.home / "other")
        self.s.mods_copy = True
        self.desk._web = real
        self.desk.options_changed()
        self.tick()
        self.assertTrue((self.home / "other").is_dir())

    def test_another_steam_folder(self):
        self.do(self.desk.start)
        self.s.steam_path = str(self.home / "steam2")
        Steam(self.home / "steam2")
        self.desk.options_changed()
        self.assertEqual(self.desk.rows(hidden_games.TOOLS), [])
        self.do(self.desk.start)
        self.assertEqual(len(self.desk.rows(hidden_games.TOOLS)), 4)

    def test_waits_for_the_others(self):
        self.busy = True
        self.assertEqual((self.desk.start(), self.desk.copy(), self.desk.waking), (False, False, False))
        self.desk.wake()
        self.assertIsNone(self.desk._thread)

    def test_the_phone(self):
        self.s.mods_phone = True
        with mock.patch.object(self.desk, "post", lambda fn: fn()):
            self.assertTrue(remote_mods.answer(self.desk, {"open": "1"})["running"])
        self.desk.post = self.jobs.append
        self.run_jobs()
        self.steam.says[WIRE] = said("Wire", 200)
        self.now += DAY
        self.do(self.desk.copy, [WIRE])
        self.do(self.desk.start)
        got = remote_mods.answer(self.desk, {})
        self.assertEqual((got["mods"], got["games"], got["gone"], got["copied"], got["running"], got["total"] if "total" in got else 4), (4, 2, 0, 1, False, 4))
        self.assertEqual(got["counts"], {"all": 4, "gone": 0, "waits": 1, "fresh": 0, "since": 4, "open": 3, "left": 0})
        self.assertEqual((got["items"][0]["name"], got["items"][0]["state"], got["items"][0]["copy"], got["items"][0]["game"]), ("Wire", "waits", "good", "Alpha"))
        self.assertEqual([r["name"] for r in remote_mods.answer(self.desk, {"show": "open", "q": "beta"})["items"]], ["Hero", "Skin"])
        self.assertEqual(remote_mods.answer(self.desk, {"show": "rubbish"})["show"], "all")
        text = json.dumps(got)
        self.assertNotIn(str(self.home), text)
        self.s.hidden_games = [10]
        self.assertEqual({r["name"] for r in remote_mods.answer(self.desk, {})["items"]}, {"Hero", "Skin"})

    def test_what_a_phone_may_press(self):
        self.do(self.desk.start)
        self.assertFalse(self.desk.action("mods_format", {})["ok"])
        self.assertFalse(self.desk.action("mods_save", {"item": "../.."})["ok"])
        self.assertTrue(self.desk.action("mods_save", {"item": SKIN})["ok"])
        self.assertFalse(self.desk.action("mods_look", {})["ok"])
        self.assertTrue(self.desk.action("mods_stop", {})["ok"])
        self.run_jobs()
        self.s.hidden_games = [20]
        self.assertFalse(self.desk.action("mods_save", {"item": SKIN})["ok"])

    def test_the_server_without_a_window(self):
        from steam_idle.headless import Engine, Options
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games, e.mods._web = self.s, None, self.steam.web

        def finish():
            end = time.monotonic() + 20
            while (e.mods._thread is not None or not e.events.empty()) and time.monotonic() < end:
                time.sleep(0.002) if e.events.empty() else e.events.get()()
        self.assertTrue(e.remote_mods({"open": "1"})["running"])
        finish()
        self.assertEqual((e.remote_mods({})["mods"], e.remote_mods({})["error"]), (4, ""))
        self.assertTrue(e.remote_action("mods_save", {})["ok"])
        finish()
        self.assertEqual((len(self.files()), e.remote_mods({})["copied"]), (4, 4))
        for button in ("mods:trophy_look", "mods:mods_now"):
            self.assertIn(button, e.presses())


class CheckTest(unittest.TestCase):
    def test_the_steam_check_gets_the_new_question_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            known = {"trophy_on": True, "addon_on": True, "players_on": True, "cl_on": True}
            for data, wanted in (({"sc_probes": ["price", "players"], **known}, ["price", "players", "mods"]), ({"sc_probes": ["price"], **known}, ["price"]),
                                 ({"sc_probes": ["price", "players"], **known, "mods_on": True}, ["price", "players"])):
                path.write_text(json.dumps(data), encoding="utf-8")
                self.assertEqual(cfg.load_settings(path).sc_probes, wanted)


class TextTest(unittest.TestCase):
    def test_every_language_says_everything(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))

    def test_every_word_the_code_builds_exists(self):
        keys = [*desk_.ERRORS.values(), *(f"mods_state_{s}" for s in mw.STATES), "mods_state_lost", "mods_state_unsure", *(f"mods_show_{s}" for s in remote_mods.SHOWN if s != "open"), "mods_new_gone", "mods_new_update"]
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for key in keys:
                self.assertNotEqual(t(key), key)


if __name__ == "__main__":
    unittest.main()
