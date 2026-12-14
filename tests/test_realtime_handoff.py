"""Tests for real-time Free Packages -> Playtime & Achievements live handoff."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.app import App, enable_windows_dpi_awareness, get_ui_scale
from steam_idle.config import ACH_ORDER_MOST, Settings
from steam_idle.freepackages import FreeItem
from steam_idle.i18n import Translator
from steam_idle.library import KIND_FREE, Game
from steam_idle.scheduler import MODE_ACHIEVEMENTS, MODE_IDLE, Scheduler


class _FakeRoot:
    def __init__(self) -> None:
        self.scheduled: list[tuple[int, object]] = []
        self.destroyed = False

    def after(self, ms: int, fn):
        self.scheduled.append((ms, fn))
        return f"after-{len(self.scheduled)}"

    def after_cancel(self, _aid: str) -> None:
        pass

    def destroy(self) -> None:
        self.destroyed = True


def _make_harness(games: list[Game] | None, *, view_mode: str = "playtime") -> App:
    app = App.__new__(App)
    app.root = _FakeRoot()  # type: ignore[assignment]
    app.settings = Settings(
        include_games=True,
        include_free=True,
        include_apps=True,
        include_extra=True,
        achievements_order=ACH_ORDER_MOST,
    )
    app.t = Translator("en")
    app.done = set()
    app.ach_done = set()
    app.games = list(games) if games is not None else None
    app.playtime_scheduler = None
    app.playtime_snapshot = None
    app.ach_scheduler = None
    app.ach_snapshot = None
    app._pipeline_owns_playtime = False
    app._pipeline_owns_ach = False
    app.session_seconds = {}
    app.session_unlocked = {}
    app.session_ach_totals = {}
    app.view_mode = view_mode
    app._ach_random_seed = 42
    app._free_claim_refresh_at = 0.0
    app._realtime_claimed_games = {}
    app._realtime_feed_after_id = None
    app._playtime_was_standby = False
    app._ach_was_standby = False
    app._steam_owned_cache = (1.0, {100}, {10})
    app._claimed_hist_cache = (1.0, SimpleNamespace())  # type: ignore[assignment]

    app._logs = []  # type: ignore[attr-defined]
    app._render_calls = 0  # type: ignore[attr-defined]
    app._controls_calls = 0  # type: ignore[attr-defined]
    app._append = lambda msg: app._logs.append(msg)  # type: ignore[assignment,attr-defined]
    app._render = lambda: setattr(app, "_render_calls", app._render_calls + 1)  # type: ignore[assignment,attr-defined]
    app._update_controls = lambda: setattr(app, "_controls_calls", app._controls_calls + 1)  # type: ignore[assignment,attr-defined]
    return app


class RealtimeFreeHandoffTests(unittest.TestCase):
    def test_idle_claim_updates_library_and_ui_immediately(self) -> None:
        app = _make_harness([Game(100, "Alpha", playtime_minutes=10)])
        item = FreeItem(appid=777, subid=999, name="Fresh Free Game", achievements=42)

        app._on_free_item_claimed_realtime(item)

        self.assertIsNotNone(app.games)
        by_id = {g.appid: g for g in (app.games or [])}
        self.assertIn(777, by_id)
        g = by_id[777]
        self.assertEqual(g.name, "Fresh Free Game")
        self.assertEqual(g.kind, KIND_FREE)
        self.assertEqual(g.achievements_total, 42)
        self.assertTrue(g.has_stats)
        self.assertIsNone(app._steam_owned_cache)
        self.assertEqual(app._render_calls, 1)
        self.assertEqual(app._controls_calls, 1)
        self.assertEqual(app._free_claim_refresh_at, 0.0)
        self.assertTrue(any("Fresh Free Game" in line for line in app._logs))  # type: ignore[attr-defined]

    def test_merge_live_library_preserves_realtime_game_when_api_lags(self) -> None:
        app = _make_harness([Game(100, "Alpha")])
        item = FreeItem(appid=777, subid=999, name="Fresh Free Game", achievements=42)
        app._on_free_item_claimed_realtime(item)

        # Steam Web API lags and does not include 777 yet
        merged_lag = app._merge_live_library([Game(100, "Alpha")])
        self.assertEqual([g.appid for g in merged_lag], [100, 777])
        self.assertIn(777, app._realtime_claimed_games)

        # Later Steam Web API catches up (without achievement total yet)
        merged_synced = app._merge_live_library([
            Game(100, "Alpha"),
            Game(777, "Fresh Free Game", playtime_minutes=5, has_stats=True, kind=KIND_FREE, achievements_total=None),
        ])
        self.assertNotIn(777, app._realtime_claimed_games)
        g777 = {g.appid: g for g in merged_synced}[777]
        self.assertEqual(g777.playtime_minutes, 5)
        self.assertEqual(g777.achievements_total, 42)

    def test_busy_schedulers_receive_game_immediately_in_active_sort_order(self) -> None:
        existing = [Game(100, "Alpha", achievements_total=5, has_stats=True)]
        app = _make_harness(existing)

        pt_sched = Scheduler(
            existing, app.settings, app.done, log=lambda _m: None, on_change=lambda *_a: None,
            dll="fake.dll", mode=MODE_IDLE, watch_mode=True,
        )
        ach_sched = Scheduler(
            existing, app.settings, app.ach_done, log=lambda _m: None, on_change=lambda *_a: None,
            dll="fake.dll", mode=MODE_ACHIEVEMENTS, watch_mode=True,
        )
        app.playtime_scheduler = pt_sched
        app.ach_scheduler = ach_sched

        # Neither scheduler is in standby because existing=[100] is pending
        item = FreeItem(appid=888, subid=1234, name="Mega Trophy Game", achievements=100)
        app._on_free_item_claimed_realtime(item)

        self.assertEqual([g.appid for g in pt_sched.snapshot().pending], [100, 888])
        # Achievements order is most_achievements -> 100 trophies sorts BEFORE 5 trophies!
        self.assertEqual([g.appid for g in ach_sched.snapshot().pending], [888, 100])
        self.assertEqual(app.root.scheduled, [])  # type: ignore[attr-defined]

    def test_standby_schedulers_use_short_settle_delay_then_enqueue(self) -> None:
        app = _make_harness([])

        pt_sched = Scheduler(
            [], app.settings, app.done, log=lambda _m: None, on_change=lambda *_a: None,
            dll="fake.dll", mode=MODE_IDLE, watch_mode=True,
        )
        ach_sched = Scheduler(
            [], app.settings, app.ach_done, log=lambda _m: None, on_change=lambda *_a: None,
            dll="fake.dll", mode=MODE_ACHIEVEMENTS, watch_mode=True,
        )
        app.playtime_scheduler = pt_sched
        app.ach_scheduler = ach_sched
        self.assertEqual(pt_sched.snapshot().running, [])
        self.assertEqual(pt_sched.snapshot().pending, [])
        self.assertEqual(ach_sched.snapshot().running, [])
        self.assertEqual(ach_sched.snapshot().pending, [])

        item = FreeItem(appid=555, subid=2222, name="Standby Wake Game", achievements=15)
        app._on_free_item_claimed_realtime(item, feed_delay_ms=2500)

        # UI library updated at 0 ms, scheduler wake scheduled after 2500 ms settle
        self.assertEqual([g.appid for g in (app.games or [])], [555])
        self.assertEqual(len(app.root.scheduled), 1)  # type: ignore[attr-defined]
        delay_ms, cb = app.root.scheduled[0]  # type: ignore[attr-defined]
        self.assertEqual(delay_ms, 2500)

        cb()
        self.assertEqual([g.appid for g in pt_sched.snapshot().pending], [555])
        self.assertEqual([g.appid for g in ach_sched.snapshot().pending], [555])

    def test_subid_only_item_schedules_background_reconciliation(self) -> None:
        app = _make_harness([Game(100, "Alpha")])
        item = FreeItem(appid=None, subid=55555, name="SubID Only Package", achievements=None)

        app._on_free_item_claimed_realtime(item)

        self.assertEqual([g.appid for g in (app.games or [])], [100])
        self.assertGreater(app._free_claim_refresh_at, 0.0)

    def test_on_close_defers_destroy_and_guards_reentry(self) -> None:
        import threading
        from unittest import mock

        app = _make_harness([Game(100, "Alpha")])
        app._closing = False
        app._login_stop = threading.Event()
        app.pipeline_active = False
        app._free_scan_active = False
        app._eta_lock = threading.Lock()
        app.eta_stats = SimpleNamespace()  # type: ignore[assignment]
        app._read_form_silently = lambda: None  # type: ignore[assignment]
        app._dlog = SimpleNamespace(remove_listener=lambda _fn: None, end_session=lambda _r: None)  # type: ignore[assignment]
        app._on_dlog_entry = lambda *_a: None  # type: ignore[assignment]

        with mock.patch("steam_idle.app.save_eta_stats"):
            app.on_close()
            # Must NOT destroy synchronously during WM_CLOSE (prevents click-through to window behind)
            self.assertFalse(app.root.destroyed)  # type: ignore[attr-defined]
            self.assertEqual(len(app.root.scheduled), 1)  # type: ignore[attr-defined]
            delay_ms, cb = app.root.scheduled[0]  # type: ignore[attr-defined]
            self.assertEqual(delay_ms, 50)

            # Second call while already closing is ignored
            app.on_close()
            self.assertEqual(len(app.root.scheduled), 1)  # type: ignore[attr-defined]

            # Firing the deferred callback destroys root cleanly
            cb()
            self.assertTrue(app.root.destroyed)  # type: ignore[attr-defined]

    def test_dpi_helpers_return_valid_values(self) -> None:
        res = enable_windows_dpi_awareness()
        self.assertIsInstance(res, bool)
        scale = get_ui_scale(_FakeRoot())  # type: ignore[arg-type]
        self.assertGreaterEqual(scale, 1.0)
        self.assertLessEqual(scale, 3.0)


if __name__ == "__main__":
    unittest.main()
