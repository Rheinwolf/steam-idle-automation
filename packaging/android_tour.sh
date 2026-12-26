#!/usr/bin/env bash
# Installs the finished Android app on the connected emulator and walks through every page (v4.8.8).
#   packaging/android_tour.sh OUTPUT_FOLDER
# Needs a running emulator and the APKs of
#   ./gradlew :app:assembleRelease -Psia.version=9.9.9 -Psia.updates=http://10.0.2.2:18791   copied to  mobile/android-native/update.apk
#   ./gradlew :app:assembleRelease -Psia.version=5.1.0 -Psia.updates=http://10.0.2.2:18791   copied to  mobile/android-native/old.apk
#   ./gradlew :app:assembleRelease :tour:assembleRelease -Psia.updates=http://10.0.2.2:18791
# At the end the app updates itself to that 9.9.9 from a pretend GitHub (v4.9.0) and goes back again, on Android 10 and
# newer also to the 5.1.0, for which it has to be uninstalled (v5.1.3).
# The app talks to the real remote server of the PC program with made-up games. Pictures and the phone's log land
# in the output folder. NEVER run it with a real phone attached: it removes the app and its pairings first.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$(mkdir -p "$1" && cd "$1" && pwd)"
app=io.github.rheinwolf.steamidle.remote
tour=io.github.rheinwolf.steamidle.tour
apks="$root/mobile/android-native"
[[ "$(adb get-serialno)" == emulator-* ]] || { echo "only for an emulator"; exit 1; }

# TEMPORARY: does this Android trust GitHub, and does GitHub still answer this computer without signing in?
adb pull /system/etc/security/cacerts "$out/roots" > /dev/null 2>&1 || true
cat "$out"/roots/* | sed -n '/BEGIN CERT/,/END CERT/p' > "$out/roots.pem"; rm -rf "$out/roots"
echo "roots on this Android: $(grep -c 'BEGIN CERT' "$out/roots.pem")"
for h in api.github.com github.com raw.githubusercontent.com release-assets.githubusercontent.com; do
  echo "== $h"; curl -sS -o /dev/null -w '%{http_code} trusted\n' --cacert "$out/roots.pem" --capath /nonexistent "https://$h/" || true
  echo | openssl s_client -connect "$h:443" -servername "$h" 2> /dev/null | grep -E '^ *[0-9] s:|^ +i:' || true
done
curl -s https://api.github.com/rate_limit | head -8 || true

python3 -u "$root/mobile/tool/fake_pc.py" --port 18790 --tls --signed-in --outage good > "$out/fake_pc.log" 2>&1 & pc=$!
trap 'kill $pc ${github:-} 2>/dev/null || true' EXIT
for _ in $(seq 40); do grep -q fingerprint "$out/fake_pc.log" && break; sleep 0.5; done
# the link carries the fingerprint the way the QR code does: base64url
print="$(python3 -c 'import base64,re,sys; print(base64.urlsafe_b64encode(bytes.fromhex(re.search("fingerprint (\\w+)", open(sys.argv[1]).read())[1])).decode().rstrip("="))' "$out/fake_pc.log")"
[ -n "$print" ] || { cat "$out/fake_pc.log"; exit 1; }

adb uninstall "$app" > /dev/null 2>&1 || true
adb install -r "$apks/app/build/outputs/apk/release/app-release.apk"
adb install -r "$apks/tour/build/outputs/apk/release/tour-release.apk"
# Google's Messenger likes to crash on the old emulator and lays its window over the app
adb shell pm disable-user --user 0 com.google.android.apps.messaging > /dev/null 2>&1 || true
adb logcat -c || true
run() { # NAME OF THE TEST, then the arguments
  local test="$1"; shift
  adb shell "am instrument -w -e class $tour.TourTest#$test $* $tour/androidx.test.runner.AndroidJUnitRunner" | tee "$out/$test.log"
  grep -q '^OK (' "$out/$test.log"
}
good=1
# 10.0.2.2 is the computer the emulator runs on
run everyPage "-e pc 'https://10.0.2.2:18790/?t=TESTTEST&fp=$print&s=test-pair-secret'" || good=
adb pull "/sdcard/Android/data/$tour/files/tour" "$out/pictures" || true

if [ -n "$good" ]; then
  version="$(tr -d '[:space:]' < "$root/VERSION")"
  python3 -u "$root/mobile/tool/fake_github.py" --port 18791 "9.9.9=$apks/update.apk" "$version=$apks/app/build/outputs/apk/release/app-release.apk" "5.1.0=$apks/old.apk" > "$out/fake_github.log" 2>&1 & github=$!
  # what a person does once: "allow from this source" (Android 8 and newer), "unknown sources" (Android 7)
  adb shell am force-stop "$app"
  if [ "$(adb shell getprop ro.build.version.sdk | tr -d '\r')" -ge 26 ]; then adb shell appops set "$app" REQUEST_INSTALL_PACKAGES allow
  else adb shell settings put secure install_non_market_apps 1; adb shell settings put global package_verifier_enable 0; fi
  run updatesItself "-e new 9.9.9" || good=
  [ -z "$good" ] || run goesBack "-e old $version" || good=
  if [ -n "$good" ] && [ "$(adb shell getprop ro.build.version.sdk | tr -d '\r')" -ge 29 ]; then
    # the new installation above kept the permission; the file has to outlive the app and still be the genuine one
    if run goesFarBack "-e old 5.1.0" && adb pull "/sdcard/Download/SteamIdleAutomation-v5.1.0-Android.apk" "$out/kept.apk" && cmp "$out/kept.apk" "$apks/old.apk"; then
      adb install "$out/kept.apk" || good=
      rm -f "$out/kept.apk"
    else good=; fi
  fi
  adb pull "/sdcard/Android/data/$tour/files/tour" "$out/pictures-update" || true
fi
adb logcat -d > "$out/logcat.log" || true
if [ -z "$good" ]; then
  grep -E "AndroidRuntime|FATAL|PackageInstaller" "$out/logcat.log" | head -60 || true
  exit 1
fi
