"""Savegame editor (v3.8.4): formats round-trip, types, backups/undo, search & replace, hex, GUI smoke test."""

from __future__ import annotations

import gzip
import json
import os
import plistlib
import sqlite3
import sys
import tempfile
import time
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import save_editor as se  # noqa: E402


def _entry(doc, key):
    return next(e for e in doc.entries() if e.key == key)


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.bk = self.dir / "bk"

    def tearDown(self) -> None:
        self.tmp.cleanup()


class JsonTests(Base):
    def test_only_edited_value_changes_layout_kept(self) -> None:
        text = '{\n  "player": {"hp": 10, "name": "B\\u00f6b", "pos":[1.5,2]},\n\t"gold": 99,\n  "tags": []\n}\n'
        p = self.dir / "save.json"
        p.write_text(text, encoding="utf-8")
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "json")
        self.assertEqual({e.path: e.kind for e in doc.entries() if e.editable},
                         {"player.hp": "int", "player.name": "str", "player.pos[0]": "float",
                          "player.pos[1]": "int", "gold": "int"})
        doc.set(_entry(doc, "gold"), "5000")
        doc.set(_entry(doc, "hp"), "250")
        doc.save()
        self.assertEqual(p.read_text(encoding="utf-8"), text.replace("99", "5000").replace("10,", "250,"))

    def test_keep_types_refuses_and_allows_when_off(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"hp": 10, "alive": true}')
        doc = se.open_file(p)
        with self.assertRaises(se.TypeMismatch):
            doc.set(_entry(doc, "hp"), "lots")
        with self.assertRaises(se.TypeMismatch):
            doc.set(_entry(doc, "alive"), "1", "int")
        doc.set(_entry(doc, "alive"), "no")
        doc.options.keep_types = False
        doc.set(_entry(doc, "hp"), "lots")
        doc.save()
        self.assertEqual(json.loads(p.read_text()), {"hp": "lots", "alive": False})

    def test_reindent_option(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"a": {"b": 1}}')
        doc = se.open_file(p, se.Options(json_indent="2"))
        doc.set(_entry(doc, "b"), "2")
        doc.save()
        self.assertEqual(p.read_text(), '{\n  "a": {\n    "b": 2\n  }\n}')

    def test_spans_cover_every_scalar(self) -> None:
        text = '[{"k": "a\\"b"}, -1.5e3, null, [true, false]]'
        spans = se.json_spans(text)
        self.assertEqual(text[slice(*spans[(0, "k")])], '"a\\"b"')
        self.assertEqual(text[slice(*spans[(1,)])], "-1.5e3")
        self.assertEqual(text[slice(*spans[(3, 1)])], "false")


class IniXmlTextTests(Base):
    def test_ini_keeps_comments_spacing_quotes_and_bool_spelling(self) -> None:
        p = self.dir / "settings.cfg"
        p.write_bytes(b'; comment\r\n[Graphics]\r\nWidth = 1920\r\nFullscreen=True\r\n\r\n[Player]\r\nName: "Hans"\r\n')
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "ini")
        self.assertEqual([(e.path, e.kind) for e in doc.entries()],
                         [("[Graphics] Width", "int"), ("[Graphics] Fullscreen", "bool"), ("[Player] Name", "str")])
        doc.set(_entry(doc, "Width"), "2560")
        doc.set(_entry(doc, "Fullscreen"), "false")
        doc.set(_entry(doc, "Name"), "Tobi")
        doc.save()
        self.assertEqual(p.read_bytes(),
                         b'; comment\r\n[Graphics]\r\nWidth = 2560\r\nFullscreen=False\r\n\r\n[Player]\r\nName: "Tobi"\r\n')

    def test_unity_linux_prefs_xml_spliced_byte_for_byte(self) -> None:
        text = ('<?xml version="1.0" encoding="UTF-8"?>\n<unity_prefs version_major="1">\n  <!-- keep -->\n'
                '  <pref name="score" type="int">42</pref>\n  <pref name="vol" type=\'float\'>0.5</pref>\n  <empty/>\n'
                '</unity_prefs>\n')
        p = self.dir / "prefs"
        p.write_text(text)
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "xml")
        score = next(e for e in doc.entries() if e.path == "unity_prefs/pref[score]")
        self.assertEqual((score.kind, score.value), ("int", 42))
        doc.set(score, "1000")
        doc.set(next(e for e in doc.entries() if e.path == "unity_prefs@version_major"), "2")
        self.assertFalse(any(e.path == "unity_prefs/empty" for e in doc.entries()))
        doc.save()
        self.assertEqual(p.read_text(), text.replace(">42<", ">1000<").replace('major="1"', 'major="2"'))

    def test_text_lines(self) -> None:
        p = self.dir / "notes.txt"
        p.write_text("level=3 hero\nsecond\n")
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "text")
        doc.set(doc.entries()[1], "changed")
        doc.save()
        self.assertEqual(p.read_text(), "level=3 hero\nchanged\n")


class BinaryFormatTests(Base):
    def test_plist_binary_stays_binary(self) -> None:
        p = self.dir / "x.plist"
        p.write_bytes(plistlib.dumps({"lvl": 3, "blob": b"\x01\x02"}, fmt=plistlib.FMT_BINARY))
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "plist")
        doc.set(_entry(doc, "lvl"), "7")
        doc.set(_entry(doc, "blob"), "ff 00")
        doc.save()
        self.assertTrue(p.read_bytes().startswith(b"bplist00"))
        self.assertEqual(plistlib.loads(p.read_bytes()), {"lvl": 7, "blob": b"\xff\x00"})

    def test_sqlite_updates_in_place(self) -> None:
        p = self.dir / "save.db"
        con = sqlite3.connect(p)
        con.execute("create table inv(item text, n int)")
        con.executemany("insert into inv values(?, ?)", [("sword", 1), ("potion", 5)])
        con.commit()
        con.close()
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "sqlite")
        cell = next(e for e in doc.entries() if e.path == "inv[2].n")
        doc.set(cell, "99")
        made = doc.save(self.bk, appid=10)
        self.assertTrue(made.is_file())
        con = sqlite3.connect(p)
        try:  # close it: Windows cannot delete the temp folder while the file is open
            rows = con.execute("select item, n from inv order by rowid").fetchall()
        finally:
            con.close()
        self.assertEqual(rows, [("sword", 1), ("potion", 99)])

    def test_gzip_and_zlib_repacked(self) -> None:
        for name, pack, unpack in (("g.sav", lambda b: gzip.compress(b), gzip.decompress),
                                   ("z.sav", zlib.compress, zlib.decompress)):
            p = self.dir / name
            p.write_bytes(pack(b'{"coins": 1}'))
            doc = se.open_file(p)
            self.assertEqual((doc.fmt, doc.wrap), ("json", name[0] == "g" and "gzip" or "zlib"))
            doc.set(doc.entries()[0], "2")
            doc.save()
            self.assertEqual(json.loads(unpack(p.read_bytes())), {"coins": 2})

    def test_hex_search_and_patch(self) -> None:
        p = self.dir / "b.bin"
        p.write_bytes(b"\x00\x01" + (1000).to_bytes(4, "little") + b"HERO\x00\xff")
        doc = se.open_file(p)
        self.assertEqual(doc.fmt, "hex")
        hits = se.hex_search(doc, "1000")
        self.assertIn((2, "int32", (1000).to_bytes(4, "little")), hits)
        self.assertEqual(se.hex_search(doc, "HERO", "utf8"), [(6, "utf8", b"HERO")])
        se.hex_replace(doc, 2, "int32", "9999")
        with self.assertRaises(se.EditorError):
            doc.patch(len(doc.data), b"\x00")
        doc.save()
        self.assertEqual(p.read_bytes()[2:6], (9999).to_bytes(4, "little"))
        big = se.encode_needle("1.5", "float", "big")
        self.assertEqual(big, [("float", b"\x3f\xc0\x00\x00")])

    def test_compare_snapshots(self) -> None:
        self.assertEqual(se.compare_snapshots(b"\x00\x05\x07", b"\x00\x06\x07"), [(1, 5, 6)])

    def test_detection(self) -> None:
        cases = {"a.dat": (b'{"x": 1}', "json"), "b": (b"[S]\nk=v\n", "ini"), "c.bin": (b"\x00\x01\x02", "hex"),
                 "d.sav": (b"<root><a>1</a></root>", "xml"), "e.txt": (b"hello", "text")}
        for name, (data, fmt) in cases.items():
            self.assertEqual(se.detect_format(Path(name), data), fmt, name)
        self.assertEqual(se.detect_format(Path("x.sav"), b"anything", se.Options(format_map="sav=hex")), "hex")
        self.assertEqual(se.parse_format_map("sav=json; .DAT = hex; bad=nope"), {".sav": "json", ".dat": "hex"})


class RegistryTests(Base):
    class FakeReg:
        def __init__(self):
            self.data = {("HKEY_CURRENT_USER\\Software\\Studio\\Game", "score_h123"): (se.REG_DWORD, 5),
                         ("HKEY_CURRENT_USER\\Software\\Studio\\Game", "name_h9"): (se.REG_BINARY, b"Hero\x00"),
                         ("HKEY_CURRENT_USER\\Software\\Studio\\Game", "blob"): (se.REG_BINARY, b"\x01\x02")}

        def values(self, key, depth=4):
            return [se.RegValue(k, n, t, d) for (k, n), (t, d) in self.data.items() if k.startswith(key)]

        def set(self, v):
            self.data[(v.key, v.name)] = (v.type, v.data)

    def test_unity_playerprefs_strings_and_ints(self) -> None:
        reg = self.FakeReg()
        doc = se.open_registry("HKEY_CURRENT_USER\\Software\\Studio\\Game", backend=reg)
        kinds = {e.key: (e.kind, e.value) for e in doc.entries()}
        self.assertEqual(kinds["name_h9"], ("str", "Hero"))
        self.assertEqual(kinds["blob"], ("bytes", b"\x01\x02"))
        doc.set(_entry(doc, "name_h9"), "Legend")
        doc.set(_entry(doc, "score_h123"), "-1")
        made = doc.save(self.bk, appid=3)
        key = "HKEY_CURRENT_USER\\Software\\Studio\\Game"
        self.assertEqual(reg.data[(key, "name_h9")], (se.REG_BINARY, b"Legend\x00"))
        self.assertEqual(reg.data[(key, "score_h123")], (se.REG_DWORD, 0xFFFFFFFF))
        self.assertIn("Windows Registry Editor", made.read_bytes().decode("utf-16"))


class BackupSearchTests(Base):
    def test_backup_undo_and_prune(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"v": 0}')
        for i in range(1, 5):
            doc = se.open_file(p, se.Options(backup_keep=3))
            doc.set(doc.entries()[0], str(i))
            doc.save(self.bk, appid=7, now=1_800_000_000 + i)
        self.assertEqual(len(se.list_edit_backups(self.bk, 7)), 3)
        self.assertEqual(json.loads(p.read_text()), {"v": 4})
        se.restore_last(self.bk, p, 7)
        self.assertEqual(json.loads(p.read_text()), {"v": 3})

    def test_changed_on_disk_stops(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"v": 0}')
        doc = se.open_file(p)
        doc.set(doc.entries()[0], "1")
        p.write_text('{"v": 5}')
        with self.assertRaises(se.ChangedOnDisk):
            doc.save(self.bk)
        self.assertEqual(json.loads(p.read_text()), {"v": 5})

    def test_readonly_when_too_big(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"v": "' + "x" * (1024 * 1024 + 10) + '"}')
        doc = se.open_file(p, se.Options(max_mb=1))
        self.assertTrue(doc.readonly)
        with self.assertRaises(se.EditorError):
            doc.set(doc.entries()[0], "y")

    def test_search_and_replace_all(self) -> None:
        p = self.dir / "s.json"
        p.write_text('{"name": "Bob", "friend": "bobby", "hp": 10}')
        doc = se.open_file(p)
        self.assertEqual(len(se.search(doc.entries(), "bob")), 2)
        self.assertEqual(len(se.search(doc.entries(), "bob", se.Options(case=True))), 1)
        self.assertEqual(len(se.search(doc.entries(), "Bob", se.Options(whole=True, case=True))), 1)
        self.assertEqual(len(se.search(doc.entries(), r"^h", se.Options(regex=True, values=False))), 1)
        n, errors = se.replace_all(doc, "bob", "Ann")
        self.assertEqual((n, errors), (2, []))
        self.assertEqual(json.loads(doc.dumps()), {"name": "Ann", "friend": "Annby", "hp": 10})
        n, errors = se.replace_all(doc, "10", "x")
        self.assertEqual(n, 0)
        self.assertEqual(len(errors), 1)

    def test_options_from_settings_and_defaults(self) -> None:
        from steam_idle.config import Settings
        s = Settings()
        o = se.options_from(s)
        self.assertTrue(o.backup and o.confirm and o.keep_types and o.check_changed)
        self.assertEqual((o.backup_keep, o.max_mb, o.json_indent, o.endian), (20, 64, "auto", "little"))
        s.save_editor_json_indent, s.save_editor_hex_width, s.save_editor_format_map = "7", "999", "sav = json"
        o = se.options_from(s)
        self.assertEqual((o.json_indent, o.hex_width, o.format_map), ("auto", 64, "sav=json"))

    def test_list_files_of_a_saveset(self) -> None:
        from steam_idle import ludusavi, savegames
        cloud = self.dir / "remote"
        (cloud / "sub").mkdir(parents=True)
        (cloud / "slot1.json").write_text("{}")
        (cloud / "sub" / "opts.ini").write_text("[a]\nb=1\n")
        extra = self.dir / "AppData" / "Game"
        extra.mkdir(parents=True)
        (extra / "data.sav").write_bytes(b"\x00\x01")
        save = savegames.SaveSet(1, 10, cloud, name="Game",
                                 locations=[ludusavi.Location(str(extra), "<winAppData>/Game", "dir")])
        files = se.list_files(save)
        self.assertEqual([(f.root, f.rel, f.fmt) for f in files],
                         [("Steam Cloud", "slot1.json", "json"), ("Steam Cloud", "sub/opts.ini", "ini"),
                          ("<winAppData>/Game", "data.sav", "hex")])

    def test_base64_hint(self) -> None:
        import base64
        self.assertEqual(se.b64_view(base64.b64encode(b'{"gold": 5}').decode()), '{"gold": 5}')
        self.assertIsNone(se.b64_view("hello"))


class SaveEditorGuiTests(unittest.TestCase):
    def test_window_opens_file_edits_and_saves(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        try:
            import tkinter as tk
        except ImportError:
            self.skipTest("no tkinter")
        from unittest import mock
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle import savegames
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        orig = cfg.DATA_DIR
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                remote = Path(tmp) / "remote"
                remote.mkdir()
                slot = remote / "slot.json"
                slot.write_text('{"gold": 1}')
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    with mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showwarning", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_save_editor(root, savegames.SaveSet(1, 4242, remote, name="Game"))
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def walk(widget):
                            for child in widget.winfo_children():
                                yield child
                                yield from walk(child)
                        root.update()
                        trees = [w for w in walk(win) if w.winfo_class() == "Treeview"]
                        files_tree, entries_tree = trees
                        leaf = [c for g in files_tree.get_children() for c in files_tree.get_children(g)]
                        self.assertEqual(len(leaf), 1)
                        files_tree.selection_set(leaf[0])
                        root.update()
                        end = time.monotonic() + 3
                        while time.monotonic() < end and not entries_tree.get_children():
                            root.update()
                        self.assertEqual(entries_tree.item("0")["values"][0], "gold")
                        buttons = {str(w.cget("text")): w for w in walk(win) if w.winfo_class() == "TButton"}
                        # change through the document the window holds, then press Save
                        entries_tree.selection_set("0")
                        entries_tree.sed_edit()
                        root.update()
                        dlg = [w for w in win.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        entry = [w for w in walk(dlg) if w.winfo_class() == "TEntry"][0]
                        entry.delete(0, "end")
                        entry.insert(0, "777")
                        [b for b in walk(dlg) if b.winfo_class() == "TButton" and b.cget("text") == "OK"][0].invoke()
                        root.update()
                        buttons[app.t("sed_save_btn")].invoke()
                        root.update()
                        self.assertEqual(json.loads(slot.read_text()), {"gold": 777})
                        backups = se.list_edit_backups(Path(tmp) / "savegames" / "editor", 4242)
                        self.assertEqual(len(backups), 1)
                        win.destroy()
                finally:
                    root.destroy()
        finally:
            cfg.set_data_dir(orig)


if __name__ == "__main__":
    unittest.main()
