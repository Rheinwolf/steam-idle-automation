#!/usr/bin/env bash
# Prints the highest published version (vX.Y.Z). v3.9.4: releases may be built at the same time,
# so "Latest" must follow the version number, not whichever run happened to finish last.
# Needs GH_TOKEN and GH_REPO (owner/name). v4.1.4: a release is a "pre-release" until its Windows files
# are there and does not count before that; `newest_release.sh v4.1.4` counts the given one as well.
set -euo pipefail
{ [ -z "${1:-}" ] || echo "$1"
gh api "repos/${GH_REPO:?set GH_REPO=owner/name}/releases?per_page=100" \
  --jq '.[] | select(.draft or .prerelease | not) | .tag_name'; } | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -n 1
