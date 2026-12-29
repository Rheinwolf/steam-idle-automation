"""v2.5.9: achievement sets with goals, and nothing out of reach is unlocked by hand (ach_sets.py)."""
from __future__ import annotations

import contextlib
import io
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import test_dlc_sets as base
from steam_idle import ach_sets as sets, achievement_view as av, dlc_sets as ds, scheduler as sch, worker
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area

_ROWS = area("ach_sets").rows

CATS, FREE_DLC, ME = base.CATS, base.FREE_DLC, base.ME
G = {0: sets.Group(0, "", order=0), 1: sets.Group(1, "Update", order=1), 3: sets.Group(3, "More cats", FREE_DLC, order=3),
     4: sets.Group(4, "Old", archived=True, order=4)}


def row(name, number=0, done=False, closed="", protected=False, percent=None):
    return av.AchievementRow(name, name, achieved=done, set=number, closed=closed, protected=protected, percent=percent)


class GoalTests(unittest.TestCase):
    def test_reading_a_goal(self) -> None:
        for text, want in (("50%", "50%"), (" 50 % ", "50%"), ("12", "12"), ("0", "0"), ("７％", "7%"), ("101%", None),
                           ("-3", None), ("half", None), ("", None), ("1.5", None)):
            self.assertEqual(sets.parse_goal(text), want, text)
        self.assertEqual([sets.target(g, 7) for g in ("0%", "50%", "100%", "3", "99")], [0, 4, 7, 3, 7])

    def test_command_line_and_back(self) -> None:
        self.assertEqual(sets.Goals(own={2: "100%"}).encode(), "")
        goals = sets.Goals("50%", "0%", "rare", {3: "12", 1: "100%"})
        self.assertEqual(sets.decode_goals(goals.encode()), goals)
        for bad in ("base=lots", "pick=nice", "x=5"):
            with self.assertRaises(ValueError):
                sets.decode_goals(bad)

    def test_only_up_to_the_goal(self) -> None:
        states = {"a": True, "b": False, "c": False, "d": False, "p": False, "x": False}
        group = lambda n: G[3] if n == "x" else G[0]                                             # noqa: E731
        rates = {"b": 1.0, "c": 30.0, "d": 5.0}
        take = lambda goals, **kw: sets.within(states, ["p"], group, goals, rates, **kw)         # noqa: E731
        self.assertEqual(take(sets.Goals("50%")), (["c", "x"], ["d", "b"]))
        self.assertEqual(take(sets.Goals("50%", "0%", "rare")), (["b"], ["d", "c", "x"]))
        self.assertEqual(take(sets.Goals("1", "1", "order")), (["x"], ["b", "c", "d"]))
        got, left = take(sets.Goals("50%", pick="random"), rng=random.Random(1))
        self.assertEqual((len(got), len(left)), (2, 2))

    def test_options(self) -> None:
        bad = {"achs_goal": 900, "achs_pick": "nice", "achs_on": "yes", "achs_goal_dlc": "x"}
        self.assertEqual(sets.options_from(bad), {**sets.DEFAULTS, "achs_goal": 100})
        self.assertEqual(sets.options_from(Settings()), sets.DEFAULTS)


class RowTests(unittest.TestCase):
    def test_what_each_set_says(self) -> None:
        found = sets.rows([row("a", done=True), row("b"), row("p", protected=True), row("u", 1, True), row("v", 1, True),
                           row("x", 3, closed="dlc"), row("y", 3, closed="dlc"), row("o", 4, True), row("q", 4, closed="archived"),
                           row("stray", 99)], G, {FREE_DLC}, sets.Goals(own={0: "0"}))
        by_id = {r.id: r for r in found}
        self.assertEqual({k: (r.got, r.total, r.out, r.left, r.state) for k, r in by_id.items()},
                         {0: (1, 3, 1, 0, "skipped"), 1: (2, 2, 0, 0, "full"), 3: (0, 2, 2, 0, "closed"),
                          4: (1, 2, 1, 0, "closed")})
        self.assertTrue(by_id[0].own)
        name = lambda r: r.group.name                                                            # noqa: E731
        ids = lambda *a: [r.id for r in sets.shown(found, *a, name)]                             # noqa: E731
        self.assertEqual(ids("all", "steam"), [0, 1, 3, 4])
        self.assertEqual(ids("all", "most"), [1, 4, 0, 3])
        self.assertEqual(ids("all", "size"), [0, 1, 3, 4])
        self.assertEqual((ids("done", "steam"), ids("closed", "name"), ids("open", "least")), ([0, 1], [3, 4], []))

    def test_steams_list(self) -> None:
        book = sets.parse({"response": {"achievements": [{"internal_name": "a", "groupid": 7}, {"internal_name": "b", "groupid": 3,
                          "player_percent_unlocked": "4.5"}, {}, None], "groups": [{"groupid": 3, "dlcappid": 9}, {"x": 1}, None]}})
        self.assertEqual((book.group_of("a").id, book.group_of("b").id, book.group_of("new").id, book.rates), (0, 3, 0, {"b": 4.5}))
        for junk in (None, [], {"response": 5}, {}):
            self.assertEqual(sets.parse(junk), sets.Book())


class StoreTests(base.DlcCase):
    def setUp(self) -> None:
        super().setUp()
        sets.reset()
        self.addCleanup(sets.reset)
        sets.set_library(self.dir, ME)

    def test_kept_per_account(self) -> None:
        sets.set_goals(CATS, [0, 3], "50%")
        sets.set_goals(CATS, [0], None)
        sets.set_library(self.dir, "other")
        self.assertEqual(sets.own_goals(CATS), {})
        sets.set_goals(CATS, [1], "5")
        sets.set_library(self.dir, ME)
        self.assertEqual(sets.own_goals(CATS), {3: "50%"})
        sets.set_goals(CATS, [3], None)
        self.assertEqual(json.loads((self.dir / sets.FILE_NAME).read_text("utf-8"))["accounts"]["other"], {str(CATS): {"1": "5"}})

    def test_the_run_gets_the_goals(self) -> None:
        self.assertEqual(sets.worker_goals(Settings(), CATS), "")
        sets.set_goals(CATS, [3], "0")
        self.assertIn("3=0", sets.worker_goals(Settings(), CATS))
        self.assertEqual(sets.worker_goals(Settings(achs_run=False), CATS), "")
        self.assertIn("base=30%", sets.worker_goals(Settings(achs_goal=30), 5))

    def test_a_new_goal_opens_the_game_again(self) -> None:
        ds.note(CATS, json.dumps({"dlcs": [], "archived": 0, "goal": 4}))
        self.assertTrue(ds.finish(CATS))
        self.assertTrue(ds.held(CATS))
        self.assertEqual((ds.blocked(CATS), ds.past_goal(CATS)), (0, 4))
        self.assertIn("4", ds.log_line(Translator("en"), CATS, "Cats"))
        self.assertEqual(ds.drop_goals([CATS, 5]), [CATS])
        self.assertFalse(ds.held(CATS))

    def test_settings_survive(self) -> None:
        file = self.dir / "config.json"
        save_settings(Settings(achs_goal=40, achs_pick="rare", achv_allow_closed=True), file)
        s = load_settings(file)
        self.assertEqual((s.achs_goal, s.achs_pick, s.achv_allow_closed), (40, "rare", True))


class ViewTests(unittest.TestCase):
    def test_nothing_out_of_reach(self) -> None:
        found = [row("a"), row("x", 3, closed="dlc"), row("y", 3, True, "dlc")]
        self.assertEqual(av.plan_changes(found, "axy", True), ["a"])
        self.assertEqual(av.plan_changes(found, "axy", True, allow_closed=True), ["a", "x"])
        self.assertEqual(av.plan_changes(found, "axy", False), ["y"])

    def test_long_lists_and_odd_names_go_through_a_file(self) -> None:
        seen = []

        def run(cmd, **_k):
            if "--names-file" in cmd:
                with open(cmd[cmd.index("--names-file") + 1], encoding="utf-8") as f:
                    seen.append((cmd, json.load(f)))
            else:
                seen.append((cmd, None))
            raise OSError("enough")

        for names in (["a"], ["one, two"], [f"ACH_{i:05}" for i in range(4000)]):
            with mock.patch.object(av.subprocess, "Popen", run), mock.patch.object(av.subprocess, "run", run):
                av.run_worker(CATS, unlock=names)
        self.assertIsNone(seen[0][1])
        self.assertEqual([len(s[1]["unlock"]) for s in seen[1:]], [1, 4000])
        for cmd, _ in seen[1:]:
            self.assertFalse(os.path.exists(cmd[cmd.index("--names-file") + 1]))
            self.assertLess(sum(map(len, cmd)), 32_000)

    def test_the_worker_reads_only_its_own_list(self) -> None:
        path = av._names_file(["one, two"], ["b"])
        self.addCleanup(os.unlink, path)
        args = worker.parse_args(["--appid", "10", "--names-file", path])
        self.assertEqual((args.unlock_names, args.lock_names), (["one, two"], ["b"]))
        folder = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, folder)
        other = os.path.join(folder, "other.json")
        with open(other, "w", encoding="utf-8") as f:
            f.write('{"unlock": ["x"]}')
        for bad in (other, os.path.abspath(__file__), os.path.join(folder, "..", "..", "sia-names-x.json")):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                worker.parse_args(["--appid", "10", "--names-file", bad])

    def test_the_last_word_counts(self) -> None:
        res = av.parse_worker_output(["ACH_SET unlocked A", "ACH_SET closed B", "ACH_SET unlocked C", "ACH_SET reverted A"])
        self.assertEqual((res.count("unlocked"), res.count("closed"), res.count("reverted")), (1, 1, 1))


@unittest.skipUnless(sys.platform.startswith("linux") and base.CC, "needs Linux and a C compiler")
class WorkerTests(base.DlcCase):
    setUpClass = classmethod(lambda cls: base.WorkerTests.setUpClass.__func__(cls))
    env, run_worker = base.WorkerTests.env, base.WorkerTests.run_worker

    def by_hand(self, owned: str, *args: str, **more: str) -> av.WorkerResult:
        res = subprocess.run([sys.executable, "-m", "steam_idle.worker", "--appid", str(CATS), "--save-wait", "1",
                              "--dll", str(self.lib), "--steam-path", str(self.steam), *args],
                             env={**os.environ, "SteamAppId": str(CATS), **self.env(owned, **more)},
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stdout)
        self.out = res.stdout
        return av.parse_worker_output(l.partition("] ")[2] or l for l in res.stdout.splitlines())

    def test_by_hand_leaves_the_missing_dlc_alone(self) -> None:
        got = dict(self.by_hand(f",{CATS},", "--unlock", "ACH_ONE,ACH_THREE", "--dlc-sets", "all").changes)
        self.assertEqual((got["ACH_ONE"], got["ACH_THREE"]), ("closed", "unlocked"), self.out)
        got = dict(self.by_hand(f",{CATS},", "--unlock", "ACH_ONE,ACH_THREE").changes)          # the option allows it
        self.assertEqual(got["ACH_ONE"], "unlocked", self.out)

    def test_what_steam_takes_back_is_told(self) -> None:
        res = self.by_hand(f",{CATS},", "--unlock", "ACH_ONE,ACH_THREE", FAKE_TAKES_BACK=",ACH_ONE,")
        self.assertEqual((res.count("unlocked"), res.count("reverted")), (1, 1), self.out)
        self.assertIn("ACH_SET_DONE 1/2", self.out)

    def test_list_knows_the_sets(self) -> None:
        res = self.by_hand(f",{CATS},", "--list-achievements", "--dlc-sets", "all")
        self.assertEqual({r.name: (r.set, r.closed) for r in res.rows},
                         {"ACH_ONE": (3, "dlc"), "ACH_TWO": (0, ""), "ACH_THREE": (0, "")}, self.out)
        self.assertEqual((res.groups[3].name, res.missing), ("More cats", {FREE_DLC}))
        res = self.by_hand(f",{CATS},", "--list-achievements", "--dlc-sets", "all", FAKE_SETS="")
        self.assertEqual((len(res.rows), res.groups), (3, {}), self.out)

    def test_the_run_stops_at_the_goal(self) -> None:
        both = f",{CATS},{FREE_DLC},"
        out = self.run_worker(both, "--dlc-sets", "all", "--set-goals", "pick=common;base=100%;dlc=0%")
        self.assertIn("Achievements: 1 newly unlocked", out)
        self.assertIn("Left out", out)
        out = self.run_worker(both, "--set-goals", "pick=common;base=0%;dlc=100%")
        self.assertIn("Achievements: 1 newly unlocked", out)

    def test_no_list_no_unlocking(self) -> None:
        res = subprocess.run([sys.executable, "-m", "steam_idle.worker", "--appid", str(CATS), "--minutes", "0", "--achievements",
                              "--achievements-only", "--dll", str(self.lib), "--steam-path", str(self.steam),
                              "--set-goals", "pick=common;base=50%;dlc=50%"],
                             env={**os.environ, "SteamAppId": str(CATS), **self.env(f",{CATS},", FAKE_SETS="")},
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=60)
        self.assertNotIn("newly unlocked", res.stdout.replace("0 newly unlocked", ""))
        self.assertIn("goals of the achievement sets", res.stdout)


class TextTests(unittest.TestCase):
    def test_every_language(self) -> None:
        for key, texts in _ROWS.items():
            self.assertEqual(len(texts), len(LANGUAGE_NAMES), key)
            self.assertTrue(all(texts), key)


@unittest.skipUnless(base.HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtSetsTest(unittest.TestCase):
    if base.HAVE_QT:      # the window of test_qt_tools without its tests
        setUpClass = classmethod(lambda cls: base.tools.QtToolsTest.setUpClass.__func__(cls))
        setUp, tearDown, spin, open = (getattr(base.tools.QtToolsTest, n) for n in ("setUp", "tearDown", "spin", "open"))

    def dialog(self, **options):
        for key, value in options.items():
            setattr(self.s, key, value)
        sets.reset()
        self.addCleanup(sets.reset)
        sets.set_library(self.root, ME)
        ds.reset()
        self.addCleanup(ds.reset)
        self.steam = getattr(self, "steam", None) or [
            row("a", done=True, percent=60.0), row("b", percent=50.0), row("c", percent=2.0), row("d", percent=20.0),
            row("u", 1), row("x", 3, closed="dlc")]
        self.calls = []

        def worker(appid, **k):
            self.calls.append(k)
            names = list(k.get("unlock", ()))
            for r in self.steam:
                r.achieved = r.achieved or r.name in names
            return av.WorkerResult(list(self.steam) if k.get("list_all") else [], [(n, "unlocked") for n in names], True, "",
                                   {n: G[n] for n in {r.set for r in self.steam}}, {FREE_DLC})

        for name, fn in (("run_worker", worker), ("fetch_global_percentages", lambda _a: {})):
            p = mock.patch.object(av, name, fn)
            p.start()
            self.addCleanup(p.stop)
        return self.open(self.ad.AchievementsDialog(self.win, 10, "Alpha", "dll"))

    def unlocked(self) -> list[str]:
        return next((list(k["unlock"]) for k in reversed(self.calls) if k.get("unlock")), [])

    def test_bars_and_goals(self) -> None:
        d = self.dialog()
        page = d.sets
        self.assertEqual({r.id: (r.got, r.total, r.state) for r in page.rows},
                         {0: (1, 4, "open"), 1: (0, 1, "open"), 3: (0, 1, "closed")})
        d.show_page(page)
        page.list.table.selectRow(0)
        self.typed = "nonsense"
        page.ask_goal()
        self.assertIn("nonsense", self.said[-1])
        self.assertEqual(sets.own_goals(10), {})
        self.typed = "50 %"
        page.ask_goal()
        self.assertEqual(sets.own_goals(10), {0: "50%"})
        page.list.table.selectRow(0)
        page.to_goal()
        self.assertEqual(self.unlocked(), ["b"])                    # the most common one, and not one more
        self.assertEqual({r.id: r.state for r in page.rows}[0], "reached")
        page.list.table.selectRow(0)
        page.to_goal()
        self.assertEqual(self.said[-1], self.t("achs_nothing_left"))
        page.take_goal(None)
        self.assertEqual(sets.own_goals(10), {})

    def test_a_new_goal_wakes_the_game(self) -> None:
        d = self.dialog()
        ds.set_library(self.root, ME, [10])
        ds.note(10, json.dumps({"dlcs": [], "archived": 0, "goal": 2}))
        ds.finish(10)
        with mock.patch.object(self.win.live, "requeue") as again:
            d.sets.take_goal("100%", d.sets.rows[:1])
            again.assert_called_once_with([10], "Alpha")

    def test_filters_and_closed_ones(self) -> None:
        d = self.dialog()
        page = d.achievements
        self.assertFalse(page.set_box.isHidden())
        page.show_box.setCurrentIndex(page.SHOW.index("closed"))
        self.assertEqual(page.list.model.rowCount(), 1)
        page.list.table.selectAll()
        page.change(True)
        self.assertEqual((self.said[-1], self.unlocked()), (self.t("achs_only_closed"), []))
        page.show_box.setCurrentIndex(page.SHOW.index("reachable"))
        self.assertEqual(page.list.model.rowCount(), 4)
        d.sets.open_set(d.sets.rows[1])
        self.assertIs(d.pages.currentWidget(), page)
        self.assertEqual(page.list.model.rowCount(), 1)

    def test_switched_off_and_single(self) -> None:
        self.assertIsNone(self.dialog(achs_on=False).sets)
        self.steam = [row("a"), row("b")]
        d = self.dialog(achs_on=True, achs_single=False, stats_editor_enabled=False)
        self.assertTrue(d.tabs.isHidden())
        self.assertTrue(d.achievements.set_box.isHidden())


if __name__ == "__main__":
    unittest.main()
