#!/usr/bin/env bash
# Installs the finished Android app on the connected emulator and walks through every page (v4.8.8).
#   packaging/android_tour.sh OUTPUT_FOLDER
# Needs the APKs of  mobile/android-native/gradlew :app:assembleRelease :tour:assembleRelease  and a running emulator.
# The app talks to the real remote server of the PC program with made-up games. Pictures and the phone's log land
# in the output folder. NEVER run it with a real phone attached: it removes the app and its pairings first.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$(mkdir -p "$1" && cd "$1" && pwd)"
app=io.github.rheinwolf.steamidle.remote
tour=io.github.rheinwolf.steamidle.tour
apks="$root/mobile/android-native"
[[ "$(adb get-serialno)" == emulator-* ]] || { echo "only for an emulator"; exit 1; }

python3 -u "$root/mobile/tool/fake_pc.py" --port 18790 --tls --signed-in --outage good > "$out/fake_pc.log" 2>&1 & pc=$!
trap 'kill $pc 2>/dev/null || true' EXIT
for _ in $(seq 40); do grep -q fingerprint "$out/fake_pc.log" && break; sleep 0.5; done
# the link carries the fingerprint the way the QR code does: base64url
print="$(python3 -c 'import base64,re,sys; print(base64.urlsafe_b64encode(bytes.fromhex(re.search("fingerprint (\\w+)", open(sys.argv[1]).read())[1])).decode().rstrip("="))' "$out/fake_pc.log")"
[ -n "$print" ] || { cat "$out/fake_pc.log"; exit 1; }

adb uninstall "$app" > /dev/null 2>&1 || true
adb install -r "$apks/app/build/outputs/apk/release/app-release.apk"
adb install -r "$apks/tour/build/outputs/apk/release/tour-release.apk"
adb logcat -c || true
# 10.0.2.2 is the computer the emulator runs on
adb shell "am instrument -w -e pc 'https://10.0.2.2:18790/?t=TESTTEST&fp=$print&s=test-pair-secret' $tour/androidx.test.runner.AndroidJUnitRunner" | tee "$out/tour.log"
adb logcat -d > "$out/logcat.log" || true
adb pull "/sdcard/Android/data/$tour/files/tour" "$out/pictures" || true
if ! grep -q '^OK (' "$out/tour.log"; then
  grep -E "AndroidRuntime|FATAL" "$out/logcat.log" | head -60 || true
  exit 1
fi
