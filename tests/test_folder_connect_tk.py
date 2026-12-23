"""v4.5.8: "Connect an existing folder" in the classic window, and its words in every language."""
import os
import re
import sys
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import folder_desk as fd, folder_merge as merge, folder_move as fm, i18n_folders, secret_box  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from test_folder_move import Case, settings  # noqa: E402


class Words(unittest.TestCase):
    def test_same_placeholders_in_every_language(self):
        for key in i18n_folders.KEYS:
            want = set(re.findall(r"\{\w+\}", TEXTS["en"][key]))
            for lang in TEXTS:
                self.assertEqual(set(re.findall(r"\{\w+\}", TEXTS[lang][key])), want, f"{lang} {key}")

    def test_every_secret_has_a_name(self):
        for lang in TEXTS:
            text = fd.lost_text(Translator(lang), list(secret_box.SECRET_KEYS))
            self.assertIn(".siapack", text)
            self.assertFalse(re.search(r"[a-z]+_[a-z]+", text), text)
        self.assertEqual(fd.lost_text(Translator("en"), []), "")

    def test_question_and_result(self):
        t = Translator("en")
        plan = fm.Plan([fm.Step(fm.DATA, Path("/a"), Path("/b"), fm.MERGE)], {})
        found = merge.Found(Path("/b"), [fm.DATA, fm.CACHE], "765", 7, time.time(), ["api_key"], ["/gone"])
        text = fd.connect_text(t, plan, found)
        for word in (str(Path("/b")), "765", "finished games: 7", "/gone", t("api_key"), t("fold_ask_restart")):
            self.assertIn(word, text)
        text = fd.result_text(t, fm.Result([(fm.DATA, "/a", "/b"), (fm.CACHE, "/a/c", "/b/c")], 3, 10, [], [], ["/b/x"],
                                           merged=[fm.DATA, fm.CACHE], lost=["itad_key"]))
        self.assertEqual(text.count("Connected and merged"), 1)
        self.assertIn(t("itad_key"), text)


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "no display")
class ClassicWindow(Case):
    def test_connect_and_merge(self):
        import tkinter as tk
        from steam_idle import folders_ui as ui
        self.write(self.old / "config.json", '{"language": "en", "hours_per_game": 1, "max_parallel": 2}')
        self.fill(self.new, "theirs")
        self.write(self.new / "config.json", '{"language": "de", "hours_per_game": 5, "max_parallel": 9}')
        root = tk.Tk()
        self.addCleanup(root.destroy)
        s = settings(connect_settings="old")
        host = type("Host", (ui.FoldersMixin,), {})()
        host.root, host.t, host.settings, host.vars, host._settings_groups = root, Translator("en"), s, {}, {}
        host._closing, host._stop_quitting, host._append = False, False, mock.Mock()
        host._tied_up, host._save_settings = lambda: False, mock.Mock()
        host._desk = fd.Desk(lambda: s, mock.Mock(), lambda call: call())
        with mock.patch.object(host._desk, "count"):
            host._build_folders_group(ui.ttk.Frame(root))
        with mock.patch.object(host._desk, "start") as start, mock.patch.object(ui.messagebox, "askokcancel", return_value=True) as ask, \
                mock.patch.object(ui.filedialog, "askdirectory", return_value=str(self.new)):
            host._fold_connect()
            self.assertIn(str(self.new), ask.call_args.args[1])
            self.assertEqual(start.call_args.args[0].steps[0].conflict, fm.MERGE)
            for answers, want in (([True], fm.MERGE), ([False, True], fm.ADOPT), ([False, False], fm.REPLACE), ([None], None)):
                start.reset_mock()
                host._desk.target(fm.DATA, str(self.new))
                with mock.patch.object(ui.messagebox, "askyesnocancel", side_effect=answers):
                    host._fold_ask()
                self.assertEqual(start.call_args and start.call_args.args[0].steps[0].conflict, want)


if __name__ == "__main__":
    unittest.main()
