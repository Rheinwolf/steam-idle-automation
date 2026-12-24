#!/usr/bin/env bash
# Puts a version on the release page as a "pre-release", before its files are built (v4.6.0). Its text says on
# top that the programs are still being built (packaging/release_notes.py --building). release.yml runs this
# first and again after the tests, so it may run as often as you like: a release that exists keeps its text
# and its files. Job "publish" takes the note away and makes it a finished release once every Windows file is
# attached. If the tests or a build fail it stays a pre-release, and the programs do not offer it.
#
#   GH_TOKEN=… GH_REPO=owner/name GITHUB_SHA=… bash packaging/announce_release.sh
set -euo pipefail
version="$(tr -d '[:space:]' < VERSION)"
tag="v$version"
repo="${GH_REPO:?set GH_REPO=owner/name}"
sha="${GITHUB_SHA:?set GITHUB_SHA}"

if gh release view "$tag" >/dev/null 2>&1; then
  unfinished="$(gh release view "$tag" --json isPrerelease --jq .isPrerelease)"
  tagged="$(gh api "repos/$repo/commits/$tag" --jq .sha)"
  # The tests failed and a later commit of the same version repairs it: the tag moves on to that commit.
  if [ "$unfinished" = "true" ] && [ "$tagged" != "$sha" ] &&
     [ "$(gh api "repos/$repo/compare/$tagged...$sha" --jq .status)" = "ahead" ]; then
    gh api -X PATCH "repos/$repo/git/refs/tags/$tag" -f sha="$sha" -F force=true --silent
    echo "$tag now points to $sha"
  fi
  echo "Release $tag already exists."
  exit 0
fi
notes="$(mktemp)"
python3 packaging/release_notes.py --building "$version" "$repo" > "$notes"
cat "$notes"
# The programs only ask for the latest finished release (v4.1.4), so nobody is offered an update without a file.
gh release create "$tag" --prerelease --title "Steam Idle Automation $tag (Python/Tkinter + Flutter/Dart)" \
  --notes-file "$notes" --target "$sha"
