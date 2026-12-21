"""v3.7.9: transfer package (Argon2id + AES-256-GCM) to move the secrets to another PC."""

import base64
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import transfer_pack as tp  # noqa: E402

FAST = {"m": 1024, "t": 1, "p": 1}  # tests only; real packages use 64 MiB, 3 passes, 4 lanes
PASSWORD = "correct horse battery staple"


@unittest.skipUnless(tp.supported(), "needs cryptography >= 44 (Argon2id)")
class TransferPackTests(unittest.TestCase):
    def test_round_trip_and_header(self):
        content = {"secrets": {"api_key": "K" * 32, "ai_key": "sia_x"}, "files": {}, "app": "test"}
        pack = tp.seal(content, PASSWORD, FAST)
        self.assertEqual((pack["format"], pack["version"], pack["cipher"]), ("sia-transfer", 1, "aes-256-gcm"))
        self.assertEqual(pack["kdf"]["name"], "argon2id")
        self.assertNotIn("KKKK", json.dumps(pack))
        self.assertEqual(tp.open_pack(pack, PASSWORD), content)

    def test_default_parameters_are_strong(self):
        self.assertEqual(tp.DEFAULT_KDF, {"m": 65536, "t": 3, "p": 4})
        pack = tp.seal({"secrets": {}}, PASSWORD)
        self.assertEqual((pack["kdf"]["m"], pack["kdf"]["t"], pack["kdf"]["p"]), (65536, 3, 4))
        self.assertEqual(len(base64.b64decode(pack["kdf"]["salt"])), 16)

    def test_wrong_password_and_tampering(self):
        pack = tp.seal({"secrets": {"api_key": "x"}}, PASSWORD, FAST)
        with self.assertRaises(tp.TransferError) as ctx:
            tp.open_pack(pack, PASSWORD + "!")
        self.assertEqual(ctx.exception.code, "password")
        lowered = json.loads(json.dumps(pack))
        lowered["kdf"]["m"] = 512  # header is authenticated: no silent downgrade
        with self.assertRaises(tp.TransferError):
            tp.open_pack(lowered, PASSWORD)
        for broken in ({}, {"format": "sia-transfer", "version": 2}, dict(pack, kdf=dict(pack["kdf"], m=1 << 30)),
                       dict(pack, nonce="AAAA"), "text"):
            with self.assertRaises(tp.TransferError) as ctx:
                tp.open_pack(broken, PASSWORD)
            self.assertEqual(ctx.exception.code, "format")

    def test_short_password_refused(self):
        with self.assertRaises(tp.TransferError) as ctx:
            tp.seal({}, "short", FAST)
        self.assertEqual(ctx.exception.code, "short")

    def test_content_files_and_restore(self):
        src, dst = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp())
        (src / "remote_tls_cert.pem").write_text("CERT", encoding="utf-8")
        (src / "remote_tls_key.pem").write_text("KEY", encoding="utf-8")
        (src / "config.json").write_text("{}", encoding="utf-8")
        content = tp.build_content({"api_key": " k ", "steam_id": "7656", "itad_key": ""}, src, "python test")
        self.assertEqual(content["secrets"], {"api_key": "k"})  # only secrets, only non-empty
        self.assertEqual(sorted(content["files"]), ["remote_tls_cert.pem", "remote_tls_key.pem"])
        path = dst / tp.default_name()
        tp.write_file(path, content, PASSWORD, FAST)
        back = tp.read_file(path, PASSWORD)
        self.assertEqual(tp.secrets_of(back), {"api_key": "k"})
        back["files"]["../evil.txt"] = "x"
        self.assertEqual(sorted(tp.restore_files(back, dst)), ["remote_tls_cert.pem", "remote_tls_key.pem"])
        self.assertEqual((dst / "remote_tls_key.pem").read_text(encoding="utf-8"), "KEY")
        self.assertFalse((dst.parent / "evil.txt").exists())

    def test_shared_vector_from_the_dart_app(self):
        data = json.loads((ROOT / "tests" / "fixtures" / "shared" / "transfer_vectors.json").read_text(encoding="utf-8"))
        for v in data["packs"]:
            self.assertEqual(tp.open_pack(v["pack"], data["password"]), v["content"], v["by"])


if __name__ == "__main__":
    unittest.main()
