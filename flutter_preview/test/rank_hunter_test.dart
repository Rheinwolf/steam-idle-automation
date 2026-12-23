import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/rank_hunter.dart';
import 'package:steam_idle_preview/core/rank_hunter_texts.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/rank_hunter_view.dart';
import 'package:steam_idle_preview/theme.dart';

final Map<String, dynamic> _shared =
    jsonDecode(File('../tests/fixtures/shared/rank_hunter.json').readAsStringSync()) as Map<String, dynamic>;
final Map _l = _shared['ladder'] as Map;
final String _sid = _l['own_id'] as String;
const _key = '0123456789abcdef';

List<RankSample> _pairs(Object? rows) =>
    [for (final r in rows as List) ((r[0] as num).toDouble(), (r[1] as num).toDouble())];
double _d(Object? n) => (n as num).toDouble();
Map<String, Object> _opts(Object? o) => normalizeRank((o as Map).cast<String, dynamic>());

Map<String, Object> _rows() => {
      'ladder': [
        for (final r in _l['rows'] as List)
          {
            'steam_user': {'steam_id': r[0], 'steam_name': r[1]},
            'steam_stats': {
              'games': {'total_playtime_min': (r[2] as int) * 60}
            },
          }
      ]
    };

Ladder _ladder() => parseLadder(
    _l['profile'],
    _rows(),
    'country',
    _d(_l['at']),
    Ladder(
      at: _d(_l['last_at']),
      players: [for (final p in _l['before'] as List) LadderPlayer(p[0] as String, p[1] as String, _d(p[2]))],
    ));

void main() {
  setUp(() => rankLadderReady = true);
  tearDown(() => rankLadderReady = false);

  test('Steam Ladder is off for everyone until its conditions are known', () {
    rankLadderReady = false;
    expect(normalizeRank({'rank_ladder': true})['rank_ladder'], isFalse);
  });

  test('options, goals, titles and clock as in the Python app', () {
    expect(kRankDefaults, _shared['defaults']);
    for (final c in _shared['options'] as List) {
      final got = _opts(c['in']);
      (c['out'] as Map).forEach((k, v) => expect(got[k], v, reason: '$k in $c'));
    }
    for (final c in _shared['goals'] as List) {
      expect([for (final g in parseRankGoals(c['text'] as String)) [g.name, g.hours]], c['goals']);
      expect(rankGoalsOk(c['text'] as String), c['ok']);
    }
    for (final c in _shared['goals_for'] as List) {
      expect([for (final g in rankGoalsFor(_d(c['total']), _opts(c['options']))) g.hours], c['goals']);
    }
    for (final c in _shared['titles'] as List) {
      expect(rankTitleOf(_d(c[0])), c[1]);
    }
    for (final c in _shared['clock'] as List) {
      expect(rankClock(_d(c[0])), c[1]);
    }
  });

  test('pace, samples and target as in the Python app', () {
    for (final c in _shared['measure'] as List) {
      final (gained, span) = rankMeasure(_pairs(c['samples']), _d(c['now']), c['days'] as int);
      expect([gained, span], [c['gained'], c['span']]);
    }
    for (final c in _shared['pace'] as List) {
      final got =
          rankPace(_pairs(c['samples']), _d(c['recent']), c['slots'] as int, _opts(c['options']), _d(c['now']));
      expect(got.perDay, closeTo(_d(c['per_day']), 1e-6));
      expect(got.source, c['source']);
    }
    for (final c in _shared['add_sample'] as List) {
      final got = rankAddSample(_pairs(c['samples']), _d(c['now']), _d(c['total']), c['keep'] as int);
      expect(got, c['result'] == null ? null : _pairs(c['result']));
    }
    for (final c in _shared['needed_target'] as List) {
      expect(rankNeededTarget([for (final h in c['hours'] as List) _d(h)], _d(c['missing'])),
          closeTo(_d(c['target']), 1e-9));
    }
  });

  test('ladder and report as in the Python app', () {
    final ladder = _ladder(), want = _shared['report'] as Map;
    expect([ladder.world, ladder.region, ladder.country, ladder.code, ladder.hours],
        [for (final k in ['world', 'region', 'country', 'code', 'hours']) _l[k]]);
    final r = RankReport.of(_d(want['total']), RankPace(_d(want['per_day']), 'measured', 24), _opts(want['options']),
        limit: _d(want['limit']),
        openHours: [for (final h in want['open_hours'] as List) _d(h)],
        ladder: ladder,
        ownId: _sid);
    final steps = want['steps'] as List;
    expect(r.steps.length, steps.length);
    for (var i = 0; i < steps.length; i++) {
      final s = r.steps[i], w = steps[i] as Map;
      expect([s.goal.hours, s.goal.name, s.goal.place, s.goal.speed, s.beyond],
          [w['hours'], w['name'], w['place'], w['speed'], w['beyond']]);
      expect(s.days, w['days'] == null ? isNull : closeTo(_d(w['days']), 1e-6));
    }
    expect([r.reached, r.next!.goal.hours], [want['reached'], want['next']]);
    expect(r.secondsTo(r.next!.goal, r.total), closeTo(_d(want['seconds']), 1e-3));
    expect(r.target, closeTo(_d(want['target']), 1e-9));
  });

  group('file', () {
    late Directory dir;
    late RankKeeper keeper;
    setUp(() {
      dir = Directory.systemTemp.createTempSync('sia_rank');
      keeper = RankKeeper(() => '${dir.path}/$kRankFile');
    });
    tearDown(() => dir.deleteSync(recursive: true));

    test('samples and ladder share one file with the Python app', () async {
      expect(await keeper.note(_sid, 100, 0, 1000000), isTrue);
      expect(await keeper.note(_sid, 101, 0, 1000100), isFalse);
      expect(await keeper.note(_sid, 130, 0, 1003600), isTrue);
      expect(await keeper.note('', 130, 0), isFalse);
      final raw = jsonDecode(File('${dir.path}/$kRankFile').readAsStringSync()) as Map;
      expect(raw, {
        _sid: {
          'samples': {'1000000': 100, '1003600': 130}
        }
      });
      await keeper.saveLadder(_sid, _ladder());
      final (samples, ladder) = await keeper.load(_sid);
      expect(samples, [(1000000.0, 100.0), (1003600.0, 130.0)]);
      expect(ladder!.toJson(), _ladder().toJson());
    });

    test('asking the ladder: addresses, errors, pauses', () async {
      final asked = <String>[];
      await keeper.fetch(_sid, 'country', _key, get: (path, key) async {
        asked.add('$path $key');
        return path.startsWith('/profile') ? _l['profile'] : _rows();
      });
      expect(asked, ['/profile/$_sid/ $_key', '/ladder/playtime/de/ $_key']);
      expect(keeper.error, '');
      final on = normalizeRank({'rank_ladder': true}), last = (await keeper.load(_sid)).$2!;
      expect(last.country, 8685);
      expect(keeper.isDue(last, _sid, on, _key), isFalse);
      expect(keeper.isDue(null, _sid, on, _key), isTrue);
      expect(keeper.isDue(null, _sid, on, ''), isFalse);
      expect(keeper.isDue(null, _sid, kRankDefaults, _key), isFalse);
      await keeper.fetch(_sid, 'world', _key, get: (_, _) async => throw const LadderError('throttled'));
      expect(keeper.error, 'throttled');
      expect(keeper.busy, isFalse);
      expect(keeper.isDue(null, _sid, on, _key), isFalse);
      await keeper.fetch(_sid, 'world', 'a\nb', get: (_, _) async => null);
      expect(keeper.error, 'key');
    });
  });

  test('the key is a secret, the file moves along, every text is translated', () {
    expect(SecretBox.keys, contains('ladder_key'));
    expect(ConfigStore.dataFiles, contains(kRankFile));
    for (final key in kRankDefaults.keys) {
      expect(kRankDe, contains(key));
    }
  });

  group('card', () {
    final palette = AppPalette.of(AppStylePreset.steamNeon);
    setUp(() => L10n.setLanguage('de'));

    Future<void> show(WidgetTester tester, Map<String, Object> o, {int running = 0, Ladder? ladder, double width = 900}) async {
      tester.view
        ..physicalSize = Size(width, 1200)
        ..devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      final host = RankHost(
        report: () async => RankReport.of(10656, const RankPace(600, 'two_weeks', 336), o, ladder: ladder, limit: 30000,
            openHours: const [26, 26]),
        running: () => running,
        options: () => o,
        hasKey: () => o['rank_ladder'] == true,
        keeper: RankKeeper(() => ''),
        ask: () async {},
        openSettings: () {},
      );
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(body: SingleChildScrollView(child: RankHunterCard(host: host, palette: palette)))));
      await tester.pump();
      await tester.pump();
    }

    testWidgets('countdown, title and hint without a ladder', (tester) async {
      await show(tester, normalizeRank({}));
      expect(find.text('Bis 20.000 h'), findsOneWidget);
      expect(find.text('10.656 h'), findsOneWidget);
      for (final n in ['15', '13', '45', '36']) {
        expect(find.text(n), findsOneWidget);
      }
      expect(find.text(kRankDe['rk_title_3']!), findsOneWidget);
      expect(find.byKey(const ValueKey('rank_world')), findsNothing);
      expect(find.byKey(const ValueKey('rank_limit')), findsOneWidget);
      expect(find.text(kRankDe['rk_ladder_off']!), findsOneWidget);
      await tester.pumpWidget(const SizedBox());
    });

    testWidgets('places, rivals and a narrow window', (tester) async {
      final o = normalizeRank({'rank_ladder': true, 'rank_clock': 'days', 'rank_goal_mode': 'step'});
      await show(tester, o, running: 32, ladder: _ladder(), width: 420);
      expect(tester.takeException(), isNull);
      expect(find.text('Bis 12.000 h'), findsOneWidget);
      expect(find.text('#8.685'), findsOneWidget);
      expect(find.textContaining('#3 Near'), findsOneWidget);
      expect(find.byKey(const ValueKey('rk_hours')), findsNothing);
      await tester.pumpWidget(const SizedBox());
    });

    testWidgets('no word about Steam Ladder while it is not ready', (tester) async {
      rankLadderReady = false;
      final o = normalizeRank({'rank_ladder': true});
      await show(tester, o, ladder: _ladder());
      expect(find.byKey(const ValueKey('rank_world')), findsNothing);
      expect(find.byKey(const ValueKey('rank_ladder_note')), findsNothing);
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(
              body: SingleChildScrollView(
                  child: RankSettingsCard(
                      palette: palette, options: o, ladderKey: TextEditingController(), onChanged: (_) {}, openUrl: (_) {})))));
      expect(find.byKey(const ValueKey('rank_ladder')), findsNothing);
      expect(find.textContaining('Steam Ladder'), findsNothing);
    });

    testWidgets('settings', (tester) async {
      var o = normalizeRank({});
      final key = TextEditingController();
      await tester.pumpWidget(MaterialApp(
          home: Scaffold(
              body: SingleChildScrollView(
                  child: StatefulBuilder(
                      builder: (_, set) => RankSettingsCard(
                          palette: palette, options: o, ladderKey: key, onChanged: (n) => set(() => o = n), openUrl: (_) {}))))));
      expect(find.byKey(const ValueKey('ladder_key')), findsNothing);
      await tester.enterText(find.byKey(const ValueKey('rank_goals')), 'Unsinn');
      expect(o['rank_goals'], kRankDefaults['rank_goals']);
      await tester.enterText(find.byKey(const ValueKey('rank_goals')), '30k');
      expect(o['rank_goals'], '30k');
      await tester.tap(find.byKey(const ValueKey('rank_ladder')));
      await tester.pump();
      expect(o['rank_ladder'], isTrue);
      expect(find.byKey(const ValueKey('ladder_key')), findsOneWidget);
    });
  });
}
