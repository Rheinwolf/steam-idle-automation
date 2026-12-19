#!/usr/bin/env bash
# Starts Steam Idle Automation from source on macOS and Linux.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"
export PYTHONPATH="$DIR/src${PYTHONPATH:+:$PYTHONPATH}"

# The phone remote encrypts with certificates from the "cryptography" package.
"${PYTHON:-python3}" -c "import cryptography" 2>/dev/null \
  || "${PYTHON:-python3}" -m pip install --user --quiet -r requirements.txt 2>/dev/null \
  || echo "Note: pip install cryptography for an encrypted phone remote." >&2

exec "${PYTHON:-python3}" -m steam_idle.app "$@"
