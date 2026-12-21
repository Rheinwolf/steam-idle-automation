#!/usr/bin/env bash
# Starts Steam Idle Automation from source on macOS and Linux.
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"
export PYTHONPATH="$DIR/src${PYTHONPATH:+:$PYTHONPATH}"

# The phone remote and the AES-256 secrets (v3.7.9: Argon2id = cryptography >= 44) need "cryptography".
"${PYTHON:-python3}" -c "from cryptography.hazmat.primitives.kdf.argon2 import Argon2id" 2>/dev/null \
  || "${PYTHON:-python3}" -m pip install --user --quiet --upgrade -r requirements.txt 2>/dev/null \
  || echo "Note: pip install cryptography for an encrypted phone remote." >&2

exec "${PYTHON:-python3}" -m steam_idle.app "$@"
