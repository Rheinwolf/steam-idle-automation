"""Linux and macOS Setups (v1.2.6): packaging/linux_setup.py builds a
self-extracting ``…-Linux-Setup.run`` (v1.6.0: one file for both processors), packaging/macos_setup.py a
``…-macOS-Setup.dmg``. The .run is built and run here for real (into a
temporary HOME); the .dmg needs macOS and is checked by the workflows."""

import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))

import languages  # noqa: E402
import linux_setup  # noqa: E402
import macos_setup  # noqa: E402

ARCH = "arm64" if platform.machine().lower() in ("aarch64", "arm64") else "x86_64"


OTHER = "x86_64" if ARCH == "arm64" else "arm64"


def _fake_ui(tmp: Path) -> Path:
    """Stands in for the Setup window: it reports "ready", then does what $FAKE_UI says."""
    ui = tmp / "ui"
    (ui / "lib").mkdir(parents=True)
    (ui / "data").mkdir()
    exe = ui / linux_setup.UI_BIN
    exe.write_text(
        "#!/usr/bin/env bash\n"
        'echo "$*" > "$HOME/ui-args"\n'
        '[ "${FAKE_UI:-}" = crash ] && exit 139\n'
        'while [ $# -gt 0 ]; do case "$1" in --ready) echo ok > "$2" ;; --payload) P="$2" ;; esac; shift; done\n'
        '[ "${FAKE_UI:-}" = cancel ] && exit 10\n'
        '[ "${FAKE_UI:-}" = fail ] && exit 3\n'
        'bash "$P/setup.sh" --status > "$HOME/status"\n'
        'bash "$P/setup.sh" --engine python --desktop > "$HOME/engine"\n',
        encoding="utf-8")
    exe.chmod(0o755)
    return ui


def _fake_python_tar(tmp: Path, version: str, marker: str = "") -> Path:
    name = f"SteamIdleAutomation-v{version}-linux-{ARCH}"
    pkg = tmp / "py" / name
    pkg.mkdir(parents=True)
    (pkg / "install.sh").write_text(
        "#!/usr/bin/env bash\nset -e\n"
        'D="$HOME/.local/share/steam-idle-automation"\n'
        'mkdir -p "$D"\nrm -rf "$D/languages"\n'
        'cp -r "$(dirname "$0")/SteamIdleAutomation" "$(dirname "$0")/languages" "$D/"\n'
        'mkdir -p "$HOME/.local/share/applications"\n'
        'cp "$(dirname "$0")/steam-idle-automation.desktop" "$HOME/.local/share/applications/"\n',
        encoding="utf-8",
    )
    (pkg / "SteamIdleAutomation").write_text(f"#!/bin/sh\n# {marker}\nexit 0\n", encoding="utf-8")
    (pkg / "languages").mkdir()
    for code in ("en", "de", "fr", "zh-TW", "zh-CN"):
        (pkg / "languages" / f"{code}.json").write_text("{}", encoding="utf-8")
    (pkg / "steam-idle-automation.desktop").write_text("[Desktop Entry]\nName=x\n", encoding="utf-8")
    for f in pkg.iterdir():
        f.chmod(0o755)
    out = tmp / f"{name}.tar.gz"
    with tarfile.open(out, "w:gz") as tf:
        tf.add(pkg, arcname=name)
    return out


@unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("bash"), "needs Linux + bash")
class LinuxRunSetupTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        out = self.tmp / "out"
        py = _fake_python_tar(self.tmp, "9.9.9")
        # v1.6.0: one file for both processors; the other one gets a marker to tell them apart
        other = self.tmp / "other"
        other.mkdir()
        py2 = _fake_python_tar(other, "9.9.9", marker="other processor")
        self.ui = _fake_ui(self.tmp)
        self.run_file = linux_setup.build_setup(
            "9.9.9", {ARCH: (py, self.ui), OTHER: (py2, self.ui)}, out)
        self.home = self.tmp / "home"
        self.home.mkdir()

    def _run(self, *args, stdin="", rc=0, **extra):
        env = {**os.environ, "HOME": str(self.home), "DISPLAY": "", "WAYLAND_DISPLAY": "", **extra}
        for key in ("XDG_DATA_HOME", "XDG_CONFIG_HOME"):
            env.pop(key, None)
        res = subprocess.run(["sh", str(self.run_file), *args], input=stdin, env=env,
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(res.returncode, rc, res.stdout + res.stderr)
        return res.stdout

    def test_name_and_header(self):
        self.assertEqual(self.run_file.name, "SteamIdleAutomation-v9.9.9-Linux-Setup.run")
        head = self.run_file.read_bytes()[:2000]
        self.assertTrue(head.startswith(b"#!/bin/sh"))
        self.assertIn(b"__SIA_PAYLOAD_BELOW__", head)
        self.assertTrue(os.access(self.run_file, os.X_OK))

    def test_question_install_then_update(self):
        app = self.home / ".local/share/steam-idle-automation"
        self.assertIn("Cancelled.", self._run(stdin="n\n", rc=1))
        self.assertIn("Cancelled.", self._run(rc=1))  # nobody there to answer
        self.assertFalse(app.exists())
        self.assertIn("new installation (9.9.9)", self._run(stdin="\n"))
        self.assertEqual((app / ".sia-version").read_text().strip(), "9.9.9")
        (app / ".sia-version").write_text("9.9.8\n")
        self.assertIn("update 9.9.8 → 9.9.9", self._run("--yes"))
        self.assertTrue((self.home / ".local/share/applications/steam-idle-automation.desktop").is_file())

    def test_options_of_the_time_with_two_programs(self):
        """v2.3.2: scripts with --all or --python keep working, --flutter says what happened to it."""
        flutter = self.home / ".local/share/steam-idle-automation-flutter"
        flutter.mkdir(parents=True)
        (flutter / "steam_idle_preview").write_text("installed earlier")
        self._run("--yes", "--all")
        self._run("--python")
        self.assertIn("ended with v2.2.8", self._run("--yes", "--flutter", rc=2))
        self.assertEqual([f.name for f in flutter.iterdir()], ["steam_idle_preview"])  # left alone

    def _fake_path(self, **tools) -> str:
        """The normal PATH with some tools replaced by small scripts."""
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir(exist_ok=True)
        for name, body in tools.items():
            (bin_dir / name).write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
            (bin_dir / name).chmod(0o755)
        return f"{bin_dir}{os.pathsep}{os.environ['PATH']}"

    def test_only_this_processor_is_unpacked(self):
        self._run("--yes", "--python")
        exe = self.home / ".local/share/steam-idle-automation/SteamIdleAutomation"
        self.assertNotIn("other processor", exe.read_text())
        other = self._fake_path(uname="echo " + {"arm64": "aarch64"}.get(OTHER, OTHER))
        self._run("--yes", "--python", PATH=other)
        self.assertIn("other processor", exe.read_text())
        out = self._run("--yes", rc=2, PATH=self._fake_path(uname="echo riscv64"))
        self.assertIn("this computer is riscv64", out)

    def test_window_opens_and_installs_through_setup_sh(self):
        out = self._run(DISPLAY=":99")
        self.assertIn("Opening the Setup window", out)
        self.assertNotIn("now? [Y/n]", out)
        args = (self.home / "ui-args").read_text()
        self.assertIn("--version 9.9.9 --arch " + ("arm64" if ARCH == "arm64" else "x64"), args)
        status = (self.home / "status").read_text().splitlines()
        self.assertEqual([line.split("|")[0] for line in status], ["python"])
        self.assertTrue(all(len(line.split("|")) == 9 for line in status), status)
        self.assertEqual(status[0].split("|")[1], "")
        phases = [line for line in (self.home / "engine").read_text().splitlines() if line.startswith("@phase")]
        self.assertEqual(phases, ["@phase copy", "@phase register"])
        shortcut = self.home / "Desktop/steam-idle-automation.desktop"
        self.assertTrue(os.access(shortcut, os.X_OK))
        # a later update keeps the shortcut, --no-desktop takes it away
        self._run("--yes", "--python")
        self.assertTrue(shortcut.is_file())
        self._run("--yes", "--python", "--no-desktop")
        self.assertFalse(shortcut.exists())

    def _languages(self) -> list[str]:
        return sorted(f.stem for f in (self.home / ".local/share/steam-idle-automation/languages").glob("*.json"))

    def test_languages_of_the_system_or_the_chosen_ones(self):
        """v3.6.0: one file per language; English is always there, an update keeps the choice."""
        self._run("--yes", LC_ALL="de_AT.UTF-8")
        self.assertEqual(self._languages(), ["de", "en"])
        self._run("--yes", LC_ALL="fr_FR.UTF-8")                  # an update keeps what is there
        self.assertEqual(self._languages(), ["de", "en"])
        out = self._run(stdin="y\nFR, zh-tw nonsense\n", LC_ALL="C")
        self.assertIn("zh-TW", out)
        self.assertEqual(self._languages(), ["en", "fr", "zh-TW"])
        self._run("--yes", "--languages", "all")
        self.assertEqual(self._languages(), ["de", "en", "fr", "zh-CN", "zh-TW"])
        self._run("--yes", "--languages", "en")
        self.assertEqual(self._languages(), ["en"])

    def test_speaks_every_language_of_the_program(self):
        """v3.6.3: before that the questions were English for everybody."""
        for code in languages.setup_codes():
            text = languages.load(code)["setup"]
            with self.subTest(code=code):
                out = self._run("--lang", code, stdin="n\n", rc=1)
                self.assertIn(text["setup_sh_new"].format(version="9.9.9"), out)
                self.assertIn(text["setup_sh_cancelled"], out)
                self.assertNotRegex(out, r"\{\w+\}")
        self.assertIn("Abgebrochen.", self._run(stdin="nein\n", rc=1, LC_ALL="de_AT.UTF-8"))
        for answer in ("j", "Ja", "y"):
            self.assertIn("ist bereit.\n\nDu startest", self._run(stdin=f"{answer}\n\n", LC_ALL="de_AT.UTF-8"))
        self._run(DISPLAY=":99", LC_ALL="zh_HK.UTF-8")             # the window speaks the same one
        self.assertIn("--lang zh-TW", (self.home / "ui-args").read_text())
        self._run("--lang", "PT_br", DISPLAY=":99")
        self.assertIn("--lang pt-BR", (self.home / "ui-args").read_text())

    def test_nobody_loses_a_language_with_the_first_update(self):
        """Before v3.6.0 every language was inside the program and nothing says which one is used."""
        app = self.home / ".local/share/steam-idle-automation"
        app.mkdir(parents=True)
        (app / "SteamIdleAutomation").write_text("#!/bin/sh\n")
        (app / "SteamIdleAutomation").chmod(0o755)
        self._run("--yes", LC_ALL="zh_HK.UTF-8")
        self.assertEqual(self._languages(), ["de", "en", "fr", "zh-CN", "zh-TW"])
        shutil.rmtree(app / "languages")
        settings = self.home / "Documents/Steam Idle Automation"
        settings.mkdir(parents=True)
        (settings / "config.json").write_text('{\n  "language": "fr",\n  "language_autofetch": true\n}\n')
        self._run(DISPLAY=":99", LC_ALL="zh_HK.UTF-8")            # the window gets a suggestion
        self.assertEqual((self.home / "status").read_text().strip().split("|")[-1], "en,fr,zh-TW")

    def test_cancel_and_broken_window(self):
        path = self._fake_path(zenity="exit 0")
        self.assertIn("Cancelled.", self._run(rc=1, DISPLAY=":99", PATH=path, FAKE_UI="cancel"))
        self.assertFalse((self.home / ".local/share/steam-idle-automation").exists())
        out = self._run(DISPLAY=":99", PATH=path, FAKE_UI="crash")
        self.assertIn("goes on without it", out)
        self.assertTrue((self.home / ".local/share/steam-idle-automation/SteamIdleAutomation").is_file())

    def test_a_failed_installation_never_looks_like_a_success(self):
        """v3.6.8: scripts only see the exit code."""
        out = self._run(rc=1, DISPLAY=":99", FAKE_UI="fail")
        self.assertIn("The installation failed.", out)
        self.assertNotIn("goes on without it", out)               # the window has done its work, nothing starts over
        apps = self.home / ".local/share/applications"
        apps.parent.mkdir(parents=True, exist_ok=True)
        apps.write_text("in the way")
        self.assertIn("The installation failed.", self._run("--yes", rc=1))
        apps.unlink()
        self._run("--yes")

    def test_without_questions_the_desktop_stays_as_it_is(self):
        shortcut = self.home / "Desktop/steam-idle-automation.desktop"
        self._run("--yes")
        self.assertFalse(shortcut.exists())
        self._run("--yes", "--desktop")
        self._run("--yes")
        self.assertTrue(shortcut.is_file())
        shortcut.unlink()
        self._run("--yes")
        self.assertFalse(shortcut.exists())

    def test_running_copy_is_closed_but_not_the_ai_bridge(self):
        self._run("--yes", "--python")
        exe = self.home / ".local/share/steam-idle-automation/SteamIdleAutomation"
        exe.write_text("#!/usr/bin/env bash\nwhile :; do sleep 0.2; done\n", encoding="utf-8")
        window = subprocess.Popen([str(exe)])
        bridge = subprocess.Popen([str(exe), "--mcp"])
        self.addCleanup(bridge.wait)
        self.addCleanup(bridge.kill)
        self._run("--yes", "--python")
        self.assertIsNotNone(window.wait(timeout=5))
        self.assertIsNone(bridge.poll())

    def _live_program(self, answer: str) -> tuple[subprocess.Popen, subprocess.Popen]:
        """A pretend window that knows the conversation of setup_live.py, and a pretend game."""
        self._run("--yes", "--python")
        exe = self.home / ".local/share/steam-idle-automation/SteamIdleAutomation"
        log = self.home / "window.log"
        exe.write_text(f"""#!/usr/bin/env bash
{{  # read as a whole: the file is replaced while it runs
if [ "${{1:-}}" = --worker ]; then while :; do sleep 0.2; done; fi
d="$(dirname "$0").sia-live"; mkdir -p "$d"; touch "$d/Live-$$"
while [ ! -s "$d/request.json" ]; do sleep 0.05; done
token="$(sed 's/.*"token":"\\([0-9A-Za-z]*\\)".*/\\1/' "$d/request.json")"
{answer}
touch "$d/Ready-$$-$token"
while [ -e "$d/request.json" ]; do sleep 0.05; done
echo "back, version $(cat "$(dirname "$0")/.sia-version")" > "{log}"
rm -rf "$d"
exit
}}
""", encoding="utf-8")
        game = subprocess.Popen([str(exe), "--worker"])
        window = subprocess.Popen([str(exe)])
        for proc in (game, window):
            self.addCleanup(proc.wait)
            self.addCleanup(proc.kill)
        live = Path(f"{exe.parent}.sia-live") / f"Live-{window.pid}"
        for _ in range(100):
            if live.exists():
                break
            time.sleep(0.05)
        (exe.parent / ".sia-version").write_text("9.9.8\n")
        return window, game

    def test_running_program_is_updated_without_stopping_its_games(self):
        window, game = self._live_program('touch "$d/Heard-$$-$token"')
        out = self._run("--yes", "--python")
        self.assertIn("keep running", out)
        self.assertEqual(window.wait(timeout=5), 0)
        self.assertEqual((self.home / "window.log").read_text(), "back, version 9.9.9\n")
        self.assertIsNone(game.poll())

    def test_switched_off_or_refused_the_program_is_closed_as_before(self):
        window, game = self._live_program("exit_soon=1")
        self._run("--yes", "--python", "--close")
        self.assertNotEqual(window.wait(timeout=5), 0)
        self.assertIsNotNone(game.wait(timeout=5))
        window, game = self._live_program('touch "$d/Heard-$$-$token"; sleep 1; rm "$d/Heard-$$-$token"; sleep 60')
        self.assertIn("closed as before", self._run("--yes", "--python"))
        self.assertNotEqual(window.wait(timeout=5), 0)
        self.assertIsNotNone(game.wait(timeout=5))
        self.assertFalse((self.home / ".local/share/steam-idle-automation.sia-live/request.json").exists())


class MacSetupNamesTest(unittest.TestCase):
    def test_the_readme_in_the_dmg_names_the_app(self):
        text = macos_setup.readme("9.9.9")
        self.assertIn("Drag SteamIdleAutomation.app into", text)
        for language in (row for row in languages.catalog() if row["code"] in languages.setup_codes()):      # v3.6.3
            self.assertIn(f"--- {language['name']} ---", text)

    def test_release_ships_desktop_setups(self):
        wf = ((ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
              + (ROOT / ".github/workflows/mac-files.yml").read_text(encoding="utf-8")  # v1.5.1: Macs come later
              + (ROOT / "packaging/release_notes.py").read_text(encoding="utf-8"))  # v1.5.1: the links
        for needle in ("macos_setup.py --version", "linux_setup.py setup", "macOS-Setup.dmg",
                       "Linux-Setup.run", "installer_ui"):
            with self.subTest(needle=needle):
                self.assertIn(needle, wf)


if __name__ == "__main__":
    unittest.main()
