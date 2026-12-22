import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/beat_times_card.dart';
import 'package:steam_idle_preview/core/beat_times.dart';
import 'package:steam_idle_preview/core/beat_times_texts.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/eta.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/live_target.dart';
import 'package:steam_idle_preview/core/price_target.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/theme.dart';

/// Answers like Twitch/IGDB and keeps every request.
class _Igdb {
  _Igdb(this.links, this.times, {this.failAt, this.code = 'network'});
  final List<Map> links, times;
  final int? failAt;
  final String code;
  final calls = <(Uri, String, Map<String, String>)>[];

  Future<Object?> call(Uri url, String body, Map<String, String> headers) async {
    calls.add((url, body, headers));
    if (failAt != null && calls.length > failAt!) throw BeatError(code, 'HTTP');
    if (url.host == 'id.twitch.tv') return {'access_token': 'tok', 'expires_in': 5000};
    final rows = url.path.endsWith('external_games') ? links : times;
    final offset = int.parse(body.split('offset ')[1].split(';')[0]);
    return rows.skip(offset).take(BeatTimes.maxRows).toList();
  }
}

void main() {
  // The same file is checked by tests/test_beat_times.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/beat_times.json').readAsStringSync()) as Map<String, dynamic>;
  late Directory dir;

  setUp(() {
    BeatTimes.forgetToken();
    dir = Directory.systemTemp.createTempSync('beat');
  });
  tearDown(() {
    PriceTarget.clear();
    BeatTimes.setShown(const {});
    CacheStore.closeAll();
    dir.deleteSync(recursive: true);
  });

  Future<BeatResult> refresh(Iterable<int> ids, _Igdb igdb,
          {double now = 1000, bool force = false, String id = 'id', Map<String, Object> options = kBeatDefaults}) =>
      BeatTimes.refresh(ids, dir.path, options,
          clientId: id, secret: 'geheim', force: force, post: igdb.call, now: now, wait: Duration.zero);

  const links = [
    {'id': 1, 'game': 100, 'uid': '10'},
    {'id': 2, 'game': 101, 'uid': '10'},
    {'id': 3, 'game': 200, 'uid': '20'},
  ];
  const times = [
    {'id': 1, 'game_id': 100, 'hastily': 3600, 'normally': 7200, 'count': 2},
    {'id': 2, 'game_id': 101, 'hastily': 36000, 'completely': 72000, 'count': 9},
  ];

  test('same rules as the Python app', () {
    expect(kBeatDefaults, shared['defaults']);
    for (final n in shared['normalized'] as List) {
      expect(BeatTimes.normalize(n[0] as Map<String, dynamic>), n[1]);
    }
    for (final h in shared['hours'] as List) {
      expect(BeatTimes.parseHours(h[0] as String), h[1], reason: '${h[0]}');
    }
    double? d(Object? v) => (v as num?)?.toDouble();
    final all = (shared['times'] as Map).map((k, v) => MapEntry(
        int.parse('$k'), BeatTime(main: d(v[0]), extra: d(v[1]), full: d(v[2]), reports: v[3] as int)));
    final own = (shared['own'] as Map).map((k, v) => MapEntry(int.parse('$k'), d(v)!));
    for (final t in shared['targets'] as List) {
      final o = BeatTimes.normalize(t[0] as Map<String, dynamic>);
      final got = {for (var a = 1; a < 7; a++) '$a': BeatTimes.targetHours(BeatTimes.baseHours(a, all, own, o), o)};
      expect(got, t[1], reason: '${t[0]}');
    }
    final csv = shared['csv'] as Map;
    final (found, bad) = BeatTimes.parseCsv(csv['text'] as String, (csv['names'] as Map).cast<String, int>());
    expect(found.map((k, v) => MapEntry('$k', v)), csv['found']);
    expect(bad, csv['bad']);
  });

  test('IGDB: best known entry counts, unknown games are remembered', () async {
    final first = _Igdb(links, times);
    final r = await refresh([10, 20, 30], first);
    expect(r.targets, {10: 10.0, 20: null, 30: null});
    expect((r.error, r.known), ('', 1));
    expect(BeatTimes.fullHours(dir.path), {10: 20.0});
    expect(BeatTimes.shown(10), 10.0);
    expect(BeatTimes.tip(10), contains('20.0'));
    expect(first.calls.map((c) => c.$1.path), ['/oauth2/token', '/v4/external_games', '/v4/game_time_to_beats']);
    expect(first.calls[1].$2, contains('uid = ("10","20","30")'));
    expect(first.calls[1].$3['Authorization'], 'Bearer tok');
    expect(first.calls.map((c) => '${c.$1}').join(), isNot(contains('geheim')));

    final again = _Igdb([], []);
    expect((await refresh([10, 20, 30], again, now: 2000)).targets[10], 10.0);
    expect(again.calls, isEmpty); // everything answered from the cache
    await refresh([10], again, now: 1000 + 31 * 86400);
    expect(again.calls, isNotEmpty); // too old: asked again
  });

  test('more rows than one answer, no key, failures and aborted runs', () async {
    final many = [for (var n = 0; n <= BeatTimes.maxRows; n++) {'id': n, 'game': n + 1, 'uid': '10'}];
    final r = await refresh([10], _Igdb(many, [{'game_id': BeatTimes.maxRows + 1, 'hastily': 3600, 'count': 1}]));
    expect(r.targets[10], 1.0);

    await BeatTimes.saveOwn(dir.path, {20: 4});
    final none = await refresh([20, 30], _Igdb([], []), id: '');
    expect(none.error, 'no_key');
    expect(none.targets, {20: 4.0, 30: null});

    for (final code in ['login', 'network']) {
      BeatTimes.forgetToken();
      final bad = await refresh([10], _Igdb([], [], failAt: 0, code: code), force: true, now: 9e9);
      expect((bad.error, bad.targets[10]), (code, 1.0));
    }

    BeatTimes.forgetToken();
    final ids = [for (var a = 1000; a <= 1000 + BeatTimes.idBatch; a++) a];
    final cut = _Igdb([{'game': 5, 'uid': '1000'}], [{'game_id': 5, 'hastily': 7200, 'count': 1}], failAt: 3);
    expect((await refresh(ids, cut)).error, 'network');
    expect(BeatTimes.loadCache(dir.path)[1000]!.main, 2.0);
  });

  test('a damaged file of own times comes back from its backup', () async {
    await BeatTimes.saveOwn(dir.path, {10: 1.5});
    await BeatTimes.saveOwn(dir.path, {10: 2.5});
    File('${dir.path}/${BeatTimes.ownFile}').writeAsStringSync('{broken');
    expect(await BeatTimes.loadOwn(dir.path), {10: 1.5});
  });

  test('the target decides how long a game runs', () {
    final skip = AppConfig(targetMode: 'beat', skipAboveHours: 5);
    final fixed = AppConfig(
        targetMode: 'beat', skipAboveHours: 5, beatOptions: BeatTimes.normalize({'beat_missing': 'fixed'}));
    expect(PriceTarget.targetHoursFor(20, fixed), 0.0); // nothing loaded yet
    PriceTarget.setTargets({10: 12.0, 20: null});
    expect(PriceTarget.targetHoursFor(10, skip), 12.0);
    expect(PriceTarget.lacksPrice(20, skip), isTrue);
    expect(PriceTarget.targetHoursFor(20, fixed), 5.0);
    expect(PriceTarget.usesPrices('beat'), isFalse);
    expect(RunControl.isPlaytimeDone({}, 10, 12 * 60, skip), isTrue);
    expect(RunControl.isPlaytimeDone({10}, 10, 11 * 60, skip), isFalse);
    expect(EtaEngine.isEndlessPlaytime(AppConfig(targetMode: 'beat', skipAboveHours: 0, hoursPerGame: 0)), isFalse);
  });

  test('a changed option during a run is a new target, a display option is not', () {
    final c = AppConfig(targetMode: 'beat');
    final before = LiveTarget.ofConfig(c);
    expect(LiveTarget.same(before, LiveTarget.ofPatch({'beat_factor': 150}, c)), isFalse);
    expect(LiveTarget.same(before, LiveTarget.ofPatch(BeatTimes.normalize({'beat_column': false}), c)), isTrue);
    expect(LiveTarget.summary(before), contains('100 %'));
  });

  test('every text has an English entry', () {
    for (final de in kBeatDe.values) {
      expect(enTexts.containsKey(de), isTrue, reason: de);
    }
  });

  testWidgets('settings box changes options', (tester) async {
    tester.view.physicalSize = const Size(900, 1600);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var options = Map.of(kBeatDefaults);
    var saved = 0;
    final id = TextEditingController(), secret = TextEditingController();
    addTearDown(id.dispose);
    addTearDown(secret.dispose);
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (_, setState) => BeatTimesBox(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              onChanged: (o) => setState(() => options = o),
              clientId: id,
              clientSecret: secret,
              status: 'ok',
              onSave: () {},
              onReload: () => saved++,
              onImport: null,
              onGetKey: () {},
            ),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('beat_factor')), findsNothing);
    await tester.tap(find.byKey(const ValueKey('beat_advanced')));
    await tester.pump();
    await tester.enterText(find.byKey(const ValueKey('beat_factor')), '150');
    await tester.pump();
    await tester.enterText(find.byKey(const ValueKey('beat_extra_hours')), '1,5');
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('beat_column')));
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('beat_reload')));
    await tester.pump();
    expect((options['beat_factor'], options['beat_extra_hours'], options['beat_column'], saved), (150, 1.5, false, 1));
  });
}
