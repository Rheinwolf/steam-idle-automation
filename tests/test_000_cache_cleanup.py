"""v3.7.4: steam_cache.db stays open between calls (one SQLite connection per cache
folder). Windows cannot delete an open file, so a TemporaryDirectory that held a
cache folder failed to clean up with WinError 32. This module is discovered first
(test_000…) and makes every shutil.rmtree close the cache connections beforehand,
the same thing the app does before it removes or moves a cache folder."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store

_original_rmtree = getattr(shutil.rmtree, "_sia_original", shutil.rmtree)


def _rmtree_closing_caches(path, *args, **kwargs):
    cache_store.close_all()
    return _original_rmtree(path, *args, **kwargs)


_rmtree_closing_caches._sia_original = _original_rmtree
_rmtree_closing_caches.avoids_symlink_attacks = getattr(_original_rmtree, "avoids_symlink_attacks", False)
shutil.rmtree = _rmtree_closing_caches


class CacheCleanupTest(unittest.TestCase):
    def test_temporary_cache_folder_can_be_removed(self):
        tmp = tempfile.TemporaryDirectory()
        cache_store.save(Path(tmp.name) / "free_cache.json", {"a": 1})
        self.assertTrue(cache_store.db_path(tmp.name).exists())
        tmp.cleanup()  # Windows: WinError 32 without the patch above
        self.assertFalse(Path(tmp.name).exists())


if __name__ == "__main__":
    unittest.main()
