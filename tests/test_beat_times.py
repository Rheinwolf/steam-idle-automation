"""Playthrough times as the idle target (v4.0.7): choice of the time, own times, IGDB, cache, scheduler."""
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import beat_times as bt  # noqa: E402
from steam_idle import price_target as pt  # noqa: E402
from steam_idle import scheduler  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402


class FakeIgdb:
    """Answers like Twitch/IGDB and keeps every request."""

    def __init__(self, links, times, fail_at=None, status=500):
        self.links, self.times, self.calls = links, times, []
        self.fail_at, self.status = fail_at, status

    def __call__(self, req, timeout=0):
        self.calls.append((req.full_url, req.data.decode(), dict(req.headers)))
        if self.fail_at is not None and len(self.calls) > self.fail_at:
            raise urllib.error.HTTPError(req.full_url, self.status, "no", {}, None)
        body = req.data.decode()
        if req.full_url == bt.TOKEN_URL:
            answer = {"access_token": "tok", "expires_in": 5000}
        else:
            rows = self.links if req.full_url.endswith("external_games") else self.times
            offset = int(body.split("offset ")[1].split(";")[0])
            answer = rows[offset:offset + bt.MAX_ROWS]
        return io.BytesIO(json.dumps(answer).encode())


def hours(**kw):
    return bt.options_from(kw)


class BeatCase(unittest.TestCase):
    def setUp(self):
        bt.forget_token()
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(pt.clear)
        self.addCleanup(bt.set_shown, {})

    def settings(self, **kw):
        s = Settings(target_mode="beat", igdb_client_id="id", igdb_client_secret="geheim")
        for k, v in kw.items():
            setattr(s, k, v)
        return s

    def refresh(self, ids, opener, now=1000.0, force=False, **kw):
        return bt.refresh(ids, self.dir, self.dir, self.settings(**kw), opener=opener, now=now, force=force,
                          pause=lambda _s: None)


class PickTest(BeatCase):
    entry = bt.BeatTime(main=10, extra=20, full=None, reports=5)

    def test_wanted_time_and_closest_other(self):
        self.assertEqual(bt.pick(self.entry, hours()), (10, "main"))
        self.assertEqual(bt.pick(self.entry, hours(beat_kind="full")), (20, "extra"))
        self.assertEqual(bt.pick(self.entry, hours(beat_kind="full", beat_next_best=False)), (None, ""))

    def test_too_few_reports(self):
        self.assertEqual(bt.pick(self.entry, hours(beat_min_reports=6)), (None, ""))

    def test_factor_extra_and_limits(self):
        self.assertEqual(bt.target_hours(10, hours(beat_factor=150, beat_extra_hours=1)), 16)
        self.assertEqual(bt.target_hours(10, hours(beat_min_hours=12)), 12)
        self.assertEqual(bt.target_hours(10, hours(beat_max_hours=4)), 4)
        self.assertIsNone(bt.target_hours(None, hours(beat_min_hours=12)))

    def test_own_time_wins(self):
        self.assertEqual(bt.compute_targets([1, 2], {1: self.entry}, {1: 3.0}, hours()), {1: 3.0, 2: None})

    def test_broken_options_fall_back(self):
        o = hours(beat_kind="x", beat_factor="abc", beat_extra_hours=-5, beat_missing=None, beat_column="yes",
                  beat_cache_days=float("nan"))
        self.assertEqual(o, {**bt.DEFAULTS, "beat_extra_hours": 0.0})


class ParseTest(BeatCase):
    def test_hours(self):
        for text, want in {"12.5": 12.5, "12,5 h": 12.5, "12½ Hours": 12.5, "½": .5, "12h 30m": 12.5, "45 min": .75,
                           "12:30": 12.5, "8 Std.": 8, "8 Stunden": 8}.items():
            self.assertAlmostEqual(bt.parse_hours(text), want, msg=text)
        for text in ("", "abc", "0", "-3", "h", "12:75"):
            self.assertIsNone(bt.parse_hours(text), text)

    def test_csv(self):
        own, unknown = bt.parse_csv("AppID;Hours\n10;12h 30m\nPortal;3,5\nNope;4\n", {"portal": 400})
        self.assertEqual(own, {10: 12.5, 400: 3.5})
        self.assertEqual(len(unknown), 1)

    def test_own_file_round_trip(self):
        path = self.dir / bt.OWN_FILE_NAME
        bt.save_own(path, {20: 2.0, 10: 1.5, 30: 0})
        self.assertEqual(bt.load_own(path), {10: 1.5, 20: 2.0})
        path.write_text("{broken")
        self.assertEqual(bt.load_own(path), {})

    def test_damaged_own_file_comes_back_from_its_backup(self):
        path = self.dir / "new" / bt.OWN_FILE_NAME  # the folder is made on saving
        bt.save_own(path, {10: 1.5})
        bt.save_own(path, {10: 2.5})
        path.write_text("{broken")
        self.assertEqual(bt.load_own(path), {10: 1.5})


class IgdbTest(BeatCase):
    links = [{"id": 1, "game": 100, "uid": "10"}, {"id": 2, "game": 101, "uid": "10"}, {"id": 3, "game": 200, "uid": "20"}]
    times = [{"id": 1, "game_id": 100, "hastily": 3600, "normally": 7200, "count": 2},
             {"id": 2, "game_id": 101, "hastily": 36000, "completely": 72000, "count": 9}]

    def test_best_known_entry_counts_and_unknown_is_kept(self):
        r = self.refresh([10, 20, 30], FakeIgdb(self.links, self.times))
        self.assertEqual(r.targets, {10: 10.0, 20: None, 30: None})
        self.assertEqual((r.error, r.known), ("", 1))
        self.assertEqual(bt.full_hours(self.dir), {10: 20.0})
        self.assertEqual(bt.shown(10), 10.0)
        again = FakeIgdb([], [])
        self.assertEqual(self.refresh([10, 20, 30], again, now=2000.0).targets[10], 10.0)
        self.assertEqual(again.calls, [])                      # everything answered from the cache
        self.refresh([10], again, now=1000.0 + 31 * 86400)
        self.assertTrue(again.calls)                           # too old: asked again

    def test_request_shape(self):
        fake = FakeIgdb(self.links, self.times)
        self.refresh([10], fake)
        self.assertEqual([c[0] for c in fake.calls],
                         [bt.TOKEN_URL, bt.API_URL + "external_games", bt.API_URL + "game_time_to_beats"])
        self.assertIn('uid = ("10")', fake.calls[1][1])
        self.assertEqual(fake.calls[1][2]["Authorization"], "Bearer tok")
        self.assertNotIn("geheim", "".join(u for u, _b, _h in fake.calls))

    def test_more_rows_than_one_answer(self):
        links = [{"id": n, "game": n + 1, "uid": "10"} for n in range(bt.MAX_ROWS + 1)]
        fake = FakeIgdb(links, [{"game_id": bt.MAX_ROWS + 1, "hastily": 3600, "count": 1}])
        self.assertEqual(self.refresh([10], fake).targets[10], 1.0)

    def test_without_key_only_stored_and_own_times(self):
        bt.save_own(self.dir / bt.OWN_FILE_NAME, {10: 4})
        r = self.refresh([10, 20], FakeIgdb([], []), igdb_client_id="")
        self.assertEqual((r.error, r.targets), (bt.ERR_NO_KEY, {10: 4.0, 20: None}))

    def test_failures_keep_what_is_there(self):
        self.refresh([10], FakeIgdb(self.links, self.times))
        log = []
        for status, code in ((401, bt.ERR_LOGIN), (500, bt.ERR_NETWORK)):
            bt.forget_token()
            r = bt.refresh([10], self.dir, self.dir, self.settings(), force=True, now=9e9, log=log.append,
                           opener=FakeIgdb([], [], fail_at=0, status=status), pause=lambda _s: None)
            self.assertEqual((r.error, r.targets), (code, {10: 10.0}))
        self.assertNotIn("geheim", "".join(log))

    def test_finished_batches_survive_an_abort(self):
        ids = list(range(1, bt.ID_BATCH + 2))
        r = self.refresh(ids, FakeIgdb([{"game": 5, "uid": "1"}], [{"game_id": 5, "hastily": 7200, "count": 1}], fail_at=3))
        self.assertEqual(r.error, bt.ERR_NETWORK)
        self.assertEqual(bt.load_cache(self.dir / bt.CACHE_FILE_NAME)[1].main, 2.0)


class SchedulerTest(BeatCase):
    game = Game(appid=10, name="A", playtime_minutes=0)

    def test_target_and_missing(self):
        s = self.settings(skip_above_hours=5.0)
        self.assertEqual(scheduler.game_target(10, s), 0.0)      # nothing loaded yet
        self.assertFalse(scheduler.is_endless_mode(s))
        pt.set_targets({10: 12.0, 20: None})
        self.assertEqual(scheduler.game_target(10, s), 12.0)
        self.assertFalse(scheduler.lacks_price(self.game, s))
        other = Game(appid=20, name="B", playtime_minutes=0)
        self.assertTrue(scheduler.lacks_price(other, s))
        s.beat_missing = "fixed"
        self.assertEqual(scheduler.game_target(20, s), 5.0)
        self.assertFalse(scheduler.lacks_price(other, s))

    def test_not_a_price_mode(self):
        self.assertFalse(pt.uses_prices("beat"))
        self.assertTrue(pt.per_game("beat"))
        self.assertFalse(pt.per_game("hours"))


class SharedRulesTest(BeatCase):
    """The same file is checked by flutter_preview/test/beat_times_test.dart."""

    def test_same_rules_in_both_apps(self):
        data = json.loads((Path(__file__).parent / "fixtures" / "shared" / "beat_times.json").read_text("utf-8"))
        self.assertEqual(bt.DEFAULTS, data["defaults"])
        for raw, clean in data["normalized"]:
            self.assertEqual(bt.options_from(raw), clean)
        for text, want in data["hours"]:
            self.assertEqual(bt.parse_hours(text), want, text)
        times = {int(a): bt.BeatTime(*v) for a, v in data["times"].items()}
        own = {int(a): v for a, v in data["own"].items()}
        for opts, want in data["targets"]:
            got = bt.compute_targets(range(1, 7), times, own, bt.options_from(opts))
            self.assertEqual({str(a): h for a, h in got.items()}, want, opts)
        csv = data["csv"]
        self.assertEqual(bt.parse_csv(csv["text"], csv["names"]), ({int(a): h for a, h in csv["found"].items()}, csv["bad"]))


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "needs a display")
class ClassicWindowTest(BeatCase):
    """The settings box, the column and own times in the Tk window."""

    def test_box_column_and_own_time(self):
        import tkinter as tk
        from unittest import mock

        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme

        old = cfg.DATA_DIR
        cfg.set_data_dir(self.dir)
        self.addCleanup(cfg.set_data_dir, old)
        cfg.save_settings(Settings(steam_path="__nonexistent__", language="en"), cfg.CONFIG_FILE)
        root = tk.Tk()
        self.addCleanup(root.destroy)
        root.withdraw()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._dlog.remove_listener, app._on_dlog_entry)
        app.vars["beat_kind"].set(app.t("beat_kind_full"))
        app.vars["beat_factor"].set("150")
        app.vars["beat_extra_hours"].set("nonsense")
        app._beat_apply()
        self.assertEqual((app.settings.beat_kind, app.settings.beat_factor, app.settings.beat_extra_hours), ("full", 150, 0.0))
        with mock.patch.object(app, "_refresh_price_targets") as refresh, \
                mock.patch("steam_idle.beat_times_ui.simpledialog.askstring", side_effect=["12h 30m", None, ""]):
            for want in ({10: 12.5}, {10: 12.5}, {}):
                app._ask_own_time(10, "Alpha")
                self.assertEqual(bt.load_own(self.dir / bt.OWN_FILE_NAME), want)
            self.assertEqual(refresh.call_count, 2)
        self.assertNotIn("beat", app.lib_vtable.tree.cget("displaycolumns"))
        bt.set_shown({10: 12.5})
        app._beat_columns()
        self.assertIn("beat", app.lib_vtable.tree.cget("displaycolumns"))


if __name__ == "__main__":
    unittest.main()
