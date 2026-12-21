"""v3.7.9: master key of the sia1: secrets, guarded by the system vault (or a 0600 key file)."""

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import key_vault, secret_box  # noqa: E402


class FakeKeychain:
    def __init__(self):
        self.stored = None
        self.locked = False

    def store(self, key):
        self.stored = bytes(key)
        return True

    def load(self):
        return None if self.locked else self.stored


class KeyVaultTests(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        key_vault.set_key_dir(self.dir)
        secret_box.clear_cache()

    def tearDown(self):
        key_vault.set_vaults(None)
        key_vault.set_key_dir(None)
        secret_box.clear_cache()

    def _entry(self):
        return json.loads((self.dir / key_vault.FILE_NAME).read_text(encoding="utf-8"))

    def test_file_vault_when_no_system_vault(self):
        key_vault.set_vaults({})
        if sys.platform == "win32":
            self.skipTest("Windows always uses DPAPI")
        key = key_vault.master_key()
        self.assertEqual(len(key), 32)
        self.assertEqual(key_vault.vault_name(), "file")
        entry = self._entry()
        self.assertEqual((entry["format"], entry["version"], entry["vault"]), ("sia-master-key", 1, "file"))
        self.assertEqual(entry["kid"], key_vault.kid_of(key))
        if os.name == "posix":
            self.assertEqual((self.dir / key_vault.FILE_NAME).stat().st_mode & 0o777, 0o600)
        key_vault.reset()
        self.assertEqual(key_vault.master_key(), key)  # same key after a restart

    def test_system_vault_holds_the_key_not_the_file(self):
        if sys.platform == "win32":
            self.skipTest("Windows always uses DPAPI")
        chain = FakeKeychain()
        key_vault.set_vaults({"keychain": (chain.store, chain.load)})
        key = key_vault.master_key()
        self.assertEqual(chain.stored, key)
        entry = self._entry()
        self.assertEqual(entry["vault"], "keychain")
        self.assertNotIn("key", entry)
        sealed = secret_box.seal("api-key-123")
        # Keychain locked: no new key is made, the sealed value stays untouched.
        chain.locked = True
        key_vault.reset()
        secret_box.clear_cache()
        self.assertIsNone(key_vault.master_key())
        self.assertIn("locked", key_vault.last_error())
        self.assertEqual(self._entry()["kid"], entry["kid"])
        self.assertEqual(secret_box.open_value(sealed), ("", False))
        self.assertEqual(secret_box.seal("new"), "new")
        chain.locked = False
        key_vault.reset()
        self.assertEqual(secret_box.open_value(sealed), ("api-key-123", True))

    def test_wrong_key_is_never_used(self):
        key_vault.set_vaults({})
        key_vault.master_key()
        entry = self._entry()
        entry["kid"] = "0" * 16
        (self.dir / key_vault.FILE_NAME).write_text(json.dumps(entry), encoding="utf-8")
        key_vault.reset()
        self.assertIsNone(key_vault.master_key())
        self.assertIn("does not match", key_vault.last_error())

    def test_stale_empty_file_is_replaced_fresh_one_waited_for(self):
        key_vault.set_vaults({})
        path = self.dir / key_vault.FILE_NAME
        path.write_text("", encoding="utf-8")
        old = time.time() - 120
        os.utime(path, (old, old))
        self.assertIsNotNone(key_vault.master_key())
        self.assertTrue((self.dir / (key_vault.FILE_NAME + ".broken")).exists())

    def test_env_folder_only_inside_temp(self):
        key_vault.set_key_dir(None)
        saved = os.environ.get("SIA_KEY_DIR")
        try:
            os.environ["SIA_KEY_DIR"] = str(Path.home() / "elsewhere")
            self.assertEqual(key_vault.key_dir(), key_vault.default_dir())
        finally:
            if saved is None:
                os.environ.pop("SIA_KEY_DIR", None)
            else:
                os.environ["SIA_KEY_DIR"] = saved
            key_vault.reset()


if __name__ == "__main__":
    unittest.main()
