import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/account_switch.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/run_control.dart';
import 'package:steam_idle_preview/core/scheduler.dart';
import 'package:steam_idle_preview/core/slot_share.dart';
import 'package:steam_idle_preview/core/slot_share_texts.dart';
import 'package:steam_idle_preview/core/unlock_pacing.dart';
import 'package:steam_idle_preview/slot_share_card.dart';
import 'package:steam_idle_preview/theme.dart';

void main() {
  // The same file is checked by tests/test_slot_share.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/slot_share.json').readAsStringSync()) as Map<String, dynamic>;
  Map<String, Object> opts(Object? raw) => SlotShare.normalize((raw as Map).cast<String, dynamic>());

  test('options match the Python app', () {
    expect(kShareDefaults, shared['defaults']);
    for (final c in shared['normalized'] as List) {
      expect(opts(c[0]), c[1], reason: '${c[0]}');
    }
    expect(const AppConfig().shareOptions, kShareDefaults);
    expect(kAccPartKeys.values.expand((k) => k), containsAll(kShareDefaults.keys));
  });

  test('places left for Playtime match the Python app', () {
    for (final c in shared['limits'] as List) {
      expect(SlotShare.playtimeLimit(c[0] as int, c[1] as int, c[2] as int), c[3], reason: '$c');
    }
    expect(SlotShare.playtimeSlots(opts({}), 30), 30);
    expect(SlotShare.playtimeSlots(opts({'slot_share': true, 'slot_share_total': 31}), 30), 31);
    expect(SlotShare.poolSize(opts({'slot_share_total': 5})), kSteamLimit);
  });

  test('the games that make room match the Python app', () {
    for (final c in shared['picks'] as List) {
      final games = [
        for (final g in c['games'] as List)
          ShareRunning(g[0] as int, (g[1] as num).toDouble(), (g[2] as num).toDouble(), endless: g[3] as bool)
      ];
      expect(SlotShare.pickToPause(games, c['count'] as int, opts(c['options']), (c['wanted'] as List).cast<int>().toSet()),
          c['pick'],
          reason: '${c['options']} ${c['count']} ${c['wanted']}');
    }
  });

  test('the swap for a game that is nearly done matches the Python app', () {
    for (final c in shared['swaps'] as List) {
      final games = [
        for (final g in c['games'] as List)
          ShareRunning(g[0] as int, (g[1] as num).toDouble(), (g[2] as num).toDouble(), endless: g[3] as bool)
      ];
      final waiting = [for (final w in c['waiting'] as List) (w[0] as int, (w[1] as num).toDouble())];
      final want = c['swap'] as List?;
      expect(SlotShare.pickSwap(games, waiting, opts(c['options'])), want == null ? null : (want[0], want[1]),
          reason: '${c['name']}');
    }
  });

  test('borrowing and giving back match the Python app', () {
    for (final c in shared['loans'] as List) {
      final loan = ShareLoan();
      for (final s in c['steps'] as List) {
        expect(loan.update((s[0] as num).toDouble(), s[1] as int, s[2] as int, c['limit'] as int, opts(c['options'])), s[3],
            reason: '${c['name']} at ${s[0]}');
      }
    }
  });

  test('paused games continue first, wanted ones stay in the queue', () {
    PreviewGame game(int id) => PreviewGame(
        appid: id, name: 'G$id', playtimeMinutes: 0, targetMinutes: 60, achUnlocked: 0, achTotal: 1, state: GameRunState.queued);
    final games = [game(1), game(2), game(3)];
    List<int> next({Set<int> skip = const {}, Set<int> first = const {}}) =>
        RunControl.nextPlaytimeGames(games, 2, (_) => false, skip: skip, first: first).map((g) => g.appid).toList();
    expect(next(), [1, 2]);
    expect(next(first: {3}), [3, 1]);
    expect(next(first: {3}, skip: {1}), [3, 2]);
  });

  test('v4.1.3: trading cards get a place while Playtime fills all of them', () async {
    final pool = SteamSlotPool(maxSlots: 2);
    pool.tryAcquire(1, 'idle');
    pool.tryAcquire(2, 'idle');
    final waiting = pool.waitForRoom(9, const Duration(seconds: 5));
    expect(pool.asked, 1); // Playtime sees it and pauses one game
    pool.release(2);
    await waiting;
    expect((pool.asked, pool.tryAcquire(9, 'cards')), (0, true));
    await pool.waitForRoom(10, const Duration(seconds: 5), cancelled: () => true);
    await pool.waitForRoom(10, const Duration(milliseconds: 250));
    await pool.waitForRoom(1, const Duration(seconds: 5)); // runs already: nothing to wait for
    expect((pool.asked, pool.activeCount), (0, 2));
  });

  test('every text exists in English', () {
    for (final text in kShareDe.values) {
      expect(enTexts[text], isNotNull, reason: text);
    }
  });

  testWidgets('the card shows the options only when it is on and keeps them valid', (tester) async {
    var options = SlotShare.normalize({});
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (context, setState) => SlotShareCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              onChanged: (o) => setState(() => options = o),
              note: (o) => shareNote(o,
                  achSlots: 2, pauseWhenPlaying: false, pace: UnlockPacing.normalize({'ach_pace_mode': 'global'})),
            ),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('slot_share_total')), findsNothing);
    await tester.tap(find.byKey(const ValueKey('slot_share')));
    await tester.pumpAndSettle();
    expect(options['slot_share'], isTrue);
    final note = tester.widget<Text>(find.byKey(const ValueKey('slot_share_note'))).data!;
    expect(note.split('\n'), hasLength(3)); // places, full pool, slow pace
    expect(note, isNot(contains('{')));
    await tester.ensureVisible(find.byKey(const ValueKey('slot_share_advanced')));
    await tester.tap(find.byKey(const ValueKey('slot_share_advanced')));
    await tester.pumpAndSettle();
    await tester.ensureVisible(find.byKey(const ValueKey('slot_share_keep_minutes')));
    await tester.enterText(find.byKey(const ValueKey('slot_share_keep_minutes')), '2,5');
    await tester.enterText(find.byKey(const ValueKey('slot_share_batch')), '99999');
    await tester.pumpAndSettle();
    expect((options['slot_share_keep_minutes'], options['slot_share_batch']), (2.5, 1000));
    expect(tester.takeException(), isNull);
  });
}
