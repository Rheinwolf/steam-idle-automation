"""Tests for the library sources (installed apps, merging) and the overview rows."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import (KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, Game,  # noqa: E402
                                find_steam_folder, installed_apps, library_folders, merge_library)
from steam_idle.progress import (ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_OPEN, ROW_RUNNING,  # noqa: E402
                                 ROW_WAITING, build_view)
from steam_idle.scheduler import JobView, SKIP_FILTERED, Snapshot, passes_filter, select_games  # noqa: E402


def manifest(folder: Path, appid: int, name: str) -> None:
    (folder / "steamapps").mkdir(parents=True, exist_ok=True)
    (folder / "steamapps" / f"appmanifest_{appid}.acf").write_text(
        f'"AppState"\n{{\n\t"appid"\t\t"{appid}"\n\t"name"\t\t"{name}"\n\t"StateFlags"\t\t"4"\n}}\n')


class InstalledAppsTests(unittest.TestCase):
    def test_scan_all_library_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam, second = Path(tmp) / "Steam", Path(tmp) / "Games Lib"
            manifest(steam, 431960, "Wallpaper Engine")
            manifest(steam, 228980, "Steamworks Common Redistributables")
            manifest(second, 1840, "Source Filmmaker")
            manifest(second, 1493710, "Proton Experimental")
            escaped = str(second).replace("\\", "\\\\")
            (steam / "steamapps" / "libraryfolders.vdf").write_text(
                f'"libraryfolders"\n{{\n\t"0"\n\t{{\n\t\t"path"\t\t"{steam}"\n\t}}\n'
                f'\t"1"\n\t{{\n\t\t"path"\t\t"{escaped}"\n\t}}\n}}\n')
            self.assertEqual(library_folders(steam), [steam, second])
            apps = sorted(installed_apps(steam), key=lambda g: g.appid)
            self.assertEqual([(g.appid, g.name, g.kind) for g in apps],
                             [(1840, "Source Filmmaker", KIND_APP), (431960, "Wallpaper Engine", KIND_APP)])
            self.assertEqual(find_steam_folder(str(steam)), steam)

    def test_no_steam(self):
        self.assertEqual(installed_apps(None), [])


class MergeTests(unittest.TestCase):
    def test_first_source_wins_and_extra_ids(self):
        owned = [Game(10, "Portal", 60)]
        free = [Game(10, "Portal", 60), Game(20, "Free Game")]
        installed = [Game(10, "Portal"), Game(30, "Some Tool"), Game(40, "Named by manifest")]
        merged = {g.appid: g for g in merge_library(owned, free, installed, [40, 50])}
        self.assertEqual(merged[10].kind, KIND_GAME)
        self.assertEqual(merged[10].playtime_minutes, 60)
        self.assertEqual(merged[20].kind, KIND_FREE)
        self.assertEqual(merged[30].kind, KIND_APP)
        self.assertEqual(merged[40].kind, KIND_APP)
        self.assertEqual((merged[50].kind, merged[50].name), (KIND_EXTRA, "App 50"))


class FilterTests(unittest.TestCase):
    def test_type_and_name(self):
        s = Settings(include_apps=False, name_filter="port", excluded=[])
        self.assertTrue(passes_filter(Game(1, "Portal 2"), s))
        self.assertFalse(passes_filter(Game(2, "Hades"), s))
        self.assertFalse(passes_filter(Game(3, "Portal Tool", kind=KIND_APP), s))
        sel = select_games([Game(1, "Portal 2"), Game(2, "Hades")], set(), s)
        self.assertEqual([g.appid for g in sel.todo], [1])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_FILTERED]], [2])


class ViewTests(unittest.TestCase):
    def test_rows_and_overall(self):
        s = Settings(skip_above_hours=10, excluded=[5], include_apps=False)
        games = [Game(1, "running", 4 * 60), Game(2, "waiting"), Game(3, "done", 12 * 60), Game(4, "open", 6 * 60),
                 Game(5, "excluded"), Game(6, "tool", kind=KIND_APP)]
        snap = Snapshot([JobView(1, "running", "running", 3600, 3600, 7200)], [Game(2, "waiting")], [], 0, 2, 0,
                        completed={4: 1800})
        view = build_view(games, s, set(), snap, {4: 1800}, active=True)
        states = {r.appid: r.state for r in view.rows}
        self.assertEqual(states, {1: ROW_RUNNING, 2: ROW_WAITING, 3: ROW_DONE, 4: ROW_OPEN,
                                  5: ROW_EXCLUDED, 6: ROW_FILTERED})
        played = {r.appid: round(r.played_hours, 2) for r in view.rows}
        self.assertEqual(played[1], 5.0)  # 4 h from Steam + 1 h idled now
        self.assertEqual(played[4], 7.0)  # 6 h + 2 × 30 min from earlier runs
        self.assertEqual([r.appid for r in view.rows][:2], [1, 2])  # running first, then waiting
        # counted: 1 (0.5), 2 (0), 3 (1), 4 (0.7) -> 2.2 / 4
        self.assertEqual(view.counted, 4)
        self.assertEqual(view.done, 1)
        self.assertAlmostEqual(view.fraction, 2.2 / 4)

    def test_without_target_uses_done_list(self):
        view = build_view([Game(1, "a"), Game(2, "b")], Settings(skip_above_hours=0, excluded=[]), {1}, None)
        self.assertEqual({r.appid: r.state for r in view.rows}, {1: ROW_DONE, 2: ROW_OPEN})
        self.assertAlmostEqual(view.fraction, 0.5)


if __name__ == "__main__":
    unittest.main()
