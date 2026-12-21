#!/usr/bin/env bash
# Records one release as a GitHub deployment in the environment "release".
#
# Usage: bash packaging/record_deployment.sh <version> [success|failure] [note]
# Needs: GH_TOKEN (deployments: write), GITHUB_REPOSITORY; optional RUN_URL.
#
# Up to v3.7.2 the deployment came from the job key `environment: release`.
# GitHub then always used "main" as its ref and left the description empty, so
# every entry under "Deployments" looked the same. Since v3.7.3 this script
# creates the deployment itself: the ref is the release tag (vX.Y.Z) and the
# description names the version, so each entry is told apart at a glance.
set -euo pipefail

version="${1:?version without the v, e.g. 3.7.3}"
state="${2:-success}"
note="${3:-}"

case "$version" in
  *[!0-9.]*|"") echo "Not a version number: $version"; exit 1 ;;
esac
case "$state" in
  success|failure) ;;
  *) echo "State must be success or failure, not: $state"; exit 1 ;;
esac

repo="${GITHUB_REPOSITORY:?}"
tag="v$version"
release_url="https://github.com/$repo/releases/tag/$tag"
description="Steam Idle Automation $tag"
if [ -n "$note" ]; then
  description="$description – $note"
fi
# GitHub cuts descriptions at 140 characters.
description="${description:0:140}"

payload=$(jq -n --arg ref "$tag" --arg desc "$description" --arg version "$version" '{
  ref: $ref,
  environment: "release",
  description: $desc,
  task: "deploy",
  auto_merge: false,
  required_contexts: [],
  production_environment: false,
  transient_environment: false,
  payload: {version: $version}
}')
id=$(gh api "repos/$repo/deployments" --method POST --input - --jq '.id' <<<"$payload")
echo "Deployment $id created for $tag."

status=$(jq -n --arg state "$state" --arg url "$release_url" --arg log "${RUN_URL:-}" --arg desc "$description" '{
  state: $state,
  environment_url: $url,
  description: $desc,
  auto_inactive: true
} + (if $log == "" then {} else {log_url: $log} end)')
gh api "repos/$repo/deployments/$id/statuses" --method POST --input - --jq '.state' <<<"$status" >/dev/null
echo "$description: $state -> $release_url"
