#!/usr/bin/env bash
# Builds the native iPhone app (SwiftUI, Liquid Glass on iOS 26) as an UNSIGNED .ipa
# for Sideloadly/AltStore (v3.8.5). Used by release.yml and ios-native.yml (pull requests).
#   packaging/build_ios_native.sh <version> <out.ipa> [--test]
# Needs macOS with Xcode 26 or newer (the iOS 26 SDK has the Liquid Glass API; the app
# itself runs from iOS 17 and draws frosted glass there).
set -euo pipefail
v="${1:?usage: build_ios_native.sh <version> <out.ipa> [--test]}"
out="${2:?usage: build_ios_native.sh <version> <out.ipa> [--test]}"
test_too="${3:-}"
root="$(cd "$(dirname "$0")/.." && pwd)"
IFS=. read -r a b c <<< "$v"
build=$((a * 10000 + b * 100 + c))

# newest Xcode 26+ on the runner
xc=""
for app in $(ls -d /Applications/Xcode_2[6-9]*.app /Applications/Xcode_[3-9]*.app /Applications/Xcode.app 2>/dev/null | sort -V); do
  ver="$("$app/Contents/Developer/usr/bin/xcodebuild" -version 2>/dev/null | head -1 | awk '{print $2}')" || continue
  major="${ver%%.*}"
  if [ -n "$major" ] && [ "$major" -ge 26 ] 2>/dev/null; then xc="$app"; fi
done
if [ -z "$xc" ]; then echo "::error::no Xcode 26 or newer on this runner"; ls /Applications; exit 1; fi
export DEVELOPER_DIR="$xc/Contents/Developer"
xcodebuild -version

command -v xcodegen >/dev/null || brew install xcodegen
cd "$root/mobile/ios-native"
xcodegen generate --quiet

if [ "$test_too" = "--test" ]; then
  udid="$(xcrun simctl list devices available -j | python3 -c '
import json, sys
d = json.load(sys.stdin)["devices"]
best = None
for rt, devs in d.items():
    if "iOS" not in rt: continue
    ver = tuple(int(x) for x in rt.rsplit("iOS-", 1)[-1].split("-") if x.isdigit())
    for dev in devs:
        if dev["name"].startswith("iPhone") and (best is None or ver > best[0]):
            best = (ver, dev["udid"])
print(best[1] if best else "")')"
  if [ -z "$udid" ]; then echo "::error::no iPhone simulator"; xcrun simctl list devices; exit 1; fi
  xcodebuild test -project SIARemote.xcodeproj -scheme SIARemote -destination "id=$udid" \
    -derivedDataPath build/test CODE_SIGNING_ALLOWED=NO MARKETING_VERSION="$v" CURRENT_PROJECT_VERSION="$build" | tail -80
  test "${PIPESTATUS[0]}" -eq 0
fi

xcodebuild build -project SIARemote.xcodeproj -scheme SIARemote -configuration Release -sdk iphoneos \
  -destination 'generic/platform=iOS' -derivedDataPath build/device \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" \
  MARKETING_VERSION="$v" CURRENT_PROJECT_VERSION="$build" | tail -40
test "${PIPESTATUS[0]}" -eq 0

app="build/device/Build/Products/Release-iphoneos/SIARemote.app"
test -x "$app/SIARemote"
echo "--- app bundle"; ls "$app"
/usr/libexec/PlistBuddy -c "Print :CFBundleShortVersionString" "$app/Info.plist"
/usr/libexec/PlistBuddy -c "Print :CFBundleIcons" "$app/Info.plist" || echo "::warning::no CFBundleIcons in Info.plist"
test -f "$app/strings/en.tsv" || { echo "::error::text tables missing in the app"; exit 1; }
# the app icon (light, dark, tinted and the iOS 26 Liquid Glass icon) is compiled into Assets.car
xcrun --sdk iphoneos assetutil --info "$app/Assets.car" | python3 -c '
import json, sys
info = json.load(sys.stdin)
names = sorted({(e.get("Name", ""), e.get("Appearance", ""), e.get("AssetType", "")) for e in info if "Icon" in e.get("Name", "")})
for n in names: print("icon:", *n)
if not names: sys.exit("::error::no app icon in Assets.car")'

rm -rf Payload && mkdir Payload
cp -R "$app" Payload/
mkdir -p "$(dirname "$out")"
rm -f "$out"
zip -qry "$out" Payload
ls -l "$out"
