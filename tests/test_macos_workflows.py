"""v3.9.4: Macs run only for pull requests that are ready, and a skipped Mac never looks like a pass."""

import re
import unittest
from pathlib import Path

FLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"
MAC_FLOWS = ("tests-macos.yml", "ios-native.yml")


class MacWorkflowTest(unittest.TestCase):
    def test_no_other_pull_request_workflow_uses_a_mac(self) -> None:
        for path in FLOWS.glob("*.yml"):
            text = path.read_text(encoding="utf-8")
            if "macos-latest" in text and "pull_request:" in text:
                self.assertIn(path.name, MAC_FLOWS)

    def test_drafts_skip_every_mac_job_and_ready_starts_them(self) -> None:
        for name in MAC_FLOWS:
            with self.subTest(name):
                text = (FLOWS / name).read_text(encoding="utf-8")
                self.assertIn("types: [opened, synchronize, reopened, ready_for_review, converted_to_draft]", text)
                self.assertIn("cancel-in-progress: true", text)
                jobs = re.split(r"\n  (?=[a-z][a-z-]*:\n)", text.split("\njobs:", 1)[1])
                macs = [j for j in jobs if "runs-on: macos-latest" in j]
                gate = next(j for j in jobs if j.startswith("macos-gate:"))
                needs = re.search(r"needs: \[(.*)\]", gate).group(1).split(", ")
                self.assertEqual(needs, [j.split(":", 1)[0].strip() for j in macs])
                for job in macs:
                    self.assertIn("if: ${{ !github.event.pull_request.draft }}", job)
                self.assertIn("if: always()", gate)
                self.assertIn("NOT CHECKED", gate)
                self.assertIn('[ "$r" = success ] || exit 1', gate)


if __name__ == "__main__":
    unittest.main()
