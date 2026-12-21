"""Plain-text savegames, cheat menu and mods (v4.0.1). All saves here are made up."""
import base64
import gzip
import hashlib
import io
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import game_cheats as gc  # noqa: E402
from steam_idle import game_mods, save_editor  # noqa: E402

LANGS = {"en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi"}
DEFS = gc.Definitions.load()


# ---------------------------------------------------------------- made-up saves

def _s(text: str) -> bytes:
    raw = text.encode()
    return struct.pack("<I", len(raw)) + raw


def bsii(money: int = 1500) -> bytes:
    """A tiny binary truck save: bank, economy, one vehicle, one trailer."""
    out = b"BSII" + struct.pack("<I", 3)

    def layout(sid, name, fields):
        return struct.pack("<IBI", 0, 1, sid) + _s(name) + b"".join(
            struct.pack("<I", t) + _s(n) for t, n in fields) + struct.pack("<I", 0)
    out += layout(1, "bank", [(0x31, "money_account"), (0x01, "note")])
    out += struct.pack("<I", 1) + b"\x01" + b"\x07" * 8 + struct.pack("<q", money) + _s("hi")
    skills = ["experience_points", "adr", "long_dist", "heavy", "fragile", "urgent", "mechanical"]
    out += layout(2, "economy", [(0x27, n) for n in skills])
    out += struct.pack("<I", 2) + b"\x01" + b"\x08" * 8 + struct.pack("<7I", 1000, 1, 0, 1, 2, 3, 4)
    out += layout(3, "vehicle", [(0x05, "engine_wear"), (0x06, "wheels_wear"), (0x05, "fuel_relative")])
    out += struct.pack("<I", 3) + b"\x01" + b"\x09" * 8 + struct.pack("<fI2ff", 0.5, 2, 0.1, 0.2, 0.25)
    out += layout(4, "trailer", [(0x05, "cargo_damage")])
    out += struct.pack("<I", 4) + b"\x01" + b"\x0a" * 8 + struct.pack("<f", 0.3)
    return out + struct.pack("<IB", 0, 0)


def scsc(plain: bytes) -> bytes:
    codec = gc.ScsCodec.__new__(gc.ScsCodec)
    codec.head, codec.buf = b"ScsC" + b"\x11" * 32 + bytes(range(16)) + b"\0" * 4, bytearray(plain)
    return codec.dumps()


SII_TEXT = """SiiNunit
{
bank : _nameless.1 {
 money_account: 1500
}
economy : _nameless.2 {
 experience_points: 1000
 adr: 1
 long_dist: 0
 heavy: 1
 fragile: 2
 urgent: 3
 mechanical: 4
}
vehicle : _nameless.3 {
 engine_wear: &3f000000
 wheels_wear: 2
 wheels_wear[0]: 0.1
 wheels_wear[1]: 0
 fuel_relative: &3e800000
}
}
""".replace("\n", "\r\n")


def cookie(cookies: str = "250", lumps: str = "3") -> bytes:
    vals = ["0"] * 60
    vals[0], vals[1], vals[26], vals[42], vals[43] = cookies, "900", "5", lumps, "7"
    text = "|".join(["2.053", "", "1;2;3", "0101", ";".join(vals), "x", "y"])
    return (base64.b64encode(text.encode()).decode() + "!END!").replace("=", "%3D").replace("!", "%21").encode()


def geometry(orbs: bool = True) -> bytes:
    xml = ('<?xml version="1.0"?><plist version="1.0"><dict><k>GS_value</k><d><k>1</k><s>5</s>'
           + ("<k>14</k><s>49</s>" if orbs else "") + "</d><k>GS_3</k><d><k>14</k><s>1</s></d></dict></plist>")
    return bytes(b ^ 11 for b in base64.urlsafe_b64encode(gzip.compress(xml.encode())))


def godot() -> bytes:
    def text(s):
        raw = s.encode()
        return struct.pack("<II", 4, len(raw)) + raw + b"\0" * (-len(raw) % 4)
    body = struct.pack("<II", 0x1B, 3) + text("shots_fired") + struct.pack("<Ii", 2, 54) + text("total_cash") \
        + struct.pack("<Id", 3 | 1 << 16, 70000.0) + text("name") + text("Bob")
    return struct.pack("<I", len(body)) + body


SHARED = ROOT / "tests/fixtures/shared/game_cheats_saves.json"


def run_case(doc: gc.PlainDocument) -> dict:
    """Every cheat and every quick button once; the Flutter test does the same with the same file."""
    values = {k: doc.value(k) for k in doc.fields}
    for c in doc.cheats():
        doc.apply(c)
    for k, f in doc.fields.items():
        for q in f.get("quick", []):
            doc.change(k, q["op"], q.get("value", 0))
    return {"values": values, "after": {k: doc.value(k) for k in doc.fields},
            "sha256": hashlib.sha256(doc.codec.plain()).hexdigest(), "text": gc.describe_changes(doc, DEFS, "de")}


class Files(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def open(self, data: bytes, appid: int, name: str = "", **opts) -> gc.PlainDocument:
        game = DEFS.game(appid)
        path = self.dir / (name or game["files"][0].split("/")[-1])
        path.write_bytes(data)
        return gc.open_plain(path, game, None, {**gc.DEFAULTS, **opts})

    def again(self, doc: gc.PlainDocument) -> dict:
        d = gc.open_plain(doc.path, doc.game)
        return {k: d.value(k) for k in d.fields}


# ---------------------------------------------------------------- descriptions

class DefinitionTests(unittest.TestCase):
    def test_every_game_is_usable_and_every_text_exists_in_17_languages(self) -> None:
        seen = set()
        for g in DEFS.games:
            self.assertEqual(gc.check_game(g), "", g["name"])
            for a in g["appids"]:
                self.assertNotIn(a, seen)
                self.assertNotIn(a, DEFS.blocked)
                seen.add(a)
            for m in g.get("mods", []):
                self.assertEqual(game_mods.check_mod(m), "", m)
                self.assertIn(m["about"], DEFS.texts)
        for key, langs in DEFS.texts.items():
            self.assertEqual(set(langs), LANGS, key)
            want = set(re.findall(r"{\w+}", langs["en"]))
            for lang, text in langs.items():
                self.assertTrue(text.strip(), (key, lang))
                self.assertEqual(set(re.findall(r"{\w+}", text)), want, (key, lang))

    def test_no_text_is_left_with_a_key_or_a_placeholder(self) -> None:
        for g in DEFS.games:
            for lang in ("en", "de", "ar"):
                items = [(c, "label") for c in g.get("cheats", [])] + \
                    [(c, k) for c in g.get("codes", []) for k in ("effect", "where")]
                for item, key in items:
                    text = DEFS.item_text(item, key, lang)
                    self.assertNotRegex(text, r"[{}@]|^[a-z]_", (g["name"], text))
                for key in [f["label"] for f in g.get("fields", [])] + g.get("notes", []):
                    self.assertIn(key, DEFS.texts)

    def test_flutter_ships_the_same_file(self) -> None:
        a = (ROOT / "src/steam_idle/game_cheats.json").read_bytes()
        self.assertEqual(a, (ROOT / "flutter_preview/assets/game_cheats.json").read_bytes())
        self.assertIn("assets/game_cheats.json", (ROOT / "flutter_preview/pubspec.yaml").read_text("utf-8"))
        self.assertIn("GAME_CHEATS", (ROOT / "packaging/build.py").read_text("utf-8"))

    def test_online_and_anticheat_games_are_locked(self) -> None:
        for appid in (730, 1551360, 1293830, 271590):
            self.assertEqual(DEFS.lock_reason(appid), "online")
        self.assertEqual(DEFS.lock_reason(227300), "")
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(DEFS.lock_reason(1, Path(d)), "")
            (Path(d) / "EasyAntiCheat_EOS").mkdir()
            self.assertEqual(DEFS.lock_reason(1, Path(d)), "anticheat")

    def test_own_file_adds_games_but_no_locked_ones_and_no_programs(self) -> None:
        field = {"id": "m", "label": "Gold", "ref": {"path": "gold"}, "max": 99}
        own = {"games": [
            {"name": "Mine", "appids": [5], "codec": "document", "files": ["a.json"], "fields": [field],
             "mods": [{"repo": "evil/x"}]},
            {"name": "CS2", "appids": [730], "codes": [{"code": "x", "effect": "y"}]},
            {"name": "Broken", "appids": [6], "codec": "nope", "files": ["a"], "fields": [field]},
            {"name": "Link", "appids": [7], "links": ["file:///C:/x.exe"]}]}
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "own.json"
            p.write_text(json.dumps(own), "utf-8")
            defs = gc.Definitions.load(own=str(p))
            self.assertNotIn("mods", defs.game(5))
            self.assertIsNone(defs.game(730))
            self.assertEqual(len(defs.errors), 3)
            p.write_text("{", "utf-8")
            self.assertEqual(len(gc.Definitions.load(own=str(p)).errors), 1)

    def test_numbers(self) -> None:
        for text, want in (("1.000.000", 1000000), ("1,5 Mio", 1500000), ("2k", 2000), ("1 234 567", 1234567),
                           ("-5", -5), ("12", 12)):
            self.assertEqual(gc.parse_number(text), want)
        self.assertEqual(gc.parse_number("2e30", "float"), 2e30)
        for bad in ("", "abc", "1.5", "1e999", "nan"):
            with self.assertRaises(ValueError):
                gc.parse_number(bad)
        for lang in LANGS:
            for v in (0, 999, 1234567):
                self.assertEqual(gc.parse_number(gc.format_number(v, lang)), v, lang)
        self.assertEqual(gc.format_number(1234567, "de"), "1.234.567")
        self.assertEqual(gc.format_number(1234567, "de", False), "1234567")

    def test_menu_puts_own_games_with_saves_first(self) -> None:
        rows = gc.menu_rows(DEFS, {620, 322170}, [SimpleNamespace(appid=322170)])
        self.assertEqual([r.appid for r in rows[:2]], [322170, 620])
        self.assertEqual({r.appid for r in gc.menu_rows(DEFS, {620}, only_library=True)}, {620})
        self.assertEqual([r.game["id"] for r in gc.menu_rows(DEFS, query="simcity")], ["sc4"])


# ---------------------------------------------------------------- saves

class SaveTests(Files):
    def test_truck_save_in_all_three_forms(self) -> None:
        for data in (scsc(bsii()), bsii(), SII_TEXT.encode()):
            doc = self.open(data, 227300)
            self.assertEqual(doc.value("money"), 1500)
            self.assertEqual(doc.dumps()[:4], data[:4])
            for c in doc.cheats():
                self.assertGreater(doc.apply(c), 0, c["id"])
            doc.set_value("xp", 5000)
            doc.save(self.dir / "bk", appid=227300)
            got = self.again(doc)
            self.assertEqual(got, {"money": 10001500, "xp": 5000, "adr": 6, "long_dist": 6, "heavy": 6,
                                   "fragile": 6, "urgent": 6, "mechanical": 6})
            codec = gc.open_plain(doc.path, doc.game).codec
            self.assertEqual(codec.get({"unit": "vehicle", "attr": "engine_wear"}), 0)
            self.assertEqual(codec.get({"unit": "vehicle", "attr": "wheels_wear"}), 0)
            self.assertEqual(codec.get({"unit": "vehicle", "attr": "fuel_relative"}), 1)
            self.assertEqual(doc.path.read_bytes()[:4], data[:4])

    def test_damaged_truck_save_is_refused(self) -> None:
        for data in (b"ScsC" + b"x" * 40, scsc(bsii())[:-16], bsii()[:-30], b"hello"):
            with self.assertRaises(save_editor.EditorError):
                self.open(data, 227300)

    def test_cookie_clicker_raises_the_totals_too(self) -> None:
        doc = self.open(cookie(), 1454400)
        self.assertEqual(doc.value("cookies"), 250)
        doc.apply(doc.cheats()[0])
        self.assertEqual(doc.value("cookies"), 250000)
        self.assertEqual(doc.codec.get({"section": 4, "index": 1}), 900 + 249750)
        self.assertEqual(doc.codec.get({"section": 4, "index": 43}), 107)
        doc.save(self.dir / "bk")
        self.assertEqual(self.again(doc)["lumps"], 103)
        self.assertTrue(doc.path.read_bytes().endswith(b"%21END%21"))
        self.assertNotIn("lumps", self.open(cookie(lumps="-1"), 1454400).fields)

    def test_a_value_above_the_range_is_never_lowered_by_a_cheat(self) -> None:
        doc = self.open(cookie("5e+301"), 1454400)
        self.assertEqual(doc.change("cookies", "mul", 1000), 5e301)
        self.assertFalse(doc.dirty)

    def test_geometry_dash_orbs(self) -> None:
        for orbs, start in ((True, 49), (False, 0)):
            doc = self.open(geometry(orbs), 322170)
            self.assertEqual(doc.value("orbs"), start)
            doc.change("orbs", "add", 1000)
            doc.save(self.dir / "bk")
            self.assertEqual(self.again(doc), {"orbs": start + 1000})
            self.assertIn("<k>GS_3</k><d><k>14</k><s>1</s>", gc.open_plain(doc.path, doc.game).codec.xml)

    def test_buckshot_numbers(self) -> None:
        data = godot()
        doc = self.open(data, 2835570)
        self.assertEqual({k: doc.value(k) for k in doc.fields}, {"shots": 54, "cash": 70000.0})
        doc.set_value("shots", 60)
        doc.save(self.dir / "bk")
        self.assertEqual(doc.path.read_bytes(), data.replace(struct.pack("<i", 54), struct.pack("<i", 60)))

    def test_farming_money(self) -> None:
        xml = b'<?xml version="1.0"?>\n<careerSavegame>\n  <money>500</money>\n  <name>A</name>\n</careerSavegame>\n'
        doc = self.open(xml, 447020)
        doc.set_value("money", 777)
        doc.save(self.dir / "bk")
        self.assertEqual(doc.path.read_bytes(), xml.replace(b"500", b"777"))

    def test_limits_undo_and_changed_on_disk(self) -> None:
        data = geometry()
        doc = self.open(data, 322170)
        for bad in (-1, 1_000_001):
            with self.assertRaises(save_editor.EditorError):
                doc.set_value("orbs", bad)
        doc.set_value("orbs", 5)
        self.assertEqual(gc.describe_changes(doc, DEFS, "de"), "• Mana-Orbs: 49 → 5")
        doc.set_value("orbs", 49)
        self.assertFalse(doc.dirty)
        doc.set_value("orbs", 50)
        doc.save(self.dir / "bk", appid=322170)
        self.assertIsNotNone(save_editor.restore_last(self.dir / "bk", doc.path, 322170))
        self.assertEqual(doc.path.read_bytes(), data)
        doc.set_value("orbs", 51)
        with self.assertRaises(save_editor.ChangedOnDisk):
            doc.save(self.dir / "bk")
        free = self.open(data, 322170, cheats_clamp=False)
        self.assertEqual(free.set_value("orbs", 5_000_000), 5_000_000)

    def test_failed_check_puts_the_old_save_back(self) -> None:
        data = geometry()
        doc = self.open(data, 322170)
        doc.set_value("orbs", 50)
        with mock.patch.object(gc, "make_codec", side_effect=ValueError("x")):
            with self.assertRaisesRegex(save_editor.EditorError, "verify"):
                doc.save(self.dir / "bk")
        self.assertEqual(doc.path.read_bytes(), data)

    def test_bytes_codec(self) -> None:
        game = {"name": "B", "appids": [1], "codec": "bytes", "files": ["b.dat"], "fields": [
            {"id": "a", "label": "A", "ref": {"after": "ceeb2087", "type": "u32"}, "max": 999}]}
        p = self.dir / "b.dat"
        raw = b"\0" * 8 + bytes.fromhex("ceeb2087") + struct.pack("<I", 162) + b"end"
        p.write_bytes(zlib.compress(raw))
        doc = gc.open_plain(p, game)
        self.assertEqual(doc.value("a"), 162)
        doc.set_value("a", 900)
        doc.save(self.dir / "bk")
        self.assertEqual(zlib.decompress(p.read_bytes()), raw.replace(struct.pack("<I", 162), struct.pack("<I", 900)))

    def test_import_backs_up_and_refuses_archives(self) -> None:
        old, new = self.dir / "save1.dat", self.dir / "done.dat"
        old.write_bytes(b"old")
        new.write_bytes(b"new")
        self.assertTrue(gc.import_file(new, old, backup_root=self.dir / "bk", appid=203160).exists())
        self.assertEqual(old.read_bytes(), b"new")
        new.write_bytes(b"PK\3\4")
        for source in (new, old):
            with self.assertRaises(save_editor.EditorError):
                gc.import_file(source, old)
        save_editor.restore_last(self.dir / "bk", old, 203160)
        self.assertEqual(old.read_bytes(), b"old")

    def test_shared_saves_give_the_same_result_as_the_flutter_app(self) -> None:
        shared = json.loads(SHARED.read_text("utf-8"))
        for case in shared["saves"]:
            doc = self.open(base64.b64decode(case["data"]), case["appid"], case["file"])
            self.assertEqual(run_case(doc), {k: case[k] for k in ("values", "after", "sha256", "text")}, case["name"])
        for lang, group, value, text in shared["numbers"]:
            self.assertEqual(gc.format_number(value, lang, group), text)

    def test_file_names_and_labels(self) -> None:
        g = DEFS.game(227300)
        p = "C:\\Docs\\Euro Truck Simulator 2\\profiles\\426F62\\save\\autosave\\game.sii"
        self.assertTrue(gc.file_matches(p, g["files"]))
        self.assertFalse(gc.file_matches(p.replace("game.sii", "info.sii"), g["files"]))
        self.assertEqual(gc.slot_label(g, Path(p.replace("\\", "/"))), "Bob · autosave")


# ---------------------------------------------------------------- mods from their own repository

class Answer(io.BytesIO):
    headers: dict = {}

    def __init__(self, data: bytes, url: str = "https://release-assets.githubusercontent.com/x"):
        super().__init__(data)
        self._url = url

    def geturl(self) -> str:
        return self._url


class ModTests(Files):
    MOD = DEFS.game(2835570)["mods"][0]
    EXE = b"MZ setup"

    def release(self, digest: str = "") -> dict:
        name = "buckshot-roulette-modmenu-v1.8.0-setup.exe"
        base = "https://github.com/Rheinwolf/buckshot-roulette-modmenu/releases/download/v1.8.0/"
        return {"tag_name": "v1.8.0", "html_url": "https://github.com/x", "assets": [
            {"name": name.replace("-setup.exe", ".zip"), "browser_download_url": base + "a.zip", "digest": "sha256:" + "0" * 64},
            {"name": name, "browser_download_url": base + name, "digest": digest}]}

    def good(self) -> game_mods.ModRelease:
        return game_mods.parse_release(self.MOD, self.release("sha256:" + hashlib.sha256(self.EXE).hexdigest()))

    def game(self) -> Path:
        folder = self.dir / "Buckshot Roulette" / "Buckshot Roulette_windows"
        folder.mkdir(parents=True)
        (folder / "Buckshot Roulette.exe").write_bytes(b"")
        return folder

    def test_release_needs_the_setup_and_a_checksum(self) -> None:
        self.assertEqual(self.good().version, "1.8.0")
        with self.assertRaises(ValueError):
            game_mods.parse_release(self.MOD, self.release())
        with self.assertRaises(ValueError):
            game_mods.parse_release(self.MOD, {"tag_name": "v2", "assets": []})

    def test_only_own_repositories_and_safe_paths(self) -> None:
        for change in ({"repo": "someone/buckshot"}, {"repo": "Rheinwolf/../x"}, {"file": "../x"}, {"file": "C:/x"},
                       {"asset": "a.bat"}, {"install": ["--install"]}):
            self.assertTrue(game_mods.check_mod({**self.MOD, **change}), change)

    def test_folder_and_version(self) -> None:
        folder = self.game()
        self.assertEqual(game_mods.game_folder(self.MOD, self.dir / "Buckshot Roulette"), folder)
        self.assertIsNone(game_mods.game_folder(self.MOD, self.dir / "nothing"))
        self.assertEqual(game_mods.installed_version(self.MOD, folder), "")
        (folder / "mods").mkdir()
        (folder / self.MOD["file"]).write_text('extends Node\nconst VERSION := "1.7.1"\n', "utf-8")
        self.assertEqual(game_mods.installed_version(self.MOD, folder), "1.7.1")
        self.assertTrue(game_mods.has_update("1.7.1", "1.8.0"))
        self.assertFalse(game_mods.has_update("1.8.0", "1.8.0"))

    def test_install_checks_the_file_and_runs_it_without_a_window(self) -> None:
        folder, calls = self.game(), []

        def runner(cmd, **kw):
            calls.append(cmd)
            self.assertEqual(Path(cmd[0]).read_bytes(), self.EXE)
            target = folder / self.MOD["file"]
            if "--install" in cmd:
                target.parent.mkdir(exist_ok=True)
                target.write_text('const VERSION := "1.8.0"', "utf-8")
            else:
                target.unlink()
            return subprocess.CompletedProcess(cmd, 0, b"", b"")

        def run(**kw):
            return game_mods.run_setup(self.MOD, self.good(), folder, runner=runner, platform="win32",
                                       **{"opener": lambda *a, **k: Answer(self.EXE), **kw})
        self.assertEqual(run(), "1.8.0")
        self.assertEqual(calls[0][1:], ["--install", "--path", str(folder)])
        self.assertFalse(Path(calls[0][0]).exists())
        self.assertEqual(run(remove=True), "")
        for opener in (lambda *a, **k: Answer(b"tampered"), lambda *a, **k: Answer(self.EXE, "https://evil.example/x")):
            with self.assertRaises(game_mods.ModError) as ctx:
                run(opener=opener)
            self.assertEqual(ctx.exception.code, "download")
        self.assertEqual(len(calls), 2)

    def test_install_errors(self) -> None:
        folder = self.game()

        def code(**kw):
            args = {"folder": folder, "platform": "win32", "opener": lambda *a, **k: Answer(self.EXE),
                    "runner": lambda c, **k: subprocess.CompletedProcess(c, 1, b"Game folder: x\nError: no access\n", b""),
                    **kw}
            with self.assertRaises(game_mods.ModError) as ctx:
                game_mods.run_setup(self.MOD, self.good(), args.pop("folder"), **args)
            return ctx.exception.code, ctx.exception.detail
        self.assertEqual(code(), ("setup", "Error: no access"))
        self.assertEqual(code(platform="linux")[0], "windows")
        self.assertEqual(code(folder=self.dir)[0], "no_game")
        self.assertEqual(code(runner=lambda c, **k: subprocess.CompletedProcess(c, 0, b"", b""))[0], "setup")


# ---------------------------------------------------------------- the window

class WindowTests(unittest.TestCase):
    def test_edit_save_undo_and_lock(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import time
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import cheat_window, savegames
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.library import Game
        from steam_idle.debug_log import get_logger
        orig, dlog = cfg.DATA_DIR, get_logger()
        level, log_path = dlog.level, dlog.path
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            cfg.set_data_dir(tmp / "data")
            try:
                save_settings(Settings(language="de", debug_log_level="off", steam_path="__nonexistent__",
                                       savegame_ludusavi=False), cfg.CONFIG_FILE)
                remote = tmp / "gd"
                remote.mkdir()
                (remote / "CCGameManager.dat").write_bytes(geometry())
                save = savegames.SaveSet(1, 322170, remote, name="Geometry Dash")
                locked = savegames.SaveSet(1, 730, remote, name="CS2")
                root = tk.Tk()
                apply_theme(root)
                app = App(root)
                try:
                    app.games = [Game(322170, "Geometry Dash"), Game(2835570, "Buckshot Roulette")]
                    app._savetab_scanned, app._savetab_saves = True, [save]
                    asked = []
                    with mock.patch.object(cheat_window.messagebox, "askyesno", lambda *a, **k: asked.append(a[1]) or True), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(cheat_window.game_mods, "fetch_latest", side_effect=OSError("offline")), \
                            mock.patch.object(cheat_window.play_detect, "running_appids", lambda: set()):
                        app._open_save_editor(root, save)          # the plain view comes first
                        win = app._open_cheats(322170, save)
                        root.update()
                        self.assertEqual(win.entries["orbs"].get(), "49")
                        self.assertEqual(win.tree.selection(), ("gd",))
                        win.entries["orbs"].set("abc")
                        win._typed("orbs")
                        self.assertIn("1.000.000", win.status.get())
                        win.entries["orbs"].set("1.000")
                        win._typed("orbs")
                        win._quick("orbs", {"op": "add", "value": 1000})
                        self.assertEqual(win.entries["orbs"].get(), "2.000")
                        with mock.patch.object(cheat_window.play_detect, "running_appids", lambda: {322170}):
                            self.assertFalse(win.save())
                        self.assertTrue(win.save())
                        self.assertIn("49 → 2.000", asked[-1])
                        self.assertEqual(gc.open_plain(remote / "CCGameManager.dat", DEFS.game(322170)).value("orbs"), 2000)
                        win.undo()
                        self.assertEqual(win.entries["orbs"].get(), "49")
                        win.codes_tree.selection_set("0")
                        win.codes_tree.event_generate("<Return>")
                        # every game can be shown
                        for row in list(win.rows):
                            win._open_game(row.game, row.appid)
                            root.update()
                        win.select(2835570)
                        end = time.monotonic() + 5
                        while time.monotonic() < end and 2835570 not in win.folders:
                            root.update()
                            time.sleep(0.02)
                        self.assertIn(2835570, win.folders)
                        self.assertIn("Spielordner", win.mod_vars["buckshot_modmenu"]["text"].get())
                        win._toggle_advanced()
                        win.v_opts["cheats_group_digits"].set(False)
                        win._options_changed()
                        self.assertFalse(cfg.load_settings().cheats_group_digits)
                        win.query.set("portal")
                        self.assertEqual({r.appid for r in win.rows}, {400, 620})
                        win.close()
                        self.assertFalse(win.alive())
                        # online games: the expert editor opens read-only
                        app._open_save_editor(root, locked)
                        root.update()
                        top = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        texts = []

                        def walk(w):
                            for c in w.winfo_children():
                                if "text" in c.keys():
                                    texts.append(str(c.cget("text")))
                                walk(c)
                        walk(top)
                        self.assertTrue(any(x.startswith("🔒") for x in texts))
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
            finally:
                cfg.set_data_dir(orig)
                dlog.configure(path=log_path, level=level)


if __name__ == "__main__":
    unittest.main()
