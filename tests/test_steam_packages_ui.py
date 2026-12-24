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
        self.until(lambda: self.page.packs.load_btn.text() != "Pause")   # the window learns of the end a moment later
        self.assertIn("package catalog", self.page.packs.state.text())
        self.assertEqual(self.page.packs.load_btn.text(), "Update now")


if __name__ == "__main__":
    unittest.main()
