"""Savegames in the Qt window: list, backups, options, editor and cheat menu. Every save here is made up."""
import importlib.util
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import ludusavi, save_editor as se, save_tools, savegames
from steam_idle.config import Settings
from steam_idle.i18n import Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
FARM = "<careerSavegame><statistics><money>1000</money></statistics></careerSavegame>"


class Manifest:
    """A Ludusavi database that needs no download."""
    count, fetched, path = 0, 0.0, Path("x")

    def due(self): return False
    def update(self, *_a, **_k): raise OSError("offline")
    def get(self, _appid): return None
    def by_title(self, *_names, folders=()): return None


def make_steam(root: Path) -> Path:
    """A Steam folder with two games of account 7."""
    for appid, name, text in ((100, "slot.json", json.dumps({"gold": 5, "name": "Tobi", "hard": False})),
                              (447020, "savegame1/careerSavegame.xml", FARM)):
        file = root / "userdata" / "7" / str(appid) / "remote" / name
        file.parent.mkdir(parents=True)
        file.write_text(text, encoding="utf-8")
    (root / "userdata" / "7" / "100" / "remote" / "raw.dat").write_bytes(bytes(range(256)) + b"\x39\x05\x00\x00")
    return root


class ToolsTest(unittest.TestCase):
    """The part without a window."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam = make_steam(self.root / "steam")
        self.s = Settings(language="en", savegame_dir=str(self.root / "zips"), steam_id=str(savegames.STEAMID64_BASE + 7))
        self.lines = []
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None,
                                      games=[SimpleNamespace(appid=100, name="Alpha")], ludusavi_manifest=Manifest)
        self.tools = save_tools.SaveTools(self.engine)
        for name, value in (("find_steam_folder", lambda _p: self.steam), ("library_folders", lambda _p: [self.steam])):
            p = mock.patch.object(save_tools, name, value)
            p.start()
            self.addCleanup(p.stop)

    def test_find_back_up_restore(self):
        found = self.tools.find()
        self.assertEqual({s.appid: s.name for s in found.saves}, {100: "Alpha", 447020: "App 447020"})
        self.assertTrue(any("offline" in line for line in self.lines))      # no database, the cloud saves are there anyway
        run = self.tools.back_up(found.saves)
        self.assertEqual((run.done, run.problems), (2, []))
        backup = next(b for b in self.tools.find().backups if b.appid == 100)
        file = self.steam / "userdata/7/100/remote/slot.json"
        file.write_text("{}", encoding="utf-8")
        self.assertEqual(self.tools.target_account(backup, found.saves), 7)
        ok, text = self.tools.restore(backup, 7)
        self.assertTrue(ok, text)
        self.assertEqual(json.loads(file.read_text(encoding="utf-8"))["gold"], 5)

    def test_safety_brake_and_missing_steam(self):
        self.s.savegame_ludusavi_max_files = 1
        run = self.tools.back_up(self.tools.find().saves)
        self.assertEqual((run.done, len(run.problems)), (1, 1))
        with mock.patch.object(save_tools, "find_steam_folder", lambda _p: None), self.assertRaises(save_tools.NoSteam):
            self.tools.find()

    def test_places(self):
        save = next(s for s in self.tools.find().saves if s.appid == 100)
        self.assertEqual(save_tools.folder_of(save), save.path)
        gone = savegames.SaveSet(0, 1, None, locations=[ludusavi.Location(str(self.root / "nope"), "", "dir")])
        self.assertIsNone(save_tools.folder_of(gone))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class SavesPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import cheat_dialog, save_editor_dialog, saves_page, window as qw
        self.cd, self.ed, self.sp = cheat_dialog, save_editor_dialog, saves_page
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam = make_steam(self.root / "steam")
        self.asked, self.answer, self.said = [], True, []

        def ask(_win, text, _title=""):
            self.asked.append(text)
            return self.answer

        def at_once(_owner, work, done):
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001
                value = exc
            done(value)

        patches = [mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                   mock.patch.object(qw, "save_settings", lambda _s: None),
                   mock.patch.object(save_tools, "library_folders", lambda _p: [self.steam]),
                   mock.patch.object(saves_page, "steam_is_running", lambda: False),
                   mock.patch.object(cheat_dialog.play_detect, "running_appids", lambda: set(self.running))]
        for module in (save_tools, cheat_dialog, save_editor_dialog):
            patches.append(mock.patch.object(module, "find_steam_folder", lambda _p: self.steam))
        for module in (saves_page, cheat_dialog):
            patches.append(mock.patch.object(module, "in_background", at_once))
        for module in (saves_page, cheat_dialog, save_editor_dialog):
            patches.append(mock.patch.object(module, "ask", ask))
        for module in (saves_page, save_editor_dialog):
            patches.append(mock.patch.object(module, "tell", lambda _w, text, **_k: self.said.append(text)))
        for p in patches:
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.running = set()
        self.s = Settings(language="en", savegame_dir=str(self.root / "zips"),
                          steam_id=str(savegames.STEAMID64_BASE + 7))
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 820)
        self.win.live.engine.games = [SimpleNamespace(appid=100, name="Alpha"), SimpleNamespace(appid=200, name="Beta")]
        self.win.live.engine.ludusavi_manifest = Manifest
        self.page = self.win.saves
        self.win.show()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def show(self):
        self.win.switchTo(self.page)
        self.spin()

    def appids(self):
        return [r.appid for r in self.page.games.model.rows()]

    def dialog(self, cls, *args):
        dialog = cls(self.win, *args)
        self.addCleanup(lambda: dialog.closed or dialog.done(0))
        dialog.show()
        self.spin()
        return dialog

    # -- the page -----------------------------------------------------------------------------------------------
    def test_first_visit_searches_and_options_filter(self):
        self.show()
        self.assertEqual(self.appids(), [100, 447020, 200])
        self.assertIn("447020", str(self.appids()))
        self.page.panel.change("savetab_show", "with")
        self.assertEqual(self.appids(), [100, 447020])
        self.page.panel.change("savetab_extra", False)
        self.assertEqual(self.appids(), [100])
        self.page.panel.change("savetab_show", "without")
        self.assertEqual(self.appids(), [200])
        self.page.panel.change("savetab_show", "all")
        self.page.search.setText("bet")
        self.assertEqual(self.appids(), [200])
        self.page.act("edit")                       # the only hit, but there is no save
        self.assertIn("Beta", self.page.status.text())

    def test_no_search_before_it_is_wanted(self):
        self.s.savetab_autoscan = False
        self.show()
        self.assertIsNone(self.page.found)
        self.assertEqual(self.appids(), [100, 200])
        self.page.scan()
        self.assertEqual(len(self.page.found.saves), 2)

    def test_backup_and_restore(self):
        self.show()
        self.page.back_up_all()
        self.assertEqual(len(self.page.found.backups), 2)
        self.assertIn("2", self.said[-1])
        file = self.steam / "userdata/7/100/remote/slot.json"
        file.write_text("{}", encoding="utf-8")
        self.page.set_tab(self.sp.BACKUPS)
        self.page.restore()                         # nothing chosen
        self.assertEqual(self.asked, [])
        backup = next(b for b in self.page.backups.model.rows() if b.appid == 100)
        self.answer = False
        self.page.restore(backup)
        self.assertEqual(file.read_text(encoding="utf-8"), "{}")
        self.answer = True
        self.page.restore(backup)
        self.assertIn("gold", file.read_text(encoding="utf-8"))
        self.assertIn(savegames.TAG_BEFORE_RESTORE, [b.tag for b in self.page.found.backups])

    def test_panel_shows_defaults_and_cleans_input(self):
        panel, s = self.page.panel, self.s
        self.assertEqual(panel.value("savegame_ludusavi_url"), ludusavi.MANIFEST_URL)
        panel.change("savegame_ludusavi_url", "http://example.org/x")
        self.assertEqual(s.savegame_ludusavi_url, "")
        panel.change("savegame_ludusavi_extra_roots", " D:/A ; ;E:/B")
        self.assertEqual(s.savegame_ludusavi_extra_roots, ["D:/A", "E:/B"])
        self.assertEqual(panel.lines["savegame_ludusavi_extra_roots"].text(), "D:/A; E:/B")
        panel.change("savegame_dir", "")
        self.assertEqual(s.savegame_dir, "")
        self.assertTrue(panel.lines["savegame_dir"].text().endswith("savegames"))

    def test_menu_of_the_overview_opens_the_right_editor(self):
        opened = []
        with mock.patch.object(self.sp, "SaveEditorDialog", lambda _w, save, *_a: opened.append(save.appid) or
                               SimpleNamespace(exec=lambda: 0)), \
                mock.patch.object(type(self.win), "open_cheats", lambda _w, appid=0: opened.append(-appid)):
            self.win.open_saves(100, True)
            self.win.open_saves(447020, True)       # a game the plain view knows
            self.s.cheats_prefer = False
            self.win.open_saves(447020, True)
        self.assertEqual(opened, [100, -447020, 447020])
        self.assertEqual(self.appids(), [447020])

    # -- registry and games that are not from Steam (v4.9.4) -----------------------------------------------------
    def own_dialog(self, name="", folder=""):
        from steam_idle import nonsteam
        from steam_idle.qt_ui import own_games_dialog as og
        d = og.OwnGameDialog(self.win, nonsteam.OwnGame(name, folder=folder))
        self.addCleanup(d.done, 0)
        return og, d

    def test_own_game_from_the_form_to_the_restore(self):
        file = self.root / "Mine" / "slot.sav"
        file.parent.mkdir()
        file.write_text("then", encoding="utf-8")
        og, form = self.own_dialog()
        self.assertFalse(form.validate())                       # no name
        form.name.setText("Mine")
        form._add(str(Path.home()))
        self.assertFalse(form.validate())                       # the whole home folder
        self.assertIn(str(Path.home()), form.problem.text())
        form.paths.setPlainText(f'"{file.parent}"\n\n')
        self.assertTrue(form.validate())
        self.show()
        with mock.patch.object(og, "OwnGameDialog", lambda _w, _g: SimpleNamespace(exec=lambda: 1, game=form.game)):
            manage = self.dialog(og.OwnGamesDialog, self.page.scan)
            manage.edit()
        self.assertEqual([g["name"] for g in manage.table.model.rows()], ["Mine"])
        row = next(r for r in self.page.games.model.rows() if r.nonsteam)
        self.assertIn("(not from Steam)", self.page._game_name(row))
        texts = [a.text() for a in self.page.row_menu(row).actions()]
        self.assertIn(self.win.t("nst_places_btn"), texts)
        self.page.panel.change("savetab_show", "nonsteam")
        self.assertEqual(self.appids(), [row.appid])
        self.page.act("backup", row)
        file.write_text("now", encoding="utf-8")
        self.s.steam_id = ""                                    # nobody has to be signed in for this one
        self.page.restore(next(b for b in self.page.found.backups if b.name == "Mine"))
        self.assertEqual(file.read_text(encoding="utf-8"), "then", self.said)
        self.page.focus(row.appid)
        self.assertEqual(self.appids(), [row.appid])
        manage.table.table.selectRow(0)
        with mock.patch.object(og, "ask", lambda *_a: True):
            manage.remove()
        self.assertEqual(self.s.savegame_own_games, [])
        self.assertEqual(file.read_text(encoding="utf-8"), "then")

    def test_the_question_names_the_registry_keys(self):
        self.show()
        self.page.back_up_all()
        backup = next(b for b in self.page.found.backups if b.appid == 100)
        self.answer = False
        keys = [f"HKEY_CURRENT_USER\\Software\\X{i}" for i in range(8)]
        with mock.patch.object(self.page.tools, "registry_keys", lambda *_a: keys):
            self.page.restore(backup)
            self.s.savegame_registry_mode = "exact"
            self.page.restore(backup)
        self.assertIn(keys[5], self.asked[0])
        self.assertIn("(+2)", self.asked[0])
        self.assertNotIn("removed", self.asked[0])
        self.assertIn("removed", self.asked[1])

    def test_new_options(self):
        panel, s = self.page.panel, self.s
        searched = []
        panel.searched.connect(lambda: searched.append(1))
        panel.change("savegame_registry_mode", "exact")
        panel.change("savegame_registry_max_kb", 5)
        self.assertEqual(searched, [])
        panel.change("savegame_nonsteam_folders", "D:/A; E:/B")
        panel.change("savegame_nonsteam_match", "name")
        self.assertEqual((s.savegame_nonsteam_folders, len(searched)), (["D:/A", "E:/B"], 2))
        self.assertEqual(panel.lines["savegame_nonsteam_folders"].text(), "D:/A; E:/B")
        save = savegames.SaveSet(0, 5, None, registry=[ludusavi.RegistryKey("HKEY_CURRENT_USER\\Software\\A", (), ("x",), 1, 4)])
        places = self.dialog(self.sp.PlacesDialog, save)
        self.assertEqual(places.table.model.rows()[0][1:4:2], ("HKEY_CURRENT_USER\\Software\\A  (x)", "1"))

    # -- the editor ------------------------------------------------------------------------------------------------
    def editor(self, appid=100):
        self.show()
        return self.dialog(self.ed.SaveEditorDialog, next(s for s in self.page.saves() if s.appid == appid))

    def open_file(self, d, name):
        d.files.table.selectRow(next(i for i, f in enumerate(d.files.model.rows()) if f.name == name))

    def test_edit_save_and_undo(self):
        d = self.editor()
        file = self.steam / "userdata/7/100/remote/slot.json"
        self.assertEqual(sorted(f.name for f in d.files.model.rows()), ["raw.dat", "slot.json"])
        self.open_file(d, "slot.json")
        self.assertEqual([e.path for e in d.entries.model.rows()], ["gold", "name", "hard"])
        entry = d.entries.model.rows()[0]
        box = self.ed.ValueDialog(self.win, d.doc, entry)
        self.addCleanup(box.done, 0)
        box.box.setText("many")
        self.assertFalse(box.validate())            # a number stays a number
        self.assertFalse(box.error.isHidden())
        box.box.setText("99")
        self.assertTrue(box.validate())
        d.refresh()
        self.assertTrue(d.save_btn.isEnabled())
        self.assertTrue(d.save())
        self.assertEqual(json.loads(file.read_text(encoding="utf-8"))["gold"], 99)
        self.assertIn("99", self.asked[0])
        d.undo()
        self.assertEqual(json.loads(file.read_text(encoding="utf-8"))["gold"], 5)
        self.assertEqual(d.entries.model.rows()[0].value, 5)

    def test_search_replace_and_discard(self):
        d = self.editor()
        self.open_file(d, "slot.json")
        d.query.setText("tobi")
        d.search()
        self.assertEqual([e.path for e in d.entries.model.rows()], ["name"])
        d.instead.setText("Max")
        d.replace_all()
        self.assertEqual(d.doc.changes, [("name", "Tobi", "Max")])
        self.answer = False
        self.open_file(d, "raw.dat")                # "discard?" - no
        self.assertEqual((d.doc.path.name, d.files.selected()[0].name), ("slot.json", "slot.json"))
        d.reject()
        self.assertFalse(d.closed)
        self.answer = True
        self.open_file(d, "raw.dat")
        self.assertEqual(d.doc.fmt, "hex")
        d.reject()
        for _ in range(25):                         # the dialog fades out; slower on a busy machine
            if d.closed:
                break
            self.spin(0.2)
        self.assertTrue(d.closed)

    def test_hex_search_and_patch(self):
        d = self.editor()
        self.open_file(d, "raw.dat")
        self.assertFalse(d.hex_type.isHidden())
        d.query.setText("1337")
        d.hex_type.setCurrentText("int32")
        d.search()
        self.assertEqual([h[0] for h in d.hits], [256])
        d.patch(d.hits[0], "4242")
        self.assertEqual(d.doc.data[256:260], (4242).to_bytes(4, "little"))
        d.query.setText("")
        self.assertIsNone(d.hits)
        d.panel.change("save_editor_hex_width", 32)
        self.assertEqual(len(d.entries.model.rows()), 9)

    def test_options_reach_the_open_file(self):
        d = self.editor()
        self.open_file(d, "slot.json")
        d.panel.change("save_editor_keep_types", False)
        self.assertFalse(d.doc.options.keep_types)
        self.assertTrue(self.ed.ValueDialog(self.win, d.doc, d.entries.model.rows()[0]).kind.isEnabled())
        d.panel.change("save_editor_format_map", " .DAT = text ;x")
        self.assertEqual(self.s.save_editor_format_map, se.normalize_format_map(".DAT = text ;x"))
        self.assertEqual(d.files.selected()[0].name, "slot.json")

    def test_locked_game_is_read_only(self):
        with mock.patch.object(self.ed.game_cheats.Definitions, "lock_reason", lambda *_a: "online"):
            d = self.editor()
        self.open_file(d, "slot.json")
        self.assertTrue(d.doc.readonly)
        d.edit(d.entries.model.rows()[0])
        self.assertEqual(d.status.text(), self.win.t("sed_not_editable"))

    # -- the cheat menu --------------------------------------------------------------------------------------------------
    def cheats(self, appid=447020):
        self.show()
        return self.dialog(self.cd.CheatDialog, appid)

    def test_values_in_plain_words(self):
        d = self.cheats()
        file = self.steam / "userdata/7/447020/remote/savegame1/careerSavegame.xml"
        self.assertEqual(d.fields["money"].text(), "1,000")
        d.fields["money"].setText("much")
        self.assertFalse(d.save())
        self.assertEqual(d.fields["money"].text(), "1,000")
        d.fields["money"].setText("25,000")
        self.running = {447020}
        self.assertFalse(d.save())                  # the game is running
        self.running = set()
        self.assertTrue(d.save())
        self.assertIn("<money>25000</money>", file.read_text(encoding="utf-8"))
        d.undo()
        self.assertEqual(d.fields["money"].text(), "1,000")
        d._quick("money", {"op": "add", "value": 500})
        self.assertTrue(d.save_btn.isEnabled())
        self.answer = False
        d.reject()
        self.assertFalse(d.closed)

    def test_every_game_can_be_drawn(self):
        d = self.cheats(0)
        for row in list(d.games.model.rows()):
            self.assertTrue(d.select(row.appid))
            self.spin(0.01)
            self.assertEqual(d.games.selected()[0].game["id"], row.game["id"])
        d.select(220)
        d.codes.table.selectRow(0)
        d.codes.activated.emit(d.codes.selected()[0])
        self.assertEqual(self.app.clipboard().text(), d.game["codes"][0]["code"])

    def test_menu_options(self):
        d = self.cheats()
        d.panel.change("cheats_group_digits", False)
        self.assertEqual(d.fields["money"].text(), "1000")
        d.only.setChecked(True)
        self.assertEqual(d.games.model.rows(), [r for r in d.games.model.rows() if r.in_library])
        self.assertTrue(self.s.cheats_only_library)


if __name__ == "__main__":
    unittest.main()
