"""Every text the phone apps ask for by name exists, or the user would read the name instead (v4.7.5)."""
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


if __name__ == "__main__":
    unittest.main()
