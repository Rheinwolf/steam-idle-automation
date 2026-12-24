// The open line of the Android app (v4.7.7), against the real Python server and a stand-in for the letter box;
// how to start them: see live_pc_test.dart and road_test.dart.
import 'dart:async';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_remote/shared/relay_letter.dart';
import 'package:steam_idle_remote/api/api.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/api/pc_store.dart';
import 'package:steam_idle_remote/api/road_line.dart';
import 'package:steam_idle_remote/app_state.dart';
import 'package:steam_idle_remote/background.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';
import 'package:steam_idle_remote/live.dart';
import 'package:steam_idle_remote/ui/notify_section.dart';

class _Store extends PcStore {
  List<Pc> pcs = [];
  AppPrefs prefs = const AppPrefs();
  @override
  Future<List<Pc>> load() async => pcs;
  @override
  Future<void> save(List<Pc> list) async => pcs = list;
  @override
  Future<void> saveWatch(Pc pc) => update(
      pc.id, (p) => p.copyWith(lastSeq: pc.lastSeq, lastOkMs: pc.lastOkMs, offlineAlerted: pc.offlineAlerted));
  @override
  Future<AppPrefs> loadPrefs() async => prefs;
  @override
  Future<void> savePrefs(AppPrefs p) async => prefs = p;
}

void main() {
  final near = Platform.environment['SIA_FAKE_PC'], road = Platform.environment['SIA_FAKE_PC_ROAD'];

  setUpAll(() => HttpOverrides.global = _RealHttp());
  setUp(() {
    L10n.init(const Locale('en'));
    Api.forgetWays();
    Api.roadMode = 'auto';
    Api.discoverTarget = InternetAddress.loopbackIPv4;
  });

  Future<void> until(bool Function() done) async {
    final watch = Stopwatch()..start();
    while (!done()) {
      if (watch.elapsed > const Duration(seconds: 15)) fail('nothing came');
      await Future<void>.delayed(const Duration(milliseconds: 20));
    }
  }

  test('at home the news come while the PC holds the request', () async {
    final at = near!.split(':'), store = _Store(), got = <String>[];
    store.pcs = [Pc(id: 'n', host: at.first, port: int.parse(at.last), token: 'TESTTEST', name: 'PC')];
    final line = NewsLine(store, 'n', show: (pc, e, body) async => got.add(body));
    unawaited(line.run());
    await until(() => store.pcs.single.lastSeq >= 0);
    expect(line.ok, isTrue);
    expect(got, isEmpty); // old news stay old
    final watch = Stopwatch()..start();
    await Api.forPc(store.pcs.single).action('notify_test', {'value': 1});
    await until(() => got.isNotEmpty);
    expect(got, ['Test']);
    expect(watch.elapsedMilliseconds, inInclusiveRange(900, 6000));
    line.close();
    final seq = store.pcs.single.lastSeq;
    await Api.forPc(store.pcs.single).action('notify_test');
    await Future<void>.delayed(const Duration(milliseconds: 500));
    expect((got.length, store.pcs.single.lastSeq), (1, seq)); // a closed line keeps quiet
  }, skip: near == null ? 'set SIA_FAKE_PC' : null);

  test('on the road the letter box rings', () async {
    final at = road!.split(':'), store = _Store(), got = <String>[];
    final (_, fp) = await Api.probe(at.first, int.parse(at.last));
    final pc = Pc(id: 'r', host: at.first, port: int.parse(at.last), token: 'TESTTEST', fp: fp, secret: 'test-pair-secret', name: 'PC');
    final way = await Api.forPc(pc).road();
    store.pcs = [Pc(id: 'r', host: at.first, port: 1, token: 'TESTTEST', fp: fp, secret: 'test-pair-secret', name: 'PC', relay: way)];
    final line = NewsLine(store, 'r', show: (pc, e, body) async => got.add(body));
    unawaited(line.run());
    await until(() => store.pcs.single.lastSeq >= 0);
    await Future<void>.delayed(const Duration(seconds: 1)); // the line to the box stands
    await Api.forPc(pc).action('notify_test');
    await until(() => got.isNotEmpty);
    expect(got, ['Test']);
    line.close();
  }, skip: road == null ? 'set SIA_FAKE_PC_ROAD' : null, timeout: const Timeout(Duration(minutes: 1)));

  test('an old letter box has no such line, a missing one is an error', () async {
    final old = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    old.listen((r) => (r.response..statusCode = 404).close());
    RelayWay at(int port) => RelayWay(url: 'http://127.0.0.1:$port', access: 'A' * 43, key: 'E' * 43);
    expect(await RoadLine.open(at(old.port)), isNull);
    final gone = at(old.port);
    await old.close(force: true);
    await expectLater(RoadLine.open(gone), throwsA(isA<RelayError>()));
  });

  test('a PC that does not answer is tried again, slower and slower, until the user looks', () async {
    final store = _Store()..pcs = [const Pc(id: 'x', host: '127.0.0.1', port: 1, token: 'TESTTEST', name: 'PC')];
    var changes = 0;
    final line = NewsLine(store, 'x', onChange: () => changes++, unit: const Duration(milliseconds: 1));
    unawaited(line.run());
    await until(() => line.ok == false);
    expect((line.name, changes), ('PC', 1));
    line
      ..poke()
      ..close();
  });

  test('the choice of news, kept with the settings', () {
    const all = AppPrefs();
    final some = AppPrefs.fromJson(all.copyWith(live: false, roadMinutes: 60, notifyStopped: false, notifyStarted: true).toJson());
    expect((some.live, some.liveRoad, some.roadMinutes, some.liveAwake), (false, true, 60, false));
    String? say(String kind, AppPrefs p) => Background.text(RemoteEvent(seq: 1, kind: kind), p);
    expect((say('playtime_stopped', all), say('playtime_stopped', some)), ('Playtime stopped with work left', null));
    expect((say('playtime_started', all), say('playtime_started', some)), (null, 'Playtime started'));
    expect(AppPrefs.fromJson(const {'roadMinutes': 1}).roadMinutes, 15);
  });

  for (final android in [true, false]) {
    testWidgets('the settings, ${android ? 'Android' : 'iPhone'}', (tester) async {
      final s = AppState(store: _Store()), pc = const Pc(id: 'a', host: 'h', port: 1, token: 't');
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(
              body: SingleChildScrollView(
                  child: ListenableBuilder(
                      listenable: s, builder: (_, _) => NotifySection(s: s, pc: pc, android: android, spared: () async => false))))));
      await tester.pump();
      Finder at(String key) => find.byKey(ValueKey(key));
      expect(at('push_battery'), android ? findsOneWidget : findsNothing);
      await tester.tap(at('notify_more'));
      await tester.pumpAndSettle();
      expect(at('live'), android ? findsOneWidget : findsNothing);
      await tester.ensureVisible(at('kind_started'));
      await tester.tap(at('kind_started'));
      await tester.pump();
      expect(s.prefs.notifyStarted, isTrue);
      expect(tester.takeException(), isNull);
    });
  }
}

class _RealHttp extends HttpOverrides {}
