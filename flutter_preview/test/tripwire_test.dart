import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/core/problems.dart';
import 'package:steam_idle_preview/core/tripwire.dart';
import 'package:steam_idle_preview/core/tripwire_texts.dart';
import 'package:steam_idle_preview/theme.dart';
import 'package:steam_idle_preview/tripwire_card.dart';

Map<int, num> _numbers(Object? raw) => {
      if (raw is Map)
        for (final e in raw.entries) int.parse('${e.key}'): e.value as num,
    };

/// Plays one scenario exactly like tests/tripwire_scenarios.py.
(List<Object>, TripWatch) _play(Map<String, dynamic> c) {
  final opts = normalizeTripwire((c['options'] as Map? ?? const {}).cast<String, dynamic>());
  final watch = TripWatch();
  var now = 1000000.0, minute = 0;
  watch.load(c['state'], now);
  final steam = _numbers(c['steam']), shown = _numbers(c['shown']);
  final out = <Object>[];
  void ask(List<int> games) {
    for (final f in watch.answer(games, steam, shown, opts, now, tooLow: c['too_low'] as bool? ?? true)) {
      out.add([minute, f.kind, f.appids, f.minutes, [for (final h in f.hours) [h.$1, h.$2]]]);
    }
  }

  for (final step in (c['steps'] as List).cast<Map<String, dynamic>>()) {
    final games = (step['games'] as List? ?? const []).cast<int>();
    steam.addAll(_numbers(step['steam']));
    shown.addAll(_numbers(step['shown']));
    switch (step['do']) {
      case 'run':
        for (var i = 1; i <= (step['minutes'] as int); i++) {
          minute++;
          now += 60;
          watch.tick(games, 60);
          if (i % (step['every'] as int? ?? 10) == 0) ask(games);
        }
      case 'answer':
        ask(games);
      case 'lost':
        watch.noAnswer();
      default:
        final s = step['seconds'] as int;
        minute += s ~/ 60;
        now += s;
        watch.tick(games, s.toDouble());
    }
  }
  return (out, watch);
}

void main() {
  // The same file is checked by tests/test_tripwire.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/tripwire.json').readAsStringSync()) as Map<String, dynamic>;

  test('options match the Python app', () {
    for (final c in shared['options'] as List) {
      expect(normalizeTripwire((c['in'] as Map).cast<String, dynamic>()), c['out'], reason: '${c['in']}');
    }
    expect(const AppConfig().tripwire, kTripDefaults);
  });

  for (final c in (shared['cases'] as List).cast<Map<String, dynamic>>()) {
    test('like Python: ${c['name']}', () {
      final (found, watch) = _play(c);
      expect(found, c['expect']);
      expect(watch.learned, c['learned']);
    });
  }

  test('every text exists in all tables with the same placeholders', () {
    final re = RegExp(r'\{\w+\}');
    Set<String?> names(String s) => {for (final m in re.allMatches(s)) m[0]};
    for (final text in kTripDe.values) {
      L10n.tables.forEach((lang, table) {
        expect(table[text], isNotNull, reason: '$lang: $text');
        expect(names(table[text]!), names(text), reason: '$lang: $text');
      });
    }
  });

  group('desk', () {
    late Directory tmp;
    late DateTime now;
    late List<String> log, pc, phone;
    late List<List<int>> again;
    late Map<int, num> steam;
    late List<int> run;
    Object? problem;

    setUp(() {
      tmp = Directory.systemTemp.createTempSync('tripwire');
      now = DateTime.fromMillisecondsSinceEpoch(1800000000000);
      steam = {10: 600, 20: 600};
      run = [10, 20];
      problem = null;
      log = [];
      pc = [];
      phone = [];
      again = [];
    });
    tearDown(() => tmp.deleteSync(recursive: true));

    TripwireDesk make([Map<String, dynamic> options = const {}]) => TripwireDesk(
          folder: () => tmp.path,
          ask: () async => problem != null ? throw problem! : ('1', Map.of(steam)),
          running: () => run,
          shown: () => {10: ('Ten', 10.0), 20: ('Twenty', 10.0)},
          restart: (ids) async {
            again.add(ids);
            return ids.length;
          },
          refreshMinutes: () => 3,
          log: log.add,
          desktop: (_, x) => pc.add(x),
          phone: (_, x) => phone.add(x),
          blocked: () => false,
          clock: () => now,
        )..setOptions(normalizeTripwire({'tripwire_minutes': 30, 'tripwire_confirm': 2, ...options}));

    Future<void> minutes(TripwireDesk d, int count) async {
      for (var i = 0; i < count; i++) {
        now = now.add(const Duration(minutes: 1));
        await d.tick();
      }
    }

    test('one alarm for log, PC and phone, not again after a restart of the app', () async {
      Problems.take();
      var desk = make();
      await minutes(desk, 90);
      expect(Problems.take().map((p) => p.$1), [Problems.check, Problems.check]); // good-morning report
      expect((log.length, pc.length, phone.length), (1, 1, 1));
      expect(desk.status()['state'], 'bad');
      expect(desk.status()['problems'], [10, 20]);
      desk = make();
      await minutes(desk, 90);
      expect(log.length, 1);
    });

    test('a silent game is started again only once, and only when wanted', () async {
      for (final (action, expected) in [
        ('notify', <List<int>>[]),
        ('restart', [
          [20]
        ])
      ]) {
        final file = File('${tmp.path}/${TripwireDesk.stateFile}');
        if (file.existsSync()) file.deleteSync();
        final desk = make({'tripwire_action': action, 'tripwire_repeat_hours': 1});
        for (var i = 0; i < 20; i++) {
          await minutes(desk, 10);
          steam[10] = steam[10]! + 10;
        }
        expect(again, expected);
      }
      expect(log.length, greaterThan(2));
    });

    test('no answer, no key and a sleeping PC are no alarm', () async {
      problem = const TripNoKey();
      var desk = make();
      await minutes(desk, 100);
      expect(log, isEmpty);
      expect(desk.state, 'no_key');
      problem = const SocketException('down');
      desk = make();
      await minutes(desk, 100);
      expect(desk.state, 'error');
      problem = null;
      desk = make();
      await minutes(desk, 25);
      now = now.add(const Duration(hours: 8));
      await minutes(desk, 25);
      expect(log, isEmpty);
      run = [];
      await minutes(desk, 1);
      expect(desk.status()['state'], 'idle');
    });

    testWidgets('the card shows the state and saves checked values', (tester) async {
      final desk = make();
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(
            child: TripwireCard(palette: AppPalette.of(AppStylePreset.values.first), desk: desk, onOptions: desk.setOptions),
          ),
        ),
      ));
      await tester.tap(find.byKey(const ValueKey('tripwire_advanced')));
      await tester.pump();
      await tester.enterText(find.byKey(const ValueKey('tripwire_minutes')), '5');
      await tester.enterText(find.byKey(const ValueKey('tripwire_diff_hours')), '1,5');
      await tester.enterText(find.byKey(const ValueKey('tripwire_ignore')), '30, 10 x');
      await tester.testTextInput.receiveAction(TextInputAction.done);
      await tester.pump();
      expect(desk.options['tripwire_minutes'], 30);
      expect(desk.options['tripwire_diff_hours'], 1.5);
      expect(desk.options['tripwire_ignore'], [10, 30]);
      await tester.ensureVisible(find.byKey(const ValueKey('tripwire')));
      await tester.pump();
      await tester.tap(find.byKey(const ValueKey('tripwire')));
      await tester.pump();
      expect(find.text(tripT('tw_state_off')), findsOneWidget);
    });
  });
}
