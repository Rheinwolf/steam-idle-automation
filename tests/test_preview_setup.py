"""v3.7.8: every pull request builds a Windows Setup to try out before release."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WF = ROOT / ".github" / "workflows" / "preview-setup.yml"


class PreviewSetupWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.text = WF.read_text(encoding="utf-8")

    def test_runs_for_pull_requests_and_builds_the_combo_setup(self):
        self.assertRegex(self.text, r"(?m)^on:\n  pull_request:")
        # builds the pull request merged onto main; never the raw head, never a shared cache
        self.assertNotIn("pull_request.head", self.text)
        self.assertNotIn("cache: true", self.text)
        self.assertNotIn("workflow_dispatch", self.text)
        self.assertIn("packaging\\installer_combo.iss", self.text)
        self.assertIn("packaging/build.py --installer --smoke-test", self.text)
        self.assertIn("packaging\\installer_flutter.iss", self.text)
        self.assertIn("/SIASELFTEST=", self.text)
        self.assertRegex(self.text, r"name: preview-windows-setup\n\s+path: dist/\*-Windows-Setup\.exe")
        # a newer push replaces the older preview build
        self.assertIn("cancel-in-progress: true", self.text)

    def test_combo_script_leaves_out_missing_arm64_programs(self):
        iss = (ROOT / "packaging" / "installer_combo.iss").read_text(encoding="utf-8")
        self.assertRegex(iss, r'#if FileExists\([^\n]*PySetupArm64\)')
        self.assertRegex(iss, r'#if FileExists\([^\n]*FlSetupArm64\)')
        # only read access: a preview build never touches releases
        self.assertTrue(re.search(r"(?m)^permissions:\n  contents: read", self.text))


if __name__ == "__main__":
    unittest.main()
