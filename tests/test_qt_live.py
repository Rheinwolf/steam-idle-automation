"""The Qt window against a fake Steam: start, watch, stop, single game, close.

Runs the real window with the real engine and real workers in its own process and its own
home folder; only Steam's client library is a small stand-in (tests/fake_steam)."""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CC = shutil.which("gcc") or shutil.which("cc")
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None

SCRIPT = r'''
import os, sys, time
from PySide6.QtWidgets import QApplication
from steam_idle import config as cfg
from steam_idle.i18n import Translator
app = QApplication([])
s = cfg.load_settings()
s.steam_path, s.extra_appids, s.max_parallel = sys.argv[1], [220, 400, 620], 2
s.hours_per_game, s.skip_above_hours, s.cleanup_steam_leftovers, s.language = 50, 50, False, "en"
s.pic_library = False   # no questions to the real Steam
cfg.save_settings(s)
from steam_idle.qt_ui import window as qw
win = qw.MainWindow(s, Translator("en"))
win.resize(1280, 860)
win.show()
page = win.overview
answers = []
win.live.answer.connect(answers.append)

def wait(cond, what, seconds=60):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        app.processEvents()
        time.sleep(0.005)
        if cond():
            print("ok:", what, flush=True)
            return
    print("FAILED:", what, page.last and (page.last.playtime, page.last.achievements, page.last.steam),
          [(r.appid, r.state) for r in page.model.rows()], list(win.live.engine.lines), flush=True)
    os._exit(1)

running = lambda: {r.appid for r in page.model.rows() if r.state == "running"}
wait(lambda: page.model.rowCount() == 3, "library is in the table")
page.run_buttons["playtime"].click()
wait(lambda: page.run_buttons["playtime"].on, "button offers Stop at once")
wait(lambda: len(running()) == 2 and page.last.playtime.active == 2, "two games run")
assert page.card_running.value.text() == "2 / 2", page.card_running.value.text()
assert page.card_queue.value.text() == "1"
assert page.card_eta.value.text() not in ("", "–")
assert "parallel slots" in page.card_eta.toolTip(), page.card_eta.toolTip()
assert not page.total_text.isHidden() and "Playtime" in page.total_text.toolTip(), page.total_text.text()
first = max(r.played_hours for r in page.model.rows())
wait(lambda: max(r.played_hours for r in page.model.rows()) > first, "hours grow live")
page.slots.setValue(3)
wait(lambda: len(running()) == 3, "third slot counts at once")
if len(sys.argv) > 2:
    wait(lambda: page.card_running.value.text() == "3 / 3", "card")
    win.grab().save(sys.argv[2])
win.live.start_single("playtime", 220)
wait(lambda: any("already" in a for a in answers), "a running game is not started twice")
page.run_buttons["playtime"].click()
wait(lambda: not page.last.playtime.on and not running(), "stopped")
assert not page.run_buttons["playtime"].on
texts = [a.text() for a in page.game_menu(page.model.rows()[0]).menuActions()]
assert "Copy AppID" in " ".join(texts), texts
win.live.start_single("playtime", 400)
wait(lambda: running() == {400}, "one single game")
win.live.stop_mode("playtime")
wait(lambda: not page.last.playtime.on, "single game stopped")
assert not win.live.busy()
win._leaving = True     # no questions
win.close()
win.live.stop(wait=30)
assert not win.live.running
assert cfg.load_settings().max_parallel == 3
print("DONE", flush=True)
os._exit(0)
'''


@unittest.skipUnless(HAVE_QT and CC and sys.platform.startswith("linux"), "needs PySide6 and a C compiler on Linux")
class QtLiveTest(unittest.TestCase):
    def test_start_watch_stop(self):
        home = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, home, True)
        steam = home / "Steam"
        (steam / "linux64").mkdir(parents=True)
        (steam / "steamapps").mkdir()
        subprocess.run([CC, "-shared", "-fPIC", "-o", str(steam / "linux64" / "steamclient.so"),
                        str(ROOT / "tests" / "fake_steam" / "fake_steamclient.c")], check=True)
        (home / "state").write_text("in")
        keep = {k: v for k, v in os.environ.items() if not k.startswith(("XDG_", "Steam", "SIA_"))}
        env = {**keep, "HOME": str(home), "XDG_CONFIG_HOME": str(home / ".config"), "LANG": "C.UTF-8",
               "FAKE_STEAM_STATE": str(home / "state"), "PYTHONPATH": str(ROOT / "src"),
               "STEAM_IDLE_NO_PLAY_DETECT": "1", "STEAM_IDLE_NO_STREAM": "1"}
        if not env.get("DISPLAY"):
            env["QT_QPA_PLATFORM"] = "offscreen"
        picture = [os.environ["SIA_QT_SHOT"]] if os.environ.get("SIA_QT_SHOT") else []
        res = subprocess.run([sys.executable, "-c", SCRIPT, str(steam), *picture], env=env, timeout=240,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
        self.assertIn("DONE", res.stdout, res.stdout)
        self.assertEqual(res.returncode, 0, res.stdout)


if __name__ == "__main__":
    unittest.main()
