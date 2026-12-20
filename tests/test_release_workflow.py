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

    def test_finished_release_becomes_a_deployment(self):
        m = re.search(r"\n  deploy:\n((?:    .*\n|\n)*)", self.text)
        self.assertIsNotNone(m, "release.yml needs a deploy job")
        job = m.group(1)
        self.assertIn("name: release", job)
        self.assertIn("releases/tag/v${{ needs.release.outputs.version }}", job)
        self.assertIn("deployments: write", job)
        builds = set(re.findall(r"\n  (build-[\w-]+):\n", self.text))
        self.assertGreaterEqual(len(builds), 7)
        needs = re.search(r"needs: \[([^\]]*)\]", job).group(1)
        self.assertEqual(set(n.strip() for n in needs.split(",")), builds | {"release"})

    def test_manual_deployment_workflow(self):
        text = (WORKFLOW.parent / "deploy.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", text)
        self.assertIn("name: release", text)
        self.assertIn("deployments: write", text)
        # The typed version reaches the shell only as an environment variable.
        runs = re.findall(r"run: \|\n((?:          .*\n|\n)*)", text)
        self.assertGreaterEqual(len(runs), 2)
        for run in runs:
            self.assertNotIn("${{", run)
        self.assertIn('VERSION: ${{ inputs.version }}', text)

    def test_manual_deployment_adds_a_missing_package(self):
        text = (WORKFLOW.parent / "deploy.yml").read_text(encoding="utf-8")
        self.assertIn("packages: write", text)
        self.assertIn("docker manifest inspect", text)
        # Old tags are built from the tag itself, in the repo's SHA-256 format.
        self.assertIn('refs/tags/v$VERSION', text)
        self.assertIn("--object-format=sha256", text)


if __name__ == "__main__":
    unittest.main()
