#!/usr/bin/env bash
# Tries a finished Linux Setup in an empty home folder (v4.0.3): questions in the terminal,
# animated window, --yes. Used by tests.yml and release.yml.
#   check_linux_setup.sh --packages    what a clean Ubuntu needs for the check: like a normal
#                                      desktop, WITHOUT the packages for building programs
set -euo pipefail
if [ "${1:-}" = "--packages" ]; then
  # The window loads EGL and GLES only when it opens, no other package brings them along.
  echo "xvfb xauth libgtk-3-0t64 libegl1 libgles2 libgl1-mesa-dri"
  exit 0
fi
run="${1:?usage: check_linux_setup.sh <Setup.run> <version>}"
v="${2:?version missing}"
work="$(mktemp -d)"
H="$work/home"
mkdir "$H"
data="$H/.local/share"
app="$data/steam-idle-automation"
export HOME="$H" XDG_DATA_HOME="$data"
fail() { echo "::error::$1"; exit 1; }

echo "== in the terminal: no, then yes"
rc=0; echo n | env -u DISPLAY -u WAYLAND_DISPLAY sh "$run" || rc=$?
[ "$rc" = 1 ] && [ ! -e "$app" ] || fail "a No must not install anything (exit $rc)"
echo y | env -u DISPLAY -u WAYLAND_DISPLAY sh "$run" | tee "$work/first.txt"
grep -q "new install ($v)" "$work/first.txt"
test -x "$app/SteamIdleAutomation"

echo "== animated window: updates the program by itself"
echo 0.0.0 > "$app/.sia-version"
rc=0; timeout 180 xvfb-run -a -s "-screen 0 1280x800x24" sh "$run" --autopilot || rc=$?
[ "$rc" = 0 ] || fail "the Setup window ended with $rc"
# only the window writes this log: without it the questions in the terminal did the work
test -s "$H/.cache/steam-idle-automation-setup/python.log" || fail "the Setup window did not open"
[ "$(cat "$app/.sia-version")" = "$v" ] || fail "the window did not update the program"

echo "== without questions"
echo 0.0.0 > "$app/.sia-version"
sh "$run" --yes | tee "$work/second.txt"
grep -q "update 0.0.0 → $v" "$work/second.txt"
test -f "$data/applications/steam-idle-automation.desktop"
echo "OK: $(basename "$run") installs and updates the program, in the terminal and in its window."
