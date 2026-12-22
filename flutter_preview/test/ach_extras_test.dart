import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/ach_extras_view.dart';
import 'package:steam_idle_preview/core/ach_extras.dart';
import 'package:steam_idle_preview/core/ach_extras_texts.dart';
import 'package:steam_idle_preview/core/cache_manager.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/theme.dart';

const _sid = '76561197960265805'; // base + 77
const _rates = {
  'achievementpercentages': {
    'achievements': [
      {'name': 'a', 'percent': '80'},
      {'name': 'b', 'percent': 10},
    ],
  },
};
const _own = {
  'playerstats': {
    'achievements': [
      {'apiname': 'a', 'achieved': 1, 'unlocktime': 1700000000},
      {'apiname': 'b', 'achieved': 0, 'unlocktime': 0},
    ],
  },
};

Map<String, Object> _opts([Map<String, Object> more = const {}]) =>
    AchExtras.normalize({'ach_scan_delay_ms': 0, ...more});

void _same(Object? got, Object? want, String why) =>
    want is double ? expect(got, closeTo(want, 1e-5), reason: why) : expect(got, want, reason: why);

void main() {
  // The same file is checked by tests/test_ach_extras.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/ach_extras.json').readAsStringSync()) as Map<String, dynamic>;

  test('options match the Python app', () {
    expect(kExtrasDefaults, shared['defaults']);
    for (final c in shared['options'] as List) {
      final got = AchExtras.normalize(c['in'] as Map<String, dynamic>);
      (c['out'] as Map).forEach((k, v) => expect(got[k], v, reason: '$k'));
    }
    expect(const AppConfig().extrasOptions, kExtrasDefaults);
  });

  test('ranking matches the Python app', () {
    for (final c in shared['rate'] as List) {
      final got = AchExtras.rateGame(
          1,
          'G',
          c['unlocked'] as int,
          c['total'] as int,
          (c['rates'] as Map).map((k, v) => MapEntry('$k', (v as num).toDouble())),
          (c['own'] as List?)?.cast<String>(),
          AchExtras.normalize(c['options'] as Map<String, dynamic>),
          (c['hours'] as num?)?.toDouble());
      final want = c['result'] as Map?;
      if (want == null) {
        expect(got, isNull);
        continue;
      }
      _same(got!.rarest, want['rarest'], '$c');
      _same(got.rarestPlayed, want['rarest_played'], '$c');
      _same(got.effort, want['effort'], '$c');
      _same(got.level, want['level'], '$c');
      _same(got.exact, want['exact'], '$c');
      _same(got.hours, want['hours'], '$c');
    }
  });

  test('guide addresses match the Python app', () {
    for (final c in shared['guide'] as List) {
      expect(
          AchExtras.guideUrl(c['appid'] as int, c['game'] as String, c['achievement'] as String,
              AchExtras.normalize(c['options'] as Map<String, dynamic>)),
          c['url']);
    }
  });

  test('the chart matches the Python app', () {
    DateTime day(Object? s) => DateTime.parse('${s}T00:00:00Z');
    String iso(DateTime d) => d.toIso8601String().substring(0, 10);
    for (final c in shared['history'] as List) {
      final h = AchExtras.history((c['days'] as Map).map((k, v) => MapEntry(day(k), v as int)), c['undated'] as int,
          AchExtras.normalize(c['options'] as Map<String, dynamic>), day(c['today']));
      expect([for (final b in h.bars) [iso(b.$1), b.$2]], c['bars']);
      expect(h.best == null ? null : [iso(h.best!.$1), h.best!.$2], c['best']);
      expect([h.total, h.everything, h.activeDays, h.streak, h.longest],
          [c['total'], c['everything'], c['active_days'], c['streak'], c['longest']]);
    }
    for (final b in shared['bar'] as List) {
      expect(AchExtras.barShare(b[0] as int, b[1] as int, b[2] as bool), closeTo((b[3] as num).toDouble(), 1e-5));
    }
    final (days, undated) = AchExtras.countDays([
      {'a': 1700000000, 'b': 1700000001, 'c': 0},
      {'a': 1 << 62},
    ]);
    expect([...days.values, undated], [2, 2]);
  });

  test('only what is missing is asked, and it survives on disk', () async {
    final dir = Directory.systemTemp.createTempSync('extras');
    addTearDown(() {
      CacheStore.closeAll();
      dir.deleteSync(recursive: true);
    });
    final path = '${dir.path}${Platform.pathSeparator}$kExtrasCacheFile';
    final asked = <String>[];
    Future<Map<String, dynamic>> steam(Uri u) async {
      asked.add('$u');
      return u.path.contains('GetPlayerAchievements') ? _own : _rates;
    }

    final games = [
      const ExtrasGame(1, 'One', 1, 2),
      const ExtrasGame(2, 'Two', 0, 2),
      const ExtrasGame(3, 'Three', 2, 2),
      const ExtrasGame(4, 'Four', 0, 0),
    ];
    final r = await AchExtras.scan(games, ExtrasCache(path), _sid, 'K' * 32, null, _opts(), get: steam);
    expect((r.asked, r.failed, r.error, asked.length), (3, 0, '', 4));
    final again = ExtrasCache(path);
    expect(again.own['$_sid/1']!.times, {'a': 1700000000});
    expect(again.timesOf('1'), isEmpty);
    asked.clear();
    await AchExtras.scan(games, again, _sid, 'K' * 32, null, _opts(), get: steam);
    expect(asked, isEmpty);
    CacheStore.expire(path); // "Refresh" in the cache table: ask again, delete nothing
    final old = ExtrasCache(path);
    expect(old.rates.length, 2);
    expect(AchExtras.openJobs(games, old, _sid, _opts(), DateTime.now().millisecondsSinceEpoch / 1000).length, 3);
    expect(kCaches, contains('ach_extras_cache'));
  });

  test('a scan gives up after many failures and pauses when Steam asks for it', () async {
    final games = [for (var i = 1; i < 40; i++) ExtrasGame(i, 'G$i', 1, 1)];
    final r = await AchExtras.scan(games, ExtrasCache(null), _sid, 'K' * 32, null,
        _opts({'ach_scan_parallel': 1, 'ach_chart_source': 'web'}),
        get: (_) async => throw const SourceError('private'));
    expect((r.error, r.failed), ('private', kExtrasGiveUpAfter));
    var calls = 0;
    final ok = await AchExtras.scan([games.first], ExtrasCache(null), _sid, 'K' * 32, null, _opts(),
        get: (_) async => calls++ == 0 ? throw const SourceError('throttled') : _own, throttlePause: Duration.zero);
    expect((ok.asked, ok.failed, calls), (1, 0, 2));
  });

  test("unlock times from Steam's own files", () {
    List<int> sub(String name, List<int> body) => [0, ...utf8.encode(name), 0, ...body, 8];
    List<int> text(String name, String v) => [1, ...utf8.encode(name), 0, ...utf8.encode(v), 0];
    List<int> number(String name, int v) =>
        [2, ...utf8.encode(name), 0, ...(ByteData(4)..setUint32(0, v, Endian.little)).buffer.asUint8List()];
    final dir = Directory.systemTemp.createTempSync('extras');
    addTearDown(() => dir.deleteSync(recursive: true));
    final s = Platform.pathSeparator;
    final stats = Directory('${dir.path}${s}appcache${s}stats')..createSync(recursive: true);
    final bits = [
      ...sub('0', text('name', 'WIN')),
      ...sub('1', text('name', 'LOSE')),
      ...sub('2', text('name', 'OLD')),
    ];
    File('${stats.path}${s}UserGameStatsSchema_9.bin')
        .writeAsBytesSync([...sub('9', sub('stats', sub('1', sub('bits', bits)))), 8]);
    File('${stats.path}${s}UserGameStats_77_9.bin').writeAsBytesSync([
      ...sub('cache', sub('1', [...number('data', 5), ...sub('AchievementTimes', number('0', 1700000000))])),
      8,
    ]);
    expect(AchExtras.readLocalTimes(dir, _sid, 9), {'WIN': 1700000000, 'OLD': 0});
    expect(AchExtras.readLocalTimes(dir, _sid, 10), isNull);
  });

  test('every text has a translation', () {
    for (final t in kExtrasDe.values) {
      expect(enTexts.containsKey(t), isTrue, reason: t);
    }
  });

  group('windows', () {
    late Map<String, Object> options;
    late List<String> opened;
    var hours = <int, double>{};
    late ExtrasHost host;
    setUp(() {
      options = _opts();
      opened = [];
      hours = {};
      final runner = ExtrasRunner(() => '');
      final now = DateTime.now().millisecondsSinceEpoch / 1000;
      host = ExtrasHost(
        runner: runner,
        games: () => const [ExtrasGame(1, 'Near', 1, 2), ExtrasGame(2, 'Far', 0, 2), ExtrasGame(3, 'Unread', 0, 4)],
        steamId: () => _sid,
        hasKey: () => false,
        options: () => options,
        setOption: (k, v) => options = AchExtras.normalize({...options, k: v}),
        read: () {},
        openAchievements: (c) => opened.add(c.name),
        openUrl: opened.add,
        hours: () => hours,
      );
      runner.useCache(ExtrasCache(null)
        ..putRates(1, {'a': 80, 'b': 70}, now)
        ..putRates(2, {'a': 80, 'b': 0.5}, now)
        ..putOwn(_sid, 1, 1, {'a': now.toInt()}, now));
    });
    final palette = AppPalette.of(AppStylePreset.values.first);

    Future<void> pump(WidgetTester t, Widget child) async {
      t.view.physicalSize = const Size(1200, 1600);
      t.view.devicePixelRatio = 1;
      addTearDown(t.view.reset);
      await t.pumpWidget(MaterialApp(home: Scaffold(body: SingleChildScrollView(child: child))));
    }

    testWidgets('the list ranks, filters and opens a guide search', (t) async {
      await pump(t, QuickestDialog(host: host, palette: palette));
      expect(t.getTopLeft(find.text('Near')).dy, lessThan(t.getTopLeft(find.text('Far')).dy));
      expect(find.text('Unread'), findsNothing);
      await t.tap(find.byKey(const ValueKey('fast_guide_1')));
      await t.tap(find.byKey(const ValueKey('fast_open_1')));
      expect(opened.first, contains('/app/1/guides/'));
      expect(opened.last, 'Near');
      await t.tap(find.byKey(const ValueKey('ach_fast_only_started')));
      await t.pump();
      expect(options['ach_fast_only_started'], true);
      expect(find.text('Far'), findsNothing);
    });

    testWidgets('known playthrough times appear as hours left', (t) async {
      hours = {1: 10};
      await pump(t, QuickestDialog(host: host, palette: palette));
      expect(find.text(extrasT('xt_col_hours')), findsWidgets);
      expect(find.textContaining(RegExp(r'^\d+[.,]\d h$')), findsOneWidget);
    });

    testWidgets('the chart shows bars and changes its grouping', (t) async {
      await pump(t, UnlockHistoryCard(host: host, palette: palette));
      expect(find.byKey(const ValueKey('unlock_chart')), findsOneWidget);
      await t.tap(find.byKey(const ValueKey('ach_chart_group')));
      await t.pumpAndSettle();
      await t.tap(find.text(extrasT('xt_group_month')).last);
      await t.pumpAndSettle();
      expect(options['ach_chart_group'], 'month');
      expect(t.takeException(), isNull);
    });

    testWidgets('the settings card changes every kind of option', (t) async {
      await pump(
          t,
          StatefulBuilder(
              builder: (_, set) =>
                  AchExtrasCard(palette: palette, options: options, onChanged: (o) => set(() => options = o))));
      await t.enterText(find.byKey(const ValueKey('set_ach_fast_max_open')), '5');
      await t.pump();
      await t.enterText(find.byKey(const ValueKey('set_ach_guide_words')), 'tips');
      await t.pump();
      await t.tap(find.byKey(const ValueKey('set_ach_chart_log')));
      await t.pump();
      await t.tap(find.byKey(const ValueKey('ach_extras_advanced')));
      await t.pump();
      expect((options['ach_fast_max_open'], options['ach_guide_words'], options['ach_chart_log']), (5, 'tips', true));
      expect(find.byKey(const ValueKey('set_ach_scan_delay_ms')), findsOneWidget);
    });
  });
}
