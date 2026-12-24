"""v4.2.6: moving the folders of the program – no file may ever get lost."""
import json
import os
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg, folder_desk as fd, folder_move as fm, handoff  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

SPIC = "store_pictures.db"


def settings(**more):
    base = {"cache_dir": "", "spic_folder": "", "spic_place": "", "savegame_dir": "", "shots_backup_dir": "",
            "log_dir": "", "move_compare": "content", "move_originals": "delete"}
    return SimpleNamespace(**{**base, **more})


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.top = Path(os.path.realpath(tmp.name))
        self.old, self.new, self.std = self.top / "old", self.top / "new", self.top / "Documents" / cfg.APP_NAME
        self.pointer = self.top / "pointer" / "location.json"
        real = cfg.resolve_data_dir

        def resolve(mode=None, custom_dir="", **_kw):
            if mode is None:
                mode, custom_dir = cfg.load_storage_choice(self.pointer)
            return {"documents": self.std, "appdata": self.top / "AppData", "local": self.top / "exe" / "data"
                    }.get(mode) or real(mode=mode, custom_dir=custom_dir)

        save = cfg.save_storage_choice
        for name, value in (("location_pointer_file", lambda *a, **k: self.pointer), ("resolve_data_dir", resolve),
                            ("save_storage_choice", lambda m, c="": save(m, c, self.pointer))):
            patch = mock.patch.object(cfg, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        patch = mock.patch.object(fm, "SPARE", 0)
        patch.start()
        self.addCleanup(patch.stop)
        before = (cfg.DATA_DIR, cfg._custom_cache_dir, cfg._custom_log_dir)
        self.addCleanup(lambda: (cfg.set_cache_dir(before[1]), cfg.set_log_dir(before[2]),
                                 cfg.set_data_dir(before[0])))
        cfg.set_cache_dir("")
        cfg.set_log_dir("")
        cfg.set_data_dir(self.old)
        self.fill(self.old)

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def fill(self, root, mark="mine"):
        for rel in ("config.json", "config.json.bak", "done.json", "eta_stats.json", "remote_tls_key.pem",
                    "play_history_2026.json", "accounts/a/config.json",
                    "steam_login_profile/Default/deep/er/Cookies", "steam_idle.log", "steam_idle.log.1", "cache/steam_cache.db", "cache/family.json", "cache/cover_cache/620.jpg",
                    "savegames/620/2026-name.sav", "savegames/editor/1.bak", "screenshots/screenshots-2026.zip"):
            self.write(root / rel, json.dumps({"mark": mark, "rel": rel}))

    def tree(self, root):
        return {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in root.rglob("*") if p.is_file()}

    def start(self, targets, s=None, conflict="", **more):
        """What the window does: plan, copy ahead, write the journal."""
        s = s or settings()
        plan = fm.make_plan(targets, s)
        if conflict:
            plan.answer(conflict)
        mover = fm.mover_for(plan, s, **more)
        mover.copy(final=False)
        fm.save_journal(plan, mover, s)
        return plan, mover


class DataFolder(Case):
    def test_everything_arrives_and_only_then_the_originals_go(self):
        before = self.tree(self.old)
        plan, _mover = self.start({fm.DATA: str(self.new)})
        self.assertTrue(plan.restart)
        self.assertEqual(self.tree(self.old), before)               # nothing gone before the restart
        self.assertEqual(cfg.DATA_DIR, self.old)
        result = fm.resume()
        self.assertIsNone(result.error)
        self.assertEqual(self.tree(self.new), before)
        self.assertFalse(self.old.exists())
        self.assertEqual((cfg.DATA_DIR, cfg.CACHE_DIR), (self.new, self.new / "cache"))
        self.assertEqual(cfg.load_storage_choice(self.pointer), ("custom", str(self.new)))
        self.assertEqual((result.files, result.left, result.both), (len(before), [], []))
        self.assertIsNone(fm.resume())                              # done once, not again

    def test_the_bar_moves_all_the_time(self):
        """v4.5.6: it stood at 0 % while thousands of old files were deleted."""
        for n in range(30):
            self.write(self.old / f"cache/cover_cache/{n + 1000}.jpg", "small")
        self.write(self.old / "cache/steam_cache.db", "x" * (3 * fm.CHUNK))
        (self.old / "steam_login_profile/Default/never a file/in here").mkdir(parents=True)
        for compare in fm.COMPARE:
            with self.subTest(compare=compare):
                seen = []
                mover = fm.Mover([fm.Step(fm.CACHE, self.old / "cache", self.top / compare)], compare=compare,
                                 originals="keep", report=lambda p: seen.append(p.share))
                mover.copy()
                self.assertEqual((seen, seen[-1]), (sorted(seen), 1.0))
                self.assertGreater(len(set(seen)), 32)            # small files count, the comparison too
        self.start({fm.DATA: str(self.new)})
        seen = []
        result = fm.resume(report=lambda p: seen.append((p.phase, p.share, fd.progress_text(Translator("en"), p))))
        self.assertIsNone(result.error)
        gone = [(share, text) for phase, share, text in seen if phase == "delete"]
        self.assertEqual([s for s, _t in gone], sorted(s for s, _t in gone))
        self.assertEqual((gone[-1][0], len(set(gone))), (1.0, len(gone)))
        self.assertTrue(all("Deleting the old files" in text for _s, text in gone))
        self.assertFalse(self.old.exists())                       # not even the empty folders of the browser

    def test_standard_brings_it_back(self):
        before = self.tree(self.old)
        self.start({fm.DATA: fm.STANDARD})
        self.assertIsNone(fm.resume().error)
        self.assertEqual(self.tree(self.std), before)
        self.assertEqual(cfg.load_storage_choice(self.pointer), ("documents", ""))
        self.assertTrue(fm.is_default(fm.DATA, settings()))
        with self.assertRaises(fm.MoveError) as seen:
            fm.make_plan({fm.DATA: fm.STANDARD}, settings())
        self.assertEqual(seen.exception.code, fm.E_SAME)

    def test_changes_between_copy_and_restart_come_along(self):
        self.start({fm.DATA: str(self.new)})
        self.write(self.old / "done.json", '{"newer": 1}')
        self.write(self.old / "update_handoff_python.json", '{"jobs": []}')
        (self.old / "savegames/620/2026-name.sav").unlink()
        self.assertIsNone(fm.resume().error)
        self.assertEqual((self.new / "done.json").read_text(), '{"newer": 1}')
        self.assertTrue(handoff.app_handoff_file(self.new, "python").is_file())
        self.assertFalse((self.new / "savegames/620/2026-name.sav").exists())    # deleted stays deleted

    def test_unknown_files_and_links_stay(self):
        self.write(self.old / "my holiday.txt", "x")
        self.write(self.top / "secret.txt", "x")
        os.symlink(self.top / "secret.txt", self.old / "accounts" / "link.json")
        self.start({fm.DATA: str(self.new)})
        fm.resume()
        self.assertTrue((self.old / "my holiday.txt").is_file())
        self.assertFalse((self.new / "my holiday.txt").exists())
        self.assertFalse((self.new / "accounts" / "link.json").exists())

    def test_a_damaged_copy_keeps_the_old_place(self):
        before = self.tree(self.old)
        self.start({fm.DATA: str(self.new)})
        self.write(self.old / "done.json", '{"newer": 1}')
        before["done.json"] = '{"newer": 1}'
        with mock.patch.object(fm.Mover, "_digest", return_value="other"):
            result = fm.resume()
        self.assertEqual(result.error.code, fm.E_DIFFERENT)
        self.assertEqual(self.tree(self.old), before)
        self.assertEqual(self.tree(self.new), {})
        self.assertEqual(cfg.DATA_DIR, self.old)
        self.assertFalse(self.pointer.exists())
        self.assertFalse(fm.pending())

    def test_crash_before_the_switch_goes_on_at_the_next_start(self):
        before = self.tree(self.old)
        self.start({fm.DATA: str(self.new)})
        with mock.patch.object(cfg, "save_storage_choice", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                fm.resume()
        self.assertEqual(self.tree(self.old), before)
        self.assertIsNone(fm.resume().error)
        self.assertEqual(self.tree(self.new), before)

    def test_crash_right_after_the_switch_loses_nothing(self):
        before = self.tree(self.old)
        self.start({fm.DATA: str(self.new)})
        with mock.patch.object(fm, "drop_journal", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                fm.resume()
        cfg.set_data_dir(cfg.resolve_data_dir())                    # the next start reads the new place
        self.assertIsNone(fm.resume())
        self.assertEqual(self.tree(self.new), before)
        self.assertEqual(self.tree(self.old), before)

    def test_adopt_uses_what_lies_there(self):
        self.fill(self.new, "from before the reinstall")
        theirs = self.tree(self.new)
        plan = fm.make_plan({fm.DATA: str(self.new)}, settings())
        self.assertEqual(plan.taken(), [fm.DATA, fm.CACHE])
        with self.assertRaises(ValueError):                         # never without an answer
            fm.mover_for(plan, settings())
        mine = self.tree(self.old)
        self.start({fm.DATA: str(self.new)}, conflict=fm.ADOPT)
        self.write(self.old / "update_handoff_python.json", "{}")
        result = fm.resume()
        self.assertIn(fm.DATA, result.adopted)
        self.assertEqual(self.tree(self.new), {**theirs, "update_handoff_python.json": "{}"})
        self.assertEqual(self.tree(self.old), mine)

    def test_replace_sets_the_other_files_aside(self):
        self.fill(self.new, "other")
        self.write(self.new / "cache/steam_cache.db-wal", "of the other database")
        self.write(self.new / "wishlist_alerts.json", "only there")
        theirs, mine = self.tree(self.new), self.tree(self.old)
        self.start({fm.DATA: str(self.new)}, conflict=fm.REPLACE)
        result = fm.resume()
        self.assertIsNone(result.error)
        now = self.tree(self.new)
        self.assertEqual({k: v for k, v in now.items() if fm.REPLACED not in k}, mine)
        aside = sorted(re.sub(r"_replaced [^/]+/", "", k) for k in now if fm.REPLACED in k)
        self.assertEqual(aside, sorted(theirs))
        self.assertTrue(result.replaced)

    def test_a_failed_replace_puts_everything_back(self):
        self.fill(self.new, "other")
        theirs, mine = self.tree(self.new), self.tree(self.old)
        self.start({fm.DATA: str(self.new)}, conflict=fm.REPLACE)
        with mock.patch.object(cfg, "save_storage_choice", side_effect=OSError("no")):
            self.assertEqual(fm.resume().error.code, fm.E_WRITE)
        self.assertEqual((self.tree(self.new), self.tree(self.old)), (theirs, mine))

    def test_keep_the_originals(self):
        mine = self.tree(self.old)
        self.start({fm.DATA: str(self.new)}, settings(move_originals="keep"))
        fm.resume()
        self.assertEqual((self.tree(self.old), self.tree(self.new)), (mine, mine))

    def test_an_own_cache_folder_stays_where_it_is(self):
        own = self.top / "fast"
        self.write(own / "steam_cache.db", "x")
        cfg.set_cache_dir(str(own))
        plan = fm.make_plan({fm.DATA: str(self.new)}, settings(cache_dir=str(own)))
        self.assertNotIn(fm.CACHE, [s.place for s in plan.steps])
        self.assertEqual(plan.changes, {})

    def test_all_in_one_folder(self):
        own = self.top / "fast"
        self.write(own / "steam_cache.db", "x")
        cfg.set_cache_dir(str(own))
        self.write(self.old / "config.json", json.dumps({"cache_dir": str(own)}))
        s = settings(cache_dir=str(own))
        self.start({fm.DATA: str(self.new), **{p: fm.STANDARD for p in fm.PLACES[1:]}}, s)
        self.assertIsNone(fm.resume().error)
        self.assertEqual((self.new / "cache/steam_cache.db").read_text(), "x")
        self.assertEqual(json.loads((self.new / "config.json").read_text())["cache_dir"], "")
        self.assertFalse(own.exists())

    def test_journal_of_other_folders_is_ignored(self):
        self.start({fm.DATA: str(self.new)})
        cfg.set_data_dir(self.top / "third")
        self.assertIsNone(fm.resume())
        self.assertFalse(fm.pending())
        self.assertTrue((self.old / "config.json").is_file())


class Caches(Case):
    def test_cache_and_pictures_with_a_real_database(self):
        db = self.old / "cache" / "steam_cache.db"
        db.unlink()
        con = sqlite3.connect(db)
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("CREATE TABLE t (n)")
        con.executemany("INSERT INTO t VALUES (?)", [(i,) for i in range(5000)])
        con.commit()
        self.write(self.old / "cache" / SPIC, "pictures")
        self.write(self.new / "steam_cache.db-wal", "a stray log of another database")
        self.start({fm.CACHE: str(self.new)}, settings(spic_place=str(self.old / "cache")))
        con.execute("INSERT INTO t VALUES (5000)")
        con.commit()
        con.close()
        self.write(self.old / "config.json", json.dumps({"spic_place": str(self.old / "cache"), "language": "de"}))
        result = fm.resume()
        self.assertIsNone(result.error)
        con = sqlite3.connect(self.new / "steam_cache.db")
        self.assertEqual(con.execute("SELECT count(*), max(n) FROM t").fetchone(), (5001, 5000))
        self.assertEqual(con.execute("PRAGMA integrity_check").fetchone(), ("ok",))
        con.close()
        config = json.loads((self.old / "config.json").read_text())
        self.assertEqual(config, {"cache_dir": str(self.new), "spic_place": str(self.new), "language": "de"})
        self.assertTrue((self.new / SPIC).is_file())
        self.assertFalse((self.old / "cache").exists())
        self.assertTrue((self.old / "done.json").is_file())

    def test_failed_cache_move_keeps_the_setting(self):
        self.start({fm.CACHE: str(self.new)})
        with mock.patch.object(fm, "_change_settings", side_effect=OSError("no")):
            self.assertEqual(fm.resume().error.code, fm.E_WRITE)
        self.assertTrue((self.old / "cache/steam_cache.db").is_file())
        self.assertNotIn("cache_dir", json.loads((self.old / "config.json").read_text()))

    def test_adopt_a_cache(self):
        self.write(self.new / "steam_cache.db", "from before")
        self.start({fm.CACHE: str(self.new)}, conflict=fm.ADOPT)
        self.assertEqual(fm.resume().adopted, [fm.CACHE])
        self.assertEqual((self.new / "steam_cache.db").read_text(), "from before")
        self.assertEqual(json.loads((self.old / "config.json").read_text())["cache_dir"], str(self.new))


class WhileRunning(Case):
    def test_backups_and_log(self):
        s, saved = settings(), []
        plan = fm.make_plan({fm.SAVES: str(self.new / "s"), fm.SHOTS: str(self.new / "p"),
                             fm.LOGS: str(self.new / "l")}, s)
        self.assertFalse(plan.restart)
        mover = fm.mover_for(plan, s)
        mover.copy(final=False)
        self.write(self.old / "steam_idle.log", "one more line")
        result = fm.finish_now(plan, mover, s, saved.append)
        self.assertEqual((s.savegame_dir, s.shots_backup_dir, s.log_dir, len(saved)),
                         (str(self.new / "s"), str(self.new / "p"), str(self.new / "l"), 1))
        self.assertEqual(cfg.LOG_FILE, self.new / "l" / "steam_idle.log")
        self.assertEqual((self.new / "l" / "steam_idle.log").read_text(), "one more line")
        self.assertEqual(fm.nearest(fm.SAVES, s), self.new / "s")
        self.assertTrue((self.new / "s/620/2026-name.sav").is_file())
        self.assertFalse((self.old / "savegames").exists())
        self.assertFalse((self.old / "steam_idle.log.1").exists())
        self.assertEqual(result.left, [])
        back = fm.make_plan({p: fm.STANDARD for p in (fm.SAVES, fm.SHOTS, fm.LOGS)}, s)
        fm.finish_now(back, fm.mover_for(back, s), s, saved.append)
        self.assertEqual((s.savegame_dir, s.log_dir), ("", ""))
        self.assertTrue((self.old / "savegames/620/2026-name.sav").is_file())

    def test_a_backup_of_the_same_name_is_kept_on_both_sides(self):
        self.write(self.new / "620/2026-name.sav", "another one")
        self.write(self.new / "editor/1.bak", (self.old / "savegames/editor/1.bak").read_text())
        s = settings()
        plan = fm.make_plan({fm.SAVES: str(self.new)}, s)
        result = fm.finish_now(plan, fm.mover_for(plan, s), s, lambda _s: None)
        self.assertEqual((self.new / "620/2026-name.sav").read_text(), "another one")
        self.assertEqual(result.both, [str(self.old / "savegames/620/2026-name.sav")])
        self.assertTrue((self.old / "savegames/620/2026-name.sav").is_file())
        self.assertFalse((self.old / "savegames/editor").exists())      # the same content: one is enough

    def test_settings_that_cannot_be_saved_undo_the_move(self):
        s = settings()
        plan = fm.make_plan({fm.SAVES: str(self.new)}, s)
        with self.assertRaises(fm.MoveError):
            fm.finish_now(plan, fm.mover_for(plan, s), s, mock.Mock(side_effect=OSError("full")))
        self.assertEqual(s.savegame_dir, "")
        self.assertEqual(self.tree(self.new), {})
        self.assertTrue((self.old / "savegames/620/2026-name.sav").is_file())

    def test_cancel(self):
        plan = fm.make_plan({fm.DATA: str(self.new)}, settings())
        before = self.tree(self.old)
        mover = fm.mover_for(plan, settings(), report=lambda p: p.files >= 3 and mover.cancel.set())
        with self.assertRaises(fm.MoveError) as seen:
            mover.copy(final=False)
        self.assertEqual(seen.exception.code, fm.E_CANCEL)
        mover.undo()
        self.assertEqual((self.tree(self.new), self.tree(self.old)), ({}, before))

    def test_a_file_that_is_written_all_the_time(self):
        plan = fm.make_plan({fm.LOGS: str(self.new)}, settings())
        n = iter(range(1, 10 ** 6))
        real = fm._signature
        with mock.patch.object(fm, "_signature",
                               lambda p: (real(p)[0], next(n)) if str(p).endswith("idle.log") else real(p)):
            fm.mover_for(plan, settings()).copy(final=False)            # left for later
            with self.assertRaises(fm.MoveError) as seen:
                fm.mover_for(plan, settings()).copy()
        self.assertEqual(seen.exception.code, fm.E_BUSY)

    def test_an_original_that_changed_after_the_comparison_is_not_deleted(self):
        plan = fm.make_plan({fm.SAVES: str(self.new)}, settings())
        mover = fm.mover_for(plan, settings())
        mover.copy()
        self.write(self.old / "savegames/620/2026-name.sav", "newer")
        self.assertEqual(mover.clean(), [str(self.old / "savegames/620/2026-name.sav")])


class Rules(Case):
    def refused(self, targets, s=None):
        with self.assertRaises(fm.MoveError) as seen:
            fm.make_plan(targets, s or settings())
        return seen.exception.code

    def test_folders_that_are_refused(self):
        self.assertEqual(self.refused({fm.DATA: "relative/path"}), fm.E_REFUSED)
        if os.name != "nt":
            self.assertEqual(self.refused({fm.CACHE: "/etc/sia"}), fm.E_REFUSED)
        self.assertEqual(self.refused({fm.DATA: str(self.old / "accounts" / "x")}), fm.E_INSIDE)
        self.assertEqual(self.refused({fm.SAVES: str(self.old / "savegames" / "620")}), fm.E_INSIDE)
        self.assertEqual(self.refused({fm.CACHE: str(self.old / "cache")}), fm.E_SAME)

    def test_no_room(self):
        plan = fm.make_plan({fm.DATA: str(self.new)}, settings())
        with mock.patch.object(fm, "free_bytes", return_value=5), self.assertRaises(fm.MoveError) as seen:
            fm.mover_for(plan, settings()).copy(final=False)
        self.assertEqual(seen.exception.code, fm.E_SPACE)
        self.assertGreater(int(seen.exception.detail), 0)

    def test_foreign_folder_gets_a_folder_of_its_own(self):
        self.write(self.top / "Games" / "readme.txt", "x")
        self.assertEqual(fm.suggest(fm.DATA, self.top / "Games"), self.top / "Games" / cfg.APP_NAME)
        self.assertEqual(fm.suggest(fm.CACHE, self.top / "Games"), self.top / "Games" / cfg.APP_NAME / "cache")
        self.assertEqual(fm.suggest(fm.DATA, self.old), self.old)
        self.assertEqual(fm.suggest(fm.CACHE, self.top / "empty"), self.top / "empty")

    def test_cloud_folders(self):
        self.assertTrue(fm.in_cloud(r"F:\Proton Drive\My files\x"))
        self.assertTrue(fm.in_cloud("/home/a/Dropbox/x"))
        self.assertFalse(fm.in_cloud(r"F:\Steam\cache"))

    def test_every_data_file_of_the_program_is_known(self):
        """A new file in the data folder must be added to folder_move, or it is left behind."""
        names = set()
        for file in (ROOT / "src" / "steam_idle").rglob("*.py"):
            text = file.read_text(encoding="utf-8")
            names |= set(re.findall(r"(?:DATA_DIR|data_dir\(?\)?|self\.data_dir)\s*/\s*\"([\w.]+)\"", text))
        self.assertGreater(len(names), 8)
        known = {*fm._DATA_DIRS, "cache", "savegames", "screenshots", "steam_idle.log", "free_cache.json"}
        unknown = {n for n in names if n not in known and not fm._DATA_FILE.fullmatch(n)}
        self.assertEqual(unknown, set())


if __name__ == "__main__":
    unittest.main()
