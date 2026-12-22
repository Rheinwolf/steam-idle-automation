#!/usr/bin/env bash
# Tries a finished Linux Setup in an empty home folder (v4.0.3): text menu, animated window,
# --yes, and starts the installed Flutter program. Used by tests.yml and release.yml.
set -euo pipefail
run="${1:?usage: check_linux_setup.sh <Setup.run> <version>}"
v="${2:?version missing}"
work="$(mktemp -d)"
H="$work/home"
mkdir "$H"
data="$H/.local/share"
export HOME="$H" XDG_DATA_HOME="$data"
fail() { echo "::error::$1"; exit 1; }

echo "== text menu, Flutter only"
echo 2 | env -u DISPLAY -u WAYLAND_DISPLAY sh "$run" | tee "$work/first.txt"
grep -q "Flutter-Dart: new install ($v)" "$work/first.txt"
test ! -e "$data/steam-idle-automation"

echo "== animated window: updates Flutter by itself (it is the only one installed)"
echo 0.0.0 > "$data/steam-idle-automation-flutter/.sia-version"
rc=0; timeout 180 xvfb-run -a -s "-screen 0 1280x800x24" sh "$run" --autopilot || rc=$?
[ "$rc" = 0 ] || fail "the Setup window ended with $rc"
# only the window writes this log: without it the text menu did the work
test -s "$H/.cache/steam-idle-automation-setup/flutter.log" || fail "the Setup window did not open"
[ "$(cat "$data/steam-idle-automation-flutter/.sia-version")" = "$v" ] || fail "the window did not update Flutter"
test ! -e "$data/steam-idle-automation"

echo "== both programs without questions"
echo 0.0.0 > "$data/steam-idle-automation-flutter/.sia-version"
sh "$run" --yes --all | tee "$work/second.txt"
grep -q "Flutter-Dart: update 0.0.0 → $v" "$work/second.txt"
grep -q "Python-Tkinter: new install ($v)" "$work/second.txt"
test -x "$data/steam-idle-automation/SteamIdleAutomation"
test -x "$data/steam-idle-automation-flutter/steam_worker"
test -f "$data/applications/steam-idle-automation-flutter.desktop"

echo "== the installed Flutter program runs"
rc=0; xvfb-run -a timeout 20 "$H/.local/bin/steam-idle-automation-flutter" || rc=$?
[ "$rc" = 124 ] || fail "the installed Flutter app ended early (exit $rc)"
echo "OK: $(basename "$run") installs and updates both programs, as text and in its window."
