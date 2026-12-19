"""release.yml must build exactly the commit that started the run.

Fetching "$GITHUB_REF" (= refs/heads/main) takes whatever main points to when
the job starts. If the next pull request is merged while a release is still
building, the jobs then build the newer code under the older version number,
or skip a version entirely (this happened to v3.4.3).
"""
import re
import unittest
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "release.yml"


class ReleaseWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_every_checkout_fetches_the_run_commit(self):
        fetches = re.findall(r'git fetch[^\n]*origin "\$(\w+)"', self.text)
        self.assertGreaterEqual(len(fetches), 8, "expected one checkout per job")
        self.assertEqual(set(fetches), {"GITHUB_SHA"})

    def test_release_targets_the_run_commit(self):
        self.assertIn('--target "$GITHUB_SHA"', self.text)

    def test_release_waits_for_tests(self):
        self.assertRegex(self.text, r"\n  release:\n(?:    .*\n)*?    needs: verify\n")


if __name__ == "__main__":
    unittest.main()
