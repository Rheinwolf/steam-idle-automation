// Talks to the REAL Python remote server (mobile/tool/fake_pc.py) – run with
//   python mobile/tool/fake_pc.py --port 18765 &   SIA_FAKE_PC=127.0.0.1:18765 flutter test test/live_pc_test.dart
// Skipped when SIA_FAKE_PC is not set.
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pairing.dart';

void main() {
  final addr = Platform.environment['SIA_FAKE_PC'];
  final skip = addr == null ? 'set SIA_FAKE_PC=host:port (mobile/tool/fake_pc.py)' : null;
  Api api() => Api.forTarget(Pairing.parse('http://$addr/?t=test-test')!);

  test('ping, status, lists, log, events', () async {
    final a = api();
    final p = await a.ping();
    expect(p.api, 1);
    expect(p.can('playtime_start'), isTrue);
    final s = await a.status();
    expect(s.host, isNotEmpty);
    expect(s.playtime.total, greaterThan(0));
    final page = await a.games(GameList.playtime, 'all', 'portal', 0);
    expect(page.items.single.name, 'Portal 2');
    expect((await a.games(GameList.free, 'waiting', '', 0)).items, isNotEmpty);
    final newest = await a.logPage(1), piece = await a.logPage(5, newest.end - 5);
    expect(newest.run, isNotEmpty);
    expect((piece.run, piece.to, piece.lines.length, piece.lines.last), (newest.run, newest.end, 5, newest.lines.single));
    expect((await a.events(0)).seq, greaterThanOrEqualTo(0));
  }, skip: skip);

  test('actions, refusals and a wrong code', () async {
    final a = api();
    expect(await a.action('set_playtime_slots', {'value': 6}), contains('set_playtime_slots'));
    expect((await a.status()).playtime.slots, 6);
    await expectLater(a.action('achievements_start'), throwsA(isA<ServerError>()));
    await expectLater(Api.forTarget(Pairing.parse('http://$addr/?t=WRONGCOD')!).status(), throwsA(isA<AuthError>()));
  }, skip: skip);

  // Same fake PC with encryption: python mobile/tool/fake_pc.py --port 18766 --tls &  SIA_FAKE_PC_TLS=127.0.0.1:18766
  final tlsAddr = Platform.environment['SIA_FAKE_PC_TLS'];
  final tlsSkip = tlsAddr == null ? 'set SIA_FAKE_PC_TLS=host:port (fake_pc.py --tls)' : null;
  const secret = 'test-pair-secret'; // fake_pc.py default

  test('encrypted PC: probe, pinned calls, pairing secret', () async {
    final host = tlsAddr!.split(':').first, port = int.parse(tlsAddr.split(':').last);
    final (ping, fp) = await Api.probe(host, port);
    expect(ping.tls, isTrue);
    expect(fp.length, 64);
    final a = Api.forTarget(PairTarget(host, port, 'TESTTEST', https: true, fp: fp));
    expect((await a.status()).host, isNotEmpty);
    expect(await a.pairingSecret(), secret);
  }, skip: tlsSkip);

  test('push messages: the channel only travels over the encrypted line', () async {
    final host = tlsAddr!.split(':').first, port = int.parse(tlsAddr.split(':').last);
    final (ping, fp) = await Api.probe(host, port);
    expect(ping.canPush, isTrue);
    final a = Api.forTarget(PairTarget(host, port, 'TESTTEST', https: true, fp: fp));
    await a.action('push_on');
    final p = await a.push();
    expect((p.enabled, p.topic, p.subscribe), (true, 'sia-fake-pc', 'ntfy://ntfy.sh/sia-fake-pc'));
    if (addr != null) expect((await api().push()).topic, isEmpty);
  }, skip: tlsSkip);

  test('Steam sign-in: the link only travels over the encrypted line', () async {
    final host = tlsAddr!.split(':').first, port = int.parse(tlsAddr.split(':').last);
    final a = Api.forTarget(PairTarget(host, port, 'TESTTEST', https: true, fp: (await Api.probe(host, port)).$2));
    await a.action('steam_login_start');
    final got = await a.steamLogin();
    expect((got.state, got.busy, got.url), ('code', true, 'https://s.team/q/1/1234567890'));
    expect((await a.status()).free.login, 'running');
    await a.action('steam_login_cancel');
    expect((await a.steamLogin()).url, isEmpty);
    if (addr != null) await expectLater(api().action('steam_login_start', {'encrypted': true}), throwsA(isA<ServerError>()));
  }, skip: tlsSkip);

  test('encrypted PC: a renewed certificate is taken over only with a valid proof', () async {
    final host = tlsAddr!.split(':').first, port = int.parse(tlsAddr.split(':').last);
    final (_, fp) = await Api.probe(host, port);
    final old = 'ab' * 32; // pretend the phone still pins the previous certificate
    String? stored;
    final good = Api.forTarget(PairTarget(host, port, 'TESTTEST', https: true, fp: old, secret: secret));
    final api = Api(good.baseUrl, good.token, fp: old, secret: secret, onPinChanged: (f) => stored = f);
    expect((await api.status()).host, isNotEmpty);
    expect(stored, fp);
    final bad = Api(good.baseUrl, good.token, fp: old, secret: 'wrong-secret');
    await expectLater(bad.status(), throwsA(isA<CertError>()));
    final none = Api(good.baseUrl, good.token, fp: old);
    await expectLater(none.status(), throwsA(isA<CertError>()));
  }, skip: tlsSkip);

  // v3.6.5: one-time codes and finding a PC that moved to another address (both fake PCs have the secret).
  test('one-time codes replace the pairing code when the app knows the secret', () async {
    final base = 'http://$addr';
    expect((await Api(base, 'WRONGCOD', secret: secret).status()).host, isNotEmpty);
    await expectLater(Api(base, 'WRONGCOD', secret: 'wrong-secret').status(), throwsA(isA<AuthError>()));
    expect(Api(base, 'X', secret: secret).authHeader(), matches(RegExp(r'^SIA-OTP \d{8}$')));
    expect(Api(base, 'TESTTEST').authHeader(), 'Bearer TESTTEST');
  }, skip: skip);

  test('a PC at a new address is found on the home network and remembered', () async {
    final port = int.parse(addr!.split(':').last);
    Api.discoverTarget = InternetAddress.loopbackIPv4;
    try {
      expect(await Api.discover(secret, port), '127.0.0.1');
      expect(await Api.discover('wrong-secret', port, wait: const Duration(milliseconds: 500)), isNull);
      String? moved;
      // 192.0.2.1 = TEST-NET, nobody answers there: the old address of the PC.
      final api = Api('http://192.0.2.1:$port', 'TESTTEST', secret: secret, pcPort: port, onHostChanged: (h) => moved = h);
      expect((await api.status()).host, isNotEmpty);
      expect(moved, '127.0.0.1');
      expect(api.baseUrl, 'http://127.0.0.1:$port');
    } finally {
      Api.discoverTarget = null;
    }
  }, skip: skip, timeout: const Timeout(Duration(seconds: 60)));

  test('an address nobody answers on is "offline"', () async {
    await expectLater(Api('http://127.0.0.1:1', 'X').status(), throwsA(isA<OfflineError>()));
  });
}
