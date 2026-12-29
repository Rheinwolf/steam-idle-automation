"""The settings of the program on the phone (v2.9.8): what a phone sees, what it may change and what stays on the PC."""
from __future__ import annotations

import json
import queue
import sys
import threading
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src"), str(HERE.parent / "packaging")]

import pcset_l10n  # noqa: E402
from steam_idle import plans, remote_settings as rs  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS  # noqa: E402
from steam_idle.qt_ui import settings_fields as sf  # noqa: E402
from test_phones import Phone, Program  # noqa: E402

ADMIN, CONTROL, LOOK = rs.Asker("admin"), rs.Asker("control", True, "Pixel"), rs.Asker("read", False)
SECRETS = [f.key for g in sf.GROUPS for _s, f in g.items() if isinstance(f, sf.Field) and (f.kind == sf.SECRET or f.key in rs.HIDDEN)]


MINE = "plan.old.b1."


class DeskTest(unittest.TestCase):
    def setUp(self) -> None:
        self.s, self.lines, self.stored, self.playing = Settings(language="en"), [], [], False
        plans.adopt(self.s)

    def desk(self, language: str = "en") -> rs.Desk:
        def store(key, value):
            self.stored.append(key)
            setattr(self.s, key, value)
        return rs.Desk(self.s, language, store=store, playing=lambda: self.playing, log=self.lines.append)

    def block(self) -> dict:
        return plans.active(self.s)["blocks"][0]

    def row(self, key: str, who: rs.Asker = ADMIN) -> dict:
        group = next(g.key for g in sf.GROUPS for _s, f in g.items() if getattr(f, "key", "") == key)
        return next(i for s in self.desk().page(group, who)["sections"] for i in s["items"] if i.get("key") == key)

    def refused(self, key: str, value, who: rs.Asker = ADMIN) -> str:
        with self.assertRaises(rs.Refused) as caught:
            self.desk().change({"key": key, "value": value}, who)
        self.assertNotIn(key, self.stored)
        return caught.exception.code

    def test_every_page_in_every_language(self):
        for lang in LANGUAGE_NAMES:
            desk = self.desk(lang)
            pages = [g for a in desk.overview(ADMIN)["areas"] for g in a["groups"]]
            self.assertGreater(len(pages), 28)
            self.assertEqual(len({p["key"] for p in pages}), len(pages))
            for p in pages:
                page = json.loads(json.dumps(desk.page(p["key"], ADMIN)))       # goes over the line as it is
                self.assertTrue(page["title"] and page["sections"], (lang, p))
                self.assertLess(len(json.dumps(page)), 200_000)
                for item in (i for s in page["sections"] for i in s["items"]):
                    self.assertTrue(item.get("name") or item.get("text"), (lang, p["key"], item))

    def test_save_button(self):
        """v3.1.6: what builds the list anew waits in the app; the PC shows it, checks it and stores all of it at once."""
        who = rs.Asker("control", True, "Pixel", True, True)
        self.assertNotIn("save", self.row("excluded"))                  # an older app changes it right away
        self.assertTrue(self.row("excluded", who)["save"])
        self.assertNotIn("save", self.row("max_parallel", who))
        page = self.desk().change({"try": {MINE + "goal": "price", MINE + "share": 100}, "group": "run"}, who)
        rows = {i["key"]: i for s in page["sections"] for i in s["items"] if i.get("key")}
        self.assertEqual((page["open"], rows[MINE + "goal"]["value"]), ([MINE + "goal"], "price"))
        self.assertIn(MINE + "price_goal", rows)                        # appears before anything is saved
        self.assertEqual((self.block()["goal"], self.stored), ("hours", []))
        for wrong in ({MINE + "share": 0}, {"max_parallel": 3}, {MINE + "share": 3, "nonsense": 1}, {"plan.old.blocks": 5}, {"plan.old.gone": 1}, [1]):
            with self.assertRaises(rs.Refused):
                self.desk().change({"values": {MINE + "games": "free", **wrong} if isinstance(wrong, dict) else wrong, "group": "run"}, who)
        with self.assertRaises(rs.Refused):
            self.desk().change({"values": {MINE + "share": 3}, "group": "run"}, LOOK)
        self.assertEqual(self.stored, [])
        self.playing = True
        page = self.desk().change({"values": {MINE + "hours": 7, "excluded": "440"}, "group": "run"}, who)
        self.assertEqual((page["open"], self.block()["hours"], list(self.s.excluded)), ([], 7, [440]))
        self.assertIn("start again", page["message"])
        self.assertEqual(len(self.lines), 2)
        self.assertEqual(self.desk().change({"values": {}, "group": "run"}, who)["message"], "")

    def test_the_playtime_page_of_a_newer_app(self):
        """v3.1.7: blocks come, go and move; the menu has no such page any more, the app opens it from its Playtime page."""
        who = rs.Asker("control", True, "Pixel", True, True, True)
        menus = [{g["key"] for a in self.desk().overview(w)["areas"] for g in a["groups"]} for w in (who, rs.Asker("control", True, "", True, True))]
        self.assertEqual(menus[1] - menus[0], {"run", "boom"})
        old = self.desk().page("run", rs.Asker("control", True, "", True, True))
        self.assertFalse([i for s in old["sections"] for i in s["items"] if "value" in i and i["kind"] == "action"])

        def do(what, **values):
            page = self.desk().change({what: {k.replace("__", "."): v for k, v in values.items()}, "group": "run"}, who)
            self.assertEqual(page["key"], "run")
            return page, {i["key"]: i for s in page["sections"] for i in s["items"] if i.get("key") and i["kind"] != "action"}, \
                [(i["name"], i["key"], i["value"]) for s in page["sections"] for i in s["items"] if i["kind"] == "action" and "value" in i]
        page, rows, steps = do("try", plan_active="new:mix")
        self.assertIn("boom_minutes", rows)
        self.assertEqual((rows["plan.plan1.b1.goal"]["value"], rows["plan.plan1.b2.games"]["value"]), ("random", "free"))
        self.assertIn(("plan.plan1.blocks", "b2,b1"), [s[1:] for s in steps])
        self.assertIn(("plan.plan1.blocks", "b1,b2,b3"), [s[1:] for s in steps])
        self.assertEqual(len(self.s.plans), 1)
        page, rows, _ = do("values", plan_active="new:mix", plan__plan1__blocks="b2,b1,b3", plan__plan1__b1__goal="touch", plan__plan1__b1__high=9.0,
                           plan__plan1__b1__minutes=3, plan__plan9__b1__goal="touch")
        self.assertEqual((page["open"], self.s.plan_active, len(self.s.plans)), ([], "plan1", 2))
        self.assertEqual([(b["id"], b["goal"], b["minutes"]) for b in plans.active(self.s)["blocks"]],
                         [("b2", "hours", 5), ("b1", "touch", 3), ("b3", "hours", 5)])
        self.assertNotIn("plan.plan1.b1.high", rows)
        self.assertTrue(any("Plan" in line for line in self.lines))
        do("values", plan__plan1__gone=True)
        self.assertEqual((self.s.plan_active, len(self.s.plans)), ("old", 1))
        page = self.desk().change({"key": "boom_minutes", "value": 9}, who)
        self.assertEqual((page["key"], self.s.boom_minutes), ("run", 9))
        self.desk().change({"key": MINE + "hours", "value": 12.5}, rs.Asker("control", True, "Old app"))
        self.assertEqual(self.block()["hours"], 12.5)

    def test_every_page_of_the_window_is_in_the_menu(self):
        menu = {g["key"] for a in self.desk().overview(rs.Asker("admin", parts=True))["areas"] for g in a["groups"]}
        self.assertEqual({g.key for g in sf.GROUPS} - menu, set())
        self.assertLessEqual(rs.ADMIN_GROUPS, menu)

    def test_what_the_phone_got_it_can_send_back(self):
        """Every value the page shows passes the check, so no control can stand on something the PC refuses."""
        for g in sf.GROUPS:
            for _s, f in g.items():
                if isinstance(f, sf.Field) and f.kind not in (sf.SECRET,) and f.key not in rs.HIDDEN:
                    row = self.desk()._field(g.key, f, ADMIN)
                    if f.check is not None and not f.check(row["value"]):
                        continue            # empty at the start, the window says the same
                    self.assertEqual(self.desk()._read(f, json.loads(json.dumps(row["value"]))), getattr(self.s, f.key), f.key)

    def test_secrets_stay_here(self):
        self.assertIn("api_key", SECRETS)
        for key in SECRETS:
            setattr(self.s, key, "geheim-" + key)
        desk = self.desk()
        everything = json.dumps([desk.page(g["key"], ADMIN) for a in desk.overview(ADMIN)["areas"] for g in a["groups"]]
                                + [desk.search(w, ADMIN) for w in ("e", "a", "key")])
        self.assertNotIn("geheim", everything)
        row = self.row("api_key")
        self.assertEqual((row["set"], row["lock"], "value" in row), (True, "pc", False))
        for key in SECRETS:
            self.assertEqual(self.refused(key, "x"), "only_pc")

    def test_what_would_cut_the_phone_off_is_changed_on_the_pc(self):
        for key, value in (("remote_enabled", False), ("remote_port", 9000), ("remote_tls", False), ("mh_on", True), ("boom_phone", True)):
            self.assertEqual(self.refused(key, value), "only_pc", key)
        self.s.mh_on = True
        self.assertEqual(self.row("mh_on")["lock"], "")
        for key in rs.PC_ONLY | rs.ADMIN_KEYS | rs.ROAD_KEYS | rs.HIDDEN:
            self.assertTrue(any(getattr(f, "key", "") == key for g in sf.GROUPS for _s, f in g.items()), key)

    def test_rights(self):
        desk = self.desk()
        keys = {g["key"] for a in desk.overview(CONTROL)["areas"] for g in a["groups"]}
        self.assertFalse(keys & rs.ADMIN_GROUPS)
        self.assertEqual(desk.overview(ADMIN)["hidden"], 0)
        self.assertGreater(desk.overview(CONTROL)["hidden"], 5)
        self.assertEqual(self.refused("ai_enabled", True, CONTROL), "only_admin")
        self.assertEqual(self.refused("steam_path", "C:\\", CONTROL), "only_admin")
        self.assertEqual(self.refused("watch_for_new_games", False, LOOK), "no_settings")
        with self.assertRaises(rs.Refused):
            desk.page("remote", CONTROL)
        self.assertFalse([p for p in desk.search("e", CONTROL)["found"] if p["key"] in rs.ADMIN_GROUPS])
        self.assertEqual(self.row("watch_for_new_games", LOOK)["lock"], "look")
        self.assertEqual(self.row("steam_path", CONTROL)["lock"], "admin")

    def test_a_change(self):
        got = self.desk("de").change({"key": "auto_refresh_minutes", "value": 30}, CONTROL)
        self.assertEqual((self.s.auto_refresh_minutes, got["key"], self.stored), (30, "run", ["auto_refresh_minutes"]))
        self.assertIn("Pixel", self.lines[-1])
        self.desk().change({"key": "auto_refresh_minutes", "value": 30}, CONTROL)
        self.assertEqual(len(self.stored), 1)                   # nothing new, nothing saved
        self.desk().change({"key": "excluded", "value": "440, 730"}, CONTROL)
        self.assertEqual(sorted(self.s.excluded), [440, 730])
        self.desk().change({"key": "morning_days", "value": []}, CONTROL)
        self.assertEqual(list(self.s.morning_days), [])
        self.assertIn("message", self.desk().change({"key": "language", "value": "de"}, CONTROL))

    def test_wrong_values(self):
        for key, value in (("auto_refresh_minutes", 1e9), ("auto_refresh_minutes", -1), ("auto_refresh_minutes", 1.5), ("auto_refresh_minutes", True),
                           ("auto_refresh_minutes", float("nan")), ("auto_refresh_minutes", "5"), ("watch_for_new_games", 1),
                           ("watch_for_new_games", None), ("limit_watch_action", "sideways"), ("limit_watch_action", ["room"]),
                           ("morning_days", ["never"]), ("morning_days", "0"), ("rank_goals", "x" * 3000), ("swap_skip_games", "a\nb"),
                           ("price_country", "nowhere")):
            self.assertEqual(self.refused(key, value), "invalid", (key, value))
        self.assertEqual(self.refused("remote_phones", ""), "unknown")
        self.assertEqual(self.refused(None, ""), "unknown")
        self.assertEqual(self.refused(["a"], ""), "unknown")

    def test_it_asks_like_the_window(self):
        def ask(key, value, **more):
            return self.desk().change({"key": key, "value": value, **more}, ADMIN).get("ask", "")
        for key, value in (("ai_control", True), ("mkt_days", 1), ("remote_relay_actions", False), ("remote_relay_admin", False)):
            if getattr(self.s, key) == value:
                setattr(self.s, key, not value if isinstance(value, bool) else 30)
            before = getattr(self.s, key)
            self.assertTrue(ask(key, value), key)
            self.assertEqual(getattr(self.s, key), before)
            self.assertFalse(ask(key, value, sure=True))
            self.assertEqual(getattr(self.s, key), value)
        self.assertFalse(ask("price_country", "FR"))
        self.playing = True
        self.assertTrue(ask("price_country", "US"))
        self.assertEqual(self.s.price_country, "FR")
        ask("price_country", "US", sure=True)
        self.assertEqual(self.s.price_country, "US")

    def test_search(self):
        got = self.desk("de").search("neue spiele", CONTROL)
        self.assertIn("watch_for_new_games", [i["key"] for p in got["found"] for i in p["items"]])
        self.assertEqual(self.desk().search("xyzzy", ADMIN)["found"], [])
        got = self.desk().search("e", ADMIN)
        self.assertTrue(got["more"])
        self.assertLessEqual(sum(len(p["items"]) for p in got["found"]), rs.FOUND_MAX)

    def test_a_long_list_is_not_cut_by_accident(self):
        self.s.excluded = list(range(100_000, 100_900))
        self.assertEqual(self.row("excluded")["lock"], "long")
        self.assertEqual(self.refused("excluded", "440"), "only_pc")

    # -- v3.1.5: buttons, and what stays on the PC -------------------------------------------------------------------
    def test_buttons(self):
        pressed = []
        desk = rs.Desk(self.s, "en", store=lambda *_a: None, log=self.lines.append, presses={"net:net_check": lambda: pressed.append(1)})
        admin, look = rs.Asker("admin", True, "Pixel", parts=True), rs.Asker("read", False, parts=True)
        group = next(g.key for g in sf.GROUPS for _s, i in g.items() if isinstance(i, sf.Part) and i.name == "net")
        items = [i for s in desk.page(group, admin)["sections"] for i in s["items"]]
        self.assertEqual([i["key"] for i in items if i["kind"] == "action"], ["net:net_check"])   # only what somebody listens to
        self.assertTrue(all(i["name"] and i["text"] for i in items if i["kind"] == "pc"))
        got = desk.change({"action": "net:net_check"}, admin)
        self.assertEqual((pressed, got["key"], bool(got["message"])), ([1], group, True))
        self.assertIn("Pixel", self.lines[-1])
        for action, who, code in (("net:net_hist_clear", admin, "unknown"), ("chat:ch_wipe", admin, "unknown"), ("", admin, "unknown"),
                                  ("net:net_check", look, "no_settings")):
            with self.assertRaises(rs.Refused) as caught:
                desk.change({"action": action}, who)
            self.assertEqual(caught.exception.code, code, action)
        self.assertEqual(pressed, [1])
        self.assertEqual([i["lock"] for s in desk.page(group, look)["sections"] for i in s["items"] if i["kind"] == "action"], ["look"])

    def test_every_button_exists(self):
        rolls = Settings(plans=plans.normalize_plans([{"id": "a", "blocks": [{"id": "b1", "goal": "random"}]}]), plan_active="a")      # only then there is a dice
        parts = {i.name for g in rs.Desk(rolls, "en", store=lambda *_a: None).groups for _s, i in g.items() if isinstance(i, sf.Part)}
        for where in (rs.BUTTONS, rs.HERE_ONLY):
            for part, words in where.items():
                self.assertIn(part, parts)
                for word in words:
                    self.assertIn(word, TEXTS["en"], part)

    def test_every_page_says_what_is_missing(self):
        new, old, desk = rs.Asker("admin", parts=True), ADMIN, self.desk()
        pages = [g["key"] for a in desk.overview(new)["areas"] for g in a["groups"]]
        self.assertEqual(set(pages), {g.key for g in (*sf.GROUPS, sf.LOOK)})
        for key in pages:
            page = desk.page(key, new)
            self.assertFalse(page["rest"], key)
            self.assertTrue(any(s["items"] for s in page["sections"]), key)
        for key in [g["key"] for a in desk.overview(old)["areas"] for g in a["groups"]]:
            kinds = {i["kind"] for s in desk.page(key, old)["sections"] for i in s["items"]}
            self.assertFalse(kinds & {"action", "pc"}, key)     # an older app does not know them

    def test_the_design_of_the_pc(self):
        self.desk().change({"key": "qt_theme", "value": "light"}, ADMIN)
        self.assertEqual(self.s.qt_theme, "light")
        self.assertEqual(self.refused("qt_accent", "red; x"), "invalid")

    def test_texts(self):
        for lang in LANGUAGE_NAMES:
            there = (pcset_l10n.PHONE / f"{lang}.tsv").read_text(encoding="utf-8").splitlines()
            self.assertEqual([x for x in there if x.startswith("pcset_")], pcset_l10n.lines(lang), "run packaging/pcset_l10n.py")
            for key in ("rs_only_pc", "rs_invalid", "rs_log"):
                self.assertIn("{name}", TEXTS[lang][key])


class ServerModeTest(unittest.TestCase):
    """The program without a window saves a change in its own thread, and the phone waits for that."""
    def setUp(self) -> None:
        from steam_idle import headless
        self.engine = e = headless.Engine.__new__(headless.Engine)
        e.settings, e.runners, e.events, e.boom, e.log = Settings(), {}, queue.Queue(), None, lambda *_a: None
        e.t, e.options = mock.Mock(language="en"), mock.Mock(overrides={"max_parallel": 3})
        self.disk = Settings()
        for name, answer in (("load_settings", lambda: self.disk), ("save_settings", lambda s: setattr(self, "disk", s))):
            patcher = mock.patch.object(headless.cfg, name, answer)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(e, "reload_settings")
        self.again = patcher.start()
        self.addCleanup(patcher.stop)

    def test_the_change_counts_when_the_phone_gets_its_answer(self) -> None:
        worker = threading.Thread(target=lambda: self.engine.events.get(timeout=5)())
        worker.start()
        page = self.engine.remote_settings("en").change({"key": "max_parallel", "value": 7}, ADMIN)
        worker.join()
        self.assertTrue(page["ok"], page)
        self.assertEqual((self.disk.max_parallel, self.engine.settings.max_parallel), (7, 7))
        self.assertEqual(self.engine.options.overrides, {})     # beats what this run was started with
        self.again.assert_called_once()

    def test_the_save_button_begins_the_run_anew(self) -> None:
        """v3.1.6: all changes are stored at once, then the run is told once to stop everything and begin again."""
        from steam_idle.headless import PLAYTIME
        e, run = self.engine, mock.Mock()
        run.retarget.return_value = (2, 5)
        e.runners, e.games, e._anew = {PLAYTIME: run}, [mock.Mock()], False
        self.again.side_effect = e._retarget
        for patcher in (mock.patch.object(e, "playtime_running", return_value=True), mock.patch.object(e, "_wanted_games", side_effect=list),
                        mock.patch.object(type(e), "run_settings", new_callable=mock.PropertyMock, side_effect=lambda: e.settings)):
            patcher.start()
            self.addCleanup(patcher.stop)
        for restart, fresh in (("all", True), ("needed", False)):
            self.disk.run_save_restart = e.settings.run_save_restart = restart
            run.retarget.reset_mock()
            worker = threading.Thread(target=lambda: e.events.get(timeout=5)())
            worker.start()
            e.remote_save({"touch_minutes": 1 if fresh else 2, "max_parallel": 9})
            worker.join()
            self.assertEqual((self.disk.touch_minutes, self.disk.max_parallel), (1 if fresh else 2, 9))
            run.retarget.assert_called_once_with(e.games, fresh)
            self.assertFalse(e._anew)       # the next change in passing stops nothing
        self.assertEqual(e.options.overrides, {})
        e.settings.run_save_restart = "all"
        with mock.patch("steam_idle.headless.playlists.waits_for_prices", return_value=True):
            e.begin_anew()
            e._retarget()
            self.assertTrue(e._anew)        # nothing can be sorted yet: it counts when the prices are there
        e.runners = {}
        e._retarget()
        self.assertFalse(e._anew)

    def test_a_plan_from_the_phone_gets_its_prices(self) -> None:
        """v3.1.9: the settings are in place before the run is told, so nothing looked changed and nobody asked for the prices."""
        from steam_idle import headless, plans
        e = self.engine
        self.addCleanup(plans.forget)
        plans.forget()
        for part in ("tripwire", "net", "giveaways", "releases", "news", "milestones", "power", "perfect", "paid", "wishes", "save_guard", "level", "steam_check", "shot_guard", "room", "diary", "trophies", "pile", "downloads", "gone", "addons", "launch", "players", "cloud", "mods", "jotter", "companions", "shops", "phone_push", "outlets", "chat", "invisible"):
            setattr(e, part, mock.Mock())
        for goal, asked in (("price", True), ("hours", False)):
            plan = plans.clean_plan({"name": "p", "blocks": [{"goal": goal}]}, "p1")
            with self.subTest(goal), mock.patch.multiple(e, _playlist_changed=mock.DEFAULT, _retarget=mock.DEFAULT, _family_rules=mock.DEFAULT,
                                                         _sync_servers=mock.DEFAULT) as told:
                e._store(plans=[plan], plan_active="p1")
                headless.Engine.reload_settings(e)
                self.assertEqual((told["_playlist_changed"].called, told["_retarget"].called), (asked, not asked))

    def test_a_busy_program_says_so(self) -> None:
        with self.assertRaises(TimeoutError):
            self.engine.remote_set("max_parallel", 7, patience=0.05)


class LineTest(unittest.TestCase):
    """Over the real server, with the rights of real phones."""

    def setUp(self) -> None:
        self.p = Program(self)
        self.s = Settings(language="en")
        self.p.bridge.remote_settings = lambda language: rs.Desk(self.s, language, store=lambda k, v: setattr(self.s, k, v))

    def test_over_the_line(self):
        boss, steer, look = Phone(self.p, "Boss", "admin"), Phone(self.p, "Steer"), Phone(self.p, "Look", "read")
        self.assertIn("settings", self.p.ask("", "GET", "ping")[1]["capabilities"])
        self.assertEqual(self.p.ask("", "GET", "settings")[0], 401)
        self.assertEqual([p.ask("GET", "settings")[1]["change"] for p in (boss, steer, look)], [True, True, False])
        body = {"key": "auto_refresh_minutes", "value": 45, "lang": "de"}
        status, got = look.ask("POST", "settings", body)
        self.assertEqual((status, got["denied"], got["error"]), (403, "no_settings", TEXTS["de"]["ph_no_settings"]))
        self.assertEqual(steer.ask("POST", "settings", body)[0], 200)
        self.assertEqual(self.s.auto_refresh_minutes, 45)
        self.assertEqual(steer.ask("GET", "settings?group=remote")[1]["denied"], "only_admin")
        self.assertEqual(steer.ask("GET", "settings?group=nowhere")[0], 404)
        self.assertEqual(boss.ask("GET", "settings?group=remote")[0], 200)
        self.assertEqual(boss.ask("POST", "settings", {"key": "auto_refresh_minutes", "value": "x" * 9000})[0], 413)
        self.assertEqual(boss.ask("POST", "settings", {"key": "auto_refresh_minutes", "value": -1})[1]["code"], "invalid")
        self.p.s.remote_control_settings = False
        self.assertFalse(steer.ask("GET", "status")[1]["me"]["settings"])
        self.assertEqual(steer.ask("POST", "settings", body)[0], 403)
        self.assertEqual(boss.ask("POST", "settings", {**body, "value": 50})[0], 200)

    def test_without_encryption_there_is_nothing(self):
        p = Program(self, tls=False)
        p.bridge.remote_settings = self.p.bridge.remote_settings
        self.assertNotIn("settings", p.ask("", "GET", "ping")[1]["capabilities"])
        self.assertEqual(p.ask("Bearer ABCD2345", "GET", "settings")[0], 403)


if __name__ == "__main__":
    unittest.main()
