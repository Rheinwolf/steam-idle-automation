"""v3.0.3: which list a view begins with."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import list_start as ls  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.freepackages import STATUS_TABS  # noqa: E402
from steam_idle.i18n import TEXTS  # noqa: E402
from steam_idle.i18n import area  # noqa: E402
from steam_idle.progress import ACH_TABS, PT_TABS  # noqa: E402

LANGS, _ROWS = (area("list_start").LANGS, area("list_start").rows)


class ListStartTests(unittest.TestCase):
    def test_everything_begins_with_all(self) -> None:
        self.assertEqual({v: ls.tab(Settings(), v) for v in ls.VIEWS}, dict.fromkeys(ls.VIEWS, "all"))
        self.assertTrue(ls.every_time(Settings()))

    def test_one_setting_for_all_views(self) -> None:
        s = Settings(list_start_tab="open")
        self.assertEqual([ls.tab(s, v) for v in ls.VIEWS], ["open", "open", "waiting"])
        s.list_start_tab = "done"
        self.assertEqual([ls.tab(s, v) for v in ls.VIEWS], ["done", "done", "claimed"])

    def test_a_view_can_differ(self) -> None:
        s = Settings(list_start_tab="open", list_start_achievements="checked", list_start_free="all")
        self.assertEqual([ls.tab(s, v) for v in ls.VIEWS], ["open", "checked", "all"])

    def test_every_name_is_a_tab(self) -> None:
        for view, tabs in (("playtime", PT_TABS), ("achievements", ACH_TABS), ("free", STATUS_TABS)):
            for name in ls.VIEW_TABS[view]:
                self.assertIn(ls.tab({f"list_start_{view}": name}, view), tabs)

    def test_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(list_start_tab="open", list_start_when="start"), path)
            got = load_settings(path)
            self.assertEqual((got.list_start_tab, got.list_start_when), ("open", "start"))
            path.write_text('{"list_start_tab": "x", "list_start_playtime": "checked", "list_start_when": 3}', encoding="utf-8")
            self.assertEqual(ls.options_from(load_settings(path)), ls.DEFAULTS)

    def test_the_phone(self) -> None:
        self.assertEqual(ls.for_phone(Settings(list_start_tab="skipped")),
                         {"playtime": "all", "achievements": "skipped", "free": "skipped"})

    def test_texts(self) -> None:
        for key, row in _ROWS.items():
            self.assertEqual(len(row), len(LANGS), key)
            self.assertTrue(all(x.strip() for x in row), key)
            self.assertTrue(all(key in TEXTS[lang] for lang in LANGS), key)


if __name__ == "__main__":
    unittest.main()
