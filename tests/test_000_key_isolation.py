"""v3.7.9: the master key of the sia1: secrets never touches the real user folders
during tests. Discovered early (test_000…), it points ``SIA_KEY_DIR`` at a fresh
temp folder; keychain and Secret Service are skipped there (DPAPI still counts)."""

import base64
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

os.environ["SIA_KEY_DIR"] = tempfile.mkdtemp(prefix="sia-key-")
os.environ.setdefault("STEAM_IDLE_NO_STREAM", "1")     # no test asks the real Steam for changes (v4.2.7)
os.environ.setdefault("STEAM_IDLE_NO_POWER", "1")      # no test keeps this PC awake or puts it to sleep (v5.1.7)

from steam_idle import key_vault  # noqa: E402

# A plain key file, so tests that swap the Windows DPAPI for a fake one still open it.
_key = os.urandom(key_vault.KEY_BYTES)
key_vault.key_file().write_text(json.dumps({
    "format": key_vault.FORMAT, "version": 1, "vault": "file", "kid": key_vault.kid_of(_key),
    "key": base64.b64encode(_key).decode("ascii")}), encoding="utf-8")
key_vault.reset()


class KeyIsolationTest(unittest.TestCase):
    def test_key_folder_is_temporary(self):
        self.assertNotEqual(key_vault.key_dir(), key_vault.default_dir())
        self.assertTrue(str(key_vault.key_dir()).startswith(os.path.realpath(tempfile.gettempdir())))


if __name__ == "__main__":
    unittest.main()
