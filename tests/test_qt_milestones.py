"""The party at a goal in the window: note, picture, line on the statistics page and settings (v3.0.7)."""
import datetime as dt
import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, milestones as ms
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
AT = dt.datetime(2026, 12, 30, 12, 0).timestamp()
ROWS = (ms.Reached(20_000, "", AT, 20_000.4, 1234), ms.Reached(10_000))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtMilestonesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import milestone_dialog, window as qw
        self.md = milestone_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root, old = Path(tmp.name), cfg.DATA_DIR
        cfg.set_data_dir(self.root)
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                      mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="de")
        self.win = qw.MainWindow(self.s, Translator("de"))
        self.win.resize(1300, 900)
        self.win.live.engine.milestones.rows = ROWS
        self.addCleanup(self.win.deleteLater)

    def dialog(self, *args):
        dialog = self.md.MilestoneDialog(self.win, *args)
        self.addCleanup(dialog.on_close)
        return dialog

    def test_line(self):
        t = self.win.t
        self.assertEqual(self.md.line(t, ROWS[0]), "20.000 h erreicht am 30. Dezember 2026")
        self.assertEqual(self.md.line(t, ROWS[1]), "10.000 h erreicht")
        for lang in LANGUAGE_NAMES:
            self.assertNotIn("dddd", self.md.date_text(Translator(lang), AT))
            self.assertNotEqual(self.md.date_text(Translator(lang), AT)[0], ",")

    def test_the_details_for_the_phone(self):
        from steam_idle import remote_details
        block = remote_details.overview(self.win.live.engine.remote_snapshot())["party"]
        self.assertEqual([row["hours"] for row in block["reached"]], [20_000, 10_000])

    def test_what_is_on_the_picture(self):
        opts = ms.options_from({"party_pic_name": "Ich"})
        what = self.md.words(self.win.t, ROWS[0], opts)
        self.assertEqual((what["number"], what["days"], what["facts"], what["who"]),
                         ("20.000 h", "833,3 Tage am Stück", "30. Dezember 2026 · 1.234 Spiele gespielt", "Ich"))
        bare = self.md.words(self.win.t, ROWS[0], {**opts, "party_humor": False, "party_pic_name": "", **dict.fromkeys(
            ("party_pic_date", "party_pic_days", "party_pic_games"), False)})
        self.assertEqual([k for k, v in bare.items() if v], ["head", "number"])
        self.assertEqual(self.md.words(self.win.t, ROWS[1], opts)["facts"], "")      # nobody knows when

    def test_every_form_has_its_size(self):
        for form, size in ms.FORMS.items():
            for look, light in (("dark", False), ("light", True)):
                image = self.md.picture(self.win.t, ROWS[0], ms.options_from({"party_pic_form": form, "party_pic_look": look}))
                self.assertEqual((image.width(), image.height()), size)
                self.assertEqual(image.pixelColor(size[0] // 2, size[1] * 2 // 3 + size[1] // 5).lightness() > 128, light)

    def test_save_and_copy(self):
        dialog, target = self.dialog(20_000.0), self.root / "party"
        with mock.patch.object(self.md.QFileDialog, "getSaveFileName", return_value=(str(target), "")):
            dialog.save()
        self.assertTrue((self.root / "party.png").read_bytes().startswith(b"\x89PNG"))
        dialog.copy()
        self.assertIn("Zwischenablage", dialog.status.text())
        dialog.form.setCurrentIndex(1)
        self.assertEqual((self.s.party_pic_form, dialog.view.image.width()), ("square", 1080))
        dialog.pick.setCurrentIndex(1)
        self.assertEqual(dialog.reached.hours, 10_000)

    def test_confetti_only_at_the_party(self):
        running = self.md.QVariantAnimation.State.Running
        self.assertNotEqual(self.dialog().view.fall.state(), running)
        self.assertEqual(self.dialog(20_000.0, True).view.fall.state(), running)
        self.s.party_animate = False
        self.assertNotEqual(self.dialog(20_000.0, True).view.fall.state(), running)

    def test_nothing_reached_yet(self):
        self.win.live.engine.milestones.rows = ()
        dialog = self.dialog()
        self.assertFalse(dialog.save_btn.isEnabled())
        self.assertIn("Noch kein Ziel", dialog.status.text())

    def test_a_note_waits_until_it_is_clicked(self):
        with mock.patch.object(self.win.updates.notices, "show") as note, mock.patch.object(self.md, "show") as opened:
            self.win.live.party.emit(ROWS[0])
            self.assertIn("20.000 h geschafft!", note.call_args.args[1])
            opened.assert_not_called()
            with mock.patch.object(self.win.background, "show_window"):
                note.call_args.args[3][0][2]()
            self.assertEqual(opened.call_args.args[0].reached.hours, 20_000)

    def test_opens_by_itself_only_in_front(self):
        self.s.party_show = "open"
        for front in (False, True):
            with mock.patch.object(self.win.updates.notices, "show") as note, mock.patch.object(self.md, "show") as opened, \
                    mock.patch.object(self.win, "isActiveWindow", return_value=front):
                self.md.celebrate(self.win, ROWS[0])
                self.assertEqual((note.called, opened.called), (not front, front))

    def test_line_on_the_statistics_page(self):
        page = self.win.stats
        page._show_party()
        self.assertFalse(page.party_line.isHidden())
        self.assertIn("20.000 h erreicht", page.party_line.text())
        self.win.live.engine.milestones.rows = ()
        self.win.live.milestones.emit(None)
        self.assertTrue(page.party_line.isHidden())

    def test_settings(self):
        from steam_idle.qt_ui import settings_fields as sf
        fields = {getattr(item, "key", "") for section in sf.group("rank").sections for item in section.items}
        self.assertEqual(set(ms.DEFAULTS) - fields, set())
        self.win.open_settings("rank", "pty_section")


if __name__ == "__main__":
    unittest.main()
