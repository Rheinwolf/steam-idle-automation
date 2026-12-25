// The way to the PC on the road (v4.5.9), against the real Python server and a stand-in for the letter box:
//   python tests/fake_relay.py --port 18767 --access AAA… (43 × A) &
//   python mobile/tool/fake_pc.py --port 18768 --tls --relay http://127.0.0.1:18767 --relay-access AAA… &
//   SIA_FAKE_PC_ROAD=127.0.0.1:18768 flutter test test/road_test.dart
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/shared/relay_letter.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pc_store.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/ui/settings_page.dart';

class _Store extends PcStore {
  List<Pc> pcs = [];
  AppPrefs prefs = const AppPrefs();
  @override
  Future<List<Pc>> load() async => pcs;
  @override
  Future<void> save(List<Pc> list) async => pcs = list;
  @override
  Future<AppPrefs> loadPrefs() async => prefs;
  @override
  Future<void> savePrefs(AppPrefs p) async => prefs = p;
}

void main() {
  final addr = Platform.environment['SIA_FAKE_PC_ROAD'];
  final skip = addr == null ? 'set SIA_FAKE_PC_ROAD=host:port (see above)' : null;
  const secret = 'test-pair-secret';
  final way = RelayWay(url: 'https://a.b.workers.dev', access: 'A' * 43, key: 'E' * 43);

  setUpAll(() => HttpOverrides.global = _RealHttp());
  setUp(() {
    L10n.init(const Locale('de'));
    Api.forgetWays();
    Api.roadMode = 'auto';
    Api.discoverTarget = InternetAddress.loopbackIPv4;
  });

  Future<Pc> home() async {
    final host = addr!.split(':').first, port = int.parse(addr.split(':').last);
    final (ping, fp) = await Api.probe(host, port);
    expect(ping.canRelay, isTrue);
    return Pc(id: 'p', host: host, port: port, token: 'TESTTEST', fp: fp, secret: secret);
  }

  /// The same PC, but the phone is somewhere else: nobody answers at the PC's home address.
  Pc away(Pc pc, RelayWay? way) =>
      Pc(id: pc.id, host: pc.host, port: 1, token: pc.token, fp: pc.fp, secret: pc.secret, relay: way);

  test('stored with the PC and in the settings of the app', () {
    const pc = Pc(id: 'a', host: 'h', port: 1, token: 't');
    expect(Pc.fromJson(pc.toJson()).relay, isNull);
    final knows = pc.copyWith(relay: () => way);
    expect(Pc.fromJson(knows.toJson()), knows);
    expect(knows.copyWith(host: 'x').relay, way);
    expect(knows.copyWith(relay: () => null).relay, isNull);
    expect(RelayWay.from({...way.toJson(), 'url': 'http://a.b.workers.dev'}), isNull);
    expect(AppPrefs.fromJson(const AppPrefs(road: 'only').toJson()).road, 'only');
    expect(AppPrefs.fromJson(const {'road': 'x'}).road, 'auto');
  });

  test('learned at home, used on the road', () async {
    final pc = await home(), got = (await Api.forPc(pc).road())!;
    final near = Api.forPc(pc.copyWith(relay: () => got));
    expect((await near.status()).host, isNotEmpty);
    expect(Api.wayOf(pc.copyWith(relay: () => got)), isFalse);

    Api.forgetWays();
    final gone = away(pc, got), far = Api.forPc(gone);
    expect((await far.status()).playtime.total, greaterThan(0));
    expect(Api.wayOf(gone), isTrue);
    expect((await far.games(GameList.playtime, 'all', 'portal', 0)).items.single.name, 'Portal 2');
    expect(await far.action('set_playtime_slots', {'value': 7}), contains('set_playtime_slots'));
    expect((await far.status()).playtime.slots, 7);
    await expectLater(far.action('achievements_start'), throwsA(isA<ServerError>()));
    await expectLater(far.logPage(5), throwsA(isA<ServerError>().having((e) => e.code, 'code', 403))); // held back on the PC
    expect(await far.road(), got);

    // v4.6.8: the ping says how long it took and which way it went
    final (farMs, farWay) = await far.timedPing();
    expect((farMs > 0, farWay), (true, true));
    Api.forgetWays();
    expect((await far.timedPing()).$2, isTrue); // the way was not known: looked for first
    Api.forgetWays();
    expect((await near.timedPing()).$2, isFalse);
  }, skip: skip);

  test('only directly, only through the box, and a box that does not know us', () async {
    final pc = await home(), got = (await Api.forPc(pc).road())!;
    Api.roadMode = 'home';
    await expectLater(Api.forPc(away(pc, got)).status(), throwsA(allOf(isA<OfflineError>(), isNot(isA<RoadError>()))));
    await expectLater(Api.forPc(away(pc, got)).timedPing(), throwsA(isA<OfflineError>()));
    Api.roadMode = 'only';
    expect((await Api.forPc(pc.copyWith(relay: () => got)).timedPing()).$2, isTrue);
    expect((await Api.forPc(away(pc, got)).status()).host, isNotEmpty);
    Api.roadMode = 'auto';
    for (final (other, code) in [
      (RelayWay(url: got.url, access: 'I' * 43, key: got.key), 'gone'),
      (RelayWay(url: got.url, access: got.access, key: 'I' * 43), 'key'),
      (RelayWay(url: 'http://127.0.0.1:1', access: got.access, key: got.key), 'net'),
    ]) {
      Api.forgetWays();
      await expectLater(Api.forPc(away(pc, other)).status(), throwsA(isA<RoadError>().having((e) => e.code, 'code', code)));
      Api.forgetWays();
      await expectLater(Api.forPc(away(pc, other)).timedPing(), throwsA(isA<RoadError>().having((e) => e.code, 'code', code)));
      Api.forgetWays();
      expect((await Api.forPc(pc.copyWith(relay: () => other)).status()).host, isNotEmpty); // at home it does not matter
    }
  }, skip: skip);

  test('the app learns the way by itself when the PC is opened', () async {
    final store = _Store()..pcs = [await home()];
    final s = AppState(store: store);
    await s.init();
    for (var i = 0; i < 100 && store.pcs.single.relay == null; i++) {
      await Future<void>.delayed(const Duration(milliseconds: 50));
    }
    expect(store.pcs.single.relay, isNotNull);
    expect(s.conn, Conn.online);
    await Future<void>.delayed(const Duration(milliseconds: 200));
    s.dispose();
  }, skip: skip);

  testWidgets('the choice in the settings', (tester) async {
    final store = _Store();
    final s = AppState(store: store)
      ..pcs = [
        const Pc(id: 'a', host: 'h', port: 1, token: 't', name: 'EINS'),
        Pc(id: 'b', host: 'h', port: 2, token: 't', name: 'ZWEI', relay: way),
      ];
    addTearDown(s.dispose);
    await tester.binding.setSurfaceSize(const Size(500, 1800));
    addTearDown(() => tester.binding.setSurfaceSize(null));
    await tester.pumpWidget(MaterialApp(home: SettingsPage(state: s)));
    expect(find.text(t('road_ready')), findsOneWidget);
    expect(find.text(t('road_none')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('road_only')));
    await tester.pump();
    expect(store.prefs.road, 'only');
    expect(Api.roadMode, 'only');
    expect(tester.takeException(), isNull);
  });
}

class _RealHttp extends HttpOverrides {}
