"""Event helper: dates, options and the daily round against a made-up Steam. Nothing goes online."""
from __future__ import annotations

import base64
import io
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

from steam_idle import event_helper as eh
from steam_idle.config import Settings

NOW = eh.steam_time(__import__("datetime").date(2026, 12, 22)) + 3600
SHARED = Path(__file__).parent / "fixtures" / "shared"


def login(expires: int = 0) -> str:
    claims = base64.urlsafe_b64encode(json.dumps({"exp": expires}).encode()).decode().rstrip("=")
    return f"76561190000000001||a.{claims}.c"


class Answer(io.BytesIO):
    def __init__(self, body, result: int = 0) -> None:
        super().__init__((body if isinstance(body, str) else json.dumps(body)).encode())
        self.headers = {"x-eresult": str(result)} if result else {}


class FakeSteam:
    """Counts one item per finished queue, as long as ``per_day`` allows."""

    def __init__(self, total: int = 3, per_day: int = 9) -> None:
        self.total, self.per_day = total, per_day
        self.earned = self.finished = 0
        self.queue: list[int] = []
        self.next = 100
        self.sale = True
        self.sticker = False
        self.fail: dict[str, object] = {}
        self.calls: list[tuple[str, str]] = []
        self.community = 0

    def open_community(self, _sid, _secure):
        def opener(_req, timeout=0):
            self.community += 1
            return Answer({"data": {"webapi_token": "fresh"}})
        return opener

    def __call__(self, req, timeout=0):
        url = urllib.parse.urlsplit(req.full_url)
        args = dict(urllib.parse.parse_qsl(url.query))
        if req.data is not None:
            args.update(urllib.parse.parse_qsl(req.data.decode()))
        if "partner." in url.netloc:
            self.calls.append(("GET", "calendar"))
            if "calendar" in self.fail:
                raise OSError("offline")
            return Answer((SHARED / "event_calendar.html").read_text(encoding="utf-8"))
        name = url.path.split("/")[2]
        self.calls.append((req.get_method(), name))
        trouble = self.fail.get(name)
        if isinstance(trouble, int) and trouble >= 400:
            raise urllib.error.HTTPError(req.full_url, trouble, "x", {}, io.BytesIO())
        if isinstance(trouble, int):
            return Answer({"response": {}}, trouble)
        if isinstance(trouble, str):
            return Answer(trouble)
        if name == "GetCurrentDefinition":
            assert "access_token" not in args
            if not self.sale:
                return Answer({"response": {}}, 42)
            return Answer({"response": {"definition": {
                "sale_reward_def_id": 11, "rtime_start_time": NOW - 5 * eh.DAY, "rtime_end_time": NOW + 13 * eh.DAY,
                "num_items_per_def": self.total},
                "reward_items": [{"community_definition": {"item_title": "Long Scarf"}}]}}, 1)
        if args.get("access_token") not in ("fresh", login().split("||")[1]):
            raise urllib.error.HTTPError(req.full_url, 401, "x", {}, io.BytesIO())
        if name == "GetClaimedSaleRewards":
            return Answer({"response": {"num_items_earned": self.earned} if self.earned else {}}, 1)
        if name == "CanClaimItem":
            return Answer({"response": {"can_claim": True} if self.sticker else {}}, 1)
        if name == "ClaimItem":
            self.sticker = False
            return Answer({"response": {"next_claim_time": NOW + eh.DAY}}, 1)
        if name == "GetDiscoveryQueue":
            if args["rebuild_queue"] == "true":
                self.queue = list(range(self.next, self.next + 3))
                self.next += 3
            return Answer({"response": {"appids": self.queue} if self.queue else {}}, 1)
        if name == "SkipDiscoveryQueueItem":
            self.queue.remove(int(args["appid"]))
            if not self.queue:
                self.finished += 1
                self.earned = min(self.total, self.earned + 1) if self.finished <= self.per_day else self.earned
            return Answer({"response": {}}, 1)
        raise AssertionError(name)

    def count(self, name: str) -> int:
        return sum(1 for _m, n in self.calls if n == name)


class Now(threading.Event):
    """An event whose waiting costs no time."""

    def __init__(self, after: int = -1) -> None:
        super().__init__()
        self.left = after

    def wait(self, timeout=None) -> bool:
        if self.left == 0:
            self.set()
        self.left -= 1
        return self.is_set()


class CalendarTest(unittest.TestCase):
    def test_page_is_read(self):
        events = eh.parse_calendar((SHARED / "event_calendar.html").read_text(encoding="utf-8"))
        self.assertEqual([(e.kind, e.name, eh.steam_day(e.start), eh.steam_day(e.end), e.cancelled) for e in events], [
            ("sale", "Winter Sale 2026", "2026-12-17", "2027-01-04", False),
            ("fest", "Desktop Companion Fest", "2027-01-14", "2027-01-18", False),
            ("fest", "Shop & Keeper Fest", "2027-01-25", "2027-02-01", False),
            ("nextfest", "Next Fest", "2027-02-22", "2027-03-01", True),
            ("sale", "Spring Sale 2027", "2027-03-18", "2027-03-25", False),
            ("nextfest", "Next Fest", "2027-06-14", "2027-06-21", False)])

    def test_steam_time_knows_summer_time(self):
        self.assertEqual(eh.steam_time(__import__("datetime").date(2026, 12, 17)), 1797530400)   # 18:00 UTC
        self.assertEqual(eh.steam_time(__import__("datetime").date(2027, 6, 24)) % eh.DAY, 17 * 3600)

    def test_steam_day_turns_at_ten_in_seattle(self):
        start = eh.steam_time(__import__("datetime").date(2026, 12, 22))
        self.assertEqual((eh.steam_day(start - 1), eh.steam_day(start)), ("2026-12-21", "2026-12-22"))

    def test_broken_pages(self):
        for page in ("", "<h2>x</h2>", "<h2>Winter Sale | Foo 99, 2026 - Bar 3</h2>",
                     "<h2>Winter Sale | February 31, 2026 - March 3, 2026</h2>"):
            self.assertEqual(eh.parse_calendar(page), [])

    def test_awards_end_with_the_second_of_january(self):
        awards = [e for e in eh.with_awards(eh.BUILT_IN) if e.kind == eh.AWARDS]
        self.assertEqual([(e.name, eh.steam_day(e.end)) for e in awards], [("Steam Awards 2026", "2027-01-02")])
        self.assertTrue(eh.awards_page(awards[0]).endswith("/steamawards/2026"))


class OptionsTest(unittest.TestCase):
    def test_settings_defaults_match(self):
        opts = eh.options_from(Settings())
        self.assertEqual(opts, eh.options_from({}))
        self.assertEqual({k: getattr(Settings(), k) for k in opts}, opts)
        self.assertEqual(opts["event_mode"], "remind")     # nothing happens on the account by itself

    def test_nonsense_is_repaired(self):
        opts = eh.options_from({"event_mode": "buy", "event_queues_max": 999, "event_item_seconds": "x",
                                "event_queue": "yes", "event_notify": ["sale", "x"], "event_queue_type": 7,
                                "event_check_hours": float("inf")})
        self.assertEqual((opts["event_mode"], opts["event_queues_max"], opts["event_item_seconds"], opts["event_queue"],
                          opts["event_notify"], opts["event_queue_type"], opts["event_check_hours"]),
                         ("remind", 10, 5, True, ["sale"], "new", 6))


class RoundTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.now = NOW
        self.steam = FakeSteam()
        patch = mock.patch.object(eh, "CREDIT_SECONDS", 0.0)
        patch.start()
        self.addCleanup(patch.stop)
        self.helper = eh.Helper(lambda: self.dir, opener=self.steam, community=self.steam.open_community,
                                clock=lambda: self.now)
        self.helper.stop = Now()

    def go(self, mode="auto", signed=True, run=None, account="1", **opts):
        return self.helper.round(eh.options_from({"event_mode": mode, **opts}), account=account,
                                 login_secure=login() if signed else "", run=run)

    def test_auto_earns_everything_and_then_stops(self):
        out = self.go()
        self.assertEqual((out.report.queues, out.report.apps, out.report.gained, out.report.error), (3, 9, 3, ""))
        self.assertEqual((out.overview.earned, out.overview.open), (3, 0))
        before = self.steam.count("GetDiscoveryQueue")
        self.assertEqual(self.go().report, eh.Report())
        self.assertEqual(self.steam.count("GetDiscoveryQueue"), before)

    def test_waits_a_moment_before_it_gives_up_for_the_day(self):
        """v4.7.6: the item can reach the account a little after the last game of the queue."""
        real, asked = eh.Client.earned, []

        def late(client):
            asked.append(real(client))
            return 0 if len(asked) == 2 else asked[-1]          # 1 = the look before, 2 = right after the queue
        with mock.patch.object(eh.Client, "earned", late):
            out = self.go()
        self.assertEqual((out.report.capped, out.overview.earned), (False, 3))

    def test_says_what_steam_answered_when_nothing_was_added(self):
        self.steam.per_day = 0
        with mock.patch.object(eh, "dlog_info") as said:
            self.assertTrue(self.go().report.capped)
        self.assertIn("no item was added; Steam's answer: empty", said.call_args.args[1])
        self.assertEqual(eh.shape({"b": [1, 2], "a": 3, "id": 76561197960265729, "who": "me", "ok": True}),
                         "a=3, b=[2], id=int, ok=True, who=str")

    def test_stops_when_steam_counts_one_a_day(self):
        self.steam.per_day = 1
        out = self.go()
        self.assertEqual((out.report.queues, out.report.gained, out.report.capped), (2, 1, True))
        self.assertTrue(self.go().report.capped)            # no third queue today
        self.assertEqual(self.steam.finished, 2)
        self.steam.per_day = 9
        self.now += eh.DAY
        self.assertEqual(self.go().overview.earned, 3)

    def test_daily_maximum(self):
        self.assertEqual(self.go(event_queues_max=1).report.queues, 1)
        self.assertEqual(self.go(event_queues_max=1).report.queues, 0)
        self.assertEqual(self.go(event_queues_max=2, account="2").report.queues, 2)   # every account on its own

    def test_remind_only_looks(self):
        out = self.go("remind")
        self.assertIsNone(out.report)
        self.assertEqual({m for m, _n in self.steam.calls}, {"GET"})
        self.assertEqual(self.steam.count("GetDiscoveryQueue"), 0)
        self.assertEqual([n.kind for n in out.notices], ["awards", "sale", "open"])
        self.assertEqual(self.go("remind").notices, ())     # said once
        self.now += eh.DAY
        self.assertEqual([n.kind for n in self.go("remind").notices], ["open"])

    def test_without_login(self):
        out = self.go("remind", signed=False)
        self.assertIsNone(out.overview.earned)
        self.assertEqual((out.overview.reward.names, out.overview.error), (("Long Scarf",), ""))
        self.assertEqual(self.go(signed=False).report.error, eh.LOGIN)

    def test_no_sale_no_queue_unless_wanted(self):
        self.steam.sale = False
        self.assertEqual(self.go().report.queues, 0)
        self.assertEqual(self.go(event_queue_always=True, event_queues_max=2).report.queues, 2)

    def test_free_sticker(self):
        self.steam.sticker = True
        out = self.go(event_queue=False)
        self.assertEqual((out.report.sticker, out.report.apps, out.overview.sticker_next), (True, 0, NOW + eh.DAY))
        self.steam.sticker = True
        self.assertFalse(self.go(event_queue=False, event_sticker=False).report.sticker)

    def test_no_sticker_in_this_sale_is_no_error(self):
        self.steam.fail["CanClaimItem"] = 42
        self.assertEqual(self.go().report.error, "")

    def test_errors_have_a_reason(self):
        for name, trouble, kind in (("GetDiscoveryQueue", 404, eh.CHANGED), ("GetDiscoveryQueue", 429, eh.BUSY),
                                    ("GetDiscoveryQueue", "<html>", eh.CHANGED), ("SkipDiscoveryQueueItem", 84, eh.BUSY),
                                    ("SkipDiscoveryQueueItem", 8, eh.CHANGED), ("GetClaimedSaleRewards", 503, eh.BUSY),
                                    ("GetCurrentDefinition", '{"response":{"definition":{}}}', eh.CHANGED)):
            with self.subTest(name=name, trouble=trouble):
                self.steam.fail = {name: trouble}
                self.steam.earned = 0
                out = self.go(account=f"{name}{trouble}")
                self.assertIn(kind, (out.overview.error, out.report.error))
                self.assertEqual(self.helper.store.load()["busy"], 0)

    def test_already_seen_app_is_fine(self):
        self.assertIn(29, eh.OK_RESULTS)

    def test_other_token_after_refusal(self):
        self.helper.round(eh.options_from({"event_mode": "remind"}), account="1", login_secure=login(1))
        self.assertEqual(self.steam.community, 1)

    def test_calendar_failure_keeps_the_built_in_dates(self):
        self.steam.fail["calendar"] = True
        out = self.go("remind")
        self.assertEqual(out.overview.error, "")
        self.assertIn("Spring Sale 2027", [e.name for e in out.overview.events])

    def test_stop(self):
        self.helper.stop = Now(4)
        out = self.go()
        self.assertEqual((out.report.apps, out.report.stopped), (4, True))
        self.assertEqual(out.overview.queues_today, 1)

    def test_due(self):
        opts = eh.options_from({"event_mode": "auto"})
        self.assertTrue(self.helper.due(opts, "1"))
        self.assertFalse(self.helper.due(eh.options_from({"event_mode": "off"}), "1"))
        self.go()
        self.assertFalse(self.helper.due(opts, "1"))
        self.assertTrue(self.helper.due(opts, "2"))
        self.now += 6 * 3600
        self.assertTrue(self.helper.due(opts, "1"))
        self.helper.store.change(busy=int(self.now))        # the other app is at it
        self.assertFalse(self.helper.due(opts, "1"))
        self.now += eh.BUSY_SECONDS
        self.assertTrue(self.helper.due(opts, "1"))

    def test_new_steam_day_is_due_at_once(self):
        opts = eh.options_from({"event_mode": "auto", "event_check_hours": 48})
        self.now = eh.steam_time(__import__("datetime").date(2026, 12, 23)) - 60
        self.go()
        self.assertFalse(self.helper.due(opts, "1"))
        self.now += 120
        self.assertTrue(self.helper.due(opts, "1"))

    def test_broken_state_file(self):
        (self.dir / eh.STATE_FILE).write_text('{"accounts": 5, "calendar": [1, {}], "reward": "x", "told": 3, "busy": "x"}')
        self.assertEqual(self.go().overview.earned, 3)

    def test_ending_and_coming(self):
        self.now = NOW + 12 * eh.DAY
        self.assertIn("ending", [n.kind for n in self.go("remind").notices])
        self.now = eh.steam_time(__import__("datetime").date(2027, 3, 18)) - 3600
        out = self.go("remind")
        self.assertEqual([(n.kind, n.name, n.soon) for n in out.notices], [("sale", "Spring Sale 2027", True)])

    def test_login_is_not_in_errors(self):
        self.steam.fail["GetDiscoveryQueue"] = 404
        with self.assertRaises(eh.EventError) as ctx:
            c = eh.Client("", login(), opener=self.steam)
            c.queue("new")
        self.assertNotIn("token", str(ctx.exception))
        self.assertTrue(ctx.exception.__suppress_context__)


if __name__ == "__main__":
    unittest.main()
