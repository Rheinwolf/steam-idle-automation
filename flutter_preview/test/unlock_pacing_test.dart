import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n_en.dart';
import 'package:steam_idle_preview/core/unlock_pacing.dart';
import 'package:steam_idle_preview/core/unlock_pacing_texts.dart';
import 'package:steam_idle_preview/theme.dart';
import 'package:steam_idle_preview/unlock_pacing_card.dart';

const _friend = '76561197960287930';

Future<String> _codeOf(Future<Object?> f) async {
  try {
    await f;
  } on FriendError catch (e) {
    return e.code;
  }
  return 'ok';
}

void main() {
  // The same file is checked by tests/test_unlock_pacing.py.
  final shared = jsonDecode(File('../tests/fixtures/shared/unlock_pacing.json').readAsStringSync()) as Map<String, dynamic>;

  test('plans match the Python app', () {
    for (final c in shared['plans'] as List) {
      final numbers = [for (var i = 0; i < 20; i++) ...(c['random'] as List).cast<num>()].iterator;
      final plan = UnlockPacing.buildPlan(
        (c['locked'] as List).cast<String>(),
        (c['names'] as List).cast<String>(),
        (c['rates'] as Map).map((k, v) => MapEntry('$k', (v as num).toDouble())),
        UnlockPacing.normalize(c['options'] as Map<String, dynamic>),
        friendTimes: (c['friend_times'] as Map?)?.map((k, v) => MapEntry('$k', v as int)),
        rng: () {
          numbers.moveNext();
          return numbers.current.toDouble();
        },
      );
      final want = c['plan'] as List;
      expect([for (final s in plan) s.$1], [for (final s in want) s[0]], reason: '${c['name']}');
      for (var i = 0; i < plan.length; i++) {
        expect(plan[i].$2, closeTo((want[i][1] as num).toDouble(), 1e-4), reason: '${c['name']}');
      }
    }
  });

  test('options, profile names and estimates match the Python app', () {
    for (final f in shared['friends'] as List) {
      final got = UnlockPacing.parseFriend(f[0] as String);
      expect(got == null ? null : [got.$1, got.$2], f[1], reason: '${f[0]}');
    }
    for (final e in shared['encoded'] as List) {
      expect(UnlockPacing.encode(e[0] as Map<String, dynamic>), e[1]);
      expect(UnlockPacing.encode(UnlockPacing.decode(e[1] as String)), e[1]);
    }
    for (final n in shared['normalized'] as List) {
      expect(UnlockPacing.normalize(n[0] as Map<String, dynamic>), n[1]);
    }
    for (final e in shared['estimates'] as List) {
      final o = UnlockPacing.normalize(e['options'] as Map<String, dynamic>);
      expect(UnlockPacing.estimateSeconds(e['open'] as int, e['total'] as int, o, e['max_count'] as int),
          closeTo((e['seconds'] as num).toDouble(), 1e-4));
    }
  });

  test('defaults keep the old behaviour', () {
    expect(AppConfig().paceOptions, kPaceDefaults);
    expect(UnlockPacing.isActive(kPaceDefaults), isFalse);
    expect(UnlockPacing.mayLeaveLocked(UnlockPacing.normalize({'ach_pace_mode': 'friend'})), isFalse);
    expect(UnlockPacing.mayLeaveLocked(UnlockPacing.normalize({'ach_pace_mode': 'friend', 'ach_pace_missing': 'skip'})),
        isTrue);
  });

  test('friend data and errors', () async {
    PaceGet answers(Map<String, Map<String, dynamic>> map) =>
        (path, params) async => map.entries.firstWhere((e) => path.contains(e.key)).value;
    final times = await UnlockPacing.fetchFriendTimes('k', 'someone', 480,
        get: answers({
          'ResolveVanityURL': {
            'response': {'steamid': _friend}
          },
          'GetPlayerAchievements': {
            'playerstats': {
              'achievements': [
                {'apiname': 'A', 'achieved': 1, 'unlocktime': 5},
                {'apiname': 'B', 'achieved': 0},
              ]
            }
          },
        }));
    expect(times, {'A': 5});
    expect(await _codeOf(UnlockPacing.fetchFriendTimes('', _friend, 480)), 'no_key');
    expect(await _codeOf(UnlockPacing.fetchFriendTimes('k', 'a b', 480)), 'invalid');
    expect(await _codeOf(UnlockPacing.fetchFriendTimes('k', 'nobody', 480, get: answers({'Resolve': {}}))), 'not_found');
    expect(await _codeOf(UnlockPacing.fetchFriendTimes('k', _friend, 480, get: answers({'GetPlayer': {}}))), 'no_data');
    expect(
        await _codeOf(UnlockPacing.checkFriend('k', _friend,
            get: answers({
              'GetPlayerSummaries': {
                'response': {
                  'players': [
                    {'personaname': 'Pal'}
                  ]
                }
              },
              'GetOwnedGames': {'response': <String, dynamic>{}},
            }))),
        'private');
  });

  test('every text has an English translation', () {
    for (final e in kPaceDe.entries) {
      expect(enTexts.containsKey(e.value), isTrue, reason: e.key);
    }
  });

  testWidgets('settings card changes and checks the options', (tester) async {
    var options = Map<String, Object>.of(kPaceDefaults);
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (context, setState) => UnlockPacingCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              onChanged: (o) => setState(() => options = o),
              apiKey: () => 'k',
              check: (key, text) async => throw const FriendError('no_data'),
            ),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('ach_pace_hours')), findsNothing);
    await tester.tap(find.byKey(const ValueKey('ach_pace_mode')));
    await tester.pumpAndSettle();
    await tester.tap(find.text(paceT('pace_mode_friend')).last);
    await tester.pumpAndSettle();
    expect(options['ach_pace_mode'], 'friend');
    expect(find.text(paceT('pace_err_invalid')), findsOneWidget);
    await tester.enterText(find.byKey(const ValueKey('ach_pace_friend')), 'pal');
    await tester.enterText(find.byKey(const ValueKey('ach_pace_hours')), '2,5');
    await tester.pumpAndSettle();
    expect((options['ach_pace_friend'], options['ach_pace_hours']), ('pal', 2.5));
    await tester.ensureVisible(find.byKey(const ValueKey('ach_pace_check')));
    await tester.tap(find.byKey(const ValueKey('ach_pace_check')));
    await tester.pumpAndSettle();
    expect(find.text(paceT('pace_err_private')), findsOneWidget);
    expect(tester.takeException(), isNull);
  });
}
