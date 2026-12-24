"""The program opens the Qt window, whatever an old config.json or shortcut says (v4.7.0)."""
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

from steam_idle import autostart, config as cfg, self_update, window_choice as wc


class OpenTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "config.json"
        self.broken, self.steps = "", []
        qt = mock.MagicMock(main=lambda: self.steps.append("qt") or 0)
        for patch in (mock.patch.object(cfg, "CONFIG_FILE", self.file),
                      mock.patch.object(wc, "problem", lambda: self.broken),
                      mock.patch.dict("sys.modules", {"steam_idle.qt_ui.main": qt}),
                      mock.patch.object(wc, "end_process", self.steps.append),
                      mock.patch.object(wc.sys, "platform", "linux")):      # no message box in a test
            patch.start()
            self.addCleanup(patch.stop)

    def test_who_had_the_classic_window_gets_this_one(self):
        self.file.write_text(json.dumps({"ui_window": "classic", "max_parallel": 7, "excluded": [440]}), encoding="utf-8")
        with mock.patch.object(wc.sys, "argv", ["app", "--classic", "--after-update", "1"]):
            wc.open_window()
        self.assertEqual(self.steps, ["qt", 0])
        self.assertEqual((cfg.load_settings().max_parallel, cfg.load_settings().excluded), (7, [440]))

    def test_an_older_version_still_finds_its_choice(self):
        """Going back to v4.6.9 brings the classic window back to whoever used it."""
        self.file.write_text(json.dumps({"ui_window": "classic"}), encoding="utf-8")
        settings = cfg.load_settings()
        settings.max_parallel = 5
        cfg.save_settings(settings)
        saved = json.loads(self.file.read_text(encoding="utf-8"))
        self.assertEqual((saved["ui_window"], saved["max_parallel"]), ("classic", 5))

    def test_says_what_is_missing(self):
        self.broken = "No module named 'PySide6'"
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(wc.open_window(), 1)
        self.assertEqual(self.steps, [])
        self.assertIn(self.broken, err.getvalue())
        self.assertIn(wc.INSTALL, err.getvalue())

    def test_restart_waits_for_this_program_and_is_no_sign_in_start(self):
        cmd = wc.restart_command()
        self.assertNotIn(autostart.FLAG, cmd)
        self.assertEqual(self_update.parse_after_update(cmd), (os.getpid(), None))


class NothingLeftOfTkTest(unittest.TestCase):
    def test_no_module_needs_tk(self):
        root = Path(__file__).resolve().parents[1] / "src"
        self.assertEqual([p.name for p in root.rglob("*.py") if "import tkinter" in p.read_text(encoding="utf-8")
                          or "from tkinter" in p.read_text(encoding="utf-8")], [])


if __name__ == "__main__":
    unittest.main()
