"""The last version of a retired program gets a release that no updater mistakes for a new one (v4.7.0)."""
import io
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from shutil import which
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "packaging"))
import farewell as fw  # noqa: E402

from steam_idle import updater  # noqa: E402

TOP = "SteamIdleAutomation-v4.6.9-Windows-x64-Portable"
PY, FL = "SteamIdleAutomation-v4.6.9-Python-Tkinter-Portable.exe", "SteamIdleAutomation-v4.6.9-Flutter-Dart-Portable.exe"


class TagTest(unittest.TestCase):
    def test_no_program_reads_a_version_in_the_tag(self):
        for p in fw.PROGRAMS.values():
            self.assertEqual(updater.parse_version(p.tag), (0, 0, 0))
        rows = [{"tag_name": p.tag, "assets": []} for p in fw.PROGRAMS.values()] + [{"tag_name": "v4.7.0", "assets": []}]
        found = updater.fetch_releases(opener=lambda *_a, **_k: io.BytesIO(json.dumps(rows).encode()))
        self.assertEqual([r.version for r in found], ["4.7.0"])

    def test_notes_say_that_it_is_the_last_one(self):
        for key, p in fw.PROGRAMS.items():
            text = fw.release_notes(key, "4.6.9", "o/r", "a" * 64, ["Windows-x64", "macOS"])
            self.assertIn("This is the last version", text)
            self.assertIn(f"/releases/download/{p.tag}/{fw.asset(key, '4.6.9', 'macOS')}", text)
            self.assertNotIn("Linux-x86_64", text)
            note = fw.file_note(key, "4.6.9", "Linux-arm64")
            self.assertIn("LAST VERSION", note)
            self.assertIn("LETZTE VERSION", note)
            self.assertEqual("start-classic-window.sh" in note, key == "classic")


    def test_the_classic_linux_file_says_which_systems_it_needs(self):
        def text(program, version, *platforms):
            return fw.release_notes(program, version, "o/r", "a" * 64, list(platforms))
        self.assertIn("glibc 2.43", text("classic", "4.6.9", "Linux-x86_64"))
        self.assertNotIn("glibc", text("classic", "4.6.9", "Windows-x64"))
        self.assertNotIn("glibc", text("flutter", "4.7.0", "Linux-x86_64"))


class PublishTest(unittest.TestCase):
    def test_a_refused_tag_on_an_old_commit_goes_on_main_instead(self):
        calls, latest = [], {"tag_name": "v4.7.0"}

        def gh(*args):
            calls.append(args)
            if "--target" in args:
                raise fw.GhError("not allowed")
            if args[0] == "api":
                return json.dumps(latest if args[1].endswith("/latest") else {"sha": "a" * 64} if "/commits/" in args[1] else
                                  {"prerelease": False, "assets": [{"name": f"SteamIdleAutomation-v4.6.9-{x}-Portable.zip"}
                                                                   for x in ("Windows-x64", "Linux-x86_64")]})
            return ""

        def pack(program, version, platform, portable, out):
            Path(portable).touch()
            made = Path(out) / fw.asset(program, version, platform)
            made.touch()
            return made

        missing = subprocess.CompletedProcess([], 1)
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(fw, "_gh", gh), mock.patch.object(fw, "pack", pack), \
                mock.patch.object(fw, "Path", lambda *_a: Path(tmp) / "farewell"), \
                mock.patch.object(fw.subprocess, "run", return_value=missing), \
                mock.patch.dict(fw.os.environ, {"GH_REPO": "o/r"}):
            fw.main("classic", "4.6.9")
        created = [c for c in calls if c[:2] == ("release", "create")]
        self.assertEqual(["--target" in c for c in created], [True, False])
        self.assertTrue(all("--latest=false" in c for c in created))
        self.assertTrue(any(c[:2] == ("release", "upload") for c in calls))


@unittest.skipUnless(which("zip") and which("unzip"), "needs zip and unzip")
class PackTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def _portable(self, *names):
        path = self.dir / f"{TOP}.zip"
        with zipfile.ZipFile(path, "w") as z:
            for name in names:
                z.writestr(f"{TOP}/{name}", name)
        return path

    def _names(self, path):
        with zipfile.ZipFile(path) as z:
            return {n.split("/", 1)[1] for n in z.namelist() if not n.endswith("/")}

    def test_only_the_one_program(self):
        made = fw.pack("classic", "4.6.9", "Windows-x64", self._portable(PY, FL), self.dir)
        self.assertEqual(self._names(made), {PY, fw.NOTE, "Start classic window.bat"})
        made = fw.pack("flutter", "4.6.9", "Windows-x64", self._portable(PY, FL), self.dir)
        self.assertEqual(self._names(made), {FL, fw.NOTE})

    def test_a_zip_without_the_program_is_an_error(self):
        with self.assertRaises(SystemExit):
            fw.pack("flutter", "4.6.9", "Windows-x64", self._portable(PY), self.dir)

    @unittest.skipIf(sys.platform == "win32", "shell script")
    def test_linux_starter_opens_the_classic_window(self):
        program = self.dir / "X-Python-Tkinter-linux-x86_64-Portable.AppImage"
        program.write_text('#!/bin/sh\necho "$@"\n')
        name, text = fw.starter("classic", "Linux-x86_64")
        for path, content in ((program, None), (self.dir / name, text)):
            if content:
                path.write_text(content)
            path.chmod(0o755)
        got = subprocess.run([str(self.dir / name)], capture_output=True, text=True)
        self.assertEqual(got.stdout.strip(), "--classic", got.stderr)


if __name__ == "__main__":
    unittest.main()
