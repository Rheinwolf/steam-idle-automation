"""Settings of the Qt window: the list of options, and the real page with every block built."""
import importlib.util
import copy
import os
import re
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from qt_box import on_a_box
from steam_idle import inventory, schedule
from steam_idle import plans  # noqa: E402
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.qt_ui import schedule_text, settings_fields as sf

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
LANGS = list(TEXTS)
FIELDS = [i for g in sf.GROUPS for _s, i in g.items() if isinstance(i, sf.Field)]


class FieldListTest(unittest.TestCase):
    def test_every_option_exists_with_the_right_type(self):
        self.assertEqual(len({f.key for f in FIELDS}), len(FIELDS), "an option is listed twice")
        s = Settings()
        for f in FIELDS:
            value = getattr(s, f.key)
            self.assertEqual(value, f.default, f.key)
            if f.kind == sf.SWITCH:
                self.assertIsInstance(value, bool, f.key)
            elif f.kind == sf.NUMBER:
                self.assertNotIsInstance(value, bool, f.key)
                self.assertTrue(f.low <= value <= f.high, f"{f.key}: {value}")
                self.assertTrue(f.digits or isinstance(value, int), f"{f.key} would lose its decimals")
            elif f.kind == sf.CHOICE:
                self.assertIn(value, [v for v, _k in f.choices], f.key)

    def test_every_text_exists_in_every_language(self):
        for lang in LANGS:
            t = Translator(lang)
            for g in sf.GROUPS:
                self.assertTrue(sf.short_title(t(g.title)), g.key)
                for section, item in g.items():
                    for key in (section.title, section.hint):
                        self.assertTrue(not key or t(key), key)
                    self.assertEqual(sf.search_words(t, g, item), sf.search_words(t, g, item).lower())
                    if isinstance(item, sf.Field):
                        self.assertTrue(t(item.text) and (not item.hint or t(item.hint)), item.key)
                        self.assertTrue(sf.value_text(t, item, item.default), item.key)

    def test_the_menu_has_every_group_once(self):
        listed = [key for _heading, keys in sf.AREAS for key in keys]
        from steam_idle.qt_ui import plan_fields
        self.assertEqual(sorted([*listed, *plan_fields.PAGES]), sorted([g.key for g in sf.GROUPS] + ["look"]))     # v3.1.7: two are on the Playtime page
        self.assertEqual(sf.AREAS[-1], ("set_area_fonts", ("fonts", "languages")))          # v3.6.6: at the very end, the languages below the fonts
        for heading, _keys in sf.AREAS:
            self.assertTrue(all(Translator(lang)(heading) for lang in LANGS), heading)

    def test_every_cache_option_stands_on_the_cache_page(self):
        """v2.4.3: they were spread over eight places."""
        here = {i.key for _s, i in sf.group("cache").items() if isinstance(i, sf.Field)}
        wanted = {"beat_cache_days", "proton_cache_days", "proton_pause_ms", "ach_rates_days", "family_refresh_hours",
                  "ach_pace_keep_days", "rank_history_days", "ping_keep", "ping_keep_days", "net_keep", "net_keep_days", "net_keep_short", "bundles_auto",
                  "bundles_cache_hours", "bundles_full_days", "bundles_pause_ms", "free_live_catalog",
                  "free_live_keep_days", "free_dlc_days", "free_dlc_pause_ms", "market_price_hours", "market_trade_hours", "qt_row_cache",
                  *(k for k, _kind in inventory.KEEP_OPTIONS + inventory.LOG_OPTIONS)}
        self.assertEqual(wanted - here, set())
        named = {k for k in vars(Settings()) if "_cache" in k or "cache_" in k}
        self.assertEqual(named - here, {"cache_dir", "cache_storage", "cache_refresh"})      # in the blocks of the page

    def test_schedule_in_words(self):
        import datetime as dt
        t = Translator("en")
        s = Settings()
        self.assertEqual(schedule_text.status(t, s), t("schedule_state_off"))
        s.schedule_enabled = True
        self.assertEqual(schedule_text.status(t, s), t("schedule_state_norules"))
        s.schedule_rules = [{"action": "allow", "days": list(range(7)), "start": "22:00", "end": "08:00",
                             "modes": ["playtime"], "enabled": True}]
        text = schedule_text.status(t, s, dt.datetime(2026, 12, 21, 23, 0))
        self.assertIn("08:00", text.splitlines()[0])
        self.assertEqual(len(text.splitlines()), len(schedule.MODES))


def look_zoom():
    from steam_idle.qt_ui import designs
    return list(designs.UI_ZOOM)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class SettingsPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import window as qw
        self.saved = []
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda s: self.saved.append(s))):
            p.start()
            self.addCleanup(p.stop)
        self.s = Settings(language="en")
        plans.adopt(self.s)                 # as at every start of the program
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.page = self.win.settings_page
        self.before = copy.deepcopy(self.s)
        self.win.show()
        self.win.switchTo(self.page)
        self.app.processEvents()

    def panel(self):
        """v3.1.7: the Playtime options stand on the Playtime page."""
        self.win.open_settings("run")
        self.app.processEvents()
        panel = self.win.overview.panel
        panel.finish()
        return panel

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.pump(0.05)

    def pump(self, seconds=0.0, until=None):
        end = time.monotonic() + seconds
        while True:
            self.app.processEvents()
            if time.monotonic() >= end or (until and until()):
                return
            time.sleep(0.005)

    def test_the_design_page_follows_the_phone(self):
        """v3.1.5: a phone may manage the look of the PC, and the open page shows it."""
        look = self.win.look
        for key, _control, _put in look._shows:
            self.assertTrue(hasattr(self.s, key), key)
        self.s.qt_ui_zoom, self.s.qt_list_zoom = 125, 110
        look.sync()
        self.assertEqual((look.ui_zoom.currentIndex(), look.list_zoom.value()), (look_zoom().index(125), 110))
        self.assertEqual((self.s.qt_ui_zoom, self.s.qt_list_zoom), (125, 110))

    def engine_jobs(self) -> bool:
        """The engine's thread does not run here: do what the window asked for."""
        jobs = self.win.live.engine.events
        while not jobs.empty():
            jobs.get()()
        return False

    def test_settings_stand_together_in_the_middle(self):
        """v1.7.9: on a wide screen a name stood far left and its switch far right."""
        from PySide6.QtCore import QPoint, QPointF, Qt
        from PySide6.QtGui import QWheelEvent
        page = self.page
        on_a_box(self.win, page, 2350, 650)
        self.pump(0.1)
        self.assertEqual(page.block.width(), page.WIDTH)
        left, right = page.block.x(), page.width() - page.block.geometry().right()
        self.assertGreater(min(left, right), 300)
        self.assertLess(abs(left - right), 20)
        page.open("achievements")
        shown = page.stack.currentWidget()
        self.pump(3, lambda: shown.unmade is None)
        self.pump(0.1)
        self.assertEqual(shown.verticalScrollBar().value(), 0)
        page.wheelEvent(QWheelEvent(QPointF(50, 400), QPointF(50, 400), QPoint(), QPoint(0, -120),
                                    Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
                                    Qt.ScrollPhase.NoScrollPhase, False))
        self.pump(2, lambda: shown.verticalScrollBar().value() > 0)
        self.assertGreater(shown.verticalScrollBar().value(), 0)

    def test_headings_of_the_menu_are_not_pages(self):
        menu, page = self.page.menu, self.page
        headings = [i for i in range(menu.count()) if i not in page._places]
        self.assertEqual(len(headings), len(sf.AREAS))
        self.assertEqual(page._places[menu.currentRow()], "account")
        for i in headings:
            self.assertFalse(menu.item(i).flags() & menu.item(i).flags().ItemIsSelectable)

    def test_every_group_shows_every_option(self):
        from steam_idle.qt_ui import settings_parts
        seen, parts = set(), set()
        for key in self.page.keys:
            self.page.open(key)
            self.app.processEvents()
            if key != "look":
                group = self.page.pages[key]
                seen |= set(group.rows())
                parts |= set(group.parts())
                group.set_open(True)
                self.app.processEvents()
                self.assertLessEqual(group.widget().minimumSizeHint().width(), 640, f"{key} is too wide")
        page = self.panel().page
        seen |= set(page.rows())
        parts |= set(page.parts())
        self.assertEqual(seen, {f.key for f in FIELDS})
        self.assertEqual(parts, set(settings_parts.PARTS))
        self.assertEqual(self.win._changed, set(), "only looking must not change anything")
        self.assertEqual(self.s, self.before)

    def test_a_change_counts_at_once_and_can_be_taken_back(self):
        page, block = self.panel(), "plan.old.b1."
        rows = page.rows()
        rows["max_parallel"].control.setValue(7)
        self.assertEqual(self.s.max_parallel, 7)
        self.assertFalse(rows["max_parallel"].back.isHidden())
        rows["max_parallel"].back.click()
        self.assertEqual(self.s.max_parallel, Settings().max_parallel)
        self.assertTrue(rows["max_parallel"].back.isHidden())
        self.assertNotIn(block + "price_goal", rows)
        page.change(block + "goal", "price")
        rows = page.rows()                              # price options appear with the price target
        rows[block + "price_goal"].control.setValue(0.25)
        self.assertEqual(self.s, self.before)           # v3.1.6: these wait for "Save"
        self.assertFalse(page.bar.isHidden())
        page.save_btn.click()
        self.assertEqual([(b["goal"], b["price_goal"]) for b in self.s.plans[0]["blocks"]], [("price", 0.25)])
        self.assertTrue(page.bar.isHidden())
        self.pump(2, lambda: self.saved)
        self.assertTrue(self.saved)

    def test_texts_are_checked(self):
        self.page.open("account")
        row = self.page.pages["account"].rows()["steam_id"]
        row.control.setText("12")
        row.control.editingFinished.emit()
        self.assertEqual(self.s.steam_id, "")
        self.assertTrue(row.control.isError())
        row.control.setText(" 76561198000000000 ")
        row.control.editingFinished.emit()
        self.assertEqual(self.s.steam_id, "76561198000000000")
        self.page.open("library")
        row = self.page.pages["library"].rows()["extra_appids"]
        row.control.setText("440, 730")
        row.control.editingFinished.emit()
        self.page.save()
        self.assertEqual(sorted(self.s.extra_appids), [440, 730])

    def test_search(self):
        self.page.search.setText("own appids")
        self.pump(1, lambda: self.page.results is not None)
        self.page.results.rows()["extra_appids"].control.setText("440")
        self.page.results.rows()["extra_appids"].control.editingFinished.emit()
        self.assertEqual((list(self.s.extra_appids), list(self.page.shown().extra_appids)), ([], [440]))
        self.page.save()
        self.assertEqual(list(self.s.extra_appids), [440])
        self.page.search.setText("qwertzuiop")
        self.pump(0.4)
        self.assertEqual(self.page.results.rows(), {})
        self.page.open("library")
        self.assertEqual(self.page.search.text(), "")
        self.assertIs(self.page.stack.currentWidget(), self.page.pages["library"])

    def test_search_leads_to_the_playtime_page(self):
        """v3.1.7: what moved there is still found here."""
        self.page.search.setText("how long")
        self.pump(1, lambda: self.page.results is not None and "Playtime" in self.page.results.heads)
        self.assertFalse([k for k in self.page.results.rows() if k.startswith("plan")])
        self.page.results.heads["Playtime"].click()
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.overview)
        self.assertTrue(self.win.overview.panel.isVisible())

    def test_ai_control_asks_first(self):
        from steam_idle.qt_ui import settings_page as sp
        with mock.patch.object(sp, "ask", return_value=False) as ask:
            self.page.change("ai_control", True)
            self.assertFalse(self.s.ai_control)
            self.assertEqual(ask.call_count, 1)

    def test_what_builds_the_list_waits_for_the_save_button(self):
        """v3.1.6: all changes go to the engine in one go, and the run begins again once."""
        block = "plan.old.b1."
        self.panel().change(block + "goal", "touch")
        page = self.panel()
        page.save()
        rows = page.rows()

        def saved():
            b = self.s.plans[0]["blocks"][0]
            return b["minutes"], b["share"]
        with mock.patch.object(self.win.live, "options_changed") as told, \
                mock.patch.object(self.win.live, "playtime_running", return_value=True):
            for minutes in (4, 3, 2, 1):
                rows[block + "minutes"].control.setValue(minutes)
            rows[block + "share"].control.setValue(70)
            self.pump(0.8)                                              # longer than the timer that saves
            self.assertEqual((saved(), [c for c in told.call_args_list if not c.args[1]]), ((5, 100), []))
            told.reset_mock()
            self.assertIn("2", page.bar_count.text())
            self.assertIn("stops all running games", page.bar_text.text())
            self.win.set_option("max_parallel", 3)                      # another setting does not take them along
            self.pump(2, lambda: told.call_count)
            told.assert_called_once_with({"max_parallel"}, False)
            minutes = rows[block + "minutes"].control
            self.assertEqual(minutes.value(), 1)
            page.save_btn.click()
            self.assertEqual(saved(), (1, 70))
            self.assertEqual(told.call_args_list[1:], [mock.call({"plans"}, True)])
            minutes.setValue(9)
            page.drop_btn.click()
            self.assertEqual((saved(), minutes.value(), page.drafts), ((1, 70), 1, {}))
            minutes.setValue(9)
            minutes.setValue(1)                                         # put back by hand: nothing waits any more
            self.assertTrue(page.bar.isHidden())
            minutes.setValue(9)
            from steam_idle.qt_ui import settings_page as sp
            with mock.patch.object(sp, "tell") as tell:
                self.win.switchTo(self.page)
                self.pump(1, lambda: tell.called)
                self.assertTrue(tell.called)
            self.assertIs(self.panel(), page)
            self.assertEqual(minutes.value(), 9)                        # it waits there

    def test_every_page_follows_what_is_not_saved(self):
        self.page.drafts = {"target_mode": "combo", "family_enabled": not self.s.family_enabled, "beat_factor": 90}
        for g in sf.GROUPS:
            if g.key not in ("run", "boom") and any(getattr(i, "key", "") in sf.SAVE_KEYS for _s, i in g.items()):
                self.page.open(g.key)
                self.page.pages[g.key].rows()
        self.assertEqual(self.s.target_mode, "hours")
        fields = {i.key for g in sf.GROUPS for _s, i in g.items() if isinstance(i, sf.Field)}
        self.assertEqual(sf.SAVE_KEYS - fields - plans.OLD_KEYS - set(plans.KEYS), set())

    def from_the_phone(self, **body):
        """A phone changes a setting: its answer. The server asks from a thread of its own, the window works in this one."""
        import threading
        from steam_idle.remote_settings import Asker
        got = []
        desk = self.win.live.engine.remote_settings("en")
        worker = threading.Thread(target=lambda: got.append(desk.change({"lang": "en", **body}, Asker("admin", True, "Pixel"))))
        worker.start()
        self.pump(5, lambda: not worker.is_alive())
        worker.join(5)
        return got[0]

    def test_a_change_from_the_phone_reaches_the_open_page(self):
        """v2.9.8: the same way as by hand, and the row on the screen shows it."""
        panel = self.panel()
        rows = panel.rows()
        page = self.from_the_phone(key="max_parallel", value=9)
        self.assertTrue(page["ok"])
        self.assertEqual(self.s.max_parallel, 9)
        self.assertEqual(rows["max_parallel"].control.value(), 9)
        self.from_the_phone(key="plan.old.b1.goal", value="price")
        self.assertIn("plan.old.b1.price_goal", panel.rows())
        self.from_the_phone(key="inventory_autoprice", value=not self.s.inventory_autoprice)
        self.assertEqual(self.s.inventory_autoprice, not Settings().inventory_autoprice)
        self.pump(2, lambda: self.saved)
        self.assertTrue(self.saved)

    def test_the_save_button_of_the_phone(self):
        with mock.patch.object(self.win.live, "options_changed") as told:
            page = self.from_the_phone(values={"plan.old.b1.goal": "touch", "plan.old.b1.minutes": 1}, group="run", saves=True)
            self.assertEqual((self.s.plans[0]["blocks"][0]["minutes"], page["open"]), (1, []))
            told.assert_called_once_with({"plans"}, True)

    def test_no_change_from_the_phone_while_the_account_changes(self):
        with mock.patch.object(self.win.live.engine, "account_busy", True, create=True):
            from steam_idle.remote_settings import Refused
            with self.assertRaises(Refused):
                self.win.live.engine.remote_set("max_parallel", 5)

    def test_schedule_rules(self):
        from steam_idle.qt_ui import part_schedule as ps
        self.page.open("schedule")
        part = self.page.pages["schedule"].parts()["schedule"]
        dialog = ps.RuleDialog(self.win, schedule.normalize_rule({"name": "x", "days": [0], "start": "01:15",
                                                                  "end": "02:30", "modes": ["cards"]}))
        rule = dialog.rule()
        self.assertEqual((rule["name"], rule["days"], rule["start"], rule["end"], rule["modes"]),
                         ("x", [0], "01:15", "02:30", ["cards"]))
        dialog.whole.setChecked(True)
        self.assertEqual(dialog.rule()["end"], "01:15")
        dialog.date_from.setText("nonsense")
        self.assertTrue(dialog.date_from.isError())
        dialog.close()
        with mock.patch.object(ps.RuleDialog, "exec", return_value=1):
            part.add_preset("nights")
            part.add_preset("weekend")
        self.assertEqual(len(self.s.schedule_rules), 2)
        self.assertEqual(part.selected(), 1)
        first = self.s.schedule_rules[0]["name"]
        part.modify("up")
        self.assertEqual(self.s.schedule_rules[1]["name"], first)
        part.modify("duplicate")
        part.modify("toggle")
        self.assertEqual([r["enabled"] for r in self.s.schedule_rules], [True, False, True])
        with mock.patch.object(ps, "ask", return_value=True):
            part.modify("delete")
        self.assertEqual(part.table.rowCount(), 2)
        part.set_mode("playtime", outside="stop", auto_start=True)
        self.assertEqual(self.s.schedule_modes["playtime"], {"outside": "stop", "auto_start": True})

    def test_cache_table_and_rules(self):
        from steam_idle import cache_manager as cm, cache_store, config as cfg
        from steam_idle.qt_ui import part_cache as pc
        for lang in LANGS:
            names = pc.three_answers(Translator(lang)("cache_storage_to_memory_confirm"))
            self.assertEqual(len(names), 3, lang)
            self.assertTrue(all(0 < len(n) < 25 for n in names), f"{lang}: {names}")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "CACHE_DIR", Path(tmp)):
            cache_store.save(Path(tmp) / "prices_cache.json", {"apps": {str(i): {"p": i} for i in range(40)}})
            self.page.open("cache")
            part = self.page.pages["cache"].parts()["cache_table"]
            row = cm.CACHES.index("prices_cache")
            self.pump(3, lambda: part.table.item(row, 1).text() == "40")
            self.assertEqual(part.table.item(row, 1).text(), "40")
            part.table.selectRow(row)
            part.unit.setCurrentIndex(cm.UNITS.index("hours"))
            part.every.setValue(6)
            self.assertEqual(self.s.cache_refresh["prices_cache"], {"unit": "hours", "every": 6})
            with mock.patch.object(pc, "ask", return_value=True):
                part._delete()
            self.pump(3, lambda: self.engine_jobs() or part.table.item(row, 1).text() == "–")
            self.assertEqual(part.table.item(row, 1).text(), "–")
            self.pump(1, lambda: not part._reading)
            cache_store.close_all()

    def test_folders(self):
        """v1.8.3: every folder in one group; backups move at once, the rest with a restart."""
        from steam_idle import config as cfg, folder_desk, folder_move as fm, window_choice
        from steam_idle.qt_ui import part_cache as pc, part_folders as pf
        for lang in LANGS:
            text = folder_desk.taken_text(Translator(lang), mock.Mock(taken=lambda: [fm.DATA, fm.CACHE]))
            self.assertEqual(len(pc.three_answers(text)), 3, lang)
        with tempfile.TemporaryDirectory() as tmp:
            tmp = os.path.realpath(tmp)          # Windows may name it "RUNNER~1", the page shows the full name
            old, new = Path(tmp) / "old", Path(tmp) / "new"
            (old / "620").mkdir(parents=True)
            (old / "620" / "save.zip").write_bytes(b"1234")
            new.mkdir()
            self.s.savegame_dir = str(old)
            self.page.open("cache")
            self.page.pages["cache"].parts()["cache_place"].layout()
            self.page.open("folders")
            part = self.page.pages["folders"].parts()["folders"]
            part.desk._save = self.saved.append
            self.assertEqual(set(part.rows), set(fm.PLACES))
            self.assertFalse(part.apply.isEnabled())
            with mock.patch.object(part, "pick_folder", return_value=str(new)):
                part.browse(fm.SAVES)
            self.assertTrue(part.apply.isEnabled())
            self.assertIn(str(new), part.rows[fm.SAVES][2].text())
            with mock.patch.object(pf, "ask", return_value=False):
                part.confirm()
            self.assertTrue((old / "620" / "save.zip").is_file())       # asked, not confirmed: nothing happens
            with mock.patch.object(pf, "ask", return_value=True) as question:
                part.confirm()
            self.assertIn(str(new), question.call_args.args[1])
            self.pump(5, lambda: not part.desk.busy)
            now = Path(self.s.savegame_dir)
            self.assertTrue(now.is_relative_to(new))
            self.assertEqual((now / "620" / "save.zip").read_bytes(), b"1234")
            self.assertFalse((old / "620" / "save.zip").exists())
            self.assertTrue(self.saved)
            self.assertEqual(part.desk.targets, {})

            part._do(part.desk.choose, fm.CACHE, new / "c")
            plan = part.desk.plan()
            self.assertTrue(plan.restart)
            with mock.patch.object(self.win.updates, "restart") as restart:
                part._done(folder_desk.RESTART)
                restart.assert_called_once_with(window_choice.restart_command(), card=False)
            with mock.patch.object(self.win.live, "tied_up", return_value=True), \
                    mock.patch.object(pf, "tell") as tell, mock.patch.object(part.desk, "start") as start:
                part.confirm()
                self.assertEqual(tell.call_args.args[1], self.win.t("fold_busy"))
                start.assert_not_called()

    def test_connect_an_old_folder(self):
        """v2.1.5: the old folder after a reinstall; the question says what is in it, then both sides are merged."""
        import json
        from steam_idle import config as cfg, folder_desk, folder_merge, folder_move as fm
        from steam_idle.qt_ui import part_cache as pc, part_folders as pf
        for lang in LANGS:
            text = folder_desk.merge_question(Translator(lang), mock.Mock(taken=lambda: [fm.DATA]))
            self.assertEqual(len(pc.three_answers(text)), 3, lang)
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(os.path.realpath(tmp))
            old, now = tmp / "old", tmp / "now"
            for folder, games in ((old, [1, 2]), (now, [3])):
                folder.mkdir()
                (folder / "config.json").write_text(json.dumps({"language": "de", "hours_per_game": 5.0, "max_parallel": 9}))
                (folder / "done.json").write_text(json.dumps(games))
            self.page.open("folders")
            part = self.page.pages["folders"].parts()["folders"]
            with mock.patch.object(cfg, "DATA_DIR", now), mock.patch.object(cfg, "CONFIG_FILE", now / "config.json"), \
                    mock.patch.object(part.desk, "start") as start:
                with mock.patch.object(part, "pick_folder", return_value=str(tmp / "nothing")), mock.patch.object(pf, "tell") as tell:
                    part.connect_folder()
                    self.assertIn("config.json", tell.call_args.args[1])
                with mock.patch.object(part, "pick_folder", return_value=str(old)), \
                        mock.patch.object(pf, "ask", return_value=True) as question:
                    part.connect_folder()
                self.assertIn(folder_merge.BEFORE, question.call_args.args[1])
                self.assertIn(self.win.t("fold_data"), question.call_args.args[1])
                self.assertEqual({s.conflict for s in start.call_args.args[0].steps}, {fm.MERGE})
                start.reset_mock()                              # the same by choosing it as the new place
                part._do(part.desk.target, fm.DATA, str(old))
                with mock.patch.object(part, "_three_ways", return_value=True), mock.patch.object(pf, "ask", return_value=True):
                    part.confirm()
                self.assertEqual(start.call_args.args[0].steps[0].conflict, fm.MERGE)
            part.desk.discard()

    def test_cache_page_jumps_to_a_heading(self):
        page = self.page
        page.open("cache", "inv_log")
        cache = page.pages["cache"]
        head = cache.heads[self.win.t("inv_log")]
        self.pump(3, lambda: abs(head.mapTo(cache, head.rect().topLeft()).y()) < 40)
        self.pump(0.4)
        self.assertLess(abs(head.mapTo(cache, head.rect().topLeft()).y()), 40)
        index = cache.parts()["cache_index"]
        self.assertEqual(set(index.buttons), {s.title for s in sf.group("cache").sections} - {"cache_index"})
        self.assertFalse(cache.is_open())
        index.buttons["cache_sec_stats"].click()        # stands among the rare options
        self.assertTrue(cache.is_open())
        page.search.setText("history")
        page._show_results()
        self.assertIn("inventory_log_keep", page.results.rows())

    def test_catalog_block(self):
        from steam_idle import cache_store, config as cfg
        from steam_idle.qt_ui import part_catalog as pcat
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "CACHE_DIR", Path(tmp)):
            self.page.open("cache")
            parts, t = self.page.pages["cache"].parts(), self.win.t
            with mock.patch.object(pcat, "tell") as tell:
                parts["catalog"]._update(False)          # no web API key: say so
                self.pump(3, lambda: self.engine_jobs() or tell.called)
                self.assertEqual(tell.call_args.args[1], t("catalog_need_key"))
            self.assertEqual(parts["catalog"].line.text(), t("catalog_status_off"))
            self.assertEqual(parts["profile_check"].rest.text(), t("profile_catalog_off_catalog"))
            parts["catalog_stats"].fill()
            self.assertEqual(parts["catalog_stats"].table.item(0, 0).text(), t("catalog_status_off"))
            dialog = pcat.PotentialDialog(self.win)
            self.pump(3, lambda: self.engine_jobs() or dialog.table.rowCount() > 0)
            self.assertGreater(dialog.table.rowCount(), 7)
            dialog.close()
            cache = self.page.pages["cache"].parts().values()
            self.pump(3, lambda: not any(getattr(p, "_reading", False) for p in cache))
            cache_store.close_all()                      # Windows deletes no open file

    def test_dialogs_and_qr(self):
        from steam_idle import remote_tls
        from steam_idle.qt_ui import part_ai, part_pair, settings_parts as parts
        d = parts.PasswordDialog(self.win, confirm=True)
        d.edits[0].setText("short")
        self.assertFalse(d.validate())
        d.edits[0].setText("long enough 123")
        self.assertFalse(d.validate())
        d.edits[1].setText("long enough 123")
        self.assertTrue(d.validate())
        d.close()
        d = part_pair.SecretDialog(self.win)
        self.assertFalse(d.yesButton.isEnabled())
        d.edit.setText(remote_tls.generate_password())
        self.assertTrue(d.yesButton.isEnabled())
        d.close()
        self.s.ai_key = "secret-key"
        d = part_ai.AiAppsDialog(self.win)
        for i in range(d.app.count()):
            d.app.setCurrentIndex(i)
            self.assertTrue(d.text.toPlainText())
        self.assertIn("secret-key", d.text.toPlainText())
        d.close()
        pix = part_pair.qr_pixmap("https://192.168.0.2:8765/#t=ABCD", 196, 1.25)
        self.assertEqual(pix.width(), 245)
        image = pix.toImage()
        self.assertEqual(image.pixelColor(2, 2).name(), "#ffffff")

    def test_no_emoji_in_front_of_labels(self):
        from steam_idle.qt_ui.common import plain
        self.assertEqual(plain("ℹ️ Pros & Cons"), "Pros & Cons")
        self.assertEqual(plain("① Where"), "Where")
        self.assertEqual(plain("„Zitat“"), "„Zitat“")
        self.assertEqual(plain("7 days"), "7 days")
        for lang in LANGS:
            t = Translator(lang)
            for f in FIELDS:
                self.assertTrue(re.match(r"\w|[(\[\"'„“«「]", plain(t(f.text))), (lang, f.key))


if __name__ == "__main__":
    unittest.main()
