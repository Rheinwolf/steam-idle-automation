"""The package catalog in both windows (v4.6.2): cache options, "Stop everything", pack search. No network."""
import time
import unittest
from unittest import mock

from steam_idle import cache_store, config as cfg, engine_packages as ep, steam_packages as sp
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests import test_bundles_tab as windows
from tests.test_steam_packages import Steam

STATES = (sp.OFF, sp.IDLE, sp.RUNNING, sp.LIVE, sp.PAUSED, sp.WAITING)


class WordsTest(unittest.TestCase):
    def test_every_state_in_every_language(self):
        for lang in TEXTS:
            t = Translator(lang)
            for state in STATES:
                for phase in ("listed", "bundles", "shop", "hidden"):
                    st = sp.Status(state, "full", phase, 5, 10, 7200.0, 3, 4, 5, 9000, 6, 7, 1.7e9, 1.7e9, 0.0, "HTTP 500", 1.7e9)
                    for text in (ep.state_text(t, st), ep.stock_text(t, st), ep.pack_state(t, st), t(ep.pack_button(st))):
                        self.assertTrue(text and "pk_" not in text and "{" not in text, f"{lang} {state}: {text}")

    def test_buttons(self):
        s = Settings()

        def shown(**status):
            return {k for k, on in ep.buttons(sp.Status(**status), s).items() if on}
        self.assertEqual(shown(), {"start"})
        s.pkgs_on = True
        self.assertEqual(shown(state=sp.RUNNING, walk="full", subs=3), {"pause", "delete"})
        self.assertEqual(shown(state=sp.IDLE, subs=3, full=1.0), {"update", "full", "pause", "delete"})
        s.pkgs_paused = True
        self.assertEqual(shown(state=sp.PAUSED, walk="full", subs=3), {"go_on", "delete"})
        self.assertEqual(ep.stock_text(Translator("en"), sp.Status()), "")


def connect(catalog, steam):
    """The catalog of a window asks this Steam, without waiting."""
    catalog._opener, catalog._open_stream, catalog._pause = steam, steam.open, lambda _seconds: None


def small():
    return Steam(bundles=(5, 232), subs=(7, 469), hidden=(3,), top=500)


class ClassicTest(windows.ClassicWindow):
    """The window of the pack search tests, with a catalog that asks a made-up Steam."""
    test_packs = test_marked_games_and_packs_go_into_the_cart_together = test_asks_again_for_a_lot_of_money = None

    def setUp(self):
        super().setUp()
        self.steam_store = small()
        connect(self.app.packages, self.steam_store)
        self.addCleanup(self.app.packages.close)
        self.yes = mock.patch("steam_idle.steam_packages_ui.messagebox.askyesno", return_value=True).start()

    def walk(self):
        self.app._pkgs_start()
        self.until(lambda: not self.app.packages.running and self.app.packages.status.full, 20)
        self.app._pkgs_show()

    def test_options(self):
        app, s = self.app, self.app.settings
        self.assertFalse(app.vars["pkgs_on"].get())                         # hours of loading only when asked for
        self.assertEqual([n for n, x in app._pkgs_buttons.items() if x.winfo_manager()], ["start"])
        app.vars["pkgs_minutes"].set("17")
        app.vars["pkgs_recent"].set("nonsense")
        app.vars["pkgs_scope"].set(app.t("pkgs_scope_store"))
        app._pkgs_changed()
        self.assertEqual((s.pkgs_minutes, s.pkgs_recent, s.pkgs_scope), (17, 100_000, "store"))
        self.assertEqual(cfg.load_settings(cfg.CONFIG_FILE).pkgs_minutes, 17)
        app.vars["pkgs_scope"].set(app.t("pkgs_scope_hidden"))
        app.vars["pkgs_on"].set(True)
        app._pkgs_changed()                                                 # the tick is the start
        self.until(lambda: not app.packages.running and app.packages.status.full, 20)
        app._pkgs_show()
        st = app.packages.status
        self.assertEqual((st.bundles, st.subs, st.hidden), (2, 2, 1))
        self.assertIn("2 bundles", app.vars["pk_stock"].get())
        self.assertEqual([n for n, x in app._pkgs_buttons.items() if x.winfo_manager()], ["update", "pause", "full", "delete"])
        app._pkgs_pause()
        self.assertTrue(s.pkgs_paused)
        self.assertEqual(app.vars["pk_line"].get(), app.t("pk_st_paused"))

    def test_delete_and_cache_table(self):
        app = self.app
        self.assertFalse(app._refresh_cache("steam_packages"))              # switched off: says so, loads nothing
        self.assertEqual(self.steam_store.asked, [])
        self.walk()
        with mock.patch.object(app, "_selected_cache", return_value="steam_packages"):
            app.on_cache_delete()
        self.until(lambda: not cache_store.load_head(cfg.CACHE_DIR / sp.CACHE_FILE))
        self.assertTrue(app.settings.pkgs_paused)                           # does not begin again by itself
        app.packages.tick()
        self.assertFalse(app.packages.running)

    def test_stop_everything(self):
        app = self.app
        app.packages._pause = lambda _seconds: time.sleep(0.05)
        app._pkgs_start()
        self.assertEqual(app._stop_counts()["scans"], 1)
        app._stop_parts(("scans",), 1.0)
        self.until(lambda: not app.packages.running)
        self.assertEqual(app._stop_counts()["scans"], 0)
        self.assertTrue(cache_store.load_head(cfg.CACHE_DIR / sp.CACHE_FILE)["walk"])     # goes on there next time

    def test_pack_search_reads_the_catalog(self):
        app = self.app
        self.show_packs()
        before = set(self.keys())
        self.assertNotIn("bundle:5", before)
        with mock.patch.object(app._store_packs, "winfo_viewable", return_value=True):    # the window is hidden in tests
            self.walk()
            app._bd_follow()
            found = {"bundle:5", "bundle:232", "sub:7", "sub:469"}
            self.until(lambda: set(self.keys()) == found)       # the old rows go a moment later on a slow computer
        self.assertEqual(set(self.keys()), found)
        self.assertIn(app.t("bd_kept"), app._bd_status.get())
        self.assertEqual(str(app._bd_load_btn.cget("text")), app.t("pk_update"))

    def test_stream_of_free_packages_feeds_it(self):
        self.app.settings.pkgs_on = True
        self.app._fl._take_packages([469], {}, False)
        self.assertEqual(self.app.packages.status.waiting, 1)


class QtTest(windows.QtWindow):
    test_packs = test_marks_and_cart = None

    def setUp(self):
        super().setUp()
        self.engine = self.win.live.engine
        self.catalog = self.engine.packages
        mock.patch.object(cfg, "save_settings", lambda *_a: None).start()
        connect(self.catalog, small())
        self.addCleanup(self.catalog.close)
        mock.patch.object(self.engine, "post", lambda fn: fn()).start()
        mock.patch.object(self.win.live, "call", lambda work, _o, done=lambda _r: None: done(work())).start()

    def part(self):
        self.engine.games, page = [], self.win.settings_page
        page.open("cache")
        group = page.group_page("cache")
        self.until(lambda: "packages" in group.parts())
        return group.parts()["packages"]

    def test_block(self):
        part = self.part()
        shown = lambda: {k for k, button in part.buttons.items() if not button.isHidden()}  # noqa: E731
        self.assertEqual(shown(), {"start"})
        group = self.win.settings_page.group_page("cache")
        for name, other in group.parts().items():       # nothing but the rare options is folded away
            if name in ("packages", "profile_check", "cache_table", "pictures", "store_pictures"):
                self.assertTrue(other.isVisibleTo(group), name)
        part.buttons["start"].click()
        self.assertTrue(self.s.pkgs_on)
        self.until(lambda: not self.catalog.running and self.catalog.status.full, 20)
        self.until(lambda: shown() == {"update", "full", "pause", "delete"})
        self.assertIn("2 bundles", part.stock.text())
        part.buttons["pause"].click()
        self.assertTrue(self.s.pkgs_paused)
        with mock.patch("steam_idle.qt_ui.part_packages.ask", return_value=True):
            part.delete()
        self.until(lambda: shown() == {"start"})
        self.assertEqual(cache_store.load_head(cfg.CACHE_DIR / sp.CACHE_FILE), {})

    def test_engine(self):
        e = self.engine
        self.assertEqual(e.refresh_cache("steam_packages"), e.t("pk_off"))
        self.catalog._pause = lambda _seconds: time.sleep(0.05)
        self.s.pkgs_on = True
        e._packages_options({"pkgs_on"})
        self.assertTrue(self.catalog.running and e.cache_busy()["steam_packages"])
        self.assertEqual(e.stop_counts()["scans"], 1)
        e._stop_scans()
        self.until(lambda: not self.catalog.running)
        e.free.live._take_packages([469], {}, False)
        self.assertEqual(self.catalog.status.waiting, 1)

    def test_pack_search(self):
        self.page.show_view("packs")
        self.until(self.keys)
        self.s.pkgs_on = True
        self.engine.start_packages()
        self.until(lambda: "bundle:5" in self.keys(), 20)
        self.until(lambda: not self.catalog.running)
        self.assertIn("package catalog", self.page.packs.state.text())
        self.assertEqual(self.page.packs.load_btn.text(), "Update now")


if __name__ == "__main__":
    unittest.main()
