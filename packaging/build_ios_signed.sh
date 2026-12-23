#!/usr/bin/env bash
# v4.4.9: builds the native iPhone app SIGNED and uploads it to App Store Connect (TestFlight).
#   packaging/build_ios_signed.sh <version> [--no-upload]
# Needs Xcode 27 and the variables APPLE_TEAM_ID, APPLE_API_KEY_ID, APPLE_API_ISSUER_ID, APPLE_API_KEY_P8
# (docs/APPLE.md). Certificates and profiles are made by Apple in the cloud, nobody has to handle them.
# --no-upload only builds the archive and checks the rights of the app; it needs no keys.
set -euo pipefail
v="${1:?usage: build_ios_signed.sh <version> [--no-upload]}"; mode="${2:-}"
root="$(cd "$(dirname "$0")/.." && pwd)"
IFS=. read -r a b c <<< "$v"
build=$((a * 10000 + b * 100 + c))
if [ "$mode" != "--no-upload" ]; then
  : "${APPLE_TEAM_ID:?}" "${APPLE_API_KEY_ID:?}" "${APPLE_API_ISSUER_ID:?}" "${APPLE_API_KEY_P8:?}"
fi
source "$root/packaging/xcode_27.sh"
command -v xcodegen >/dev/null || brew install xcodegen
cd "$root/mobile/ios-native"
xcodegen generate --quiet

# Unsigned first: a development signature would need a registered iPhone.
archive="$PWD/build/SIARemote.xcarchive"
rm -rf "$archive"
xcodebuild archive -project SIARemote.xcodeproj -scheme SIARemote -configuration Release \
  -destination 'generic/platform=iOS' -derivedDataPath build/archive -archivePath "$archive" \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" \
  MARKETING_VERSION="$v" CURRENT_PROJECT_VERSION="$build" | tail -40

# Xcode takes the rights (App Group …) of the final signature from the archived programs, so they get
# a signature without a sender ("-") that carries them. Inner programs first.
app="$archive/Products/Applications/SIARemote.app"
test -x "$app/SIARemote"
sign() { # <bundle> <entitlements file, may be missing>
  if [ -f "$2" ]; then codesign --force --sign - --entitlements "$2" "$1"; else codesign --force --sign - "$1"; fi
}
for ext in "$app"/PlugIns/*.appex; do
  [ -d "$ext" ] || continue
  name="$(basename "$ext" .appex)"
  sign "$ext" "$(find . -path ./build -prune -o -name "$name.entitlements" -print | head -1)"
done
sign "$app" "$(find . -path ./build -prune -o -name SIARemote.entitlements -print | head -1)"
codesign --verify --deep "$app"
codesign -d --entitlements - "$app" 2>&1 | tail -20
test -f "$app/PrivacyInfo.xcprivacy" || { echo "::error::privacy file missing in the app"; exit 1; }
[ "$(/usr/libexec/PlistBuddy -c 'Print :MKSellsDigitalGoods' "$app/Info.plist")" = false ]
[ "$mode" != "--no-upload" ] || exit 0

keys="$(mktemp -d)"
trap 'rm -rf "$keys"' EXIT
(umask 077; printf '%s\n' "$APPLE_API_KEY_P8" > "$keys/AuthKey.p8")
cat > "$keys/export.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>method</key><string>app-store-connect</string>
  <key>destination</key><string>upload</string>
  <key>signingStyle</key><string>automatic</string>
  <key>teamID</key><string>$APPLE_TEAM_ID</string>
  <key>manageAppVersionAndBuildNumber</key><false/>
</dict></plist>
PLIST
xcodebuild -exportArchive -archivePath "$archive" -exportPath build/export -exportOptionsPlist "$keys/export.plist" \
  -allowProvisioningUpdates -authenticationKeyPath "$keys/AuthKey.p8" \
  -authenticationKeyID "$APPLE_API_KEY_ID" -authenticationKeyIssuerID "$APPLE_API_ISSUER_ID"
echo "uploaded $v ($build) to App Store Connect"
