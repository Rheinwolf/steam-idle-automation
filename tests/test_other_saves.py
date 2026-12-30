"""Savegames in the registry and of games that are not from Steam. Every game and save here is made up."""
import os
import struct
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fake_registry import FakeRegistry, text  # noqa: E402

from steam_idle import ludusavi as lud, nonsteam, reg_saves as rs, save_browser, save_tools, savegames  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

GAME = "HKEY_CURRENT_USER\\Software\\Studio\\Game"
OTHER = "HKEY_CURRENT_USER\\Software\\Studio\\Another"
UNITY_FLOAT = rs.Value("volume_h1", rs.REG_DWORD, struct.pack("<d", 0.75))      # eight bytes in a "DWORD"

DATABASE = '''Game In Registry:
  installDir:
    GIR: {}
  registry:
    HKEY_CURRENT_USER/Software/Studio/Game:
      tags:
        - save
  steam:
    id: 100
Old Gem:
  files:
    <base>/saves:
      tags:
        - save
    <base>/steam_only:
      tags:
        - save
      when:
        - store: steam
  installDir:
    OldGemDir: {}
Second Name:
  alias: Old Gem
'''


def rules(*texts, **k):
    return [r for t in texts for r in rs.make_rule(t, ("save",), **k)]


def vdf(*games):
    """shortcuts.vdf as Steam writes it."""
    out = b"\0shortcuts\0"
    for i, g in enumerate(games):
        out += b"\0%d\0" % i + b"\x02appid\0" + struct.pack("<I", 0x90000000 + i)
        for key in ("AppName", "Exe", "StartDir"):
            out += b"\x01" + key.encode() + b"\0" + g.get(key, "").encode() + b"\0"
        out += b"\x02IsHidden\0" + struct.pack("<I", g.get("IsHidden", 0)) + b"\0tags\0\x08\x08"
    return out + b"\x08\x08"


class RegistryTest(unittest.TestCase):
    def test_reg_file_keeps_every_value(self):
        values = [text("", "standard"), text('a "quoted" \\ name=', "Zeile äöü 日本"), rs.Value("line", 1, "a\r\nb\0".encode("utf-16-le")),
                  rs.Value("n", rs.REG_DWORD, b"\x05\0\0\0"), UNITY_FLOAT, rs.Value("raw", rs.REG_BINARY, bytes(range(256))),
                  rs.Value("many", 7, "x\0y\0\0".encode("utf-16-le")), rs.Value("empty", rs.REG_BINARY, b""),
                  rs.Value("q", 11, b"12345678"), rs.Value("odd", 1, b"abc")]
        self.assertEqual(rs.from_reg(rs.to_reg([(GAME, values), (GAME + "\\Sub [1]", [])])),
                         [(GAME, values), (GAME + "\\Sub [1]", [])])

    def test_file_of_regedit_with_broken_lines(self):
        raw = (rs.HEADER + '\r\n\r\n[' + GAME + ']\r\n"b"=hex:01,02,\\\r\n  03\r\n"d"=dword:0000000a\r\n').encode("utf-16")
        self.assertEqual(rs.from_reg(raw)[0][1], [rs.Value("b", 3, b"\1\2\3"), rs.Value("d", 4, b"\x0a\0\0\0")])

    def test_strange_files_are_refused_as_a_whole(self):
        for body in (f"[-{GAME}]", f'[{GAME}]\r\n"a"=-', '"a"="no key"', f"[{GAME}]\r\nrubbish"):
            with self.subTest(body), self.assertRaises(rs.BadFile):
                rs.from_reg(f"{rs.HEADER}\r\n\r\n{body}\r\n".encode("utf-16"))
        with self.assertRaises(rs.BadFile):
            rs.from_reg(b"REGEDIT4\r\n")

    def test_places_of_windows_are_never_a_game(self):
        for bad in ("HKEY_CURRENT_USER/Software", "HKEY_CURRENT_USER/Software/Microsoft", "HKEY_CURRENT_USER/Software/*",
                    "HKEY_CURRENT_USER/Software/Micro*/Windows", "HKEY_CURRENT_USER/Software/Microsoft/Windows/CurrentVersion/Run",
                    "HKEY_LOCAL_MACHINE/SYSTEM/CurrentControlSet", "HKEY_CLASSES_ROOT/x", "HKEY_CURRENT_USER/Environment",
                    "HKEY_LOCAL_MACHINE/Software/Wow6432Node/Valve", "HKEY_CURRENT_USER/Software/<unknown>/x"):
            self.assertEqual(rules(bad), [], bad)
        self.assertEqual(len(rules("HKEY_CURRENT_USER/Software/Studio/Game", "HKEY_LOCAL_MACHINE/Software/Wow6432Node/Studio/Game",
                                   "HKEY_CURRENT_USER/Software/Microsoft/Microsoft Games/Halo")), 3)
        self.assertEqual(rules("HKEY_LOCAL_MACHINE/Software/Studio/Game", machine=False), [])

    def test_find_keys_and_single_values(self):
        reg = FakeRegistry({GAME: [text("a", "1")], GAME + "\\Slots": [UNITY_FLOAT], OTHER: [text("x", "1")],
                            "HKEY_CURRENT_USER\\Software\\Tribe": [text("SPACE_1", "s"), text("else", "e")],
                            "HKEY_CURRENT_USER\\Software\\Hollow": []})
        found = rs.find(rules("HKCU/Software/studio/GAME", "HKCU/Software/Studio/Game/Slots", "HKCU/Software/Tribe/SPACE_*",
                              "HKCU/Software/Hollow", "HKCU/Software/Missing"), reg)
        self.assertEqual([(k.names, k.count) for k in found], [(None, 2), (("SPACE_1",), 1)])
        self.assertEqual([v.name for _k, vs in rs.sections(reg, found[1]) for v in vs], ["SPACE_1"])

    def test_only_keys_of_the_game_are_written(self):
        run = "HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run"
        files = [rs.to_reg([(GAME, [text("a", "old")]), (run, [text("evil", "x.exe")]), (OTHER, [text("a", "b")])])]
        todo = rs.plan(files, rules("HKCU/Software/Studio/Game"))
        self.assertEqual(todo.refused, [run, OTHER])
        reg = FakeRegistry()
        self.assertEqual(rs.apply(todo, rules("HKCU/Software/Studio/Game"), reg).written, 1)
        self.assertNotIn(run.casefold(), reg.names)
        self.assertNotIn(OTHER.casefold(), reg.names)

    def test_exact_removes_newer_values_and_merge_keeps_them(self):
        own = rules("HKCU/Software/Studio/Game")
        for mode, left in ((rs.MODE_MERGE, ["a", "new"]), (rs.MODE_EXACT, ["a"])):
            reg = FakeRegistry({GAME: [text("a", "now"), text("new", "1")], GAME + "\\Late": [text("z", "1")], OTHER: [text("k", "1")]})
            res = rs.apply(rs.plan([rs.to_reg([(GAME, [text("a", "then")])])], own), own, reg, mode)
            self.assertEqual(sorted(v.name for v in reg.values(GAME)), left)
            self.assertEqual(res.removed, 0 if mode == rs.MODE_MERGE else 2)
            self.assertEqual(len(reg.values(OTHER)), 1)

    @unittest.skipUnless(sys.platform.startswith("win"), "the real registry of Windows")
    def test_real_registry(self):
        reg, key = rs.registry(), f"HKEY_CURRENT_USER\\Software\\SteamIdleAutomationTest{os.getpid()}"
        own = [rs.Rule(tuple(key.split("\\")))]
        values = [text("name", "ä日"), UNITY_FLOAT, rs.Value("big", 3, bytes(9000)), rs.Value("", 1, b"x\0\0\0")]
        try:
            for v in values:
                reg.write(key, v)
            reg.write(key + "\\Sub", text("s", "1"))
            found = rs.find(own, reg)
            self.assertEqual((len(found), found[0].count), (1, 5))
            self.assertGreater(found[0].modified, 1.7e9)
            raw = rs.to_reg(rs.sections(reg, found[0]))
            reg.delete_key(key)
            self.assertEqual(rs.find(own, reg), [])
            self.assertEqual(rs.apply(rs.plan([raw], own), own, reg).problems, [])
            self.assertCountEqual(reg.values(key), values)
            self.assertEqual(reg.subkeys(key), ["Sub"])
            reg.write(key, text("late", "1"))
            self.assertEqual(rs.apply(rs.plan([raw], own), own, reg, rs.MODE_EXACT).removed, 1)
            self.assertCountEqual(reg.values(key), values)
        finally:
            reg.delete_key(key)


class ShortcutTest(unittest.TestCase):
    def test_parse(self):
        got = nonsteam.parse_shortcuts(vdf({"AppName": "Old Gem", "Exe": '"C:\\G\\x.exe" -w', "StartDir": '"C:\\G\\"'},
                                           {"AppName": "Secret", "IsHidden": 1}, {"AppName": " "}))
        self.assertEqual([(g.name, g.hidden) for g in got], [("Old Gem", False), ("Secret", True)])
        self.assertEqual(nonsteam._program(got[0].exe), "C:\\G\\x.exe")
        self.assertEqual(nonsteam.parse_shortcuts(b"\0shortcuts\0\x08\x08"), [])
        whole = vdf({"AppName": "A"})
        for bad in (b"", b"text", whole[:20], b"\x05x\0", b"\0a\0" * 40):
            with self.assertRaises(ValueError):
                nonsteam.parse_shortcuts(bad)

    def test_own_games_are_cleaned(self):
        raw = [{"name": " A ", "paths": "x;y"}, {"name": "a"}, {"name": ""}, 5, {"name": "B", "database": 0}]
        got = nonsteam.normalize_own(raw)
        self.assertEqual([(g["name"], g["database"]) for g in got], [("A", True), ("B", False)])
        self.assertEqual(nonsteam.normalize_own("nonsense"), [])


class Case(unittest.TestCase):
    """A whole PC: Steam folder, database, registry; Windows is only claimed."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.steam = self.root / "steam"
        (self.steam / "userdata" / "7" / "config").mkdir(parents=True)
        self.manifest = lud.Manifest(self.root / "cache")
        self.manifest.import_text(DATABASE)
        self.reg = FakeRegistry({GAME: [text("level", "12"), UNITY_FLOAT]})
        self.s = Settings(language="en", savegame_dir=str(self.root / "zips"), steam_id=str(savegames.STEAMID64_BASE + 7))
        self.lines = []
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None,
                                      games=[SimpleNamespace(appid=100, name="Game In Registry")],
                                      ludusavi_manifest=lambda: self.manifest)
        self.tools = save_tools.SaveTools(self.engine)
        for where, name, value in ((save_tools, "find_steam_folder", lambda _p: self.steam),
                                   (save_tools, "library_folders", lambda _p: [self.steam]),
                                   (lud, "current_os", lambda _p=None: lud.OS_WINDOWS), (rs, "registry", lambda: self.reg)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)

    def shortcuts(self, *games):
        (self.steam / "userdata/7/config/shortcuts.vdf").write_bytes(vdf(*games))

    def install(self, folder="Games/OldGemDir", name="saves/slot1.sav"):
        """A game folder with one save; its program lies a level deeper."""
        file = self.root / folder / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("progress", encoding="utf-8")
        (self.root / folder / "bin").mkdir(exist_ok=True)
        return file

    def find(self):
        found = self.tools.find()
        return {s.name: s for s in found.saves}, found


class RegistrySaves(Case):
    def back_up(self):
        saves, _found = self.find()
        run = self.tools.back_up([saves["Game In Registry"]])
        self.assertEqual((run.done, run.problems), (1, []))
        return self.tools.find().backups[0]

    def test_round_trip_with_a_safety_backup(self):
        backup = self.back_up()
        self.assertFalse(backup.has_remote)
        self.assertEqual(self.tools.registry_keys(backup, 7), [GAME])
        self.reg.write(GAME, text("level", "99"))
        self.reg.write(GAME, text("newer", "x"))
        ok, answer = self.tools.restore(backup, 7)
        self.assertTrue(ok, answer)
        self.assertIn("1 registry keys written back", answer)
        now = {v.name: v for v in self.reg.values(GAME)}
        self.assertEqual((now["level"], now["volume_h1"]), (text("level", "12"), UNITY_FLOAT))
        self.assertIn("newer", now)
        safety = next(b for b in self.tools.find().backups if b.tag == savegames.TAG_BEFORE_RESTORE)
        self.assertTrue(self.tools.restore(safety, 7)[0])           # and back again
        self.assertIn(text("level", "99"), self.reg.values(GAME))

    def test_exact_mode(self):
        backup = self.back_up()
        self.reg.write(GAME, text("newer", "x"))
        self.s.savegame_registry_mode = "exact"
        self.assertTrue(self.tools.restore(backup, 7)[0])
        self.assertEqual(sorted(v.name for v in self.reg.values(GAME)), ["level", "volume_h1"])

    def test_foreign_keys_in_a_backup_stay_out(self):
        backup = self.back_up()
        with zipfile.ZipFile(backup.path, "a") as zf:
            zf.writestr("registry/9.reg", rs.to_reg([(OTHER, [text("a", "b")])]))
        ok, answer = self.tools.restore(backup, 7)
        self.assertTrue(ok)
        self.assertIn(OTHER, answer)
        self.assertNotIn(OTHER.casefold(), self.reg.names)

    def test_nothing_happens_without_a_whole_safety_backup(self):
        backup = self.back_up()
        self.reg.write(GAME, text("level", "99"))
        self.reg.make(GAME + "\\Shut")
        self.reg.closed.add((GAME + "\\Shut").casefold())
        ok, answer = self.tools.restore(backup, 7)
        self.assertFalse(ok, answer)
        self.assertIn(text("level", "99"), self.reg.values(GAME))

    def test_broken_file_changes_nothing(self):
        backup = self.back_up()
        with zipfile.ZipFile(backup.path, "a") as zf:
            zf.writestr("registry/9.reg", b"rubbish")
        self.reg.write(GAME, text("level", "99"))
        self.assertFalse(self.tools.restore(backup, 7)[0])
        self.assertEqual(self.tools.registry_keys(backup, 7), [])
        self.assertIn(text("level", "99"), self.reg.values(GAME))

    def test_limits_and_unreadable_parts_are_reported(self):
        saves, _f = self.find()
        self.reg.closed.add(GAME.casefold())
        run = self.tools.back_up([saves["Game In Registry"]])
        self.assertEqual((run.done, len(run.problems)), (0, 1))         # v3.3.6: an empty ZIP is no backup
        self.reg.closed.clear()
        self.reg.write(GAME, rs.Value("huge", 3, bytes(5000)))
        self.s.savegame_registry_max_kb = 1
        self.assertEqual(self.tools.back_up([self.find()[0]["Game In Registry"]]).done, 0)
        self.s.savegame_ludusavi_registry = False
        self.assertEqual(self.find()[0], {})

    def test_without_a_registry(self):
        backup = self.back_up()
        with mock.patch.object(rs, "registry", lambda: None):
            self.assertEqual(self.find()[0], {})
            ok, answer = self.tools.restore(backup, 7)
            self.assertTrue(ok)
            self.assertIn(GAME, answer)


class NonSteamSaves(Case):
    def test_shortcut_finds_its_save(self):
        self.install()
        self.install(name="steam_only/x")
        self.shortcuts({"AppName": "Old Gem", "Exe": f'"{self.root}/Games/OldGemDir/bin/gem.exe"'},
                       {"AppName": "Nobody Knows", "Exe": "/x/y.exe"}, {"AppName": "Hidden", "IsHidden": 1})
        saves, found = self.find()
        self.assertEqual([Path(p.path).name for p in saves["Old Gem"].locations], ["saves"])
        self.assertEqual({g.name for g in found.others}, {"Old Gem", "Nobody Knows", "Hidden"})
        self.s.savegame_nonsteam_hidden = self.s.savegame_nonsteam_unknown = False
        self.assertEqual([g.name for g in self.find()[1].others], [])
        self.assertIn("Old Gem", self.find()[0])
        self.s.savegame_nonsteam_steam_places = True
        self.assertEqual(len(self.find()[0]["Old Gem"].locations), 2)
        self.s.savegame_nonsteam_shortcuts = False
        self.assertNotIn("Old Gem", self.find()[0])

    def test_match_by_folder_alias_or_only_by_name(self):
        self.install()
        self.shortcuts({"AppName": "My Copy", "Exe": f"{self.root}/Games/OldGemDir/bin/gem.exe"})
        self.assertIn("My Copy", self.find()[0])
        self.s.savegame_nonsteam_match = "name"
        self.assertNotIn("My Copy", self.find()[0])
        self.shortcuts({"AppName": "Second Name™", "Exe": f"{self.root}/Games/OldGemDir/bin/gem.exe"})
        self.assertIn("Second Name™", self.find()[0])

    def test_an_emulator_is_not_the_folder_of_its_games(self):
        self.install()
        exe = f"{self.root}/Games/OldGemDir/emu.exe"
        self.shortcuts({"AppName": "One", "Exe": f'"{exe}" one.rom'}, {"AppName": "Two", "Exe": f'"{exe}" two.rom'})
        self.assertEqual(self.find()[0].keys() & {"One", "Two"}, set())

    def test_folder_with_games(self):
        self.install()
        (self.root / "Games" / "Unknown").mkdir()
        self.s.savegame_nonsteam_folders = [str(self.root / "Games"), str(self.root / "gone")]
        saves, found = self.find()
        self.assertIn("OldGemDir", saves)
        self.assertEqual(found.others, [])
        self.assertTrue(any("gone" in line for line in self.lines))
        self.s.savegame_nonsteam = False
        self.assertNotIn("OldGemDir", self.find()[0])

    def test_own_game_backup_and_restore(self):
        folder = self.install("Somewhere/Mine", "a/b.sav")
        single = self.install("Somewhere/Else", "progress.dat")
        self.s.savegame_own_games = [{"name": "Mine", "paths": [str(folder.parent), str(single)]}]
        save = self.find()[0]["Mine"]
        self.assertTrue(lud.is_own(save.appid))
        self.assertEqual(self.tools.back_up([save]).done, 1)
        backup = next(b for b in self.tools.find().backups if b.name == "Mine")
        folder.write_text("lost", encoding="utf-8")
        single.unlink()
        ok, answer = self.tools.restore(backup, 0)
        self.assertTrue(ok, answer)
        self.assertEqual((folder.read_text(encoding="utf-8"), single.read_text(encoding="utf-8")), ("progress", "progress"))
        safety = next(b for b in self.tools.find().backups if b.tag == savegames.TAG_BEFORE_RESTORE)
        self.assertTrue(self.tools.restore(safety, 0)[0])
        self.assertEqual(folder.read_text(encoding="utf-8"), "lost")

    def test_whole_drives_and_well_known_folders_are_refused(self):
        home = Path.home()
        self.s.savegame_own_games = [{"name": "Mine", "paths": [str(home), str(home.parent), str(home / "Desktop"), "relative"]}]
        self.assertNotIn("Mine", self.find()[0])
        self.assertEqual(sum("Mine" in line for line in self.lines), 4)

    def test_broken_list_of_shortcuts_is_said(self):
        (self.steam / "userdata/7/config/shortcuts.vdf").write_bytes(b"broken")
        self.find()
        self.assertTrue(any("shortcuts.vdf" in line for line in self.lines))

    def test_registry_of_a_game_that_is_not_from_steam(self):
        self.engine.games = []
        self.shortcuts({"AppName": "Game In Registry", "Exe": "/x/y.exe"})
        save = self.find()[0]["Game In Registry"]
        self.assertTrue(lud.is_own(save.appid))
        self.tools.back_up([save])
        backup = self.tools.find().backups[0]
        self.reg.write(GAME, text("level", "0"))
        self.assertTrue(self.tools.restore(backup, 0)[0])
        self.assertIn(text("level", "12"), self.reg.values(GAME))


class DatabaseTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.manifest = lud.Manifest(Path(tmp.name))

    def test_old_database_serves_until_it_is_loaded_again(self):
        from steam_idle import cache_store
        doc = lud.to_doc({5: {"name": "Five", "dirs": [], "files": [["<base>/s", [], []]], "registry": []}}, "tag", "u", 1e12)
        cache_store.save(self.manifest.path, {**doc, "format": 1})
        self.assertEqual((self.manifest.count, self.manifest.complete, self.manifest.due(1e12)), (1, False, True))
        self.assertEqual(self.manifest.get(5)["name"], "Five")

    def test_titles(self):
        self.assertEqual(self.manifest.import_text(DATABASE), 1)            # one of them is on Steam
        self.assertTrue(self.manifest.complete)
        for name in ("old gem", "Old-Gem®", "Second Name"):
            self.assertEqual(self.manifest.by_title(name)["name"], "Old Gem")
        self.assertEqual(self.manifest.by_title("?", folders=["bin", "OldGemDir"])["name"], "Old Gem")
        self.assertIsNone(self.manifest.by_title("Nothing"))

    def test_rows(self):
        own = lud.own_id("Mine")
        self.assertEqual(own, lud.own_id(" mine ™"))
        rows = save_browser.build_rows([SimpleNamespace(appid=100, name="A"), SimpleNamespace(appid=own, name="Mine")], [])
        self.assertEqual([r.nonsteam for r in rows], [False, True])
        only = save_browser.build_rows([], [SimpleNamespace(appid=own, name="Mine", files=1)], extra=False, show="nonsteam")
        self.assertEqual([r.name for r in only], ["Mine"])


if __name__ == "__main__":
    unittest.main()
