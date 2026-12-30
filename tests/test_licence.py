"""v1.7.5: games Steam does not start for lack of a licence are checked off, not tried forever (licence.py)."""
from __future__ import annotations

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

from test_library import _bvdf  # noqa: E402

from steam_idle import family, licence as lic, library, progress as pg, scheduler as sch, steam_state, worker  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, Translator  # noqa: E402
from steam_idle.i18n import area  # noqa: E402
from steam_idle.library import KIND_FAMILY, Game  # noqa: E402

_ROWS = area("licence").rows

FX = json.loads((ROOT / "tests" / "fixtures" / "shared" / "licence.json").read_text("utf-8"))
NOW, ME = FX["now"], FX["account"]
CC = shutil.which("gcc") or shutil.which("cc")


def game(appid: int, **kw) -> Game:
    kw = {"has_stats": True, "achievements_total": 10, "kind": KIND_FAMILY if appid in FX["borrowed"] else "game", **kw}
    return Game(appid, f"Game {appid}", **kw)


GAMES = [game(a) for a in FX["games"]]


def write_packages(steam: Path, packages: list[dict], tail: bytes = b"\xff\xff\xff\xff") -> None:
    data = bytearray((0x06565528).to_bytes(4, "little") + (1).to_bytes(4, "little"))
    for p in packages:
        data += p["id"].to_bytes(4, "little") + bytes(32) + _bvdf({str(p["id"]): {
            "billingtype": p["billingtype"], "extended": p["extended"],
            "appids": {str(i): a for i, a in enumerate(p["appids"])}}})
    (steam / "appcache").mkdir(parents=True, exist_ok=True)
    (steam / "appcache" / "packageinfo.vdf").write_bytes(bytes(data) + tail)


class LicenceCase(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, True)
        lic.reset()
        self.addCleanup(lic.reset)
        self.file = self.dir / lic.FILE_NAME

    def load(self, settings=None, **kw) -> None:
        weekends = {int(k): float(v) for k, v in FX["weekends"].items()}
        lic.set_library(self.dir, kw.get("account", ME), kw.get("licensed", FX["licensed"]), kw.get("weekends", weekends))
        lic.update(kw.get("games", GAMES), settings or Settings())

    def saved(self) -> dict:
        return json.loads(self.file.read_text("utf-8"))["accounts"]


class RulesTests(LicenceCase):
    def held(self, now: float) -> dict[str, str]:
        return {str(g.appid): h.why for g in GAMES if (h := lic.hold(g.appid, now))}

    def test_packages(self) -> None:
        write_packages(self.dir, FX["packages"])
        weekends: dict[int, float] = {}
        packages = library.read_packageinfo(self.dir, weekends)
        self.assertEqual({str(k): v for k, v in weekends.items()}, FX["weekends"])
        self.assertEqual(sorted(set(packages) - set(weekends)), FX["licensed"])

    def test_a_half_read_file_accuses_nobody(self) -> None:
        write_packages(self.dir, FX["packages"], b"\x63\x00\x00\x00" + bytes(32) + b"\x07broken")
        weekends: dict[int, float] = {}
        library.read_packageinfo(self.dir, weekends)
        self.assertEqual(weekends, {})

    def test_who_is_held_back(self) -> None:
        self.file.write_text(json.dumps(FX["file"]), "utf-8")
        self.load()
        self.assertEqual(self.held(NOW), FX["held"])
        self.assertEqual(self.held(FX["held_later"]["at"]), FX["held_later"]["held"])
        self.assertEqual(sorted(set(FX["file"]["accounts"][ME]) - set(self.saved()[ME])),
                         [str(a) for a in FX["gone_after_load"]])
        self.assertEqual(self.saved()["76561190000000002"], FX["file"]["accounts"]["76561190000000002"])
        self.load(Settings(licence_retry_days=FX["held_two_days"]["licence_retry_days"]))
        self.assertEqual(self.held(NOW), FX["held_two_days"]["held"])
        self.load(Settings(licence_check=False))
        self.assertEqual(self.held(NOW), {})

    def test_refused_remembered_and_tried_again_by_hand(self) -> None:
        self.load()
        self.assertTrue(lic.note_refused(game(600), NOW))
        self.assertFalse(lic.note_refused(game(800), NOW))      # borrowed: somebody else may be playing it
        self.assertEqual(self.saved(), {ME: {"600": {"at": NOW, "licensed": False}}})
        lic.reset()
        self.load()
        self.assertEqual(lic.held(600, NOW), lic.NO_LICENCE)
        lic.retry([600, 200])
        self.assertEqual((lic.held(600, NOW), lic.held(200, NOW)), ("", ""))
        self.assertEqual(self.saved(), {})
        self.load()                                             # a new load does not take the second chance away
        self.assertEqual(lic.held(200, NOW), "")
        lic.note_refused(game(200), NOW)
        self.assertEqual(lic.hold(200, NOW).why, lic.WEEKEND)

    def test_both_programs_write_the_same_file(self) -> None:
        self.load()
        lic.note_refused(game(600), NOW)
        data = json.loads(self.file.read_text("utf-8"))
        data["accounts"][ME]["700"] = {"at": NOW, "licensed": False}       # the other program
        self.file.write_text(json.dumps(data), "utf-8")
        lic.note_refused(game(100), NOW)
        self.assertEqual(set(self.saved()[ME]), {"100", "600", "700"})
        self.assertTrue(self.saved()[ME]["100"]["licensed"])
        self.assertEqual(lic.held(100, NOW + lic.SOON_SECONDS + 1), "")    # a package is there: asked again soon

    def test_another_account_starts_clean(self) -> None:
        self.load()
        lic.note_refused(game(600), NOW)
        self.load(account="76561190000000002", weekends={})
        self.assertEqual(self.held(NOW), {})

    def test_broken_file_and_options(self) -> None:
        self.file.write_text('{"version": 1, "accounts": {"%s": {"x": 1, "600": {"at": "?"}}, "y": 3}}' % ME, "utf-8")
        self.load()
        self.assertEqual(self.held(NOW), {"200": "weekend"})
        for bad in ("x", None, float("nan"), -4, 10 ** 9):
            opts = lic.options_from({"licence_check": bad, "licence_retry_days": bad})
            self.assertIs(opts["licence_check"], True)
            self.assertTrue(1 <= opts["licence_retry_days"] <= 365)
        with mock.patch("steam_idle.config.CONFIG_FILE", self.dir / "config.json"):
            save_settings(Settings(licence_check=False, licence_retry_days=900))
            s = load_settings()
        self.assertEqual((s.licence_check, s.licence_retry_days), (False, 365))


class ViewTests(LicenceCase):
    def setUp(self) -> None:
        super().setUp()
        self.addCleanup(family.update_held, [], Settings())
        self.games = [game(100), game(200), game(210, achievements_unlocked=10), game(220, has_stats=False,
                      achievements_total=0)]
        self.s = Settings(skip_above_hours=5.0)
        lic.set_library(self.dir, ME, [100], {200: 1.0, 210: 1.0, 220: 1.0})
        family.update_held(self.games, self.s)

    def test_achievements(self) -> None:
        view = pg.build_achievement_view(self.games, self.s, set())
        rows = {r.appid: (r.state, r.detail) for r in view.rows}
        self.assertEqual(rows, {100: (pg.ROW_OPEN, ""), 200: (pg.ROW_CHECKED, lic.NO_LICENCE), 210: (pg.ROW_DONE, ""),
                                220: (pg.ROW_NO_ACHIEVEMENTS, "")})
        self.assertEqual(pg.achievement_tab_of(rows[200][0]), pg.ACH_TAB_CHECKED)
        sel = sch.select_achievement_games(self.games, set(), self.s)
        self.assertEqual([g.appid for g in sel.todo], [100])
        self.assertIn(200, [g.appid for g in sel.skipped[sch.SKIP_LICENCE]])

    def test_playtime(self) -> None:
        self.games[2] = game(210, playtime_minutes=600)
        view = pg.build_view(self.games, self.s, set(), None)
        rows = {r.appid: (r.state, r.detail) for r in view.rows}
        self.assertEqual(rows[200], (pg.ROW_FILTERED, lic.NO_LICENCE))
        self.assertEqual(rows[210], (pg.ROW_DONE, ""))
        self.assertEqual([g.appid for g in sch.select_games(self.games, set(), self.s).todo], [100])
        lic.retry([200])
        self.assertIn(200, [g.appid for g in sch.select_games(self.games, set(), self.s).todo])

    def test_every_language(self) -> None:
        lic.note_refused(game(100))
        for code in LANGUAGE_NAMES:
            t = Translator(code)
            for key in _ROWS:
                self.assertNotEqual(t(key, count=1, names="x", date="d", next="n"), key, (code, key))
            for text in (family.tip(t, 200), family.tip(t, 100), lic.status_line(t, self.games)):
                self.assertTrue(text and "{" not in text and "lic_" not in text, (code, text))
            self.assertNotIn("–", t("ach_tab_checked", n=3), code)     # no longer "– protected"
        self.assertEqual(lic.tip(Translator("en"), 220).count("free weekend"), 1)


class WorkerTests(unittest.TestCase):
    """Real worker processes against a rebuilt Steam library that refuses some AppIDs."""

    @classmethod
    def setUpClass(cls) -> None:
        if not CC or not sys.platform.startswith("linux"):
            raise unittest.SkipTest("needs a C compiler on Linux")
        cls.home = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.home, True)
        cls.state = cls.home / "state"
        cls.steam = cls.home / "Steam"
        (cls.steam / "linux64").mkdir(parents=True)
        (cls.steam / "steamapps").mkdir()
        cls.lib = cls.steam / "linux64" / "steamclient.so"
        subprocess.run([CC, "-shared", "-fPIC", f'-DFAKE_STEAM_STATE="{cls.state}"', "-o", str(cls.lib),
                        str(ROOT / "tests" / "fake_steam" / "fake_steamclient.c")], check=True)

    def setUp(self) -> None:
        self.state.write_text("in")
        lic.reset()
        self.addCleanup(lic.reset)

    def env(self, refused: str, appid: str) -> dict[str, str]:
        return {**os.environ, "HOME": str(self.home), "PYTHONPATH": str(ROOT / "src"), "FAKE_NO_LICENCE": refused,
                "SteamAppId": appid, "SteamGameId": appid}

    def run_worker(self, appid: int, refused: str) -> tuple[int, str]:
        res = subprocess.run([sys.executable, "-m", "steam_idle.worker", "--appid", str(appid), "--minutes", "0.002",
                              "--dll", str(self.lib), "--steam-path", str(self.steam)],
                             env=self.env(refused, str(appid)), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             encoding="utf-8", timeout=60)
        return res.returncode, res.stdout

    def test_worker_tells_no_licence_from_no_steam(self) -> None:
        code, out = self.run_worker(220, ",220,")
        self.assertEqual(code, worker.EXIT_NO_LICENCE, out)
        self.assertIn("STATUS no_licence", out)
        self.assertNotIn("STATUS error", out)
        code, out = self.run_worker(400, ",220,")
        self.assertEqual(code, 0, out)
        for state in ("out", "offline"):        # nobody signed in, or no connection: Steam cannot know
            self.state.write_text(state)
            code, out = self.run_worker(220, ",220,")
            self.assertEqual((code, "no_licence" in out), (worker.EXIT_INIT, False), (state, out))

    def test_run_checks_it_off_and_goes_on(self) -> None:
        data = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, data, True)
        games = [game(220), game(400)]
        settings, lines, done = Settings(steam_path=str(self.steam), max_parallel=1), [], set()
        lic.set_library(data, ME, [400], {})
        family.update_held(games, settings)
        self.addCleanup(family.update_held, [], Settings())
        with mock.patch.dict(os.environ, {"FAKE_NO_LICENCE": ",220,"}):
            runner = sch.Scheduler(games, settings, done, lines.append, lambda *_a: None, dll=str(self.lib),
                                   done_file=data / "done.json")
            runner.seconds_for = lambda _game: 0.2
            runner.start()
            end = time.monotonic() + 60
            while runner.is_alive() and time.monotonic() < end:
                time.sleep(0.05)
            runner.stop()
        self.assertEqual((runner.finished, runner.total, done), (2, 2, set()), lines)
        self.assertEqual([(n, how) for n, how, _d in runner.history][-1], ("Game 400", "finished"))
        self.assertEqual(lic.held(220), lic.NO_LICENCE)
        self.assertFalse([x for x in lines if "worker ended without finishing" in x], lines)
        # the other run learns it, too: its queue lets go without starting a worker
        other = sch.Scheduler([game(220)], settings, set(), lines.append, lambda *_a: None, dll=str(self.lib))
        other._fill()
        self.assertEqual((other.pending, other.jobs, other.finished), ([], [], 1))
        # it can come back into the same run once it is allowed
        self.assertNotIn(220, runner._seen_appids)

    def test_run_hands_over_what_steam_turned_away(self) -> None:
        """v2.3.6: the worker's second opinion says "not online"; the program asks again itself (headless.py)."""
        self.state.write_text("offline")
        lines: list[str] = []
        with mock.patch.dict(os.environ, {"FAKE_NO_LICENCE": ",220,"}):
            runner = sch.Scheduler([game(220), game(400)], Settings(steam_path=str(self.steam), max_parallel=1), set(),
                                   lines.append, lambda *_a: None, dll=str(self.lib), remember=False)
            runner.seconds_for = lambda _game: 0.2
            runner.start()
            end = time.monotonic() + 60
            while runner.is_alive() and time.monotonic() < end:
                time.sleep(0.05)
            runner.stop()
        self.assertEqual(sorted(runner.turned_away), [220], lines)
        self.assertEqual(lic.held(220), "")

    def test_second_opinion_needs_steam(self) -> None:
        with mock.patch.object(steam_state, "find_steamclient", return_value=None):
            self.assertFalse(steam_state.answers("/nowhere"))
        self.assertFalse(worker._refused(worker.SteamworksError("CreateSteamPipe failed"), self.lib))


if __name__ == "__main__":
    unittest.main()
