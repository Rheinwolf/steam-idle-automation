"""The archive with the pictures of the whole Steam store (v4.1.7). No network."""
import io
import json
import os
import re
import sqlite3
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, store_pictures as sp
from steam_idle.catalog import CatalogApp

JPEG = b"\xff\xd8\xff" + b"x" * 997


class FakeCatalog:
    complete = True

    def __init__(self, apps):
        self.apps = apps

    core = property(lambda self: self.apps)


class FakeSteam:
    """Store details and pictures. ``answers``: number of a picture address -> error to give (used up)."""

    def __init__(self, picture=JPEG):
        self.picture, self.version, self.none = picture, "v1", set()
        self.asked, self.loaded = [], []
        self.errors, self.asset_errors = [], []
        self.no_large = set()
        self.wait = None                 # an Event: pictures stop here
        self.hold = None                 # (number, Event): so many pictures come at once, the others wait
        self.lock = threading.Lock()

    def __call__(self, req, timeout=None):
        url = req.full_url
        host = urllib.parse.urlsplit(url).hostname
        if host == "api.steampowered.com":
            if self.errors:
                self._raise(url, self.errors.pop(0))
            query = json.loads(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["input_json"][0])
            ids = [i["appid"] for i in query["ids"]]
            self.asked.append(ids)
            return io.BytesIO(json.dumps({"response": {"store_items": [self._item(a) for a in ids if a not in self.none]}}
                                         ).encode())
        assert host == "shared.steamstatic.com", url
        if self.wait is not None:
            self.wait.wait(5)
        if self.hold is not None and len(self.loaded) >= self.hold[0]:
            self.hold[1].wait(20)
        with self.lock:
            if self.asset_errors:
                self._raise(url, self.asset_errors.pop(0))
            self.loaded.append(url)
        return io.BytesIO(self.picture)

    def _item(self, appid):
        assets = {"asset_url_format": f"steam/apps/{appid}/${{FILENAME}}?t=1", "header": f"{self.version}/header.jpg",
                  "small_capsule": f"{self.version}/small.jpg", "main_capsule": f"{self.version}/main.jpg"}
        if appid not in self.no_large:
            assets["header_2x"] = f"{self.version}/header_2x.jpg"
        return {"appid": appid, "assets": assets}

    @staticmethod
    def _raise(url, what):
        if isinstance(what, Exception):
            raise what
        code, headers = what if isinstance(what, tuple) else (what, {})
        raise urllib.error.HTTPError(url, code, "no", headers, io.BytesIO())

    def apps_loaded(self):
        return [int(re.search(r"/apps/(\d+)/", u)[1]) for u in self.loaded]


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name).resolve()
        for name in ("CACHE_DIR", "DATA_DIR"):
            patcher = mock.patch.object(cfg, name, self.dir)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.steam, self.now, self.saved = FakeSteam(), time.time(), 0
        self.s = cfg.Settings(spic_on=True, catalog_cache=True, spic_per_second=100_000, spic_min_free_gb=1)
        self.free = mock.patch.object(sp, "free_bytes", return_value=500 * sp.GB)
        self.free_mock = self.free.start()
        self.addCleanup(self.free.stop)
        fast = mock.patch.dict(sp.LIMITS, {"spic_per_second": (1, 100_000)})
        fast.start()
        self.addCleanup(fast.stop)
        self.catalog = FakeCatalog({i: CatalogApp(name=str(i), kind=0, rv_count=i, coming_soon=False)
                                    for i in range(1, 251)})
        self.library, self.wishes, self.busy, self.playing, self.logged = [], [], False, False, []
        self.needed = 0

    def make(self, **kw):
        def need():
            self.needed += 1

        def save():
            self.saved += 1

        o = sp.StorePictures(sp.Sources(
            self.s, catalog=lambda: self.catalog, library=lambda: self.library, wishes=lambda: self.wishes,
            need_catalog=need, busy=lambda: self.busy, playing=lambda: self.playing, log=self.logged.append,
            save=save), opener=self.steam, clock=lambda: self.now, first_wait=kw.get("first_wait", 0.02))
        self.addCleanup(o.close)
        return o

    def until(self, o, *states, tick=True):
        end = time.monotonic() + 20
        while time.monotonic() < end:
            if tick:
                o.tick()
            if o.status.state in states and (o._worker is None or o.status.state in (sp.RUNNING, sp.W_STEAM, sp.W_OFFLINE)):
                return o.status
            time.sleep(0.01)
        self.fail(f"still {o.status}")


class LoadingTest(Base):
    def test_everything_is_loaded_once(self):
        o = self.make()
        st = self.until(o, sp.DONE)
        self.assertEqual((st.done, st.total, st.files, st.size), (250, 250, 250, 250_000))
        self.assertEqual(o.read(17), JPEG)
        self.assertIsNone(o.read(999))
        self.assertEqual([len(a) for a in self.steam.asked], [100, 100, 50])
        o._next = 0.0
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual(len(self.steam.loaded), 250)

    def test_own_games_first_then_wishes_then_the_best_known(self):
        self.library, self.wishes = [3, 7], [5, 3]
        ids = sp.wanted(sp.options_from(self.s), self.catalog.apps, self.library, self.wishes)
        self.assertEqual(ids[:3], [3, 7, 5])
        self.assertGreaterEqual(min(ids[3:100]), 128)
        self.assertEqual(sorted(ids), list(range(1, 251)))

    def test_goes_on_after_a_restart(self):
        self.steam.wait = threading.Event()
        o = self.make()
        self.until(o, sp.RUNNING)
        self.steam.hold = (150, o._worker.halt)          # stops within the second hundred, however fast the computer is
        self.steam.wait.set()
        end = time.monotonic() + 20
        while o.status.files < 100 and time.monotonic() < end:
            time.sleep(0.005)
        o.close()
        self.steam.hold = None
        loaded = len(self.steam.loaded)
        self.assertLess(loaded, 250)
        kept = sp.Archive(o.archive.path)
        have = kept.totals()[0]
        kept.close()
        self.assertGreaterEqual(have, 100)
        again = self.make()
        self.assertEqual(self.until(again, sp.DONE).files, 250)
        self.assertLessEqual(len(self.steam.loaded), 250 + loaded - have)

    def test_pause_and_go_on(self):
        o = self.make()
        self.steam.wait = threading.Event()
        self.until(o, sp.RUNNING)
        self.s.spic_paused = True
        self.steam.wait.set()
        self.until(o, sp.PAUSED)
        self.s.spic_paused = False
        self.assertEqual(self.until(o, sp.DONE).files, 250)

    def test_off_does_nothing_at_all(self):
        self.s.spic_on = False
        o = self.make()
        o.tick()
        self.assertEqual(o.status.state, sp.OFF)
        self.assertEqual(list(self.dir.iterdir()), [])
        self.assertEqual((self.steam.asked, self.saved), ([], 0))
        self.assertIsNone(o.read(1))

    def test_apps_without_a_picture_are_not_asked_every_time(self):
        self.steam.none = {5, 6}
        o = self.make()
        st = self.until(o, sp.DONE)
        self.assertEqual((st.files, st.done), (248, 250))
        asked = len(self.steam.asked)
        o._next = 0.0
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual(len(self.steam.asked), asked)
        self.now += 15 * 86400
        o._next = 0.0
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual(self.steam.asked[asked:], [[6, 5]] if self.steam.asked[asked:] == [[6, 5]] else [[5, 6]])

    def test_only_changed_pictures_travel_again(self):
        o = self.make()
        self.until(o, sp.DONE)
        self.now += 91 * 86400
        o._next = 0.0
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual((len(self.steam.asked), len(self.steam.loaded)), (6, 250))
        self.steam.version, self.steam.picture = "v2", JPEG + b"new"
        self.now += 91 * 86400
        o._next = 0.0
        o.tick()
        self.assertEqual(self.until(o, sp.DONE).files, 250)
        self.assertEqual(len(self.steam.loaded), 500)
        self.assertEqual(o.read(9), JPEG + b"new")

    def test_bigger_size_is_loaded_smaller_one_is_not(self):
        self.catalog.apps = {i: a for i, a in self.catalog.apps.items() if i <= 20}
        self.steam.no_large = {4}
        o = self.make()
        self.until(o, sp.DONE)
        self.s.spic_size = "large"
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual(sum("header_2x" in u for u in self.steam.loaded), 19)
        self.assertEqual(sum("main.jpg" in u for u in self.steam.loaded), 1)
        loaded = len(self.steam.loaded)
        self.s.spic_size = "small"
        o.tick()
        self.until(o, sp.DONE)
        self.assertEqual(len(self.steam.loaded), loaded)


class MannersTest(Base):
    def test_waits_when_steam_says_too_much(self):
        self.steam.errors = [(429, {"Retry-After": "0"}), 429]
        o = self.make(first_wait=0.1)
        self.assertEqual(self.until(o, sp.W_STEAM).detail, "HTTP 429")
        self.assertEqual(self.until(o, sp.DONE).files, 250)

    def test_waiting_time_doubles_and_respects_steam(self):
        o = self.make()
        w = sp.Worker(o, sp.options_from(self.s))
        waits = []
        with mock.patch.object(w, "_sleep", side_effect=waits.append), \
                mock.patch.object(sp.time, "monotonic", side_effect=iter(range(0, 10 ** 9, 4000)).__next__):
            o.first_wait = 60.0
            a = w._break(sp.Refused(429), 0.0, 0)
            b = w._break(sp.Refused(429), a, 0)
            c = w._break(sp.Refused(429, 900.0), b, 0)
            d = w._break(sp.Refused(429), 1700.0, 0)
        self.assertEqual((a, b, c, d), (60.0, 120.0, 900.0, 1800.0))

    def test_offline(self):
        self.steam.errors = [OSError("no net")]
        o = self.make(first_wait=0.1)
        self.until(o, sp.W_OFFLINE)
        self.assertEqual(self.until(o, sp.DONE).files, 250)

    def test_unreadable_answer_is_not_no_picture(self):
        with self.assertRaises(sp.Offline):
            sp.places([1], "normal", sp.Web(lambda *_a, **_k: io.BytesIO(b"<html>")))

    def test_single_lost_pictures_come_at_the_end(self):
        self.steam.asset_errors = [OSError("cut"), 500]
        o = self.make()
        self.assertEqual(self.until(o, sp.DONE).files, 250)

    def test_one_forbidden_picture_does_not_stop_the_rest(self):
        self.steam.asset_errors = [403]
        self.assertEqual(self.until(self.make(), sp.DONE).files, 249)

    def test_pictures_per_second(self):
        self.catalog.apps = {i: a for i, a in self.catalog.apps.items() if i <= 20}
        self.s.spic_per_second = 40
        began = time.monotonic()
        self.until(self.make(), sp.DONE)
        self.assertGreater(time.monotonic() - began, 0.45)

    def test_only_one_app_at_a_time(self):
        other = sp.Archive(self.dir / sp.FILE_NAME, lambda: self.now)
        self.assertTrue(other.lease("other"))
        o = self.make()
        self.until(o, sp.W_OTHER)
        self.assertEqual(self.steam.asked, [])
        self.now += 121                      # the other one has crashed
        o._next = 0.0
        self.assertEqual(self.until(o, sp.DONE).files, 250)
        self.assertTrue(other.lease("other"))         # given back
        other.close()


class LimitsTest(Base):
    def test_cap(self):
        self.s.spic_cap_gb = 1
        with mock.patch.object(sp, "GB", 100_000):
            o = self.make()
            st = self.until(o, sp.W_CAP)
        self.assertEqual(st.files, 100)

    def test_room_on_the_drive_is_kept(self):
        self.free_mock.return_value = sp.GB // 2
        o = self.make()
        self.until(o, sp.W_DISK)
        self.assertEqual(self.steam.loaded, [])

    def test_when(self):
        o = self.make()
        opts = sp.options_from(self.s)
        self.busy = True
        self.assertEqual(o._gate({**opts, "spic_when": "always"}), "")
        self.assertEqual(o._gate({**opts, "spic_when": "idle"}), sp.W_BUSY)
        self.playing = True
        o._next_play = 0.0
        self.assertEqual(o._gate(opts), sp.W_PLAYING)
        self.assertEqual(o._gate({**opts, "spic_pause_playing": False}), "")
        self.assertEqual([h for h in range(24) if sp.in_hours(22, 7, h)], [0, 1, 2, 3, 4, 5, 6, 22, 23])
        self.assertEqual([h for h in range(24) if sp.in_hours(1, 3, h)], [1, 2])
        self.assertTrue(sp.in_hours(5, 5, 12))

    def test_needs_the_catalog_only_for_the_store(self):
        self.catalog = None
        o = self.make()
        self.until(o, sp.W_CATALOG)
        self.assertGreater(self.needed, 0)
        self.s.catalog_cache = False
        self.until(o, sp.W_CATALOG_OFF)
        self.s.spic_scope, self.library = "library", [10, 20]
        self.assertEqual(self.until(o, sp.DONE).files, 2)
        self.s.spic_scope, self.wishes = "wishlist", [30]
        o.tick()
        self.assertEqual(self.until(o, sp.DONE).files, 3)

    def test_choice_of_kinds(self):
        apps = {1: CatalogApp(kind=0, rv_count=5), 2: CatalogApp(kind=4), 3: CatalogApp(kind=1), 4: CatalogApp(kind=6),
                5: CatalogApp(kind=11), 6: CatalogApp(kind=-1), 7: CatalogApp(kind=None),
                8: CatalogApp(kind=0, coming_soon=True), 9: CatalogApp(kind=0, rv_count=500)}

        def ids(**kw):
            return sorted(sp.wanted({**sp.DEFAULTS, **kw}, apps, (), ()))

        self.assertEqual(ids(), [1, 2, 3, 4, 5, 8, 9])
        self.assertEqual(ids(spic_dlc=False, spic_other=False, spic_soon=False), [1, 3, 4, 9])
        self.assertEqual(ids(spic_min_reviews=100, spic_demos=False, spic_software=False), [2, 5, 9])


class FakeLines:
    """Stands in for ``http.client.HTTPSConnection``: hosts and what they answer."""

    def __init__(self, answers):
        self.answers, self.opened, self.asked = answers, [], []

    def __call__(self, host, timeout=None):
        self.opened.append(host)
        fake = self

        class Line:
            def request(self, _method, path, headers=None):
                fake.asked.append(host + path)
                self.path = path

            def getresponse(self):
                status, head, body = fake.answers[host](self.path)
                return mock.Mock(status=status, headers=head, will_close=False, read=lambda _n: body)

            def close(self):
                pass

        return Line()


class LineTest(unittest.TestCase):
    """The way of a real PC without a proxy: open lines instead of urllib."""
    OLD = "shared.steamstatic.com"
    URL = f"https://{OLD}/store_item_assets/steam/apps/1/header.jpg?t=1"

    def web(self, answers):
        with mock.patch.object(sp.urllib.request, "getproxies", return_value={}):
            web = sp.Web()
        self.assertTrue(web._keep)
        self.lines = FakeLines(answers)
        patcher = mock.patch.object(sp.http.client, "HTTPSConnection", self.lines)
        patcher.start()
        self.addCleanup(patcher.stop)
        return web

    @staticmethod
    def moved(to):
        return lambda path: (301, {"Location": to + path}, b"<html>")

    def test_moved_server(self):
        web = self.web({self.OLD: self.moved("https://new.steamstatic.com"),
                        "new.steamstatic.com": lambda _p: (200, {}, JPEG)})
        for _ in range(3):
            self.assertEqual(web.get(self.URL), JPEG)
        self.assertEqual(self.lines.opened, [self.OLD, "new.steamstatic.com"])      # asks at the old door only once
        self.assertTrue(self.lines.asked[-1].endswith("/steam/apps/1/header.jpg?t=1"))

    def test_new_house_gone_again(self):
        def gone(_path):
            raise OSError("x")
        answers = {self.OLD: self.moved("https://new.steamstatic.com"), "new.steamstatic.com": lambda _p: (200, {}, JPEG)}
        web = self.web(answers)
        self.assertEqual(web.get(self.URL), JPEG)
        answers.update({self.OLD: lambda _p: (200, {}, JPEG), "new.steamstatic.com": gone})
        with self.assertRaises(sp.Offline):
            web.get(self.URL)
        self.assertEqual(web.get(self.URL), JPEG)

    def test_moved_to_strangers_or_in_circles(self):
        for to in ("https://evil.example", "http://new.steamstatic.com", f"https://{self.OLD}", ""):
            with self.subTest(to), self.assertRaisesRegex(sp.Offline, "HTTP 301"):
                self.web({self.OLD: self.moved(to)}).get(self.URL)

    def test_other_answers(self):
        self.assertIsNone(self.web({self.OLD: lambda _p: (404, {}, b"")}).get(self.URL))
        with self.assertRaises(sp.Refused):
            self.web({self.OLD: lambda _p: (429, {}, b"")}).get(self.URL)

    def test_the_reason_inside(self):
        def fail(*_a, **_k):
            raise sp.urllib.error.URLError(TimeoutError("x"))
        with self.assertRaisesRegex(sp.Offline, "TimeoutError"):
            sp.Web(fail).get("https://api.steampowered.com/x")


class FileTest(Base):
    def test_estimate_measures_real_pictures(self):
        o = self.make()
        e = o.estimate()
        self.assertEqual((e.count, e.average, e.sample, e.size, e.error), (250, 1000, 40, 250_000, ""))
        self.assertGreater(e.seconds, 0)
        self.assertFalse(o.archive.path.exists())
        self.until(o, sp.DONE)
        self.assertEqual((o.estimate().count, o.estimate().have), (0, 250))

    def test_estimate_without_catalog_or_net(self):
        o = self.make()
        self.steam.errors = [OSError("x")]
        e = o.estimate()
        self.assertEqual((e.error, e.detail), (sp.W_OFFLINE, "OSError"))
        self.assertTrue(any("OSError" in line for line in self.logged))
        self.catalog = None
        self.assertEqual(o.estimate().error, sp.W_CATALOG)

    def test_estimate_survives_a_lost_picture(self):
        o = self.make()
        self.steam.asset_errors = [500, 404]
        e = o.estimate()
        self.assertEqual((e.error, e.sample, e.average), ("", 38, 1000))
        self.steam.asset_errors = [500] * 40
        e = o.estimate()
        self.assertEqual((e.error, e.detail), (sp.W_OFFLINE, "HTTP 500"))

    def test_delete(self):
        o = self.make()
        self.until(o, sp.DONE)
        self.assertIsNotNone(o.read(1))
        o.delete()
        self.assertEqual([p.name for p in self.dir.iterdir()], [])
        self.assertIsNone(o.read(1))
        self.assertEqual(o.status.files, 0)

    def test_delete_while_the_other_app_has_it_open(self):
        o = self.make()
        self.until(o, sp.DONE)
        before = o.archive.file_size()
        with mock.patch.object(Path, "unlink", side_effect=PermissionError("in use")):
            o.archive.delete()
        self.assertLess(o.archive.file_size(), before / 2)
        self.assertEqual(o.archive.totals(), (0, 0))

    def test_the_file_follows_the_folder(self):
        o = self.make()
        self.until(o, sp.DONE)
        self.assertEqual(self.s.spic_place, str(self.dir))
        target = self.dir / "elsewhere"
        self.s.spic_folder = str(target)
        end = time.monotonic() + 10
        while o.archive.path.parent != target and time.monotonic() < end:
            o.tick()
            time.sleep(0.01)
        self.until(o, sp.DONE)
        self.assertEqual(o.read(4), JPEG)
        self.assertEqual(len(self.steam.loaded), 250)
        self.assertFalse((self.dir / sp.FILE_NAME).exists())
        o.close()
        self.s.spic_folder = ""              # changed while the app was off: found by the note
        again = self.make()
        end = time.monotonic() + 10
        while again.archive.path.parent != self.dir and time.monotonic() < end:
            again.tick()
            time.sleep(0.01)
        self.assertTrue((self.dir / sp.FILE_NAME).is_file())

    def test_move_to_another_drive(self):
        old, new = self.dir / "a.db", self.dir / "n" / "a.db"
        old.write_bytes(b"1234")
        real = sp.os.replace

        def replace(a, b):
            if Path(b).parent != Path(a).parent:
                raise OSError(18, "other drive")
            real(a, b)

        with mock.patch.object(sp.os, "replace", replace):
            self.free_mock.return_value = 10
            self.assertEqual(sp.move_file(old, new), "not enough space")
            self.assertTrue(old.is_file())
            self.free_mock.return_value = 50 * sp.GB
            self.assertEqual(sp.move_file(old, new), "")
        self.assertEqual((new.read_bytes(), old.exists()), (b"1234", False))

    def test_a_damaged_file_does_no_harm(self):
        (self.dir / sp.FILE_NAME).write_bytes(b"no database" * 500)
        o = self.make()
        self.assertIsNone(o.read(1))
        self.until(o, sp.W_ERROR)
        self.assertTrue(self.logged)


class OneStockTest(Base):
    """v4.5.7: the lists and the archive share one stock; the single files of before move in."""

    def setUp(self):
        super().setUp()
        self.old = self.dir / "cover_cache"

    def fill(self, *appids, notes=None):
        self.old.mkdir(exist_ok=True)
        for appid in appids:
            (self.old / f"{appid}.jpg").write_bytes(JPEG + str(appid).encode())
        if notes is not None:
            (self.old / "pictures.json").write_text(json.dumps(notes), encoding="utf-8")

    def taken(self, o):
        end = time.monotonic() + 20
        while time.monotonic() < end:
            o.tick()
            if o._taken and o._taking is None:
                return
            time.sleep(0.01)
        self.fail(f"not taken over: {self.logged}")

    def test_what_a_list_has_fetched_is_not_loaded_again(self):
        o = self.make()
        o.lists().save(7, JPEG)
        o.lists().save(8, JPEG, "Ada")
        self.until(o, sp.DONE)
        loaded = self.steam.apps_loaded()
        self.assertNotIn(7, loaded)
        self.assertNotIn(8, loaded)
        self.assertEqual(len(loaded), 248)
        self.assertEqual(o.lists().note(8)["by"], "Ada")

    def test_single_files_move_in_and_are_not_loaded_again(self):
        self.s.spic_on = False
        self.fill(*range(1, 121), notes={"3": {"src": "sgdb", "by": "Ada"}, "900": {"src": "none", "t": 5, "at": "s"},
                                         "4": {"src": "steam"}, "x": 1})
        (self.old / "5.jpg").write_bytes(b"torn")
        (self.old / "6.jpg.0a1b.tmp").write_bytes(b"half")
        o = self.make()
        self.taken(o)
        self.assertFalse(self.old.exists())
        self.assertEqual(o.archive.totals()[0], 119)
        self.assertEqual(o.read(120), JPEG + b"120")
        self.assertIsNone(o.read(5))
        store = o.lists()
        self.assertEqual((store.note(3), store.note(900), store.note(4)),
                         ({"src": "sgdb", "by": "Ada"}, {"src": "none", "t": 5, "at": "s"}, {}))
        self.assertEqual(self.steam.loaded, [])
        self.s.spic_on = True
        self.until(o, sp.DONE)
        self.assertEqual(len(self.steam.loaded), 250 - 119)

    def test_foreign_files_stay_and_so_does_what_is_in_the_database(self):
        self.s.spic_on = False
        self.fill(1, 2)
        (self.old / "holiday.jpg").write_bytes(JPEG)
        o = self.make()
        o.lists().save(1, JPEG + b"newer")
        self.taken(o)
        self.assertEqual([f.name for f in self.old.iterdir()], ["holiday.jpg"])
        self.assertEqual((o.read(1), o.read(2)), (JPEG + b"newer", JPEG + b"2"))

    def test_nothing_is_deleted_when_the_copy_is_not_right(self):
        self.fill(1, 2)
        archive = sp.Archive(self.dir / sp.FILE_NAME)
        self.addCleanup(archive.close)
        with mock.patch.object(archive, "read", return_value=JPEG + b"wrong"):
            self.assertEqual(sp.take_over(archive, self.old), 0)
        self.assertEqual(len(list(self.old.glob("*.jpg"))), 2)
        with mock.patch.object(archive, "open", side_effect=sqlite3.OperationalError("database or disk is full")):
            with self.assertRaises(sqlite3.Error):
                sp.take_over(archive, self.old)
        self.assertEqual(len(list(self.old.glob("*.jpg"))), 2)

    def test_interrupted_it_goes_on_with_the_rest(self):
        self.fill(*range(1, 121))
        archive = sp.Archive(self.dir / sp.FILE_NAME)
        self.addCleanup(archive.close)
        rounds = iter([False, True])
        self.assertEqual(sp.take_over(archive, self.old, lambda: next(rounds)), sp.OLD_BATCH)
        self.assertEqual(len(list(self.old.glob("*.jpg"))), 120 - sp.OLD_BATCH)
        self.assertEqual(sp.take_over(archive, self.old), 120 - sp.OLD_BATCH)
        self.assertEqual((archive.totals()[0], self.old.exists()), (120, False))

    @unittest.skipIf(os.name == "nt", "links need special rights on Windows")
    def test_a_folder_whose_notes_lead_elsewhere_is_left_alone(self):
        self.s.spic_on = False
        self.fill(1)
        other = self.dir.parent / (self.dir.name + "-other.json")
        other.write_text("{}", encoding="utf-8")
        self.addCleanup(other.unlink)
        (self.old / sp.NOTES_FILE).unlink(missing_ok=True)
        (self.old / sp.NOTES_FILE).symlink_to(other)
        o = self.make()
        o._take_over()
        self.assertIsNone(o._taking)
        self.assertTrue((self.old / "1.jpg").exists() and other.exists())

    def test_delete_takes_the_old_files_too(self):
        self.s.spic_on = False
        self.fill(1, 2, notes={})
        o = self.make()
        o.delete()
        self.assertEqual(list(self.dir.iterdir()), [])

    def test_while_the_file_moves_nothing_new_is_made(self):
        self.s.spic_on = False
        o = self.make()
        o.hold(True)
        with self.assertRaises(OSError):
            o.lists().save(1, JPEG)
        self.assertEqual(list(self.dir.iterdir()), [])
        o.hold(False)
        o.lists().save(1, JPEG)
        self.assertTrue(o.has(1))

    def test_refresh_deletes_nothing(self):
        o = self.make()
        o.lists().save(7, JPEG)
        o.lists().write_notes({999: {"src": "none", "t": 1, "at": "s"}})
        self.until(o, sp.DONE)
        o.look_again()
        self.assertEqual((o.archive.totals()[0], o.lists().note(999)), (250, {}))
        self.until(o, sp.DONE)
        self.assertEqual(len(self.steam.loaded), 249)        # asked again, but nothing had changed
        self.assertEqual(o.overview()["rows"], 250)


class OptionsTest(unittest.TestCase):
    def test_defaults_are_those_of_the_settings(self):
        s = cfg.Settings()
        self.assertEqual({k: getattr(s, k) for k in sp.DEFAULTS}, sp.DEFAULTS)
        self.assertFalse(s.spic_on)

    def test_nonsense_is_repaired(self):
        bad = {"spic_on": "yes", "spic_size": "huge", "spic_parallel": 900, "spic_cap_gb": -4, "spic_mbit": "x",
               "spic_folder": 7, "spic_from_hour": 30}
        o = sp.options_from(bad)
        self.assertEqual((o["spic_on"], o["spic_size"], o["spic_parallel"], o["spic_cap_gb"], o["spic_mbit"],
                          o["spic_folder"], o["spic_from_hour"]), (False, "normal", 16, 0, 0, "", 23))


if __name__ == "__main__":
    unittest.main()
