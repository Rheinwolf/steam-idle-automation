"""Auto rules for collections (v3.9.6): engine, shared fixture, window and rule editor."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]

from steam_idle import catalog as cat  # noqa: E402
from steam_idle import collection_rules as cr  # noqa: E402
from steam_idle import collections_tidy as ct  # noqa: E402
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


if __name__ == "__main__":
    unittest.main()
