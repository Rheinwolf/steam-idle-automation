"""v4.4.5: how much of the Steam catalog lies in memory – both ways must answer the same."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import cache_store, catalog, catalog_part as cp, config as cfg, i18n_memory  # noqa: E402
from steam_idle import store_search as ss  # noqa: E402


def settings(mode: str, gb: int = cp.DEFAULT_AUTO_GB, entries: int = cp.DEFAULT_ENTRIES) -> SimpleNamespace:
    return SimpleNamespace(catalog_memory=mode, catalog_memory_auto_gb=gb, catalog_memory_entries=entries)


def app(n: int) -> dict:
    out = {"name": f"Game {n}" + (" \"quoted\" Ä" if n % 7 == 0 else ""), "modified": 1_700_000_000 + n}
    if n % 3:
        out["ach"] = n % 50
    if n % 5:
        out.update(at=1_760_000_000 + n % 9, kind=n % 3, price=0 if n % 4 == 0 else 100 * (n % 30), pkg=n * 10,
                   free=n % 11 == 0, soon=False, dv=catalog.DETAILS_VERSION, tags=[n % 13, 19])
    return out


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / catalog.FILE_NAME
        self.addCleanup(self.dir.cleanup)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(cp.configure, settings(cp.AUTO))

    def write(self, count: int = 3000) -> None:
        cache_store.save(self.path, {"synced_at": 5.0, "complete": True, "resume_appid": 0,
                                     "apps": {str(n): app(n) for n in range(1, count + 1)}})

    def read(self, mode: str, **kw) -> catalog.SteamCatalog:
        cp.configure(settings(mode, **kw))
        return catalog.SteamCatalog(self.path)

    def stored(self) -> dict:
        return cache_store.load(self.path, {})["apps"]


class ChoiceTest(unittest.TestCase):
    def tearDown(self) -> None:
        cp.configure(settings(cp.AUTO))

    def test_auto_looks_at_the_size(self) -> None:
        for gb, whole in ((0, False), (16, False), (23, False), (24, True), (64, True)):
            self.assertEqual(cp.keeps_everything(cp.AUTO, 24, gb), whole, gb)
        self.assertTrue(cp.keeps_everything(cp.FULL, 24, 4))
        self.assertFalse(cp.keeps_everything(cp.PART, 24, 128))

    def test_nonsense_in_the_settings(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "config.json"
            path.write_text(json.dumps({"catalog_memory": "all", "catalog_memory_auto_gb": "x",
                                        "catalog_memory_entries": -4}), encoding="utf-8")
            got = cfg.load_settings(path)
        self.assertEqual((got.catalog_memory, got.catalog_memory_auto_gb, got.catalog_memory_entries),
                         (cp.AUTO, cp.DEFAULT_AUTO_GB, cp.MIN_ENTRIES))

    def test_this_computer(self) -> None:
        self.assertGreater(cp.installed_gb(), 0)

    def test_texts_in_every_language(self) -> None:
        self.assertEqual(len(i18n_memory.TEXTS), 17)
        for key, row in i18n_memory._ROWS.items():
            self.assertEqual(len(row), 17, key)
            for text in row:
                self.assertEqual("{gb}" in text and "{mode}" in text, key == "cmem_now", text)


class SameAnswersTest(Base):
    def test_both_ways(self) -> None:
        self.write()
        full, part = self.read(cp.FULL), self.read(cp.PART, entries=500)
        self.assertIsInstance(part.apps, cp.DiskApps)
        self.assertIsInstance(full.apps, dict)
        now = 1_760_050_000.0
        for name, args in (("achievement_totals", ()), ("known_counts", ()), ("needs_counts", ()),
                           ("needs_details", (now,)), ("profile_candidates", ())):
            self.assertEqual(getattr(full, name)(*args), getattr(part, name)(*args), name)
        self.assertEqual(catalog.stats(full), catalog.stats(part))
        self.assertEqual(catalog.free_candidates(full, {0, 1, 2}), catalog.free_candidates(part, {0, 1, 2}))
        self.assertEqual((full.synced_at, full.complete, len(full.apps)), (part.synced_at, part.complete, len(part.apps)))
        self.assertEqual(dict(full.apps), dict(part.apps.items()))
        self.assertEqual(full.apps[77], part.apps[77])
        self.assertEqual(cp.pick(full.apps, (1, 7, 99999)), cp.pick(part.apps, (1, 7, 99999)))
        for query in (ss.Query(text="game 12"), ss.Query(text='"quoted" ä'), ss.Query(text="")):
            self.assertEqual([h.appid for h in ss.search(full, query).hits], [h.appid for h in ss.search(part, query).hits])

    def test_only_the_last_used_stay(self) -> None:
        self.write(1500)
        part = self.read(cp.PART, entries=500)
        for appid in range(1, 1201):
            part.apps[appid]
        self.assertEqual(len(part.apps._recent), 500)
        self.assertIn(1200, part.apps._recent)
        self.assertNotIn(1, part.apps._recent)

    def test_small_or_missing_files(self) -> None:
        self.assertEqual(len(self.read(cp.PART).apps), 0)
        self.write(3)
        for mode in (cp.FULL, cp.PART):
            self.assertEqual(self.read(mode).apps[2].name, "Game 2")

    def test_only_in_ram(self) -> None:
        cache_store.set_memory_only(True)
        self.addCleanup(cache_store.set_memory_only, False)
        self.write(2500)
        self.assertEqual(self.read(cp.PART).apps[2400].name, "Game 2400")


class SaveTest(Base):
    def test_only_what_changed_is_written(self) -> None:
        for mode in (cp.FULL, cp.PART):
            with self.subTest(mode):
                self.write()
                before = self.stored()
                cat = self.read(mode)
                cat.set_details(10, {"success": 1, "type": 0, "is_free": True}, 1_760_100_000.0)
                self.assertEqual(cat._touched, {10})
                cat.save()
                self.assertEqual(cat._touched, set())
                after = self.stored()
                self.assertEqual({a for a in after if after[a] != before[a]}, {"10"})
                self.assertEqual(self.read(mode).apps[10], cat.apps[10])

    def test_a_deleted_catalog_is_not_written_back(self) -> None:
        self.write()
        cat = self.read(cp.PART)
        cat.set_details(1, {"success": 1, "type": 0, "is_free": True}, 1.0)
        cat.detach()
        cat.save(force=True)
        self.assertEqual(self.stored()["1"], app(1))

    def test_changed_the_way(self) -> None:
        self.write(10)
        cat = self.read(cp.FULL)
        self.assertTrue(cat.fits_memory())
        cp.configure(settings(cp.PART, entries=700))
        self.assertFalse(cat.fits_memory())
        cat = catalog.SteamCatalog(self.path)
        self.assertTrue(cat.fits_memory())
        cp.configure(settings(cp.PART, entries=800))
        self.assertFalse(cat.fits_memory())


class ChangeWhileRunningTest(Base):
    """The choice counts at once, but never in the middle of an update."""

    def window(self) -> SimpleNamespace:
        from steam_idle.catalog_memory_ui import CatalogMemoryMixin
        win = SimpleNamespace(settings=settings(cp.PART), _catalog=self.read(cp.FULL), _catalog_running=False,
                              _catalog_loader=None, loads=[], _refresh_profile_status=None)
        win._load_catalog_async = win.loads.append
        win.apply = lambda: CatalogMemoryMixin._cmem_apply(win)
        return win

    def test_classic_window(self) -> None:
        self.write()
        win = self.window()
        old = win._catalog
        old.set_details(1, {"success": 1, "type": 0, "is_free": True}, 1_760_100_000.0)
        win._catalog_running = True
        win.apply()
        self.assertIs(win._catalog, old)
        win._catalog_running = False
        win.apply()
        self.assertIsNone(win._catalog)
        self.assertEqual(len(win.loads), 1)
        self.assertTrue(self.stored()["1"]["free"])      # what was open is saved first
        win._catalog = catalog.SteamCatalog(self.path)
        win.apply()
        self.assertEqual(len(win.loads), 1)              # fits: not read again

    def test_a_catalog_that_could_not_be_read_is_not_read_forever(self) -> None:
        cp.configure(settings(cp.PART))
        broken = catalog.SteamCatalog(None)
        broken.path = self.path
        self.assertTrue(broken.fits_memory())


class StoreTest(Base):
    def test_pages(self) -> None:
        self.write(2 * cache_store.PAGE_ROWS + 1)
        rows = dict(cache_store.iter_map(self.path, "apps"))
        self.assertEqual(len(rows), 2 * cache_store.PAGE_ROWS + 1)
        head, apps = cache_store.load_map(self.path, "apps", lambda v: v if v["modified"] % 2 else None, key_of=int)
        self.assertEqual(head["synced_at"], 5.0)
        self.assertEqual(len(apps), cache_store.PAGE_ROWS + (1_700_000_001 % 2))

    def test_the_old_json_file(self) -> None:
        self.path.write_text(json.dumps({"synced_at": 1, "apps": {"3": app(3)}}), encoding="utf-8")
        self.assertEqual(self.read(cp.PART).apps[3].name, "Game 3")

    def test_big_documents_leave_no_copy_in_memory(self) -> None:
        self.write(cache_store.KEEP_ROWS + 10)
        self.assertFalse([k for k, v in cache_store._rows.items() if len(v) > cache_store.KEEP_ROWS])


class WorkerTest(unittest.TestCase):
    def test_a_game_process_leaves_the_settings_out(self) -> None:
        """One process per game, up to 32 of them: each module they load counts 32 times."""
        code = ("import sys; sys.path.insert(0, sys.argv[1]); import steam_idle.worker; "
                "print([m for m in ('steam_idle.config', 'steam_idle.catalog') if m in sys.modules])")
        out = subprocess.run([sys.executable, "-c", code, str(ROOT / "src")], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.stdout.strip(), "[]", out.stderr)


if __name__ == "__main__":
    unittest.main()
