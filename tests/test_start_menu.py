"""v5.0.8: old copies get the new names for shortcuts and "Installed apps" without a new Setup."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import self_update, start_menu as sm, update_permission as up, update_tools  # noqa: E402

OLD = sm.OLD_NAME


class NamesTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.programs, self.desktop = Path(tmp.name, "Programs"), Path(tmp.name, "Desktop")
        self.group = self.programs / OLD
        for d in (self.group, self.desktop):
            d.mkdir(parents=True)
        for f in (self.group / f"{OLD}.lnk", self.group / f"{OLD} entfernen.lnk", self.desktop / f"{OLD}.lnk",
                  self.desktop / "Other.lnk"):
            f.write_text(f.name)
        self.name, self.everybody = f"{sm.OLD_TITLE} 5.0.7", True

    def system(self, _folder):
        test = self

        class Fake:
            all_users = test.everybody
            title = staticmethod(lambda: test.name)
            places = staticmethod(lambda: (test.programs, test.desktop))

            @staticmethod
            def set_title(title):
                test.name = title
        return Fake()

    def names(self, folder):
        return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*"))

    def test_one_shortcut_and_the_short_name(self):
        self.assertIs(sm.outdated(Path("x"), self.system), True)
        self.assertEqual(sm.tidy(Path("x"), self.system), 4)
        self.assertEqual(self.name, "Steam Idle Automation 5.0.7")
        self.assertEqual(self.names(self.programs), ["Steam Idle Automation.lnk"])
        self.assertEqual(self.names(self.desktop), ["Other.lnk", "Steam Idle Automation.lnk"])
        self.assertIsNone(sm.outdated(Path("x"), self.system))
        self.assertEqual(sm.tidy(Path("x"), self.system), 0)

    def test_files_of_the_user_stay_and_no_desktop_icon_is_made(self):
        (self.group / "My notes.lnk").write_text("x")
        (self.desktop / f"{OLD}.lnk").unlink()
        (self.programs / "Steam Idle Automation.lnk").write_text("new")
        sm.tidy(Path("x"), self.system)
        self.assertEqual(self.names(self.programs), [OLD, f"{OLD}/My notes.lnk", "Steam Idle Automation.lnk"])
        self.assertEqual((self.programs / "Steam Idle Automation.lnk").read_text(), "new")
        self.assertEqual(self.names(self.desktop), ["Other.lnk"])

    def test_copies_without_a_setup_and_errors(self):
        self.everybody = None
        self.assertEqual((sm.outdated(Path("x"), self.system), sm.tidy(Path("x"), self.system)), (None, 0))
        self.everybody = False
        self.assertIs(sm.outdated(Path("x"), self.system), False)
        with mock.patch.object(sm, "tidy_links", side_effect=PermissionError):
            self.assertEqual(sm.tidy(Path("x"), self.system), 1)
        self.assertEqual(sm.tidy(None), 0)

    def test_who_does_it(self):
        copy = self_update.CopyInfo(self_update.KIND_FOLDER, None, Path("x"))
        answer = lambda _copy: {"code": up.NAMES_DONE}  # noqa: E731
        with mock.patch.object(self_update, "detect_copy", return_value=copy), \
                mock.patch.object(sm, "tidy", return_value=1) as own, mock.patch.object(up, "tidy_names") as task:
            for state, calls in ((None, (0, 0)), (False, (1, 0)), (True, (1, 1))):
                with mock.patch.object(sm, "outdated", return_value=state):
                    update_tools.tidy_names()
                self.assertEqual((own.call_count, task.call_count), calls)
        with mock.patch.object(sm, "outdated", return_value=True):
            for given in (False, True):         # never without the permission, so Windows never asks
                with mock.patch.object(up, "granted", return_value=given):
                    self.assertIs(up.tidy_names(copy, answer), given)

    def test_the_task_does_names_or_an_update_never_both(self):
        root = Path(self.programs, "app")
        root.mkdir()
        (root / self_update.APP_EXE_NAME).write_text("x")
        copy = self_update.CopyInfo(self_update.KIND_FOLDER, root / self_update.APP_EXE_NAME, root)
        look = mock.Mock(side_effect=AssertionError("no question to GitHub"))
        with mock.patch.object(sm, "tidy", return_value=2):
            self.assertEqual(up.task_main(copy, [str(root.parent)], look), up.NAMES_DONE)
        self.assertEqual(up.read_result(root)["code"], up.NAMES_DONE)

    def test_an_update_asked_for_meanwhile_still_comes(self):
        copy = self_update.CopyInfo(self_update.KIND_FOLDER, None, self.programs)
        answers = [{"code": up.NAMES_DONE}, {"code": 0, "version": "9.9.9"}]
        with mock.patch.object(up, "run_task", side_effect=answers) as run:
            self.assertEqual(up.install(copy, "9.9.9").name, self_update.APP_EXE_NAME)
        self.assertEqual(run.call_count, 2)


if __name__ == "__main__":
    unittest.main()
