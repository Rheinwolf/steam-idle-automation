"""Savegames never get lost (v3.3.6): what enters a backup, what an old one may be deleted for, and what a restore may touch."""
import os
import shutil
import tempfile
import threading
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from steam_idle import savegames as sg
from steam_idle.ludusavi import Location

NOW = 1_700_000_000.0


def locked(name):
    """Reading this file breaks off in the middle, as Windows does it for a part that a game has locked."""
    real = shutil.copyfileobj

    def copy(src, dst, *length):
        if str(getattr(src, "name", "")).endswith(name):
            dst.write(src.read(2))
            raise PermissionError(13, "locked", name)
        return real(src, dst, *length)
    return mock.patch.object(shutil, "copyfileobj", copy)


class SafetyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.zips, self.game = self.root / "zips", self.root / "game"
        self.game.mkdir()
        self.good, self.other = self.game / "good.sav", self.game / "other.sav"
        self.good.write_text("a long way", encoding="utf-8")
        self.other.write_text("options", encoding="utf-8")
        self.now = NOW

    def save(self, account=7, *, places=None, **kw):
        places = [(self.game, "<home>/game")] if places is None else places
        return sg.SaveSet(account, 5, None, 2, 20, 0.0, "Game", [Location(str(p), portable, "dir") for p, portable in places], **kw)

    def pack(self, save=None, **kw):
        self.now += 60
        return sg.backup(save or self.save(), self.zips, now=self.now, **kw)

    def files(self, backup):
        with zipfile.ZipFile(backup.path) as zf:
            return {n for n in zf.namelist() if n != sg.MANIFEST}

    # -- packing -------------------------------------------------------------------------------------
    def test_half_a_file_never_enters_a_backup(self):
        with locked("good.sav"):
            made = self.pack()
        self.assertEqual(self.files(made), {"files/0/other.sav"})
        self.assertEqual(len(made.missed), 1)
        self.assertFalse(sg.read_backup(made.path).whole)
        self.assertTrue(sg.restore(made, None, self.zips, now=NOW + 9999).ok)
        self.assertEqual(self.good.read_text(), "a long way")

    def test_incomplete_ones_do_not_push_out_a_complete_one(self):
        whole = self.pack(keep=2)
        with locked("good.sav"):
            for _i in range(4):
                self.pack(keep=2)
        left = sg.list_backups(self.zips)
        self.assertEqual([b.whole for b in left], [False, False, True])
        self.assertEqual(left[-1].path, whole.path)

    def test_every_account_has_its_own_ones(self):
        self.pack(keep=1)
        self.pack(self.save(8), keep=1)
        self.pack(self.save(8), keep=1)
        self.assertEqual([b.account for b in sg.list_backups(self.zips)], [8, 7])

    def test_the_one_just_made_stays_when_the_clock_went_back(self):
        self.pack(keep=1)
        self.now = NOW - 86400
        made = self.pack(keep=1)
        self.assertEqual([b.path for b in sg.list_backups(self.zips)], [made.path])

    def test_a_date_before_1980(self):
        os.utime(self.good, (0, 0))
        self.assertEqual(self.pack().files, 2)

    def test_an_empty_backup_is_none(self):
        shutil.rmtree(self.game)
        with self.assertRaises(OSError):
            self.pack()
        self.assertEqual(sg.list_backups(self.zips), [])
        self.assertEqual(list(self.zips.rglob("*.part")), [])

    def test_a_folder_that_cannot_be_opened_is_said(self):
        (self.game / "deep").mkdir()
        (self.game / "deep" / "x.sav").write_text("x")
        real = os.scandir

        def scan(path="."):
            if str(path).endswith("deep"):
                raise PermissionError(13, "no", str(path))
            return real(path)
        with mock.patch.object(os, "scandir", scan):
            made = self.pack()
            with self.assertRaises(OSError):
                self.pack(tag=sg.TAG_BEFORE_RESTORE)
        self.assertFalse(made.whole)

    def test_a_file_that_is_being_written_is_read_again(self):
        real, reads = shutil.copyfileobj, []

        def copy(src, dst, *length):
            real(src, dst, *length)
            if str(getattr(src, "name", "")).endswith("good.sav") and not reads:
                reads.append(1)
                self.good.write_text("a long way, and further", encoding="utf-8")
        with mock.patch.object(shutil, "copyfileobj", copy), mock.patch.object(sg, "READ_PAUSE", 0, create=True):
            made = self.pack()
        with zipfile.ZipFile(made.path) as zf:
            self.assertEqual(zf.read("files/0/good.sav"), b"a long way, and further")

    # -- two places with one portable path ---------------------------------------------------------------
    def two(self):
        second = self.root / "second"
        second.mkdir()
        (second / "good.sav").write_text("old copy", encoding="utf-8")
        return second, self.save(places=[(self.game, "<root>/game"), (second, "<root>/game")])

    def test_a_change_in_the_first_of_two_equal_places_is_seen(self):
        _second, save = self.two()
        made = sg.read_backup(self.pack(save).path)
        self.assertTrue(sg.same_as(save, made))
        self.good.write_text("a long day", encoding="utf-8")
        self.assertFalse(sg.same_as(save, made))

    def test_two_equal_places_go_back_to_where_they_came_from(self):
        second, save = self.two()
        made = self.pack(save)
        for f in (self.good, second / "good.sav"):
            f.write_text("spoiled", encoding="utf-8")
        res = sg.restore(made, None, self.zips, now=NOW + 9999, resolve=lambda _loc: self.game)
        self.assertEqual((res.ok, self.good.read_text(), (second / "good.sav").read_text()), (True, "a long way", "old copy"))
        shutil.rmtree(second)               # on another PC there is only one of them
        res = sg.restore(made, None, self.zips, now=NOW + 99999, resolve=lambda _loc: self.game)
        self.assertEqual((res.ok, res.skipped, self.good.read_text()), (True, 1, "a long way"))

    # -- putting back ------------------------------------------------------------------------------------
    def test_a_damaged_backup_touches_nothing(self):
        self.good.write_bytes(os.urandom(5000))
        made = self.pack()
        now = self.good.read_bytes()
        with zipfile.ZipFile(made.path) as zf:
            info = zf.getinfo("files/0/other.sav")
            at = info.header_offset + 30 + len(info.filename) + 2
        raw = bytearray(made.path.read_bytes())
        raw[at] ^= 0xFF
        made.path.write_bytes(raw)
        self.other.write_text("mine", encoding="utf-8")
        res = sg.restore(made, None, self.zips)
        self.assertEqual((res.ok, res.files, res.safety_backup), (False, 0, None))
        self.assertEqual((self.good.read_bytes(), self.other.read_text()), (now, "mine"))

    def test_a_full_disk_in_the_middle_changes_nothing(self):
        made = self.pack()
        for f in (self.good, self.other):
            f.write_text("newer", encoding="utf-8")
        real = zipfile.ZipFile.open

        def fail(zf, name, *a, **k):
            if getattr(name, "filename", name) == "files/0/other.sav" and Path(zf.filename) == made.path and self.armed:
                raise OSError(28, "No space left on device")
            return real(zf, name, *a, **k)
        self.armed = False
        copy = sg.backup

        def then(*a, **k):                  # only after the safety backup
            out = copy(*a, **k)
            self.armed = True
            return out
        with mock.patch.object(zipfile.ZipFile, "open", fail), mock.patch.object(sg, "backup", then):
            res = sg.restore(made, None, self.zips, now=NOW + 9999)
        self.assertFalse(res.ok)
        self.assertEqual((self.good.read_text(), self.other.read_text()), ("newer", "newer"))
        self.assertEqual(sorted(p.name for p in self.game.iterdir()), ["good.sav", "other.sav"])

    def test_a_link_stays_a_link(self):
        real = self.root / "real.sav"
        shutil.move(self.good, real)
        try:
            self.good.symlink_to(real)
        except OSError:
            self.skipTest("no links here")
        made = self.pack()
        real.write_text("spoiled", encoding="utf-8")
        self.assertTrue(sg.restore(made, None, self.zips, now=NOW + 9999).ok)
        self.assertEqual((self.good.is_symlink(), real.read_text()), (True, "a long way"))

    def test_packing_waits_while_the_same_game_is_put_back(self):
        made = self.pack()
        gate, inside, order = threading.Event(), threading.Event(), []

        def resolve(_loc):
            inside.set()
            gate.wait(10)
            order.append("back")
            return self.game
        first = threading.Thread(target=lambda: sg.restore(made, None, self.zips, now=NOW + 9999, resolve=resolve))
        first.start()
        self.assertTrue(inside.wait(10))
        second = threading.Thread(target=lambda: (self.pack(), order.append("packed")))
        second.start()
        second.join(0.3)
        gate.set()
        first.join(10)
        second.join(10)
        self.assertEqual(order, ["back", "packed"])


if __name__ == "__main__":
    unittest.main()
