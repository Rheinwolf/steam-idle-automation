"""Playthrough time and ProtonDB in the store search and the collections (v1.9.0). Nobody is asked for real."""
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from steam_idle import (beat_times, cache_manager, catalog, collection_extras, collection_rules as cr, config as cfg, game_facts as gf, i18n,
                        protondb as pdb, store_search as ss)
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.library import Game, read_last_played

i18n_game_facts = i18n.area("game_facts")

NOW = 1_800_000_000.0


class Answer:
    def __init__(self, data):
        self.data = data

    def read(self):
        return self.data

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        return False


class Proton:
    """ProtonDB: AppID -> tier; an unknown one is a 404, "" is a failure."""

    def __init__(self, tiers, known=True):
        self.tiers, self.asked = {pdb.KNOWN_APPID: "platinum", **tiers} if known else tiers, []

    def __call__(self, req, timeout=0):
        appid = int(req.full_url.rsplit("/", 1)[1].split(".")[0])
        self.asked.append(appid)
        tier = self.tiers.get(appid)
        if tier is None:
            raise urllib.error.HTTPError(req.full_url, 404, "", {}, None)
        if not tier:
            raise urllib.error.URLError("offline")
        return Answer(json.dumps({"tier": tier, "total": 7}).encode())


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.s = Settings()

    def ask(self, ids, opener, **kw):
        return pdb.refresh(ids, self.dir, self.s, opener=opener, now=kw.pop("now", NOW), pause=lambda _s: None, **kw)


class ProtonTest(Folder):
    def test_answers_are_kept(self):
        web = Proton({1: "gold", 2: "borked"})
        got, error = self.ask([1, 2, 3], web)
        self.assertEqual(({a: r.tier for a, r in got.items()}, error), ({1: "gold", 2: "borked", 3: "none"}, ""))
        self.assertEqual(got[1].reports, 7)
        self.assertEqual(self.ask([1, 2, 3], web)[0], got)
        self.assertEqual(web.asked, [1, 2, 3])                       # nobody is asked twice
        self.ask([1, 9], web, now=NOW + 31 * 86400)
        self.assertEqual(web.asked[3:], [9, 1])                      # the unknown one first, then the old one

    def test_three_failures_end_it_and_nothing_is_lost(self):
        web = Proton({1: "gold", 2: ""})
        got, error = self.ask([1, 2, 3], web)
        self.assertEqual((set(got), error, web.asked), ({1}, "URLError", [1, 2, 2, 2]))
        self.assertEqual(set(pdb.load_cache(self.dir / pdb.CACHE_FILE_NAME)), {1})

    def test_a_moved_address_is_not_thousands_of_games_without_reports(self):
        got, error = self.ask(range(1000, 1100), Proton({}, known=False))
        self.assertEqual((got, error), ({}, "address changed"))
        web = Proton({})
        got, error = self.ask(range(1000, 1040), web)                # really none: one check, then on
        self.assertEqual((len(got), error, web.asked.count(pdb.KNOWN_APPID)), (40, "", 1))

    def test_stop(self):
        web, steps = Proton({}), []
        got, _ = self.ask(range(1, 10), web, should_stop=lambda: len(steps) >= 2,
                          on_progress=lambda d, n: steps.append((d, n)))
        self.assertEqual((len(got), steps), (2, [(1, 9), (2, 9)]))

    def test_odd_answers(self):
        self.assertEqual(pdb.parse({"tier": "Gold", "total": None}, 1), pdb.Rating("gold", 0, 1))
        self.assertEqual(pdb.parse({"tier": "diamond"}, 1).tier, "pending")
        for bad in ([], {}, "x"):
            with self.assertRaises(pdb.ProtonError):
                pdb.parse(bad, 1)

    def test_options(self):
        self.assertEqual(pdb.options_from({"proton_cache_days": "0", "proton_pause_ms": "x"}),
                         {"proton_cache_days": 1, "proton_pause_ms": 300})


class FactsTest(Folder):
    def test_known_none_and_never_asked(self):
        beat_times.save_cache(self.dir / beat_times.CACHE_FILE_NAME, {
            1: beat_times.BeatTime(main=8.0, reports=5, fetched=NOW), 2: beat_times.BeatTime(fetched=NOW)})
        beat_times.save_own(self.dir / beat_times.OWN_FILE_NAME, {3: 12.0})
        with mock.patch.object(gf.time, "time", lambda: NOW + 40 * 86400):
            facts = gf.load(self.dir, self.dir, self.s)
        self.assertEqual(facts.beat, {1: 8.0, 2: None, 3: 12.0})
        self.assertEqual([facts.current(gf.BEAT, a) for a in (1, 3, 4)], [False, True, False])

    def test_the_library_column_stays(self):
        beat_times.set_shown({5: 9.0})
        self.addCleanup(beat_times.set_shown, {})
        _facts, errors = gf.fetch([1], [2], self.dir, self.dir, self.s, opener=Proton({2: "gold"}), pause=lambda _s: None)
        self.assertEqual(errors, {gf.BEAT: beat_times.ERR_NO_KEY})
        self.assertEqual(beat_times.shown(5), 9.0)


def store():
    cat = catalog.SteamCatalog(None)
    base = dict(details_at=1.0, dv=catalog.DETAILS_VERSION, kind=0)
    cat.apps = {1: catalog.CatalogApp(name="Short", deck=3, rv_pct=90, rv_count=10, **base),
                2: catalog.CatalogApp(name="Long", deck=3, rv_pct=90, rv_count=20, **base),
                3: catalog.CatalogApp(name="New", deck=3, rv_pct=90, rv_count=30, **base),
                4: catalog.CatalogApp(name="Other", deck=1, rv_pct=90, rv_count=40, **base)}
    return cat


FACTS = gf.GameFacts({1: 5.0, 2: 80.0, 4: None}, {1: pdb.Rating("gold", 9), 2: pdb.Rating("platinum", 2),
                                                 4: pdb.Rating("none")})


class SearchTest(unittest.TestCase):
    def find(self, text="", **form):
        return ss.search(store(), ss.Query(text=text, **form), facts=FACTS)

    def ids(self, *a, **kw):
        return sorted(h.appid for h in self.find(*a, **kw).hits)

    def test_words_and_form(self):
        self.assertEqual(self.ids("deck:verified beat<=10"), [1])
        self.assertEqual(self.ids("durchspielzeit:4..100"), [1, 2])
        self.assertEqual(self.ids("proton:gold"), [1, 2])            # gold or better
        self.assertEqual(self.ids("protondb:platin"), [2])
        self.assertEqual(self.ids("proton:none"), [4])
        self.assertEqual(self.ids("proton:unknown"), [3])
        self.assertEqual(self.ids(beat_max=10.0), [1])
        self.assertEqual(self.ids(proton="platinum"), [2])
        self.assertEqual(self.find("proton:shiny").warnings, ["proton:shiny"])

    def test_what_could_still_fit(self):
        found = self.find("deck:verified beat<=10")
        self.assertEqual((found.open_facts, ss.open_count(found)), ({gf.BEAT: [3]}, 1))
        self.assertEqual(ss.to_load(found, FACTS, 200, True), ([3], []))
        self.assertEqual(self.find("deck:verified").open_facts, {})
        self.assertEqual(ss.to_load(self.find(sort="votes"), FACTS, 200, False), ([], [3]))

    def test_order_and_query_round_trip(self):
        self.assertEqual([h.appid for h in self.find(sort="beat", desc=False).hits][:2], [1, 2])
        self.assertEqual([h.appid for h in self.find(sort="proton", desc=True).hits][:2], [2, 1])
        q = ss.Query(beat_min=1.5, proton="gold")
        self.assertEqual(ss.Query.from_dict(json.loads(json.dumps(q.to_dict()))), q)
        self.assertEqual(ss.Query.from_dict({"proton": "x"}).proton, "any")

    def test_new_columns_come_once(self):
        old = Settings(store_search_columns=list(ss.OLD_DEFAULT_COLUMNS))
        got = ss.options_from(old)
        self.assertEqual((got["store_search_columns"], got["store_search_columns_rev"]), (list(ss.DEFAULT_COLUMNS), 1))
        old.store_search_columns_rev = 1                             # taken out again: stays out
        self.assertEqual(ss.options_from(old)["store_search_columns"], list(ss.OLD_DEFAULT_COLUMNS))
        own = Settings(store_search_columns=["name", "price"])
        self.assertEqual(ss.options_from(own)["store_search_columns"], ["name", "price"])

    def test_beat_text(self):
        self.assertEqual([ss.beat_text(x) for x in (None, 0, 9.5, 120.4)], ["", "", "9,5 h", "120 h"])


class ExtrasTest(Folder):
    def setUp(self):
        super().setUp()
        for name in ("CACHE_DIR", "DATA_DIR"):
            p = mock.patch.object(cfg, name, self.dir)
            p.start()
            self.addCleanup(p.stop)
        cloud = self.dir / "config" / "cloudstorage"
        cloud.mkdir(parents=True)
        (cloud.parent / "localconfig.vdf").write_text(
            '"UserLocalConfigStore"\n{\n"Software"\n{\n"apps"\n{\n"1"\n{\n"LastPlayed"\t\t"1700000000"\n"Playtime"\t"5"\n}\n'
            '"2"\n{\n"LastPlayed"\t"0"\n}\n"3"\n{\n"LastPlayed"\t"86400"\n}\n}\n}\n}\n', encoding="utf-8")
        self.cloud = cloud
        self.games = [Game(1, "A", playtime_minutes=5), Game(2, "B"), Game(3, "C")]
        self.x = collection_extras.Extras(self.s, self.games, cloud)
        self.rules = cr.normalize_auto_rules([{"name": "P", "conds": [{"f": "proton", "op": "is", "v": ["gold"]}]},
                                              {"name": "B", "conds": [{"f": "beat", "op": "<=", "v": 10}]}])

    def facts(self):
        return self.x.add_to(cr.Facts())

    def test_last_played(self):
        self.assertEqual(read_last_played(self.cloud.parent / "localconfig.vdf"), {1: 1700000000})
        self.assertEqual(read_last_played(self.cloud / "nothing"), {})
        self.assertEqual(self.facts().played, {1: 1700000000})

    def run_all(self, opener):
        run = collection_extras.Run(self.x.todo(self.rules, self.facts()))
        real = gf.fetch
        with mock.patch.object(gf, "fetch", lambda *a, **kw: real(*a, opener=opener, pause=lambda _s: None, **kw)):
            self.x.fetch(run, lambda _d, _n: None)
        self.x.done(run)
        return run

    def test_locked_until_every_rating_is_here(self):
        t = Translator("en")
        self.assertEqual(self.x.todo(self.rules, self.facts()), {cr.PROTON: [1, 2, 3]})     # no IGDB key: not asked
        lines, locked = self.x.notes(t, self.rules, self.facts())
        self.assertEqual((len(lines), "3 games" in locked), (1, True))
        self.run_all(Proton({1: "gold"}))
        self.assertEqual(self.x.todo(self.rules, self.facts()), {})
        self.assertEqual(self.x.notes(t, self.rules, self.facts())[1], "")
        self.assertEqual([c.added for c in cr.build_auto(self.games, self.rules, self.facts())], [[1]])

    def test_a_failure_stays_locked_and_is_not_repeated_until_asked(self):
        self.run_all(Proton({1: ""}))
        self.assertEqual(self.x.todo(self.rules, self.facts()), {})
        self.assertIn("URLError", self.x.notes(Translator("en"), self.rules, self.facts())[1])
        self.x.again()
        self.assertEqual(self.x.todo(self.rules, self.facts()), {cr.PROTON: [1, 2, 3]})

    def test_a_stopped_run_goes_on_later(self):
        run = collection_extras.Run({cr.PROTON: [1, 2]})
        run.stop()
        self.x.fetch(run, lambda _d, _n: None)
        self.x.done(run)
        self.assertEqual(self.x.todo(self.rules, self.facts()), {cr.PROTON: [1, 2, 3]})

    def test_hint_about_idling(self):
        rules = cr.normalize_auto_rules([cr.template("abandoned", "A")])
        t = Translator("en")
        self.assertEqual(self.x.notes(t, rules, self.facts()), ([t("cr_idle_note")], ""))


class TextTest(unittest.TestCase):
    def test_every_language_has_every_text(self):
        self.assertEqual(set(i18n_game_facts.TEXTS), set(TEXTS))
        for key, row in i18n_game_facts.rows.items():
            self.assertEqual(len(row), len(TEXTS), key)
            for text in row:
                self.assertEqual({p for p in ("{n}", "{error}") if p in text}, {p for p in ("{n}", "{error}") if p in row[0]}, key)

    def test_everything_new_has_a_name(self):
        from steam_idle.collection_text import RuleText
        for lang in TEXTS:
            t = Translator(lang)
            text = RuleText(t, lambda: ss.TagNames(None))
            names = [text.field(f) for f in cr.FIELDS] + [text.split(x) for x in cr.SPLITS] + [
                t(f"cr_by_{b}") for b in cr.BY] + [t(f"cr_tpl_{k}") for k in cr.TEMPLATES] + [
                text.value("proton", v) for v in pdb.TIERS] + [t(f"ss_proton_{v}") for v in ss.PROTON_MIN] + [
                t(f"ss_col_{c}") for c in ss.COLUMNS] + [t(f"ss_preset_{p}") for p in ss.PRESETS] + [
                text.label(k) for k in ("beat_5", "beat_more", "proton_gold")] + [text.op(o) for ops in cr.OPS.values()
                for o in ops] + [t(f"cache_{x}_{doc}") for x in ("name", "desc") for doc in cache_manager.CACHES]
            for name in names:
                self.assertNotRegex(name, r"^(cr|ss|proton|cache)_", lang)
            self.assertIn("beat<=10", t("ss_help"))
            self.assertIn("proton:gold", t("ss_help"))


if __name__ == "__main__":
    unittest.main()
