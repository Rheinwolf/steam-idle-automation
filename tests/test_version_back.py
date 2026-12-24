"""v4.6.3: "(Preview)" in the change log and the way back to an older version."""
import importlib.util
import io
import json
import os
import tempfile
import threading
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from steam_idle import (__version__, changelog, config as cfg, self_update, update_auto, update_permission,
                        update_tools, updater, version_back as vb)
from steam_idle.i18n import TEXTS, Translator

FIX = json.loads((Path(__file__).parent / "fixtures/shared/version_back.json").read_text(encoding="utf-8"))
ZIP = "SteamIdleAutomation-v4.0.0-Python-Tkinter-windows-x64-Update.zip"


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
        self.assertEqual(changelog.newest([release("4.6.10", True), release("4.6.9")], "4.6.8"), "4.6.10")
        self.assertEqual(changelog.newest([], "4.6.8"), "4.6.8")

    def test_update_switches_for_the_old_version(self):
        for c in FIX["held"]:
            self.assertEqual(vb.held(c["config"], c["choice"]), c["want"], c)

    def test_down_and_up_again(self):
        for c in FIX["round_trips"]:
            note = vb.make_note(c["before"], "4.0.0", c["choice"], installed="4.6.4")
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
            lines = vb.told(cfg.Settings(), "3.7.0", True, t, Path("/data"))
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
        seen, opener = self.answer({"tag_name": "v4.0.0", "assets": [{"name": ZIP, "browser_download_url": "https://github.com/z"}]})
        info = vb.find("4.0.0", opener=opener)
        self.assertEqual(seen, [f"https://api.github.com/repos/{updater.REPO}/releases/tags/v4.0.0"])
        self.assertEqual(info.asset_for("Update", arm64=False), (ZIP, "https://github.com/z"))

    def test_another_version_is_refused(self):
        with self.assertRaises(ValueError):
            vb.find("4.0.0", opener=self.answer({"tag_name": "v4.0.1"})[1])

    def test_never_published(self):
        def opener(req, timeout):
            raise urllib.error.HTTPError(req.full_url, 404, "no", {}, None)
        with self.assertRaises(vb.VersionMissing):
            vb.find("4.0.0", opener=opener)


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
        made = vb.backup(self.dir, "4.6.4")
        self.assertEqual(sorted(p.relative_to(made).as_posix() for p in made.rglob("*") if p.is_file()),
                         ["accounts/7/done.json", "config.json", "done.json"])

    def test_only_the_newest_copies_stay_and_foreign_folders_are_never_touched(self):
        self.write("config.json")
        self.write("version_backups/my own/keep.txt")
        for day in range(1, 6):
            self.write(f"version_backups/v4.0.{day}-2026010{day}-000000/config.json")
        made = vb.backup(self.dir, "4.6.4", keep=3)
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
        vb.hold(settings, "4.0.0", "stay", save, self.dir)
        now = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((now["update_mode"], now["update_auto_download"], now["check_updates"]), ("off", False, True))
        self.assertFalse(vb.come_back(self.dir, "4.0.0"))           # an old version in between: the note stays
        del now["update_back_keep"], now["update_mode"]             # the old version did not know them
        path.write_text(json.dumps({**now, "hours_per_game": 8}), encoding="utf-8")
        self.assertTrue(vb.come_back(self.dir))
        after = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual((after["update_mode"], after["hours_per_game"], after["update_back_keep"]), ("auto", 8, 5))
        self.assertFalse((self.dir / vb.NOTE_FILE).exists())
        self.assertFalse(vb.come_back(self.dir))

    def test_a_broken_note_never_stops_the_start(self):
        self.write(vb.NOTE_FILE, "{")
        self.assertFalse(vb.come_back(self.dir))


class CarryOutTests(unittest.TestCase):
    def test_no_copy_no_change(self):
        with mock.patch.object(vb, "backup", side_effect=OSError("full")), \
                mock.patch.object(updater, "download") as load, self.assertRaises(vb.BackupFailed):
            vb.carry_out(cfg.Settings(), release("4.0.0"), (ZIP, "https://github.com/z"))
        load.assert_not_called()

    def test_the_task_that_always_takes_the_newest_is_not_used(self):
        copy = mock.Mock(folder=Path("/x"))
        info = release("4.0.0", digests={ZIP: "ab"})
        with mock.patch.object(vb, "backup") as saved, mock.patch.object(updater, "download", return_value=Path("/t") / ZIP), \
                mock.patch.object(self_update, "detect_copy", return_value=copy), \
                mock.patch.object(self_update, "needs_elevation", return_value=True), \
                mock.patch.object(update_permission, "granted", return_value=True), \
                mock.patch.object(update_permission, "install") as task, \
                mock.patch.object(self_update, "install_elevated", return_value=Path("/x/new")) as asked:
            self.assertEqual(vb.carry_out(cfg.Settings(update_back_keep=2), info, (ZIP, "https://github.com/z")), Path("/x/new"))
            self.assertEqual(saved.call_args.kwargs["keep"], 2)
            task.assert_not_called()
            asked.assert_called_once_with(Path("/t") / ZIP, copy, "4.0.0", "ab")
            update_tools.install(Path("/t") / ZIP, info)
            task.assert_called_once()       # an ordinary update still uses it


@unittest.skipUnless(os.name == "nt" or os.environ.get("DISPLAY"), "needs a screen")
class ClassicWindowTests(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        try:
            self.root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        self.addCleanup(self.root.destroy)
        self.t = Translator("en")

    def test_continue_opens_only_after_ten_seconds(self):
        from steam_idle import version_back_ui as ui
        with mock.patch.object(ui.Warning10, "after") as after:
            win = ui.Warning10(self.root, self.t, "4.0.0", ["careful"], "#222")
            for left in range(10, 0, -1):
                self.assertEqual(win.go.cget("text"), f"Continue ({left})")
                win.go.invoke()
                self.assertTrue(win.winfo_exists())
                self.assertEqual(after.call_args.args[0], 1000)
                win._tick()
        self.assertEqual(win.go.cget("text"), "Continue")
        self.assertFalse(win.agreed)
        win.go.invoke()
        self.assertTrue(win.agreed)

    def view(self, entries, releases, **kw):
        from steam_idle import changelog_ui
        colors = {"field": "#222", "text": "#fff", "accent": "#0af", "panel": "#111"}
        with mock.patch.object(threading.Thread, "start"):
            view = changelog_ui.ChangelogFrame(self.root, self.t, cfg.Settings(), __version__, releases, lambda fn: fn(), colors, **kw)
        view.loaded(changelog.Log([changelog.Entry(v, "", (("shared", "text"),)) for v in entries]))
        return view

    def rows(self, view):
        return [view.list.get(i).strip() for i in range(view.list.size())]

    def test_preview_goes_away_by_itself(self):
        view = self.view(["99.0.0", __version__, "1.0.0"], [release("99.0.0", True)], fetch=lambda: [], go_back=mock.Mock())
        self.assertEqual(self.rows(view)[0], "v99.0.0  ·  new (Preview)")
        view.list.selection_clear(0, "end")
        view.list.selection_set(2)
        view.show()
        with mock.patch.object(view, "after") as again:
            view.looked([release("99.0.0", True)])
            again.assert_called_once()              # still being built: it looks again
            again.reset_mock()
            view.looked([release("99.0.0")])
            again.assert_not_called()
        self.assertEqual(self.rows(view)[0], "v99.0.0  ·  new")
        self.assertEqual(view.list.curselection(), (2,))    # whoever reads stays there

    def test_button_only_under_older_versions(self):
        go = mock.Mock()
        view = self.view(["99.0.0", __version__, "1.0.0"], [], go_back=go)
        for i, there in enumerate((False, False, True)):
            view.list.selection_clear(0, "end")
            view.list.selection_set(i)
            view.show()
            self.assertEqual(bool(view.back.winfo_manager()), there, i)
        self.assertEqual(view.back.cget("text"), "Downgrade to v1.0.0 …")
        view.back.invoke()
        go.assert_called_once_with("1.0.0", view._say)
        view._say("working")
        self.assertTrue(view.back.instate(["disabled"]))
        view._say("")
        self.assertTrue(view.back.instate(["!disabled"]))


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
        box = Warning10(self.win, "4.0.0", ["careful"])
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
        view.loaded(changelog.Log([changelog.Entry(v, "", (("shared", "text"),)) for v in ("99.0.0", __version__, "1.0.0")]))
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
        go.assert_called_once_with("1.0.0", view)


if __name__ == "__main__":
    unittest.main()
