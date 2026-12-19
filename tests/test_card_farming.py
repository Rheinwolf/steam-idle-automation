import io
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import card_farming as cf

STEAMID = 76561198000000001
LOGIN = f"{STEAMID}%7C%7CeyJhbGciOi.fake.token"

PAGE1 = """
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/400/"></a>
  <div class="badge_title">Team &amp; Fortress&nbsp;<span class="badge_view_details">View details</span></div>
  <div class="badge_title_stats_playtime">&nbsp;12.5 hrs on record</div>
  <span class="progress_info_bold">3 card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/570/?border=1"></a>
  <div class="badge_title">Foil Row&nbsp;</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/730/"></a>
  <div class="badge_title">Done Game&nbsp;</div>
  <span class="progress_info_bold">No card drops remaining</span>
</div>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/badges/1/"></a>
  <div class="badge_title">Years of Service</div>
</div>
<div class="pageLinks"><a class="pagelink" href="?p=2">2</a></div>
"""

PAGE2 = """
<script>g_steamID = "76561198000000001";</script>
<div class="badge_row is_link">
  <a class="badge_row_overlay" href="https://steamcommunity.com/profiles/76561198000000001/gamecards/10/"></a>
  <div class="badge_title">Counter&nbsp;</div>
  <div class="badge_title_stats_playtime">&nbsp;1,234.5 hrs on record</div>
  <span class="progress_info_bold">1 card drop remaining</span>
</div>
"""


class _Resp(io.BytesIO):
    def __init__(self, body: str, url: str = "https://steamcommunity.com/x"):
        super().__init__(body.encode())
        self._url = url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class ParseTests(unittest.TestCase):
    def test_steamid_from_cookie(self):
        self.assertEqual(cf.steamid_from_login_secure(LOGIN), STEAMID)
        self.assertEqual(cf.steamid_from_login_secure(f"{STEAMID}||abc"), STEAMID)
        self.assertIsNone(cf.steamid_from_login_secure("garbage"))
        self.assertIsNone(cf.steamid_from_login_secure(""))

    def test_parse_badges_page(self):
        games = cf.parse_badges_page(PAGE1)
        self.assertEqual([(g.appid, g.name, g.drops, g.hours) for g in games],
                         [(400, "Team & Fortress", 3, 12.5), (730, "Done Game", 0, 0.0)])
        self.assertEqual(cf.page_count(PAGE1), 2)
        self.assertEqual(cf.parse_badges_page(PAGE2)[0].hours, 1234.5)

    def test_with_drops_sorts_and_excludes(self):
        games = cf.parse_badges_page(PAGE1) + cf.parse_badges_page(PAGE2)
        self.assertEqual([g.appid for g in cf.with_drops(games)], [10, 400])
        self.assertEqual([g.appid for g in cf.with_drops(games, excluded=[10])], [400])

    def test_normalize_check_minutes(self):
        self.assertEqual(cf.normalize_check_minutes("1"), cf.MIN_CHECK_MINUTES)
        self.assertEqual(cf.normalize_check_minutes(999), cf.MAX_CHECK_MINUTES)
        self.assertEqual(cf.normalize_check_minutes("x"), cf.DEFAULT_CHECK_MINUTES)

    def test_fetch_reads_all_pages_and_detects_logout(self):
        urls = []

        def opener(req, timeout=0):
            urls.append(req.full_url)
            return _Resp(PAGE2 if "p=2" in req.full_url else PAGE1)

        session = cf.CommunitySession("sid", LOGIN)
        games = cf.fetch_card_games(session, STEAMID, opener=opener)
        self.assertEqual(sorted(g.appid for g in games), [10, 400, 730])
        self.assertEqual(len(urls), 2)
        self.assertIn("/profiles/76561198000000001/badges/", urls[0])
        out = cf.fetch_card_games(session, STEAMID,
                                  opener=lambda req, timeout=0: _Resp("<html/>", "https://steamcommunity.com/login/home/"))
        self.assertIsNone(out)

    def test_community_session_cookie_domain(self):
        session = cf.CommunitySession("sid", LOGIN)
        session.build_opener()
        self.assertTrue(all(c.domain == "steamcommunity.com" for c in session._jar))


class _FakeJob:
    def __init__(self):
        self.stopped = False

    def running(self):
        return not self.stopped

    def request_stop(self):
        self.stopped = True


class FarmerTests(unittest.TestCase):
    def test_farms_until_all_drops_are_gone(self):
        rounds = [
            [cf.CardGame(1, "A", 1), cf.CardGame(2, "B", 2), cf.CardGame(3, "C", 5)],
            [cf.CardGame(1, "A", 0), cf.CardGame(2, "B", 1), cf.CardGame(3, "C", 5)],
            [cf.CardGame(1, "A", 0), cf.CardGame(2, "B", 0), cf.CardGame(3, "C", 0)],
        ]
        events, started, released, jobs = [], [], [], {}

        def start(g):
            started.append(g.appid)
            jobs[g.appid] = _FakeJob()
            return jobs[g.appid]

        clock = [0.0]
        farmer = cf.CardFarmer(lambda: rounds.pop(0), start, lambda g: released.append(g.appid),
                               lambda kind, *a: events.append(kind), max_parallel=2, check_minutes=5,
                               sleep=lambda s: clock.__setitem__(0, clock[0] + 60), clock=lambda: clock[0])
        farmer.run()
        self.assertEqual(started, [1, 2, 3])
        self.assertEqual(sorted(released), [1, 2, 3])
        self.assertTrue(all(j.stopped for j in jobs.values()))
        self.assertEqual(events.count(cf.EV_FINISHED), 3)
        self.assertEqual(events[-2:], [cf.EV_DONE, cf.EV_ENDED])

    def test_auth_failure_ends_without_done(self):
        events = []
        farmer = cf.CardFarmer(lambda: None, lambda g: None, lambda g: None,
                               lambda kind, *a: events.append(kind))
        farmer.run()
        self.assertEqual(events, [cf.EV_AUTH, cf.EV_ENDED])

    def test_stop_releases_running_games(self):
        released = []
        farmer = cf.CardFarmer(lambda: [cf.CardGame(1, "A", 3)], lambda g: _FakeJob(),
                               lambda g: released.append(g.appid), lambda kind, *a: None,
                               sleep=lambda s: farmer.stop())
        farmer.run()
        self.assertEqual(released, [1])
        self.assertEqual(farmer.jobs, {})


class CardWindowTests(unittest.TestCase):
    def test_window_lists_games_with_drops(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       free_sessionid="s", free_steam_login_secure=LOGIN), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    games = cf.parse_badges_page(PAGE1) + cf.parse_badges_page(PAGE2)
                    with mock.patch.object(app_mod.card_farming, "fetch_card_games", lambda *_a, **_k: games), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showwarning",
                                              lambda *a, **k: self.fail("no login in test")):
                        for key, val in (("free_sessionid", "s"), ("free_steam_login_secure", LOGIN)):
                            if key in app.vars:
                                app.vars[key].set(val)
                        app.settings.free_sessionid, app.settings.free_steam_login_secure = "s", LOGIN
                        app._open_card_farming()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def find(widget, cls):
                            for child in widget.winfo_children():
                                if child.winfo_class() == cls:
                                    return child
                                hit = find(child, cls)
                                if hit is not None:
                                    return hit
                            return None

                        tree = find(win, "Treeview")
                        end = time.monotonic() + 5
                        while time.monotonic() < end and len(tree.get_children()) < 2:
                            root.update()
                            time.sleep(0.02)
                        self.assertEqual(list(tree.get_children()), ["10", "400"])
                        app._open_card_farming()  # second call only raises the open window
                        self.assertEqual(len([w for w in root.winfo_children() if isinstance(w, tk.Toplevel)]), 1)
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
