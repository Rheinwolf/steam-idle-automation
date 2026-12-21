"""Screenshots and Workshop files without a window. Every Steam folder here is made up."""
import json
import os
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, media_library as ml, media_tools
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.savegames import STEAMID64_BASE

LONG = "13900000000000000001"
CLOSED = {"running": lambda: False}
INDEX = '''"screenshots"
{
	"220"
	{
		"0"
		{
			"type"		"1"
			"filename"		"220/screenshots/20260102030405_1.jpg"
			"thumbnail"		"220/screenshots/thumbnails/20260102030405_1.jpg"
			"width"		"1920"
			"height"		"1080"
			"creation"		"1767323045"
			"caption"		"A \\"quote\\" and a \\\\ slash"
			"publishedfileid"		"0"
			"UnknownKey"		"stays"
		}
		"1"
		{
			"type"		"1"
			"filename"		"220/screenshots/20260102030406_1.jpg"
			"creation"		"1767323046"
			"publishedfileid"		"3141592653"
		}
	}
	"shortcutnames"
	{
		"13900000000000000001"		"My Emulator"
	}
}
'''


def make_steam(root: Path) -> Path:
    remote = root / "userdata/7/760/remote"
    for game, name, size in (("220", "20260102030405_1.jpg", 100), ("220", "20260102030406_1.jpg", 300),
                             ("220", "20250101000000_1.png", 50), (LONG, "20240101000000_1.jpg", 20)):
        folder = remote / game / "screenshots"
        (folder / "thumbnails").mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(b"x" * size)
        (folder / "thumbnails" / name).write_bytes(b"t")
    (root / "userdata/7/760/screenshots.vdf").write_text(INDEX, encoding="utf-8")
    apps = root / "steamapps"
    (apps / "workshop").mkdir(parents=True)
    (apps / "appmanifest_100.acf").write_text('"AppState"\n{\n"appid" "100"\n"name" "Alpha"\n"installdir" "a"\n}\n', encoding="utf-8")
    for appid, item in ((100, 1), (100, 2), (100, 9), (555, 5)):
        folder = apps / "workshop/content" / str(appid) / str(item)
        folder.mkdir(parents=True)
        (folder / "mod.bin").write_bytes(b"m" * 10)
    rows = "".join(f'"{i}" {{ "size" "{i * 1000}" "timeupdated" "500" }}\n' for i in (1, 2, 3))
    (apps / "workshop/appworkshop_100.acf").write_text(
        f'"AppWorkshop"\n{{\n"appid" "100"\n"WorkshopItemsInstalled"\n{{\n{rows}}}\n}}\n', encoding="utf-8")
    return root


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam, self.zips = make_steam(self.root / "steam"), self.root / "zips"
        self.index = ml.index_path(self.steam, 7)

    def shots(self):
        return ml.scan_shots(self.steam, 7).shots

    def files(self):
        remote = ml.remote_path(self.steam, 7)
        return {p.relative_to(remote).as_posix(): p.read_bytes() for p in remote.rglob("*") if p.is_file()}


class FormatTest(unittest.TestCase):
    def test_round_trip_keeps_everything(self):
        pairs = ml.parse_vdf(INDEX)
        self.assertEqual(ml.parse_vdf(ml.dump_vdf(pairs)), pairs)
        self.assertEqual(ml.dump_vdf(pairs), INDEX)
        entry = ml.get(ml.get(pairs[0][1], "220"), "0")
        self.assertEqual(ml.get(entry, "Caption"), 'A "quote" and a \\ slash')

    def test_broken_text(self):
        for text in ('"a" {', '"a" }', '{ }', '"a" "b" }', '"a"', '"a" "b'):
            with self.subTest(text), self.assertRaises(ValueError):
                ml.parse_vdf(text)
        self.assertEqual(ml.parse_vdf('\ufeff// note\n"a" "b"\n'), [("a", "b")])

    def test_options(self):
        self.assertEqual(ml.options_from({}), ml.DEFAULTS)
        odd = ml.options_from({"shots_show": "x", "shots_thumb_size": 9999, "shots_add_quality": "a",
                               "shots_autoscan": 3, "shots_backup_dir": None})
        self.assertEqual((odd["shots_show"], odd["shots_thumb_size"], odd["shots_add_quality"], odd["shots_autoscan"],
                          odd["shots_backup_dir"]), ("all", 400, 90, True, ""))


class ShotTest(Base):
    def test_scan(self):
        report = ml.scan_shots(self.steam)
        by_name = {(s.game, s.path.name): s for s in report.shots}
        first = by_name["220", "20260102030405_1.jpg"]
        self.assertEqual((first.width, first.height, first.listed, first.uploaded, first.taken),
                         (1920, 1080, True, False, 1767323045.0))
        self.assertTrue(by_name["220", "20260102030406_1.jpg"].uploaded)
        self.assertFalse(by_name["220", "20250101000000_1.png"].listed)
        self.assertEqual(report.shortcuts, {LONG: "My Emulator"})
        self.assertEqual([len(ml.pick(report.shots, show)) for show in ml.SHOWS], [4, 3, 1, 2])
        self.assertEqual([s.size for s in ml.pick(report.shots, sort="largest")], [300, 100, 50, 20])
        self.assertEqual([(g.name, g.count, g.size, g.uploaded) for g in ml.by_game(report.shots, str)],
                         [("220", 3, 450, 1), (LONG, 1, 20, 0)])
        self.assertEqual(ml.scan_shots(None).shots, [])

    def test_unreadable_index_still_shows_the_pictures(self):
        self.index.write_text('"screenshots" {', encoding="utf-8")
        report = ml.scan_shots(self.steam, 7)
        self.assertEqual((len(report.shots), len(report.problems)), (4, 1))
        with self.assertRaises(ml.MediaError) as caught:
            ml.delete(report.shots, self.steam, self.zips, **CLOSED)
        self.assertEqual(caught.exception.key, "med_err_index")
        self.assertEqual(len(self.shots()), 4)

    def test_delete_and_put_back(self):
        before, old = self.files(), ml.read_index(self.index)
        gone = [s for s in self.shots() if s.game == "220" and s.path.suffix == ".jpg"]
        out = ml.delete(gone, self.steam, self.zips, **CLOSED)
        self.assertEqual((out.done, out.size, out.problems), (2, 400, []))
        self.assertEqual(len(self.files()), len(before) - 4)
        self.assertEqual(ml.get(ml.read_index(self.index)[0][1], "220"), [])
        self.assertEqual(len(list((self.zips / "index").glob("*.vdf"))), 1)
        backup, = ml.list_backups(self.zips)
        self.assertEqual((backup.files, backup.size, backup.games), (2, 400, ["220"]))
        back = ml.restore(backup.path, self.steam, self.zips, **CLOSED)
        self.assertEqual((back.done, back.skipped), (2, 0))
        self.assertEqual(self.files(), before)
        self.assertEqual(ml.read_index(self.index), old)
        again = ml.restore(backup.path, self.steam, self.zips, **CLOSED)
        self.assertEqual((again.done, again.skipped), (0, 2))
        self.assertEqual(ml.read_index(self.index), old)

    def test_numbers_close_up(self):
        first = [s for s in self.shots() if s.path.name == "20260102030405_1.jpg"]
        ml.delete(first, self.steam, self.zips, **CLOSED)
        block = ml.get(ml.read_index(self.index)[0][1], "220")
        self.assertEqual([k for k, _v in block], ["0"])

    def test_nothing_happens_while_steam_runs(self):
        before = self.files()
        for work in (lambda: ml.delete(self.shots(), self.steam, self.zips, running=lambda: True),
                     lambda: ml.restore(self.root / "x.zip", self.steam, self.zips, running=lambda: True),
                     lambda: ml.add_pictures([], self.steam, 7, "220", self.zips, None, running=lambda: True)):
            with self.assertRaises(ml.MediaError) as caught:
                work()
            self.assertEqual(caught.exception.key, "med_err_steam_runs")
        self.assertEqual(self.files(), before)

    def test_steam_starts_during_the_backup(self):
        answers = iter((False, True))
        with self.assertRaises(ml.MediaError):
            ml.delete(self.shots(), self.steam, self.zips, running=lambda: next(answers))
        self.assertEqual(len(self.shots()), 4)
        self.assertEqual(self.index.read_text(encoding="utf-8"), INDEX)

    def test_failed_backup_deletes_nothing(self):
        with mock.patch.object(zipfile.ZipFile, "testzip", lambda _z: "bad"), self.assertRaises(ml.MediaError) as caught:
            ml.delete(self.shots(), self.steam, self.zips, **CLOSED)
        self.assertEqual(caught.exception.key, "med_err_backup")
        self.assertEqual((len(self.shots()), ml.list_backups(self.zips)), (4, []))

    def test_only_screenshots_can_be_deleted(self):
        other = self.steam / "userdata/7/220/remote/save.jpg"
        other.parent.mkdir(parents=True)
        other.write_bytes(b"s")
        with self.assertRaises(ml.MediaError) as caught:
            ml.delete([ml.Shot(7, "220", other, 1, 0.0)], self.steam, self.zips, **CLOSED)
        self.assertEqual(caught.exception.key, "med_err_place")
        self.assertTrue(other.exists())

    def test_backup_with_bad_names(self):
        self.zips.mkdir()
        evil = self.zips / "screenshots-evil.zip"
        with zipfile.ZipFile(evil, "w") as z:
            z.writestr(ml.MANIFEST, json.dumps({"created": 1, "files": 1, "size": 1, "games": [], "entries": []}))
            for name in ("../x.jpg", "7/220/screenshots/../../x.jpg", "7/220/screenshots/x.exe", "a/220/screenshots/x.jpg",
                         "7/220/screenshots/c:x.jpg", "/7/220/screenshots/x.jpg"):
                z.writestr(name, "x")
        before = self.files()
        self.assertEqual(ml.restore(evil, self.steam, self.zips, **CLOSED).done, 0)
        self.assertEqual(self.files(), before)
        with self.assertRaises(ml.MediaError):
            ml.restore(self.index, self.steam, self.zips, **CLOSED)

    def test_prune(self):
        for i, shot in enumerate(self.shots()):
            ml.delete([shot], self.steam, self.zips, keep=2, now=1_700_000_000 + i * 60, **CLOSED)
        self.assertEqual([b.created for b in ml.list_backups(self.zips)], [1_700_000_180, 1_700_000_120])

    def test_add(self):
        picture = self.root / "photo.png"
        picture.write_bytes(b"p")
        os.utime(picture, (1_700_000_000, 1_700_000_000))

        def encode(source, target, small, quality, side, _pixels):
            self.assertEqual((quality, side), (80, ml.STEAM_MAX_SIDE))
            if source.name == "bad.png":
                target.write_bytes(b"half")
                raise ValueError("no picture")
            target.write_bytes(b"jpg")
            small.write_bytes(b"s")
            return 640, 480

        out = ml.add_pictures([picture, picture, self.root / "gone.png"], self.steam, 7, "300", self.zips, encode, quality=80, **CLOSED)
        self.assertEqual((out.done, len(out.problems)), (2, 1))
        new = sorted((s for s in self.shots() if s.game == "300"), key=lambda s: s.path.name)
        self.assertEqual([(s.listed, s.uploaded, s.width, s.taken) for s in new], [(True, False, 640, 1_700_000_000.0)] * 2)
        self.assertEqual(new[0].path.name, time.strftime("%Y%m%d%H%M%S_1.jpg", time.localtime(1_700_000_000)))
        self.assertEqual(ml.read_index(self.index)[0][1][-1][0], "shortcutnames")
        bad = self.root / "bad.png"
        bad.write_bytes(b"b")
        before = self.files()
        out = ml.add_pictures([bad], self.steam, 7, "300", self.zips, encode, quality=80, **CLOSED)
        self.assertEqual((out.done, len(out.problems)), (0, 1))
        self.assertEqual(self.files(), before)
        for account, game in ((0, "300"), (7, "../x")):
            with self.assertRaises(ml.MediaError):
                ml.add_pictures([picture], self.steam, account, game, self.zips, encode, **CLOSED)

    def test_export(self):
        name = {"220": "Half: Life?", LONG: "My Emulator"}.get
        shots, target = self.shots(), self.root / "out/pictures.zip"
        steps = []
        out = ml.export(shots, target, name, progress=lambda a, b: steps.append((a, b)))
        self.assertEqual((out.done, steps[-1]), (4, (4, 4)))
        with zipfile.ZipFile(target) as z:
            names = z.namelist()
        self.assertEqual(len([n for n in names if n.startswith("Half Life/Half Life 20")]), 3)
        self.assertEqual(os.listdir(target.parent), ["pictures.zip"])
        folder = self.root / "plain"
        for _twice in range(2):         # the second export must not overwrite the first
            ml.export(shots, folder, name, kind="folder", readable=False, folders=False)
        self.assertEqual(len(list(folder.iterdir())), 8)
        self.assertEqual(ml.safe_name("CON"), "CON_")
        self.assertEqual(ml.safe_name(" ... "), "Steam")
        same = [ml.Shot(7, "1", Path(f"{i}/a.jpg"), 1, 5.0) for i in range(3)]
        self.assertEqual(len({n for _s, n in ml.export_names(same, str)}), 3)


class WorkshopTest(Base):
    def setUp(self):
        super().setUp()
        self.s = Settings(language="en", steam_id=str(STEAMID64_BASE + 7), shots_backup_dir=str(self.zips))
        self.lines = []
        self.tools = media_tools.MediaTools(SimpleNamespace(
            settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None, games=[]))
        for target, name, value in ((media_tools, "find_steam_folder", lambda _p: self.steam),
                                    (media_tools, "steam_is_running", lambda: False),
                                    (cfg, "CACHE_DIR", self.root / "cache")):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(cache_store.close_all)

    def answer(self, _url, form):
        self.asked = [v for k, v in form.items() if k.startswith("publishedfileids")]
        rows = {"1": {"result": 1, "title": "Fresh", "time_updated": 500, "subscriptions": 12},
                "2": {"result": 1, "title": "Old", "time_updated": 900}, "5": {"result": 9}}
        return {"response": {"publishedfiledetails": [{"publishedfileid": i, **rows[i]} for i in self.asked if i in rows]}}

    def test_states(self):
        items = {i.item: i for i in ml.scan_workshop(self.steam)}
        self.assertEqual({k: i.state for k, i in items.items()},
                         {"1": "ok", "2": "ok", "3": "missing", "9": "unlisted", "5": "orphan"})
        self.assertEqual((items["1"].size, items["9"].size, items["3"].size), (1000, 10, 0))

    def test_installed_in_another_library_is_no_leftover(self):
        other = self.root / "lib"
        (other / "steamapps").mkdir(parents=True)
        (other / "steamapps/appmanifest_555.acf").write_text('"AppState" { "appid" "555" }', encoding="utf-8")
        orphan = [i for i in ml.scan_workshop(self.steam) if i.state == "orphan"]
        with mock.patch.object(ml, "library_folders", lambda _s: [self.steam, other]):
            self.assertNotIn("orphan", [i.state for i in ml.scan_workshop(self.steam)])
        with mock.patch.object(media_tools, "library_folders", lambda _s: [self.steam, other]), \
                mock.patch.object(media_tools.storage, "move_to_trash") as trash:
            self.assertEqual(self.tools.clean(orphan).done, 0)
        trash.assert_not_called()

    def test_names_versions_and_cache(self):
        found = {i.item: i for i in self.tools.workshop(self.answer).items}
        self.assertEqual((found["1"].title, found["1"].state, found["1"].subscribers), ("Fresh", "ok", 12))
        self.assertEqual((found["2"].state, found["5"].state), ("outdated", "orphan"))
        self.assertEqual(sorted(self.asked), ["1", "2", "3", "5", "9"])
        self.tools.workshop(self.answer)
        self.assertEqual(sorted(self.asked), ["3", "9"])        # only what Steam said nothing about

        def offline(_url, _form):
            raise OSError("offline")

        answer = self.tools.workshop(offline)
        self.assertIn("offline", answer.problem)
        self.assertIn("Fresh", [i.title for i in answer.items])
        self.s.workshop_titles = False
        self.assertEqual(self.tools.workshop(offline).problem, "")

    def test_clean_only_leftovers(self):
        moved = []
        with mock.patch.object(media_tools.storage, "move_to_trash", lambda p: (moved.append(p), (True, ""))[1]):
            out = self.tools.clean(ml.scan_workshop(self.steam))
        self.assertEqual((out.done, out.size), (1, 10))
        self.assertEqual([p.name for p in moved], ["555"])

    def test_tools(self):
        report = self.tools.shots()
        self.assertEqual(self.tools.namer()(LONG), "My Emulator")
        self.assertEqual(self.tools.namer()("100"), "Alpha")
        self.assertIn(("100", "Alpha"), self.tools.targets())
        out = self.tools.delete(report.shots)
        self.assertEqual(out.done, 4)
        self.assertEqual(self.tools.restore(ml.list_backups(self.zips)[0]).done, 4)
        self.assertIn("Steam", self.tools.explain(ml.MediaError("med_err_steam_runs")))
        self.assertTrue(self.lines)


if __name__ == "__main__":
    unittest.main()
