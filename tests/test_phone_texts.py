"""Every text the phone apps ask for by name exists, or the user would read the name instead (v2.3.7)."""
import re
import unittest
from pathlib import Path

MOBILE = Path(__file__).resolve().parent.parent / "mobile"


class PhoneTexts(unittest.TestCase):
    def test_every_name_has_a_text(self):
        known = {line.split("\t")[0] for line in (MOBILE / "shared/strings/en.tsv").read_text(encoding="utf-8").split("\n")}
        asked = {}
        for folder, pattern, words in (("android-native/app/src/main", "*.kt", r"\bt\(\"(\w+)\""), ("ios-native", "*.swift", r"\bt\(\"(\w+)\"")):
            for path in (MOBILE / folder).rglob(pattern):
                for name in re.findall(words, path.read_text(encoding="utf-8")):
                    asked.setdefault(name, path.name)
        self.assertGreater(len(asked), 100)
        self.assertEqual({n: f for n, f in asked.items() if n not in known}, {})

    def test_the_lists_of_what_is_shared_have_texts(self):
        """v3.1.5: their names stand in tables, where the search above does not look. One of them was missing."""
        known = {line.split("\t")[0] for line in (MOBILE / "shared/strings/en.tsv").read_text(encoding="utf-8").split("\n")}
        app = MOBILE / "android-native/app/src/main/kotlin/io/github/rheinwolf/steamidle/remote/ui/Chat.kt"
        for path, table, pair in ((app, r"_NAMES = mapOf\((.*?)\n\)", r' to "(\w+)"'),
                                  (MOBILE / "ios-native/SIARemote/Views/ChatViews.swift", r'let \w+ = \[("note": .*?)\]\n', r': "(\w+)"')):
            tables = re.findall(table, path.read_text(encoding="utf-8"), re.S)
            self.assertGreaterEqual(len(tables), 2, path.name)
            self.assertEqual([n for found in tables for n in re.findall(pair, found) if n not in known], [], path.name)


if __name__ == "__main__":
    unittest.main()
