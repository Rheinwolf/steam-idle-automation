import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/credential_store.dart';
import 'package:steam_idle_preview/core/master_key.dart';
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

/// Calls [use] with ports from anywhere until one works. Windows can lock whole ranges for only TCP or only UDP, and
/// the ports it hands out itself follow each other: all of them can lie in one locked range.
Future<void> _onSomePort(Future<bool> Function(int port) use) async {
  final random = Random();
  for (var i = 0; i < 200; i++) {
    try {
      if (await use(20000 + random.nextInt(40001))) return;
    } on SocketException {
      continue;
    }
  }
  throw StateError('no port is free for TCP and UDP');
}

class _Bridge implements RemoteBridge {
  @override
  Map<String, dynamic> remotePush(bool encrypted) => {'enabled': true, 'topic': encrypted ? 'sia-a' : ''};

  @override
  Map<String, dynamic> remoteSteamLogin(bool encrypted) =>
      {'state': 'code', 'url': encrypted ? 'https://s.team/q/1/2' : ''};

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

  String legacy(SecretVault v, String plain) => 'dpapi1:${base64.encode(v.protect(Uint8List.fromList(utf8.encode(plain))))}';

  group('SecretBox (v3.7.9: sia1: AES-256-GCM)', () {
    late _FakeVault vault;
    setUp(() => SecretBox.setVault(vault = _FakeVault()));
    tearDown(() => SecretBox.setVault(null));

    test('seal / open round trip, unchanged secret keeps its text', () {
      final sealed = SecretBox.seal('ABCD2345');
      expect(sealed, startsWith('sia1:'));
      expect(sealed.contains('ABCD2345'), isFalse);
      expect(base64.decode(sealed.substring(5)).length, 12 + 8 + 16);
      expect(SecretBox.seal('ABCD2345'), sealed);
      expect(SecretBox.open(sealed), ('ABCD2345', true));
      expect(SecretBox.seal(''), '');
      expect(SecretBox.seal(sealed), sealed);
    });

    test('other master key or damage gives an empty value, plain text passes', () {
      final sealed = SecretBox.seal('secret');
      final before = MasterKey.keyDir();
      try {
        MasterKey.setKeyDir(Directory.systemTemp.createTempSync('sia_other').path);
        SecretBox.clearCache();
        expect(SecretBox.open(sealed), ('', false));
      } finally {
        MasterKey.setKeyDir(before);
        SecretBox.clearCache();
      }
      expect(SecretBox.open(sealed), ('secret', true));
      expect(SecretBox.open('sia1:!!not base64!!'), ('', false));
      expect(SecretBox.open('plain'), ('plain', true));
    });

    test('old dpapi1: value opens and is sealed again as sia1:', () {
      final old = legacy(vault, 'K' * 32);
      expect(SecretBox.open(old), ('K' * 32, true));
      expect(SecretBox.hasPlain({'api_key': old}), isTrue);
      final fresh = SecretBox.seal(old);
      expect(fresh, startsWith('sia1:'));
      expect(SecretBox.open(fresh), ('K' * 32, true));
      SecretBox.setVault(_FakeVault('someone-else'));
      expect(SecretBox.open(old), ('', false));
      expect(SecretBox.seal(old), old); // what cannot be opened stays untouched
    });

    test('no master key: plain text stays, dpapi1: never becomes plain text', () {
      SecretBox.setKeySource(() => null);
      try {
        expect(SecretBox.seal('abc'), 'abc');
        expect(SecretBox.hasPlain({'api_key': 'abc'}), isFalse);
        final old = legacy(vault, 'abc');
        expect(SecretBox.seal(old), old);
      } finally {
        SecretBox.setKeySource(null);
      }
    });

    test('shared vectors: values sealed by the Python app open here', () {
      final data = jsonDecode(File('$shared/sia1_vectors.json').readAsStringSync()) as Map<String, dynamic>;
      final key = Uint8List.fromList(base64.decode(data['key'] as String));
      for (final v in data['values'] as List) {
        expect(SecretBox.decrypt(v['sealed'] as String, key), v['plain'], reason: '${v['by']}');
      }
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
      for (var i = 0; i < 50 && !'${disk()['remote_token']}'.startsWith('sia1:'); i++) {
        await Future<void>.delayed(const Duration(milliseconds: 20));
      }
      final d = disk();
      for (final k in ['api_key', 'remote_token', 'remote_pair_secret']) {
        expect(d[k], startsWith('sia1:'), reason: k);
      }
      expect(d['steam_id'], '7656');
      final again = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(again.config.remoteToken, 'ABCD2345');
    });

    test('old dpapi1: file is sealed as sia1: on load', () async {
      final v = _FakeVault();
      SecretBox.setVault(v);
      File('${tmp.path}${Platform.pathSeparator}config.json')
          .writeAsStringSync(jsonEncode({'api_key': legacy(v, 'K' * 32)}));
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path, asBaseline: true);
      expect(st.config.apiKey, 'K' * 32);
      expect(disk()['api_key'], startsWith('sia1:'));
      final again = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(again.config.apiKey, 'K' * 32);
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
      await _onSomePort((port) async {
        await server.start(port: port, token: 'ABCD2345', address: InternetAddress.loopbackIPv4, pairSecret: secret);
        return server.discoverable;
      });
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
      expect(server.discoverable, isTrue);
      final sock = await RawDatagramSocket.bind(InternetAddress.loopbackIPv4, 0);
      final req = List<int>.filled(kDiscoverMinBytes, 0x20)..setAll(0, ascii.encode(kDiscoverMagic));
      final got = Completer<Datagram>();
      sock.listen((e) {
        final d = e == RawSocketEvent.read ? sock.receive() : null;
        if (d != null && !got.isCompleted) got.complete(d);
      });
      // UDP may lose a packet, also on one computer: ask again until the answer comes.
      void ask() => sock.send(req, InternetAddress.loopbackIPv4, server.port);
      ask();
      final again = Timer.periodic(const Duration(milliseconds: 500), (_) => ask());
      final dg = await got.future.timeout(const Duration(seconds: 10)).whenComplete(again.cancel);
      sock.close();
      final answer = jsonDecode(utf8.decode(dg.data));
      expect(answer, {'sia': 1, 'port': server.port, 'id': RemoteTls.pcId(secret), 'tls': false});
      expect(dg.data.length <= req.length, isTrue);
      expect(remoteDiscoverAnswer(ascii.encode(kDiscoverMagic), 1, secret, true), isNull);
      expect(remoteDiscoverAnswer(req, 1, '', true), isNull);
    });

    test('a taken UDP port only switches the discovery off', () async {
      await server.stop();
      await _onSomePort((port) async {
        final udp = await RawDatagramSocket.bind(InternetAddress.loopbackIPv4, port, reuseAddress: false);
        addTearDown(udp.close);
        await server.start(port: port, token: 'ABCD2345', address: InternetAddress.loopbackIPv4, pairSecret: secret);
        return true;
      });
      expect(server.running, isTrue);
      expect(server.discoverable, isFalse);
      expect((await status('Bearer ABCD2345')).$1, 200);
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
