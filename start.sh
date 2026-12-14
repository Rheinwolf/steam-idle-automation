#!/usr/bin/env bash
# Starts Steam Idle Automation from source on macOS and Linux.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"
export PYTHONPATH="$DIR/src${PYTHONPATH:+:$PYTHONPATH}"

exec "${PYTHON:-python3}" -m steam_idle.app "$@"
