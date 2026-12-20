"""Tests for configurable continuous debug logging, redaction, restart spacing, and UI integration."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.debug_log import (  # noqa: E402
    BANNER_LINE,
    LOG_ALL,
    LOG_IMPORTANT,
    LOG_OFF,
    LVL_DEBUG,
    LVL_INFO,
    RESTART_BLANK_LINES,
    DebugLogger,
    format_file_size,
    format_settings_summary,
    normalize_log_level,
)
from steam_idle.scheduler import worker_command  # noqa: E402
from steam_idle.worker import parse_args  # noqa: E402


class TestDebugLogger(unittest.TestCase):
    def test_off_creates_no_file_and_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_OFF)
            logger.start_session(header_lines=["should not appear"])
            logger.debug("app", "debug line")
            logger.info("app", "info line")
            logger.warn("app", "warn line")
            logger.error("app", "error line")
            logger.end_session()
            self.assertFalse(log_path.exists())
            self.assertEqual(logger.file_size(), 0)

    def test_important_filters_out_debug_but_keeps_info_warn_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_IMPORTANT)
            logger.configure(app_version="0.24.0", start_session=True)
            logger.debug("free", "http page 1 verbose detail")
            logger.info("app", "Library loaded: 42 games")
            logger.warn("worker", "Worker exited with rc=3")
            logger.error("login", "DevTools port unreachable")
            logger.end_session()

            content = log_path.read_text(encoding="utf-8")
            self.assertIn("Session start: Steam Idle Automation v0.24.0", content)
            self.assertNotIn("http page 1 verbose detail", content)
            self.assertIn("[INFO ] [app] Library loaded: 42 games", content)
            self.assertIn("[WARN ] [worker] Worker exited with rc=3", content)
            self.assertIn("[ERROR] [login] DevTools port unreachable", content)
            self.assertIn("=== Session end (clean shutdown) ===", content)

    def test_all_logs_everything_including_debug_and_settings_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            settings = Settings(
                api_key="A" * 32,
                free_sessionid="sess_secret_123456",
                free_steam_login_secure="76561198000000001%7C%7CeyJhbGciOiJSUzI1NiJ9.SECRETTOKEN",
                debug_log_level=LOG_ALL,
            )
            summary = format_settings_summary(settings)
            self.assertNotIn("A" * 32, summary)
            self.assertNotIn("sess_secret_123456", summary)
            self.assertNotIn("SECRETTOKEN", summary)
            self.assertIn("api_key=<set len=32>", summary)
            self.assertIn("free_sessionid=<set len=18>", summary)
            # v3.7.0: every secret of config.json stays out of the log
            s2 = Settings(ai_key="sia_SECRETAIKEY", itad_key="ITADSECRET",
                          remote_token="TOKENSECRET", remote_pair_secret="PAIRSECRET")
            summary2 = format_settings_summary(s2)
            for secret in ("sia_SECRETAIKEY", "ITADSECRET", "TOKENSECRET", "PAIRSECRET"):
                self.assertNotIn(secret, summary2)
            self.assertIn("ai_key=<set len=15>", summary2)

            logger = DebugLogger(path=log_path, level=LOG_ALL)
            logger.configure(app_version="0.24.0", start_session=True, header_lines=[f"Settings: {summary}"])
            logger.debug("pool", "acquire OK appid=480 owner=idle (1/32)")
            logger.info("app", "Started idling")

            content = log_path.read_text(encoding="utf-8")
            self.assertIn("[DEBUG] [config] Settings:", content)
            self.assertIn("[DEBUG] [pool] acquire OK appid=480 owner=idle (1/32)", content)
            self.assertIn("[INFO ] [app] Started idling", content)

    def test_continuous_file_appends_blank_lines_on_every_restart(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"

            # First run
            run1 = DebugLogger(path=log_path, level=LOG_IMPORTANT)
            run1.configure(app_version="0.24.0", start_session=True)
            run1.info("app", "Run 1 event")
            run1.end_session()

            # Second run (restart)
            run2 = DebugLogger(path=log_path, level=LOG_ALL)
            run2.configure(app_version="0.24.0", start_session=True)
            run2.debug("sched", "Run 2 debug trace")
            run2.end_session()

            # Simulate a crashed file lacking a trailing newline before Run 3
            with open(log_path, "ab") as fh:
                fh.write(b"abrupt_line_without_newline")

            run3 = DebugLogger(path=log_path, level=LOG_IMPORTANT)
            run3.configure(app_version="0.24.0", start_session=True)
            run3.info("app", "Run 3 event")

            content = log_path.read_text(encoding="utf-8")
            self.assertIn("Run 1 event", content)
            self.assertIn("Run 2 debug trace", content)
            self.assertIn("Run 3 event", content)
            # Between Session 1 end and Session 2 banner there must be exactly RESTART_BLANK_LINES blank lines
            sep = "\n" + ("\n" * RESTART_BLANK_LINES) + BANNER_LINE
            self.assertIn("=== Session end (clean shutdown) ===" + sep, content)
            # Even after a crashed line without trailing \n, Run 3 still gets full blank-line separation
            self.assertIn("abrupt_line_without_newline" + sep, content)
            self.assertEqual(content.count("Session start: Steam Idle Automation v0.24.0"), 3)

    def test_live_level_transitions_and_clear_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_OFF)
            logger.info("app", "ignored while off")
            self.assertFalse(log_path.exists())

            # Switch off -> important mid-session: writes banner & starts logging
            self.assertTrue(logger.set_level(LOG_IMPORTANT))
            logger.debug("app", "still hidden in important")
            logger.info("app", "visible in important")

            # Switch important -> all: debug lines now captured
            self.assertTrue(logger.set_level(LOG_ALL, header_lines=["Settings: debug_log_level='all'"]))
            logger.debug("app", "visible in all")

            # Switch all -> off: records pause line, then writes nothing more
            self.assertTrue(logger.set_level(LOG_OFF))
            logger.error("app", "must not appear after off")

            content = log_path.read_text(encoding="utf-8")
            self.assertNotIn("ignored while off", content)
            self.assertNotIn("still hidden in important", content)
            self.assertIn("visible in important", content)
            self.assertIn("Log level changed: important -> all", content)
            self.assertIn("visible in all", content)
            self.assertIn("Log level changed: all -> off (file logging paused)", content)
            self.assertNotIn("must not appear after off", content)

            # Re-enable and clear file
            logger.set_level(LOG_IMPORTANT)
            self.assertTrue(logger.clear_file())
            cleared = log_path.read_text(encoding="utf-8")
            self.assertNotIn("visible in all", cleared)
            self.assertIn("Log file cleared by user.", cleared)

    def test_secret_redaction_covers_registered_and_pattern_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_ALL)
            api_key = "0123456789abcdef0123456789abcdef"
            cookie_val = "76561198012345678%7C%7CeyJhbGciOiJSUzI1NiJ9.supersecret"
            sess_val = "abcdef1234567890"
            logger.set_secrets([api_key, cookie_val, sess_val])
            logger.start_session()
            logger.debug("lib", f"GET https://api.steampowered.com/test?key={api_key}&format=json")
            logger.debug("free", f"Cookie: sessionid={sess_val}; steamLoginSecure={cookie_val}")
            logger.debug("free", "Unregistered token: 76561198999999999||raw_bearer_xyz123")
            logger.debug("lib", "Unregistered key: ?key=fedcba9876543210fedcba9876543210&x=1")

            content = log_path.read_text(encoding="utf-8")
            for forbidden in (api_key, cookie_val, sess_val, "supersecret", "raw_bearer_xyz123", "fedcba9876543210"):
                self.assertNotIn(forbidden, content)
            self.assertIn("<REDACTED>", content)
            self.assertIn("<REDACTED_STEAM_TOKEN>", content)

    def test_exception_logging_captures_traceback_and_redacts_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_IMPORTANT)
            logger.set_secrets(["TOPSECRET_COOKIE_999"])
            logger.start_session()
            try:
                raise RuntimeError("boom with TOPSECRET_COOKIE_999")
            except RuntimeError:
                logger.exception("crash", "Caught failure")

            content = log_path.read_text(encoding="utf-8")
            self.assertIn("[ERROR] [crash] Caught failure", content)
            self.assertIn("RuntimeError: boom with <REDACTED>", content)
            self.assertNotIn("TOPSECRET_COOKIE_999", content)

    def test_set_path_moves_logging_to_new_continuous_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "dir1" / "steam_idle.log"
            p2 = Path(tmp) / "dir2" / "steam_idle.log"
            logger = DebugLogger(path=p1, level=LOG_IMPORTANT)
            logger.start_session()
            logger.info("app", "in dir1")
            logger.set_path(p2)
            logger.info("app", "in dir2")
            self.assertIn("in dir1", p1.read_text(encoding="utf-8"))
            self.assertIn("Log file moved to:", p1.read_text(encoding="utf-8"))
            self.assertIn("in dir2", p2.read_text(encoding="utf-8"))

    def test_listener_receives_redacted_debug_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            log_path = Path(tmp) / "steam_idle.log"
            logger = DebugLogger(path=log_path, level=LOG_ALL)
            logger.set_secrets(["secret_pw_token"])
            seen: list[tuple[str, str, str, str]] = []
            logger.add_listener(lambda ts, sev, comp, msg: seen.append((ts, sev, comp, msg)))
            logger.debug("worker", "hello secret_pw_token")
            self.assertEqual(len(seen), 1)
            self.assertEqual(seen[0][1], LVL_DEBUG)
            self.assertEqual(seen[0][2], "worker")
            self.assertEqual(seen[0][3], "hello <REDACTED>")

    def test_helpers_normalize_and_format_size(self) -> None:
        self.assertEqual(normalize_log_level("OFF"), LOG_OFF)
        self.assertEqual(normalize_log_level("important"), LOG_IMPORTANT)
        self.assertEqual(normalize_log_level("ALL"), LOG_ALL)
        self.assertEqual(normalize_log_level("unknown"), LOG_IMPORTANT)
        self.assertEqual(format_file_size(512), "512 B")
        self.assertEqual(format_file_size(2048), "2.0 KB")
        self.assertEqual(format_file_size(2 * 1024 * 1024), "2.00 MB")

    def test_settings_debug_log_level_persistence_and_worker_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "config.json"
            s = Settings(debug_log_level=LOG_ALL)
            self.assertEqual(s.validate(), [])
            save_settings(s, cfg_path)
            loaded = load_settings(cfg_path)
            self.assertEqual(loaded.debug_log_level, LOG_ALL)

            s_bad = Settings(debug_log_level="bogus")
            self.assertIn("debug_log_level", s_bad.validate())

        cmd_normal = worker_command(480, 60.0, False, None, None, frozen=False)
        cmd_debug = worker_command(480, 60.0, False, None, None, frozen=False, debug=True)
        self.assertNotIn("--debug", cmd_normal)
        self.assertIn("--debug", cmd_debug)

        parsed = parse_args(["--appid", "480", "--minutes", "1", "--debug"])
        self.assertTrue(parsed.debug)
        parsed_default = parse_args(["--appid", "480", "--minutes", "1"])
        self.assertFalse(parsed_default.debug)

    def test_gui_log_tab_and_live_debug_toggle_isolated(self) -> None:
        """Smoke test Settings + Log tab debug controls in an isolated temp folder."""
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level = dlog.level
        orig_path = dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                tmp_dir = Path(tmp)
                cfg.set_data_dir(tmp_dir)
                save_settings(Settings(debug_log_level=LOG_IMPORTANT, steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    # Log file created with session banner in isolated temp dir
                    self.assertTrue(cfg.LOG_FILE.is_file())
                    self.assertEqual(app._selected_debug_level(), LOG_IMPORTANT)

                    # Switch live to ALL and enable in-window debug display
                    app.vars["debug_log_level"].set(app._debug_labels[LOG_ALL])
                    app._on_debug_level_changed()
                    self.assertEqual(app.settings.debug_log_level, LOG_ALL)
                    self.assertTrue(dlog.is_all())

                    app.vars["log_show_debug"].set(True)
                    app._on_toggle_show_debug()
                    dlog.debug("test_sub", "live_debug_marker_42")
                    # Drain queued UI events
                    while not app.events.empty():
                        kind, *data = app.events.get_nowait()
                        if kind == "debug_ui":
                            app._append_box_line(data[0], data[1], tag="debug")
                    box_text = app.log_box.get("1.0", "end")
                    self.assertIn("[DEBUG/test_sub] live_debug_marker_42", box_text)
                    self.assertIn("live_debug_marker_42", cfg.LOG_FILE.read_text(encoding="utf-8"))

                    # Switch to OFF and confirm info label reflects Off
                    app.vars["debug_log_level"].set(app._debug_labels[LOG_OFF])
                    app._on_debug_level_changed()
                    self.assertTrue(dlog.is_off())
                    self.assertIn(str(cfg.LOG_FILE), app.log_file_info_var.get())
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
