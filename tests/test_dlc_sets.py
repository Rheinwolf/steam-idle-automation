"""v2.4.5: achievements of a DLC the account does not have are left alone, named and priced (dlc_sets.py)."""
from __future__ import annotations

import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import dlc_sets as ds, family, folder_merge, headless, progress as pg, scheduler as sch  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, Translator  # noqa: E402
from steam_idle.i18n import area  # noqa: E402
from steam_idle.library import Game  # noqa: E402

_ROWS = area("dlc_sets").rows

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
if HAVE_QT:
    import test_qt_tools as tools
CC = shutil.which("gcc") or shutil.which("cc")
NOW, ME = 1_800_000_000.0, "76561190000000001"
DAY = 86400.0
CATS, FREE_DLC, PAID_DLC = 4368350, 5502680, 77

# the shape of Steam's own answer for the game that started all this, with three achievements
ANSWER = {"response": {
    "achievements": [{"internal_name": "ACH_ONE", "groupid": 3}, {"internal_name": "ACH_TWO", "groupid": 0},
                     {"internal_name": "ACH_THREE"}],
    "groups": [{"groupid": 0, "localized_name": "Base game"},
               {"groupid": 3, "localized_name": "More cats", "dlcappid": FREE_DLC}]}}


def game(appid: int = CATS, name: str = "Cats", **kw) -> Game:
    return Game(appid, name, **{"has_stats": True, "achievements_total": 3, "kind": "game", **kw})


def opener(payload, seen=None):
    def open_it(request, timeout=0):
        if seen is not None:
            seen.append(request.full_url)
        return io.BytesIO(json.dumps(payload).encode())
    return open_it


def line(*dlcs, archived: int = 0) -> str:
    return json.dumps({"dlcs": [{"id": d, "name": n, "count": c} for d, n, c in dlcs], "archived": archived})


class DlcCase(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, True)
        ds.reset()
        self.addCleanup(ds.reset)
        ds.set_library(self.dir, ME, [CATS])

    def wait_for(self, *dlcs, archived: int = 0, appid: int = CATS) -> None:
        ds.note(appid, line(*(dlcs or ((FREE_DLC, "More cats", 757),)), archived=archived), NOW)
        self.assertTrue(ds.finish(appid))


class ListTests(unittest.TestCase):
    def test_sets(self) -> None:
        seen: list[str] = []
        self.assertEqual(ds.fetch_sets(CATS, opener=opener(ANSWER, seen)), {"ACH_ONE": ds.Set(FREE_DLC, "More cats")})
        self.assertIn(f"appid={CATS}", seen[0])
        for bad in ({}, [], {"response": 3}, "x"):
            with self.assertRaises(ValueError):
                ds.fetch_sets(1, opener=opener(bad))
        self.assertEqual(ds.parse_sets({"response": {"achievements": [None, {"groupid": 1}], "groups": ["x", {}]}}), {})

    def test_archived(self) -> None:
        sets = ds.parse_sets({"response": {
            "achievements": [{"internal_name": "A", "groupid": 1}, {"internal_name": "B", "archived": True},
                             {"internal_name": "C"}],
            "groups": [{"groupid": 1, "archived": True}]}})
        self.assertEqual(sorted(sets), ["A", "B"])
        self.assertEqual(ds.closed(sets, lambda _d: None), {"A": ds.ARCHIVED, "B": ds.ARCHIVED})
        self.assertEqual(ds.closed(sets, lambda _d: None, ds.MODE_MISSING), {})

    def test_only_a_clear_no_closes_a_set(self) -> None:
        sets = {"A": ds.Set(1, "x"), "B": ds.Set(2, "y"), "C": ds.Set(3, "z")}
        self.assertEqual(ds.closed(sets, {1: True, 2: False, 3: None}.get), {"B": 2})

    def test_report(self) -> None:
        sets = {"A": ds.Set(1, "x"), "B": ds.Set(1, "x"), "C": ds.Set(0, "", True)}
        text = ds.report(["A", "C", "elsewhere"], {"A": 1, "B": 1, "C": 0}, sets)
        self.assertEqual(json.loads(text), {"dlcs": [{"id": 1, "name": "x", "count": 1}], "archived": 1})
        self.assertEqual(ds.sentence(text), '1 need DLC 1 "x", 1 are archived')


class VerdictTests(DlcCase):
    def test_kept_per_account(self) -> None:
        self.wait_for()
        self.assertTrue(ds.held(CATS))
        ds.reset()
        ds.set_library(self.dir, ME, [CATS])
        self.assertEqual((ds.held(CATS), ds.blocked(CATS)), (True, 757))
        ds.set_library(self.dir, "76561190000000002", [CATS])
        self.assertFalse(ds.held(CATS))
        ds.note(5, line((9, "y", 1)), NOW)
        self.assertEqual(set(json.loads((self.dir / ds.FILE_NAME).read_text("utf-8"))["accounts"]),
                         {ME, "76561190000000002"})

    def test_nothing_missing(self) -> None:
        self.wait_for()
        ds.note(CATS, line(), NOW)
        self.assertEqual((ds.held(CATS), ds.finish(CATS)), (False, False))
        ds.note(CATS, "{broken", NOW)
        ds.note(CATS, '{"dlcs": 3}', NOW)
        self.assertFalse(ds.finish(CATS))

    def test_comes_back_with_the_package(self) -> None:
        self.wait_for()
        self.assertEqual(ds.take_due(NOW + 60), [])
        ds.set_library(self.dir, ME, [CATS, FREE_DLC])
        self.assertEqual(ds.take_due(NOW + 60), [CATS])
        self.assertFalse(ds.held(CATS))
        # Steam still says no although the package is there: no endless circle
        self.wait_for()
        self.assertEqual(ds.take_due(NOW + 60), [])

    def test_comes_back_when_the_store_knows_it(self) -> None:
        self.wait_for()
        ds.set_owned([FREE_DLC])
        self.assertEqual(ds.take_due(NOW + 60), [CATS])

    def test_comes_back_after_the_click_and_after_days(self) -> None:
        self.wait_for()
        self.assertEqual(ds.opened(FREE_DLC, NOW + 5), 1)
        self.assertEqual(ds.take_due(NOW + 300), [])
        self.assertEqual(ds.take_due(NOW + 606), [CATS])
        self.wait_for()
        self.assertEqual(ds.take_due(NOW + 6 * DAY), [])
        self.assertEqual(ds.take_due(NOW + 7 * DAY), [CATS])

    def test_switched_off(self) -> None:
        self.wait_for()
        ds.update(Settings(dlc_check=False))
        self.assertEqual((ds.held(CATS), ds.blocked(CATS), ds.take_due(NOW + 99 * DAY), ds.finish(CATS)),
                         (False, 0, [], False))
        self.assertEqual([ds.worker_mode(Settings(**kw)) for kw in ({}, {"dlc_archived": False}, {"dlc_check": False})],
                         ["all", "missing", ""])

    def test_broken_file(self) -> None:
        ds.reset()
        (self.dir / ds.FILE_NAME).write_text(json.dumps({"version": 1, "store": {"1": {}, "x": 3}, "accounts": {
            ME: {"1": {"at": "?"}, "2": {"at": NOW, "done": True, "dlcs": [{"id": 9, "count": 4}]}}, "z": 3}}), "utf-8")
        ds.set_library(self.dir, ME, [])
        self.assertEqual((ds.blocked(1), ds.blocked(2), ds.held(2)), (0, 4, True))

    def test_options(self) -> None:
        for bad in ("x", None, float("nan"), -4, 10 ** 9):
            opts = ds.options_from({k: bad for k in ds.DEFAULTS})
            self.assertIs(opts["dlc_check"], True)
            for key, (low, high) in ds.LIMITS.items():
                self.assertTrue(low <= opts[key] <= high)
        with mock.patch("steam_idle.config.CONFIG_FILE", self.dir / "config.json"):
            save_settings(Settings(dlc_check=False, dlc_retry_days=900, dlc_click_minutes=3))
            s = load_settings()
        self.assertEqual((s.dlc_check, s.dlc_retry_days, s.dlc_click_minutes), (False, 365, 3))

    def test_folders_joined(self) -> None:
        self.assertIn(ds.FILE_NAME, folder_merge.JSON_RULES if hasattr(folder_merge, "JSON_RULES") else
                      (ROOT / "src/steam_idle/folder_merge.py").read_text("utf-8"))


class StoreTests(DlcCase):
    ITEMS = {"response": {"store_items": [
        {"appid": FREE_DLC, "name": "Cats - Even more cats", "is_free": True},
        {"appid": PAID_DLC, "name": "Gold", "best_purchase_option": {
            "final_price_in_cents": "399", "formatted_final_price": "3,99€", "discount_pct": 20}},
        {"id": 78, "name": "Gone"}, "x"]}}

    def test_prices(self) -> None:
        self.wait_for((FREE_DLC, "More cats", 5), (PAID_DLC, "Gold set", 9), (78, "", 1))
        seen: list[str] = []
        self.assertEqual(ds.prices_due(NOW), [PAID_DLC, 78, FREE_DLC])
        ds.set_offers(ds.fetch_offers(ds.prices_due(NOW), "at", "german", opener=opener(self.ITEMS, seen), now=NOW))
        self.assertIn("%22AT%22", seen[0])
        self.assertEqual((ds.prices_due(NOW + 3600), len(ds.prices_due(NOW + 25 * 3600))), ([], 3))
        self.assertEqual(len(ds.prices_due(NOW, force=True)), 3)
        t = Translator("en")
        rows = ds.rows({CATS: "Cats"})
        self.assertEqual([(m.dlc, m.name, m.count, ds.price_text(t, m.offer)) for m in rows],
                         [(FREE_DLC, "Even more cats", 5, "free"), (PAID_DLC, "Gold", 9, "3,99€  (-20 %)"),
                          (78, "Gone", 1, "not for sale")])
        self.assertEqual(ds.rows({1: "other"}), [])
        ds.reset()
        ds.set_library(self.dir, ME, [])
        self.assertEqual(ds.rows({CATS: "Cats"}), rows, "prices survive a restart")

    def test_no_answer_is_no_price(self) -> None:
        self.wait_for()

        def broken(_request, timeout=0):
            raise OSError("no network")
        self.assertEqual(ds.fetch_offers([1], opener=broken), {})
        self.assertEqual(ds.price_text(Translator("de"), None), "Preis unbekannt")

    def test_engine_asks_once_and_brings_games_back(self) -> None:
        self.wait_for()
        engine = mock.Mock(games=[game()], loading=False, _offers_asking=False, _next_offers=0.0, t=Translator("en"),
                           settings=Settings())
        engine.post.side_effect = lambda job: job()
        got: list[int] = []
        offer = ds.Offer(time.time(), "Even more cats", True)
        with mock.patch.object(ds, "fetch_offers", return_value={FREE_DLC: offer}) as fetch, \
                mock.patch("steam_idle.headless.threading.Thread",
                           lambda target, daemon: mock.Mock(start=target)):
            self.assertTrue(headless.Engine.dlc_offers(engine, False, got.append))
            self.assertFalse(headless.Engine.dlc_offers(engine))
        self.assertEqual((fetch.call_count, got, engine._offers_asking), (1, [1], False))
        ds.set_library(self.dir, ME, [FREE_DLC])
        headless.Engine._dlc_back(engine)
        engine._feed.assert_called_once()
        self.assertIn("Cats", engine.log.call_args[0][0])


class ViewTests(DlcCase):
    def setUp(self) -> None:
        super().setUp()
        self.addCleanup(family.update_held, [], Settings())
        self.games = [game(achievements_unlocked=2), game(5, "Other")]

    def test_checked_and_out_of_the_run(self) -> None:
        s = Settings()
        ds.note(CATS, line((FREE_DLC, "More cats", 1)), NOW)
        row = {r.appid: r for r in pg.build_achievement_view(self.games, s, set()).rows}[CATS]
        self.assertEqual((row.state, row.blocked), (pg.ROW_OPEN, 1))
        ds.finish(CATS)
        rows = {r.appid: r for r in pg.build_achievement_view(self.games, s, set()).rows}
        self.assertEqual((rows[CATS].state, rows[CATS].detail, rows[CATS].blocked), (pg.ROW_CHECKED, ds.MISSING, 1))
        self.assertEqual((rows[5].state, rows[5].blocked), (pg.ROW_OPEN, 0))
        sel = sch.select_achievement_games(self.games, set(), s)
        self.assertEqual([g.appid for g in sel.todo], [5])
        ds.retry([CATS])
        self.assertEqual(len(sch.select_achievement_games(self.games, set(), s).todo), 2)

    def test_command(self) -> None:
        self.assertNotIn("--dlc-sets", sch.worker_command(1, 0, True, None, ""))
        cmd = sch.worker_command(1, 0, True, None, "", dlc_mode="all")
        self.assertEqual(cmd[cmd.index("--dlc-sets") + 1], "all")

    def test_every_language(self) -> None:
        self.wait_for((FREE_DLC, "More cats", 757), archived=3)
        words = dict.fromkeys(("n", "what", "count", "name", "price", "date", "dlcs", "names", "games", "free", "minutes"), "7")
        for code in LANGUAGE_NAMES:
            t = Translator(code)
            for key in _ROWS:
                text = t(key, **words)
                self.assertTrue(text != key and "{" not in text, (code, key, text))
            for text in (ds.tip(t, CATS, "Cats"), ds.state_text(t, CATS), ds.log_line(t, CATS, "Cats")):
                self.assertTrue(text and "{" not in text and "dlcs_" not in text, (code, text))
        self.assertIn("More cats", ds.tip(Translator("en"), CATS, "Cats"))


@unittest.skipUnless(CC and sys.platform.startswith("linux"), "needs a C compiler on Linux")
class WorkerTests(DlcCase):
    """Real worker processes, a rebuilt Steam library, and Steam's public list from a small stand-in."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.home = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.home, True)
        cls.steam = cls.home / "Steam"
        (cls.steam / "linux64").mkdir(parents=True)
        (cls.steam / "steamapps").mkdir()
        cls.lib = cls.steam / "linux64" / "steamclient.so"
        subprocess.run([CC, "-shared", "-fPIC", "-o", str(cls.lib),
                        str(ROOT / "tests" / "fake_steam" / "fake_steamclient.c")], check=True)
        # Python reads this file at every start: the list comes from here, everything else is "no network"
        (cls.home / "sitecustomize.py").write_text(
            "import io, os, urllib.request\n"
            "def _open(request, *a, **k):\n"
            "    url = getattr(request, 'full_url', request)\n"
            "    if 'GetGameAchievements' in url and os.environ.get('FAKE_SETS'):\n"
            "        return io.BytesIO(os.environ['FAKE_SETS'].encode())\n"
            "    raise OSError('no network in this test')\n"
            "urllib.request.urlopen = _open\n", "utf-8")

    def env(self, owned: str, **more: str) -> dict[str, str]:
        return {"HOME": str(self.home), "PYTHONPATH": os.pathsep.join((str(self.home), str(ROOT / "src"))),
                "FAKE_OWNED": owned, "FAKE_SETS": json.dumps(ANSWER), **more}

    def run_worker(self, owned: str, *args: str, **more: str) -> str:
        res = subprocess.run([sys.executable, "-m", "steam_idle.worker", "--appid", str(CATS), "--minutes", "0",
                              "--achievements", "--achievements-only", "--dll", str(self.lib),
                              "--steam-path", str(self.steam), *args],
                             env={**os.environ, "SteamAppId": str(CATS), **self.env(owned, **more)},
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stdout)
        return res.stdout

    def test_leaves_the_missing_dlc_alone(self) -> None:
        out = self.run_worker(f",{CATS},", "--dlc-sets", "all")
        self.assertIn("Achievements: 1 newly unlocked, 3 in total, 0 remaining, 0 protected", out)
        self.assertIn(f'1 need DLC {FREE_DLC} "More cats"', out)

    def test_takes_everything_with_the_dlc(self) -> None:
        out = self.run_worker(f",{CATS},{FREE_DLC},", "--dlc-sets", "all")
        self.assertIn("Achievements: 2 newly unlocked, 3 in total, 0 remaining", out)
        self.assertNotIn("Out of reach", out)

    def test_every_doubt_means_as_before(self) -> None:
        for owned, args, more in ((",", ("--dlc-sets", "all"), {}), (f",{CATS},", (), {}),
                                  (f",{CATS},", ("--dlc-sets", "all"), {"FAKE_SETS": ""})):
            out = self.run_worker(owned, *args, **more)
            self.assertIn("Achievements: 2 newly unlocked, 3 in total, 0 remaining", out)

    def test_a_refused_one_costs_no_pause(self) -> None:
        began = time.monotonic()
        out = self.run_worker(",", "--achievements-delay", "20", FAKE_REFUSED=",ACH_ONE,ACH_THREE,")
        self.assertLess(time.monotonic() - began, 15)
        self.assertIn("2 achievement(s) refused by Steam", out)

    def test_the_run_goes_on_with_the_next_game(self) -> None:
        settings, lines, done = Settings(steam_path=str(self.steam), max_parallel=1), [], set()
        family.update_held([], settings)
        self.addCleanup(family.update_held, [], Settings())
        with mock.patch.dict(os.environ, self.env(f",{CATS},5,")):
            runner = sch.Scheduler([game()], settings, done, lines.append, lambda *_a: None, dll=str(self.lib),
                                   mode=sch.MODE_ACHIEVEMENTS, done_file=self.dir / "done.json")
            runner.start()
            end = time.monotonic() + 60
            while runner.is_alive() and time.monotonic() < end:
                time.sleep(0.05)
            runner.stop()
        self.assertEqual((ds.held(CATS), ds.blocked(CATS), done), (True, 1, set()), lines)
        self.assertNotIn(CATS, runner._seen_appids)
        self.assertTrue([x for x in lines if "More cats" in x and "🧩" in x], lines)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtDlcTest(unittest.TestCase):
    if HAVE_QT:      # the window of test_qt_tools without its tests
        setUpClass = classmethod(lambda cls: tools.QtToolsTest.setUpClass.__func__(cls))
        setUp, tearDown, spin = (getattr(tools.QtToolsTest, n) for n in ("setUp", "tearDown", "spin"))

    def prepare(self) -> None:
        ds.reset()
        self.addCleanup(ds.reset)
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, True)
        ds.set_library(self.dir, ME, [])
        ds.note(CATS, line((FREE_DLC, "More cats", 2), (PAID_DLC, "Gold", 1)))
        ds.finish(CATS)
        ds.set_offers({FREE_DLC: ds.Offer(time.time(), "Cats - Even more cats", True),
                       PAID_DLC: ds.Offer(time.time(), "Gold", False, "3,99€", 399)})
        self.engine.games = [game(achievements_total=1001, achievements_unlocked=998)]

    def test_dialog_shows_the_way_and_buys_nothing(self) -> None:
        self.prepare()
        from steam_idle.qt_ui import dlc_dialog
        dialog = dlc_dialog.open_missing(self.win)
        self.spin()
        self.assertEqual([m.dlc for m in dialog.table.rows()] if hasattr(dialog.table, "rows") else
                         [m.dlc for m in dialog.all], [FREE_DLC, PAID_DLC])
        self.assertIn("3", dialog.status.text())
        with mock.patch.object(dlc_dialog.QDesktopServices, "openUrl") as steam, \
                mock.patch.object(dlc_dialog, "tell") as tell, mock.patch.object(dlc_dialog.webbrowser, "open") as web:
            with mock.patch.object(dialog.table, "selected", return_value=[dialog.all[1]]):
                dialog.add()
                steam.assert_not_called()
                self.assertTrue(tell.call_args.kwargs["error"])
                dialog.store()
                web.assert_called_once_with(ds.STORE_PAGE.format(PAID_DLC))
            with mock.patch.object(dialog.table, "selected", return_value=dialog.all):
                dialog.add()
            self.assertEqual(steam.call_args[0][0].toString(), f"steam://run/{FREE_DLC}")
        self.assertGreater(ds.verdict(CATS).opened, 0)
        with mock.patch.object(self.win.live, "requeue") as again, \
                mock.patch.object(dialog.table, "selected", return_value=dialog.all):
            dialog.again()
        self.assertEqual(again.call_args[0], ([CATS], "Cats"))
        dialog.free_only.setChecked(True)
        dialog.fill()
        self.assertIn("1", dialog.status.text())
        dialog.close()
        self.spin()

    def test_list_texts(self) -> None:
        self.prepare()
        from steam_idle.qt_ui.rows import progress_text, state_text
        row = pg.build_achievement_view(self.engine.games, self.s, set()).rows[0]
        self.assertIn(self.t("dlcs_count", n=2), state_text(row, self.t))
        self.assertIn("🧩 3", progress_text(row, achievements=True))

    def test_settings_stand_on_their_page(self) -> None:
        from steam_idle.qt_ui import settings_fields as sf
        keys = {f.key for g in sf.GROUPS for s in g.sections for f in s.items if hasattr(f, "key")}
        self.assertLessEqual(set(ds.DEFAULTS), keys)


if __name__ == "__main__":
    unittest.main()
