#!/usr/bin/env bash
# Builds the native iPhone app (SwiftUI, Liquid Glass from iOS 26) as an UNSIGNED .ipa
# for Sideloadly/AltStore (v1.4.2). Used by mac-files.yml (after a release).
#   packaging/build_ios_native.sh <version> <out.ipa> [--test]
# Needs macOS with Xcode 27 or newer (the iOS 27 SDK; the app itself runs from iOS 17 and
# draws frosted glass there).
set -euo pipefail
v="${1:?usage: build_ios_native.sh <version> <out.ipa> [--test]}"
out="${2:?usage: build_ios_native.sh <version> <out.ipa> [--test]}"
test_too="${3:-}"
root="$(cd "$(dirname "$0")/.." && pwd)"
IFS=. read -r a b c <<< "$v"
build=$((a * 10000 + b * 100 + c))

source "$root/packaging/xcode_27.sh"

command -v xcodegen >/dev/null || brew install xcodegen
cd "$root/mobile/ios-native"
xcodegen generate --quiet

if [ "$test_too" = "--test" ]; then
  udid="$(python3 "$root/packaging/ios_simulator.py")"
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
test -x "$app/PlugIns/SIAWidgets.appex/SIAWidgets" || { echo "::error::Live Activity and widgets missing in the app"; exit 1; }
test -d "$app/Metadata.appintents" || { echo "::error::Siri and Shortcuts missing in the app"; exit 1; }
test -f "$app/strings/en.tsv" || { echo "::error::text tables missing in the app"; exit 1; }
# the app icon (light, dark, tinted and the iOS 26 Liquid Glass icon) is compiled into Assets.car
xcrun --sdk iphoneos assetutil --info "$app/Assets.car" | python3 -c '
import json, sys
info = json.load(sys.stdin)
names = sorted({(e.get("Name", ""), e.get("Appearance", ""), e.get("AssetType", "")) for e in info if "Icon" in e.get("Name", "")})
for n in names: print("icon:", *n)
if not names: sys.exit("::error::no app icon in Assets.car")'

# v3.1.3: a signature without a sender ("-") that only says: the app and its widgets share a drawer. AltStore and SideStore
# read it and ask Apple for that App Group; every tool replaces the signature by the user's own. Inner program first.
rights="$PWD/Entitlements/SIAWidgets.entitlements"
codesign --force --sign - --entitlements "$rights" "$app/PlugIns/SIAWidgets.appex"
codesign --force --sign - --entitlements "$rights" "$app"
for one in "$app/PlugIns/SIAWidgets.appex" "$app"; do
  codesign -d --entitlements - --xml "$one" 2>/dev/null | grep -q "group.io.github.rheinwolf.steamidle.remote" || { echo "::error::$one does not name the App Group"; exit 1; }
done

rm -rf Payload && mkdir Payload
cp -R "$app" Payload/
mkdir -p "$(dirname "$out")"
rm -f "$out"
zip -qry "$out" Payload
ls -l "$out"
