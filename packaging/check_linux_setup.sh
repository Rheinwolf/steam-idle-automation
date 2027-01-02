#!/usr/bin/env bash
# Tries a finished Linux Setup in an empty home folder (v1.6.0): questions in the terminal,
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
# v4.0.0: the exit code of the window itself. xvfb-run ends with 5 when it cannot tidy up its own folder.
window() {
  rm -f "$work/code"
  timeout 180 xvfb-run -a -s "-screen 0 1280x800x24" sh -c 'rc=0; sh "$1" --autopilot || rc=$?; echo "$rc" > "$2"' - "$run" "$work/code" || true
  return "$(cat "$work/code" 2>/dev/null || echo 124)"
}

echo "== in the terminal: no, then yes"
rc=0; echo n | env -u DISPLAY -u WAYLAND_DISPLAY sh "$run" || rc=$?
[ "$rc" = 1 ] && [ ! -e "$app" ] || fail "a No must not install anything (exit $rc)"
echo y | env -u DISPLAY -u WAYLAND_DISPLAY LC_ALL=de_DE.UTF-8 sh "$run" | tee "$work/first.txt"
grep -q "Neuinstallation ($v)" "$work/first.txt" || fail "German system, but the Setup does not speak German"
test -x "$app/SteamIdleAutomation"
# v3.6.0: the language of the system and English, one file each
# v3.6.9: the dialects are there too, but nobody is asked about them
dialects="$(grep -l '"dialect_of"' "$app"/languages/*.json | xargs -n1 basename)"
[ -n "$dialects" ] || fail "no dialect was installed"
languages() { (cd "$app/languages" && ls *.json | grep -vxF "$dialects" | xargs); }
[ "$(languages)" = "de.json en.json" ] || fail "German system, but the languages are: $(languages)"

echo "== animated window: updates the program by itself"
echo 0.0.0 > "$app/.sia-version"
rc=0; window || rc=$?
[ "$rc" = 0 ] || fail "the Setup window ended with $rc"
# only the window writes this log: without it the questions in the terminal did the work
test -s "$H/.cache/steam-idle-automation-setup/python.log" || fail "the Setup window did not open"
[ "$(cat "$app/.sia-version")" = "$v" ] || fail "the window did not update the program"

echo "== without questions"
echo 0.0.0 > "$app/.sia-version"
sh "$run" --yes | tee "$work/second.txt"
grep -q "update 0.0.0 → $v" "$work/second.txt"
test -f "$data/applications/steam-idle-automation.desktop"
[ "$(languages)" = "de.json en.json" ] || fail "an update changed the languages: $(languages)"
sh "$run" --yes --languages fr,zh-TW > /dev/null
[ "$(languages)" = "en.json fr.json zh-TW.json" ] || fail "chosen fr and zh-TW, there: $(languages)"
one="$(echo "$dialects" | head -n1)"
rm "$app/languages/$one"
sh "$run" --yes > /dev/null
[ ! -e "$app/languages/$one" ] || fail "an update brought back a dialect that was removed"
[ "$(grep -l '"dialect_of"' "$app"/languages/*.json | wc -l)" = "$(($(echo "$dialects" | wc -l) - 1))" ] || fail "an update lost a dialect"

echo "== without questions the desktop stays as it is"
icon="$H/Desktop/steam-idle-automation.desktop"
sh "$run" --yes --no-desktop > /dev/null
sh "$run" --yes > /dev/null
[ ! -e "$icon" ] || fail "an update brought back a shortcut that was not wanted"
sh "$run" --yes --desktop > /dev/null
sh "$run" --yes > /dev/null
[ -e "$icon" ] || fail "an update removed the desktop shortcut"

echo "== a failure is not a success"
mv "$data/applications" "$work/applications"
echo "in the way" > "$data/applications"
rc=0; sh "$run" --yes > "$work/failed.txt" 2>&1 || rc=$?
[ "$rc" != 0 ] || fail "the installation failed, but the Setup ended with 0"
grep -q "The installation failed." "$work/failed.txt"
rc=0; window > "$work/failed.txt" 2>&1 || rc=$?
[ "$rc" = 3 ] || fail "the installation failed, but the Setup window ended with $rc"
rm "$data/applications"
mv "$work/applications" "$data/applications"
sh "$run" --yes > /dev/null
echo "OK: $(basename "$run") installs and updates the program, in the terminal and in its window."
