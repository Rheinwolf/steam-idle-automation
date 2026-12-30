"""Games from other shops (v3.5.6): reading the launchers' files, comparing the names, the look in the background and the phone.

The files are made up here, in the form the launchers write them.
"""
import base64
import json
import re
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, folder_merge, folder_move, headless, kept, other_shops as osh, remote_shops, shops_desk as sd
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import KIND_APP, KIND_FAMILY, Game
from steam_idle.wishlist import WishItem

TEXTS = area("shops").TEXTS

ME, SHE = "76561197960265735", "76561197960265736"
NOW = 1_700_000_000.0
HOUR = 3600.0


def options(**kw):
    return osh.options_from(kw)


def item(folder, app, name, **kw):
    path = folder / "Manifests" / f"{app}.item"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"AppName": app, "DisplayName": name, "MainGameAppName": app, "AppCategories": ["public", "games", "applications"], "InstallLocation": "D:\\secret", **kw}), encoding="utf-8")


def catalogue(folder, *rows):
    path = folder / "Catalog/catcache.bin"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(base64.b64encode(json.dumps([{"id": str(i), "title": title, "categories": [{"path": p} for p in kinds], "releaseInfo": [{"appId": app}], **more}
                                                  for i, (app, title, kinds, more) in enumerate(rows)]).encode()))


def galaxy(path, games, *, wal=False, hidden=(), extras=(), installed=(), times=()):
    """``games``: key -> title or (title, the title somebody typed in)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    if wal:
        con.execute("PRAGMA journal_mode=WAL")
    con.executescript("""CREATE TABLE LibraryReleases(id INTEGER, userId INTEGER, releaseKey TEXT); CREATE TABLE GamePieceTypes(id INTEGER, type TEXT);
        CREATE TABLE GamePieces(releaseKey TEXT, gamePieceTypeId INTEGER, userId INTEGER, value TEXT); CREATE TABLE InstalledBaseProducts(productId INTEGER);
        CREATE TABLE UserReleaseProperties(releaseKey TEXT, userId INTEGER, isHidden INTEGER); CREATE TABLE GameTimes(userId INTEGER, releaseKey TEXT, minutesInGame INTEGER);
        INSERT INTO GamePieceTypes VALUES (3, 'originalTitle'), (7, 'title'), (9, 'dlcs'), (11, 'summary');""")
    for key, title in games.items():
        first, typed = title if isinstance(title, tuple) else (title, title)
        con.execute("INSERT INTO LibraryReleases VALUES (1, 1, ?)", (key,))
        con.executemany("INSERT INTO GamePieces VALUES (?, ?, 1, ?)", [(key, 3, json.dumps({"title": first})), (key, 7, json.dumps({"title": typed})), (key, 11, "{}")])
    con.execute("INSERT INTO GamePieces VALUES ('gog_1', 9, 1, ?)", (json.dumps({"dlcs": list(extras)}),))
    con.executemany("INSERT INTO UserReleaseProperties VALUES (?, 1, 1)", [(k,) for k in hidden])
    con.executemany("INSERT INTO InstalledBaseProducts VALUES (?)", [(k,) for k in installed])
    con.executemany("INSERT INTO GameTimes VALUES (1, ?, ?)", times)
    con.commit()
    return con


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)


class Reading(Folder):
    def names(self, found):
        return sorted((g.shop, g.name, g.here, g.minutes) for g in found)

    def test_options_and_settings_agree(self):
        self.assertEqual(osh.options_from({}), osh.options_from(cfg.Settings()))
        o = options(shops_hours="x", shops_tell="loud", shops_epic=1, shops_apart="Prey, prey ,Doom  Eternal,,")
        self.assertEqual((o["shops_hours"], o["shops_tell"], o["shops_epic"], o["shops_apart"]), (24, "none", True, ["Prey", "Doom Eternal"]))
        self.assertEqual((options(shops_hours=9e9)["shops_hours"], options(shops_hours=float("nan"))["shops_hours"], options(shops_apart=[5, "A, B"])["shops_apart"]), (336, 24, ["A B"]))

    def test_the_places(self):
        win = osh.places("win32", {"PROGRAMDATA": "/pd", "APPDATA": "/ad", "LOCALAPPDATA": "/la"}, Path("/h"))
        self.assertEqual([str(p.as_posix()) for p in (*win.epic, *win.galaxy, *win.heroic, *win.amazon)],
                         ["/pd/Epic/EpicGamesLauncher/Data", "/pd/GOG.com/Galaxy/storage/galaxy-2.0.db", "/ad/heroic", "/la/Amazon Games/Data/Games/Sql"])
        self.assertEqual((len(osh.places("darwin", {}, Path("/h")).heroic), osh.places("darwin", {}, Path("/h")).amazon), (1, ()))
        linux = osh.places("linux", {}, Path("/h"))
        self.assertEqual((len(linux.heroic), linux.epic), (2, ()))              # the usual folder and the one of Flatpak

    def test_epic(self):
        self.assertIsNone(osh.read_epic(self.root / "none"))
        item(self.root, "Turaco", "Nuclear Throne")
        item(self.root, "Half", "Half Done", bIsIncompleteInstall=True)
        item(self.root, "UE_5", "Unreal Engine", AppCategories=["public", "engines"])
        item(self.root, "Extra", "Throne Extra", MainGameAppName="Turaco")
        (self.root / "Manifests/broken.item").write_text("{", encoding="utf-8")
        with self.assertRaises(osh.Unreadable) as caught:           # there is one more, and nobody knows its name
            osh.read_epic(self.root)
        self.assertEqual(self.names(caught.exception.found), [("epic", "Half Done", False, 0), ("epic", "Nuclear Throne", True, 0)])
        catalogue(self.root, ("Turaco", "Nuclear Throne", ["games"], {}), ("Calluna", "Control", ["public", "games", "applications"], {}),
                  ("C2", "Control Foundation", ["addons", "games"], {}), ("C3", "Skin", ["games"], {"mainGameItem": {"id": "1"}}), ("A", "Rocks", ["assets"], {}))
        self.assertEqual([n for _s, n, _h, _m in self.names(osh.read_epic(self.root))], ["Control", "Half Done", "Nuclear Throne"])
        (self.root / "Catalog/catcache.bin").write_bytes(b"!!not json")
        self.assertRaises(osh.Unreadable, osh.read_epic, self.root)

    def test_galaxy(self):
        path = self.root / "galaxy-2.0.db"
        self.assertIsNone(osh.read_galaxy(path))
        con = galaxy(path, {"gog_1": "Gwent", "gog_2": "Add-on", "gog_3": "Hidden", "epic_Calluna": ("Control", "my favourite"), "steam_620": "Portal 2", "xboxone_7": "Halo", "generic_5": "Typed"},
                     wal=True, hidden=["gog_3"], extras=["gog_2"], installed=[1], times=[("gog_1", 90), ("gog_1", 30)])
        self.addCleanup(con.close)              # Galaxy is running: what it wrote is only in its log yet
        before = {p.name: (p.stat().st_size, p.stat().st_mtime_ns) for p in self.root.iterdir()}
        self.assertEqual(self.names(osh.read_galaxy(path)), [("epic", "Control", False, 0), ("gog", "Gwent", True, 90), ("xbox", "Halo", False, 0)])
        self.assertEqual(self.names(osh.read_galaxy(path, False)), [("gog", "Gwent", True, 90)])
        self.assertEqual({p.name: (p.stat().st_size, p.stat().st_mtime_ns) for p in self.root.iterdir()}, before)

    def test_a_damaged_or_strange_database(self):
        path = self.root / "galaxy-2.0.db"
        path.write_bytes(b"no database" * 200)
        self.assertRaises(osh.Unreadable, osh.read_galaxy, path)
        path.unlink()
        sqlite3.connect(path).close()
        self.assertRaises(osh.Unreadable, osh.read_galaxy, path)        # without its tables
        self.assertEqual([p.name for p in Path(tempfile.gettempdir()).glob("sia-shops-*")], [])

    def heroic(self):
        cache = self.root / "store_cache"
        cache.mkdir()
        (cache / "legendary_library.json").write_text(json.dumps({"library": [{"app_name": "Calluna", "title": "Control", "is_installed": True, "install": {"install_path": "/x"}},
                                                                              {"app_name": "X", "title": "Pack", "install": {"is_dlc": True}}, "odd", {"app_name": "Y"}]}), encoding="utf-8")
        (cache / "gog_library.json").write_text(json.dumps({"games": [{"app_name": "5", "title": "Gwent"}, {"app_name": "gog-redist", "title": "Redist"}]}), encoding="utf-8")
        (self.root / "gog_store").mkdir()
        (self.root / "gog_store/installed.json").write_text(json.dumps({"installed": [{"appName": "5"}]}), encoding="utf-8")
        (self.root / "store").mkdir()
        (self.root / "store/timestamp.json").write_text(json.dumps({"Calluna": {"totalPlayed": 61}, "5": 3}), encoding="utf-8")

    def test_heroic(self):
        self.assertIsNone(osh.read_heroic(self.root / "none"))
        self.assertEqual(osh.read_heroic(self.root), [])
        self.heroic()
        self.assertEqual(self.names(osh.read_heroic(self.root)), [("epic", "Control", True, 61), ("gog", "Gwent", True, 0)])
        (self.root / "store_cache/gog_library.json").unlink()
        (self.root / "gog_store/library.json").write_text(json.dumps({"games": [{"app_name": "6", "title": "Old Way"}]}), encoding="utf-8")
        self.assertEqual([g.name for g in osh.read_heroic(self.root)], ["Control", "Old Way"])
        for name in ("store_cache/legendary_library.json", "gog_store/library.json"):
            (self.root / name).write_text("[", encoding="utf-8")
        self.assertRaises(osh.Unreadable, osh.read_heroic, self.root)

    def test_amazon(self):
        self.assertIsNone(osh.read_amazon(self.root))
        for file, sql in (("GameProductInfo.sqlite", "CREATE TABLE DbSet(ProductIdStr, ProductTitle); INSERT INTO DbSet VALUES ('a', 'Fallout'), ('b', 'Tomb Raider'), ('c', NULL)"),
                          ("GameInstallInfo.sqlite", "CREATE TABLE DbSet(Id, ProductTitle, Installed); INSERT INTO DbSet VALUES ('a', 'Fallout', 1)")):
            con = sqlite3.connect(self.root / file)
            con.executescript(sql)
            con.close()
        self.assertEqual(self.names(osh.read_amazon(self.root)), [("amazon", "Fallout", True, 0), ("amazon", "Tomb Raider", False, 0)])

    def test_a_look_at_all_of_them(self):
        self.heroic()
        bad = self.root / "bad.db"
        bad.write_bytes(b"x" * 5000)
        where = osh.Places(epic=(self.root / "none",), galaxy=(bad,), heroic=(self.root / "none", self.root), amazon=(self.root,))
        got = osh.look(options(shops_amazon=False), where)
        self.assertEqual({k: (state, len(games)) for k, (state, games) in got.items()}, {"epic": ("missing", 0), "galaxy": ("broken", 0), "heroic": ("ok", 2)})
        self.assertIsNone(osh.look(options(), where, lambda: True))

    def test_what_can_be_read_of_a_broken_launcher(self):
        """v3.5.7: one bad file took the games of the good ones with it."""
        epic = self.root / "epic"
        item(epic, "a", "Alpha")
        (epic / "catcache.bin").write_bytes(b"\xff\xfe nonsense")
        (epic / "Manifests" / "bad.item").write_text("{", encoding="utf-8")
        with self.assertRaises(osh.Unreadable) as caught:
            osh.read_epic(epic)
        self.assertEqual([g.name for g in caught.exception.found], ["Alpha"])
        self.heroic()
        bad = self.root / "second"
        for name in ("store_cache/legendary_library.json", "store/timestamp.json"):
            (bad / name).parent.mkdir(parents=True, exist_ok=True)
            (bad / name).write_text("{", encoding="utf-8")
        got = osh.look(options(), osh.Places(heroic=(bad, self.root)))
        self.assertEqual((got["heroic"][0], len(got["heroic"][1])), ("broken", 2))
        (bad / "store_cache/legendary_library.json").unlink()       # only the hours are missing now
        self.assertEqual(osh.look(options(), osh.Places(heroic=(bad, self.root)))["heroic"][0], "ok")

    def test_a_folder_nobody_may_look_into(self):
        """v3.5.7: it counted as not installed, and its games were gone."""
        with mock.patch.object(Path, "is_dir", side_effect=PermissionError), mock.patch.object(Path, "is_file", side_effect=PermissionError), mock.patch.object(Path, "exists", side_effect=PermissionError), \
                mock.patch.object(Path, "stat", side_effect=PermissionError):
            self.assertEqual(osh.look(options(), osh.Places(epic=(self.root / "epic",)))["epic"], ("broken", []))


class Comparing(unittest.TestCase):
    OWN = ((1, "Control"), (2, "Borderlands® 2"), (3, "Prey"), (4, "BioShock"))

    def rows(self, games, wished=(), **kw):
        book = osh.Book()
        book.learn({"heroic": ("ok", [osh.Found(*g) for g in games])}, NOW)
        return osh.rows_of(book, options(**kw), self.OWN, wished)

    def test_editions(self):
        for name, short in (("Control Ultimate Edition", "Control"), ("Borderlands 2: Game of the Year Edition", "Borderlands 2"), ("Fallout 3 (GOTY)", "Fallout 3"), ("Death Stranding Director’s Cut", "Death Stranding"),
                            ("Tomb Raider: 20th Anniversary Edition", "Tomb Raider"), ("BioShock Remastered", "BioShock Remastered"), ("Ultimate Edition", "Ultimate Edition"), ("Second Edition Wars", "Second Edition Wars")):
            self.assertEqual(osh.bare(name), short)

    def test_matches(self):
        rows = {r.name: r for r in self.rows([("epic", "CONTROL"), ("gog", "Borderlands 2 Game of the Year Edition"), ("epic", "BioShock Remastered"), ("gog", "Gwent"), ("epic", "Hades")], [(9, "Hades"), (1, "Control")])}
        self.assertEqual({n: (r.appid, r.wish, r.sure) for n, r in rows.items()},
                         {"CONTROL": (1, 0, True), "Borderlands 2 Game of the Year Edition": (2, 0, False), "BioShock Remastered": (0, 0, True), "Gwent": (0, 0, True), "Hades": (0, 9, True)})
        strict = {r.name: (r.appid, r.wish) for r in self.rows([("gog", "Borderlands 2 GOTY"), ("epic", "Hades")], [(9, "Hades")], shops_loose=False, shops_wishes=False)}
        self.assertEqual(strict, {"Borderlands 2 GOTY": (0, 0), "Hades": (0, 0)})
        self.assertEqual([r.appid for r in self.rows([("epic", "Prey")], [(8, "Prey")], shops_apart=["prey"])], [0])

    def test_one_row_for_a_game_and_the_filters(self):
        rows = self.rows([("epic", "Control", False, 5), ("gog", "Control", True, 90), ("epic", "Control"), ("gog", "Zork", False, 200), ("epic", "Alpha")])
        self.assertEqual([(r.name, r.shops, r.here, r.minutes) for r in rows], [("Alpha", ("epic",), False, 0), ("Control", ("epic", "gog"), True, 90), ("Zork", ("gog",), False, 200)])
        self.assertEqual({key: [r.name for r in rows if osh.fits(r, key)] for key in osh.SHOWN},
                         {"all": ["Alpha", "Control", "Zork"], "steam": ["Control"], "wish": [], "only": ["Alpha", "Zork"], "twice": ["Control"], "here": ["Control"]})
        games = [("epic", "Beta", False, 5), ("gog", "Zork", False, 9), ("amazon", "Alpha")]
        self.assertEqual([[r.name for r in self.rows(games, shops_order=o)] for o in osh.ORDERS], [["Alpha", "Beta", "Zork"], ["Alpha", "Beta", "Zork"], ["Zork", "Beta", "Alpha"]])
        self.assertEqual([r.name for r in osh.without(rows, {1})], ["Alpha", "Zork"])

    def test_a_launcher_that_is_off_or_broken_or_gone(self):
        book = osh.Book()
        book.learn({"galaxy": ("ok", [osh.Found("gog", "Gwent"), osh.Found("epic", "Hades")]), "epic": ("ok", [osh.Found("epic", "Alpha")])}, NOW)
        self.assertEqual([r.name for r in osh.rows_of(book, options(shops_linked=False, shops_epic=False), (), ())], ["Gwent"])
        book.learn({"galaxy": ("broken", []), "epic": ("missing", [])}, NOW + 1)
        self.assertEqual([r.name for r in osh.rows_of(book, options(), (), ())], ["Gwent", "Hades"])
        book.learn({"galaxy": ("broken", [osh.Found("gog", "GWENT", True, 9), osh.Found("gog", "Omega")])}, NOW + 2)      # v3.5.7: half of it could be read
        self.assertEqual([(r.name, r.here) for r in osh.rows_of(book, options(), (), ())], [("GWENT", True), ("Hades", False), ("Omega", False)])

    def test_news(self):
        book, rows = osh.Book(), self.rows([("epic", "Control")])
        self.assertEqual(book.news(ME, rows, "both", ["double"]), [])               # the first look only takes notes
        more = self.rows([("epic", "Control"), ("epic", "Prey"), ("epic", "Hades")], [(9, "Hades")])
        self.assertEqual([r.name for r in book.news(ME, more, "both")], ["Prey"])   # the wishlist was not known before
        self.assertEqual(book.news(ME, more, "both"), [])
        rows = self.rows([("epic", "Hades"), ("gog", "Celeste"), ("gog", "BioShock")], [(9, "Hades"), (10, "Celeste")])
        copy = osh.book_from(json.loads(json.dumps(osh.book_to(book))))
        self.assertEqual([r.name for r in copy.news(ME, rows, "wish")], ["Celeste"])
        self.assertEqual(copy.news(ME, rows, "both"), [])                           # what was not to be told is no news later either

    def test_the_file(self):
        book = osh.Book()
        book.learn({"epic": ("ok", [osh.Found("epic", "Alpha", True, 5, "epic")])}, NOW)
        book.told[ME] = {"double", "double:1:alpha"}
        self.assertEqual(osh.book_from(json.loads(json.dumps(osh.book_to(book)))), book)
        for odd in (None, [], {"games": 5}, {"games": {"epic": [5, ["epic"], ["nowhere", "x", 0, 0], ["epic", 5, 0, 0]], "steam": []}, "states": {"epic": "?"}, "told": {ME: 5}, "at": "x"}):
            got = osh.book_from(odd)
            self.assertEqual((sum(map(len, got.games.values())), got.states, got.told), (0, {}, {}))
        later = osh.Book(NOW + 5, {"epic": "missing"}, {"epic": []}, {ME: {"wish"}, SHE: {"double"}})
        got = osh.book_from(folder_merge.JSON_RULES[osh.FILE](osh.book_to(later), osh.book_to(book), True))
        self.assertEqual((got.at, got.games, got.told), (NOW + 5, {"epic": []}, {ME: {"wish", "double", "double:1:alpha"}, SHE: {"double"}}))
        self.assertIn(osh.FILE.removesuffix(".json"), folder_move._DATA_JSON)


class Desk(Folder):
    def setUp(self):
        super().setUp()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.s = cfg.Settings(language="en", steam_id=ME)
        self.now, self.jobs, self.logs, self.notes, self.looks = NOW, [], [], [], 0
        self.games = [Game(1, "Control", 60), Game(3, "Prey"), Game(5, "Lent", kind=KIND_FAMILY), Game(6, "Tool", kind=KIND_APP)]
        self.found = {"epic": ("ok", [osh.Found("epic", "Control", True, 30), osh.Found("epic", "Hades"), osh.Found("epic", "Lent"), osh.Found("epic", "Tool")]), "galaxy": ("missing", [])}
        self.wishes = kept.Wishes([WishItem(9, "Hades"), WishItem(10)], NOW)
        self.desk = sd.ShopsDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                                 desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                                 places=osh.Places, look=self.look, wishes=lambda _a: self.wishes, clock=lambda: self.now)

    def look(self, _o, _places, _stopped):
        self.looks += 1
        if isinstance(self.found, Exception):
            raise self.found
        return self.found

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def again(self):
        self.desk.start()
        self.run_jobs()

    def names(self, show="all"):
        return [r.name for r in self.desk.rows("tools") if osh.fits(r, show)]

    def test_a_look(self):
        self.assertEqual(sd.status_text(Translator("en"), self.desk), "Nothing has been read yet.")
        self.again()
        self.assertEqual((self.names(), self.names("steam"), self.names("wish")), (["Control", "Hades", "Lent", "Tool"], ["Control"], ["Hades"]))
        self.assertIn("Epic Games Launcher: 4 games. GOG Galaxy: not found on this PC.", sd.status_text(Translator("en"), self.desk))
        self.assertEqual(self.logs, ["Games from other stores: 4 games from other stores, 1 of them also on Steam, 1 on your Steam wishlist."])
        self.s.shops_family = True
        self.assertEqual(self.names("steam"), ["Control", "Lent"])
        self.games = [*self.games, Game(9, "Hades")]            # bought there after all
        self.assertEqual((self.names("steam"), self.names("wish")), (["Control", "Hades", "Lent"], []))
        self.s.hidden_games = [9]
        self.assertNotIn("Hades", self.names())

    def test_by_itself(self):
        self.desk.tick(0.0)
        self.desk.tick(9999.0)
        self.assertEqual(self.looks, 0)                         # off as it comes
        self.s.shops_on, games, self.games = True, self.games, None
        self.desk.tick(19999.0)
        self.assertFalse(self.desk.running)                     # without a library there is nothing to compare with
        self.games = games
        self.desk.tick(29999.0)
        self.run_jobs()
        self.now += 23 * HOUR
        self.desk.tick(39999.0)
        self.assertEqual((self.looks, self.desk.running), (1, False))
        self.now += 2 * HOUR
        self.desk.tick(49999.0)
        self.run_jobs()
        self.assertEqual(self.looks, 2)

    def test_opening_the_page(self):
        self.assertTrue(self.desk.waking)
        self.desk.wake()
        self.run_jobs()
        self.desk.wake()
        self.assertEqual((self.looks, self.desk.waking), (1, False))
        self.now += 61
        self.desk.wake()
        self.run_jobs()
        self.assertEqual(self.looks, 2)

    def test_messages(self):
        self.s.shops_on, self.s.shops_tell = True, "both"
        self.again()
        self.assertEqual(self.notes, [])
        self.found = {"epic": ("ok", [*self.found["epic"][1], osh.Found("gog", "Prey"), osh.Found("gog", "Celeste")])}
        self.wishes = kept.Wishes([*self.wishes.items, WishItem(11, "Celeste")], NOW)
        self.s.hidden_games, self.s.hide_places = [3], ["phone"]
        self.again()
        both = "Celeste: it is on your Steam wishlist, but you already own it at GOG.\nPrey: you have it on Steam and at GOG."
        self.assertEqual(self.notes, [("pc", "Games from other stores", both), ("phone", "Games from other stores", both.splitlines()[0], "New matches with Steam: 1"),
                                      ("out", "Games from other stores", both.splitlines()[0], "New matches with Steam: 1")])
        self.assertNotIn("Prey", " ".join(self.logs))
        self.again()
        self.assertEqual(len(self.notes), 3)

    def test_no_messages_about_what_is_not_new(self):
        """v3.5.7: a launcher that is read for the first time or another way to compare told everything that had been there for years."""
        self.s.shops_on, self.s.shops_tell = True, "both"
        self.again()
        self.found = {**self.found, "galaxy": ("ok", [osh.Found("gog", "Prey"), osh.Found("gog", "Hades")])}
        self.again()
        self.s.shops_family = True                              # "Lent" counts as well now
        self.desk.options_changed()
        self.again()
        self.assertEqual(self.notes, [])
        self.games = [*self.games, Game(12, "Celeste")]
        self.found = {**self.found, "galaxy": ("ok", [*self.found["galaxy"][1], osh.Found("gog", "Celeste")])}
        self.again()
        self.assertEqual([n[2] for n in self.notes], ["Celeste: you have it on Steam and at GOG."] * 3)
        self.s.shops_on = False                                 # the options for messages are greyed out then
        self.games = [*self.games, Game(13, "Dusk")]
        self.found = {**self.found, "galaxy": ("ok", [*self.found["galaxy"][1], osh.Found("gog", "Dusk")])}
        self.again()
        self.assertEqual(len(self.notes), 3)

    def test_what_another_pc_has_told(self):
        """v3.5.7: with one folder on two PCs both of them told it, again and again."""
        self.s.shops_on, self.s.shops_tell = True, "both"
        self.again()
        other = osh.load(cfg.DATA_DIR / osh.FILE)
        self.found = {"epic": ("ok", [*self.found["epic"][1], osh.Found("epic", "Prey")])}
        other.news(ME, osh.rows_of(osh.Book(games={"epic": self.found["epic"][1]}), options(), [(3, "Prey")], ()), "both")
        osh.save(cfg.DATA_DIR / osh.FILE, other)
        self.again()
        self.assertEqual(self.notes, [])

    def test_hidden_games_stay_hidden(self):
        """v3.5.7: a hidden game showed up when it did not count as in the library, or before the library was there."""
        self.again()
        self.s.hidden_games = [5]                               # "Lent" is from the family, and that is off
        self.assertEqual(self.names(), ["Control", "Hades", "Tool"])
        self.games = None
        self.assertEqual(self.names(), [])
        self.s.hidden_games = []
        self.assertEqual(len(self.names()), 4)

    def test_no_steamid(self):
        """v3.5.7: without one every opening of the page read all the files again."""
        self.desk._owner = lambda _s: ""
        self.desk.wake()
        self.run_jobs()
        self.desk.wake()
        self.assertEqual((self.looks, self.desk.waking), (1, False))

    def test_a_new_look_ends_the_old_one(self):
        """v3.5.7: after another option the old one went on reading beside the new one, and nobody could stop it."""
        self.again()
        self.desk.start()
        old = self.desk._stop
        self.s.shops_epic = False
        self.desk.options_changed()
        self.s.shops_epic = True
        self.desk.options_changed()
        self.assertTrue(old.is_set())
        self.run_jobs()
        self.assertEqual(len(self.names()), 4)

    def test_the_state_after_the_start(self):
        """v3.5.7: the settings said that nothing had been read yet."""
        self.again()
        desk = sd.ShopsDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, log=self.logs.append, post=self.jobs.append, changed=lambda: None, places=osh.Places, look=self.look)
        desk.tick(0.0)
        self.assertEqual(desk.view.at, NOW)

    def test_troubles(self):
        self.again()
        self.found = OSError("C:\\Users\\secret")
        self.again()
        self.assertEqual((self.desk.view.failed, len(self.names())), (True, 4))
        self.assertIn("Reading failed", sd.status_text(Translator("en"), self.desk))
        self.assertNotIn("secret", " ".join(self.logs))
        self.s.shops_on = True
        self.now += 0.5 * HOUR
        self.desk._next = 0.0
        self.desk.tick(1.0)
        self.assertFalse(self.desk.running)

    def test_no_wishlist_yet(self):
        self.wishes = kept.Wishes()
        self.again()
        self.assertIn("open the wishlist once", sd.status_text(Translator("en"), self.desk))
        self.s.shops_wishes = False
        self.assertNotIn("open the wishlist", sd.status_text(Translator("en"), self.desk))

    def test_options_during_the_run(self):
        self.again()
        self.s.shops_epic = False
        self.desk.options_changed()
        self.assertEqual((self.names(), self.desk.running, self.desk.view.states), ([], False, (("galaxy", "missing", 0),)))
        self.s.shops_epic = True
        self.desk.options_changed()                             # its games are missing now
        self.assertTrue(self.desk.running)
        self.run_jobs()
        self.assertEqual((self.looks, len(self.names())), (2, 4))

    def test_another_account_and_stopping(self):
        self.again()
        self.desk.start()
        self.s.steam_id = SHE
        self.desk.options_changed()
        self.run_jobs()
        self.assertEqual((self.names("wish"), list(osh.load(cfg.DATA_DIR / osh.FILE).told)), ([], [ME]))       # the answer came too late
        self.again()
        self.assertEqual((self.names("wish"), sorted(osh.load(cfg.DATA_DIR / osh.FILE).told)), (["Hades"], [ME, SHE]))
        self.s.shops_on, self.now = True, self.now + 99 * HOUR
        self.desk.start()
        self.desk.stop()
        self.run_jobs()
        self.desk._next = 0.0
        self.desk.tick(1.0)
        self.assertFalse(self.desk.running)                     # stopped by hand: not again at once
        self.desk.blocked = lambda: True
        self.assertFalse(self.desk.start())

    def test_the_folder_moves(self):
        self.again()
        cfg.set_data_dir(self.root / "other")
        self.assertEqual((self.names(), self.desk.view.at > 0), ([], True))
        self.again()
        self.assertTrue((self.root / "other" / osh.FILE).is_file())

    def test_for_the_phone(self):
        first = remote_shops.answer(self.desk, {"open": "1"})
        self.assertTrue(first["running"])
        self.jobs.pop(0)()
        self.run_jobs()
        got = remote_shops.answer(self.desk, {"show": "nonsense"})
        self.assertEqual((got["running"], got["show"], got["counts"]), (False, "all", {"all": 4, "steam": 1, "wish": 1, "only": 3, "twice": 0, "here": 1}))
        self.assertEqual(got["launchers"], [{"name": "Epic Games Launcher", "state": "ok", "games": 4}, {"name": "GOG Galaxy", "state": "missing", "games": 0}])
        self.assertEqual(got["items"][0], {"name": "Control", "shops": ["Epic Games"], "here": True, "minutes": 30, "appid": 1, "wish": 0, "sure": True})
        self.assertEqual([r["name"] for r in remote_shops.answer(self.desk, {"show": "wish", "q": "had"})["items"]], ["Hades"])
        self.assertNotIn(ME, json.dumps(got))
        self.assertEqual([self.desk.action(a)["ok"] for a in ("shops_stop", "shops_x", "shops_look")], [True, False, True])
        self.run_jobs()


class TheServer(Folder):
    def test_the_server_without_a_window(self):
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        item(self.root / "epic", "Calluna", "Control Ultimate Edition")
        e = headless.Engine(headless.Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = cfg.Settings(language="en", steam_id=ME, hidden_games=[]), None
        e.shops._places = lambda: osh.Places(epic=(self.root / "epic",))

        def finish():
            end = time.monotonic() + 10
            while (e.shops.running or not e.events.empty()) and time.monotonic() < end:
                time.sleep(0.002) if e.events.empty() else e.events.get()()
        self.assertTrue(e.remote_shops({"open": "1"})["running"])
        finish()
        self.assertEqual([(i["name"], i["appid"]) for i in e.remote_shops({})["items"]], [("Control Ultimate Edition", 0)])
        e.games = [Game(1, "Control")]
        self.assertTrue(e.remote_action("shops_look", {})["ok"])
        finish()
        self.assertEqual([(i["appid"], i["sure"]) for i in e.remote_shops({})["items"]], [(1, False)])
        self.assertNotIn(str(self.root), json.dumps(e.remote_shops({})))
        with mock.patch.object(e.shops, "stop") as stop:
            e._stop_scans() if hasattr(e, "_stop_scans") else stop()
            stop.assert_called_once()


class Texts(unittest.TestCase):
    def test_every_language(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))


if __name__ == "__main__":
    unittest.main()
