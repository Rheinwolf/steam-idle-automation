"""v1.5.1: Macs never hold up a pull request or a release; their files are added afterwards."""

import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLOWS = ROOT / ".github" / "workflows"
sys.path.insert(0, str(ROOT / "packaging"))
import release_notes  # noqa: E402
import retry_macs  # noqa: E402


def names(version, *files):
    return {f"SteamIdleAutomation-v{version}-{name}" for name in files}


class MacWorkflowTest(unittest.TestCase):
    def test_only_the_workflow_started_by_hand_uses_a_mac(self) -> None:
        users = [p.name for p in FLOWS.glob("*.yml") if "runs-on: macos" in p.read_text(encoding="utf-8")]
        self.assertEqual(users, ["mac-files.yml"])
        text = (FLOWS / "mac-files.yml").read_text(encoding="utf-8")
        trigger = text[text.index("\non:"):text.index("\npermissions:")]
        self.assertEqual(re.findall(r"^  ([a-z_]+):", trigger, re.M), ["workflow_dispatch"])
        for name in ("tests.yml", "release.yml", "preview-setup.yml"):
            self.assertNotIn("macos-latest", (FLOWS / name).read_text(encoding="utf-8"))

    def test_the_typed_version_reaches_the_shell_only_as_a_variable(self) -> None:
        text = (FLOWS / "mac-files.yml").read_text(encoding="utf-8")
        for block in re.findall(r"run: \|\n((?:          .*\n|\n)*)", text) + re.findall(r"run: ([^|\n]+)", text):
            self.assertNotIn("${{", block)

    def test_retry_listens_to_the_right_workflows(self) -> None:
        retry = (FLOWS / "retry-macs.yml").read_text(encoding="utf-8")
        for name in ("release.yml", retry_macs.WORKFLOW):  # the names must match, GitHub does not complain
            title = re.search(r"^name: (.*)$", (FLOWS / name).read_text(encoding="utf-8"), re.M).group(1)
            self.assertIn(f'"{title}"', retry)

    def test_only_jobs_without_a_mac_are_started_again(self) -> None:
        job = {"conclusion": "cancelled", "steps": [], "labels": ["macos-latest"]}
        self.assertTrue(retry_macs.never_got_a_mac(job))
        used = set(re.findall(r"runs-on: ((?:macos|xcode)\S*)", "".join(p.read_text(encoding="utf-8") for p in FLOWS.glob("*.yml"))))
        self.assertTrue(any(label.startswith("xcode") for label in used))
        for label in used:                              # v3.7.0: the Macs with a newer Xcode have a name of their own
            self.assertTrue(retry_macs.never_got_a_mac({**job, "labels": [label]}), label)
        self.assertFalse(retry_macs.never_got_a_mac({**job, "conclusion": "failure", "steps": [{}]}))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "steps": [{}]}))
        self.assertFalse(retry_macs.never_got_a_mac({**job, "labels": ["ubuntu-latest"]}))

    def test_retries_end(self) -> None:
        now = datetime(2026, 12, 21, 22, tzinfo=timezone.utc)
        run = {"status": "completed", "conclusion": "failure", "run_attempt": 1, "created_at": "2026-12-21T20:01:38Z"}
        self.assertTrue(retry_macs.worth_a_look(run, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "status": "queued", "conclusion": None}, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "conclusion": "success"}, now))
        self.assertFalse(retry_macs.worth_a_look({**run, "run_attempt": retry_macs.MAX_ATTEMPTS}, now))
        self.assertFalse(retry_macs.worth_a_look(run, now + timedelta(days=4)))

    def test_newest_release_gets_its_mac_files_once_and_in_a_quiet_moment(self) -> None:
        def release(*files):
            return {"tag_name": "v1.5.1", "assets": [{"name": n} for n in names("1.5.1", *files)]}
        done, busy = [{"status": "completed"}], [{"status": "completed"}, {"status": "queued"}]
        title = re.search(r'^run-name: "(.*)"$', (FLOWS / "mac-files.yml").read_text(encoding="utf-8"), re.M).group(1)
        self.assertIn("(${{", title)  # "… (v1.5.1)"
        started = [{"display_title": "Mac and iPhone: everything (v1.5.1)"}]
        self.assertTrue(retry_macs.needs_mac_files(release(), [], done))
        self.assertTrue(retry_macs.needs_mac_files(release("iOS-unsigned.ipa"), [], done))
        self.assertFalse(retry_macs.needs_mac_files(release(*release_notes.LATER), [], done))
        self.assertFalse(retry_macs.needs_mac_files(release(), [], busy))
        self.assertFalse(retry_macs.needs_mac_files(release(), started, done))

    def test_releases_built_together_do_not_disturb_each_other(self) -> None:
        text = (FLOWS / "release.yml").read_text(encoding="utf-8")
        self.assertNotIn("cancel-in-progress: true", text)
        self.assertIn('gh release edit "$newest" --latest', text)
        self.assertIn("newest_release.sh \"v", text)  # Docker "latest" too
        # v1.7.1: a pre-release until every Windows file is attached
        self.assertIn('gh release create "$tag" --prerelease',
                      (ROOT / "packaging/announce_release.sh").read_text(encoding="utf-8"))
        publish = text[text.index("\n  publish:"):text.index("\n  build-linux:")]
        for job in ("build-windows", "build-windows-arm64", "build-windows-setup"):
            self.assertRegex(publish, rf"needs: \[[^\]]*\b{job}[,\]]")
        self.assertIn('gh release edit "$TAG" --prerelease=false', publish)

    @unittest.skipIf(sys.platform == "win32", "bash script")
    def test_second_attempt_skips_the_finished_portable_zip(self) -> None:
        # v1.5.1: the iPhone job got its Mac later, the second attempt failed here and "later" stayed on the page
        with tempfile.TemporaryDirectory() as tmp:
            gh = Path(tmp) / "gh"
            gh.write_text("#!/bin/sh\n[ \"$2\" = view ] && echo SteamIdleAutomation-v9.9.9-macOS-Portable.zip && exit 0\nexit 1\n")
            gh.chmod(0o755)
            env = {**os.environ, "PATH": f"{tmp}{os.pathsep}{os.environ['PATH']}", "GH_REPO": "o/r"}
            done = subprocess.run(["bash", str(ROOT / "packaging/pack_portables.sh"), "9.9.9", "macos"],
                                  cwd=tmp, env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("already packed", done.stdout)

    def test_later_boxes_become_links_when_the_file_is_there(self) -> None:
        body = release_notes.downloads("1.5.1", "o/r")
        for name in release_notes.LATER:
            self.assertNotIn(f"-{name}\"", body)
        self.assertEqual(body.count("(later)"), 3)
        some = release_notes.add_links(body, "1.5.1", "o/r", names("1.5.1", "iOS-unsigned.ipa"))
        self.assertIn("/v1.5.1/SteamIdleAutomation-v1.5.1-iOS-unsigned.ipa\">", some)
        self.assertEqual(some.count("(later)"), 2)
        full = release_notes.add_links(some, "1.5.1", "o/r", names("1.5.1", *release_notes.LATER))
        self.assertNotIn("later)", full)
        self.assertNotIn("<!--", full)
        self.assertEqual(release_notes.add_links("own text", "1.5.1", "o/r", set()), "own text")


if __name__ == "__main__":
    unittest.main()
