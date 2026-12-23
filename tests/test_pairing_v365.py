"""v3.6.5/v3.7.9: sealed secrets (sia1: AES-256-GCM, old dpapi1:), one-time codes and finding a moved PC."""

import base64
import json
import random
import socket
import time
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg  # noqa: E402
from steam_idle import credstore, remote_server as rs, remote_tls, safe_store, secret_box  # noqa: E402

SHARED = ROOT / "tests" / "fixtures" / "shared" / "otp_vectors.json"


class FakeVault:
    """Reversible stand-in for DPAPI: random-looking output, bound to one 'account'."""

    def __init__(self, account=b"tobias"):
        self.account = account
        self.calls = 0

    def protect(self, data):
        self.calls += 1
        return b"V1" + self.account + b"|" + bytes(b ^ 0x5A for b in data) + bytes([self.calls % 251])

    def unprotect(self, blob):
        head = b"V1" + self.account + b"|"
        if not blob.startswith(head):
            raise OSError(13, "other account")
        return bytes(b ^ 0x5A for b in blob[len(head):-1])


def legacy(vault, plain):
    """A dpapi1: value as v3.6.5–v3.7.8 wrote it."""
    return "dpapi1:" + base64.b64encode(vault.protect(plain.encode("utf-8"))).decode("ascii")


class SecretBoxTests(unittest.TestCase):
    """v3.7.9: sia1: AES-256-GCM; dpapi1: of older versions still opens and is sealed again."""

    def setUp(self):
        self.vault = FakeVault()
        secret_box.set_backend(self.vault)

    def tearDown(self):
        secret_box.set_backend(None)

    def test_seal_and_open_round_trip_with_stable_ciphertext(self):
        sealed = secret_box.seal("ABCD2345")
        self.assertTrue(sealed.startswith("sia1:"))
        self.assertNotIn("ABCD2345", sealed)
        self.assertEqual(len(base64.b64decode(sealed[5:])), 12 + len("ABCD2345") + 16)
        self.assertEqual(secret_box.seal("ABCD2345"), sealed)  # unchanged secret = same text in the file
        self.assertEqual(secret_box.open_value(sealed), ("ABCD2345", True))
        self.assertEqual(secret_box.seal(""), "")
        self.assertEqual(secret_box.seal(sealed), sealed)

    def test_other_key_or_damage_gives_empty_value(self):
        from steam_idle import key_vault
        sealed = secret_box.seal("secret")
        try:
            key_vault.set_key_dir(Path(tempfile.mkdtemp()))  # another PC = another master key
            secret_box.clear_cache()
            self.assertEqual(secret_box.open_value(sealed), ("", False))
        finally:
            key_vault.set_key_dir(None)
            secret_box.clear_cache()
        self.assertEqual(secret_box.open_value(sealed), ("secret", True))
        self.assertEqual(secret_box.open_value("sia1:!!not base64!!"), ("", False))
        broken = sealed[:-4] + ("AAAA" if not sealed.endswith("AAAA") else "BBBB")
        self.assertEqual(secret_box.open_value(broken), ("", False))
        self.assertEqual(secret_box.open_value("plain"), ("plain", True))

    def test_old_dpapi_value_opens_and_is_sealed_as_sia1(self):
        old = legacy(self.vault, "K" * 32)
        self.assertEqual(secret_box.open_value(old), ("K" * 32, True))
        self.assertTrue(secret_box.has_plain({"api_key": old}))
        new = secret_box.seal(old)
        self.assertTrue(new.startswith("sia1:"))
        self.assertEqual(secret_box.open_value(new), ("K" * 32, True))
        secret_box.set_backend(FakeVault(b"someone-else"))
        self.assertEqual(secret_box.open_value(old), ("", False))
        self.assertEqual(secret_box.seal(old), old)  # what cannot be opened stays untouched
        self.assertEqual(secret_box.open_value("dpapi1:!!not base64!!"), ("", False))

    def test_without_key_plain_text_stays(self):
        with unittest.mock.patch.object(secret_box, "_key", return_value=None):
            self.assertEqual(secret_box.seal("abc"), "abc")
            self.assertFalse(secret_box.has_plain({"api_key": "abc"}))
            old = legacy(self.vault, "abc")
            self.assertEqual(secret_box.seal(old), old)  # never turned into plain text
            self.assertEqual(secret_box.open_value("sia1:QUJD"), ("", False))

    def test_shared_vectors_open(self):
        """Values sealed by the Dart app with the fixed key of the fixture open here."""
        data = json.loads((ROOT / "tests" / "fixtures" / "shared" / "sia1_vectors.json").read_text(encoding="utf-8"))
        key = base64.b64decode(data["key"])
        for v in data["values"]:
            self.assertEqual(secret_box.decrypt(v["sealed"], key), v["plain"])
        self.assertTrue(secret_box.encrypt("x", key).startswith("sia1:"))


class ConfigSealingTests(unittest.TestCase):
    def setUp(self):
        self.vault = FakeVault()
        secret_box.set_backend(self.vault)
        self.cred = unittest.mock.patch.object(credstore, "available", return_value=False)
        self.cred.start()
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "config.json"

    def tearDown(self):
        self.cred.stop()
        secret_box.set_backend(None)
        safe_store.forget(self.path)
        self.tmp.cleanup()

    def _disk(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def test_old_plain_text_file_is_sealed_on_load_and_opens_again(self):
        self.path.write_text(json.dumps({"api_key": "K" * 32, "remote_token": "ABCD2345",
                                         "remote_pair_secret": "s" * 43, "steam_id": "7656"}), encoding="utf-8")
        s = cfg.load_settings(self.path)
        self.assertEqual((s.api_key, s.remote_token, s.remote_pair_secret), ("K" * 32, "ABCD2345", "s" * 43))
        disk = self._disk()
        for key in ("api_key", "remote_token", "remote_pair_secret"):
            self.assertTrue(disk[key].startswith("sia1:"), key)
        self.assertEqual(disk["steam_id"], "7656")  # not a secret
        self.assertNotIn("ABCD2345", self.path.read_text(encoding="utf-8"))
        safe_store.forget(self.path)
        again = cfg.load_settings(self.path)  # "after a restart"
        self.assertEqual((again.remote_token, again.remote_pair_secret), ("ABCD2345", "s" * 43))

    def test_old_dpapi_file_is_sealed_as_sia1_on_load(self):
        self.path.write_text(json.dumps({"api_key": legacy(self.vault, "K" * 32),
                                         "ai_key": legacy(self.vault, "sia_x")}), encoding="utf-8")
        s = cfg.load_settings(self.path)
        self.assertEqual((s.api_key, s.ai_key), ("K" * 32, "sia_x"))
        disk = self._disk()
        self.assertTrue(disk["api_key"].startswith("sia1:"))
        self.assertTrue(disk["ai_key"].startswith("sia1:"))
        safe_store.forget(self.path)
        self.assertEqual(cfg.load_settings(self.path).api_key, "K" * 32)

    def test_saving_unchanged_secret_keeps_ciphertext_and_other_apps_change(self):
        self.path.write_text(json.dumps({"remote_token": "ABCD2345"}), encoding="utf-8")
        s = cfg.load_settings(self.path)
        first = self._disk()["remote_token"]
        # The other app paired anew meanwhile (new code, sealed by it).
        other = self._disk()
        other["remote_token"] = secret_box.seal("NEWC0DE9")
        self.path.write_text(json.dumps(other), encoding="utf-8")
        s.hours_per_game = 5
        cfg.save_settings(s, self.path)
        disk = self._disk()
        self.assertNotEqual(disk["remote_token"], first)
        self.assertEqual(secret_box.open_value(disk["remote_token"]), ("NEWC0DE9", True))
        self.assertEqual(disk["hours_per_game"], 5)

    def test_new_code_is_sealed_when_saved(self):
        s = cfg.load_settings(self.path)
        s.remote_token = "WXYZ2345"
        cfg.save_settings(s, self.path)
        self.assertEqual(secret_box.open_value(self._disk()["remote_token"]), ("WXYZ2345", True))

    def test_mcp_bridge_reads_the_sealed_ai_key(self):
        from steam_idle import mcp_stdio
        self.path.write_text(json.dumps({"ai_enabled": True, "ai_key": secret_box.seal("sia_abc")}),
                             encoding="utf-8")
        self.assertEqual(mcp_stdio.read_connection(Path(self.tmp.name)), (True, 8766, "sia_abc"))


class OtpTests(unittest.TestCase):
    def test_shared_vectors(self):
        """The same codes in Python, the Flutter PC app and the phone app (fixture shared by all)."""
        data = json.loads(SHARED.read_text(encoding="utf-8"))
        for v in data["codes"]:
            self.assertEqual(remote_tls.otp_code(data["secret"], v["time"]), v["code"], v)
        self.assertEqual(remote_tls.pc_id(data["secret"]), data["pc_id"])

    def test_window_allows_one_step_of_clock_drift(self):
        secret = remote_tls.new_pair_secret()
        t = 1_800_000_000
        code = remote_tls.otp_code(secret, t)
        self.assertTrue(remote_tls.otp_matches(code, secret, t + 29))
        self.assertTrue(remote_tls.otp_matches(code, secret, t + 45))
        self.assertFalse(remote_tls.otp_matches(code, secret, t + 95))
        self.assertFalse(remote_tls.otp_matches(code, "", t))
        self.assertFalse(remote_tls.otp_matches("1234", secret, t))
        self.assertEqual(len(code), 8)


def _free_port():
    """Free for the server (TCP) and for the search in the network (UDP): Windows can lock whole ranges for only one."""
    for _ in range(200):
        # Anywhere: the ports Windows hands out itself follow each other and can all lie in one locked range.
        port = random.randint(20000, 60000)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp, socket.socket() as tcp:
            try:
                udp.bind(("127.0.0.1", port))
                tcp.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise OSError("no port is free for TCP and UDP")


class _Bridge:
    def remote_status(self):
        return {}

    def remote_list(self, *a):
        return rs.page([], 0, 10)

    def remote_log(self, n):
        return []

    def remote_action(self, action, body):
        return {"ok": True}


class ServerOtpAndDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.secret = remote_tls.new_pair_secret()
        self.server = rs.RemoteServer(_Bridge(), version="3.6.5", max_failures=3)
        self.port = _free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1", pair_secret=self.secret)

    def tearDown(self):
        self.server.stop()

    def _status(self, header):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/v1/status")
        req.add_header("Authorization", header)
        try:
            with urllib.request.urlopen(req, timeout=10) as res:
                return res.status, json.loads(res.read())
        except urllib.error.HTTPError as err:
            return err.code, json.loads(err.read())

    def test_one_time_code_and_old_code_both_work(self):
        self.assertEqual(self._status("SIA-OTP " + remote_tls.otp_code(self.secret))[0], 200)
        self.assertEqual(self._status("Bearer ABCD2345")[0], 200)  # browser page, older phone apps
        status, body = self._status("SIA-OTP 00000000")
        self.assertEqual(status, 401)
        self.assertIn("time", body)  # lets the phone correct its clock

    def test_ping_has_time_and_capabilities(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/v1/ping", timeout=10) as res:
            ping = json.loads(res.read())
        self.assertIn("otp", ping["capabilities"])
        self.assertIn("discover", ping["capabilities"])
        self.assertIsInstance(ping["time"], int)

    def test_discovery_answers_padded_request_with_id_only(self):
        req = rs.DISCOVER_MAGIC + b" " * (rs.DISCOVER_MIN_BYTES - len(rs.DISCOVER_MAGIC))
        data = b""
        # The UDP listener can start a moment after the HTTP server: Windows then answers
        # the early packet with a reset (WinError 10054). Ask again a few times.
        for _ in range(10):
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.settimeout(1)
                try:
                    s.sendto(req, ("127.0.0.1", self.port))
                    data, _ = s.recvfrom(512)
                    break
                except (ConnectionResetError, socket.timeout):
                    time.sleep(0.2)
        answer = json.loads(data)
        self.assertEqual(answer, {"sia": 1, "port": self.port, "id": remote_tls.pc_id(self.secret), "tls": False})
        self.assertLessEqual(len(data), len(req))
        self.assertNotIn(self.secret.encode(), data)
        self.assertNotIn(b"ABCD2345", data)

    def test_discovery_without_its_port_leaves_nothing_open(self):
        made = []
        real = socket.socket

        def taken(*args):
            made.append(unittest.mock.Mock(wraps=real(*args)))
            made[-1].bind.side_effect = OSError("locked")
            return made[-1]
        with unittest.mock.patch.object(rs.socket, "socket", taken):
            self.assertFalse(rs.DiscoveryResponder(self.server).start(self.port, "127.0.0.1"))
        made[0].close.assert_called_once()

    def test_discovery_ignores_short_or_foreign_requests(self):
        self.assertIsNone(rs.discover_answer(rs.DISCOVER_MAGIC, 1, self.secret, True))
        self.assertIsNone(rs.discover_answer(b"x" * 64, 1, self.secret, True))
        self.assertIsNone(rs.discover_answer(rs.DISCOVER_MAGIC + b" " * 60, 1, "", True))


@unittest.skipUnless(sys.platform == "win32", "real DPAPI exists only on Windows")
class RealDpapiTests(unittest.TestCase):
    def setUp(self):
        secret_box.set_backend(None)

    def test_old_dpapi_value_opens_with_the_windows_vault(self):
        backend = secret_box.legacy_backend()
        self.assertIsNotNone(backend)
        old = legacy(backend, "ABCD2345-äöü")
        self.assertEqual(secret_box.open_value(old), ("ABCD2345-äöü", True))

    def test_master_key_is_guarded_by_dpapi(self):
        from steam_idle import key_vault
        try:
            key_vault.set_key_dir(Path(tempfile.mkdtemp()))
            secret_box.clear_cache()
            sealed = secret_box.seal("ABCD2345-äöü")
            self.assertTrue(sealed.startswith("sia1:"))
            self.assertEqual(key_vault.vault_name(), "dpapi")
            entry = json.loads(key_vault.key_file().read_text(encoding="utf-8"))
            self.assertTrue(entry["key"].startswith("dpapi1:"))
            key_vault.reset()  # "after a restart"
            secret_box.clear_cache()
            self.assertEqual(secret_box.open_value(sealed), ("ABCD2345-äöü", True))
        finally:
            key_vault.set_key_dir(None)
            secret_box.clear_cache()


import unittest.mock  # noqa: E402  (used above via unittest.mock.patch)

if __name__ == "__main__":
    unittest.main()


class RfcVectorTests(unittest.TestCase):
    def test_rfc6238_sha256_vectors(self):
        data = json.loads(SHARED.read_text(encoding="utf-8"))["rfc6238_sha256"]
        for v in data["codes"]:
            self.assertEqual(remote_tls.otp_code(data["key"], v["time"]), v["code"])


class OwnPasswordTests(unittest.TestCase):
    def test_generated_password_is_128_url_safe_characters(self):
        pw = remote_tls.generate_password()
        self.assertEqual(len(pw), 128)
        self.assertTrue(set(pw) <= set(remote_tls.PASSWORD_ALPHABET))
        self.assertEqual(remote_tls.secret_problem(pw), "")
        self.assertNotEqual(pw, remote_tls.generate_password())

    def test_new_pairing_gets_a_128_character_password(self):
        secret = remote_tls.new_pair_secret()
        self.assertEqual(len(secret), 128)
        self.assertEqual(remote_tls.secret_problem(secret), "")

    def test_own_password_rules(self):
        self.assertEqual(remote_tls.secret_problem("x" * 15), "short")
        self.assertEqual(remote_tls.secret_problem("x" * 129), "long")
        self.assertEqual(remote_tls.secret_problem("mit leerzeichen 123"), "chars")
        self.assertEqual(remote_tls.secret_problem("Grüße-1234567890"), "chars")
        self.assertEqual(remote_tls.secret_problem("A&b=c#d%e+f?g/h!"), "")

    def test_qr_link_escapes_an_own_password(self):
        url = rs.remote_url("192.168.1.5", 8765, "ABCD2345", "ab" * 32, "A&b=c#d%e+f?g/h!")
        from urllib.parse import parse_qs, urlsplit
        self.assertEqual(parse_qs(urlsplit(url).query)["s"], ["A&b=c#d%e+f?g/h!"])
