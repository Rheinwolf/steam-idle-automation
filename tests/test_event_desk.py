"""Event helper behind a window: when it starts, what it says, and to whom."""
from __future__ import annotations

import time
import unittest

from steam_idle import event_helper as eh
from steam_idle.config import Settings
from steam_idle.event_desk import EventDesk
from steam_idle.i18n import TEXTS, Translator

R = eh.Reward(11, 0, 4_000_000_000, 3, ("Scarf",))


class FakeHelper:
    clock = staticmethod(time.time)

    def __init__(self, *outcomes) -> None:
        self.outcomes, self.calls, self.ready = list(outcomes), [], True
        self.stop = __import__("threading").Event()

    def due(self, _opts, _account) -> bool:
        return self.ready

    def view(self, _account) -> eh.Overview:
        return eh.Overview(reward=R, earned=1)

    def round(self, _opts, *, run, progress, **_kw):
        self.calls.append(run)
        progress(eh.Report(apps=1))
        out = self.outcomes.pop(0)
        if isinstance(out, Exception):
            raise out
        return out


class DeskTest(unittest.TestCase):
    def desk(self, *outcomes, **settings):
        self.jobs, self.lines, self.pc, self.phone, self.blocked = [], [], [], [], False
        s = Settings(**settings)
        self.helper = FakeHelper(*outcomes)
        desk = EventDesk(lambda: s, lambda: Translator("en"), log=self.lines.append, post=self.jobs.append,
                         changed=lambda: None, desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n),
                         blocked=lambda: self.blocked, helper=self.helper)
        desk.tick(-100.0)       # the first look waits a little
        self.assertEqual(self.helper.calls, [])
        return desk

    def finish(self, desk) -> None:
        end = time.monotonic() + 5
        while desk.running and time.monotonic() < end:
            while self.jobs:
                self.jobs.pop(0)()
            time.sleep(0.005)
        self.assertFalse(desk.running)

    def test_news_reach_log_pc_and_phone(self):
        view = eh.Overview(reward=R, earned=3)
        desk = self.desk(eh.Outcome(view, (eh.Notice("k", eh.SALE, "Winter Sale", 5),), eh.Report(3, 36, 3)))
        desk.tick(0.0)
        self.finish(desk)
        self.assertEqual(self.helper.calls, [None])
        self.assertEqual(len(self.lines), 2)
        self.assertIn("3 done, 36 games", self.lines[0])
        self.assertEqual((len(self.pc), self.pc), (1, self.phone))

    def test_switched_off_channels_and_quiet_rounds(self):
        desk = self.desk(eh.Outcome(eh.Overview(), (eh.Notice("k", eh.SALE, "X", 5),)), eh.Outcome(eh.Overview(), (), eh.Report()),
                         event_desktop=False, event_phone=False)
        for now in (0.0, 100.0):
            desk.tick(now)
            self.finish(desk)
        self.assertEqual((len(self.lines), self.pc, self.phone), (1, [], []))

    def test_same_problem_is_logged_once(self):
        bad = eh.Outcome(eh.Overview(error=eh.NETWORK))
        desk = self.desk(bad, bad, eh.Outcome(eh.Overview()), bad)
        for now in (0.0, 100.0, 200.0, 300.0):
            desk.tick(now)
            self.finish(desk)
        self.assertEqual(len(self.lines), 2)

    def test_failed_look_in_automatic_mode_is_reported(self):
        bad = eh.Outcome(eh.Overview(error=eh.CHANGED), (), eh.Report())
        desk = self.desk(bad, bad)
        for now in (0.0, 100.0):
            desk.tick(now)
            self.finish(desk)
        self.assertEqual((len(self.lines), len(self.pc)), (1, 1))

    def test_not_while_the_account_changes_and_once_a_minute(self):
        desk = self.desk(eh.Outcome(eh.Overview()))
        self.blocked = True
        desk.tick(0.0)
        self.assertFalse(desk.start(True))
        self.blocked = False
        desk.tick(30.0)
        self.assertEqual(self.helper.calls, [])
        desk.tick(61.0)
        self.finish(desk)
        self.assertEqual(self.helper.calls, [None])

    def test_crash_is_not_the_end(self):
        desk = self.desk(RuntimeError("secret"))
        self.assertTrue(desk.start(True))
        self.assertIn("0 queues done", desk.lines()[0])
        self.finish(desk)
        self.assertIn("needs an update", " ".join(self.lines))
        self.assertNotIn("secret", " ".join(self.lines))

    def test_every_language_fills_every_line(self):
        now = time.time()
        view = eh.Overview(now, R, 1, (eh.Event(eh.SALE, "S", 0, int(now) + 9), eh.Event(eh.FEST, "F", int(now) + 9, int(now) + 99),
                                       eh.Event(eh.NEXTFEST, "N", int(now) + 9, int(now) + 99, True)), 2, True, int(now) + 9, eh.BUSY)
        rep = eh.Report(1, 12, 1, True, True, True, eh.LOGIN)
        for lang in TEXTS:
            t = Translator(lang)
            lines = eh.overview_lines(t, view, now, signed_in=True) + eh.event_lines(t, view, now) + [eh.report_text(t, rep, view)]
            lines += eh.overview_lines(t, eh.Overview(now, R), now, signed_in=False) + eh.overview_lines(t, eh.Overview(), now, signed_in=False)
            for kind in eh.NOTICES:
                for soon in (False, True):
                    lines.append(eh.notice_text(t, eh.Notice("k", kind, "Name", 5, -1, 3, soon)))
            for line in lines:
                self.assertTrue(line)
                self.assertNotIn("{", line)
                self.assertNotIn("ev_", line)

    def test_status_for_phone_and_ai(self):
        st = self.desk().status()
        self.assertEqual((st["mode"], st["items_earned"], st["items_total"], st["running"]), ("remind", 1, 3, False))


if __name__ == "__main__":
    unittest.main()
