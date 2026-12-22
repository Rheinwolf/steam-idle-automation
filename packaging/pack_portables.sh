#!/usr/bin/env bash
# One Portable ZIP per platform with both programs (v3.9.4, Tobias' wish):
#   SteamIdleAutomation-v<version>-<platform>-Portable.zip
# Takes the finished Portables from the release and uploads the ZIPs to it.
# Usage: pack_portables.sh <version> windows|linux|macos
# Needs GH_TOKEN and GH_REPO (owner/name) in the environment.
set -euo pipefail
: "${GH_REPO:?set GH_REPO=owner/name}"
v="${1:?usage: pack_portables.sh <version> windows|linux|macos}"
system="${2:?usage: pack_portables.sh <version> windows|linux|macos}"
p="SteamIdleAutomation-v$v"
work="$(mktemp -d)"
out="$PWD/portables"
mkdir -p "$out"

get() { gh release download "v$v" --repo "$GH_REPO" --pattern "$1" --dir "$2"; }

# pack <platform>: zips the prepared folder (-y keeps the links inside a Mac app)
pack() {
  (cd "$work/$1" && zip -q -r -y "$out/$p-$1-Portable.zip" "$p-$1-Portable")
  unzip -tq "$out/$p-$1-Portable.zip"
}

case "$system" in
  windows)
    for a in x64 arm64; do
      d="$work/Windows-$a/$p-Windows-$a-Portable"; mkdir -p "$d"
      t=""; [ "$a" = arm64 ] && t="-windows-arm64"
      get "$p-Python-Tkinter$t-Portable.exe" "$d"
      get "$p-Flutter-Dart$t-Portable.exe" "$d"
      pack "Windows-$a"
    done ;;
  linux)
    for a in x86_64 arm64; do
      d="$work/Linux-$a/$p-Linux-$a-Portable"; mkdir -p "$d/Flutter-Dart"
      get "$p-Python-Tkinter-linux-$a-Portable.AppImage" "$d"
      chmod +x "$d"/*.AppImage
      get "$p-Flutter-Dart-linux-$a.tar.gz" "$work"
      tar -xzf "$work/$p-Flutter-Dart-linux-$a.tar.gz" -C "$d/Flutter-Dart"
      pack "Linux-$a"
    done ;;
  macos)
    # A second attempt (the iPhone job got its Mac later): the single files are already in the
    # All-Files ZIP and the Portable ZIP is on the page. Nothing left to do then.
    names="$(gh release view "v$v" --repo "$GH_REPO" --json assets --jq '.assets[].name')"
    if ! grep -q -- "-macos-arm64-Portable.zip$" <<<"$names" && grep -qx "$p-macOS-Portable.zip" <<<"$names"; then
      echo "already packed: $p-macOS-Portable.zip"
      exit 0
    fi
    d="$work/macOS/$p-macOS-Portable"
    for e in Python-Tkinter Flutter-Dart; do
      get "$p-$e-macos-arm64-Portable.zip" "$work"
      mkdir -p "$d/$e"
      unzip -q "$work/$p-$e-macos-arm64-Portable.zip" -d "$d/$e"
    done
    pack macOS ;;
  *) echo "::error::unknown system: $system"; exit 1 ;;
esac
ls -l "$out"
gh release upload "v$v" --repo "$GH_REPO" "$out"/*.zip --clobber
