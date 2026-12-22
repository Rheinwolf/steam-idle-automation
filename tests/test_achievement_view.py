"""Achievement view (#11): worker lines, global percentages, planning, worker CLI, GUI smoke test."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import achievement_view as av
from steam_idle import worker


def _item(name: str, achieved: bool = False, protected: bool = False, **extra) -> str:
    data = {"name": name, "display": extra.pop("display", name.title()), "desc": "d",
            "hidden": False, "achieved": achieved, "unlocktime": 1700000000 if achieved else 0,
            "protected": protected, **extra}
    return "[480] ACH_ITEM " + json.dumps(data, ensure_ascii=False)


class AchievementViewTests(unittest.TestCase):
    def test_parse_worker_output(self) -> None:
        lines = [
            "[480] STATUS starting duration=5s",
            _item("ACH_WIN", achieved=True, display="Sieg 🏆"),
            _item("ACH_SERVER", protected=True),
            "[480] ACH_ITEM {broken json",
            "[480] ACH_LIST_DONE 2",
            "[480] ACH_SET unlocked ACH_A",
            "[480] ACH_SET protected ACH_SERVER",
            "[480] ACH_SET_DONE 1/2",
        ]
        res = av.parse_worker_output(lines)
        self.assertTrue(res.listed)
        self.assertEqual([r.name for r in res.rows], ["ACH_WIN", "ACH_SERVER"])
        self.assertEqual(res.rows[0].display, "Sieg 🏆")
        self.assertTrue(res.rows[0].achieved)
        self.assertTrue(res.rows[1].protected)
        self.assertEqual(res.changes, [("ACH_A", "unlocked"), ("ACH_SERVER", "protected")])
        self.assertEqual(res.error, "")

    def test_parse_error_line(self) -> None:
        res = av.parse_worker_output(["[7] STATUS error SteamAPI_InitFlat failed: no license"])
        self.assertEqual(res.error, "SteamAPI_InitFlat failed: no license")
        self.assertFalse(res.listed)

    def test_global_percentages(self) -> None:
        payload = {"achievementpercentages": {"achievements": [
            {"name": "A", "percent": "12.5"}, {"name": "B", "percent": 3}, {"name": "C", "percent": "x"},
        ]}}
        pct = av.parse_global_percentages(payload)
        self.assertEqual(pct, {"A": 12.5, "B": 3.0})
        self.assertEqual(av.parse_global_percentages({}), {})
        rows = [av.AchievementRow("A", "A"), av.AchievementRow("Z", "Z")]
        av.apply_percentages(rows, pct)
        self.assertEqual(rows[0].percent, 12.5)
        self.assertIsNone(rows[1].percent)

    def test_plan_changes_and_summary(self) -> None:
        rows = [av.AchievementRow("A", "A", achieved=True), av.AchievementRow("B", "B"),
                av.AchievementRow("P", "P", protected=True)]
        self.assertEqual(av.plan_changes(rows, ["A", "B", "P"], unlock=True), ["B"])
        self.assertEqual(av.plan_changes(rows, ["A", "B", "P"], unlock=False), ["A"])
        self.assertEqual(av.plan_changes(rows, [], unlock=True), [])
        self.assertEqual(av.summary(rows), (1, 3, 1))
        self.assertEqual(av.format_unlock_time(0), "")
        self.assertRegex(av.format_unlock_time(1700000000), r"^\d{4}-\d\d-\d\d \d\d:\d\d$")

    def test_manage_command(self) -> None:
        cmd = av.manage_command(480, list_all=True, unlock=["A", "B"], lock=["C"], dll="x.dll",
                                steam_path=" C:/Steam ", frozen=True)
        self.assertEqual(cmd[1], "--worker")
        self.assertIn("--list-achievements", cmd)
        self.assertEqual(cmd[cmd.index("--unlock") + 1], "A,B")
        self.assertEqual(cmd[cmd.index("--lock") + 1], "C")
        self.assertEqual(cmd[cmd.index("--steam-path") + 1], "C:/Steam")
        plain = av.manage_command(480, frozen=False)
        self.assertEqual(plain[1:3], ["-m", "steam_idle.worker"])
        self.assertNotIn("--unlock", plain)

    def test_worker_args(self) -> None:
        args = worker.parse_args(["--appid", "480", "--list-achievements"])
        self.assertTrue(args.manage)
        self.assertEqual(args.seconds, 0.0)
        self.assertFalse(args.achievements)
        args = worker.parse_args(["--appid", "480", "--unlock", "A, B,A", "--lock", ",C,"])
        self.assertEqual(args.unlock_names, ["A", "B"])
        self.assertEqual(args.lock_names, ["C"])
        self.assertEqual(args.seconds, worker.ACHIEVEMENT_FLUSH_SECONDS)
        args = worker.parse_args(["--appid", "480", "--minutes", "3"])
        self.assertFalse(args.manage)
        self.assertEqual(worker.split_names(""), [])

    def test_worker_manage_mode_with_fake_steam(self) -> None:
        class FakeSteam:
            def __init__(self) -> None:
                self.calls: list = []
                self.shut = False

            def list_achievements(self, skip=None):
                return [{"name": "A", "display": "A", "desc": "", "hidden": False,
                         "achieved": False, "unlocktime": 0, "protected": False}]

            def set_achievements(self, unlock, lock, skip=None):
                self.calls.append((list(unlock), list(lock)))
                return [(n, "unlocked") for n in unlock] + [(n, "locked") for n in lock]

            def run_callbacks(self) -> None:
                pass

            def shutdown(self) -> None:
                self.shut = True

        printed: list[str] = []
        args = worker.parse_args(["--appid", "480", "--list-achievements", "--unlock", "A", "--lock", "B"])
        args.seconds = 0.0
        fake = FakeSteam()
        with mock.patch.object(worker, "say", lambda _a, m: printed.append(m)), \
                mock.patch.object(worker, "_protected_names", lambda *_a: set()):
            code = worker._manage_achievements(fake, args, lambda: False, "SteamAPI_InitFlat", "steam_api64.dll")
        self.assertEqual(code, worker.EXIT_OK)
        self.assertTrue(fake.shut)
        self.assertEqual(fake.calls, [(["A"], ["B"])])
        res = av.parse_worker_output(printed)
        self.assertTrue(res.listed)
        self.assertEqual(res.changes, [("A", "unlocked"), ("B", "locked")])
        self.assertIn("ACH_SET_DONE 2/2", printed)
        self.assertIn("STATUS finished", printed)

    def test_gui_window_lists_and_locks(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        calls: list[dict] = []

        def fake_run(appid, **kw):
            calls.append(kw)
            rows = [av.AchievementRow("A", "Alpha", achieved=True, unlocktime=1700000000),
                    av.AchievementRow("B", "Beta"), av.AchievementRow("P", "Protected", protected=True)]
            changes = [(n, "locked") for n in kw.get("lock", ())]
            return av.WorkerResult(rows if kw.get("list_all") else [], changes, bool(kw.get("list_all")))

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    with mock.patch.object(app_mod, "run_worker", fake_run), \
                            mock.patch.object(app_mod, "fetch_global_percentages", lambda _a: {"B": 7.5}), \
                            mock.patch.object(App, "_dll", lambda self: "fake.dll"), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_achievement_view(480, "Spacewar")
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def tree_of(widget):
                            for child in widget.winfo_children():
                                if child.winfo_class() == "Treeview":
                                    return child
                                found = tree_of(child)
                                if found is not None:
                                    return found
                            return None

                        tree = tree_of(win)

                        def pump(cond) -> None:
                            end = time.monotonic() + 5
                            while time.monotonic() < end and not cond():
                                root.update()
                                time.sleep(0.02)

                        pump(lambda: len(tree.get_children()) == 3)
                        self.assertEqual(list(tree.get_children()), ["A", "B", "P"])
                        self.assertEqual(tree.set("B", "percent"), "7.5 %")
                        self.assertEqual(tree.set("P", "state"), "🔒✗")
                        tree.selection_set(["A", "P"])
                        def buttons_of(widget):
                            for child in widget.winfo_children():
                                if child.winfo_class() == "TButton":
                                    yield child
                                yield from buttons_of(child)

                        guide = [b for b in buttons_of(win) if str(b.cget("text")) == app.t("xt_guide_btn")][0]
                        tree.selection_set(["B"])
                        with mock.patch.object(app_mod.webbrowser, "open") as opened:
                            guide.invoke()
                        self.assertIn("/app/480/guides/", opened.call_args[0][0])
                        self.assertIn("Beta", opened.call_args[0][0])
                        tree.selection_set(["A", "P"])
                        lock_btn = [b for b in buttons_of(win) if str(b.cget("text")).startswith("✗")][0]
                        lock_btn.invoke()
                        pump(lambda: len(calls) >= 3)
                        self.assertEqual(calls[1].get("lock"), ["A"])  # protected one left out
                        self.assertTrue(calls[2].get("list_all"))       # reloaded afterwards
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
