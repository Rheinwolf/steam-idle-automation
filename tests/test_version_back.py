"""v2.2.0: "(Preview)" in the change log and the way back to an older version."""
import importlib.util
import io
import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from steam_idle import (__version__, changelog, config as cfg, self_update, update_auto, update_permission,
                        update_tools, updater, version_back as vb)
from steam_idle.i18n import TEXTS, Translator

FIX = json.loads((Path(__file__).parent / "fixtures/shared/version_back.json").read_text(encoding="utf-8"))
ZIP = "SteamIdleAutomation-v1.5.7-Python-Tkinter-windows-x64-Update.zip"


def release(version, unfinished=False, **kw):
    return updater.ReleaseInfo(version, f"https://github.com/x/releases/tag/v{version}", unfinished=unfinished, **kw)


class RuleTests(unittest.TestCase):
    def test_the_pause_is_ten_seconds_and_no_setting(self):
        self.assertEqual(vb.WAIT_SECONDS, FIX["wait_seconds"])
        self.assertFalse([k for k in updater.OPTIONS if "back" in k and ("wait" in k or "seconds" in k)])

    def test_which_versions_can_be_chosen(self):
        for c in FIX["possible"]:
            self.assertEqual(vb.possible(c["version"], c["installed"], c["unfinished"]), c["want"], c)

    def test_what_is_warned_about(self):
        for c in FIX["warnings"]:
            self.assertEqual(vb.warnings(c["version"], c["swap"]), c["want"], c)

    def test_marks(self):
        for c in FIX["marks"]:
            seen = [release(v, True) for v in c["unfinished"]]
            self.assertEqual(changelog.mark(c["version"], seen, Translator("en"), c["installed"]), c["want"], c)

    def test_the_window_reaches_up_to_the_version_that_is_being_built(self):
        self.assertEqual(changelog.newest([release("4.6.10", True), release("2.2.7")], "2.2.6"), "4.6.10")
        self.assertEqual(changelog.newest([], "2.2.6"), "2.2.6")

    def test_update_switches_for_the_old_version(self):
        for c in FIX["held"]:
            self.assertEqual(vb.held(c["config"], c["choice"]), c["want"], c)

    def test_down_and_up_again(self):
        for c in FIX["round_trips"]:
            note = vb.make_note(c["before"], "1.5.7", c["choice"], installed="2.2.1")
            self.assertEqual(vb.filled(c["after"], note), c["want"], c["name"])

    def test_two_steps_down_keep_what_only_the_first_one_knew(self):
        c = FIX["second_step"]
        self.assertEqual(vb.make_note(c["config"], c["to"], "stay", c["installed"], c["old"]), c["want"])

    def test_the_note_waits_for_a_version_that_knows_the_settings(self):
        for c in FIX["due"]:
            self.assertEqual(vb.due(c, c["installed"]), c["want"], c)

    def test_options(self):
        self.assertEqual(updater.options_from({"update_back_updates": "x", "update_back_keep": 999})["update_back_updates"], "stay")
        self.assertEqual(updater.options_from({"update_back_keep": 999})["update_back_keep"], 50)
        opts = updater.options_from({"update_back_backup": False})
        self.assertFalse(update_auto.fits("update_back_keep", opts))
        self.assertTrue(update_auto.fits("update_back_updates", opts))

    def test_every_language_says_what_the_warning_is_about(self):
        for lang in TEXTS:
            t = Translator(lang)
            lines = vb.told(cfg.Settings(), "1.2.7", True, t, Path("/data"))
            self.assertEqual(len(lines), 5, lang)
            self.assertIn("version_backups", lines[3])
            self.assertFalse([line for line in lines if "{" in line], lang)


class FindTests(unittest.TestCase):
    def answer(self, data):
        seen = []

        def opener(req, timeout):
            seen.append(req.full_url)
            return io.BytesIO(json.dumps(data).encode())
        return seen, opener

    def test_asks_for_exactly_this_version(self):
        seen, opener = self.answer({"tag_name": "v1.5.7", "assets": [{"name": ZIP, "browser_download_url": "https://github.com/z"}]})
        info = vb.find("1.5.7", opener=opener)
        self.assertEqual(seen, [f"https://api.github.com/repos/{updater.REPO}/releases/tags/v1.5.7"])
        self.assertEqual(info.asset_for("Update", arm64=False), (ZIP, "https://github.com/z"))

    def test_another_version_is_refused(self):
        with self.assertRaises(ValueError):
            vb.find("1.5.7", opener=self.answer({"tag_name": "v1.5.8"})[1])

    def test_never_published(self):
        def opener(req, timeout):
            raise urllib.error.HTTPError(req.full_url, 404, "no", {}, None)
        with self.assertRaises(vb.VersionMissing):
            vb.find("1.5.7", opener=opener)


class FileTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def write(self, rel, text="x"):
        path = self.dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_copy_holds_settings_and_lists_but_no_browser_profile(self):
        for rel in ("config.json", "done.json", "accounts/7/done.json", "accounts/7/steam_login_profile/Cookies",
                    "steam_login_profile/Cookies", "resume.json", "update_handoff_python.json", "holiday.jpg",
                    "version_backups/v4.0.0-20260101-000000/config.json"):
            self.write(rel)
        made = vb.backup(self.dir, "2.2.1")
        self.assertEqual(sorted(p.relative_to(made).as_posix() for p in made.rglob("*") if p.is_file()),
                         ["accounts/7/done.json", "config.json", "done.json"])

    def test_only_the_newest_copies_stay_and_foreign_folders_are_never_touched(self):
        self.write("config.json")
        self.write("version_backups/my own/keep.txt")
        for day in range(1, 6):
            self.write(f"version_backups/v4.0.{day}-2026010{day}-000000/config.json")
        made = vb.backup(self.dir, "2.2.1", keep=3)
        left = sorted(p.name for p in (self.dir / "version_backups").iterdir())
        self.assertEqual(left, sorted(["my own", "v4.0.4-20260104-000000", "v4.0.5-20260105-000000", made.name]))

    def test_two_copies_in_one_second(self):
        self.write("config.json")
        self.assertNotEqual(vb.backup(self.dir, now=1.0), vb.backup(self.dir, now=1.0))

    def test_half_a_copy_is_removed(self):
        self.write("config.json")
        with mock.patch.object(vb.shutil, "copy2", side_effect=OSError("disk full")), self.assertRaises(OSError):
            vb.backup(self.dir)
        self.assertEqual(list((self.dir / "version_backups").iterdir()), [])

    def test_down_and_up_on_the_disk(self):
        path = self.dir / "config.json"
        settings = cfg.Settings(update_mode="auto", hours_per_game=5)
        save = lambda s: cfg.save_settings(s, path)     # noqa: E731
        vb.hold(settings, "1.5.7", "stay", save, self.dir)
        now = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((now["update_mode"], now["update_auto_download"], now["check_updates"]), ("off", False, True))
        self.assertFalse(vb.come_back(self.dir, "1.5.7"))           # an old version in between: the note stays
        del now["update_back_keep"], now["update_mode"]             # the old version did not know them
        path.write_text(json.dumps({**now, "hours_per_game": 8}), encoding="utf-8")
        self.assertTrue(vb.come_back(self.dir))
        after = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((after["update_mode"], after["hours_per_game"], after["update_back_keep"]), ("auto", 8, 5))
        self.assertFalse((self.dir / vb.NOTE_FILE).exists())
        self.assertFalse(vb.come_back(self.dir))

    def test_a_note_of_the_old_count_is_used_up(self):
        """v3.2.7: v5.4.0 became v3.0.2, so a note of a 5.x waited for a version years away and the updates stayed off."""
        path = self.dir / "config.json"
        settings = cfg.Settings(update_mode="auto")
        cfg.save_settings(settings, path)
        before = json.loads(path.read_text(encoding="utf-8"))
        path.write_text(json.dumps({**before, **vb.held(before, "stay")}), encoding="utf-8")
        self.write(vb.NOTE_FILE, json.dumps(vb.make_note(before, "5.3.0", "stay", installed="5.4.0")))
        self.assertTrue(vb.come_back(self.dir))
        self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["update_mode"], "auto")
        self.assertFalse((self.dir / vb.NOTE_FILE).exists())

    def test_a_note_of_the_old_count_does_not_reach_the_next_one(self):
        self.write(vb.NOTE_FILE, json.dumps({"from": "5.4.0", "settings": {}, "held": {}, "to": "5.3.0"}))
        path = self.dir / "config.json"
        vb.hold(cfg.Settings(update_mode="auto"), "1.5.7", "stay", lambda s: cfg.save_settings(s, path), self.dir)
        self.assertEqual(json.loads((self.dir / vb.NOTE_FILE).read_text(encoding="utf-8"))["from"], __version__)

    def test_a_note_of_today_still_waits(self):
        self.assertFalse(vb.due({"from": "9.0.0", "count": vb.COUNT}))

    def test_a_broken_note_never_stops_the_start(self):
        self.write(vb.NOTE_FILE, "{")
        self.assertFalse(vb.come_back(self.dir))


class CarryOutTests(unittest.TestCase):
    def test_no_copy_no_change(self):
        with mock.patch.object(vb, "backup", side_effect=OSError("full")), \
                mock.patch.object(updater, "download") as load, self.assertRaises(vb.BackupFailed):
            vb.carry_out(cfg.Settings(), release("1.5.7"), (ZIP, "https://github.com/z"))
        load.assert_not_called()

    def test_the_task_that_always_takes_the_newest_is_not_used(self):
        copy = mock.Mock(folder=Path("/x"))
        info = release("1.5.7", digests={ZIP: "ab"})
        with mock.patch.object(vb, "backup") as saved, mock.patch.object(updater, "download", return_value=Path("/t") / ZIP), \
                mock.patch.object(self_update, "detect_copy", return_value=copy), \
                mock.patch.object(self_update, "needs_elevation", return_value=True), \
                mock.patch.object(update_permission, "granted", return_value=True), \
                mock.patch.object(update_permission, "install") as task, \
                mock.patch.object(self_update, "install_elevated", return_value=Path("/x/new")) as asked:
            self.assertEqual(vb.carry_out(cfg.Settings(update_back_keep=2), info, (ZIP, "https://github.com/z")), Path("/x/new"))
            self.assertEqual(saved.call_args.kwargs["keep"], 2)
            task.assert_not_called()
            asked.assert_called_once_with(Path("/t") / ZIP, copy, "1.5.7", "ab")
            update_tools.install(Path("/t") / ZIP, info)
            task.assert_called_once()       # an ordinary update still uses it


@unittest.skipUnless(importlib.util.find_spec("PySide6") and importlib.util.find_spec("qfluentwidgets"), "needs the Qt window")
class QtWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from PySide6.QtWidgets import QWidget
        self.win = QWidget()
        self.win.resize(900, 700)
        self.win.t, self.win.settings = Translator("en"), cfg.Settings()

    def test_continue_opens_only_after_ten_seconds(self):
        from steam_idle.qt_ui.version_back import Warning10
        box = Warning10(self.win, "1.5.7", ["careful"])
        for left in range(10, 0, -1):
            self.assertEqual((box.yesButton.text(), box.yesButton.isEnabled(), box.validate()), (f"Continue ({left})", False, False))
            box.tick()
        self.assertEqual((box.yesButton.text(), box.yesButton.isEnabled(), box.validate()), ("Continue", True, True))
        self.assertFalse(box.timer.isActive())

    def test_marks_and_button(self):
        from steam_idle.qt_ui import changelog_view
        go = mock.Mock()
        with mock.patch.object(changelog_view, "in_background"), mock.patch.object(changelog, "stored", return_value=None):
            view = changelog_view.ChangelogView(self.win, __version__, [release("99.0.0", True)], fetch=lambda: [], go_back=go)
        view.loaded(changelog.Log([changelog.Entry(v, "", (("shared", "text"),)) for v in ("99.0.0", __version__, "0.3.8")]))
        rows = lambda: [view.list.item(i).text() for i in range(view.list.count())]     # noqa: E731
        self.assertEqual(rows()[0], "v99.0.0  ·  new (Preview)")
        self.assertTrue(view.back.isHidden())
        view.list.setCurrentRow(2)
        self.assertFalse(view.back.isHidden())
        with mock.patch.object(changelog_view.QTimer, "singleShot") as again:
            view.looked([release("99.0.0")])
            again.assert_not_called()
        self.assertEqual((rows()[0], view.list.currentRow()), ("v99.0.0  ·  new", 2))
        view.back.click()
        go.assert_called_once_with("0.3.8", view)

    def view(self, *entries):
        from steam_idle.qt_ui import changelog_view
        with mock.patch.object(changelog_view, "in_background"):
            view = changelog_view.ChangelogView(self.win, __version__)
        view.loaded(changelog.Log(list(entries), any(e.english for e in entries)))
        return view

    def test_the_hint_about_english_belongs_to_the_version_shown(self):
        text = (("shared", "text"),)
        view = self.view(changelog.Entry("1.5.8", "", text), changelog.Entry("1.5.7", "", text, True))
        self.assertTrue(view.note.isHidden())
        view.list.setCurrentRow(1)
        self.assertEqual((view.note.isHidden(), view.note.text()), (False, self.win.t("upd_log_english")))
        view.list.setCurrentRow(0)
        self.assertTrue(view.note.isHidden())

    def test_the_button_builds_the_log_again(self):
        from steam_idle.qt_ui import changelog_view
        old, new = (changelog.Entry("1.5.8", "", (("shared", w),)) for w in ("wrong", "right"))
        view = self.view(old)
        with mock.patch.object(changelog_view, "in_background") as work, \
                mock.patch.object(changelog, "read", return_value=changelog.Log([new])) as read:
            view.again.click()
            self.assertFalse(view.again.isEnabled())
            work.call_args.args[1]()
        self.assertTrue(read.call_args.kwargs["fresh"])
        view.rebuilt(changelog.Log([], offline=True))
        self.assertIn("wrong", view.text.toPlainText())
        self.assertEqual((view.again.isEnabled(), view.note.text()), (True, self.win.t("upd_log_rebuild_failed")))
        view.rebuilt(changelog.Log([new]))
        self.assertIn("right", view.text.toPlainText())
        self.assertEqual(view.note.text(), self.win.t("upd_log_rebuilt"))


if __name__ == "__main__":
    unittest.main()
