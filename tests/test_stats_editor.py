"""Stats editor (B): schema, planning against the options, backups, worker lines and CLI, fake Steam."""

from __future__ import annotations

import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import stats_editor as se  # noqa: E402
from steam_idle import worker  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


def _bvdf(obj: dict) -> bytes:
    """Tiny binary-VDF writer (strings, ints, floats, nested dicts)."""
    out = bytearray()
    for key, val in obj.items():
        k = key.encode("utf-8") + b"\0"
        if isinstance(val, dict):
            out += b"\x00" + k + _bvdf(val)
        elif isinstance(val, bool) or isinstance(val, int):
            out += b"\x02" + k + struct.pack("<i", int(val))
        elif isinstance(val, float):
            out += b"\x03" + k + struct.pack("<f", val)
        else:
            out += b"\x01" + k + str(val).encode("utf-8") + b"\0"
    return bytes(out + b"\x08")


SCHEMA = {"480": {"gamename": "Spacewar", "stats": {
    "1": {"type": "INT", "name": "KILLS", "display": {"name": {"english": "Kills", "german": "Abschüsse"}},
          "min": "0", "max": "1000", "default": "0", "incrementonly": "1", "maxchange": "50"},
    "2": {"type": "FLOAT", "name": "FEET", "display": {"name": "Feet traveled"}, "default": "0"},
    "3": {"type": "AVGRATE", "name": "RATE", "display": {"name": "Rate"}},
    "4": {"type_int": 1, "name": "OLD_STYLE", "permission": 2},
    "5": {"type": "ACHIEVEMENTS", "id": 5, "bits": {"0": {"name": "ACH_WIN"}}},
}}}


def _rows() -> list[se.StatRow]:
    return [
        se.StatRow("KILLS", "Kills", "int", 10, 0, 0, 1000, 50, True, False),
        se.StatRow("FEET", "Feet", "float", 2.5),
        se.StatRow("RATE", "Rate", "avgrate", 0.3),
        se.StatRow("SRV", "Server", "int", 4, protected=True),
    ]


class SchemaTests(unittest.TestCase):
    def test_parse_stat_schema(self) -> None:
        defs = se.parse_stat_schema(_bvdf(SCHEMA), 480, "german")
        by = {d.name: d for d in defs}
        self.assertEqual(sorted(by), ["FEET", "KILLS", "OLD_STYLE", "RATE"])  # achievement bits left out
        self.assertEqual(by["KILLS"].kind, "int")
        self.assertEqual(by["KILLS"].display, "Abschüsse")
        self.assertEqual((by["KILLS"].min, by["KILLS"].max, by["KILLS"].max_change), (0, 1000, 50))
        self.assertTrue(by["KILLS"].increment_only)
        self.assertEqual(by["FEET"].kind, "float")
        self.assertEqual(by["FEET"].display, "Feet traveled")
        self.assertEqual(by["RATE"].kind, "avgrate")
        self.assertTrue(by["OLD_STYLE"].protected)
        self.assertIsNone(by["FEET"].max)

    def test_read_stat_schema_missing_file(self) -> None:
        self.assertEqual(se.read_stat_schema(Path(tempfile.mkdtemp()), 480), [])
        self.assertEqual(se.read_stat_schema(None, 480), [])


class OptionTests(unittest.TestCase):
    def test_defaults_and_broken_values(self) -> None:
        opts = se.normalize_options({"stats_confirm": "sometimes", "stats_backup_keep": "abc",
                                     "stats_save_wait_seconds": 999, "stats_warn_percent": -3,
                                     "stats_edit_protected": "yes", "achv_default_filter": "x"})
        self.assertEqual(opts["stats_confirm"], "always")
        self.assertEqual(opts["stats_backup_keep"], 20)
        self.assertEqual(opts["stats_save_wait_seconds"], 120)
        self.assertEqual(opts["stats_warn_percent"], 0.0)
        self.assertTrue(opts["stats_edit_protected"])
        self.assertEqual(opts["achv_default_filter"], "all")
        self.assertEqual(set(opts), set(se.DEFAULTS))

    def test_settings_have_every_option(self) -> None:
        from steam_idle.config import Settings
        s = Settings()
        for key, default in se.DEFAULTS.items():
            self.assertEqual(getattr(s, key), default, key)


class ValueTests(unittest.TestCase):
    def test_parse_value(self) -> None:
        self.assertEqual(se.parse_value("1 000", "int"), 1000)
        self.assertEqual(se.parse_value("1,5", "float"), 1.5)
        self.assertEqual(se.parse_value("1,234.5", "float"), 1234.5)
        self.assertIsNone(se.parse_value("1.5", "int"))
        self.assertIsNone(se.parse_value("abc", "float"))
        self.assertIsNone(se.parse_value("inf", "float"))
        self.assertIsNone(se.parse_value("99999999999", "int"))

    def test_format_value(self) -> None:
        self.assertEqual(se.format_value(3.0, "int"), "3")
        self.assertEqual(se.format_value(1.23456, "float", 3), "1.235")
        self.assertEqual(se.format_value(None, "int"), "?")


class PlanTests(unittest.TestCase):
    def setUp(self) -> None:
        self.opts = se.normalize_options({})

    def verdicts(self, pending: dict, **opts) -> dict:
        o = dict(self.opts, **opts)
        return {p.name: (p.verdict, p.reasons) for p in se.plan_stat_changes(_rows(), pending, o)}

    def test_ok_and_blocks(self) -> None:
        v = self.verdicts({"KILLS": 20, "FEET": 3.0, "RATE": 1.0, "SRV": 9, "NOPE": 1})
        self.assertEqual(v["KILLS"][0], "ok")
        self.assertEqual(v["FEET"][0], "ok")
        self.assertEqual(v["RATE"], ("block", ["avgrate"]))
        self.assertEqual(v["SRV"][0], "block")
        self.assertIn("protected", v["SRV"][1])
        self.assertEqual(v["NOPE"], ("block", ["unknown"]))

    def test_limits_and_increment_only_are_options(self) -> None:
        v = self.verdicts({"KILLS": 5000})
        self.assertEqual(v["KILLS"][0], "block")
        self.assertIn("above_max", v["KILLS"][1])
        v = self.verdicts({"KILLS": 5000}, stats_respect_limits=False)
        self.assertEqual(v["KILLS"][0], "warn")          # maxchange 50 + big jump
        self.assertIn("max_change", v["KILLS"][1])
        v = self.verdicts({"KILLS": 3})
        self.assertEqual(v["KILLS"][0], "block")
        self.assertIn("increment_only", v["KILLS"][1])
        v = self.verdicts({"KILLS": 3}, stats_respect_increment_only=False)
        self.assertEqual(v["KILLS"][0], "warn")
        v = self.verdicts({"SRV": 9}, stats_edit_protected=True)
        self.assertEqual(v["SRV"][0], "warn")

    def test_big_change_warnings(self) -> None:
        v = self.verdicts({"FEET": 2.5 * 20})                 # +1900 %
        self.assertEqual(v["FEET"], ("warn", ["big_percent"]))
        v = self.verdicts({"FEET": 2.5 * 20}, stats_warn_percent=0)
        self.assertEqual(v["FEET"][0], "ok")
        v = self.verdicts({"FEET": 3_000_000.0}, stats_warn_percent=0)
        self.assertEqual(v["FEET"], ("warn", ["big_absolute"]))
        v = self.verdicts({"FEET": 2.5})
        self.assertEqual(v["FEET"], ("block", ["unchanged"]))

    def test_confirm_modes_and_args(self) -> None:
        plan = se.plan_stat_changes(_rows(), {"KILLS": 20, "FEET": 3.25, "RATE": 1}, self.opts)
        self.assertTrue(se.needs_confirm(plan, self.opts))
        self.assertFalse(se.needs_confirm(plan, dict(self.opts, stats_confirm="never")))
        self.assertFalse(se.needs_confirm(plan, dict(self.opts, stats_confirm="warnings")))
        self.assertEqual(se.set_stat_args(plan), ["--set-stat", "KILLS=i:20", "--set-stat", "FEET=f:3.25"])
        self.assertEqual(se.parse_set_stat("FEET=f:3.25"), ("FEET", "float", 3.25))
        self.assertEqual(se.parse_set_stat("KILLS=i:20"), ("KILLS", "int", 20))
        self.assertIsNone(se.parse_set_stat("KILLS=i:2.5"))
        self.assertIsNone(se.parse_set_stat("garbage"))

    def test_visible_rows(self) -> None:
        rows = _rows()
        names = lambda **kw: [r.name for r in se.visible_rows(rows, dict(self.opts, **kw.pop("o", {})), **kw)]
        self.assertEqual(names(), ["KILLS", "FEET", "RATE", "SRV"])
        self.assertEqual(names(o={"stats_show_protected": False, "stats_show_avgrate": False}), ["KILLS", "FEET"])
        self.assertEqual(names(needle="fee"), ["FEET"])
        self.assertEqual(names(show="changed", pending={"FEET": 1.0}), ["FEET"])
        self.assertEqual(names(show="nondefault"), ["KILLS", "FEET", "RATE", "SRV"])


class BackupTests(unittest.TestCase):
    def test_save_list_keep_restore(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            rows = _rows()
            for i in range(4):
                se.save_backup(tmp, 480, "Spacewar", rows, keep=3, now=1700000000 + i * 60)
            backups = se.list_backups(tmp, 480)
            self.assertEqual(len(backups), 3)
            self.assertEqual(backups[0].time, 1700000180)  # newest first
            self.assertEqual(backups[0].values["KILLS"], ("int", 10))
            self.assertNotIn("RATE", backups[0].values)       # average rates cannot be restored
            rows[0].value = 99
            self.assertEqual(se.pending_from_backup(rows, backups[0]), {"KILLS": 10})
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class WorkerLineTests(unittest.TestCase):
    def test_parse_worker_output(self) -> None:
        item = {"name": "KILLS", "display": "Kills", "kind": "int", "value": 7, "ok": True, "min": 0, "max": None,
                "default": 0, "max_change": 0, "increment_only": False, "protected": False}
        lines = ["[480] STATUS starting", "[480] STAT_ITEM " + json.dumps(item), "[480] STAT_ITEM {bad",
                 "[480] STAT_LIST_DONE 1", "[480] STAT_SET set KILLS", "[480] STAT_SET_DONE 1/1",
                 "[480] STAT_RESET ok"]
        res = se.parse_worker_output(lines)
        self.assertTrue(res.listed)
        self.assertEqual(res.rows[0].value, 7)
        self.assertEqual(res.changes, [("KILLS", "set")])
        self.assertEqual(res.reset, "ok")

    def test_command(self) -> None:
        plan = se.plan_stat_changes(_rows(), {"KILLS": 20}, se.normalize_options({}))
        cmd = se.stats_command(480, list_all=True, plan=plan, reset=True, reset_achievements=True, save_wait=9,
                               frozen=False)
        for part in ("--list-stats", "KILLS=i:20", "--reset-stats", "--reset-achievements-too"):
            self.assertIn(part, cmd)
        self.assertEqual(cmd[cmd.index("--save-wait") + 1], "9")

    def test_worker_cli(self) -> None:
        a = worker.parse_args(["--appid", "480", "--list-stats"])
        self.assertTrue(a.manage and a.stats)
        self.assertEqual(a.seconds, 0.0)
        a = worker.parse_args(["--appid", "480", "--set-stat", "KILLS=i:5", "--save-wait", "8"])
        self.assertEqual(a.stat_changes, [("KILLS", "int", 5.0)])
        self.assertEqual(a.seconds, 8.0)
        with self.assertRaises(SystemExit):
            worker.parse_args(["--appid", "480", "--set-stat", "KILLS=5"])


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class FakeSteamStatsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        os.environ["SteamAppId"] = "480"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _check(self, steam) -> None:
        import ctypes
        steam.lib.fake_stat_feet.restype = ctypes.c_float
        self.assertEqual(steam.list_stats([("KILLS", "int"), ("FEET", "float"), ("NOPE", "int")]),
                         [("KILLS", 7.0), ("FEET", 1.5), ("NOPE", None)])
        res = steam.set_stats([("KILLS", "int", 42), ("FEET", "float", 2.25), ("KILLS", "int", 42)])
        self.assertEqual(res, [("KILLS", "set"), ("FEET", "set"), ("KILLS", "unchanged")])
        self.assertEqual(steam.lib.fake_stat_kills(), 42)
        self.assertAlmostEqual(steam.lib.fake_stat_feet(), 2.25)
        self.assertTrue(steam.reset_all_stats(achievements_too=True))
        self.assertEqual(steam.lib.fake_resets(), 1)
        self.assertEqual(steam.lib.fake_stat_kills(), 0)

    def test_steamclient_vtable_slots(self) -> None:
        from steam_idle.steamclient import SteamClientSession
        lib = self.tmp / "steamclient.so"
        subprocess.run([CC, "-shared", "-fPIC", "-o", str(lib), str(ROOT / "tests/fake_steam/fake_steamclient.c")],
                       check=True)
        steam = SteamClientSession(lib, log=lambda m: None)
        steam.init()
        try:
            self._check(steam)
            self.assertEqual(steam.lib.fake_state(7), 0)   # reset locked every achievement too
        finally:
            steam.shutdown()

    def test_flat_api(self) -> None:
        from steam_idle.steamworks import Steamworks
        lib = self.tmp / "libsteam_api.so"
        subprocess.run([CC, "-shared", "-fPIC", "-DMODERN", "-o", str(lib),
                        str(ROOT / "tests/fake_steam/fake_steam_api.c")], check=True)
        steam = Steamworks(lib, log=lambda m: None)
        steam.init()
        try:
            self._check(steam)
        finally:
            steam.shutdown()


class StatsGuiTests(unittest.TestCase):
    def test_stats_tab_edits_and_saves_with_backup(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        try:
            import tkinter as tk
        except ImportError:
            self.skipTest("no tkinter")
        from unittest import mock
        from steam_idle import achievement_view as av
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        calls: list[dict] = []

        def fake_stats(appid, **kw):
            calls.append(kw)
            rows = [se.StatRow("KILLS", "Kills", "int", 10, 0, 0, 1000), se.StatRow("RATE", "Rate", "avgrate", 1.0)]
            changes = [(p.name, "set") for p in kw.get("plan", ())]
            return se.StatsWorkerResult(rows if kw.get("list_all") else [], changes, bool(kw.get("list_all")))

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
                    with mock.patch.object(app_mod, "run_worker", lambda *a, **k: av.WorkerResult([], [], True)), \
                            mock.patch.object(se, "run_worker", fake_stats), \
                            mock.patch.object(App, "_dll", lambda self: "fake.dll"), \
                            mock.patch.object(app_mod.simpledialog, "askstring", lambda *a, **k: "25"), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showinfo", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showwarning", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_achievement_view(480, "Spacewar")
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def walk(widget):
                            for child in widget.winfo_children():
                                yield child
                                yield from walk(child)

                        def pump(cond) -> None:
                            end = time.monotonic() + 5
                            while time.monotonic() < end and not cond():
                                root.update()
                                time.sleep(0.02)

                        trees = [w for w in walk(win) if w.winfo_class() == "Treeview"]
                        self.assertEqual(len(trees), 2)
                        tree = trees[1]
                        pump(lambda: len(tree.get_children()) == 2)
                        tree.focus("KILLS")
                        tree.stats_edit()
                        root.update()
                        self.assertEqual(tree.set("KILLS", "new"), "25")
                        save = [w for w in walk(win) if w.winfo_class() == "TButton"
                                and str(w.cget("text")).startswith("💾")][0]
                        save.invoke()
                        pump(lambda: len(calls) >= 3)
                        self.assertEqual([(p.name, p.new) for p in calls[1]["plan"]], [("KILLS", 25.0)])
                        self.assertEqual(len(se.list_backups(cfg.DATA_DIR, 480)), 1)
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
