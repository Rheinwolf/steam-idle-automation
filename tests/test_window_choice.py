"""Which window opens: new (Qt) or classic (Tk), and the restart when switching (v4.0.1)."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import autostart, config as cfg, self_update, window_choice as wc


class WindowChoiceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "config.json"
        for patch in (mock.patch.object(cfg, "CONFIG_FILE", self.file),
                      mock.patch.object(wc, "problem", lambda kind: self.broken.get(kind, ""))):
            patch.start()
            self.addCleanup(patch.stop)
        self.broken = {}

    def save(self, value):
        self.file.write_text(json.dumps({"ui_window": value}), encoding="utf-8")

    def test_new_window_is_the_default(self):
        self.assertEqual(cfg.Settings().ui_window, wc.QT)
        self.assertEqual(wc.choose([]), (wc.QT, ""))
        self.save("nonsense")
        self.assertEqual(wc.choose(["--autostart"]), (wc.QT, ""))

    def test_saved_choice_and_the_flags_for_one_start(self):
        self.save(wc.CLASSIC)
        self.assertEqual(wc.choose(["--after-update", "1"]), (wc.CLASSIC, ""))
        self.assertEqual(wc.choose(["--qt"]), (wc.QT, ""))
        self.save(wc.QT)
        self.assertEqual(wc.choose(["--classic"]), (wc.CLASSIC, ""))

    def test_the_other_window_helps_out(self):
        self.broken = {wc.QT: "no PySide6"}
        self.assertEqual(wc.choose([]), (wc.CLASSIC, "no PySide6"))
        self.broken = {wc.CLASSIC: "no tkinter"}
        self.assertEqual(wc.choose(["--classic"]), (wc.QT, "no tkinter"))
        self.broken = {wc.QT: "no PySide6", wc.CLASSIC: "no tkinter"}
        self.assertEqual(wc.choose([])[0], wc.QT)     # then its own error message is shown

    def test_restart_waits_for_this_program_and_is_no_sign_in_start(self):
        cmd = wc.restart_command()
        self.assertNotIn(autostart.FLAG, cmd)
        self.assertEqual(self_update.parse_after_update(cmd), (os.getpid(), None))

    def test_a_closed_classic_window_leaves_no_program_behind(self):
        self.save(wc.CLASSIC)
        steps = []
        classic = mock.MagicMock(main=lambda: steps.append("window"))
        with mock.patch.dict("sys.modules", {"steam_idle.app": classic}), \
                mock.patch.object(wc.sys, "argv", ["app"]), \
                mock.patch.object(wc.cache_store, "close_all", lambda: steps.append("saved")), \
                mock.patch.object(wc, "end_process", steps.append):
            wc.open_window()
        self.assertEqual(steps, ["window", "saved", 0])


if __name__ == "__main__":
    unittest.main()
