"""The rank hunter in the classic window (v4.4.4) and the translated reasons of a cooldown."""
import datetime as dt

import tempfile
import time
import tkinter as tk
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import claim_reason, config as cfg, i18n, i18n_claim_reason, purchase_result, rank_hunter as rh
from steam_idle import rank_engine, rank_ui, rank_words
from steam_idle.freepackages import LOGIN_REDIRECT_LIMIT_DETAIL
from steam_idle.library import Game
from test_rank_hunter import KEY, SID, shared_ladder


def german(key, **kw):
    return i18n.Translator("de")(key, **kw)


class ClaimReasonTest(unittest.TestCase):
    def test_every_language_has_every_text(self):
        self.assertEqual(set(i18n_claim_reason.LANGS), set(i18n.TEXTS))
        for key, row in i18n_claim_reason._ROWS.items():
            self.assertEqual(len(row), 17, key)
            for lang in i18n_claim_reason.LANGS:
                for name in ("used", "limit", "minutes", "n", "detail"):
                    self.assertEqual("{%s}" % name in row[0], "{%s}" % name in i18n.TEXTS[lang][key], (lang, key))

    def test_the_line_from_the_photo_is_german_now(self):
        line = german("free_cooldown_banner", clock="1:18:37", reason=claim_reason.shown(LOGIN_REDIRECT_LIMIT_DETAIL, german))
        self.assertIn("Steam leitet das Hinzufügen zur Login-Seite um", line)
        self.assertNotIn("Steam sends", line)

    def test_every_reason_of_a_cooldown(self):
        for text, part in (("HTTP 429 while reading store page", "Zu viele Anfragen"),
                           ("probe: HTTP 429", "Zu viele Anfragen"),
                           ("rate limited (success=84)", "Aktivierungslimit"),
                           (purchase_result.describe(53, "en"), "Aktivierungslimit"),
                           ("store lookup error", "Shop-Seite"),
                           ("Steam limit reached: 49/50 in 60 min", "49 von 50 in 60 Min."),
                           (f"3 consecutive Steam rejections ({LOGIN_REDIRECT_LIMIT_DETAIL}) – likely Steam's activation limit",
                            "3-mal hintereinander abgelehnt, vermutlich das Aktivierungslimit (Steam leitet")):
            self.assertIn(part, claim_reason.shown(text, german), text)

    def test_unknown_words_stay(self):
        for text in ("", "Steam: Etwas ganz anderes (code 53)", "SubID 5 added"):
            self.assertEqual(claim_reason.shown(text, german), text)


class WordsTest(unittest.TestCase):
    def test_dates(self):
        today = dt.date(2026, 12, 23)
        self.assertEqual(rank_ui.date_text(10, "de", today), "02.01.2027")
        self.assertEqual(rank_ui.date_text(10, "en", today), "2027-01-02")
        for lang in i18n.TEXTS:
            self.assertIn("2027", rank_ui.date_text(10, lang, today))

    def test_never_and_far_away_have_no_date(self):
        words = rank_words.Words(i18n.Translator("de"))
        opts = rh.normalize_options({"rank_goals": "20k"})
        for per_day in (0.0, 0.0001):
            r = rh.report(100.0, rh.Pace(per_day, "measured", 24), opts)
            self.assertEqual(words.rows(r, lambda _d: self.fail("no date"))[1][3], "–")


class WindowTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        base = Path(folder.name)
        names = ("CONFIG_FILE", "DONE_FILE", "ACHIEVEMENTS_DONE_FILE", "CLAIMED_FREE_FILE", "FREE_CACHE_FILE")
        for name in names:
            patch = mock.patch.object(cfg, name, base / getattr(cfg, name).name)
            patch.start()
            self.addCleanup(patch.stop)
        for name in ("DATA_DIR", "CACHE_DIR"):
            patch = mock.patch.object(cfg, name, base)
            patch.start()
            self.addCleanup(patch.stop)
        from steam_idle.app import App
        self.save = mock.patch("steam_idle.app.save_settings").start()
        mock.patch.object(App, "_load_library", lambda *_a, **_k: None).start()
        self.addCleanup(mock.patch.stopall)
        try:        # not when loading: Tk 9.1 on the Mac crashes after a window that was never shown
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("needs a display")
        self.addCleanup(self.root.destroy)
        self.app = App(self.root)
        self.app.settings.steam_id = "76561198000000001"
        self.root.geometry("1100x700+0+0")
        self.root.deiconify()
        self.app.games = [Game(1, "One", 9_990 * 60), Game(2, "Free", 5 * 60, kind="free"),
                          Game(3, "Lent", 700 * 60, kind="family")]

    def pump(self, until, seconds=8.0):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.root.update()
            if until():
                return
            time.sleep(0.02)
        self.fail("nothing happened")

    def open_stats(self):
        self.app.tabs.select(self.app.stats_tab)
        self.pump(lambda: self.app._rank_panel.winfo_ismapped())
        return self.app._rank_panel

    def run_games(self, start=9_990.0, elapsed=1800.0, paused=False):
        job = SimpleNamespace(appid=1, state="running", elapsed=elapsed, start_hours=start)
        snap = SimpleNamespace(running=[job], completed={}, pending=[], history=[], finished=0, total=1)
        return SimpleNamespace(snapshot=lambda: snap, is_paused=paused, fixed_seconds=None)

    def test_card_is_on_the_page_and_matches_the_tile(self):
        panel = self.open_stats()
        self.assertEqual(panel.total.cget("text"), "9,995 h" if not panel.words.german else "9.995 h")
        self.assertEqual(self.app.stats_cards["st_hours"][0].get(), panel.total.cget("text"))   # the lent game is out of both
        self.assertEqual(len(panel.parts), 4)
        self.assertEqual(panel.report.next.goal.hours, 10_000)
        self.assertGreater(len(panel._rows), 3)
        self.assertTrue(panel._rows[1][0].cget("text").startswith("10"))

    def test_counts_on_only_while_something_runs(self):
        panel = self.open_stats()
        with mock.patch.object(type(self.app), "_rank_running", return_value=0):
            self.assertFalse(panel.count())
        panel.show(panel.report, 32, time.monotonic() - 3600, True, "seconds")
        self.assertTrue(panel.count())      # 32 h later the goal is behind
        self.assertEqual(panel.parts, (0, 0, 0, 0))
        self.assertEqual(self.app.stats_cards["st_hours"][0].get().replace(",", "").replace(".", ""), "10027 h")

    def test_run_time_is_never_added_on_top(self):
        self.app.playtime_scheduler = self.run_games(9_989.8, 1800)
        self.addCleanup(setattr, self.app, "playtime_scheduler", None)
        games = {g.appid: g.playtime_hours for g in self.app._rank_games()}
        self.assertAlmostEqual(games[1], 9_990.3, 1)
        self.assertEqual(self.app._rank_running(), 1)
        self.app.playtime_scheduler = self.run_games(paused=True)
        self.assertEqual(self.app._rank_running(), 0)

    def test_can_be_switched_off_and_on(self):
        panel = self.open_stats()
        self.app.vars["rank_card"].set(False)
        self.app._rank_save()
        self.assertFalse(panel.winfo_manager())
        self.app._render_stats()
        self.assertEqual(self.app.stats_cards["st_hours"][0].get().replace(",", "").replace(".", ""), "10695 h")
        self.app.vars["rank_card"].set(True)
        self.app._rank_save()
        self.app._render_stats()
        self.assertTrue(panel.winfo_manager())

    def test_settings_are_saved(self):
        app, s = self.app, self.app.settings
        picks = app._rank_picks
        app.vars["rank_goal_mode"].set(picks["rank_goal_mode"]["step"])
        app.vars["rank_step_hours"].set("5")            # below the limit
        app.vars["rank_clock"].set(picks["rank_clock"]["days"])
        app.vars["rank_goals"].set("Friend = 12k; 20k")
        app._rank_save()
        self.assertEqual((s.rank_goal_mode, s.rank_step_hours, s.rank_clock, s.rank_goals),
                         ("step", 10, "days", "Friend = 12k; 20k"))
        self.assertEqual(app.vars["rank_step_hours"].get(), "10")
        app.vars["rank_goals"].set("twelve")
        app._rank_save()
        self.assertEqual(s.rank_goals, "Friend = 12k; 20k")      # the last list that can be read stays
        self.assertEqual(app.vars["rank_goals"].get(), "twelve")  # and nobody loses what they typed
        self.assertEqual(str(app._rank_goals_hint.cget("foreground")), rank_ui.WARN)

    def test_ladder_settings_are_saved(self):
        app, s = self.app, self.app.settings
        self.assertTrue(app._rank_boxes["ladder_key"].instate(["disabled"]))
        self.assertNotEqual(app._rank_boxes["ladder_key"].cget("show"), "")     # nobody reads it over the shoulder
        app._rank_next = 1e9
        app.vars["rank_ladder"].set(True)
        app.vars["ladder_key"].set(f" {KEY} ")
        app.vars["rank_ladder_area"].set(app._rank_picks["rank_ladder_area"]["world"])
        app.vars["rank_ladder_hours"].set("0")
        app.vars["rank_ladder_rows"].set("500")
        app._rank_save()
        self.assertEqual((s.rank_ladder, s.ladder_key, s.rank_ladder_area, s.rank_ladder_hours, s.rank_ladder_rows),
                         (True, KEY, "world", 0, 100))
        self.assertTrue(app._rank_boxes["ladder_key"].instate(["!disabled"]))
        self.assertEqual(app._rank_next, 0.0)       # the first answer does not wait ten minutes

    def test_ladder_on_the_card(self):
        app, s = self.app, self.app.settings
        s.steam_id = SID
        panel = self.open_stats()
        self.assertEqual(panel.ladder.cget("text"), app.t("rk_ladder_off"))
        self.assertFalse(panel.ask.winfo_manager())
        s.rank_ladder, s.ladder_key = True, KEY
        app._rank.save_ladder(SID, shared_ladder())
        app._rank_refresh()
        self.pump(lambda: panel.places.winfo_ismapped())
        self.assertEqual(panel.place_boxes["country"][2].cget("text").replace(",", "."), "#8.685")
        self.assertIn("(DE)", panel.place_boxes["country"][1].cget("text"))
        self.assertTrue(any("#3 Near" in row[0].cget("text") for row in panel._rows))
        self.assertTrue(panel.ask.winfo_manager())
        with mock.patch.object(rank_ui.webbrowser, "open") as opened:
            panel.link.event_generate("<Button-1>")
        opened.assert_called_once_with(rh.LADDER_SITE)      # a condition of their API

    def test_ladder_button_and_error(self):
        app, s = self.app, self.app.settings
        s.steam_id, s.rank_ladder, s.ladder_key = SID, True, KEY
        panel = self.open_stats()
        with mock.patch.object(app._rank, "fetch", return_value=True) as fetch:
            app._rank_ask()
        fetch.assert_called_once_with(SID, "country", KEY)
        app._rank.error, app._rank._ask_at = "throttled", time.time() + 60
        app._rank_tick(time.monotonic())                    # the answer is there, the card reads again
        self.pump(lambda: panel.ladder.cget("text") == app.t("rk_err_throttled"))
        self.assertTrue(panel.ask.instate(["disabled"]))

    def test_ladder_waits_while_everything_is_stopped(self):
        with mock.patch.object(rank_engine, "look_at_ladder") as look, \
                mock.patch.object(type(self.app), "_stop_holds", return_value=True):
            self.app._rank_next = 0.0
            self.app._rank_tick(time.monotonic() + 5)
            self.pump(lambda: not self.app._rank_writing)
            look.assert_not_called()

    def test_step_fields_are_grey_without_steps(self):
        self.assertTrue(self.app._rank_boxes["rank_step_hours"].instate(["disabled"]))
        self.app.vars["rank_goal_mode"].set(self.app._rank_picks["rank_goal_mode"]["step"])
        self.app._rank_save()
        self.assertTrue(self.app._rank_boxes["rank_step_hours"].instate(["!disabled"]))

    def test_gear_leads_to_the_group(self):
        self.open_stats()
        self.app._open_rank_settings()
        self.assertEqual(self.app.tabs.select(), str(self.app.settings_tab))
        group = self.app._settings_groups["rank_group"]
        canvas = self.app._settings_canvas
        self.pump(lambda: 0 <= group.winfo_rooty() - canvas.winfo_rooty() < canvas.winfo_height())

    def test_small_window_scrolls_instead_of_squeezing(self):
        self.root.geometry("960x620+0+0")
        panel = self.open_stats()
        canvas = panel.master.master
        self.pump(lambda: canvas.yview()[1] < 1.0)
        self.assertGreaterEqual(panel.winfo_height(), panel.winfo_reqheight())
        self.assertGreaterEqual(self.app.stats_canvas.winfo_height(), 150)

    def test_sample_is_written_once(self):
        with mock.patch.object(rank_engine, "take_sample") as take:
            self.app._rank_next = 0.0
            now = time.monotonic() + 5
            self.app._rank_tick(now)
            self.app._rank_tick(now + 1)
            self.pump(lambda: not self.app._rank_writing)
        self.assertEqual(take.call_count, 1)


if __name__ == "__main__":
    unittest.main()
