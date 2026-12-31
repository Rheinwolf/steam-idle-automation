"""The remaining windows in Qt: achievements and stats, own price, disk space, next games, collections, "Connect Claude"."""
import importlib.util
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import (achievement_view as av, beat_times, cache_store, catalog as cat, collection_rules as cr, collections_tidy as ct,
                        config as cfg, price_target, protondb, stats_editor as se, storage)
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from test_collections_tidy import ACC, STEAMID64_BASE, make_steam

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
GAMES = [Game(10, "Alpha", playtime_minutes=700, achievements_total=4, achievements_unlocked=4),
         Game(11, "Beta Demo"), Game(12, "Gamma Demo"), Game(13, "Delta", achievements_total=9)]


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtToolsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import achievements_dialog, collections_dialog, part_ai, storage_dialog, window as qw
        self.ad, self.cd, self.pa, self.sd = achievements_dialog, collections_dialog, part_ai, storage_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)      # Windows deletes no open file
        self.asked, self.answer, self.said, self.typed = [], True, [], None

        def ask(_win, text, _title=""):
            self.asked.append(text)
            return self.answer

        def at_once(_owner, work, done):
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001
                value = exc
            done(value)

        patches = [mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                   mock.patch.object(qw, "save_settings", lambda _s: None),
                   mock.patch.object(achievements_dialog, "ask_text", lambda *_a: self.typed)]
        for module in (achievements_dialog, collections_dialog, part_ai, storage_dialog):
            patches += [mock.patch.object(module, "in_background", at_once), mock.patch.object(module, "ask", ask),
                        mock.patch.object(module, "tell", lambda _w, text, **_k: self.said.append(text))]
        for p in patches:
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", steam_id=str(STEAMID64_BASE + ACC), collections_rules=[])
        self.t = Translator("en")
        self.win = qw.MainWindow(self.s, self.t)
        self.win.resize(1280, 860)
        self.engine = self.win.live.engine
        self.engine.games = list(GAMES)
        self.log = []
        self.engine.log = self.log.append
        self.win.show()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def until(self, reached, seconds=5):
        end = time.monotonic() + seconds
        while not reached() and time.monotonic() < end:
            self.spin()
        self.assertTrue(reached())

    def open(self, dialog):
        self.addCleanup(lambda: dialog.closed or dialog.done(0))
        dialog.show()
        self.spin()
        return dialog

    # -- achievements and stats ------------------------------------------------------------------
    def achievements(self, **options):
        for key, value in options.items():
            setattr(self.s, key, value)
        self.steam_rows = [av.AchievementRow("a1", "First", "Do it", percent=50.0),
                           av.AchievementRow("a2", "Second", achieved=True, unlocktime=1700000000),
                           av.AchievementRow("a3", "Server", protected=True)]
        self.stat_rows = [se.StatRow("kills", "Kills", se.KIND_INT, 5.0, max=100.0),
                          se.StatRow("km", "Distance", se.KIND_FLOAT, 1.5),
                          se.StatRow("rate", "Rate", se.KIND_AVGRATE, 2.0)]
        self.calls = []

        def ach_worker(appid, **k):
            self.calls.append(("ach", k))
            names = [*k.get("unlock", ()), *k.get("lock", ())]
            for row in self.steam_rows:
                if row.name in names:
                    row.achieved = bool(k.get("unlock"))
            return av.WorkerResult(list(self.steam_rows) if k.get("list_all") else [],
                                   [(n, "unlocked" if k.get("unlock") else "locked") for n in names], True)

        def stat_worker(appid, **k):
            self.calls.append(("stat", k))
            plan = k.get("plan") or ()
            for p in plan:
                next(r for r in self.stat_rows if r.name == p.name).value = p.new
            return SimpleNamespace(rows=list(self.stat_rows) if k.get("list_all") else [],
                                   changes=[(p.name, "set") for p in plan], error="", reset="ok")

        for module, fn in ((av, ach_worker), (se, stat_worker)):
            p = mock.patch.object(module, "run_worker", fn)
            p.start()
            self.addCleanup(p.stop)
        p = mock.patch.object(av, "fetch_global_percentages", lambda _a: {"a2": 7.5})
        p.start()
        self.addCleanup(p.stop)
        return self.open(self.ad.AchievementsDialog(self.win, 10, "Alpha", "dll"))

    def test_achievements(self):
        d = self.achievements()
        page = d.achievements
        self.assertEqual([r.name for r in page.rows], ["a1", "a2", "a3"])
        self.assertEqual(page.rows[1].percent, 7.5)
        page.search.setText("sec")
        self.assertEqual([r.name for r in page.list.model.rows()], ["a2"])
        page.search.setText("")
        page.list.table.selectAll()
        self.assertEqual(len(page.list.selected()), 3)
        page.invert()
        self.assertEqual(page.list.selected(), [])
        page.change(True)
        self.assertEqual(self.said, [self.t("achv_nothing_selected")])
        page.list.table.selectAll()
        self.answer = False
        page.change(True)
        self.assertEqual(len(self.calls), 1)                         # "no" sends nothing
        self.answer = True
        page.change(True)
        sent = [k for kind, k in self.calls if k.get("unlock")]
        self.assertEqual([list(k["unlock"]) for k in sent], [["a1"]])   # unlocked and protected ones stay out
        self.assertIn(self.t("achv_changed", ok=1, n=1, name="Alpha"), self.log)
        self.assertTrue(page.rows[0].achieved)

    def test_stats(self):
        d = self.achievements()
        self.assertFalse(any(kind == "stat" for kind, _k in self.calls))    # only read when somebody looks
        d.open_tab(1)
        page = d.stats
        rows = {r.name: r for r in page.rows}
        self.assertEqual(len(rows), 3)
        page.edit(rows["rate"])
        self.assertIn("Rate", self.said[-1])
        self.typed = "abc"
        page.edit(rows["kills"])
        self.assertEqual(page.pending, {})
        self.typed = "42"
        page.edit(rows["kills"])
        self.assertEqual(page.pending, {"kills": 42.0})
        self.typed = "5"
        page.edit(rows["kills"])
        self.assertEqual(page.pending, {})                                  # back to what Steam has
        self.typed = "10"
        page.list.table.selectAll()
        page.add_amount()
        self.assertEqual(page.pending, {"kills": 15.0, "km": 11.5})
        page.save()
        self.assertEqual({r.name: r.value for r in page.rows}, {"kills": 15.0, "km": 11.5, "rate": 2.0})
        self.assertEqual(page.pending, {})
        backups = se.list_backups(cfg.DATA_DIR, 10)
        self.assertEqual(len(backups), 1)
        dialog = self.open(self.ad.BackupsDialog(page, backups))
        dialog.take()
        self.assertEqual(page.pending, {"kills": 5.0, "km": 1.5})
        self.assertEqual(page.filter, "changed")
        page.discard()
        page.save()
        self.assertEqual(self.said[-1], self.t("stats_nothing"))

    def test_stats_off_and_reset(self):
        self.assertIsNone(self.achievements(stats_editor_enabled=False).stats)
        d = self.achievements(stats_editor_enabled=True, stats_reset_enabled=True)
        d.open_tab(1)
        d.stats.reset_all()
        self.assertTrue(any(k.get("reset") for _kind, k in self.calls))
        self.assertIn(self.t("stats_reset_done", name="Alpha"), self.log)

    def test_steam_says_no(self):
        with mock.patch.object(av, "run_worker", side_effect=OSError("no Steam")):
            d = self.open(self.ad.AchievementsDialog(self.win, 10, "Alpha", "dll"))
        self.assertIn("no Steam", d.achievements.head.text())
        self.assertTrue(all(b.isEnabled() for b in d.achievements.locked))

    def test_own_price(self):
        file = cfg.DATA_DIR / price_target.OWN_FILE_NAME
        with mock.patch.object(self.win.live, "refresh_targets") as refresh:
            self.typed = "4,99"
            self.ad.ask_own_price(self.win, 10, "Alpha")
            self.assertEqual(price_target.load_own(file), {10: 4.99})
            self.typed = None
            self.ad.ask_own_price(self.win, 10, "Alpha")                    # closed: nothing changes
            self.assertEqual(price_target.load_own(file), {10: 4.99})
            self.typed = ""
            self.ad.ask_own_price(self.win, 10, "Alpha")
            self.assertEqual(price_target.load_own(file), {})
            self.assertEqual(refresh.call_count, 2)

    def test_own_playthrough_time_and_column(self):
        from steam_idle.qt_ui import overview_page as op
        from steam_idle.qt_ui.models import COL_BEAT
        page, row, file = self.win.overview, SimpleNamespace(appid=10, name="Alpha"), cfg.DATA_DIR / beat_times.OWN_FILE_NAME
        self.addCleanup(beat_times.set_shown, {})
        self.assertTrue(page.table.isColumnHidden(COL_BEAT))
        with mock.patch.object(self.win.live, "refresh_targets") as refresh, \
                mock.patch.object(op, "ask_text", lambda *_a: self.typed), \
                mock.patch.object(op, "tell", lambda _w, text, **_k: self.said.append(text)):
            for typed, want in (("12h 30m", {10: 12.5}), (None, {10: 12.5}), ("soon", {10: 12.5}), (" ", {})):
                self.typed = typed
                page.ask_own_time(row)
                self.assertEqual(beat_times.load_own(file), want, typed)
            self.assertEqual(refresh.call_count, 2)
        self.assertIn(self.t("beat_own_bad"), self.said)
        beat_times.set_shown({10: 12.5})
        page._show_extra_columns()
        self.assertFalse(page.table.isColumnHidden(COL_BEAT))
        self.s.beat_column = False
        page._show_extra_columns()
        self.assertTrue(page.table.isColumnHidden(COL_BEAT))

    # -- disk space and next games ---------------------------------------------------------------
    def test_storage(self):
        lib = self.root / "lib"
        gone = lib / "steamapps" / "shadercache" / "999"
        gone.mkdir(parents=True)
        report = storage.StorageReport(
            [storage.LibraryFolder(lib, 100, 50, [storage.InstalledApp(10, "Alpha", lib, "alpha", 2048)])],
            [storage.Leftover("shadercache", 999, gone, 1024, lib)])
        trashed = []
        with mock.patch.object(storage, "scan", lambda _s: report), \
                mock.patch.object(storage, "is_safe_leftover", lambda *_a: True), \
                mock.patch.object(storage, "move_to_trash", lambda p: trashed.append(p) or (True, "")):
            d = self.open(self.sd.StorageDialog(self.win, self.root))
            self.assertEqual((d.apps.model.rowCount(), d.left.model.rowCount()), (1, 1))
            d.open_tab(1)
            d.trash()
            self.assertEqual(d.status.text(), self.t("storage_pick_first"))
            d.left.table.selectAll()
            self.answer = False
            d.trash()
            self.assertEqual(trashed, [])
            self.answer = True
            d.trash()
            self.assertEqual(trashed, [gone])

    def test_preview_list(self):
        opened = []
        with mock.patch.object(self.sd, "show", opened.append):
            self.win.overview.show_btn.click()
        d = self.open(opened[0])
        self.assertGreater(d.table.model.rowCount(), 0)
        self.engine.games = None
        self.sd.open_preview(self.win)
        self.assertEqual(self.said, [self.t("stats_empty")])

    # -- collections -----------------------------------------------------------------------------
    def collections(self):
        self.online = False
        steam = make_steam(self.root)
        self.folder = ct.cloud_dir(steam, ACC)

        def fetch(chunk, _opener):
            if not self.online:
                raise cat.CatalogError("offline")
            return {a: {"success": 1, "type": 1 if a in (11, 12) else 0, "tagids": [19]} for a in chunk}

        def refresh(tags, lang, *_a, **_k):
            tags.tags, tags.language, tags.fetched_at = {19: "Action"}, lang, time.time()

        for p in (mock.patch("steam_idle.collections_job.find_steam_folder", lambda *_a: steam),
                  mock.patch("steam_idle.collections_job.installed_appids", lambda _s: {10}),
                  mock.patch.object(self.cd, "steam_is_running", lambda: self.running),
                  mock.patch.object(cat, "fetch_store_items", fetch),
                  mock.patch.object(protondb, "fetch", lambda *_a, **_k: protondb.Rating("gold", 3, time.time())),
                  mock.patch.object(cr.load_store, "__kwdefaults__",
                                    {**cr.load_store.__kwdefaults__, "sleep": lambda _s: None}),
                  mock.patch("steam_idle.store_search.TagNames.refresh", refresh)):
            p.start()
            self.addCleanup(p.stop)
        self.running = False
        opened = []
        with mock.patch.object(self.cd, "show", opened.append):
            self.cd.open_collections(self.win)
        return self.open(opened[0])

    def test_collections(self):
        d = self.collections()
        before = (self.folder / ct.NS_FILE).read_bytes()
        d.add_template("demos")
        self.assertFalse(d.write_btn.isEnabled())           # offline: half the facts would throw games out
        self.assertFalse(d.retry_btn.isHidden())
        d.write()
        self.assertEqual((self.folder / ct.NS_FILE).read_bytes(), before)
        self.online = True
        d.retry()
        self.assertTrue(d.write_btn.isEnabled())
        self.assertTrue(d.retry_btn.isHidden())
        rows = [(r.col.name, r.what, r.change) for r in d.preview_table.model.rows()]
        name = self.s.collections_auto_rules[0]["name"]
        self.assertIn((f"SIA · {name}", "coll_state_new", "+2"), rows)
        d.preview_table.table.selectRow(0)
        d.preview_table.table.updateSelectedRows()
        d._show_games()
        self.assertEqual([x[0] + x[1] for x in d.games.model.rows()], ["＋ Beta Demo", "＋ Gamma Demo"])
        self.running = True
        d.write()
        self.assertEqual(self.said[-1], self.t("coll_steam_running"))
        self.running = False
        d.write()
        self.assertIn(self.t("cr_confirm_games", a=2, r=0), self.asked[-1])
        self.assertEqual([c.added for c in ct.read_collections(self.folder) if c.own], [[11, 12]])
        backups = ct.list_backups(cfg.DATA_DIR)
        self.assertEqual(len(backups), 1)
        asked = len(self.asked)
        d.write()                                           # nothing changed: no question, no second backup
        self.assertEqual((len(self.asked), len(ct.list_backups(cfg.DATA_DIR))), (asked, 1))
        d.restore_from(backups[0])
        self.assertEqual([c for c in ct.read_collections(self.folder) if c.own], [])
        d.write()
        d.remove_all()
        self.assertEqual([c.name for c in ct.read_collections(self.folder) if not c.own and c.cid != "favorite"], ["My RPGs"])
        self.assertEqual([c for c in ct.read_collections(self.folder) if c.own], [])

    def test_own_rules(self):
        d = self.collections()
        self.online = True
        d.add_template("demos")
        d.copy_rule()
        names = [r["name"] for r in self.s.collections_auto_rules]
        self.assertEqual(len(set(names)), 2)
        d.toggle_rule()
        self.assertEqual([r["on"] for r in self.s.collections_auto_rules], [True, False])
        self.answer = False
        d.delete_rule()
        self.assertEqual(len(self.s.collections_auto_rules), 2)
        self.answer = True
        d.delete_rule()
        self.assertEqual([r["name"] for r in self.s.collections_auto_rules], names[:1])
        for key in cr.TEMPLATES:
            d.add_template(key)
        d.rules["playtime"].box.setChecked(True)
        d.min.setValue(1)
        self.assertEqual((self.s.collections_rules, self.s.collections_min_size), (["playtime"], 1))
        self.assertTrue(any(r.col.name.endswith(self.t("coll_pt_never")) for r in d.preview_table.model.rows()))

    def test_rule_editor(self):
        d = self.collections()
        self.online = True
        editor = self.cd.RuleEditor(self.win, d.job.text, None, d.count)
        self.addCleanup(lambda: editor.closed or editor.done(0))
        editor.show()
        self.spin()
        self.assertFalse(editor.validate())
        self.assertEqual(self.said[-1], self.t("cr_err_name"))
        line = editor.lines[0]
        for i in range(len(cr.FIELDS)):                     # every field can be chosen
            line.field.setCurrentIndex(i)
            self.assertGreater(line.op.count(), 0)
        line.field.setCurrentIndex(line.fields.index("name"))
        line.box.setText("demo")
        editor.recount()
        self.assertEqual(editor.fits.text(), self.t("cr_fits", n=2, c=1))
        editor.add({"f": "name", "op": "has", "v": ""})
        editor.name.setText("My demos")
        self.assertFalse(editor.validate())
        self.assertEqual(self.said[-1], self.t("cr_err_cond", n=2))
        editor.drop(editor.lines[1])
        self.assertTrue(editor.validate())
        self.assertEqual((editor.result_rule["name"], len(editor.result_rule["conds"])), ("My demos", 1))
        again = self.cd.RuleEditor(self.win, d.job.text, editor.result_rule, d.count)
        self.addCleanup(lambda: again.closed or again.done(0))
        self.assertEqual(again.read("My demos")[0], editor.result_rule)     # opening and saving changes nothing

    def test_collections_ask_protondb_beside_the_preview(self):
        from steam_idle import game_facts as gf
        from steam_idle.qt_ui import common
        d = self.collections()
        self.online = True
        gate, asked = threading.Event(), []

        def fetch(_beat, proton, cache_dir, *_a, on_progress, **_kw):
            asked.append(list(proton))
            on_progress(1, len(proton))
            gate.wait(5)
            protondb.save_cache(cache_dir / protondb.CACHE_FILE_NAME, {a: protondb.Rating("gold", 5, time.time()) for a in proton})
            return gf.load(cache_dir, cache_dir, self.s), {}

        # the test's in_background runs at once; this one has to run beside the window
        with mock.patch.object(gf, "fetch", fetch), mock.patch.object(self.cd, "in_background", common.in_background):
            d.add_rule(cr.normalize_rule({"name": "Gold", "conds": [{"f": "proton", "op": "is", "v": ["gold"]},
                                                                    {"f": "kind", "op": "is", "v": ["demo"]}]}))
            self.until(lambda: asked and "1 / 2" in d.status.text())
            self.assertFalse(d.write_btn.isEnabled())
            self.assertTrue(d.retry_btn.isHidden())
            gate.set()
            self.until(lambda: d.write_btn.isEnabled())
        self.assertEqual(asked, [[11, 12]])                 # the demos, nobody else
        self.assertEqual([r.after.added for r in d.preview_table.model.rows() if r.after], [[11, 12]])

    def test_no_collections(self):
        with mock.patch("steam_idle.collections_job.find_steam_folder", lambda *_a: None):
            self.cd.open_collections(self.win)
        self.engine.games = []
        self.cd.open_collections(self.win)
        self.assertEqual(self.said, [self.t("coll_no_steam"), self.t("coll_need_games")])

    # -- overview --------------------------------------------------------------------------------
    def test_repaired_file_is_reported(self):
        with mock.patch("steam_idle.safe_store.last_status",
                        lambda p: "recovered" if p == cfg.DONE_FILE else "ok"):
            self.engine._report_repairs()
        self.assertEqual(self.log, [self.t("store_recovered", file=cfg.DONE_FILE.name)])

    def test_other_device_and_waiting(self):
        import dataclasses
        page, snap = self.win.overview, self.engine.snapshot("playtime")
        self.assertIn(self.t("eta_tip_title_pt"), snap.eta.why)
        busy = dataclasses.replace(snap.playtime, on=True)
        page.on_snapshot(dataclasses.replace(snap, playtime=busy, other_play="Portal 2 on Steam Deck"))
        self.assertEqual(page.state_label.text(), self.t("od_paused_status", games="Portal 2 on Steam Deck"))
        waiting = SimpleNamespace(waiting_for_games=True)
        self.s.auto_refresh_minutes = 0
        self.assertEqual(self.engine._eta_text("playtime", waiting).sub, self.t("standby_manual_hint"))

    def test_the_phone_gets_both_times(self):
        """v3.7.2: the window and the phones show the same two times."""
        from steam_idle.eta import FreeInflow
        self.assertEqual(self.engine.remote_status()["playtime"]["eta_all"], "")
        with mock.patch.object(self.engine, "_inflow", lambda: FreeInflow(count=400.0, rate_per_hour=20.0)):
            phone, window = self.engine.remote_status()["playtime"], self.engine._eta_text("playtime", None)
        self.assertEqual(phone["eta"], window.value)
        self.assertIn(phone["eta_all"].lstrip("~"), window.sub)
        self.assertEqual(phone["coming"], 400)
        self.assertLess(phone["progress_all"], max(phone["progress"], 0.001))

    # -- Claude ----------------------------------------------------------------------------------
    def test_connect_claude(self):
        s, opened = self.s, []
        file = self.root / "steam-idle.mcpb"
        with mock.patch.object(self.pa.ai_server, "self_test", lambda *_a: (True, "21")), \
                mock.patch.object(self.pa.mcp_setup, "export_extension", lambda: file), \
                mock.patch.object(self.pa.mcp_setup, "remove_direct_entry", lambda: True), \
                mock.patch.object(self.pa, "open_path", opened.append):
            d = self.open(self.pa.ConnectDialog(self.win))
            self.assertIn("21", d.lamps[0][1].text())
            d.hand_over()
            self.assertEqual(opened, [file])
            self.assertTrue(s.ai_plugin_link)
            self.assertEqual(d.lamps[1][1].text(), self.t("ai_wiz_opened"))
            self.engine._ai = SimpleNamespace(bridge_seen=time.time(), last_bridge="x/1.0", last_client="Claude",
                                              last_seen=time.time(), running=True, stop=lambda: None)
            d.refresh()
            self.assertIn("Claude", d.lamps[2][1].text())
            self.assertIn(self.t("ai_wiz_cleaned"), d.old.text())
            self.engine._ai = None

    def test_ai_rules(self):
        part = self.pa.AiRules(self.win.settings_page)
        part.sync()
        name = next(iter(part.tools))
        part.tools[name].box.setChecked(False)
        self.assertEqual(self.s.ai_blocked_tools, [name])
        part.limits["ai_max_page"].setValue(17)
        self.assertEqual(self.s.ai_max_page, 17)
        with mock.patch.object(self.pa.ai_server, "self_test", side_effect=OSError("closed")):
            part._test()
        self.assertIn("closed", part.result.text())
        part.deleteLater()

    def test_plugin_link_file(self):
        from steam_idle import mcp_setup
        calls = []
        with mock.patch.object(mcp_setup, "write_connection", lambda *a: calls.append(a)), \
                mock.patch.object(mcp_setup, "remove_connection", lambda: calls.append("gone")):
            self.s.ai_enabled, self.s.ai_plugin_link, self.s.ai_key = True, True, "k"
            self.engine._sync_plugin_link()
            self.s.ai_plugin_link = False
            self.engine._sync_plugin_link()
        self.assertEqual(calls, [(self.s.ai_port, "k"), "gone"])


if __name__ == "__main__":
    unittest.main()
