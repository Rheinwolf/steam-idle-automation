// v4.7.2: the PC keeps every ping and the phone shows the history. The rules of the PC are checked in
// tests/test_ping_history.py, the same reading cases run in mobile/ios-native/SIARemoteTests/CoreTests.swift.
// The live part talks to mobile/tool/fake_pc.py (SIA_FAKE_PC, SIA_FAKE_PC_ROAD), see live_pc_test.dart and road_test.dart.
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pc_store.dart';
import 'package:steam_idle_remote/api/ping_history.dart';
import 'package:steam_idle_remote/api/reach.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/ping_page.dart';

class _Store extends PcStore {
  AppPrefs prefs = const AppPrefs();
  @override
  Future<void> savePrefs(AppPrefs p) async => prefs = p;
}

class _RealHttp extends HttpOverrides {}

void main() {
  setUp(() {
    L10n.init(const Locale('de'));
    HttpOverrides.global = _RealHttp();
    Api.roadMode = 'auto';
    Api.forgetWays();
    Api.discoverTarget = InternetAddress.loopbackIPv4;
  });

  test('reads what the PC wrote down', () {
    final h = PingHistory.fromJson(const {
      'keep': false,
      'total': 3,
      'up': {'count': 2, 'best': 10, 'mean': 15.5, 'slowest': 21},
      'down': {'count': 0},
      'pings': [
        {'t': 1800000000000, 'dir': 'up', 'ms': 10, 'way': 'cloudflare', 'name': 'iPhone'},
        {'t': 1800000000001, 'dir': 'down', 'ms': 21.5, 'way': 'pigeon'},
        {'t': 'x', 'ms': 5},
        null,
      ],
    });
    expect((h.keep, h.total, h.up.count, h.up.mean, h.down.count, h.down.best), (false, 3, 2, 15.5, 0, null));
    expect([for (final e in h.entries) (e.ms, e.down, e.reach, e.name)], [(10.0, false, Reach.cloudflare, 'iPhone'), (21.5, true, null, '')]);
    expect((h.of(down: true).length, h.of(down: false).length), (1, 1));
    final empty = PingHistory.fromJson(const {});
    expect((empty.keep, empty.total, empty.entries.length), (true, 0, 0));
    final now = DateTime.fromMillisecondsSinceEpoch(1800000000000);
    expect([for (final p in ['day', 'week', 'all']) PingHistory.since(p, now)], [1799913600000, 1799395200000, 0]);
  });

  test('options are kept, nonsense is not', () {
    const p = AppPrefs(pingBoth: false, pingDir: 'down', pingPeriod: 'all', pingId: 'abcd1234');
    final back = AppPrefs.fromJson(p.toJson());
    expect((back.pingBoth, back.pingDir, back.pingPeriod, back.pingId), (false, 'down', 'all', 'abcd1234'));
    final old = AppPrefs.fromJson(const {'pingDir': 'left', 'pingPeriod': 5, 'pingId': '../x'});
    expect((old.pingBoth, old.pingDir, old.pingPeriod, old.pingId), (true, 'both', 'week', ''));
  });

  Future<void> press(WidgetTester tester, AppState s) async {
    await tester.tap(find.byKey(const ValueKey('ping')));
    await tester.pump(const Duration(milliseconds: 20));
    for (var i = 0; i < 200 && (s.pinging != null || i < 10); i++) {
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 30)));
      await tester.pump(const Duration(milliseconds: 50));
    }
    await tester.runAsync(s.loadPings); // the page loads by itself, here only the end of it matters
    await tester.pump();
  }

  final addr = Platform.environment['SIA_FAKE_PC'];
  testWidgets('both directions, from the PC and back', (tester) async {
    await tester.binding.setSurfaceSize(const Size(400, 2400));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    final store = _Store(), s = AppState(store: store)
      ..pcs = [Pc(id: 'a', host: addr!.split(':').first, port: int.parse(addr.split(':').last), token: 'TESTTEST', name: 'PC')]
      ..openId = 'a'
      ..ping = const Ping(capabilities: {'pings'});
    addTearDown(s.dispose);
    await s.setPrefs(s.prefs.copyWith(pingCount: 3));
    await tester.pumpWidget(MaterialApp(home: PingPage(s: s)));
    await tester.runAsync(s.loadPings);
    final before = s.pingHistory!;

    await press(tester, s);
    expect(s.pings.down, greaterThan(0));
    expect(store.prefs.pingId, matches(r'^[a-z]{8}$'));
    final h = s.pingHistory!;
    expect((h.total - before.total, h.up.count - before.up.count, h.down.count - before.down.count), (6, 3, 3));
    expect(h.entries.last.name, 'Android');
    expect(find.text(t('ping_down')), findsWidgets);
    expect(find.text(t('ping_kept', [h.total])), findsOneWidget);

    await tester.tap(find.byKey(const ValueKey('ping_list')));
    await tester.pumpAndSettle();
    expect(find.textContaining(' · Android'), findsWidgets);
    await s.setPrefs(s.prefs.copyWith(pingDir: 'up', pingBoth: false));
    await tester.pump();
    expect(find.textContaining('${t('ping_down')} · '), findsNothing);

    await press(tester, s); // now the PC does not measure
    expect(s.pings.down, isNull);
    expect((s.pingHistory!.up.count - h.up.count, s.pingHistory!.down.count), (3, h.down.count));
    await tester.pump(const Duration(minutes: 1)); // the time limits of the calls
    expect(tester.takeException(), isNull);
  }, skip: addr == null);

  final road = Platform.environment['SIA_FAKE_PC_ROAD'];
  test('through the letter box', () async {
    final host = road!.split(':').first, port = int.parse(road.split(':').last);
    final (_, fp) = await Api.probe(host, port);
    final pc = Pc(id: 'p', host: host, port: port, token: 'TESTTEST', fp: fp, secret: 'test-pair-secret');
    final box = await Api.forPc(pc).road();
    final far = Api.forPc(Pc(id: 'p', host: host, port: 1, token: pc.token, fp: fp, secret: pc.secret, relay: box));
    final first = await far.sendPings({'phone': 'roadtest', 'way': 'cloudflare', 'next': true});
    final back = await far.sendPings({'phone': 'roadtest', 'way': 'cloudflare', 'mark': first['mark'] as Object});
    expect(back['ms'], greaterThan(0));
    expect((await far.pings()).of(down: true).last.reach, Reach.cloudflare);
  }, skip: road == null ? 'set SIA_FAKE_PC_ROAD=host:port' : null);
}
