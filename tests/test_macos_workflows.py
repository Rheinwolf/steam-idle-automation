"""v3.9.4: Macs run only for pull requests that are ready, and a skipped Mac never looks like a pass."""

import importlib.util
import re
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

FLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"
_spec = importlib.util.spec_from_file_location("retry_macs", FLOWS.parents[1] / "packaging" / "retry_macs.py")
retry_macs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(retry_macs)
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

    def test_macs_check_main_after_every_release(self) -> None:
        for name in MAC_FLOWS:
            self.assertIn("push:\n    branches: [main]", (FLOWS / name).read_text(encoding="utf-8"))
        retry = (FLOWS / "retry-macs.yml").read_text(encoding="utf-8")
        for name in ("release.yml", *MAC_FLOWS):  # the names must match, GitHub does not complain
            title = re.search(r"^name: (.*)$", (FLOWS / name).read_text(encoding="utf-8"), re.M).group(1)
            self.assertIn(f'"{title}"', retry)
            self.assertIn(name, retry_macs.WORKFLOWS)

    def test_only_jobs_without_a_mac_are_started_again(self) -> None:
        job = {"conclusion": "cancelled", "steps": [], "labels": ["macos-latest"]}
        self.assertTrue(retry_macs.never_got_a_mac(job))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "conclusion": "failure", "steps": [{}]}))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "steps": [{}]}))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "labels": ["ubuntu-latest"]}))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "conclusion": "success"}))

    def test_retries_end(self) -> None:
        now = datetime(2026, 12, 21, 22, tzinfo=timezone.utc)
        run = {"status": "completed", "conclusion": "failure", "run_attempt": 1, "created_at": "2026-12-21T20:01:38Z"}
        self.assertTrue(retry_macs.worth_a_look(run, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "status": "queued", "conclusion": None}, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "conclusion": "success"}, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "run_attempt": retry_macs.MAX_ATTEMPTS}, now))
        self.assertFalse(retry_macs.worth_a_look(run, now + timedelta(days=4)))


if __name__ == "__main__":
    unittest.main()
