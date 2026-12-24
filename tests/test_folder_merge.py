"""v4.5.8: connecting an old data folder – both sides survive, and no hour counts twice."""
import json
import os
import re
import shutil
import sqlite3
import sys
import time
import unittest
from contextlib import closing
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import cache_store, config as cfg, folder_desk as fd, folder_merge as merge, folder_move as fm, secret_box  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from test_folder_move import Case as MoveCase, settings  # noqa: E402

ME, OTHER = "76561198000000001", "76561198000000002"
VECTORS = json.loads((ROOT / "tests/fixtures/shared/folder_merge_vectors.json").read_text(encoding="utf-8"))
STRANGE = "sia1:" + "A" * 80              # sealed with the key of another Windows


def pictures(path, rows, notes=()):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as con:
        con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT) WITHOUT ROWID")
        con.execute("CREATE TABLE pics(appid INTEGER PRIMARY KEY, state INTEGER NOT NULL, size INTEGER NOT NULL, "
                    "ver TEXT NOT NULL, at INTEGER NOT NULL, q INTEGER NOT NULL)")
        con.execute("CREATE TABLE data(appid INTEGER PRIMARY KEY, body BLOB NOT NULL)")
        for appid, state, at, q, body in rows:
            con.execute("INSERT INTO pics VALUES(?,?,?,'',?,?)", (appid, state, len(body), at, q))
            if body:
                con.execute("INSERT INTO data VALUES(?,?)", (appid, body))
        if notes:
            con.execute("CREATE TABLE notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, t INTEGER NOT NULL, "
                        "places TEXT NOT NULL, author TEXT NOT NULL)")
            con.executemany("INSERT INTO notes VALUES(?,?,?,?,?)", notes)
        con.commit()


class Case(MoveCase):
    """``new`` is the old folder on the external drive, ``old`` the one of the fresh program."""

    def setUp(self):
        super().setUp()
        self.addCleanup(cache_store.close_all)
        shutil.rmtree(self.old)
        self.base = {"steam_id": ME, "language": "de", "hours_per_game": 3.0, "max_parallel": 20}

    def json(self, path, data):
        self.write(path, json.dumps(data))

    def read(self, rel, root=None):
        return json.loads((Path(root or self.new) / rel).read_text(encoding="utf-8"))

    def both(self, theirs=None, ours=None):
        self.json(self.new / "config.json", {**self.base, **(theirs or {})})
        self.json(self.old / "config.json", {"steam_id": ME, "language": "en", "hours_per_game": 26.1, **(ours or {})})

    def connect(self, chosen=None, prefer="old", then=True):
        s = settings(connect_settings=prefer)
        plan, found = merge.connect_plan(chosen or self.new, s)
        mover = fm.mover_for(plan, s)
        mover.copy(final=False)
        fm.save_journal(plan, mover, s)
        if not then:
            return plan, found
        result = fm.resume()
        self.assertIsNone(result.error, result.error)
        return result, found


class Reinstalled(Case):
    def test_everything_of_both_sides_is_there(self):
        self.both()
        self.json(self.new / "done.json", [10, 20])
        self.json(self.old / "done.json", [20, 30])
        self.json(self.new / "claimed_free.json", {"subids": [1], "activations": [5.0]})
        self.json(self.old / "claimed_free.json", {"subids": [2], "activations": [6.0]})
        self.json(self.new / "only_theirs.txt", 1)
        self.json(self.old / "own_games.json", {"7": 1.5})
        self.write(self.new / "steam_idle.log", "old line\n")
        self.write(self.old / "steam_idle.log", "new line\n")
        self.write(self.new / "savegames/620/2025.sav", "old save")
        self.write(self.old / "savegames/620/2026.sav", "new save")
        result, found = self.connect()
        self.assertEqual((found.root, found.account, found.games), (self.new, "", 2))
        self.assertEqual(self.read("done.json"), [10, 20, 30])
        self.assertEqual(self.read("claimed_free.json")["subids"], [1, 2])
        self.assertEqual(self.read("own_games.json"), {"7": 1.5})
        self.assertEqual((self.new / "steam_idle.log").read_text(), "old line\nnew line\n")
        self.assertEqual((self.new / "savegames/620/2025.sav").read_text(), "old save")
        self.assertEqual((self.new / "savegames/620/2026.sav").read_text(), "new save")
        config = self.read("config.json")
        self.assertEqual((config["language"], config["hours_per_game"], config["max_parallel"]), ("de", 3.0, 20))
        self.assertEqual((cfg.DATA_DIR, cfg.load_storage_choice(self.pointer)), (self.new, ("custom", str(self.new))))
        self.assertFalse(self.old.exists(), self.tree(self.old) if self.old.exists() else "")
        self.assertEqual(result.left, [])
        kept = Path(result.replaced[0])
        self.assertTrue(kept.name.startswith(merge.BEFORE))
        self.assertEqual(self.read("done.json", kept), [10, 20])   # the version from before

    def test_the_settings_of_this_pc_can_count_instead(self):
        self.both()
        self.connect(prefer="new")
        self.assertEqual(self.read("config.json")["hours_per_game"], 26.1)
        self.assertEqual(self.read("config.json")["max_parallel"], 20)

    def test_secrets_of_the_other_windows(self):
        mine = secret_box.seal("typed in today")
        self.both({"api_key": STRANGE, "itad_key": STRANGE}, {"api_key": mine})
        result, found = self.connect()
        self.assertEqual((found.lost, result.lost), (["itad_key"], ["itad_key"]))
        config = self.read("config.json")
        self.assertEqual(secret_box.open_value(config["api_key"]), ("typed in today", True))
        self.assertEqual(config["itad_key"], STRANGE)              # stays: a transfer pack may open it

    def test_any_folder_around_it_may_be_picked(self):
        self.both()
        self.write(self.new / "cache/x.txt", "")
        for chosen in (self.new, self.new / "cache", self.new.parent):
            with self.subTest(chosen=chosen):
                if chosen == self.new.parent:
                    shutil.move(self.old, self.top.parent / (self.top.name + "-old"))
                    self.addCleanup(shutil.rmtree, self.top.parent / (self.top.name + "-old"))
                self.assertEqual(merge.find_root(chosen), self.new)

    def test_notes_about_running_programs_of_the_old_pc_are_no_use(self):
        self.both()
        self.json(self.new / "resume.json", {"apps": [1]})
        self.json(self.new / "update_handoff_python.json", {"pid": 1})
        self.connect(then=False)
        self.json(self.old / "update_handoff_python.json", {"pid": 2})      # written while closing
        self.assertIsNone(fm.resume().error)
        self.assertFalse((self.new / "resume.json").exists())
        self.assertEqual(self.read("update_handoff_python.json"), {"pid": 2})

    def test_a_browser_login_is_never_mixed(self):
        self.both()
        self.write(self.new / "steam_login_profile/Local State", "old key")
        self.write(self.new / "steam_login_profile/Default/Cookies", "old cookies")
        self.write(self.old / "steam_login_profile/Local State", "new key")
        self.connect()
        self.assertEqual({k: v for k, v in self.tree(self.new).items() if k.startswith("steam_login")},
                         {"steam_login_profile/Local State": "new key"})

    def test_a_login_that_grows_while_we_wait(self):
        self.both()
        self.write(self.old / "steam_login_profile/Local State", "new key")
        self.connect(then=False)
        self.write(self.old / "steam_login_profile/Default/Cookies", "fresh")
        self.assertIsNone(fm.resume().error)
        self.assertEqual((self.new / "steam_login_profile/Default/Cookies").read_text(), "fresh")

    def test_a_half_written_log_backup_or_damaged_list(self):
        self.both()
        self.write(self.new / "done.json", "[1, 2")
        self.json(self.new / "done.json.bak", [1, 2])
        self.json(self.old / "done.json", [3])
        self.connect()
        self.assertEqual(self.read("done.json"), [1, 2, 3])
        self.assertFalse((self.new / "done.json.bak").exists())

    def test_folders_elsewhere_and_missing_ones(self):
        drive = self.top / "drive"
        self.both({"cache_dir": str(drive / "cache"), "savegame_dir": str(self.top / "gone")})
        cache_store.save(drive / "cache" / "prices_cache.json", {"prices": {"1": 2}})
        cache_store.close_all()
        result, found = self.connect()
        self.assertEqual(found.missing, [str(self.top / "gone")])
        self.assertEqual(self.read("config.json")["cache_dir"], str(drive / "cache"))
        self.assertEqual(self.read("config.json")["savegame_dir"], "")
        self.assertEqual(cfg.load_settings().cache_dir, str(drive / "cache"))
        self.assertIn(fm.CACHE, found.places)

    def test_not_a_folder_of_ours(self):
        self.both()
        self.json(self.top / "strange/config.json", {"steam_id": 1, "foo": 2})
        with self.assertRaises(fm.MoveError) as ctx:
            merge.connect_plan(self.top / "strange", settings())
        self.assertEqual(ctx.exception.code, fm.E_NOTHING)
        with self.assertRaises(fm.MoveError) as ctx:
            merge.connect_plan(self.old, settings())
        self.assertEqual(ctx.exception.code, fm.E_SAME)


class OtherAccount(Case):
    def test_their_lists_go_into_their_drawer(self):
        self.both({"steam_id": OTHER, "api_key": STRANGE, "excluded": [5]})
        self.json(self.new / "done.json", [10])
        self.json(self.new / "claimed_free.json", {"subids": [1]})
        self.json(self.new / f"accounts/{ME}/done.json", [99])      # we were a guest over there once
        self.json(self.old / "done.json", [30])
        for name in ("done.json", "claimed_free.json"):
            self.json(self.new / (name + ".bak"), [10])
        _result, found = self.connect()
        self.assertEqual(found.account, OTHER)
        self.assertEqual(self.read("done.json"), [30, 99])
        self.assertEqual(self.read("claimed_free.json"), {})
        self.assertEqual(self.read(f"accounts/{OTHER}/done.json"), [10])
        self.assertEqual(self.read(f"accounts/{OTHER}/claimed_free.json"), {"subids": [1]})
        self.assertEqual(self.read(f"accounts/{OTHER}/settings.json")["settings"]["api_key"], STRANGE)
        config = self.read("config.json")
        self.assertEqual((config["steam_id"], config["api_key"]), (ME, ""))
        self.assertEqual(self.read("accounts/active.json" if (self.new / "accounts/active.json").exists()
                                   else "accounts/" + merge.account_switch.INDEX_FILE), {"active": ME})
        self.assertFalse((self.new / "claimed_free.json.bak").exists())      # still held their list


class Databases(Case):
    def cache(self, root, doc, data, at):
        cache_store.save(root / "cache" / f"{doc}.json", data)
        cache_store.close_all()
        with closing(sqlite3.connect(root / "cache/steam_cache.db")) as con:
            con.execute("UPDATE doc_info SET updated_at=? WHERE doc=?", (at, doc))
            con.commit()

    def load(self, doc):
        try:
            return cache_store.load(self.new / "cache" / f"{doc}.json")
        finally:
            cache_store.close_all()

    def test_answers_are_united_and_the_newer_one_counts(self):
        self.both()
        big = {str(n): n for n in range(100)}
        self.cache(self.new, "prices_cache", {"version": 1, "prices": big}, 100)
        self.cache(self.old, "prices_cache", {"version": 1, "prices": {"5": "new", "500": 1}}, 200)
        self.cache(self.new, "beat_times", {"times": {"1": 1}}, 300)
        self.cache(self.old, "beat_times", {"times": {"1": 9, "2": 2}}, 200)
        self.cache(self.old, "steam_tags", {"tags": [1]}, 1)
        self.connect()
        self.assertEqual(self.load("prices_cache")["prices"], {**big, "5": "new", "500": 1})
        self.assertEqual(self.load("beat_times"), {"times": {"1": 1, "2": 2}})
        self.assertEqual(self.load("steam_tags"), {"tags": [1]})

    def test_a_document_of_one_account_is_never_mixed(self):
        self.both({"steam_id": OTHER})
        self.cache(self.new, "library_cache", {"steam_id": OTHER, "games": {"1": 1}}, 900)
        self.cache(self.old, "library_cache", {"steam_id": ME, "games": {"2": 2}}, 200)
        self.connect()
        self.assertEqual(self.load("library_cache"), {"steam_id": ME, "games": {"2": 2}})

    def test_a_write_ahead_log_is_played_in(self):
        """The old PC lost its power: the newest rows are only in the -wal."""
        self.both()
        self.cache(self.new, "beat_times", {"times": {"1": 1}}, 100)
        db = self.new / "cache/steam_cache.db"
        con = sqlite3.connect(db)
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("PRAGMA wal_autocheckpoint=0")
        con.execute("REPLACE INTO docs VALUES('beat_times','','times','{\"1\":1,\"7\":7}')")
        con.commit()
        wal = Path(str(db) + "-wal").read_bytes()
        body = db.read_bytes()
        con.close()
        db.write_bytes(body)
        Path(str(db) + "-wal").write_bytes(wal)
        self.cache(self.old, "beat_times", {"times": {"2": 2}}, 200)
        self.connect()
        self.assertEqual(self.load("beat_times"), {"times": {"1": 1, "2": 2, "7": 7}})

    def test_caches_from_before_the_database(self):
        self.both()
        self.json(self.new / "cache/beat_times.json", {"times": {"1": 1}})
        self.cache(self.old, "beat_times", {"times": {"2": 2}}, time.time())
        self.connect()
        self.assertEqual(self.load("beat_times"), {"times": {"1": 1, "2": 2}})

    def test_a_newer_program_wrote_it(self):
        self.both()
        self.cache(self.new, "beat_times", {"times": {}}, 1)
        with closing(sqlite3.connect(self.new / "cache/steam_cache.db")) as con:
            con.execute("UPDATE meta SET value='99' WHERE key='schema'")
            con.commit()
        with self.assertRaises(fm.MoveError) as ctx:
            merge.connect_plan(self.new, settings())
        self.assertEqual(ctx.exception.code, fm.E_NEWER)

    def test_a_damaged_database_gives_way(self):
        self.both()
        self.write(self.new / "cache/steam_cache.db", "no database at all, but long enough to look like one" * 9)
        self.cache(self.old, "beat_times", {"times": {"2": 2}}, 200)
        self.connect()
        self.assertEqual(self.load("beat_times"), {"times": {"2": 2}})

    def test_pictures(self):
        self.both()
        pictures(self.new / "cache/store_pictures.db", [(1, 1, 10, 100, b"theirs"), (2, 1, 10, 600, b"big"), (3, 0, 10, 0, b"")])
        pictures(self.old / "cache/store_pictures.db", [(1, 1, 20, 100, b"ours"), (2, 1, 20, 100, b"small"), (3, 1, 5, 1, b"found"),
                                                  (4, 1, 5, 1, b"new")], [(4, "sgdb", 5, "", "someone")])
        self.connect()
        with closing(sqlite3.connect(self.new / "cache/store_pictures.db")) as con:
            self.assertEqual(con.execute("SELECT appid, body FROM data ORDER BY appid").fetchall(),
                             [(1, b"ours"), (2, b"big"), (3, b"found"), (4, b"new")])
            self.assertEqual(con.execute("SELECT author FROM notes").fetchall(), [("someone",)])

    def test_a_folder_with_nothing_but_caches(self):
        self.both()
        (self.new / "config.json").unlink()
        self.cache(self.new, "beat_times", {"times": {"1": 1}}, 100)
        self.cache(self.old, "beat_times", {"times": {"2": 2}}, 200)
        result, found = self.connect()
        self.assertEqual(found.places, [fm.CACHE])
        self.assertEqual(cfg.DATA_DIR, self.old)                    # settings stay on this PC
        self.assertEqual(self.read("config.json", self.old)["cache_dir"], str(self.new / "cache"))
        self.assertEqual(self.load("beat_times"), {"times": {"1": 1, "2": 2}})


class Crash(Case):
    def fill_both(self):
        self.both({"steam_id": OTHER})
        self.json(self.new / "done.json", [10])
        self.json(self.old / "done.json", [30])
        self.json(self.new / "eta_stats.json", {"ach_games_done": 5, "ach_overhead_sec": 50})
        self.json(self.old / "eta_stats.json", {"ach_games_done": 2, "ach_overhead_sec": 10})
        self.write(self.new / "steam_idle.log", "old line\n")
        self.write(self.old / "steam_idle.log", "new line\n")
        cache_store.save(self.new / "cache/beat_times.json", {"times": {"1": 1}})
        cache_store.save(self.old / "cache/beat_times.json", {"times": {"2": 2}})
        cache_store.close_all()

    def outcome(self):
        tree = {k: v for k, v in self.tree_bytes().items() if merge.BEFORE not in k and ".db" not in k}
        return {k: json.loads(v) if k.endswith(".json") else v for k, v in tree.items()}

    def tree_bytes(self):
        return {p.relative_to(self.new).as_posix(): p.read_bytes() for p in self.new.rglob("*") if p.is_file()}

    def test_at_every_single_step(self):
        """The power goes at the n-th write; the next start gives the same folder as an undisturbed one."""
        class Power(BaseException):
            pass

        wanted, n = None, 0
        while True:
            for folder in (self.new, self.old, self.pointer.parent):
                shutil.rmtree(folder, ignore_errors=True)
            cfg.set_data_dir(self.old)
            cfg.set_cache_dir("")
            self.fill_both()
            self.connect(then=False)
            count = [0]
            real = os.replace

            def replace(a, b, *more, n=n, count=count):
                count[0] += 1
                if count[0] == n:
                    raise Power
                return real(a, b, *more)

            died = False
            with mock.patch("os.replace", replace):
                try:
                    self.assertIsNone(fm.resume().error)
                except Power:
                    died = True
            cache_store.close_all()
            if died:
                self.assertTrue(fm.pending() or cfg.load_storage_choice(self.pointer)[1] == str(self.new))
                result = fm.resume()
                self.assertIsNone(result and result.error)
            got = self.outcome()
            if wanted is None:
                wanted = got
                self.assertEqual(got["done.json"], [30])
                self.assertEqual(got[f"accounts/{OTHER}/done.json"], [10])
                self.assertEqual(got["eta_stats.json"], {"ach_games_done": 5, "ach_overhead_sec": 50,
                                                         "activity": {}, "free_buckets": []})
            else:
                self.assertEqual(got, wanted, f"power cut at write {n}")
            if n and not died:
                break
            n += 1
        self.assertGreater(n, 8)

    def test_a_failure_puts_the_old_folder_back(self):
        self.fill_both()
        before = {k: v for k, v in self.tree_bytes().items() if ".db" not in k}
        mine = self.tree_text(self.old)
        self.connect(then=False)
        with mock.patch.object(merge, "merge_cache", side_effect=sqlite3.OperationalError("disk full")):
            result = fm.resume()
        self.assertEqual(result.error.code, fm.E_WRITE)
        after = {k: v for k, v in self.tree_bytes().items() if ".db" not in k}
        self.assertEqual(after, before)
        self.assertEqual(self.tree_text(self.old), mine)
        self.assertEqual(cfg.DATA_DIR, self.old)

    def tree_text(self, root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file() and ".db" not in p.name}


class Rules(unittest.TestCase):
    """The same table is checked by the Flutter app."""

    def test_vectors(self):
        for case in VECTORS["json"]:
            with self.subTest(case["why"]):
                name, a, b, newer = case["file"], case["theirs"], case["ours"], case["newer"]
                got = merge.merge_json(name, a, b, newer)
                self.assertEqual(got, case["both"])
                self.assertEqual(merge.merge_json(name, got, b, newer), got)        # twice changes nothing

    def test_settings(self):
        for case in VECTORS["settings"]:
            with self.subTest(case["why"]):
                got, lost = merge.merge_config(case["theirs"], case["ours"], case["prefer"], defaults=case["defaults"],
                                               opens=lambda v: not str(v).startswith("sealed"))
                self.assertEqual((got, lost), (case["both"], case["lost"]))

    def test_every_data_file_has_a_rule_or_is_a_plain_map(self):
        """A new list in the data folder needs a thought: does the default rule (united maps) fit?"""
        source = (ROOT / "src/steam_idle/folder_move.py").read_text(encoding="utf-8")
        names = set(re.findall(r"\b([a-z_]+)\\?\.json", source)) - {"config", "location"}
        self.assertTrue(names)
        for name in ("done", "achievements_done", "claimed_free"):
            self.assertIn(name + ".json", merge.JSON_RULES)


if __name__ == "__main__":
    unittest.main()
