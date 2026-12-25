"""Tests for the Ludusavi manifest support (v3.8.2): parser, placeholders, cache, backup/restore."""

import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import cache_store  # noqa: E402
from steam_idle import ludusavi as lud  # noqa: E402
from steam_idle import savegames as sg  # noqa: E402

SAMPLE = '''---
"! Quoted: Game !":
  files:
    "<home>/.quoted/save.dat":
      tags:
        - save
  installDir:
    "Quoted Game": {}
  steam:
    id: 111
Plain Game:
  cloud:
    steam: true
  files:
    <base>/saves:
      tags:
        - save
      when:
        - os: linux
          store: steam
        - os: windows
    <base>/settings.ini:
      tags:
        - config
    <xdgConfig>/PlainGame/prefs.json:
      when:
        - os: linux
    <winAppData>/PlainGame:
      tags:
        - save
      when:
        - os: windows
    "<root>/userdata/<storeUserId>/222/remote/cloud.sav":
      tags:
        - save
  id:
    steamExtra:
      - 223
  installDir:
    PlainGame: {}
  launch:
    "<base>/game.exe":
      - when:
          - bit: 64
            os: windows
            store: steam
  registry:
    HKEY_CURRENT_USER/Software/Plain Game:
      tags:
        - config
  steam:
    id: 222
No Files Game:
  installDir:
    Nothing: {}
  steam:
    id: 333
Alias Game:
  alias: Plain Game
Not On Steam:
  files:
    <home>/x:
      tags:
        - save
'''


class FakeAnswer(io.BytesIO):
    def __init__(self, body: bytes, status: int = 200, etag: str = ""):
        super().__init__(body)
        self.status = status
        self.headers = {"ETag": etag}

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class ParserTests(unittest.TestCase):
    def test_parse_keeps_steam_games_with_files(self):
        games = lud.parse_manifest(SAMPLE)
        other = lud.own_id("Not On Steam")
        self.assertEqual(sorted(games), [111, 222, 223, other])
        self.assertEqual(games[other]["name"], "Not On Steam")
        plain = games[222]
        self.assertIs(games[223], plain)
        self.assertEqual(plain["name"], "Plain Game")
        self.assertEqual(plain["dirs"], ["PlainGame"])
        self.assertTrue(plain["cloud"])
        paths = [f[0] for f in plain["files"]]
        self.assertEqual(paths[0], "<base>/saves")
        self.assertEqual(plain["files"][0][2], [["linux", "steam"], ["windows", ""]])
        self.assertEqual(plain["files"][2][1], [])
        self.assertEqual(plain["registry"], [["HKEY_CURRENT_USER/Software/Plain Game", ["config"], []]])
        self.assertEqual(games[111]["name"], "! Quoted: Game !")
        self.assertEqual(games[111]["dirs"], ["Quoted Game"])

    def test_split_key_quoted_with_escapes(self):
        self.assertEqual(lud._split_key('"a \\"b\\": c": 5'), ('a "b": c', "5"))
        self.assertEqual(lud._split_key("plain: x"), ("plain", "x"))
        self.assertEqual(lud._split_key("plain:"), ("plain", ""))

    def test_tags_and_when(self):
        o = lud.Options()
        self.assertTrue(lud.wanted_tags(["save"], o))
        self.assertTrue(lud.wanted_tags([], o))
        self.assertFalse(lud.wanted_tags(["config"], lud.Options(tag_config=False)))
        self.assertFalse(lud.wanted_tags([], lud.Options(untagged=False)))
        self.assertTrue(lud.applies([], "linux", o))
        self.assertFalse(lud.applies([["windows", ""]], "linux", o))
        self.assertTrue(lud.applies([["windows", ""]], "linux", lud.Options(other_os=True)))
        self.assertFalse(lud.applies([["", "gog"]], "linux", o))

    def test_options_from_settings(self):
        class S:
            savegame_ludusavi = False
            savegame_ludusavi_scope = "nonsense"
            savegame_ludusavi_max_files = "-5"
            savegame_ludusavi_extra_roots = "D:/Games; E:/More"
            savegame_ludusavi_url = "http://insecure"
        o = lud.options_from(S())
        self.assertFalse(o.enabled)
        self.assertEqual(o.scope, lud.SCOPE_LIBRARY)
        self.assertEqual(o.max_files, 1)
        self.assertEqual(o.extra_roots, ("D:/Games", "E:/More"))
        self.assertEqual(o.url, lud.MANIFEST_URL)


class LocateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.home = self.root / "home"
        self.steam = self.root / "Steam"
        game = self.steam / "steamapps" / "common" / "PlainGame"
        (game / "saves").mkdir(parents=True)
        (game / "saves" / "slot1.sav").write_text("one")
        (game / "settings.ini").write_text("[x]")
        (self.home / ".config" / "PlainGame").mkdir(parents=True)
        (self.home / ".config" / "PlainGame" / "prefs.json").write_text("{}")
        (self.home / ".config" / "Empty").mkdir(parents=True)
        cloud = self.steam / "userdata" / "42" / "222" / "remote"
        cloud.mkdir(parents=True)
        (cloud / "cloud.sav").write_text("c")
        self.games = lud.parse_manifest(SAMPLE)
        self.ctx = lud.system_context([self.steam], account=42, platform="linux", env={}, home=str(self.home))

    def tearDown(self):
        self.tmp.cleanup()

    def test_locate_finds_and_makes_portable(self):
        found = lud.locate(222, self.games[222], self.ctx, lud.Options())
        portable = sorted(l.portable for l in found.locations)
        self.assertIn("<base>/saves", portable)
        self.assertIn("<base>/settings.ini", portable)
        self.assertIn("<xdgConfig>/PlainGame/prefs.json", portable)
        self.assertIn("<root>/userdata/42/222/remote/cloud.sav", portable)
        self.assertNotIn("<winAppData>/PlainGame", portable)     # Windows-only entry
        self.assertEqual(found.registry, [])                      # registry only on Windows
        saves = next(l for l in found.locations if l.portable == "<base>/saves")
        self.assertEqual((saves.kind, saves.files), ("dir", 1))

    def test_skip_and_tag_filters(self):
        cloud = self.steam / "userdata" / "42" / "222" / "remote"
        found = lud.locate(222, self.games[222], self.ctx, lud.Options(tag_config=False, untagged=False),
                           skip=[str(cloud)])
        self.assertEqual([l.portable for l in found.locations], ["<base>/saves"])

    def test_portable_round_trip_on_another_pc(self):
        loc = {"portable": "<xdgConfig>/PlainGame/prefs.json", "original": "/old/pc/prefs.json", "kind": "file"}
        res = lud.resolver(222, None, steam_roots=[self.steam], platform="linux")
        other = lud.Context("linux", "/elsewhere", {"<xdgConfig>": "/elsewhere/.config"}, [], [])
        self.assertEqual(lud.from_portable(loc["portable"], other, []),
                         os.path.normpath("/elsewhere/.config/PlainGame/prefs.json"))
        self.assertIsNotNone(res(loc))
        win = {"portable": "<winAppData>/X", "original": "C:/Users/a/AppData/Roaming/X", "kind": "dir"}
        self.assertIsNone(res(win))       # Windows place has no meaning on Linux

    def test_too_broad_is_refused(self):
        entry = {"name": "Bad", "dirs": [], "files": [["<home>", ["save"], []], ["<xdgConfig>/*", ["save"], []]],
                 "registry": []}
        found = lud.locate(9, entry, self.ctx, lud.Options())
        self.assertNotIn(str(self.home), [l.path for l in found.locations])
        self.assertIn(os.path.normpath(str(self.home / ".config" / "PlainGame")), [l.path for l in found.locations])
        self.assertNotIn("Empty", " ".join(l.path for l in found.locations))   # empty folder skipped

    def test_backup_and_restore_with_locations(self):
        found = lud.locate(222, self.games[222], self.ctx, lud.Options(),
                           skip=[str(self.steam / "userdata" / "42" / "222" / "remote")])
        saves = sg.merge(sg.scan(self.steam, 42), [found], 42)
        self.assertEqual(len(saves), 1)
        self.assertEqual(saves[0].source, "both")
        dest = self.root / "backups"
        b = sg.backup(saves[0], dest, now=1_700_000_000)
        with zipfile.ZipFile(b.path) as zf:
            names = set(zf.namelist())
            meta = json.loads(zf.read(sg.MANIFEST))
        self.assertIn("remote/cloud.sav", names)
        self.assertTrue(any(n.endswith("/slot1.sav") and n.startswith("files/") for n in names))
        self.assertEqual(len(meta["locations"]), 3)
        item = sg.read_backup(b.path)
        self.assertEqual(len(item.locations), 3)
        # change the save, restore, the old state is back and a safety backup exists
        slot = self.steam / "steamapps" / "common" / "PlainGame" / "saves" / "slot1.sav"
        slot.write_text("changed")
        res = sg.restore(item, sg.target_for(self.steam, 42, 222), dest, account=42, now=1_700_000_100,
                         resolve=lud.resolver(222, _Stub(self.games), steam_roots=[self.steam], account=42, platform="linux",
                                              env={}, home=str(self.home)))
        self.assertTrue(res.ok, res.detail)
        self.assertEqual(slot.read_text(), "one")
        self.assertIsNotNone(res.safety_backup)
        self.assertEqual(res.skipped, 0)

    def test_too_big_brake(self):
        found = lud.locate(222, self.games[222], self.ctx, lud.Options())
        save = sg.merge([], [found], 42)[0]
        with self.assertRaises(sg.TooBigError):
            sg.backup(save, self.root / "b", max_files=1)
        self.assertEqual(list((self.root / "b" / "222").glob("*")), [])

    def test_restore_refuses_unsafe_names(self):
        bad = self.root / "bad.zip"
        with zipfile.ZipFile(bad, "w") as zf:
            zf.writestr(sg.MANIFEST, json.dumps({"appid": 222, "locations": [{"n": 0, "portable": "/tmp/x",
                                                                                "original": "/tmp/x", "kind": "dir"}]}))
            zf.writestr("files/0/../../escape.txt", "x")
        res = sg.restore(sg.read_backup(bad), None, self.root / "dest")
        self.assertFalse(res.ok)


class _Stub:
    """A manifest stand-in: the resolver needs the game's folder names for <base>
    (with None it falls back to the original path, which on Windows CI is a C:\\ path
    the forced "linux" context rightly refuses)."""

    def __init__(self, games):
        self.games = games

    def get(self, appid):
        return self.games.get(appid)


class ManifestCacheTests(unittest.TestCase):
    def test_update_etag_and_keep_on_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            m = lud.Manifest(Path(tmp))
            self.assertTrue(m.due(now=0))
            calls = []

            def opener(req, timeout=0):
                calls.append(req.get_header("If-none-match"))
                return FakeAnswer(SAMPLE.encode(), 200, '"v1"')
            res = m.update(opener=opener, now=1000)
            self.assertTrue(res.changed)
            self.assertEqual(res.games, 3)
            self.assertEqual(calls, [None])

            def not_modified(req, timeout=0):
                calls.append(req.get_header("If-none-match"))
                raise urllib.error.HTTPError(req.full_url, 304, "Not Modified", {}, None)
            m2 = lud.Manifest(Path(tmp))
            res = m2.update(opener=not_modified, now=2000)
            self.assertFalse(res.changed)
            self.assertEqual(calls[-1], '"v1"')
            self.assertEqual(m2.count, 3)
            self.assertEqual(lud.Manifest(Path(tmp)).checked, 2000)

            def broken(req, timeout=0):
                raise OSError("offline")
            res = m2.update(opener=broken, now=3000)
            self.assertTrue(res.error)
            self.assertEqual(lud.Manifest(Path(tmp)).count, 3)    # never emptied
            self.assertFalse(lud.Manifest(Path(tmp)).due(now=2000 + 86400))
            cache_store.close_all()


if __name__ == "__main__":
    unittest.main()
