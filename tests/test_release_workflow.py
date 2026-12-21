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
        self.assertIn("bash packaging/record_deployment.sh", job)
        self.assertIn("VERSION: ${{ needs.release.outputs.version }}", job)
        self.assertIn("deployments: write", job)
        # v3.7.3: a failed build still records the version (as "failure"), no gap
        self.assertIn("needs.release.result == 'success'", job)
        # the job key `environment:` would add a second, unnamed deployment on "main"
        self.assertNotIn("environment:", job)
        builds = set(re.findall(r"\n  (build-[\w-]+):\n", self.text))
        self.assertGreaterEqual(len(builds), 7)
        needs = re.search(r"needs: \[([^\]]*)\]", job).group(1)
        self.assertEqual(set(n.strip() for n in needs.split(",")), builds | {"release", "pack-all-files"})

    def test_all_files_zip_waits_for_every_build(self):
        """v3.6.7: the single files are packed into ONE All-Files ZIP only when
        every build job has uploaded its files, and only removed from the
        release page after the ZIP is uploaded."""
        m = re.search(r"\n  pack-all-files:\n((?:    .*\n|\n)*)", self.text)
        self.assertIsNotNone(m, "release.yml needs a pack-all-files job")
        job = m.group(1)
        builds = set(re.findall(r"\n  (build-[\w-]+):\n", self.text))
        needs = re.search(r"needs: \[([^\]]*)\]", job).group(1)
        self.assertEqual(set(n.strip() for n in needs.split(",")), builds | {"release"})
        # v3.6.9: the packing lives in packaging/pack_all_files.sh (also used by
        # repack-release.yml); gh needs GH_REPO because there is no git remote of
        # its own (v3.6.8's upload failed with "not a git repository").
        self.assertIn("bash packaging/pack_all_files.sh", job)
        self.assertIn("GH_REPO: ${{ github.repository }}", job)
        script = (WORKFLOW.parents[2] / "packaging" / "pack_all_files.sh").read_text(encoding="utf-8")
        self.assertLess(script.index("-All-Files.zip\" --clobber"), script.index("-X DELETE"))
        for kept in ("*-Windows-Setup.exe", "*-Linux-*-Setup.run", "*-macOS-Setup.dmg",
                     "*-Android.apk", "*-iOS-unsigned.ipa", "*-Update.zip", "*-Claude-Extension.mcpb"):
            self.assertIn(kept, script)
        repack = (WORKFLOW.parent / "repack-release.yml").read_text(encoding="utf-8")
        self.assertIn("GH_REPO: ${{ github.repository }}", repack)
        self.assertNotIn("${{ inputs.version }}\"", repack)  # typed text reaches the shell only via env

    def test_claude_extension_in_every_release(self):
        """v3.9.9: the newest AI plugin file is attached by itself, with its own link near the top."""
        self.assertIn('gen_mcp_files.py --mcpb "SteamIdleAutomation-v${{ steps.v.outputs.version }}-Claude-Extension.mcpb"',
                      self.text)
        self.assertEqual(self.text.count("SteamIdleAutomation-*-Claude-Extension.mcpb"), 2)  # create + upload again
        link = self.text.index("](${dl}-Claude-Extension.mcpb)")
        self.assertLess(self.text.index("## ⬇️ Downloads"), link)
        self.assertLess(link, self.text.index("What's new in both programs"))
        flutter_builds = self.text.split("\n  build-windows:\n")[1]
        self.assertEqual(flutter_builds.count("sqlite_latest.py --fetch ||"),
                         flutter_builds.count("gen_mcp_files.py ||"))

    def test_update_zips_for_the_built_in_updater(self):
        for name in ("-Python-Tkinter-windows-x64-Update.zip", "-Python-Tkinter-windows-arm64-Update.zip",
                     "-Flutter-Dart-windows-x64-Update.zip", "-Flutter-Dart-windows-arm64-Update.zip"):
            self.assertEqual(self.text.count(name), 2, name)  # built once, uploaded once

    def test_manual_deployment_workflow(self):
        text = (WORKFLOW.parent / "deploy.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", text)
        self.assertIn("bash tools/packaging/record_deployment.sh", text)
        self.assertNotIn("    environment:", text)
        self.assertIn("deployments: write", text)
        # The typed version reaches the shell only as an environment variable.
        runs = re.findall(r"run: \|\n((?:          .*\n|\n)*)", text)
        self.assertGreaterEqual(len(runs), 2)
        for run in runs:
            self.assertNotIn("${{", run)
        self.assertIn('VERSION: ${{ inputs.version }}', text)
        self.assertIn('NOTE: ${{ inputs.note }}', text)

    def test_deployments_are_told_apart(self):
        """v3.7.3: every deployment names its version (ref = tag, description)
        instead of all reading "release" on "main"."""
        script = (WORKFLOW.parents[2] / "packaging" / "record_deployment.sh").read_text(encoding="utf-8")
        self.assertIn('tag="v$version"', script)
        self.assertIn("ref: $ref", script)
        self.assertIn('--arg ref "$tag"', script)
        self.assertIn('description="Steam Idle Automation $tag"', script)
        self.assertIn('environment: "release"', script)
        self.assertIn("required_contexts: []", script)
        self.assertIn("environment_url: $url", script)
        self.assertIn('release_url="https://github.com/$repo/releases/tag/$tag"', script)
        self.assertIn("*[!0-9.]*", script)  # only digits and dots reach the API
        # the one-off rebuild records every release oldest first, after a typed confirmation
        rebuild = (WORKFLOW.parent / "rebuild-deployments.yml").read_text(encoding="utf-8")
        self.assertIn('"$CONFIRM" != "REPLACE"', rebuild)
        self.assertIn("sort -V -u", rebuild)
        self.assertIn("bash packaging/record_deployment.sh", rebuild)
        self.assertLess(rebuild.index("List every release"), rebuild.index("Delete all existing"))

    def test_manual_deployment_adds_a_missing_package(self):
        text = (WORKFLOW.parent / "deploy.yml").read_text(encoding="utf-8")
        self.assertIn("packages: write", text)
        self.assertIn("docker manifest inspect", text)
        # Old tags are built from the tag itself, in the repo's SHA-256 format.
        self.assertIn('refs/tags/v$VERSION', text)
        self.assertIn("--object-format=sha256", text)


if __name__ == "__main__":
    unittest.main()
