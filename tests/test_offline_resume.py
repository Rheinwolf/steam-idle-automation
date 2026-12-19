"""v3.2.8: an internet outage never marks Free Packages as failed – the claimer waits and resumes."""

from __future__ import annotations

import sys
import threading
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import freepackages as fp  # noqa: E402
from steam_idle.freepackages import (  # noqa: E402
    CLAIM_ERROR, CLAIM_OFFLINE, CLAIM_OK, ClaimedHistory, FreeItem, SteamWebSession,
    claim_free_batch, preset_filter, probe_cooldown_ready,
)


def _raise_offline(*_a, **_k):
    raise urllib.error.URLError(OSError(11001, "getaddrinfo failed"))


class _Online:
    """connectivity_fn that reports offline for the first ``down`` checks."""

    def __init__(self, down: int) -> None:
        self.down = down
        self.calls = 0

    def __call__(self) -> bool:
        self.calls += 1
        return self.calls > self.down


def _batch(items, claim_fn, resolve_fn=None, connectivity=None, events=None, offline=None, **kw):
    history = ClaimedHistory()
    stats = claim_free_batch(
        preset_filter("games"), SteamWebSession("sid", "sec"), set(), set(), history,
        preloaded_items=list(items), use_store_search=False, request_delay=0.0,
        claim_fn=claim_fn, resolve_fn=resolve_fn or (lambda aid, _s: (aid * 10, "ok")),
        connectivity_fn=connectivity or (lambda: True),
        on_item_event=(lambda it, st, d: events.append((it.key, st))) if events is not None else None,
        on_offline=offline,
        offline_first_interval=0.0, offline_max_interval=0.0, **kw,
    )
    return stats, history


class NetworkErrorsAreOfflineTests(unittest.TestCase):
    def test_resolve_and_claim_report_offline(self) -> None:
        self.assertEqual(fp.resolve_free_subid(1, SteamWebSession("a", "b"), opener=_raise_offline),
                         (None, CLAIM_OFFLINE))
        status, detail = fp._claim_free_license_once(5, SteamWebSession("a", "b"), opener=_raise_offline)
        self.assertEqual(status, CLAIM_OFFLINE)
        self.assertIn("network", detail)

    def test_http_error_still_means_online(self) -> None:
        def http_err(req, timeout=0):
            raise urllib.error.HTTPError(req.full_url, 503, "busy", {}, None)
        self.assertTrue(fp.internet_available(opener=http_err))
        self.assertFalse(fp.internet_available(opener=_raise_offline))

    def test_wait_for_internet_returns_duration_or_minus_one(self) -> None:
        stop = threading.Event()
        clock = [0.0]
        online = _Online(down=3)
        secs = fp.wait_for_internet(stop, connectivity_fn=online, first_interval=5.0, max_interval=5.0,
                                    monotonic=lambda: clock[0],
                                    sleep=lambda d: clock.__setitem__(0, clock[0] + d))
        self.assertEqual(online.calls, 4)
        self.assertAlmostEqual(secs, 20.0)
        stop.set()
        self.assertEqual(fp.wait_for_internet(stop, connectivity_fn=lambda: False), -1.0)


class ClaimerRidesOutOutageTests(unittest.TestCase):
    def test_outage_during_claim_waits_and_retries_same_package(self) -> None:
        online = _Online(down=2)
        net_down = [True]
        calls: list[int] = []

        def claim(subid, _s):
            calls.append(subid)
            if net_down[0]:
                if online.calls >= 2:
                    net_down[0] = False
                return CLAIM_OFFLINE, "network error: getaddrinfo failed"
            return CLAIM_OK, "added"

        offline_calls: list[bool] = []
        items = [FreeItem(appid=i, name=f"G{i}") for i in (1, 2, 3)]
        stats, history = _batch(items, claim, connectivity=online,
                                offline=lambda off, _s: offline_calls.append(off))
        self.assertEqual(stats.claimed, 3)
        self.assertEqual(stats.errors, 0)
        self.assertFalse(stats.rate_limited)
        self.assertGreaterEqual(stats.offline_waits, 1)
        self.assertEqual(history.fail_counts, {})
        self.assertEqual(history.skipped, {})
        self.assertIn(True, offline_calls)
        self.assertEqual(offline_calls[-1], False)
        self.assertEqual(calls[0], 10)  # first package retried, never dropped
        self.assertIn(10, calls[1:])

    def test_outage_during_store_lookup_is_not_an_error(self) -> None:
        down = [2]

        def resolve(aid, _s):
            if down[0] > 0:
                down[0] -= 1
                return None, CLAIM_OFFLINE
            return aid * 10, "ok"

        events: list = []
        stats, history = _batch([FreeItem(appid=7, name="Seven")], lambda *_: (CLAIM_OK, "ok"),
                                resolve_fn=resolve, connectivity=_Online(down=1), events=events)
        self.assertEqual(stats.claimed, 1)
        self.assertEqual(stats.errors, 0)
        self.assertNotIn(("app:7", CLAIM_ERROR), events)
        self.assertIn(("app:7", CLAIM_OFFLINE), events)

    def test_long_outage_never_fakes_a_cooldown(self) -> None:
        # Five packages in a row fail while offline: before v3.2.8 this looked like Steam's limit.
        online = _Online(down=50)
        state = {"n": 0}

        def claim(subid, _s):
            state["n"] += 1
            return (CLAIM_OFFLINE, "network error") if online.calls < 50 else (CLAIM_OK, "added")

        items = [FreeItem(appid=i, name=f"G{i}") for i in range(1, 6)]
        stats, _h = _batch(items, claim, connectivity=online)
        self.assertEqual(stats.claimed, 5)
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.errors, 0)

    def test_blip_with_working_internet_retries_then_counts_as_error(self) -> None:
        tries = []

        def claim(subid, _s):
            tries.append(subid)
            return CLAIM_OFFLINE, "network error: reset"

        stats, _h = _batch([FreeItem(appid=1, name="A")], claim, connectivity=lambda: True,
                           max_item_rejections=0)
        self.assertEqual(len(tries), 3)  # 1 try + 2 quick retries, then a normal error
        self.assertEqual(stats.errors, 1)

    def test_stop_during_outage_returns_quietly(self) -> None:
        stop = threading.Event()

        def conn():
            stop.set()
            return False

        stats, history = _batch([FreeItem(appid=1, name="A")], lambda *_: (CLAIM_OFFLINE, "x"),
                                connectivity=conn, stop_event=stop)
        self.assertEqual(stats.claimed, 0)
        self.assertEqual(stats.errors, 0)
        self.assertEqual(history.skipped, {})


class CooldownProbeOfflineTests(unittest.TestCase):
    def test_probe_reports_offline_and_records_nothing(self) -> None:
        history = ClaimedHistory()
        outcome, item, _d = probe_cooldown_ready(
            [FreeItem(appid=3, name="C")], SteamWebSession("a", "b"), set(), set(), history,
            resolve_fn=lambda *_: (None, CLAIM_OFFLINE), claim_fn=lambda *_: (CLAIM_OK, ""))
        self.assertEqual(outcome, "offline")
        self.assertEqual(history.skipped, {})
        outcome, _i, _d = probe_cooldown_ready(
            [FreeItem(subid=9, name="S")], SteamWebSession("a", "b"), set(), set(), history,
            claim_fn=lambda *_: (CLAIM_OFFLINE, "network error"))
        self.assertEqual(outcome, "offline")


class StoreScanWaitsForInternetTests(unittest.TestCase):
    def test_scan_resumes_after_outage_without_using_retry_budget(self) -> None:
        online = _Online(down=6)  # more offline checks than max_transient_errors

        def search(_f, offset, count):
            if online.calls < 7:
                raise fp.FreePackagesError("Could not query Steam Store search: offline", retryable=True)
            return 1, [FreeItem(appid=11, name="X")] if offset == 0 else []

        waits: list[str] = []
        orig = fp.wait_for_internet

        def fast_wait(stop, **kw):
            kw["first_interval"] = 0.0
            kw["max_interval"] = 0.0
            return orig(stop, **kw)

        fp.wait_for_internet = fast_wait
        try:
            entry = fp.stream_all_store_packages(
                preset_filter("games"), fp.FreePackageCache(), fetch_achievements=False, page_delay=0.0,
                transient_backoff_base=0.0, max_transient_errors=2, search_fn=search,
                on_wait=lambda kind, *_a: waits.append(kind), connectivity_fn=online,
            )
        finally:
            fp.wait_for_internet = orig
        self.assertTrue(entry.complete)
        self.assertEqual([it.appid for it in entry.items], [11])
        self.assertIn("offline", waits)


if __name__ == "__main__":
    unittest.main()
