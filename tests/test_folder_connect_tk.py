"""v2.1.5: "Connect an existing folder" in the classic window, and its words in every language."""
import re
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import folder_desk as fd, folder_merge as merge, folder_move as fm, i18n, secret_box  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402

i18n_folders = i18n.area("folders")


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


if __name__ == "__main__":
    unittest.main()
