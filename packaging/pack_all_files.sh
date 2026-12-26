#!/usr/bin/env bash
# Packs every single file of a release into ONE "…-All-Files.zip" (with
# SHA256SUMS.txt), uploads it and only then takes the single files off the
# release page (v3.6.7, Tobias' wish: a short release page).
# Used by release.yml after each release and by repack-release.yml for an
# older tag. mac-files.yml runs it again later (v3.9.4): the Mac and iPhone files
# are then added to the ZIP that is already there. Needs GH_TOKEN and GH_REPO (owner/name) in the environment.
set -euo pipefail
: "${GH_REPO:?set GH_REPO=owner/name}"
GITHUB_REPOSITORY="${GITHUB_REPOSITORY:-$GH_REPO}"
v="${1:?usage: pack_all_files.sh <version>}"
tag="v$v"
rm -rf "SteamIdleAutomation-v$v-All-Files"
mkdir -p all "SteamIdleAutomation-v$v-All-Files"
# what stays on the release page itself
keep() {
  case "$1" in
    steam-idle-automation-*.zip) return 0 ;;
    *-Windows-Setup.exe|*-Linux-Setup.run|*-Linux-*-Setup.run|*-macOS-Setup.dmg) return 0 ;;
    "SteamIdleAutomation-v$v-Windows-"*-Portable.zip|"SteamIdleAutomation-v$v-Linux-"*-Portable.zip) return 0 ;;
    "SteamIdleAutomation-v$v-macOS-Portable.zip") return 0 ;;
    *-Android.apk|*-Google-Play.aab|*-iOS-unsigned.ipa|*-Update.zip|*-All-Files.zip|*-Claude-Extension.mcpb|*-Steam-Deck.zip|*-Browser-Extension.zip) return 0 ;;
  esac
  return 1
}
gh api "repos/$GITHUB_REPOSITORY/releases/tags/$tag" --jq '.assets[] | "\(.id) \(.name)"' > assets.txt
cat assets.txt
n=0
old="$(awk -v z="SteamIdleAutomation-v$v-All-Files.zip" '$2 == z {print $1}' assets.txt)"
if [ -n "$old" ]; then
  gh api -H "Accept: application/octet-stream" "repos/$GITHUB_REPOSITORY/releases/assets/$old" > old.zip
  unzip -q old.zip && rm old.zip
  rm -f "SteamIdleAutomation-v$v-All-Files/SHA256SUMS.txt"
  n=$(find "SteamIdleAutomation-v$v-All-Files" -type f | wc -l)
fi
before=$n
while read -r id name; do
  keep "$name" && continue
  gh api -H "Accept: application/octet-stream" "repos/$GITHUB_REPOSITORY/releases/assets/$id" > "SteamIdleAutomation-v$v-All-Files/$name"
  n=$((n+1))
done < assets.txt
if [ -n "$old" ] && [ "$n" -eq "$before" ]; then echo "nothing new to pack"; exit 0; fi
if [ "$n" -lt 8 ]; then echo "::error::only $n single files found – not packing"; exit 1; fi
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
