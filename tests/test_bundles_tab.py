"""Packs, marks and the cart in the classic and in the Qt window. The cart is a fake one."""
import gc
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import bundles as b, bundles_view as view, cache_store, cart, config as cfg, store_search as ss
from steam_idle.config import Settings, save_settings
from steam_idle.i18n import Translator

from tests.test_bundles import FIX
from tests.test_cart import FakeCart, login

try:
    import tkinter as tk
    from steam_idle import app as app_mod
except ImportError:
    tk = None

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


def fill_cache(folder):
    shelf = b.Shelf({p.key: p for p in map(b.parse_item, FIX["items"]) if p}, time.time(), time.time())
    b.save(Path(folder) / b.CACHE_FILE, shelf)


def fake_check(marks, owned, in_cart, limit, *, language="english"):
    """Today's prices are those of the list; games go into the cart as package 9000 + AppID."""
    plan = cart.Plan()
    for m in marks:
        line = cart.Line(m, "sub", 9000 + m.id, m.price) if m.kind == "app" else cart.Line(m, m.kind, m.id, m.price)
        plan.lines.append(line) if line.key not in in_cart else plan.left_out.append((m, cart.IN_CART))
    return plan


class FakeSteam:
    """Patches everything that would leave this computer."""

    def __init__(self, test):
        self.cart, self.opened = FakeCart(), []
        real = cart.Client
        for p in (mock.patch.object(cart, "check", fake_check),
                  mock.patch.object(cart, "Client", lambda secure, country: real(secure, country, opener=self.cart)),
                  mock.patch.object(b, "refresh", side_effect=AssertionError("asked Steam")),
                  mock.patch("webbrowser.open", self.opened.append)):
            p.start()
        test.addCleanup(mock.patch.stopall)


@unittest.skipIf(tk is None or (sys.platform.startswith("linux") and not os.environ.get("DISPLAY")), "needs a display")
class ClassicWindow(unittest.TestCase):
    def setUp(self):
        from tests.test_store_search import _catalog, _tags
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        self.addCleanup(lambda: cfg.set_data_dir(old))
        self.addCleanup(cache_store.close_all)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(Settings(language="en", debug_log_level="off", steam_path="__none__", catalog_cache=True,
                               store_search_live=False, cart_pause_ms=250), cfg.CONFIG_FILE)
        fill_cache(cfg.CACHE_DIR)
        try:
            self.root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        self.root.withdraw()
        self.steam, self.told = FakeSteam(self), []
        for p in (mock.patch.object(ss.TagNames, "refresh", lambda *a, **k: None),
                  mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None),
                  mock.patch("steam_idle.bundles_tab.messagebox.showwarning", lambda _t, text, **_k: self.told.append(text)),
                  mock.patch("steam_idle.bundles_tab.messagebox.askyesno", lambda _t, text, **_k: self.told.append(text) or False)):
            p.start()
        self.addCleanup(self._forget)
        self.app = app_mod.App(self.root)
        self.app._catalog, self.app._ss_tags = _catalog(), _tags()

    def _forget(self):
        self.app = None
        self.root.destroy()
        self.root = None
        gc.collect()

    def until(self, cond, seconds=10):
        end = time.monotonic() + seconds
        while not cond():
            self.assertLess(time.monotonic(), end, "took too long")
            self.root.update()
            time.sleep(0.01)

    def show_packs(self):
        self.app.tabs.select(self.app.store_search_tab)
        self.app._store_view.set("packs")
        self.app._store_view_changed()
        self.until(lambda: self.app._bd_hits)

    def keys(self):
        return [h.pack.key for h in self.app._bd_shown]

    def test_packs(self):
        self.show_packs()
        self.assertEqual(self.keys(), FIX["searches"][0]["keys"])
        self.assertIn("5", self.app._bd_status.get())
        self.app._bd_use(b.preset_query("under1"))
        self.until(lambda: self.keys() == ["sub:66335"])
        self.assertEqual(self.app._bd_vars["max_price"].get(), "1")
        self.app._bd_use(b.Query())
        self.app._bd_sort("games")
        self.until(lambda: self.keys()[0] == "bundle:232")
        self.assertEqual(self.app.settings.bundles_query["sort"], "games")
        self.app._bd_find_game(10)
        self.until(lambda: self.keys() == ["sub:66335", "bundle:304"])
        self.app._bd_do("store", self.app._bd_shown[0].pack)
        self.assertEqual(self.steam.opened, ["https://store.steampowered.com/sub/66335/"])

    def test_marked_games_and_packs_go_into_the_cart_together(self):
        app = self.app
        app.tabs.select(app.store_search_tab)
        self.until(lambda: app._ss_hits)
        app._cart_mark_all()
        games = len(app._cart_marks)
        self.assertGreater(games, 0)
        self.show_packs()
        self.assertEqual(app._bd_format(0, app._bd_shown[0])[0][0], view.OFF)
        app._cart_toggle([cart.of_pack(app._bd_shown[0].pack)])
        self.assertEqual(app._bd_format(0, app._bd_shown[0])[0][0], view.ON)
        app._cart_add()
        self.assertEqual((len(self.told), self.steam.cart.addresses), (1, []))      # not signed in
        app.vars["free_steam_login_secure"].set(login())
        self.steam.cart.inside = ["sub:66335"]
        app._cart_add()
        self.until(lambda: hasattr(app, "_cart_window"))
        self.assertEqual(self.steam.cart.posts, [])                                 # first the list, then a yes
        app._cart_window[1]()
        self.until(lambda: not app._cart_busy)
        self.assertEqual(len(self.steam.cart.inside), games + 1)
        self.assertEqual((len(app._cart_marks), self.steam.opened), (0, [cart.CART_URL]))

    def test_asks_again_for_a_lot_of_money(self):
        self.show_packs()
        self.app.vars["free_steam_login_secure"].set(login())
        self.app.settings.cart_confirm, self.app.settings.cart_warn_total = False, 1.0
        self.app._cart_mark_all()
        self.app._cart_add()
        self.until(lambda: self.told)
        self.assertEqual((self.steam.cart.posts, len(self.app._cart_marks)), ([], 5))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtWindow(unittest.TestCase):
    def setUp(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.qt_ui import cart_bar, window as qw
        from tests.test_qt_store import make_catalog
        self.app = QApplication.instance() or QApplication([])
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        fill_cache(tmp.name)
        self.steam, self.dialogs, self.told = FakeSteam(self), [], []

        def answer(dialog):
            self.dialogs.append(dialog.box.toPlainText())
            return not dialog.yesButton.isHidden()
        for p in (mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name)), mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(cart_bar.CartDialog, "exec", answer),
                  mock.patch.object(cart_bar, "tell", lambda _w, text, **_k: self.told.append(text))):
            p.start()
        self.s = Settings(language="en", catalog_cache=True, cart_pause_ms=250)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.page, live = self.win.store, self.win.live
        live.engine.catalog = make_catalog()
        live.engine.games = [SimpleNamespace(appid=20)]
        mock.patch.object(live, "post", lambda _f: None).start()
        mock.patch.object(live, "study", lambda work, _o, done: done(work())).start()
        self.win.resize(1300, 820)
        self.win.show()
        self.win.switchTo(self.page)
        self.addCleanup(self._close)

    def _close(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.app.processEvents()

    def until(self, cond, seconds=10):
        end = time.monotonic() + seconds
        while not cond():
            self.assertLess(time.monotonic(), end, "took too long")
            self.app.processEvents()
            time.sleep(0.005)

    def keys(self):
        return [h.pack.key for h in self.page.packs.list.model.rows()]

    def test_packs(self):
        page, packs = self.page, self.page.packs
        page.show_view("packs")
        self.until(lambda: self.keys() == FIX["searches"][0]["keys"])
        self.assertTrue(packs.panel.isVisible() and page.on_packs and not page.export_btn.isVisible())
        packs.panel.change("max_price", 1.0)
        self.until(lambda: self.keys() == ["sub:66335"])
        self.assertEqual(self.s.bundles_query["max_price"], 1.0)
        packs.use(b.Query())
        packs._header_clicked(packs.keys.index("games"))
        self.until(lambda: self.keys()[:1] == ["bundle:232"])
        packs._header_clicked(0)                # the column of the check marks sorts nothing
        self.assertEqual(packs.panel.query.sort, "games")
        page.find_packs(10)
        self.until(lambda: self.keys() == ["sub:66335", "bundle:304"])
        self.assertEqual(len([a for a in packs.row_menu(packs.hits[0]).actions() if a.text()]), 5)
        packs.panel.change("cart_max_items", 7)
        self.assertIn("7", page.cart.all_btn.text())

    def test_marks_and_cart(self):
        page = self.page
        bar, table = page.cart, page.list
        self.until(lambda: table.model.rows())
        first = table.model.index(0, 0)
        table.table.clicked.emit(first)
        self.assertEqual((len(bar.marks), first.data()), (1, view.ON))
        table.table.clicked.emit(table.model.index(0, 2))       # any other column only selects
        self.assertEqual(len(bar.marks), 1)
        bar.clear()
        bar.mark_shown()
        self.assertNotIn("app:20", bar.marks)                   # owned already
        bar.clear()
        table._mark(first)
        page.show_view("packs")
        self.until(self.keys)
        page.packs.list._mark(page.packs.list.model.index(0, 0))
        bar.add()
        self.assertEqual(self.steam.cart.addresses, [])         # not signed in
        self.s.free_steam_login_secure, self.s.free_sessionid = login(), "s" * 24
        bar.add()
        self.until(lambda: self.told)
        self.assertEqual(len(self.dialogs), 1)
        self.assertEqual(len(self.steam.cart.inside), 2)
        self.assertEqual((len(bar.marks), self.steam.opened), (0, [cart.CART_URL]))


if __name__ == "__main__":
    unittest.main()
