"""Phone remote encryption: self-made certificate, pinning, renewal proof, HTTPS server."""

import hashlib
import json
import socket
import ssl
import sys
import tempfile
import time
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import remote_server as rs  # noqa: E402
from steam_idle import remote_tls as tls  # noqa: E402
from test_remote_server import FakeBridge, free_port  # noqa: E402

# RFC 6979, A.2.5: P-256 with SHA-256, message "sample".
RFC_KEY = 0xC9AFA9D845BA75166B5C215767B1D6934E50C3DB36E89B127B8A622B120F6721
RFC_R = 0xEFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716
RFC_S = 0xF7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8
RFC_UX = 0x60FED4BA255A9D31C961EB74C6356D68C049B8923B61FA6CE669622E60F29FB6


class CryptoTests(unittest.TestCase):
    def test_rfc6979_vector(self):
        self.assertEqual(tls.public_key(RFC_KEY)[0], RFC_UX)
        self.assertEqual(tls.sign(RFC_KEY, b"sample"), (RFC_R, RFC_S))

    def test_verify(self):
        q = tls.public_key(RFC_KEY)
        self.assertTrue(tls.verify(q, b"sample", (RFC_R, RFC_S)))
        self.assertFalse(tls.verify(q, b"samplE", (RFC_R, RFC_S)))
        self.assertFalse(tls.verify(q, b"sample", (RFC_R, RFC_S ^ 1)))

    def test_certificate_signature_and_openssl_loads_it(self):
        with tempfile.TemporaryDirectory() as d:
            info = tls.CertStore(Path(d)).create()
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.load_cert_chain(str(info.cert_file), str(info.key_file))  # key matches certificate
            der = tls.pem_to_der(info.cert_file.read_text())
            self.assertEqual(info.fingerprint, hashlib.sha256(der).hexdigest())
            try:
                from cryptography import x509
                from cryptography.hazmat.primitives.asymmetric import ec
            except ImportError:
                return
            cert = x509.load_der_x509_certificate(der)
            cert.public_key().verify(cert.signature, cert.tbs_certificate_bytes, ec.ECDSA(cert.signature_hash_algorithm))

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
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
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
