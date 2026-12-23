"""Game pictures: Steam's fixed address, its store details, then SteamGridDB (v4.1.1). No network."""
import io
import json
import sqlite3
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
from pathlib import Path

from steam_idle import config as cfg, pictures as gp, secret_box, store_pictures as sp
from steam_idle.debug_log import _SENSITIVE_SETTINGS

JPEG = b"\xff\xd8\xff" + b"x" * 400
PNG = b"\x89PNG\r\n\x1a\n" + b"y" * 400
KEY = "k" * 32


class FakeNet:
    """Answers by address; ``code`` numbers are HTTP errors, exceptions are raised."""

    def __init__(self, **answers):
        self.answers, self.asked = answers, []

    def __call__(self, req, timeout=None):
        url, host = req.full_url, urllib.parse.urlsplit(req.full_url).hostname
        self.asked.append((url, dict(req.header_items())))
        kind = {"cdn.cloudflare.steamstatic.com": "fixed", "api.steampowered.com": "details",
                "shared.steamstatic.com": "asset", "www.steamgriddb.com": "sgdb"}.get(host, "file")
        answer = self.answers.get(kind, 404)
        if callable(answer):
            answer = answer(url)
        if isinstance(answer, Exception):
            raise answer
        if isinstance(answer, int):
            raise urllib.error.HTTPError(url, answer, "no", {}, io.BytesIO())
        return io.BytesIO(answer if isinstance(answer, bytes) else json.dumps(answer).encode())

    def count(self, part):
        return sum(part in url for url, _h in self.asked)


def details(appid, name="abc/header.jpg"):
    return {"response": {"store_items": [{"appid": appid, "assets": {
        "asset_url_format": f"steam/apps/{appid}/${{FILENAME}}?t=1", "header": name}}]}}


def grids(address="https://cdn2.steamgriddb.com/thumb/a.png", author="Ada"):
    return {"success": True, "data": [{"id": 1, "thumb": address, "url": address, "author": {"name": author}}]}


class PicturesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.archive = sp.Archive(self.dir / sp.FILE_NAME, clock=lambda: self.now)
        self.addCleanup(self.archive.close)
        self.store = gp.Store(lambda: self.archive, self.dir / gp.FOLDER)
        self.found, self.logged, self.now = [], [], 1_000_000.0

    def finder(self, net, key="", **options):
        f = gp.Finder(self.store, options, key, self.found.append, opener=net, log=self.logged.append,
                      clock=lambda: self.now, pause=0)
        self.addCleanup(f.close)
        return f

    def look(self, finder, *appids):
        """Ask and wait until the finder has nothing left to do."""
        finder.want(appids)
        end = time.monotonic() + 10
        idle = 0
        while idle < 3 and time.monotonic() < end:
            time.sleep(0.02)
            with finder._wake:
                waiting = bool(finder._wake._waiters) and not finder._wanted and not finder._late
            idle = idle + 1 if waiting else 0
        self.assertEqual(idle, 3, "the finder did not finish")

    def test_old_game_from_the_fixed_address(self):
        net = FakeNet(fixed=JPEG)
        self.look(self.finder(net, KEY), 10, 20)
        self.assertEqual(sorted(self.found), [10, 20])
        self.assertEqual(self.archive.read(10), JPEG)
        self.assertEqual(len(net.asked), 2)

    def test_cached_picture_needs_no_network(self):
        self.store.save(10, JPEG)
        net = FakeNet()
        self.look(self.finder(net), 10)
        self.assertEqual((self.found, net.asked), ([10], []))

    def test_new_game_from_the_store_details_in_one_question(self):
        net = FakeNet(details=details(20), asset=JPEG)
        self.look(self.finder(net), 20, 30)
        self.assertEqual(self.found, [20])
        self.assertEqual(net.count("GetItems"), 1)
        self.assertIn("https://shared.steamstatic.com/store_item_assets/steam/apps/20/abc/header.jpg?t=1",
                      [u for u, _h in net.asked])
        self.assertEqual(self.store.note(30)["src"], gp.SRC_NONE)

    def test_without_key_steamgriddb_is_never_asked(self):
        net = FakeNet(sgdb=grids(), file=PNG)
        self.look(self.finder(net), 20)
        self.assertEqual(net.count("steamgriddb"), 0)

    def test_steamgriddb_only_for_the_gap_and_with_the_author(self):
        net = FakeNet(fixed=lambda url: JPEG if "/10/" in url else 404, sgdb=grids(), file=PNG)
        self.look(self.finder(net, KEY, pic_sgdb_style="material"), 10, 20)
        self.assertEqual(sorted(self.found), [10, 20])
        self.assertEqual(net.count("grids/steam/10"), 0)
        self.assertEqual(self.store.note(20), {"src": "sgdb", "by": "Ada"})
        url, headers = next((u, h) for u, h in net.asked if "/grids/" in u)
        query = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
        self.assertEqual((query["styles"], query["nsfw"], query["humor"]), (["material"], ["false"], ["false"]))
        self.assertEqual(headers["Authorization"], "Bearer " + KEY)
        self.assertTrue(all("Authorization" not in h for u, h in net.asked if "/grids/" not in u))   # key only there
        stats = self.store.stats()
        self.assertEqual((stats.files, stats.sgdb, stats.missing), (2, 1, 0))

    def test_foreign_addresses_are_refused(self):
        for bad in ("http://cdn2.steamgriddb.com/a.png", "https://evil.example/a.png",
                    "https://steamgriddb.com.evil.example/a.png", "https://evilsteamgriddb.com/a.png"):
            net = FakeNet(sgdb=grids(bad), file=PNG)
            self.assertIsNone(gp.sgdb_choice(5, KEY, gp.options_from({}), net), bad)

    def test_nobody_has_one_is_asked_again_later(self):
        net = FakeNet(sgdb={"success": True, "data": []})
        finder = self.finder(net, KEY)
        self.look(finder, 20)
        first = len(net.asked)
        self.look(finder, 20)
        self.assertEqual(len(net.asked), first)
        self.now += 15 * 86400
        self.look(finder, 20)
        self.assertEqual(len(net.asked), 2 * first)
        self.assertTrue(finder.worth_asking(21))
        finder.retry()
        self.assertTrue(finder.worth_asking(20))

    def test_a_new_key_opens_old_misses(self):
        finder = self.finder(FakeNet())
        self.look(finder, 20)
        self.assertFalse(finder.worth_asking(20))
        finder.configure({}, KEY)
        self.assertTrue(finder.worth_asking(20))

    def test_offline_is_not_remembered_as_missing(self):
        net = FakeNet(fixed=urllib.error.URLError("offline"))
        finder = self.finder(net, KEY)
        self.look(finder, 20)
        self.look(finder, 20)
        self.assertEqual((len(net.asked), self.store.note(20)), (1, {}))
        self.now += gp.OFFLINE_PAUSE + 1
        self.assertTrue(finder.worth_asking(20))

    def test_wrong_key_stops_the_questions_and_stays_out_of_the_log(self):
        net = FakeNet(sgdb=401)
        finder = self.finder(net, KEY)
        self.look(finder, 20, 21, 22)
        self.assertEqual((finder.error, net.count("steamgriddb")), (gp.ERR_KEY, 1))
        self.assertNotIn(KEY, " ".join(self.logged))
        finder.configure({}, "n" * 32)
        self.assertEqual(finder.error, "")

    def test_limit_makes_a_pause(self):
        net = FakeNet(sgdb=429)
        finder = self.finder(net, KEY)
        self.look(finder, 20, 21, 22)
        self.assertEqual((net.count("steamgriddb"), finder.error), (1, ""))
        self.assertEqual(self.store.note(21), {})

    def test_only_pictures_are_saved(self):
        self.look(self.finder(FakeNet(fixed=b"<html>" + b"z" * 500)), 20)
        self.assertFalse(self.store.has(20))
        self.assertFalse(gp.is_picture(JPEG[:3] + b"x" * (gp.MAX_BYTES + 1)))

    def test_a_new_picture_ends_the_old_note(self):
        self.store.save(10, PNG, "Ada")
        self.assertEqual(self.store.note(10), {"src": "sgdb", "by": "Ada"})
        self.store.save(10, JPEG)
        self.assertEqual((self.store.note(10), self.archive.read(10)), ({}, JPEG))

    def test_single_files_of_before_count_until_they_are_taken_over(self):
        old = self.dir / gp.FOLDER
        old.mkdir()
        (old / "10.jpg").write_bytes(JPEG)
        self.assertTrue(self.store.has(10))
        self.assertFalse(self.store.has(11))
        self.store.damaged.add(10)                   # there, but not readable: fetched again ...
        self.assertFalse(self.store.has(10))
        self.store.save(10, JPEG)                    # ... and then fine
        self.assertTrue(self.store.has(10))

    def test_moving_database_is_left_alone(self):
        self.archive.away = True
        with self.assertRaises(OSError):
            self.store.save(10, JPEG)
        self.assertFalse(self.store.has(10))
        self.assertEqual(list(self.dir.iterdir()), [])

    def test_a_file_from_before_v457_has_no_notes(self):
        con = sqlite3.connect(self.dir / sp.FILE_NAME)
        con.executescript("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID;"
                          "CREATE TABLE pics(appid INTEGER PRIMARY KEY, state INTEGER NOT NULL, size INTEGER NOT NULL, "
                          "ver TEXT NOT NULL, at INTEGER NOT NULL, q INTEGER NOT NULL);"
                          "CREATE TABLE data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL);")
        con.execute("INSERT INTO data VALUES(10,?)", (JPEG,))
        con.commit()
        con.close()
        self.assertEqual((self.store.note(10), self.store.has(10)), ({}, True))

    def test_notes_of_the_other_app_stay(self):
        self.store.note(1)
        other = sp.Archive(self.dir / sp.FILE_NAME)
        self.addCleanup(other.close)
        other.write_notes({5: {"src": "none", "t": 1, "at": "s"}})
        self.store.write_notes({6: {"src": "none", "t": 1, "at": "s"}})
        self.assertEqual([self.store.note(a).get("src") for a in (5, 6, 7)], ["none", "none", None])
        self.assertEqual(self.store.forget_missing(), 2)

    def test_options(self):
        s = cfg.Settings()
        self.assertEqual({k: getattr(s, k) for k in gp.DEFAULTS}, gp.DEFAULTS)
        bad = gp.options_from({"pic_sgdb_style": "x", "pic_retry_days": "9999", "pic_sgdb": "no", "pic_library": False})
        self.assertEqual((bad["pic_sgdb_style"], bad["pic_retry_days"], bad["pic_sgdb"], bad["pic_library"]),
                         ("any", 365, True, False))
        self.assertIn("sgdb_key", secret_box.SECRET_KEYS)
        self.assertIn("sgdb_key", _SENSITIVE_SETTINGS)

    def test_the_flutter_app_has_the_same_texts_and_notes(self):
        from steam_idle.i18n_pictures import TEXTS
        dart = (Path(__file__).resolve().parents[1] / "flutter_preview/lib/core/picture_texts.dart").read_text(encoding="utf-8")
        for key in ("pic_hint", "pic_sgdb", "sgdb_key_hint", "pic_err_key", *("pic_style_" + s for s in gp.STYLES)):
            self.assertIn(f"'{key}': '{TEXTS['de'][key]}'", dart)
        finder = self.finder(FakeNet(), KEY)         # flutter_preview/test/picture_finder_test.dart: the same text
        self.look(finder, 20)
        self.assertEqual(self.store.note(20), {"src": "none", "t": 1_000_000, "at": "sg:any:00"})

    def test_pictures_move_with_the_cache_folder(self):
        src, dst = self.dir / "a", self.dir / "b"
        for folder, files in ((src, {"10.jpg": JPEG, "11.jpg": JPEG, "pictures.json": b"{}"}), (dst, {"10.jpg": PNG})):
            (folder / gp.FOLDER).mkdir(parents=True)
            for name, data in files.items():
                (folder / gp.FOLDER / name).write_bytes(data)
        cfg._move_pictures(src / gp.FOLDER, dst / gp.FOLDER)
        self.assertEqual((dst / gp.FOLDER / "10.jpg").read_bytes(), PNG)    # never overwritten
        self.assertEqual({f.name for f in (dst / gp.FOLDER).iterdir()}, {"10.jpg", "11.jpg", "pictures.json"})


if __name__ == "__main__":
    unittest.main()
