"""v5.0.8: one entry in the taskbar settings of Windows, and it stays switched on."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg, tray_places as tp  # noqa: E402

FOLDER = r"\Steam Idle Automation (Python-Tkinter)" + "\\"
EXE = r"C:\Program Files" + FOLDER + "SteamIdleAutomation.exe"
SHORT = "{6D809377-6AF0-444B-8957-A3773F02200E}" + FOLDER + "SteamIdleAutomation.exe"


class FakeRegistry:
    def __init__(self, *cards):
        self.all = {c.key: c for c in cards}
        self.locked = set()

    def cards(self):
        return list(self.all.values())

    def remove(self, card):
        if card.key in self.locked:
            raise PermissionError(card.key)
        del self.all[card.key]

    def set_tick(self, card):
        self.all[card.key] = tp.Card(card.key, card.path, card.uid, 1)


def card(key, path=SHORT, uid=0, tick=None):
    return tp.Card(key, path, uid, tick)


OTHERS = (card("other", r"C:\Apps\Other.exe"), card("other-old", r"C:\Apps\Other.exe.sia-old3", 1),
          card("second copy", r"D:\Portable\SteamIdleAutomation.exe"),
          card("second copy old", r"D:\Portable\SteamIdleAutomation.exe.sia-old", 1),
          card("longer name", SHORT + ".sia-older", 1), card("no path", "", 1), card("only a folder", SHORT[:38], 1))


class TidyTests(unittest.TestCase):
    def tidy(self, reg, remembered=False, keep=True):
        return tp.tidy(remembered, keep, EXE, reg)

    def test_the_list_from_the_photo(self):
        ghosts = [card(f"g{n}", f"{SHORT}.sia-old{n or ''}", 1) for n in range(14)]
        reg = FakeRegistry(card("new"), card("old window", uid=1, tick=1), *ghosts, *OTHERS)
        self.assertEqual(self.tidy(reg), (True, True))      # the tick of the old window moves over
        self.assertEqual(set(reg.all), {"new", *(c.key for c in OTHERS)})
        self.assertEqual(reg.all["new"].tick, 1)
        self.assertEqual([c for c in reg.cards() if c.key != "new"], list(OTHERS))
        self.assertEqual(self.tidy(reg, True), (True, False))

    def test_a_lost_tick_comes_back_a_removed_one_does_not(self):
        lost = FakeRegistry(card("new"))
        self.assertEqual(self.tidy(lost, remembered=True), (True, True))
        off = FakeRegistry(card("new", tick=0))
        self.assertEqual(self.tidy(off, remembered=True), (False, False))
        self.assertEqual(off.all["new"].tick, 0)
        never = FakeRegistry(card("new"))
        self.assertEqual(self.tidy(never), (False, False))
        self.assertIsNone(never.all["new"].tick)

    def test_switched_off_in_the_settings(self):
        reg = FakeRegistry(card("new"), card("ghost", SHORT + ".sia-old", 1))
        self.assertEqual(self.tidy(reg, True, keep=False), (True, False))
        self.assertIsNone(reg.all["new"].tick)
        self.assertNotIn("ghost", reg.all)

    def test_before_windows_knows_the_new_icon(self):
        reg = FakeRegistry(card("old window", uid=1, tick=1))
        self.assertEqual(self.tidy(reg), (True, False))
        self.assertIn("old window", reg.all)                # the only one that knows
        reg.all["new"] = card("new")
        self.assertEqual(self.tidy(reg, True), (True, True))
        self.assertEqual(set(reg.all), {"new"})
        self.assertEqual(self.tidy(FakeRegistry(), True), (None, False))

    def test_whole_paths_and_locked_entries(self):
        reg = FakeRegistry(card("new", EXE.upper(), tick=1), card("ghost", EXE + ".sia-old2", 1), card("g2", EXE + ".sia-old", 1))
        reg.locked = {"ghost"}
        self.assertEqual(self.tidy(reg), (True, False))
        self.assertEqual(set(reg.all), {"new", "ghost"})

    def test_from_the_source_code_nothing_is_touched(self):
        with mock.patch.object(tp, "Registry", side_effect=AssertionError):
            self.assertEqual(tp.tidy(True), (None, False))

    def test_settings(self):
        s = cfg.Settings()
        self.assertEqual((s.tray_keep_shown, s.tray_shown), (True, False))


@unittest.skipUnless(sys.platform == "win32", "the registry of Windows")
class RegistryTests(unittest.TestCase):
    def test_real_registry(self):
        import winreg
        key = r"Software\SteamIdleAutomation-Test\NotifyIconSettings"
        with mock.patch.object(tp, "KEY", key):
            self.addCleanup(lambda: [winreg.DeleteKey(winreg.HKEY_CURRENT_USER, k) for k in (key, key.rpartition("\\")[0])])
            for name, path, uid in (("11", SHORT, 0), ("12", SHORT + ".sia-old4", 1), ("13", SHORT, 1)):
                with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key + "\\" + name) as k:
                    winreg.SetValueEx(k, "ExecutablePath", 0, winreg.REG_SZ, path)
                    winreg.SetValueEx(k, "UID", 0, winreg.REG_DWORD, uid)
            self.assertEqual(tp.tidy(True, True, EXE, tp.Registry()), (True, True))
            self.assertEqual(tp.Registry().cards(), [tp.Card("11", SHORT, 0, 1)])
            winreg.DeleteKey(winreg.HKEY_CURRENT_USER, key + r"\11")


if __name__ == "__main__":
    unittest.main()
