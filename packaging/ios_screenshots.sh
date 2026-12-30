#!/usr/bin/env bash
# Pictures of the native iPhone app in the simulator, against the pretend PC (v2.0.5).
#   packaging/ios_screenshots.sh <out folder> [languages, default "de"]
set -euo pipefail
out="${1:?usage: ios_screenshots.sh <out folder> [languages]}"; langs="${2:-de}"
root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$out"; out="$(cd "$out" && pwd)"
source "$root/packaging/xcode_27.sh"
cd "$root/mobile/ios-native"
command -v xcodegen >/dev/null || brew install xcodegen
xcodegen generate --quiet
udid="$(python3 "$root/packaging/ios_simulator.py")"
xcodebuild build -project SIARemote.xcodeproj -scheme SIARemote -configuration Debug -destination "id=$udid" \
  -derivedDataPath build/shots CODE_SIGNING_ALLOWED=NO > build.log 2>&1 || { grep -E 'error:|warning: unre' build.log | sort -u | head -80; exit 1; }
grep -E 'warning:' build.log | grep SIARemote/ | sort -u | head -30 || true
app="build/shots/Build/Products/Debug-iphonesimulator/SIARemote.app"
id=io.github.rheinwolf.steamidle.remote

python3 "$root/mobile/tool/fake_pc.py" --port 18765 --signed-in > "$out/fake_pc.log" 2>&1 & pc=$!
python3 "$root/mobile/tool/fake_pc.py" --port 18766 --signed-in --outage good > "$out/fake_pc_outage.log" 2>&1 & pc2=$!   # v2.5.1
python3 "$root/mobile/tool/fake_pc.py" --port 18764 --signed-in --tripwire bad > "$out/fake_pc_tripwire.log" 2>&1 & pc3=$!   # v2.8.6
# v2.9.8: the settings of the program only travel encrypted, so this one has a certificate
tls=""; pc4=""
venv="$(mktemp -d)"
if python3 -m venv "$venv" && "$venv/bin/pip" install -q "cryptography>=47"; then
  "$venv/bin/python" "$root/mobile/tool/fake_pc.py" --port 18763 --signed-in --tls > "$out/fake_pc_tls.log" 2>&1 & pc4=$!
  for _ in $(seq 20); do tls="$(sed -n 's/.*fingerprint //p' "$out/fake_pc_tls.log" | python3 -c 'import base64,sys; print(base64.urlsafe_b64encode(bytes.fromhex(sys.stdin.read().strip())).decode().rstrip("="))')"; [ -z "$tls" ] || break; sleep 1; done
fi
trap 'kill $pc $pc2 $pc3 $pc4 2>/dev/null || true' EXIT
xcrun simctl boot "$udid" || true
xcrun simctl bootstatus "$udid" -b
xcrun simctl status_bar "$udid" override --time 9:41 --batteryState charged --batteryLevel 100 --wifiBars 3 --cellularBars 4 || true
for lang in $langs; do
  for page in log outage home main home+ playtime achievements free library review review/card review/shift review/duty review/medal review/letter review/replay review/replay+ rank party party+ tripwire tripwire+ events perfect perfect+ ping internet changelog widget widget+ voice voice/game voice/unlock game/1245620 game/1245620+ start demo demo/library demo/friends demo/friend demo/feats demo/friendfeats demo/gamefeats/900000001 demo/paid demo/wishes demo/saves demo/shots demo/shotsof/900000102 demo/room demo/diary demo/trophies demo/pile demo/downloads demo/gone demo/addons demo/launch demo/players demo/night demo/cloud demo/jotter demo/shops demo/companions demo/mods demo/level demo/steamcheck demo/buy demo/buyset/900000001 demo/review demo/review/card demo/game/900000001 demo/widget demo/chats demo/talk/pc demo/phones demo/invite options options-run boom; do
    xcrun simctl uninstall "$udid" "$id" || true
    xcrun simctl install "$udid" "$app"
    # v2.0.6: "start" = nothing paired yet, "demo…" = the built-in demo (pictures for AltStore, invented games only)
    unset SIMCTL_CHILD_SIA_PAIR SIMCTL_CHILD_SIA_DEMO SIMCTL_CHILD_SIA_ROUTE SIMCTL_CHILD_SIA_BOTTOM SIMCTL_CHILD_SIA_MAIN SIMCTL_CHILD_SIA_TAB SIMCTL_CHILD_SIA_SAY
    [ "${page%+}" = "$page" ] || export SIMCTL_CHILD_SIA_BOTTOM=1
    case "$page" in
      start) ;;
      log) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18765/?t=TESTTEST" SIMCTL_CHILD_SIA_TAB=log ;; # v2.4.8: also as a video
      tripwire*) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18764/?t=TESTTEST" SIMCTL_CHILD_SIA_ROUTE="steamidle://${page%+}" ;; # its own PC, which has something to say
      outage) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18766/?t=TESTTEST" ;;
      main) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18765/?t=TESTTEST" SIMCTL_CHILD_SIA_MAIN=1 ;; # v2.2.4: no arrow to the overview
      options*) export SIMCTL_CHILD_SIA_PAIR="https://127.0.0.1:18763/?t=TESTTEST&fp=$tls" SIMCTL_CHILD_SIA_TAB="$page" ;; # v2.9.8
      voice*) # v3.1.1: what was said, without a microphone
        case "$page" in voice/game) say="Hollow Knight starten" ;; voice/unlock) say="Erfolge starten" ;; *) say="" ;; esac
        export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18765/?t=TESTTEST" SIMCTL_CHILD_SIA_ROUTE="steamidle://voice" SIMCTL_CHILD_SIA_SAY="$say" ;;
      boom) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18765/?t=TESTTEST" SIMCTL_CHILD_SIA_TAB=boom ;; # v3.0.2: the green page
      demo) export SIMCTL_CHILD_SIA_DEMO=1 ;;
      demo/phones|demo/invite) export SIMCTL_CHILD_SIA_DEMO=1 SIMCTL_CHILD_SIA_TAB="${page#demo/}" ;; # v2.8.8
      demo/*) export SIMCTL_CHILD_SIA_DEMO=1 SIMCTL_CHILD_SIA_ROUTE="steamidle://${page#demo/}" ;;
      *) export SIMCTL_CHILD_SIA_PAIR="http://127.0.0.1:18765/?t=TESTTEST" SIMCTL_CHILD_SIA_ROUTE="steamidle://${page%+}" ;;
    esac
    video=""
    if [ "$page" = log ]; then
      xcrun simctl io "$udid" recordVideo --codec h264 --force "$out/$lang-log.mp4" 2> "$out/video.log" & video=$!
      # a slow Mac needs many seconds; stopped before it records, simctl never ends (v2.5.8)
      for _ in $(seq 60); do ! grep -q "Recording started" "$out/video.log" || break; sleep 1; done
    fi
    xcrun simctl launch "$udid" "$id" -AppleLanguages "($lang)" -AppleLocale "$lang"
    sleep 9
    [ -z "$video" ] || { kill -INT "$video"; (sleep 60; kill -9 "$video" 2>/dev/null) & wait "$video" || true; }
    xcrun simctl io "$udid" screenshot "$out/$lang-$(echo "$page" | tr / - | sed "s/+$/-end/").png"
  done
  # another app in front: now the Live Activity sits in the Dynamic Island
  xcrun simctl launch "$udid" com.apple.Preferences || true
  sleep 15
  xcrun simctl io "$udid" screenshot "$out/$lang-island.png"
  xcrun simctl spawn "$udid" log show --last 2m --style compact --predicate 'subsystem CONTAINS[c] "activitykit"' 2>/dev/null \
    | grep -i steamidle | tail -15 | cut -c1-300 || true
  xcrun simctl terminate "$udid" com.apple.Preferences || true
done
xcrun simctl shutdown "$udid" || true

# v2.0.6: the demo on the 13-inch iPad, a size Apple asks for because the app also runs there
if pad="$(python3 "$root/packaging/ios_simulator.py" ipad)"; then
  # before the start: what is set while a simulator boots beats what a later launch sets
  unset SIMCTL_CHILD_SIA_PAIR SIMCTL_CHILD_SIA_DEMO SIMCTL_CHILD_SIA_ROUTE SIMCTL_CHILD_SIA_BOTTOM
  xcrun simctl boot "$pad" || true
  xcrun simctl bootstatus "$pad" -b
  xcrun simctl status_bar "$pad" override --time 9:41 --batteryState charged --batteryLevel 100 --wifiBars 3 || true
  for lang in $langs; do
    for page in home library game/900000001; do
      xcrun simctl uninstall "$pad" "$id" || true
      xcrun simctl install "$pad" "$app"
      SIMCTL_CHILD_SIA_DEMO=1 SIMCTL_CHILD_SIA_ROUTE="steamidle://$page" xcrun simctl launch "$pad" "$id" -AppleLanguages "($lang)" -AppleLocale "$lang"
      sleep 12
      xcrun simctl io "$pad" screenshot "$out/$lang-ipad-${page//\//-}.png"
    done
  done
  xcrun simctl shutdown "$pad" || true
fi
ls -l "$out"
