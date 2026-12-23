"""Auto rules for collections (v3.9.6): engine, shared fixture, window and rule editor."""
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]

from steam_idle import catalog as cat  # noqa: E402
from steam_idle import collection_rules as cr  # noqa: E402
from steam_idle import collections_tidy as ct  # noqa: E402
from steam_idle import protondb  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.protondb import Rating  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "shared" / "collection_rules.json"


def rule(**kw):
    r = cr.normalize_rule({"name": "R", **kw})
    assert r is not None
    return r


def cond(f, op, v=None):
    return {"f": f, "op": op, "v": v}


def fixture_world():
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    games = [Game(g["appid"], g["name"], playtime_minutes=g.get("minutes", 0), has_stats=g.get("stats", True),
                  achievements_total=g.get("ach_total"), achievements_unlocked=g.get("ach_done", 0),
                  achievements_protected=g.get("ach_protected", 0), kind=g.get("kind", "game"))
             for g in data["games"]]
    store = {int(k): cat._app_from_json(v) for k, v in data["store"].items()}
    tags = {int(k): v for k, v in data["tags"].items()}
    facts = cr.Facts(store=store, installed=set(data["installed"]),
                     mine={k: set(v) for k, v in data["mine"].items()}, tag_name=lambda t: tags.get(t, f"#{t}"),
                     beat={int(k): v for k, v in data["beat"].items()},
                     proton={int(k): Rating(v["tier"], v["n"]) for k, v in data["proton"].items()},
                     played={int(k): v for k, v in data["played"].items()}, now=data["now"])
    return data, games, facts


class SharedFixtureTests(unittest.TestCase):
    """The Flutter app runs the same file (test/collection_rules_test.dart)."""

    def test_every_case(self):
        data, games, facts = fixture_world()
        self.assertGreaterEqual(len(data["cases"]), 25)
        for case in data["cases"]:
            with self.subTest(case=case["what"]):
                got = cr.build_auto(games, cr.normalize_auto_rules(case["rules"]), facts, prefix="S · ")
                self.assertEqual({c.name: c.added for c in got}, {"S · " + k: v for k, v in case["want"].items()})

    def test_what_has_to_be_asked_for(self):
        data, games, facts = fixture_world()
        for case in data["open"]:
            with self.subTest(case=case["what"]):
                self.assertEqual(cr.open_facts(cr.normalize_auto_rules(case["rules"]), games, facts), case["want"])

    def test_mastered_and_abandoned(self):
        _data, games, facts = fixture_world()
        got = cr.build_auto(games, [cr.template("mastered", "M"), cr.template("abandoned", "A"),
                                    cr.template("beaten", "F")], facts)
        self.assertEqual({c.name: c.added for c in got}, {"M": [1, 7], "A": [3], "F": [1]})

    def test_every_field_split_and_order_is_covered(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        rules = [r for c in data["cases"] for r in c["rules"] if isinstance(r, dict)]
        used = {c.get("f") for r in rules for c in r.get("conds", [])}
        self.assertEqual(set(cr.FIELDS) - used, set())
        self.assertEqual(set(cr.SPLITS) - {""} - {r.get("split") for r in rules}, set())
        self.assertEqual(set(cr.BY) - {"name"} - {r.get("by") for r in rules}, set())


class RuleFormatTests(unittest.TestCase):
    def test_broken_rules_never_match_everything(self):
        r = cr.normalize_rule({"name": "X", "conds": [cond("nonsense", "is", 1)]})
        self.assertFalse(r["on"])
        r = cr.normalize_rule({"name": "X", "conds": [cond("reviews", ">=", "abc")]})
        self.assertFalse(r["on"])
        self.assertEqual(cr.normalize_auto_rules("x"), [])
        self.assertEqual(cr.normalize_auto_rules([{"name": " "}, 5, None]), [])

    def test_normalize_is_stable(self):
        for key in cr.TEMPLATES:
            r = cr.template(key, "T")
            self.assertTrue(r["on"], key)
            self.assertEqual(cr.normalize_rule(json.loads(json.dumps(r))), r)

    def test_values(self):
        self.assertEqual(cr.normalize_cond(cond("price", "<=", "4,99"))["v"], 4.99)
        self.assertEqual(cr.normalize_cond(cond("kind", "?", ["demo", "zzz"])), cond("kind", "is", ["demo"]))
        self.assertIsNone(cr.normalize_cond(cond("name", "has", "  ")))
        self.assertEqual(cr.normalize_cond(cond("mine", "hasnot", ""))["v"], "")

    def test_needs(self):
        self.assertTrue(cr.needs_store([cr.template("demos", "D")]))
        self.assertFalse(cr.needs_store([cr.template("ach100", "D")]))
        self.assertTrue(cr.needs_achievements([cr.template("ach100", "D")]))
        self.assertFalse(cr.needs_store([{**cr.template("demos", "D"), "on": False}]))
        self.assertTrue(cr.needs_store([rule(limit=5, by="newest")]))

    def test_settings_round_trip(self):
        from steam_idle.config import Settings, load_settings, save_settings
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(collections_auto_rules=[cr.template("demos", "Demos"), {"name": ""}],
                                   collections_min_size=0), path)
            s = load_settings(path)
            self.assertEqual(s.collections_auto_rules, [cr.template("demos", "Demos")])
            self.assertEqual(s.collections_min_size, 1)


class LoadStoreTests(unittest.TestCase):
    def fake(self, ok=True):
        calls = []

        def fetch(chunk, opener):
            calls.append(list(chunk))
            if not ok:
                return {a: {"success": 0} for a in chunk}
            return {a: {"success": 1, "type": 1} for a in chunk}
        return calls, fetch

    def test_only_unknown_games_are_asked(self):
        calls, fetch = self.fake()
        known = {1: cat.CatalogApp(kind=0, dv=cat.DETAILS_VERSION), 2: cat.CatalogApp(kind=0, dv=0)}
        with mock.patch.object(cat, "fetch_store_items", fetch):
            got = cr.load_store([1, 2, 3], known, sleep=lambda s: None)
        self.assertEqual(calls, [[2, 3]])
        self.assertEqual(set(got), {1, 2, 3})
        self.assertEqual(got[3].kind_name, "demo")
        self.assertEqual(known[2].dv, 0)       # the catalog itself stays as it is

    def test_empty_answer_is_a_failure_not_a_missing_store_page(self):
        calls, fetch = self.fake(ok=False)
        with mock.patch.object(cat, "fetch_store_items", fetch):
            got = cr.load_store([1, 2], {}, sleep=lambda s: None)
        self.assertEqual(len(calls), 3)
        self.assertEqual(cr.missing_store([Game(1, "a"), Game(2, "b")], got), [1, 2])


class PlanTests(unittest.TestCase):
    def test_unchanged_collections_are_not_written(self):
        a, b = ct.Collection(ct.own_id("A"), "A", [1, 2], True), ct.Collection(ct.own_id("B"), "B", [3], True)
        old_b = ct.Collection(b.cid, "B", [4], True)
        user = ct.Collection("uc-user", "Mine", [1])
        p = ct.plan([a, old_b, user], [a, b])
        self.assertEqual((p.write, p.delete, p.same), ([b], [], [a]))
        self.assertEqual(ct.change(old_b, b), (1, 1))
        self.assertEqual(ct.change(b, None), (0, 1))

    def test_bad_backup_stops_everything(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "cloud"
            folder.mkdir()
            (folder / ct.NS_FILE).write_text("[]", encoding="utf-8")
            with mock.patch.object(ct.shutil, "copy2", lambda a, b: Path(b).write_text("[", encoding="utf-8")):
                with self.assertRaises(OSError):
                    ct.backup(folder, Path(tmp) / "data")

    def test_merge_joins_equal_names(self):
        a, b = ct.Collection("uc-sia1", "A", [1], True), ct.Collection("uc-sia1", "A", [2], True)
        self.assertEqual(cr.merge([a], [b]), [ct.Collection("uc-sia1", "A", [1, 2], True)])


class WindowTests(unittest.TestCase):
    """The real Tk window: lock without store data, preview, editor, write."""

    def test_window(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import gc
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, load_settings, save_settings
        from steam_idle.debug_log import get_logger
        from test_collections_tidy import ACC, STEAMID64_BASE, make_steam

        games = [Game(10, "Alpha", playtime_minutes=700, achievements_total=4, achievements_unlocked=4),
                 Game(11, "Beta Demo"), Game(12, "Gamma Demo"), Game(13, "Delta", achievements_total=9)]
        online = {"ok": False}

        def fetch(chunk, opener):
            if not online["ok"]:
                raise cat.CatalogError("offline")
            return {a: {"success": 1, "type": 1 if a in (11, 12) else 0, "tagids": [19]} for a in chunk}

        def refresh(tags, lang, *a, **k):
            tags.tags, tags.language, tags.fetched_at = {19: "Aktion"}, lang, time.time()

        warned, asked, errors, asked_proton = [], [], [], []
        orig_data_dir, dlog = cfg.DATA_DIR, get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        real_sleep = time.sleep
        try:
            # Windows: a background thread of the window may still write a last file while the folder goes
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
                steam = make_steam(Path(tmp))
                folder = ct.cloud_dir(steam, ACC)
                before = (folder / ct.NS_FILE).read_bytes()
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       steam_id=str(STEAMID64_BASE + ACC), collections_rules=[]), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                app.games = list(games)

                def settle(win):
                    end = time.time() + 10
                    while True:
                        root.update()
                        if not win._sia["state"]["busy"]:
                            break
                        self.assertLess(time.time(), end, "store data never arrived")
                        real_sleep(0.02)
                    root.update()
                try:
                    with mock.patch("steam_idle.library.find_steam_folder", lambda *a, **k: steam), \
                            mock.patch("steam_idle.cleanup.steam_is_running", lambda: False), \
                            mock.patch("steam_idle.cleanup.installed_appids", lambda s: {10}), \
                            mock.patch.object(cat, "fetch_store_items", fetch), \
                            mock.patch.object(cr.time, "sleep", lambda s: None), \
                            mock.patch.object(cr.load_store, "__kwdefaults__",
                                              {**cr.load_store.__kwdefaults__, "sleep": lambda s: None}), \
                            mock.patch("steam_idle.store_search.TagNames.refresh", refresh), \
                            mock.patch.object(protondb, "fetch", lambda appid, *a, **k: asked_proton.append(appid)
                                              or protondb.Rating("gold", 3, time.time())), \
                            mock.patch.object(app_mod.messagebox, "askyesno",
                                              lambda *a, **k: asked.append(a[1]) or True), \
                            mock.patch.object(app_mod.messagebox, "showinfo", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showwarning",
                                              lambda *a, **k: warned.append(a[1])), \
                            mock.patch.object(app_mod.messagebox, "showerror",
                                              lambda *a, **k: errors.append(a[1])):
                        app._open_collections()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        sia = win._sia
                        # offline: the demo rule cannot know anything -> writing stays locked
                        sia["add"](cr.template("demos", "Demos"))
                        settle(win)
                        self.assertEqual(str(sia["write_btn"]["state"]), "disabled")
                        sia["write"]()
                        self.assertEqual(len(warned), 1)
                        self.assertEqual((folder / ct.NS_FILE).read_bytes(), before)
                        self.assertEqual(ct.list_backups(cfg.DATA_DIR), [])
                        # online again
                        online["ok"] = True
                        sia["state"]["loaded"] = False
                        sia["preview"]()
                        settle(win)
                        self.assertEqual(str(sia["write_btn"]["state"]), "normal")
                        rows = [sia["tree"].item(i, "values") for i in sia["tree"].get_children()]
                        self.assertIn(("SIA · Demos", "2", app.t("coll_state_new"), "+2"), rows)
                        sia["tree"].selection_set(sia["tree"].get_children()[0])
                        root.update()
                        self.assertEqual([sia["games"].item(i, "values")[0] for i in sia["games"].get_children()],
                                         ["＋ Beta Demo", "＋ Gamma Demo"])
                        sia["write"]()
                        self.assertIn(app.t("cr_confirm_games", a=2, r=0), asked[-1])
                        self.assertEqual([c.added for c in ct.read_collections(folder) if c.own], [[11, 12]])
                        self.assertEqual(len(ct.list_backups(cfg.DATA_DIR)), 1)
                        n = len(asked)
                        sia["write"]()                       # nothing changed: no question, no second backup
                        self.assertEqual((len(asked), len(ct.list_backups(cfg.DATA_DIR))), (n, 1))

                        # editor: every field can be chosen, the count is live, saving adds the rule
                        sia["new"]()
                        dlg = [w for w in win.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        ed = dlg._sia
                        ed["save"]()
                        self.assertEqual(warned[-1], app.t("cr_err_name"))
                        for i in range(len(cr.FIELDS)):
                            ed["rows"][0]["box"].current(i)
                            ed["rows"][0]["fill"](None, "")
                            root.update()
                        ed["rows"][0]["box"].current(list(cr.FIELDS).index("ach_pct"))
                        ed["rows"][0]["fill"](100, ">=")
                        ed["name"].set("Fertig")
                        ed["recount"]()
                        self.assertEqual(ed["fits"].get(), app.t("cr_fits", n=1, c=1))
                        ed["add"](cond("tag", "is", []))
                        ed["save"]()
                        self.assertEqual(warned[-1], app.t("cr_err_cond", n=2))
                        ed["rows"][1]["text"].set("aktion")
                        ed["save"]()
                        settle(win)
                        saved = load_settings(cfg.CONFIG_FILE).collections_auto_rules
                        self.assertEqual([r["name"] for r in saved], ["Demos", "Fertig"])
                        self.assertEqual(saved[1]["conds"], [cond("ach_pct", ">=", 100), cond("tag", "is", [19])])

                        # every template works in the window; copy, switch off, delete
                        for key in cr.TEMPLATES:
                            sia["add"](cr.template(key, key))
                        settle(win)
                        count = len(app.settings.collections_auto_rules)
                        sia["auto"].selection_set("0")
                        sia["copy"]()
                        self.assertEqual(app.settings.collections_auto_rules[1]["name"],
                                         app.t("cr_copy_name", name="Demos"))
                        sia["toggle"]()
                        self.assertFalse(app.settings.collections_auto_rules[1]["on"])
                        sia["edit"]()
                        dlg = [w for w in win.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        self.assertEqual(dlg._sia["read"]("x")[0]["conds"], [cond("kind", "is", ["demo"])])
                        dlg.destroy()
                        sia["delete"]()
                        self.assertEqual(len(app.settings.collections_auto_rules), count)
                        names = [sia["tree"].item(i, "values")[0] for i in sia["tree"].get_children()]
                        self.assertIn("SIA · genres – Aktion", names)
                        end = time.monotonic() + 10
                        while "SIA · proton – Gold" not in names and time.monotonic() < end:
                            root.update()                    # ProtonDB is asked beside the preview
                            real_sleep(0.02)
                            names = [sia["tree"].item(i, "values")[0] for i in sia["tree"].get_children()]
                        self.assertIn("SIA · proton – Gold", names)
                        self.assertEqual(sorted(asked_proton), [10, 13])     # games only, each one once
                        self.assertEqual([e for e in errors if e.startswith(app.t("coll_err", err=""))], [])
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
                    del app
                    gc.collect()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
