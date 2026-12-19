"""Phone remote encryption: self-made certificate, pinning, renewal proof, HTTPS server."""

import hashlib
import json
import socket
import ssl
import sys
import tempfile
import time
import unittest
import unittest.mock
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import remote_server as rs  # noqa: E402
from steam_idle import remote_tls as tls  # noqa: E402
from test_remote_server import FakeBridge, free_port  # noqa: E402

NEEDS = unittest.skipUnless(tls.available(), "the 'cryptography' package is not installed")


@NEEDS
class CertificateTests(unittest.TestCase):
    def test_certificate_is_p256_self_signed_and_openssl_loads_it(self):
        from cryptography import x509
        from cryptography.hazmat.primitives.asymmetric import ec
        with tempfile.TemporaryDirectory() as d:
            info = tls.CertStore(Path(d)).create()
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.load_cert_chain(str(info.cert_file), str(info.key_file))  # key matches certificate
            der = tls.pem_to_der(info.cert_file.read_text())
            self.assertEqual(info.fingerprint, hashlib.sha256(der).hexdigest())
            cert = x509.load_der_x509_certificate(der)
            self.assertIsInstance(cert.public_key().curve, ec.SECP256R1)
            cert.public_key().verify(cert.signature, cert.tbs_certificate_bytes,
                                     ec.ECDSA(cert.signature_hash_algorithm))
            self.assertEqual(cert.subject, cert.issuer)
            cn = cert.subject.get_attributes_for_oid(x509.oid.NameOID.COMMON_NAME)[0].value
            self.assertEqual(cn, "Steam Idle Automation")
            san = cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
            self.assertEqual(san.get_values_for_type(x509.DNSName), [tls.SAN_NAME])
            after = getattr(cert, "not_valid_after_utc", None) or cert.not_valid_after
            before = getattr(cert, "not_valid_before_utc", None) or cert.not_valid_before
            days = (after - before).days
            self.assertGreaterEqual(days, tls.VALID_DAYS)

    def test_key_file_is_unencrypted_pkcs8(self):
        with tempfile.TemporaryDirectory() as d:
            info = tls.CertStore(Path(d)).create()
            text = info.key_file.read_text()
            self.assertTrue(text.startswith("-----BEGIN PRIVATE KEY-----"))
            from cryptography.hazmat.primitives.serialization import load_pem_private_key
            self.assertIsNotNone(load_pem_private_key(text.encode(), password=None))


class MissingLibraryTests(unittest.TestCase):
    def test_without_cryptography_creating_raises_runtime_error(self):
        import builtins
        real = builtins.__import__

        def fake(name, *args, **kwargs):
            if name.startswith("cryptography"):
                raise ImportError(name)
            return real(name, *args, **kwargs)

        with unittest.mock.patch("builtins.__import__", fake), tempfile.TemporaryDirectory() as d:
            self.assertFalse(tls.available())
            with self.assertRaises(RuntimeError):
                tls.CertStore(Path(d)).create()


class CryptoTests(unittest.TestCase):
    def test_proof_and_formats(self):
        fp = "ab" * 32
        self.assertEqual(len(tls.fingerprint_b64(fp)), 43)
        self.assertEqual(tls.pretty_fingerprint(fp, 2), "ABAB ABAB")
        self.assertNotEqual(tls.cert_proof("a", fp), tls.cert_proof("b", fp))
        self.assertEqual(tls.cert_proof("a", fp.upper()), tls.cert_proof("a", fp))
        self.assertGreaterEqual(len(tls.new_pair_secret()), 43)


class RenewTests(unittest.TestCase):
    def test_renew_rules(self):
        now = 1_000_000_000
        self.assertFalse(tls.renew_due("never", 0, 1, "days", starting=True, now=now))
        self.assertTrue(tls.renew_due("start", now, 1, "days", starting=True, now=now))
        self.assertFalse(tls.renew_due("start", 0, 1, "days", starting=False, now=now))
        self.assertFalse(tls.renew_due("interval", now - 2 * 86400, 3, "days", starting=True, now=now))
        self.assertTrue(tls.renew_due("interval", now - 3 * 86400, 3, "days", starting=False, now=now))
        self.assertFalse(tls.renew_due("interval", now - 13 * 86400, 2, "weeks", starting=False, now=now))
        self.assertTrue(tls.renew_due("interval", now - 14 * 86400, 2, "weeks", starting=False, now=now))

    @NEEDS
    def test_store_keeps_or_renews(self):
        with tempfile.TemporaryDirectory() as d:
            store = tls.CertStore(Path(d))
            first = store.ensure("never", 30, "days", starting=True)
            self.assertTrue(first.renewed)
            again = store.ensure("never", 30, "days", starting=True)
            self.assertFalse(again.renewed)
            self.assertEqual(again.fingerprint, first.fingerprint)
            new = store.ensure("start", 30, "days", starting=True)
            self.assertNotEqual(new.fingerprint, first.fingerprint)
            later = store.ensure("interval", 1, "days", starting=False, now=time.time() + 2 * 86400)
            self.assertNotEqual(later.fingerprint, new.fingerprint)


@NEEDS
class HttpsServerTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.store = tls.CertStore(Path(self.dir.name))
        self.info = self.store.create()
        self.secret = tls.new_pair_secret()
        self.server = rs.RemoteServer(FakeBridge(), version="3.0.9")
        self.port = free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1", tls=self.info, pair_secret=self.secret)

    def tearDown(self):
        self.server.stop()
        self.dir.cleanup()

    def _get(self, path, token=None):
        """Like the phone: accept the self-made certificate only if its fingerprint is the pinned one."""
        ctx = ssl.create_default_context()
        ctx.minimum_version = ssl.TLSVersion.TLSv1_2
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE  # the test checks the pinned fingerprint itself
        with socket.create_connection(("127.0.0.1", self.port), timeout=10) as raw:
            with ctx.wrap_socket(raw, server_hostname="127.0.0.1") as sock:
                fp = hashlib.sha256(sock.getpeercert(binary_form=True)).hexdigest()
                head = f"GET {path} HTTP/1.1\r\nHost: x\r\nConnection: close\r\n"
                if token:
                    head += f"Authorization: Bearer {token}\r\n"
                sock.sendall((head + "\r\n").encode())
                data = b""
                while True:
                    chunk = sock.recv(65536)
                    if not chunk:
                        break
                    data += chunk
        header, _, body = data.partition(b"\r\n\r\n")
        status = int(header.split()[1])
        return fp, status, json.loads(body.decode()) if body.startswith(b"{") else body

    def test_https_ping_shows_tls_and_fingerprint_matches(self):
        fp, status, ping = self._get("/api/v1/ping")
        self.assertEqual(fp, self.info.fingerprint)
        self.assertEqual(status, 200)
        self.assertTrue(ping["tls"])
        self.assertIn("tls", ping["capabilities"])

    def test_plain_http_is_refused(self):
        with self.assertRaises(Exception):
            urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/v1/ping", timeout=5).read()
        # the server keeps working afterwards
        self.assertEqual(self._get("/api/v1/ping")[1], 200)

    def test_cert_proof_and_pairing(self):
        _, status, cert = self._get("/api/v1/cert")
        self.assertEqual(status, 200)
        self.assertEqual(cert["fingerprint"], self.info.fingerprint)
        self.assertEqual(cert["proof"], tls.cert_proof(self.secret, self.info.fingerprint))
        self.assertEqual(self._get("/api/v1/pairing")[1], 401)
        _, status, pairing = self._get("/api/v1/pairing", "ABCD2345")
        self.assertEqual(status, 200)
        self.assertEqual(pairing["secret"], self.secret)

    def test_reload_switches_certificate(self):
        new = self.store.create()
        self.server.reload_tls(new)
        fp, _, cert = self._get("/api/v1/cert")
        self.assertEqual(fp, new.fingerprint)
        self.assertEqual(cert["proof"], tls.cert_proof(self.secret, new.fingerprint))

    def test_qr_link(self):
        url = rs.remote_url("192.168.1.5", 8765, "abcd-2345", self.info.fingerprint, self.secret)
        self.assertTrue(url.startswith("https://192.168.1.5:8765/?t=ABCD2345&fp="))
        self.assertIn("&s=" + self.secret, url)
        self.assertEqual(rs.remote_url("1.2.3.4", 1, "abcd2345"), "http://1.2.3.4:1/?t=ABCD2345")


if __name__ == "__main__":
    unittest.main()
