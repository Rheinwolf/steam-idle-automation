"""v4.1.2: the Steam family is shown and respected, and only read (family.py, library, scheduler, headless)."""
from __future__ import annotations

import io
import json
import logging
import sys
import tempfile
import unittest
import urllib.error
import urllib.parse
from dataclasses import replace
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store, family as fam, progress as pg, scheduler as sch  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, Translator  # noqa: E402
from steam_idle.i18n_family import _ROWS  # noqa: E402
from steam_idle.library import KIND_FAMILY, Game, own_appids  # noqa: E402

FX = json.loads((Path(__file__).parent / "fixtures" / "shared" / "family.json").read_text("utf-8"))
ME, NOW = FX["me"], FX["now"]
TOKEN = "eyJhIjoxfQ.e30.madeup"      # shaped like a login token, claims "{}", good for nothing
LOGIN = f"{ME}%7C%7C{TOKEN}"


def share(play_known: bool = True) -> fam.Share:
    _id, name, members = fam.parse_group(FX["group"])
    names = {p["steamid"]: p["personaname"] for p in FX["names"]["response"]["players"]}
    return fam.Share(ME, name, [replace(m, name=names.get(m.steam_id, "")) for m in members],
                     fam.parse_library(FX["library"]), fam.parse_playtime(FX["playtime"]) if play_known else {},
                     play_known, float(NOW))


def game(appid: int, kind: str = "") -> Game:
    app = share().apps.get(appid)
    kind = kind or (KIND_FAMILY if app is None or share().is_borrowed(appid) else "game")
    return Game(appid, app.name if app else f"App {appid}", 0, kind=kind)


class FakeSteam:
    """Answers like Steam and writes down what was asked."""

    def __init__(self, **answers) -> None:
        self.answers = {fam.GROUP: FX["group"], fam.LIBRARY: FX["library"], fam.PLAYTIME: FX["playtime"],
                        "GetPlayerSummaries": FX["names"], **answers}
        self.asked: list[tuple[str, str, dict]] = []

    def __call__(self, req, timeout=None):
        url = urllib.parse.urlsplit(req.full_url)
        method = url.path.split("/")[2]
        self.asked.append((method, req.get_method(), dict(urllib.parse.parse_qsl(url.query))))
        answer = self.answers[method]
        if isinstance(answer, int):
            raise urllib.error.HTTPError(req.full_url, answer, "no", {}, io.BytesIO())
        if isinstance(answer, Exception):
            raise answer
        return io.BytesIO(json.dumps(answer).encode())

    def reader(self) -> fam.Reader:
        return fam.Reader(self, community=None, clock=lambda: NOW)


class Clean(unittest.TestCase):
    def setUp(self) -> None:
        self.addCleanup(self._reset)
        self._reset()

    @staticmethod
    def _reset() -> None:
        fam.set_current(fam.UNKNOWN, None)
        fam._failed.clear()
        fam.update_held([], Settings())


class SharedCases(Clean):
    """The same file is checked by flutter_preview/test/family_test.dart."""

    def test_options(self) -> None:
        self.assertEqual(fam.DEFAULTS, FX["defaults"])
        self.assertEqual(fam.options_from(Settings()), FX["defaults"])
        for raw, want in FX["normalized"]:
            self.assertEqual(fam.options_from(raw), {**FX["defaults"], **want})

    def test_answers_of_steam(self) -> None:
        for raw in FX["no_family"]:
            self.assertIsNone(fam.parse_group(raw))
        for raw in FX["bad_groups"]:
            with self.assertRaises(ValueError):
                fam.parse_group(raw)
        s = share()
        self.assertEqual(sorted(a for a in s.apps if s.is_borrowed(a)), FX["borrowed"])
        for appid, names in FX["owners"].items():
            self.assertEqual(s.owners(int(appid)), names)
        for appid, want in FX["last_other"].items():
            self.assertEqual(s.last_other(int(appid)), tuple(want) if want else None)
        for number, word in FX["reasons"]:
            self.assertEqual(fam.why_not_shared(number), word)

    def test_table_and_not_shared(self) -> None:
        s = share()
        self.assertEqual(fam.not_shared(s), FX["not_shared"])
        rows = [[r.member.label, r.me, r.member.role, r.owned, r.shared, r.only, r.borrowed] for r in fam.member_rows(s)]
        self.assertEqual(sorted(rows), sorted(FX["members"]))
        self.assertTrue(rows[0][1], "the own account comes first")

    def test_library(self) -> None:
        games = [Game(g["appid"], g["name"], g["minutes"], kind=g["kind"]) for g in FX["library_before"]]
        for show_all, want in ((True, "library_after"), (False, "library_after_played_only")):
            out = fam.apply_to_library(games, share(), {"family_show_all": show_all}, FX["library_licensed"])
            self.assertEqual([[g.appid, g.kind, g.playtime_minutes] for g in out], FX[want])
        self.assertEqual(fam.apply_to_library(games, None, {"family_show_all": True}), games)

    def test_who_stays_out(self) -> None:
        for case in FX["holds"]:
            opts, s = fam.options_from(case["options"]), share(case.get("play_known", True))
            for mode, key in ((False, "held"), (True, "achievements")):
                for appid, want in case.get(key, {}).items():
                    got = fam.hold_reason(game(int(appid)), s, opts, achievements=mode, now=NOW)
                    self.assertEqual(got, want, (case["why"], appid))


class ReaderTests(Clean):
    def read(self, steam: FakeSteam, **kw):
        opts = fam.options_from(kw.pop("opts", {}))
        return steam.reader().read(opts, **{"api_key": "", "steam_id": ME, "login_secure": LOGIN, **kw})

    def test_reads_and_only_reads(self) -> None:
        steam = FakeSteam()
        state, s = self.read(steam)
        self.assertEqual((state, s.to_json()), (fam.MEMBER, share().to_json()))
        self.assertEqual([m for m, *_ in steam.asked],
                         ["GetFamilyGroupForUser", "GetSharedLibraryApps", "GetPlaytimeSummary", "GetPlayerSummaries"])
        self.assertEqual(set(fam.METHODS), {"GetFamilyGroupForUser", "GetSharedLibraryApps", "GetPlaytimeSummary"})
        self.assertTrue(all(name.startswith("Get") for name in fam.METHODS))

    def test_states(self) -> None:
        for want, answers, kw in (
                (fam.OFF, {}, {"opts": {"family_enabled": False}}), (fam.NO_LOGIN, {}, {"login_secure": ""}),
                (fam.OTHER_ACCOUNT, {}, {"steam_id": "76561198000000009"}),
                (fam.NONE, {fam.GROUP: FX["no_family"][0]}, {}),
                (fam.ERROR, {fam.GROUP: 500}, {}), (fam.ERROR, {fam.GROUP: {}}, {}),
                (fam.ERROR, {fam.LIBRARY: urllib.error.URLError("offline")}, {})):
            with self.subTest(want):
                steam = FakeSteam(**answers)
                self.assertEqual(self.read(steam, **kw), (want, None))
                if want in (fam.OFF, fam.NO_LOGIN, fam.OTHER_ACCOUNT):
                    self.assertEqual(steam.asked, [])

    def test_old_token_is_replaced_once(self) -> None:
        steam = FakeSteam(**{fam.GROUP: 401})
        with mock.patch.object(fam.Prober, "_community_token", return_value="fresh") as fresh:
            self.assertEqual(self.read(steam), (fam.DENIED, None))
        fresh.assert_called_once()
        self.assertEqual([q["access_token"] for _m, _v, q in steam.asked], [TOKEN, "fresh"])

    def test_works_without_playtimes_and_names(self) -> None:
        state, s = self.read(FakeSteam(**{fam.PLAYTIME: 500, "GetPlayerSummaries": 403}))
        self.assertEqual((state, s.play_known, s.owners(20)), (fam.MEMBER, False, ["…0002"]))

    def test_token_stays_out_of_the_log(self) -> None:
        lines: list[str] = []
        with mock.patch.object(fam, "dlog_warn", lambda _a, text: lines.append(text)), \
                mock.patch.object(fam, "dlog_debug", lambda _a, text: lines.append(text)):
            self.read(FakeSteam(**{fam.PLAYTIME: 500}))
            self.read(FakeSteam(**{fam.LIBRARY: ValueError(f"https://x/?access_token={TOKEN}")}))
        self.assertGreaterEqual(len(lines), 2)
        self.assertFalse([x for x in lines if TOKEN in x or ME in x])


class RefreshTests(Clean):
    def setUp(self) -> None:
        super().setUp()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = Path(tmp.name)
        self.s = Settings(free_steam_login_secure=LOGIN)

    def go(self, steam: FakeSteam, now: float = NOW, **kw):
        state, s = fam.refresh(self.s, self.dir, ME, reader=steam.reader(), now=now, **kw)
        self.assertEqual((fam.state(), fam.current()), (state, s))
        return state, s

    def test_kept_for_a_day_and_asked_again_on_request(self) -> None:
        steam = FakeSteam()
        self.go(steam)
        asked = len(steam.asked)
        state, s = self.go(steam, NOW + 3600)
        self.assertEqual((state, s.to_json(), len(steam.asked)), (fam.MEMBER, share().to_json(), asked))
        self.go(steam, NOW + 3600, force=True)
        self.assertEqual(len(steam.asked), asked * 2)
        self.go(steam, NOW + 25 * 3600)
        self.assertEqual(len(steam.asked), asked * 3)
        kept = cache_store.load(self.dir / fam.FILE_NAME, {})
        self.assertTrue(kept)
        self.assertNotIn(TOKEN, json.dumps(kept))

    def test_an_error_keeps_the_family_and_waits(self) -> None:
        self.go(FakeSteam())
        broken = FakeSteam(**{fam.GROUP: 500})
        state, s = self.go(broken, NOW + 25 * 3600)
        self.assertEqual((state, len(s.members), len(broken.asked)), (fam.ERROR, 4, 1))
        self.go(broken, NOW + 25 * 3600 + 60)
        self.assertEqual(len(broken.asked), 1, "no second try within ten minutes")
        self.go(broken, NOW + 25 * 3600 + 700)
        self.assertEqual(len(broken.asked), 2)

    def test_leaving_the_family_and_switching_off(self) -> None:
        self.go(FakeSteam())
        alone = FakeSteam(**{fam.GROUP: FX["no_family"][0]})
        self.assertEqual(self.go(alone, force=True), (fam.NONE, None))
        self.assertEqual(self.go(alone, NOW + 60), (fam.NONE, None))
        self.assertEqual(len(alone.asked), 1)
        self.s.family_enabled = False
        self.assertEqual(self.go(FakeSteam()), (fam.OFF, None))

    def test_another_account_never_sees_the_old_family(self) -> None:
        self.go(FakeSteam())
        self.s.free_steam_login_secure = ""
        other = "76561198000000009"
        self.assertEqual(fam.refresh(self.s, self.dir, other, reader=FakeSteam().reader(), now=NOW),
                         (fam.NO_LOGIN, None))

    def test_a_broken_file_is_read_again(self) -> None:
        for text in ("{", "[]", '{"version": 1, "steam_id": "%s", "fetched": %d, "apps": 3}' % (ME, NOW)):
            (self.dir / fam.FILE_NAME).write_text(text, "utf-8")
            self.assertEqual(self.go(FakeSteam())[0], fam.MEMBER)


class RunTests(Clean):
    """Queues, the overview and running games."""

    def use(self, **options) -> Settings:
        s = Settings(hours_per_game=1.0, skip_above_hours=0, excluded=[], **options)
        fam.set_current(fam.MEMBER, share())
        self.games = [game(a) for a in (10, 20, 30, 40, 110)]
        fam.update_held(self.games, s, NOW)
        return s

    def test_queue(self) -> None:
        s = self.use()
        sel = sch.select_games(self.games, set(), s)
        self.assertEqual([g.appid for g in sel.todo], [10])
        self.assertEqual({g.appid for g in sel.skipped[sch.SKIP_FAMILY]}, {20, 30, 40, 110})
        s = self.use(family_idle=True)
        self.assertEqual({g.appid for g in sch.select_games(self.games, set(), s).todo}, {10, 20, 40, 110})
        s.include_family = False
        self.assertEqual([g.appid for g in sch.select_games(self.games, set(), s).todo], [10])

    def test_overview_says_why(self) -> None:
        s = self.use(family_idle=True)
        rows = {r.appid: r for r in pg.build_view(self.games, s, set(), None, {}, False).rows}
        self.assertEqual((rows[30].state, rows[30].detail), (pg.ROW_FILTERED, "in_use"))
        self.assertNotEqual(rows[20].state, pg.ROW_FILTERED)

    def test_running_games_leave_but_not_those_started_by_hand(self) -> None:
        s = self.use(family_idle=True)
        runner = sch.Scheduler([game(10), game(20)], s, set(), lambda _t: None, lambda *_a: None)
        runner.enqueue_games([game(40)], front=True)
        s.family_idle = False
        fam.update_held(self.games, s, NOW)
        self.assertEqual(runner.drop_held(), 1)
        self.assertEqual({g.appid for g in runner.pending}, {10, 40})
        self.assertEqual(runner.drop_held(), 0)

    def test_own_games_are_the_licensed_ones(self) -> None:
        self.assertEqual(own_appids([game(10), game(20)]), {10})

    def test_limit_of_borrowed_games(self) -> None:
        s = self.use(family_max_parallel=2)
        self.assertFalse(fam.is_full([10, 20], s))
        self.assertTrue(fam.is_full([20, 40], s))
        s.family_max_parallel = 0
        self.assertFalse(fam.is_full([20, 30, 40], s))


class TextTests(Clean):
    def test_all_languages(self) -> None:
        self.assertEqual({len(row) for row in _ROWS.values()}, {len(LANGUAGE_NAMES)})
        fam.set_current(fam.MEMBER, share())
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for key in [f"fam_hold_{h}" for h in fam.HOLDS] + [f"fam_state_{s}" for s in fam.STATES if s != fam.MEMBER] \
                    + ["fam_why_" + w for _n, w in FX["reasons"] if w not in ("", "free")]:
                self.assertIn(key, _ROWS)
            for text in (fam.about(t, [game(20)]), fam.not_shared_text(t), fam.tip(t, 20), *sum(fam.table(t), ())):
                self.assertTrue(text)
                self.assertNotIn("fam_", text)
                self.assertNotIn("{", text)

    def test_quiet_without_a_family(self) -> None:
        t = Translator("en")
        fam.set_current(fam.NONE, None)
        self.assertEqual(fam.status_line(t, []), "")
        self.assertIn("no Steam family", fam.about(t, []))

    def test_settings_survive_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "config.json"
            save_settings(Settings(family_idle=True, family_skip_members=["Anna"], family_quiet_days=999), file)
            again = load_settings(file)
        self.assertEqual((again.family_idle, again.family_skip_members, again.family_quiet_days), (True, ["Anna"], 365))


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    unittest.main()
