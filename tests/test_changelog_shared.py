"""Shared changes are written once (Tobias, 2026-12-20).

Since v1.2.1 a change that concerns everybody lives in CHANGELOG.md (and at the top of the
release notes). The logs of the programs only list their own changes - the same bullet must never
stand in two of them again. CHANGELOG-Flutter.md ends with v2.2.8 (the Flutter program for the PC).
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = "de fr es it pt-BR nl pl ru uk tr ja zh-CN zh-TW ko ar hi".split()
FIRST = (1, 2, 0)  # the first version written this way


def sections(path):
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## \[(\d+\.\d+\.\d+)\][^\n]*\n", text, flags=re.M)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def bullets(body):
    return {line.strip() for line in body.splitlines() if line.strip().startswith("- ")}


def key(v):
    return tuple(int(x) for x in v.split("."))


class SharedChangelogTest(unittest.TestCase):
    def log(self, base, name):
        """The English logs of the single programs lie in docs/ (v3.7.4)."""
        return ROOT / "docs" / name if base == ROOT and name != "CHANGELOG.md" else base / name

    def bases(self):
        return [ROOT] + [ROOT / "docs" / "i18n" / l for l in LANGS]

    def test_no_bullet_twice_in_python_and_flutter(self):
        for base in self.bases():
            py = sections(self.log(base, "CHANGELOG-Python.md"))
            fl = sections(self.log(base, "CHANGELOG-Flutter.md"))
            for version in py.keys() & fl.keys():
                if key(version) < FIRST:
                    continue
                with self.subTest(base=str(base.relative_to(ROOT)), version=version):
                    self.assertEqual(bullets(py[version]) & bullets(fl[version]), set())

    def test_every_version_stands_only_once(self):
        """v1.5.1: merging main into a waiting branch can double a section without a conflict."""
        for base in self.bases():
            for path in sorted([*base.glob("CHANGELOG*.md"), *((ROOT / "docs").glob("CHANGELOG*.md") if base == ROOT else ())]):
                found = re.findall(r"^## \[([^\]]+)\]", path.read_text(encoding="utf-8"), re.M)
                with self.subTest(path=str(path.relative_to(ROOT))):
                    self.assertEqual(sorted({v for v in found if found.count(v) > 1}), [])

    def test_current_version_has_a_shared_section(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        for base in self.bases():
            with self.subTest(base=str(base.relative_to(ROOT))):
                shared = sections(self.log(base, "CHANGELOG.md"))
                app = [sections(self.log(base, n)).get(version, "") for n in ("CHANGELOG-Python.md", "CHANGELOG-Flutter.md")]
                self.assertTrue(version in shared or any(bullets(a) for a in app),
                                f"{version}: nothing in CHANGELOG.md and no own changes in the app change logs")

    def test_the_phone_knows_the_current_version(self):
        """v2.7.8: the phone reads only the shared and its own log. A version that stands in neither is missing
        in its list, and nobody can go back to it."""
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        for base in self.bases():
            with self.subTest(base=str(base.relative_to(ROOT))):
                self.assertTrue(any(version in sections(self.log(base, n)) for n in ("CHANGELOG.md", "CHANGELOG-Mobile.md")),
                                f"{version}: a line in CHANGELOG-Mobile.md is missing (a version only for the desktop app needs one too)")

    def test_the_flutter_log_is_closed(self):
        for base in self.bases():
            with self.subTest(base=str(base.relative_to(ROOT))):
                self.assertEqual(max(sections(self.log(base, "CHANGELOG-Flutter.md")), key=key), "2.2.8")

    def test_shared_bullets_not_repeated_in_app_logs(self):
        for base in self.bases():
            shared = sections(self.log(base, "CHANGELOG.md"))
            for name in ("CHANGELOG-Python.md", "CHANGELOG-Flutter.md"):
                app = sections(self.log(base, name))
                for version, body in shared.items():
                    with self.subTest(base=str(base.relative_to(ROOT)), log=name, version=version):
                        self.assertEqual(bullets(body) & bullets(app.get(version, "")), set())


if __name__ == "__main__":
    unittest.main()
