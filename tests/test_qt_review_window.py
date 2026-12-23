"""The year in review as a process of its own, as the classic window opens it (v4.4.1)."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from steam_idle import review_open, window_choice

QT_HERE = not window_choice.problem(window_choice.QT)


@unittest.skipUnless(QT_HERE, "PySide6 is not installed")
class WindowTest(unittest.TestCase):
    def test_opens_by_itself_and_changes_no_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            env = {**os.environ, "HOME": tmp, "USERPROFILE": tmp, "APPDATA": tmp, "LOCALAPPDATA": tmp,
                   "XDG_CONFIG_HOME": str(home / "xdg"), "QT_QPA_PLATFORM": "offscreen", "SIA_REVIEW_TEST": "1",
                   "TMPDIR": tmp, "TEMP": tmp, "TMP": tmp,
                   "PYTHONPATH": str(Path(review_open.__file__).resolve().parent.parent)}
            games = home / "sia-review-test.json"
            games.write_text(json.dumps([[10, "A", 1, 2]]), encoding="utf-8")
            done = subprocess.run(review_open.command(games), env=env, capture_output=True, text=True, timeout=100)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertNotIn("Traceback", done.stderr)
            self.assertFalse(games.exists())
            self.assertEqual(list(home.rglob("config.json")), [])


if __name__ == "__main__":
    unittest.main()
