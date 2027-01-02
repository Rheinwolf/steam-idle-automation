"""The living knot of the overview (v4.0.0): what it shows, when it moves, and that it costs nothing when it rests."""
import importlib.util
import io
import os
import struct
import sys
import time
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from qt_box import on_a_box

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "mobile" / "android-native" / "app" / "src" / "main" / "res"
IOS = ROOT / "mobile" / "ios-native" / "SIARemote" / "Resources"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


def png(path: Path) -> tuple[int, int, int]:
    """(width, height, colour type) of a PNG file; 2 = no transparency, 6 = with transparency."""
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    return (*struct.unpack(">II", data[16:24]), data[25])


class IconFilesTest(unittest.TestCase):
    """Every place that shows the app has the new icon, in the right size."""

    def test_sizes(self):
        sizes = {"assets/icon.png": 256, "integrations/claude-plugin/icon.png": 256,
                 "packaging/installer_ui/assets/icon.png": 256, "packaging/installer_ui/web/favicon.png": 16}
        sizes |= {f"integrations/browser-extension/icons/icon-{px}.png": px for px in (16, 32, 48, 128)}
        sizes |= {f"packaging/installer_ui/web/icons/Icon-{kind}{px}.png": px for px in (192, 512) for kind in ("", "maskable-")}
        for name, px in sizes.items():
            with self.subTest(name):
                self.assertEqual(png(ROOT / name)[:2], (px, px))

    def test_android(self):
        for name, px in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
            self.assertEqual(png(RES / f"mipmap-{name}" / "ic_launcher.png")[:2], (px, px))
            self.assertEqual((RES / f"drawable-{name}" / "ic_launcher_picture.webp").read_bytes()[8:12], b"WEBP")
        icon = (RES / "mipmap-anydpi-v26" / "ic_launcher.xml").read_text(encoding="utf-8")
        for drawable in ("ic_launcher_picture", "ic_knot"):
            self.assertIn(f"@drawable/{drawable}", icon)
        self.assertEqual((RES / "drawable" / "ic_knot.xml").read_text(encoding="utf-8").count("M"), 3)

    def test_iphone(self):
        icons = IOS / "Assets.xcassets" / "AppIcon.appiconset"
        self.assertEqual(png(icons / "AppIcon-1024.png"), (1024, 1024, 2))      # the App Store refuses transparency here
        for name in ("dark", "tinted"):
            self.assertEqual(png(icons / f"AppIcon-1024-{name}.png"), (1024, 1024, 6))
        layers = (IOS / "AppIcon.icon" / "icon.json").read_text(encoding="utf-8")
        for picture in (IOS / "AppIcon.icon" / "Assets").glob("*.png"):
            self.assertIn(f'"{picture.name}"', layers)
        self.assertIn('"knot.png"', layers)
        self.assertTrue((IOS / "AppIcon.icon" / "Assets" / "knot.png").is_file())


class KnotFilesTest(unittest.TestCase):
    def test_every_position_is_there(self):
        with zipfile.ZipFile(io.BytesIO((ROOT / "assets" / "knot" / "turn.zip").read_bytes())) as z:
            names = set(z.namelist())
            self.assertEqual(names, {f"{kind}{i:02d}.webp" for kind in "cwh" for i in range(96)} | {"places.xy", "places.seen"})
            self.assertEqual(len(z.read("places.seen")), 24 * 32 * 90)
            self.assertEqual(len(z.read("places.xy")), 24 * 32 * 90 * 4)

    def test_the_build_takes_them_along(self):
        self.assertIn('assets/knot"]', (ROOT / "packaging" / "build.py").read_text(encoding="utf-8"))


@unittest.skipUnless(HAVE_QT, "PySide6 + PySide6-Fluent-Widgets not installed")
class KnotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication, QWidget
        cls.app = QApplication.instance() or QApplication([])
        cls.home = QWidget()
        cls.home.resize(260, 260)
        cls.home.show()

    def setUp(self):
        from steam_idle.qt_ui import knot
        self.k = knot
        self.now = 1000.0
        clock = mock.patch.object(knot.time, "monotonic", lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)
        self.knot = knot.Knot(self.home, 96)
        self.knot.show()
        self.addCleanup(self._away, self.knot)

    @staticmethod
    def _away(knot):
        knot.hide()
        knot.deleteLater()

    def go(self, seconds):
        for _ in range(round(seconds * 10)):
            self.now += 0.1
            if self.knot.timer.isActive():
                self.knot._tick()

    def colours(self):
        image = self.knot.grab().toImage()
        orange = blue = green = 0
        for y in range(0, image.height(), 2):
            for x in range(0, image.width(), 2):
                c = image.pixelColor(x, y)
                r, g, b = c.red(), c.green(), c.blue()
                orange += r > b + 60 and r > g
                blue += b > r + 60 and b > g
                green += g > r + 50 and g > b + 30
        return orange, blue, green

    def test_a_cold_knot_costs_nothing(self):
        self.go(3)
        self.assertFalse(self.knot.timer.isActive())
        self.assertEqual(self.knot.sway, 0.0)

    def test_it_moves_while_something_runs_and_comes_to_rest(self):
        for work in ((1,), (0, 1), (0, 0, True)):
            with self.subTest(work=work):
                before = self.knot.sway
                self.knot.set_work(*work)
                self.go(4)
                self.assertTrue(self.knot.timer.isActive())
                self.assertNotEqual(self.knot.sway, before)
                self.knot.set_work(0, 0, False)
                self.go(4)
                self.assertFalse(self.knot.timer.isActive())

    def test_both_kinds_share_the_wires(self):
        self.knot.set_work(20, 30)
        self.assertEqual((self.knot.play, self.knot.achievements, self.knot.count), (20, 12, 32))
        self.knot.set_work(99, 5)
        self.assertEqual((self.knot.play, self.knot.achievements), (32, 0))
        self.knot.set_work(-1, -1)
        self.assertEqual(self.knot.count, 0)

    def test_packages_stay_when_only_games_are_told(self):
        self.knot.set_work(1, 0, True)
        self.knot.set_work(2, 1)
        self.assertTrue(self.knot.packages)

    def test_every_kind_has_its_colour(self):
        for work, mine in (((32, 0, False), 0), ((0, 32, False), 1)):
            self.knot.set_work(*work)
            self.go(3)
            seen = self.colours()
            self.assertGreater(seen[mine], 20, (work, seen))
            self.assertGreater(seen[mine], 5 * seen[1 - mine], (work, seen))
        self.knot.set_work(0, 0, False)
        self.go(3)
        self.assertEqual(self.colours()[2], 0)
        self.knot.ring(self.k.PACKAGE)
        self.go(1.2)
        self.assertGreater(self.colours()[2], 5)

    def test_rings_follow_each_other_and_end(self):
        self.knot.ring(self.k.ACHIEVEMENT, 50)
        self.assertEqual(len(self.knot.rings), self.k.RINGS)
        starts = [at for _what, at in self.knot.rings]
        self.assertEqual(starts, sorted(starts, reverse=True))
        self.assertEqual(len(set(starts)), self.k.RINGS)
        self.go(self.k.RING_S + self.k.RINGS * self.k.RING_GAP_S + 3)
        self.assertEqual(self.knot.rings, [])
        self.assertFalse(self.knot.timer.isActive())

    def test_standing_still_shows_the_games_but_never_moves(self):
        self.knot.set_mode("still")
        self.knot.set_work(5)
        self.knot.ring(self.k.PACKAGE)
        self.go(2)
        self.assertEqual((self.knot.sway, self.knot.laps, self.knot.rings), (0.0, 0.0, []))
        self.assertEqual(sum(self.knot.level[self.k.PLAY]), 5.0)
        self.assertFalse(self.knot.timer.isActive())

    def test_off_and_unknown(self):
        self.knot.set_mode("off")
        self.assertTrue(self.knot.isHidden())
        self.assertFalse(self.knot.timer.isActive())
        self.knot.set_mode("what?")
        self.assertEqual(self.knot.mode, "alive")
        self.assertFalse(self.knot.isHidden())

    def test_hidden_it_gives_the_pictures_back(self):
        self.knot.set_work(3)
        self.go(1)
        self.knot.grab()
        self.assertTrue(self.knot._bodies)
        self.knot.hide()
        self.assertFalse(self.knot._bodies or self.knot._hot or self.knot.timer.isActive())

    def test_it_waits_when_it_may_not_move(self):
        self.knot.set_work(3)
        self.knot._may_move = lambda: False
        before = self.knot.laps
        self.go(1)
        self.assertEqual((self.knot.laps, self.knot.timer.interval()), (before, self.k.REST_MS))
        self.knot._may_move = lambda: True
        self.go(1)
        self.assertGreater(self.knot.laps, before)
        self.assertLess(self.knot.timer.interval(), self.k.REST_MS)

    def test_four_quick_clicks(self):
        from PySide6.QtCore import Qt
        from PySide6.QtTest import QTest
        calls = []
        self.knot.annoyed.connect(lambda: calls.append(1))

        def click(times, gap):
            for _ in range(times):
                QTest.mouseClick(self.knot, Qt.MouseButton.LeftButton)
                self.now += gap
        click(6, 2.0)
        self.assertEqual(calls, [])
        self.now += 10
        click(4, 0.2)
        self.assertEqual(calls, [1])

    def test_the_points_stay_on_their_wires_when_the_picture_starts_again(self):
        art, before = self.k.Art.get(), {}
        for lap in (0.3, 7.5, 20.1, 31.9):
            a, b = art.place(self.k.FRAMES - 1e-6, lap), art.place(0.0, lap + self.k.FLOW)
            for one, other in zip(a, b):
                self.assertAlmostEqual(one, other, places=3)
            step = max(abs(one - other) for one, other in zip(art.place(91.9, lap), art.place(92.1, lap)))
            self.assertLess(step, 0.01)
        self.knot.set_work(4)
        self.go(self.k.SWAY_S - 1)
        for _ in range(30):
            at = [self.k.Art.get().place(self.knot.sway * self.k.FRAMES, self.k.start(i) + self.knot.laps)[:2] for i in range(4)]
            if before:
                self.assertLess(max(abs(x - y) for p, q in zip(at, before["at"]) for x, y in zip(p, q)), 0.08)
            before["at"] = at
            self.go(0.1)
        self.assertLess(self.knot.sway, 0.5)

    def test_the_points_are_on_the_picture_and_spread(self):
        art = self.k.Art.get()
        for lap in (0.0, 5.5, 31.999, 32.0, 77.3):
            x, y, seen = art.place(95.9, lap)
            self.assertTrue(0 < x < 1 and 0 < y < 1 and 0 <= seen <= 1)
        firsts = sorted(self.k.start(i) % self.k.WIRES for i in range(8))
        self.assertLess(max(b - a for a, b in zip(firsts, firsts[1:])), 12)


@unittest.skipUnless(HAVE_QT, "PySide6 + PySide6-Fluent-Widgets not installed")
class KnotOnThePageTest(unittest.TestCase):
    def setUp(self):
        KnotTest.setUpClass.__func__(type(self))
        from steam_idle.config import Settings
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window as qw
        settings = Settings()
        settings.language = "de"
        settings.close_action = "quit"          # no question about the tray: nobody would answer it
        self.win = qw.MainWindow(settings, Translator("de"))
        self.win._save = lambda: None
        engine = self.win.live.engine
        engine._shutdown = lambda: None
        engine._load_library = lambda *_a, **_k: setattr(engine, "games", []) or engine._emit("library", [])
        self.addCleanup(self._close)

    def _close(self):
        self.win.close()
        self.win.deleteLater()

    def _size(self, *size):
        on_a_box(self.win, self.win.overview, *size)        # the screen of a test computer can be smaller than that
        self.win.show()
        end = time.monotonic() + 1
        while time.monotonic() < end:
            self.app.processEvents()

    def test_big_beside_the_buttons_or_small_in_the_card(self):
        page = self.win.overview
        self._size(1640, 1000)
        self.assertTrue(page.knot_big)
        self.assertEqual(page.knot.width(), page.KNOT)
        self._size(1000, 700)
        self.assertFalse(page.knot_big)
        self.assertIs(page.knot.parent(), page.card_running)
        self.assertLessEqual(page.knot.height(), page.card_running.height())
        self.win.set_option("qt_knot", "off")
        self.assertTrue(page.knot.isHidden())

    def test_in_a_low_window_the_list_keeps_its_rows(self):
        page = self.win.overview
        for width in (1190, 1250, 1400, 1700, 2100):
            with self.subTest(width=width):
                self.win.set_option("qt_knot", "off")
                self._size(width, 800)
                rows = page.table.height()
                self.win.set_option("qt_knot", "alive")
                self._size(width, 800)
                self.assertEqual(page.table.height(), rows)
        self.assertTrue(page.knot_big)

    def test_games_achievements_and_packages_reach_the_knot(self):
        from steam_idle.qt_ui.overview_page import ACHIEVEMENTS
        page = self.win.overview
        busy = lambda mode: SimpleNamespace(standby=False, active=4 if mode == ACHIEVEMENTS else 7, slots=32)  # noqa: E731
        with mock.patch.object(page, "_state", busy), mock.patch.object(page.knot, "ring") as ring:
            page.last = SimpleNamespace(unlocked=3)
            page._feed_knot()
            self.assertEqual((page.knot.play, page.knot.achievements), (7, 4))
            ring.assert_not_called()                # what was there before is no news
            page.last = SimpleNamespace(unlocked=5)
            page._feed_knot()
            ring.assert_called_once_with(1, 2)
            ring.reset_mock()
            page._knot_free(SimpleNamespace(claiming=True, claimed=10))
            page._knot_free(SimpleNamespace(claiming=True, claimed=11))
            ring.assert_called_once_with(2, 1)
            self.assertTrue(page.knot.packages)
            self.assertEqual(len(page.knot.toolTip().splitlines()), 3)
            page._knot_free(SimpleNamespace(claiming=False, claimed=0))     # the next run counts from the start
            self.assertEqual(ring.call_count, 1)
            self.assertFalse(page.knot.packages)
        page.last = None


if __name__ == "__main__":
    unittest.main()
