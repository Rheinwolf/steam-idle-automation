import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/remote_server.dart';
import 'package:steam_idle_preview/core/remote_tls.dart';

class _Bridge implements RemoteBridge {
  @override
  Map<String, dynamic> remoteStatus() => {'playtime': {'running': false}};
  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) =>
      remotePage(const [], offset, limit);
  @override
  List<String> remoteLog(int n) => const [];
  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async => {'ok': true};
}

// RFC 6979, A.2.5: P-256 with SHA-256, message "sample".
final _key = BigInt.parse('C9AFA9D845BA75166B5C215767B1D6934E50C3DB36E89B127B8A622B120F6721', radix: 16);
final _r = BigInt.parse('EFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716', radix: 16);
final _s = BigInt.parse('F7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8', radix: 16);

void main() {
  test('RFC 6979 test vector and verification', () {
    expect(RemoteTls.sign(_key, utf8.encode('sample')), [_r, _s]);
    final q = RemoteTls.publicKey(_key);
    expect(RemoteTls.verify(q, utf8.encode('sample'), [_r, _s]), isTrue);
    expect(RemoteTls.verify(q, utf8.encode('samplE'), [_r, _s]), isFalse);
  });

  test('same proof and formats as the Python edition', () {
    final fp = 'ab' * 32;
    expect(RemoteTls.fingerprintB64(fp).length, 43);
    expect(RemoteTls.pretty(fp, 2), 'ABAB ABAB');
    // Value computed with src/steam_idle/remote_tls.py: cert_proof("secret", "ab" * 32)
    expect(RemoteTls.certProof('secret', fp),
        Hmac(sha256, utf8.encode('secret')).convert(utf8.encode('sia-cert-v1|$fp')).toString());
    expect(RemoteTls.certProof('secret', fp.toUpperCase()), RemoteTls.certProof('secret', fp));
  });

  test('renew rules', () {
    final now = DateTime(2030, 1, 15);
    expect(RemoteTls.renewDue('never', DateTime(2000), 1, 'days', starting: true, now: now), isFalse);
    expect(RemoteTls.renewDue('start', now, 1, 'days', starting: true, now: now), isTrue);
    expect(RemoteTls.renewDue('start', now, 1, 'days', starting: false, now: now), isFalse);
    expect(RemoteTls.renewDue('interval', now.subtract(const Duration(days: 2)), 3, 'days', starting: true, now: now), isFalse);
    expect(RemoteTls.renewDue('interval', now.subtract(const Duration(days: 14)), 2, 'weeks', starting: false, now: now), isTrue);
  });

  group('HTTPS server', () {
    late Directory dir;
    late RemoteCertInfo cert;
    late RemoteServer server;
    const secret = 'pair-secret';

    setUp(() async {
      dir = Directory.systemTemp.createTempSync('sia_tls');
      cert = RemoteCertStore(dir).create();
      server = RemoteServer(bridge: _Bridge(), appKind: 'flutter', version: '3.0.9');
      await server.start(
          port: 0, token: 'ABCD2345', address: InternetAddress.loopbackIPv4, tls: cert, pairSecret: secret);
    });

    tearDown(() async {
      await server.stop();
      dir.deleteSync(recursive: true);
    });

    Future<(String, int, Map)> get(String path, {String? token}) async {
      String seen = '';
      final client = HttpClient()
        ..badCertificateCallback = (c, host, port) {
          seen = sha256.convert(c.der).toString();
          return seen == cert.fingerprint; // pinning, like the phone app
        };
      try {
        final req = await client.getUrl(Uri.parse('https://127.0.0.1:${server.port}$path'));
        if (token != null) req.headers.set(HttpHeaders.authorizationHeader, 'Bearer $token');
        final res = await req.close();
        final body = jsonDecode(await utf8.decoder.bind(res).join()) as Map;
        return (seen, res.statusCode, body);
      } finally {
        client.close(force: true);
      }
    }

    test('certificate matches the stored fingerprint; ping says tls', () async {
      final der = RemoteTls.pemToDer(cert.certFile.readAsStringSync());
      expect(cert.fingerprint, sha256.convert(der).toString());
      final (fp, status, ping) = await get('/api/v1/ping');
      expect(fp, cert.fingerprint);
      expect(status, 200);
      expect(ping['tls'], isTrue);
      expect(ping['capabilities'], contains('tls'));
    });

    test('renewal proof and pairing secret', () async {
      final (_, status, body) = await get('/api/v1/cert');
      expect(status, 200);
      expect(body['proof'], RemoteTls.certProof(secret, cert.fingerprint));
      expect((await get('/api/v1/pairing')).$2, 401);
      final (_, ok, pairing) = await get('/api/v1/pairing', token: 'ABCD2345');
      expect(ok, 200);
      expect(pairing['secret'], secret);
    });

    test('plain http is refused', () async {
      final client = HttpClient();
      try {
        final req = await client.getUrl(Uri.parse('http://127.0.0.1:${server.port}/api/v1/ping'));
        await (await req.close()).drain<void>();
        fail('plain http must not work');
      } catch (e) {
        expect(e, isNot(isA<TestFailure>()));
      } finally {
        client.close(force: true);
      }
      expect((await get('/api/v1/ping')).$2, 200);
    });

    test('QR link carries fingerprint and secret', () {
      const a = RemoteAddress('192.168.1.5', 'eth0', RemoteAddressKind.home);
      final url = a.url(8765, token: 'abcd-2345', fingerprint: cert.fingerprint, secret: secret);
      expect(url, startsWith('https://192.168.1.5:8765/?t=ABCD2345&fp='));
      expect(url, endsWith('&s=$secret'));
      expect(a.url(1, token: 'abcd2345'), 'http://192.168.1.5:1/?t=ABCD2345');
    });

    test('store keeps or renews', () {
      final store = RemoteCertStore(dir);
      expect(store.ensure('never', 30, 'days', starting: true).fingerprint, cert.fingerprint);
      expect(store.ensure('start', 30, 'days', starting: true).fingerprint, isNot(cert.fingerprint));
    });
  });
}
