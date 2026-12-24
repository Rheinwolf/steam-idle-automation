import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/desktop_note.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/limit_watch.dart';
import 'package:steam_idle_preview/core/limit_watch_texts.dart';
import 'package:steam_idle_preview/core/play_detect.dart';
import 'package:steam_idle_preview/core/scheduler.dart';
import 'package:steam_idle_preview/limit_watch_card.dart';
import 'package:steam_idle_preview/theme.dart';

void main() {
  // The same file is checked by tests/test_limit_watch.py.
  final shared =
      jsonDecode(File('../tests/fixtures/shared/limit_watch.json').readAsStringSync()) as Map<String, dynamic>;
  Map<String, Object> opts(Object? raw) => normalizeLimitWatch((raw as Map).cast<String, dynamic>());

  test('options match the Python app', () {
    expect(kLimitDefaults, shared['defaults']);
    for (final c in shared['normalized'] as List) {
      expect(opts(c[0]), c[1], reason: '${c[0]}');
    }
    expect(const AppConfig().limitOptions, kLimitDefaults);
  });

  test('making room is the default for old files too, once (v4.6.0)', () {
    for (final c in shared['files'] as List) {
      expect(limitWatchFrom((c[0] as Map).cast<String, dynamic>())['limit_watch_action'], c[1], reason: '${c[0]}');
    }
  });

  test('a game that runs already has its place in a full pool', () {
    final pool = SteamSlotPool(maxSlots: 2)
      ..tryAcquire(1, 'idle')
      ..tryAcquire(2, 'idle')
      ..hold(3, 'achievements')
      ..hold(1, 'achievements');
    expect((pool.activeCount, pool.ownerOf(3), pool.ownerOf(1), pool.freeSlots), (3, 'achievements', 'idle', 0));
    pool.release(3);
    expect((pool.activeCount, pool.isRunning(3)), (2, false));
  });

  test('looks match the Python app', () {
    for (final c in shared['looks'] as List) {
      final watch = LimitWatch();
      for (final s in c['steps'] as List) {
        final (tell, places) = watch.look(
            (s['now'] as num).toDouble(), (s['playing'] as List).cast<int>().toSet(), s['ours'] as int, opts(c['options']),
            pausing: s['pausing'] == true, atOnce: s['at_once'] == true);
        expect([tell, places], [s['tell'], s['places']], reason: '${c['name']} at ${s['now']}');
      }
    }
  });

  test('the desk tells once, makes room and gives it back', () async {
    var options = opts({'limit_watch_action': 'room'});
    var running = <int>{};
    final ours = {for (var i = 1; i <= 32; i++) i};
    final told = <(Set<int>, int)>[];
    final pool = SteamSlotPool();
    final desk = LimitDesk(
      options: () => options,
      pausing: () => false,
      tell: (games, count) => told.add((games, count)),
      places: (n) => pool.maxSlots = n,
      detector: PlayDetector(reader: () async => running),
    );
    Future<void> tick(double now, {bool active = true}) => desk.tick(now, () => ours, active, const {});

    await tick(0);
    running = {1, 570}; // 1 is ours
    await tick(2); // too early for the next look
    expect(told, isEmpty);
    await tick(5);
    await tick(10);
    expect(told, hasLength(1));
    expect((told.single.$1.single, told.single.$2, pool.maxSlots), (570, 32, 31));
    running = {};
    await tick(15);
    expect(pool.maxSlots, 31);
    await tick(20);
    expect(pool.maxSlots, 32);
    running = {570};
    await tick(25);
    expect(pool.maxSlots, 31);
    await tick(26, active: false); // everything stopped
    expect(pool.maxSlots, 32);
    options = opts({'limit_watch': false});
    await tick(30);
    desk.beforePause(31, {570}, 32);
    expect(told, hasLength(2));
  });

  test('every text exists in English and is filled', () {
    for (final text in kLimitDe.values) {
      expect(enTexts[text], isNotNull, reason: text);
    }
    for (final pausing in [false, true]) {
      final text = limitMessage('Half-Life', 32, kLimitDefaults, pausing: pausing);
      expect(text, allOf(contains('Half-Life'), contains('32'), isNot(contains('{'))));
    }
  });

  test('Windows cuts long texts, never through an emoji', () {
    expect(DesktopNote.units('abc', 5), 'abc'.codeUnits);
    expect(String.fromCharCodes(DesktopNote.units('abcdefgh', 5)), 'abcd…');
    expect(String.fromCharCodes(DesktopNote.units('abc🎮defgh', 5)), 'abc…');
    if (!Platform.isWindows) expect(DesktopNote.show('a', 'b'), isFalse);
  });

  testWidgets('the box keeps its options valid', (tester) async {
    var options = normalizeLimitWatch({});
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (context, setState) => LimitWatchBox(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              pauseWhenPlaying: true,
              onChanged: (o) => setState(() => options = o),
            ),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('limit_watch_note')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('limit_watch_advanced')));
    await tester.pumpAndSettle();
    await tester.ensureVisible(find.byKey(const ValueKey('limit_watch_total')));
    await tester.enterText(find.byKey(const ValueKey('limit_watch_total')), '99');
    await tester.enterText(find.byKey(const ValueKey('limit_watch_seconds')), '7,5');
    await tester.pumpAndSettle();
    expect((options['limit_watch_total'], options['limit_watch_seconds']), (32, 7.5));
    await tester.ensureVisible(find.byKey(const ValueKey('limit_watch')));
    await tester.tap(find.byKey(const ValueKey('limit_watch')));
    await tester.pumpAndSettle();
    expect(find.byKey(const ValueKey('limit_watch_total')), findsNothing);
    expect(tester.takeException(), isNull);
  });
}
