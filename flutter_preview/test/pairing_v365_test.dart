import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/credential_store.dart';
import 'package:steam_idle_preview/core/remote_server.dart';
import 'package:steam_idle_preview/core/remote_tls.dart';
import 'package:steam_idle_preview/core/safe_store.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

/// Reversible stand-in for DPAPI, bound to one "account" (same idea as the Python test).
class _FakeVault implements SecretVault {
  _FakeVault([this.account = 'tobias']);
  final String account;
  int calls = 0;

  @override
  Uint8List protect(Uint8List data) {
    calls++;
    return Uint8List.fromList([...utf8.encode('V1$account|'), ...data.map((b) => b ^ 0x5a), calls % 251]);
  }

  @override
  Uint8List unprotect(Uint8List blob) {
    final head = utf8.encode('V1$account|');
    for (var i = 0; i < head.length; i++) {
      if (blob.length <= i || blob[i] != head[i]) throw StateError('other account');
    }
    return Uint8List.fromList(blob.sublist(head.length, blob.length - 1).map((b) => b ^ 0x5a).toList());
  }
}

class _Bridge implements RemoteBridge {
  @override
  Map<String, dynamic> remoteStatus() => {};
  @override
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit) =>
      remotePage(const [], offset, limit);
  @override
  List<String> remoteLog(int n) => const [];
  @override
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body) async => {'ok': true};
}

void main() {
  final shared = '${Directory.current.path}/../tests/fixtures/shared';

  group('SecretBox', () {
    setUp(() => SecretBox.setVault(_FakeVault()));
    tearDown(() => SecretBox.setVault(null));

    test('seal / open round trip, unchanged secret keeps its text', () {
      final sealed = SecretBox.seal('ABCD2345');
      expect(sealed, startsWith('dpapi1:'));
      expect(sealed.contains('ABCD2345'), isFalse);
      expect(SecretBox.seal('ABCD2345'), sealed);
      expect(SecretBox.open(sealed), ('ABCD2345', true));
      expect(SecretBox.seal(''), '');
    });

    test('other account gives an empty value, plain text passes', () {
      final sealed = SecretBox.seal('secret');
      SecretBox.setVault(_FakeVault('someone-else'));
      expect(SecretBox.open(sealed), ('', false));
      expect(SecretBox.open('plain'), ('plain', true));
    });

    test('no vault (Linux, macOS): plain text stays', () {
      SecretBox.setVault(null, disableAuto: true);
      expect(SecretBox.seal('abc'), 'abc');
      expect(SecretBox.hasPlain({'api_key': 'abc'}), isFalse);
    });
  });

  group('config.json', () {
    late Directory tmp;
    setUp(() {
      SecretBox.setVault(_FakeVault());
      CredentialStore.setBackend(null);
      tmp = Directory.systemTemp.createTempSync('sia_secret');
    });
    tearDown(() {
      SecretBox.setVault(null);
      SafeStore.forget('${tmp.path}${Platform.pathSeparator}config.json');
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      tmp.deleteSync(recursive: true);
    });

    Map<String, dynamic> disk() =>
        jsonDecode(File('${tmp.path}${Platform.pathSeparator}config.json').readAsStringSync()) as Map<String, dynamic>;

    test('old plain-text file is sealed on load and opens again after a restart', () async {
      File('${tmp.path}${Platform.pathSeparator}config.json').writeAsStringSync(
          jsonEncode({'api_key': 'K' * 32, 'remote_token': 'ABCD2345', 'remote_pair_secret': 's' * 43, 'steam_id': '7656'}));
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      expect(st.config.apiKey, 'K' * 32);
      expect(st.config.remoteToken, 'ABCD2345');
      expect(st.config.remotePairSecret, 's' * 43);
      for (var i = 0; i < 50 && !SecretBox.isSealed(disk()['remote_token']); i++) {
        await Future<void>.delayed(const Duration(milliseconds: 20));
      }
      final d = disk();
      for (final k in ['api_key', 'remote_token', 'remote_pair_secret']) {
        expect(d[k], startsWith('dpapi1:'), reason: k);
      }
      expect(d['steam_id'], '7656');
      final again = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(again.config.remoteToken, 'ABCD2345');
    });

    test('savePatch seals a new code', () async {
      await ConfigStore.savePatch({'remote_token': 'WXYZ2345'}, customDir: tmp.path);
      expect(SecretBox.open(disk()['remote_token']), ('WXYZ2345', true));
    });
  });

  group('one-time codes', () {
    test('shared test values (same as Python and the phone app)', () {
      final data = jsonDecode(File('$shared/otp_vectors.json').readAsStringSync()) as Map<String, dynamic>;
      for (final v in data['codes'] as List) {
        expect(RemoteTls.otpCode(data['secret'] as String, atSeconds: v['time'] as int), v['code']);
      }
      expect(RemoteTls.pcId(data['secret'] as String), data['pc_id']);
      final rfc = data['rfc6238_sha256'] as Map<String, dynamic>;
      for (final v in rfc['codes'] as List) {
        expect(RemoteTls.otpCode(rfc['key'] as String, atSeconds: v['time'] as int), v['code']);
      }
    });

    test('one step of clock drift is fine, three are not', () {
      final secret = RemoteTls.newPairSecret();
      const t = 1800000000;
      final code = RemoteTls.otpCode(secret, atSeconds: t);
      expect(RemoteTls.otpMatches(code, secret, atSeconds: t + 45), isTrue);
      expect(RemoteTls.otpMatches(code, secret, atSeconds: t + 95), isFalse);
      expect(RemoteTls.otpMatches(code, '', atSeconds: t), isFalse);
    });
  });

  group('server', () {
    late RemoteServer server;
    late HttpClient client;
    final secret = RemoteTls.newPairSecret();

    setUp(() async {
      server = RemoteServer(bridge: _Bridge(), appKind: 'flutter', version: '3.6.5', maxFailures: 3);
      await server.start(port: 0, token: 'ABCD2345', address: InternetAddress.loopbackIPv4, pairSecret: secret);
      client = HttpClient();
    });
    tearDown(() async {
      client.close(force: true);
      await server.stop();
    });

    Future<(int, Map<String, dynamic>)> status(String auth) async {
      final req = await client.getUrl(Uri.parse('http://127.0.0.1:${server.port}/api/v1/status'));
      req.headers.set(HttpHeaders.authorizationHeader, auth);
      final res = await req.close();
      return (res.statusCode, jsonDecode(await utf8.decoder.bind(res).join()) as Map<String, dynamic>);
    }

    test('one-time code and the old pairing code both work, refusal carries the time', () async {
      expect((await status('SIA-OTP ${RemoteTls.otpCode(secret)}')).$1, 200);
      expect((await status('Bearer ABCD2345')).$1, 200);
      final (code, body) = await status('SIA-OTP 00000000');
      expect(code, 401);
      expect(body['time'], isA<int>());
    });

    test('answers a padded discovery broadcast with port and ID only', () async {
      final sock = await RawDatagramSocket.bind(InternetAddress.loopbackIPv4, 0);
      final req = List<int>.filled(kDiscoverMinBytes, 0x20)..setAll(0, ascii.encode(kDiscoverMagic));
      final got = Completer<Datagram>();
      sock.listen((e) {
        final d = e == RawSocketEvent.read ? sock.receive() : null;
        if (d != null && !got.isCompleted) got.complete(d);
      });
      sock.send(req, InternetAddress.loopbackIPv4, server.port);
      final dg = await got.future.timeout(const Duration(seconds: 3));
      sock.close();
      final answer = jsonDecode(utf8.decode(dg.data));
      expect(answer, {'sia': 1, 'port': server.port, 'id': RemoteTls.pcId(secret), 'tls': false});
      expect(dg.data.length <= req.length, isTrue);
      expect(remoteDiscoverAnswer(ascii.encode(kDiscoverMagic), 1, secret, true), isNull);
      expect(remoteDiscoverAnswer(req, 1, '', true), isNull);
    });
  });

  group('own password', () {
    test('generated: 128 URL-safe characters', () {
      final pw = RemoteTls.generatePassword();
      expect(pw.length, 128);
      expect(pw.split('').every(RemoteTls.passwordAlphabet.contains), isTrue);
      expect(RemoteTls.secretProblem(pw), '');
    });

    test('a new pairing gets a 128-character password', () {
      final s = RemoteTls.newPairSecret();
      expect(s.length, 128);
      expect(RemoteTls.secretProblem(s), '');
    });

    test('rules and QR link escaping (same as Python)', () {
      expect(RemoteTls.secretProblem('x' * 15), 'short');
      expect(RemoteTls.secretProblem('x' * 129), 'long');
      expect(RemoteTls.secretProblem('mit leerzeichen 123'), 'chars');
      expect(RemoteTls.secretProblem('A&b=c#d%e+f?g/h!'), '');
      expect(remoteQueryEscape('A&b=c#d%e+f?g/h!~'), 'A%26b%3Dc%23d%25e%2Bf%3Fg%2Fh%21~');
      final link = Uri.parse('https://1.2.3.4:8765/?s=${remoteQueryEscape('A&b=c#d%e+f?g/h!')}');
      expect(link.queryParameters['s'], 'A&b=c#d%e+f?g/h!');
    });
  });
}
