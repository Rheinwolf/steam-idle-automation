"""Achievement view (#11): worker lines, global percentages, planning, worker CLI, GUI smoke test."""

from __future__ import annotations

import json
import unittest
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

            def set_achievements(self, unlock, lock, skip=None, closed=()):
                self.calls.append((list(unlock), list(lock)))
                return [(n, "unlocked") for n in unlock] + [(n, "locked") for n in lock]

            def achievement_states(self, load=True):
                return {"A": True, "B": False}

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


if __name__ == "__main__":
    unittest.main()
