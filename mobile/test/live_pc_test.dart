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
    expect(await a.log(5), isNotEmpty);
    expect((await a.events(0)).seq, greaterThanOrEqualTo(0));
  }, skip: skip);

  test('actions, refusals and a wrong code', () async {
    final a = api();
    expect(await a.action('set_playtime_slots', {'value': 6}), contains('set_playtime_slots'));
    expect((await a.status()).playtime.slots, 6);
    await expectLater(a.action('achievements_start'), throwsA(isA<ServerError>()));
    await expectLater(Api.forTarget(Pairing.parse('http://$addr/?t=WRONGCOD')!).status(), throwsA(isA<AuthError>()));
  }, skip: skip);

  test('an address nobody answers on is "offline"', () async {
    await expectLater(Api('http://127.0.0.1:1', 'X').status(), throwsA(isA<OfflineError>()));
  });
}
