"""Welcome screen (v4.7.7), the part without Qt: when it opens, its options, its pictures, the handover."""
import os
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import autostart, config as cfg, store_pictures, welcome, window_choice
from steam_idle.i18n_welcome import KEYS, TEXTS

BIG = b"x" * 4096


class OptionsTest(unittest.TestCase):
    def test_every_option_is_in_the_config(self):
        saved = {k: getattr(cfg.Settings(), k) for k in welcome.DEFAULTS}
        self.assertEqual(saved, welcome.DEFAULTS)

    def test_nonsense_becomes_something_that_works(self):
        got = welcome.options_from({"welcome_show": "sometimes", "welcome_speed": 9999, "welcome_fps": "abc",
                                    "welcome_tour": "yes", "welcome_skip_games": ["10", "x", 20],
                                    "welcome_auto_seconds": float("inf"), "welcome_pick": "dog"})
        self.assertEqual(got["welcome_show"], "first")
        self.assertEqual(got["welcome_speed"], 300)
        self.assertEqual(got["welcome_fps"], 60)
        self.assertIs(got["welcome_tour"], True)
        self.assertEqual(got["welcome_skip_games"], [10, 20])
        self.assertEqual((got["welcome_auto_seconds"], got["welcome_pick"]), (0, "played"))

    def test_every_language_has_every_text(self):
        self.assertEqual(len(TEXTS), 17)
        for lang, texts in TEXTS.items():
            self.assertEqual(set(texts), set(KEYS), lang)
            self.assertTrue(all(v.strip() for v in texts.values()), lang)
            self.assertFalse([v for v in texts.values() if "{" in v], lang)


class WantedTest(unittest.TestCase):
    def setUp(self):
        patch = mock.patch.dict(os.environ)
        patch.start()
        self.addCleanup(patch.stop)
        os.environ.pop(welcome.ENV_OFF, None)

    def wanted(self, *argv, **opts):
        return welcome.wanted(argv, {**welcome.DEFAULTS, **opts})

    def test_once_always_never(self):
        self.assertTrue(self.wanted())
        self.assertFalse(self.wanted(welcome_seen=welcome.EDITION))
        self.assertTrue(self.wanted(welcome_seen=welcome.EDITION, welcome_show="always"))
        self.assertFalse(self.wanted(welcome_show="never"))

    def test_nobody_is_kept_waiting(self):
        for argv in ((autostart.FLAG,), ("--after-update", "12"), ("--qt-smoke-test",)):
            self.assertFalse(self.wanted(*argv, welcome_show="always"), argv)
        os.environ[welcome.ENV_OFF] = "1"
        self.assertFalse(self.wanted(welcome_show="always"))


class HandoverTest(unittest.TestCase):
    """``show_first`` with small stand-in programs instead of the real screen."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.config = Path(tmp.name) / "config.json"
        for patch in (mock.patch.object(welcome, "wanted", lambda *_a: True),
                      mock.patch.object(welcome, "_old_data_waits", lambda: False),
                      mock.patch.object(cfg, "CONFIG_FILE", self.config),
                      mock.patch.object(window_choice, "problem", lambda: "")):
            patch.start()
            self.addCleanup(patch.stop)
        self.addCleanup(setattr, welcome, "_open", None)

    def run_with(self, code):
        with mock.patch.object(welcome, "command", lambda *_more: [sys.executable, "-c", code]):
            return welcome.show_first([])

    def test_go_waits_for_the_window(self):
        self.assertTrue(self.run_with("import sys; print('noise'); print('go', flush=True); sys.stdin.read()"))
        process = welcome._open
        self.assertIsNone(process.poll(), "the screen stays until the window is there")
        welcome.window_ready()
        self.assertEqual(process.wait(20), 0)
        process.stdout.close()
        welcome.window_ready()      # a second time does nothing

    def test_closed_means_no_program(self):
        self.assertFalse(self.run_with("print('stop')"))

    def test_a_crash_opens_the_program(self):
        self.assertTrue(self.run_with("raise SystemExit(3)"))
        self.assertIsNone(welcome._open)
        with mock.patch.object(welcome, "command", lambda *_more: ["/does/not/exist"]):
            self.assertTrue(welcome.show_first([]))
        with mock.patch.object(window_choice, "problem", lambda: "no PySide6"):
            self.assertTrue(self.run_with("print('stop')"))

    def test_folders_that_still_move_come_first(self):
        with mock.patch("steam_idle.folder_move.pending", lambda: True):
            self.assertTrue(self.run_with("print('stop')"))
        self.assertFalse(self.config.exists())

    def test_the_assistant_beside_the_program_says_what_was_chosen(self):
        def ask(code):
            with mock.patch.object(welcome, "command", lambda *_more: [sys.executable, "-c", code]):
                return welcome.again()
        said = 'import json; print("noise"); print(json.dumps({"ai_enabled": True}))'
        self.assertEqual(ask(said), {"ai_enabled": True})
        for code in ("print('stop')", "print('{broken')", "raise SystemExit(3)"):
            self.assertEqual(ask(code), {}, code)

    def test_open_window_ends_when_the_screen_was_closed(self):
        with mock.patch.object(welcome, "show_first", lambda _argv: False), \
                mock.patch.object(window_choice, "problem", side_effect=AssertionError):
            self.assertEqual(window_choice.open_window(), 0)


class PicturesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.steam = Path(tmp.name) / "steam"
        self.cache = self.steam / "appcache" / "librarycache"
        self.own = Path(tmp.name) / "cache"
        for patch in (mock.patch.object(welcome, "find_steam_folder", lambda _p: self.steam),
                      mock.patch.object(welcome, "read_local_playtimes", lambda *_a: self.played),
                      mock.patch.object(cfg, "CACHE_DIR", self.own)):
            patch.start()
            self.addCleanup(patch.stop)
        self.played = {}

    def put(self, name, data=BIG):
        file = self.cache / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)

    def test_all_three_layouts_of_the_steam_client(self):
        self.put("10_library_600x900.jpg")
        self.put("20/library_600x900.jpg")
        self.put("30/0a1b/library_capsule.jpg")
        self.put("40/library_600x900.jpg", b"tiny")
        self.put("assetcache.vdf")
        self.assertEqual(set(welcome.steam_pictures(self.steam, welcome.TALL)), {10, 20, 30})
        self.assertEqual(welcome.steam_pictures(None, welcome.TALL), {})

    def choose(self, **opts):
        kind, files = welcome.choose_pictures(cfg.Settings(), {**welcome.DEFAULTS, **opts}, random.Random(1))
        return kind, {int(f.parent.name) for f in files}

    def test_most_played_and_skipped_games(self):
        for appid in range(1, 21):
            self.put(f"{appid}/library_600x900.jpg")
        self.played = {5: 900, 6: 800, 7: 700, 8: 1}
        self.assertEqual(self.choose(welcome_pictures=3), ("tall", {5, 6, 7}))
        self.assertEqual(self.choose(welcome_pictures=3, welcome_skip_games=[6]), ("tall", {5, 7, 8}))
        self.assertEqual(len(self.choose(welcome_pick="random", welcome_pictures=9)[1]), 9)
        self.assertEqual(self.choose(welcome_pictures=0), ("tall", set()))

    def test_no_pictures(self):
        self.assertEqual(self.choose(), ("tall", set()))

    def test_own_cache_helps_out(self):
        folder = self.own / welcome.pictures.FOLDER
        folder.mkdir(parents=True)
        for appid in range(1, 9):
            (folder / f"{appid}.jpg").write_bytes(BIG)
        kind, files = welcome.choose_pictures(cfg.Settings(), welcome.DEFAULTS)
        self.assertEqual((kind, len(files)), ("wide", 8))

    def test_pictures_of_the_lists_help_out_too(self):
        archive = store_pictures.Archive(self.own / store_pictures.FILE_NAME)
        for appid in range(1, 9):
            archive.keep(appid, BIG)
        archive.close()
        self.played = {a: a for a in range(1, 7)}
        kind, files = welcome.choose_pictures(cfg.Settings(), welcome.DEFAULTS)
        self.assertEqual((kind, files), ("wide", [BIG] * 6), "only games somebody has played")


if __name__ == "__main__":
    unittest.main()
