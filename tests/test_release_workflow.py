"""release.yml must build exactly the commit that started the run.

Fetching "$GITHUB_REF" (= refs/heads/main) takes whatever main points to when
the job starts. If the next pull request is merged while a release is still
building, the jobs then build the newer code under the older version number,
or skip a version entirely (this happened to v1.0.0).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANNOUNCE = ROOT / "packaging" / "announce_release.sh"
WORKFLOW = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "release.yml"
PORTABLES = {"pack-portables-windows", "pack-portables-linux"}
sys.path.insert(0, str(WORKFLOW.parents[2] / "packaging"))
sys.path.insert(0, str(WORKFLOW.parents[2] / "src"))
import release_notes  # noqa: E402
from steam_idle import updater  # noqa: E402


class ReleaseNotesTest(unittest.TestCase):
    """v1.5.6: per platform one box for the Setup and one for the Portable; every program has its section."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs").mkdir()
        self.write("CHANGELOG.md", "### Added – X\n- **New:** thing, see [log](CHANGELOG.md)")
        self.write("docs/CHANGELOG-Python.md", "No individual changes – see the [shared change log](../CHANGELOG.md).\n- **Tests:** +3")
        self.write("docs/CHANGELOG-Flutter.md", "### Fixed – Y\n- **Own:** see [log](CHANGELOG.md)\n- **Tests:** +1")
        (self.root / "docs" / "CHANGELOG-Mobile.md").write_text("# C\n\n## [0.3.8]\n\nold\n", encoding="utf-8")

    def write(self, name, text):
        (self.root / name).write_text(f"# C\n\n## [1.2.3] – x\n\n{text}\n\n## [1.2.2] – x\n\nolder\n", encoding="utf-8")

    def test_news_first_then_downloads_then_details(self):
        text = release_notes.build("1.2.3", "o/r", self.root)
        self.assertTrue(text.startswith(f"{release_notes.DESKTOP}\n\n### Added – X\n- **New:** thing"))
        self.assertLess(text.index("\n\n🧪 **Tests:** +3\n\n"), text.index("## ⬇️ Downloads"))
        self.assertLess(text.index("</table>"), text.index("<details>"))
        self.assertNotIn("Tests", text[text.index("## ⬇️"):])  # they stand in the block of their program
        self.assertNotIn("Two parts", text)
        self.assertNotIn("older", text)
        self.assertNotIn("shared change log", text)
        self.assertNotIn("**Own:**", text)  # the log of the Flutter program (until v2.2.8) is not read any more
        self.assertIn("](https://github.com/o/r/blob/main/CHANGELOG.md)", text)

    def test_a_change_for_both_stands_in_both_blocks(self):
        self.write("CHANGELOG.md", "### Added – X\n- **Here:** a list in the window of the program is new. More about it.\n"
                   "- **Android and iPhone:** the same list opens from the page of the library. Even more.")
        text = release_notes.build("1.2.3", "o/r", self.root)
        desktop, phone = text[:text.index("## ⬇️")].split("## 📱")
        self.assertIn("### Added – X\n- **Here:** a list in the window of the program is new.\n", desktop)
        self.assertNotIn("Android and iPhone:", desktop)
        self.assertIn("### Added – X\n- **Android and iPhone:** the same list opens from the page of the library.\n", phone)
        self.assertNotIn("Here", phone)
        self.assertIn("More about it.", text[text.index("<details>"):])  # nothing gets lost
        self.assertEqual(updater.release_notes(text).count("### "), 1)

    def test_only_the_desktop_app_changed(self):
        self.write("CHANGELOG.md", "")
        self.write("docs/CHANGELOG-Python.md", "### Fixed – Z\n- **Mine:** a\n\n- **Tests:** +2")
        text = release_notes.build("1.2.3", "o/r", self.root)
        self.assertTrue(text.startswith(f"{release_notes.DESKTOP}\n\n### Fixed – Z\n- **Mine:** a\n\n🧪 **Tests:** +2\n\n"
                                        f"{release_notes.PHONE}\n\n{release_notes.NOTHING_NEW}\n\n## ⬇️"))

    def test_only_the_phone_app_changed(self):
        self.write("CHANGELOG.md", "")
        self.write("docs/CHANGELOG-Mobile.md", "### Fixed – Z\n- **Mine:** a\n\n- **Tests:** +5")
        text = release_notes.build("1.2.3", "o/r", self.root)
        self.assertTrue(text.startswith(f"{release_notes.DESKTOP}\n\n{release_notes.NOTHING_NEW}\n\n🧪 **Tests:** +3\n\n"
                                        f"{release_notes.PHONE_ONLY}\n\n### Fixed – Z\n- **Mine:** a\n\n🧪 **Tests:** +5\n"))
        self.assertTrue(updater.release_notes(text).startswith(f"{release_notes.PHONE}\n\n### Fixed – Z\n"))  # the news first

    def test_nothing_changed(self):
        self.write("CHANGELOG.md", "")
        text = release_notes.build("1.2.3", "o/r", self.root)
        self.assertEqual(text[:text.index("## ⬇️")].count(release_notes.NOTHING_NEW), 2)

    def test_changes_of_the_phone_app_alone(self):
        for title, wanted in (("News of your games", False), ("A party, on the PC and on the phone", False),
                              ("Compare your playtime with friends on the phone too", True),
                              ("Phone app: the demo no longer mixes with your real PC", True),
                              ("Tell your PC what to do: voice commands in the phone app", True),
                              ("iPhone: the widget catches up with Android", True)):
            self.assertEqual(release_notes.only_phone(title), wanted, title)

    def test_points_are_cut_between_sentences(self):
        short = release_notes.short
        self.assertEqual(short("- **A:** the first sentence is long enough to stand alone. Second."),
                         "- **A:** the first sentence is long enough to stand alone.")
        self.assertEqual(short("- **A:** the game waited forever and nothing at all started. Now it runs. Third."),
                         "- **A:** the game waited forever and nothing at all started. Now it runs.")
        self.assertEqual(short("- **A:** choose “Stop. Then start again” (or not. Really) whenever you like it. More."),
                         "- **A:** choose “Stop. Then start again” (or not. Really) whenever you like it.")
        self.assertEqual(release_notes.about_phone("- **Where:** right-click a game. On the phone it is below the list."),
                         "- **Where:** On the phone it is below the list.")

    def test_download_table(self):
        table = release_notes.downloads("1.2.3", "o/r")
        table = table[:table.index("</table>")]
        self.assertNotIn("\n\n", table)  # a blank line would end the HTML table
        self.assertNotIn("](", table)  # Markdown links are not rendered in it
        self.assertEqual(table.count('<td rowspan="2">'), 3)
        self.assertEqual(table.count("<tr>"), 1 + sum(len(boxes) for _, boxes in release_notes.DOWNLOADS))
        self.assertEqual(table.count("(later)"), len(release_notes.LATER))

    def test_the_update_window_understands_the_notes(self):
        text = release_notes.build("1.2.3", "o/r", self.root)
        self.assertIn("**New:** thing", updater.release_notes(text))
        self.assertNotIn("Downloads", updater.release_notes(text))
        self.assertIn("**Tests:** +3", updater.release_notes(text))

    def test_every_link_is_a_file_that_stays_on_the_page(self):
        text = release_notes.build("1.2.3", "o/r", self.root)
        text = release_notes.add_links(text, "1.2.3", "o/r", {f"SteamIdleAutomation-v1.2.3-{n}" for n in release_notes.LATER})
        files = re.findall(r'/v1\.2\.3/([^"]+)"', text)
        self.assertEqual(len(files), 13)
        script = (WORKFLOW.parents[2] / "packaging" / "pack_all_files.sh").read_text(encoding="utf-8")
        keep = script[script.index("keep() {"):script.index("\n}\n") + 3]
        gone = ["Python-Tkinter-Portable.exe", "Flutter-Dart-Portable.zip", "Flutter-Dart-windows-arm64-Portable.zip",
                "Python-Tkinter-macos-arm64-Portable.zip"]
        for name, stays in [(f, True) for f in files] + [(f"SteamIdleAutomation-v1.2.3-{g}", False) for g in gone]:
            if shutil.which("bash") and sys.platform != "win32":
                code = subprocess.run(["bash", "-c", keep + 'v=1.2.3; keep "$1"', "_", name]).returncode
                self.assertEqual(code == 0, stays, name)

    def test_portable_names_match_the_packing_script(self):
        script = (WORKFLOW.parents[2] / "packaging" / "pack_portables.sh").read_text(encoding="utf-8")
        self.assertIn('"$out/$p-$1-Portable.zip"', script)
        for name in [n for _, boxes in release_notes.DOWNLOADS for _, files, _ in boxes for _, n in files]:
            if name.endswith("-Portable.zip"):
                system, _, arch = name.removesuffix("-Portable.zip").partition("-")
                self.assertIn(f'pack "{system}-$a"' if arch else f"pack {system}", script)
                self.assertIn(arch, script)


class ReleaseWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_every_checkout_fetches_the_run_commit(self):
        fetches = re.findall(r'git fetch[^\n]*origin "\$(\w+)"', self.text)
        self.assertGreaterEqual(len(fetches), 8, "expected one checkout per job")
        self.assertEqual(set(fetches), {"GITHUB_SHA"})

    def test_release_targets_the_run_commit(self):
        self.assertIn('sha="${GITHUB_SHA:?set GITHUB_SHA}"', ANNOUNCE.read_text(encoding="utf-8"))
        self.assertIn('--target "$sha"', ANNOUNCE.read_text(encoding="utf-8"))

    def test_release_waits_for_tests(self):
        self.assertRegex(self.text, r"\n  release:\n(?:    .*\n)*?    needs: \[announce, verify\]\n")

    def test_version_is_on_the_page_before_the_tests(self):
        """v2.1.7: a pre-release with a note right after the merge; "publish" takes the note away."""
        announce = self.text.split("\n  announce:\n")[1].split("\n  verify:\n")[0]
        self.assertNotIn("needs:", announce)
        self.assertIn("continue-on-error: true", announce)
        # v3.0.6: the wrong number stops the run before anything gets a tag
        self.assertLess(announce.index("count_versions.py check HEAD"), announce.index("announce_release.sh"))
        self.assertEqual(self.text.count("run: bash packaging/announce_release.sh\n"), 1)
        self.assertIn("          bash packaging/announce_release.sh\n", self.text.split("\n  release:\n")[1])
        publish = self.text.split("\n  publish:\n")[1].split("\n  ring:\n")[0]
        self.assertIn('release_notes.py --finished > notes.md', publish)
        self.assertIn('--prerelease=false --notes-file notes.md', publish)

    def test_note_comes_and_goes(self):
        text = release_notes.build("2.1.6", "o/r")
        body = release_notes.BUILDING + text
        self.assertIn("still being built", body)
        self.assertEqual(release_notes.finished(body), text)
        self.assertEqual(release_notes.finished(body.replace("\n", "\r\n")), text)
        self.assertEqual(release_notes.finished(text), text)

    @unittest.skipIf(sys.platform == "win32", "bash script")
    def test_announcing(self):
        """New: created once. There already: kept; its tag only moves forward while it is unfinished."""
        fake = """#!/bin/sh
echo "$*" >> "$LOG"
case "$*" in
  "release view "*isPrerelease*) echo "$PRE" ;;
  "release view "*) [ -n "$PRE" ] ;;
  *compare*) echo "$STATUS" ;;
  *commits*) echo old ;;
esac
"""
        for pre, status, made, moved in (("", "", True, False), ("true", "ahead", False, True),
                                         ("true", "behind", False, False), ("false", "ahead", False, False)):
            with self.subTest(pre=pre, status=status), tempfile.TemporaryDirectory() as tmp:
                gh = Path(tmp) / "gh"
                gh.write_text(fake, encoding="utf-8")
                gh.chmod(0o755)
                log = Path(tmp) / "log"
                env = {**os.environ, "PATH": f"{tmp}{os.pathsep}{os.environ['PATH']}", "LOG": str(log), "PRE": pre,
                       "STATUS": status, "GH_REPO": "o/r", "GITHUB_SHA": "new", "PYTHONUTF8": "1"}
                done = subprocess.run(["bash", str(ANNOUNCE)], cwd=ROOT, env=env, capture_output=True, text=True,
                                      encoding="utf-8")
                self.assertEqual(done.returncode, 0, done.stderr)
                calls = log.read_text(encoding="utf-8")
                self.assertEqual("release create v" in calls and "--prerelease" in calls, made)
                self.assertEqual("PATCH" in calls, moved)

    def test_finished_release_becomes_a_deployment(self):
        m = re.search(r"\n  deploy:\n((?:    .*\n|\n)*)", self.text)
        self.assertIsNotNone(m, "release.yml needs a deploy job")
        job = m.group(1)
        self.assertIn("bash packaging/record_deployment.sh", job)
        self.assertIn("deployments: write", job)
        # v1.3.0: a failed build still records the version (as "failure"), no gap; v3.0.6: failed tests as well
        self.assertIn("needs.announce.result == 'success'", job)
        self.assertIn('"$(tr -d \'[:space:]\' < VERSION)" in_progress', self.text)
        # the job key `environment:` would add a second, unnamed deployment on "main"
        self.assertNotIn("environment:", job)
        builds = set(re.findall(r"\n  (build-[\w-]+):\n", self.text))
        self.assertGreaterEqual(len(builds), 6)
        needs = re.search(r"needs: \[([^\]]*)\]", job).group(1)
        self.assertEqual(set(n.strip() for n in needs.split(",")), builds | {"announce", "release", "publish", "pack-all-files"} | PORTABLES)

    def test_all_files_zip_waits_for_every_build(self):
        """v1.2.4: the single files are packed into ONE All-Files ZIP only when
        every build job has uploaded its files, and only removed from the
        release page after the ZIP is uploaded."""
        m = re.search(r"\n  pack-all-files:\n((?:    .*\n|\n)*)", self.text)
        self.assertIsNotNone(m, "release.yml needs a pack-all-files job")
        job = m.group(1)
        builds = set(re.findall(r"\n  (build-[\w-]+):\n", self.text))
        needs = re.search(r"needs: \[([^\]]*)\]", job).group(1)
        self.assertEqual(set(n.strip() for n in needs.split(",")), builds | {"release"} | PORTABLES)
        # v1.2.6: the packing lives in packaging/pack_all_files.sh (also used by
        # repack-release.yml); gh needs GH_REPO because there is no git remote of
        # its own (v1.2.5's upload failed with "not a git repository").
        self.assertIn("bash packaging/pack_all_files.sh", job)
        self.assertIn("GH_REPO: ${{ github.repository }}", job)
        script = (WORKFLOW.parents[2] / "packaging" / "pack_all_files.sh").read_text(encoding="utf-8")
        self.assertLess(script.index("-All-Files.zip\" --clobber"), script.index("-X DELETE"))
        for kept in ("*-Windows-Setup.exe", "*-Linux-Setup.run", "*-Linux-*-Setup.run", "*-macOS-Setup.dmg",
                     "*-Android.apk", "*-Google-Play.aab", "*-iOS-unsigned.ipa", "*-Update.zip", "*-Claude-Extension.mcpb", "*-Steam-Deck.zip",
                     "*-Browser-Extension.zip"):
            self.assertIn(kept, script)
        repack = (WORKFLOW.parent / "repack-release.yml").read_text(encoding="utf-8")
        self.assertIn("GH_REPO: ${{ github.repository }}", repack)
        self.assertNotIn("${{ inputs.version }}\"", repack)  # typed text reaches the shell only via env

    def test_claude_extension_in_every_release(self):
        """v1.5.6: the newest AI plugin file is attached by itself, with its own link near the top."""
        self.assertIn("run: python3 packaging/gen_mcp_files.py --mcpb\n", self.text)
        self.assertEqual(self.text.count("SteamIdleAutomation-*-Claude-Extension.mcpb"), 1)
        self.assertIn("-Claude-Extension.mcpb\">", release_notes.downloads("1.2.3", "o/r"))

    def test_steam_deck_plugin_in_every_release(self):
        """v1.9.2: built with the standard library only, attached with its own link."""
        self.assertIn("run: python3 packaging/steam_deck.py\n", self.text)
        self.assertEqual(self.text.count("SteamIdleAutomation-*-Steam-Deck.zip"), 1)
        self.assertIn("-Steam-Deck.zip\">", release_notes.downloads("1.2.3", "o/r"))

    def test_google_play_file_in_every_release(self):
        """v2.9.0: the same phone app without its own updater, for Google Play."""
        self.assertIn("build :app:bundleRelease -Psia.store=true\n", self.text)
        self.assertIn("gh release upload \"$tag\" dist/*-Google-Play.aab --clobber", self.text)
        root = WORKFLOW.parents[2]
        app = root / "mobile" / "android-native" / "app" / "src"
        forbidden = ("REQUEST_INSTALL_PACKAGES", "REQUEST_DELETE_PACKAGES", "REQUEST_IGNORE_BATTERY_OPTIMIZATIONS")
        for word in forbidden:
            self.assertNotIn(word, (app / "main" / "AndroidManifest.xml").read_text(encoding="utf-8"))
            self.assertIn(word, (app / "updater" / "AndroidManifest.xml").read_text(encoding="utf-8"))
        self.assertTrue((root / "docs" / "PRIVACY-Android.md").is_file())  # the app and Google Play link it

    def test_browser_extension_in_every_release(self):
        """v2.7.8: both variants in one ZIP, attached with its own link."""
        self.assertIn("run: python3 packaging/browser_extension.py\n", self.text)
        self.assertEqual(self.text.count("SteamIdleAutomation-*-Browser-Extension.zip"), 1)
        self.assertIn("-Browser-Extension.zip\">", release_notes.downloads("1.2.3", "o/r"))

    def test_update_zips_for_the_built_in_updater(self):
        for name in ("-Python-Tkinter-windows-x64-Update.zip", "-Python-Tkinter-windows-arm64-Update.zip"):
            self.assertEqual(self.text.count(name), 2, name)  # built once, uploaded once
            # v2.7.1: older programs need the old name, people see the short one (gh: file#label)
            shown = name.replace("-Python-Tkinter", "")
            self.assertEqual(len(re.findall(re.escape(name) + r"#SteamIdleAutomation-v[^\n]*" + re.escape(shown) + '"', self.text)), 1)

    def test_no_other_file_is_called_python_tkinter(self):
        """v2.7.1: only the two update files, for the programs up to v2.7.0."""
        root = WORKFLOW.parents[2]
        for path in (root / ".github/workflows/release.yml", root / ".github/workflows/mac-files.yml",
                     root / "packaging/build.py", root / "packaging/pack_portables.sh", root / "packaging/installer.iss"):
            for line in path.read_text(encoding="utf-8").splitlines():
                if "-Python-Tkinter" in line and not line.lstrip().startswith("#"):
                    self.assertRegex(line, r"-Update\.zip|Count '", path.name)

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
        """v1.3.0: every deployment names its version (ref = tag, description)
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
