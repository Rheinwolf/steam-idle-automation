#!/usr/bin/env bash
# Packs every single file of a release into ONE "…-All-Files.zip" (with
# SHA256SUMS.txt), uploads it and only then takes the single files off the
# release page (v3.6.7, Tobias' wish: a short release page).
# Used by release.yml after each release and by repack-release.yml for an
# older tag. Needs GH_TOKEN and GH_REPO (owner/name) in the environment.
set -euo pipefail
: "${GH_REPO:?set GH_REPO=owner/name}"
GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-$GH_REPO}"
v="${1:?usage: pack_all_files.sh <version>}"
tag="v$v"
mkdir -p all "SteamIdleAutomation-v$v-All-Files"
# what stays on the release page itself
keep() {
  case "$1" in
    steam-idle-automation-*.zip) return 0 ;;
    *-Windows-Setup.exe|*-Linux-*-Setup.run|*-macOS-Setup.dmg) return 0 ;;
    "SteamIdleAutomation-v$v-Windows-"*-Portable.zip|"SteamIdleAutomation-v$v-Linux-"*-Portable.zip) return 0 ;;
    "SteamIdleAutomation-v$v-macOS-Portable.zip") return 0 ;;
    *-Android.apk|*-iOS-unsigned.ipa|*-Update.zip|*-All-Files.zip|*-Claude-Extension.mcpb) return 0 ;;
  esac
  return 1
}
gh api "repos/$GITHUB_REPOSITORY/releases/tags/$tag" --jq '.assets[] | "\(.id) \(.name)"' > assets.txt
cat assets.txt
n=0
while read -r id name; do
  keep "$name" && continue
  gh api -H "Accept: application/octet-stream" "repos/$GITHUB_REPOSITORY/releases/assets/$id" > "SteamIdleAutomation-v$v-All-Files/$name"
  n=$((n+1))
done < assets.txt
if [ "$n" -lt 10 ]; then echo "::error::only $n single files found – not packing"; exit 1; fi
(cd "SteamIdleAutomation-v$v-All-Files" && sha256sum * > SHA256SUMS.txt)
zip -r -1 "all/SteamIdleAutomation-v$v-All-Files.zip" "SteamIdleAutomation-v$v-All-Files"
unzip -t "all/SteamIdleAutomation-v$v-All-Files.zip" > /dev/null
ls -l all
gh release upload "$tag" "all/SteamIdleAutomation-v$v-All-Files.zip" --clobber
# only after the ZIP is safely on the release: remove the single files from the page
while read -r id name; do
  keep "$name" && continue
  gh api -X DELETE "repos/$GITHUB_REPOSITORY/releases/assets/$id"
  echo "moved into the ZIP: $name"
done < assets.txt
