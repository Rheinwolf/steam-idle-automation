"""Store search page of the Qt window: searching, filters, sorting, saved searches, export."""
import csv
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import catalog, store_search as ss
from steam_idle.config import Settings
from steam_idle.engine_catalog import CatalogStatus
from steam_idle.i18n import TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


def make_catalog():
    cat = catalog.SteamCatalog(None)
    base = dict(details_at=1.0, dv=catalog.DETAILS_VERSION, coming_soon=False)
    cat.apps = {
        10: catalog.CatalogApp(name="Alpha Quest", kind=0, price=999, orig=1999, discount=50, achievements=20,
                               rv_pct=90, rv_count=5000, released=1500000000, platforms=1, deck=3, tags=(19, 492),
                               cats=(2,), dev="Studio A", cards=True, **base),
        20: catalog.CatalogApp(name="Beta Racer", kind=0, price=99, achievements=5000, rv_pct=60, rv_count=80,
                               platforms=7, tags=(492,), dev="Studio B", **base),
        30: catalog.CatalogApp(name="Gamma Demo", kind=1, free=True, tags=(1667,), **base),
        40: catalog.CatalogApp(name="Delta Soon", kind=0, details_at=1.0, dv=catalog.DETAILS_VERSION, coming_soon=True),
        50: catalog.CatalogApp(name="Old Entry", kind=catalog.KIND_NO_STORE, details_at=1.0),
        60: catalog.CatalogApp(name="Not yet asked", kind=0, details_at=1.0, dv=0, coming_soon=False),
    }
    return cat


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class StorePageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import store_page, window as qw
        self.sp = store_page
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None)):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", catalog_cache=True)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 820)
        self.live, self.page = self.win.live, self.win.store
        self.live.engine.catalog = make_catalog()
        self.live.engine.tags.tags = {19: "Action", 492: "Indie", 1667: "Horror"}
        self.live.engine.games = [SimpleNamespace(appid=20)]
        self.posted = []
        mock.patch.object(self.live, "post", self.posted.append).start()
        self.studies = 0
        mock.patch.object(self.live, "study", self.study).start()
        self.win.show()
        self.win.switchTo(self.page)
        self.spin()

    def study(self, work, _owner, done):
        self.studies += 1
        done(work())

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def spin_until(self, ready, seconds=15.0):
        """For answers of a thread: a busy computer needs longer than any fixed pause."""
        end = time.monotonic() + seconds
        while not ready() and time.monotonic() < end:
            self.app.processEvents()

    def ids(self):
        return [h.appid for h in self.page.list.model.rows()]

    def test_first_look_searches_once(self):
        self.assertEqual(self.studies, 1)
        self.assertEqual(sorted(self.ids()), [10, 20, 30, 40, 50, 60])
        self.assertTrue(self.page.state.text().startswith("6 "))
        self.assertIn("1", self.page.info.text())        # one app still waits for its search fields
        self.win.switchTo(self.win.log)
        self.win.switchTo(self.page)
        self.assertEqual(self.studies, 1)

    def test_every_cell_has_a_text(self):
        for lang in TEXTS:
            self.page.cells.t = Translator(lang)
            for key in ss.COLUMNS:
                for hit in self.page.hits:
                    self.assertIsInstance(self.page.cells.text(key)(hit), str)
        self.page.cells.t = self.win.t
        colors = {h.appid: self.page.cells.color(h) for h in self.page.hits}
        self.assertEqual((colors[20], colors[40], colors[50], colors[10]),
                         (self.sp.GREEN, self.sp.AMBER, self.sp.GREY, ""))
        self.s.store_search_mark_owned = False
        self.assertEqual(self.page.cells.color(next(h for h in self.page.hits if h.owned)), "")

    def test_playthrough_times_and_protondb(self):
        from steam_idle import config as cfg, game_facts as gf, protondb as pdb
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        for name in ("CACHE_DIR", "DATA_DIR"):
            mock.patch.object(cfg, name, Path(tmp.name)).start()
        asked = []

        def fetch(beat, proton, cache_dir, *_a, on_progress, **_kw):
            asked.append((list(beat), list(proton)))
            pdb.save_cache(cache_dir / pdb.CACHE_FILE_NAME, {a: pdb.Rating("gold", 5, time.time()) for a in proton})
            on_progress(1, len(proton))
            return gf.load(cache_dir, cache_dir, self.s), {}

        mock.patch.object(gf, "fetch", fetch).start()
        self.page.line.setText("proton:gold deck:verified")
        self.page.run()
        self.assertEqual(self.ids(), [])
        self.assertIn(self.win.t("ss_facts_open", n="1"), self.page.state.text())
        self.page.load_facts()
        self.assertEqual(self.page.facts_btn.text(), self.win.t("xt_stop"))
        self.spin_until(lambda: self.ids() and self.page.facts_btn.text() != self.win.t("xt_stop"))
        self.assertEqual((asked, self.ids()), ([([], [10])], [10]))     # only the one that fits otherwise
        self.assertEqual(self.page.cells.proton(self.page.hits[0]), "Gold")
        self.assertEqual(self.page.facts_btn.text(), self.win.t("ss_facts_btn"))
        self.page.load_facts()
        self.assertEqual(len(asked), 1)                                 # nothing left to ask for
        self.page.reset()
        self.page.panel.change("proton", "platinum")
        self.assertEqual(self.ids(), [])

    def test_typing_waits_and_reads_the_search_line(self):
        self.s.store_search_delay_ms = 30
        self.page.line.setText("ach>=1000 owned:yes blub:7")
        self.assertEqual(self.studies, 1)
        self.spin(0.15)
        self.assertEqual((self.studies, self.ids()), (2, [20]))
        self.assertIn("blub:7", self.page.state.text())
        self.assertEqual(self.s.store_search_query["text"], "ach>=1000 owned:yes blub:7")
        self.s.store_search_live = False
        self.page.line.setText("quest")
        self.spin(0.1)
        self.assertEqual(self.studies, 2)
        self.page.search_btn.click()
        self.assertEqual(self.ids(), [10])
        self.page.reset()
        self.assertEqual((self.page.line.text(), len(self.ids())), ("", 6))

    def test_filter_panel(self):
        p = self.page.panel
        for key, value, want in (("kinds", ["demo"], [30]), ("owned", "only", [20]), ("deck", "verified", [10]),
                                 ("tags_all", [19], [10]), ("tags_none", [492], [30, 40, 50, 60]),
                                 ("platforms", ["linux"], [20]), ("cats_all", [2], [10]), ("free", "only", [30])):
            self.page.reset()
            p.change(key, value)
            self.assertEqual(sorted(self.ids()), want, key)
        self.page.reset()
        p.checks["kinds_demo"].box.click()
        self.assertEqual(p.query.kinds, ["demo"])
        self.page.reset()
        self.assertFalse(p.checks["kinds_demo"].box.isChecked())
        self.s.store_search_delay_ms = 0
        for key, text, value, want in (("price_max", "0,99", 0.99, [20]), ("ach_min", "1.000", 1000, [20]),
                                       ("dev", "studio a", "studio a", [10]), ("year_from", "2015", 2015, [10])):
            self.page.reset()
            p.edits[key].setText(text)
            self.spin(0.03)
            self.assertEqual((getattr(p.query, key), self.ids()), (value, want), key)
            p.open_fold("price", False)
            p.open_fold("reviews", False)
        self.assertIn("2015", p.folds["reviews"].hint.text())     # a closed part says what is on

    def test_header_sorts_every_hit(self):
        self.s.store_search_limit = 2
        at = {k: i for i, k in enumerate(self.page.keys)}
        self.page._header_clicked(at["ach"])
        self.assertEqual(self.ids(), [20, 10])
        self.page._header_clicked(at["ach"])
        self.assertEqual(self.ids(), [10, 20])
        self.page._header_clicked(at["price"])
        self.assertEqual(self.ids(), [20, 10])
        self.page._header_clicked(at["owned"])
        self.assertEqual(self.ids()[0], 20)
        before = self.studies
        self.page._header_clicked(at["tags"])
        self.assertEqual((self.studies, self.page.panel.query.sort), (before, "price"))
        self.page.panel.change("store_search_limit", 0)
        self.assertEqual(len(self.ids()), 6)

    def test_saved_searches(self):
        page = self.page
        self.assertEqual(page.presets.count(), len(ss.PRESETS))
        page.use_preset(list(ss.PRESETS).index("owned_most_ach"))
        self.assertEqual((page.line.text(), self.ids()), ("owned:yes ach>=1", [20]))
        page.panel.change("kinds", ["game"])
        page.save_preset("Mine")
        self.assertEqual([p["name"] for p in self.s.store_search_presets], ["Mine"])
        self.assertFalse(page.delete_btn.isHidden())
        page.reset()
        self.assertTrue(page.delete_btn.isHidden())
        page.presets.setCurrentIndex(len(ss.PRESETS))
        page.use_preset(len(ss.PRESETS))
        self.assertEqual((page.line.text(), page.panel.query.kinds), ("owned:yes ach>=1", ["game"]))
        page.delete_preset()
        self.assertEqual((self.s.store_search_presets, page.presets.count()), ([], len(ss.PRESETS)))

    def test_columns_and_options(self):
        page = self.page
        at = {k: i for i, k in enumerate(page.keys)}
        self.assertTrue(page.table.isColumnHidden(at["dev"]))
        page.list.search.boxes[at["price"]].setText("0")
        page.panel.change("store_search_columns", ["appid", "name", "dev"])
        self.assertEqual([k for k in page.keys if not page.table.isColumnHidden(at[k])], ["mark", "appid", "name", "dev"])
        self.assertEqual(page.list.search.boxes[at["price"]].text(), "")
        page.panel.cheap.setText("99999")
        page.panel.cheap.editingFinished.emit()
        self.assertEqual((self.s.store_search_cheap_max, page.panel.cheap.text()), (1000.0, "1000"))

    def test_catalog_off_and_news(self):
        page = self.page
        self.s.catalog_cache = False
        page._show_info()
        page.run()
        self.assertEqual(self.studies, 1)
        self.assertFalse(page.catalog_btn.isHidden())
        page.enable_catalog()
        self.assertTrue(self.s.catalog_cache and page.catalog_btn.isHidden())
        self.assertEqual(self.studies, 2)
        page.on_catalog(CatalogStatus(ready=True, running=True, line="busy"))
        self.assertIn("busy", page.info.text())
        page.on_catalog(CatalogStatus(ready=True))        # finished: look again
        self.assertEqual(self.studies, 4)
        self.live.engine.games = [SimpleNamespace(appid=10)]
        self.live.library.emit(None)
        self.assertEqual([h.appid for h in page.hits if h.owned], [10])

    def test_answers_of_older_searches_are_dropped(self):
        jobs = []
        with mock.patch.object(self.live, "study", lambda work, _o, done: jobs.append((work, done))):
            self.page.panel.change("kinds", ["demo"])
            self.page.panel.change("kinds", ["dlc"])
        for work, done in reversed(jobs):
            done(work())
        self.assertEqual(self.ids(), [])
        self.page._answer(self.page._gen, ValueError("boom"), False)
        self.assertIn("boom", self.page.state.text())

    def test_open_copy_export(self):
        hit = next(h for h in self.page.hits if h.appid == 20)
        with mock.patch.object(self.sp.webbrowser, "open") as opened:
            self.page.activate(hit)
            self.s.store_search_double = "steamdb"
            self.page.activate(hit)
        self.assertEqual([c.args[0] for c in opened.call_args_list],
                         ["https://store.steampowered.com/app/20/", "https://steamdb.info/app/20/"])
        self.assertEqual(len([a for a in self.page.row_menu(hit).actions() if a.text()]), 10)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "hits.csv"
            self.page.write_csv(path)
            for _ in range(60):
                self.spin(0.05)
                if path.exists() and path.stat().st_size > 600:
                    break
            with open(path, encoding="utf-8-sig") as fh:
                self.assertEqual(len(list(csv.reader(fh, delimiter=";"))), 7)


if __name__ == "__main__":
    unittest.main()
