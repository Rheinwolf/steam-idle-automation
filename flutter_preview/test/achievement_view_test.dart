import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/achievement_view.dart';

String item(String name, {bool achieved = false, bool prot = false, String? display}) =>
    '[480] ACH_ITEM ${jsonEncode({
          'name': name,
          'display': display ?? name,
          'desc': 'd',
          'hidden': false,
          'achieved': achieved,
          'unlocktime': achieved ? 1700000000 : 0,
          'protected': prot,
        })}';

void main() {
  test('worker lines are parsed like in Python', () {
    final res = AchievementView.parseWorkerOutput([
      'STATUS running appid=480',
      item('ACH_WIN', achieved: true, display: 'Sieg 🏆'),
      item('ACH_SERVER', prot: true),
      'ACH_ITEM {broken',
      'ACH_LIST_DONE 2',
      'ACH_SET unlocked ACH_A',
      'ACH_SET protected ACH_SERVER',
      'ACH_SET_DONE 1/2',
    ]);
    expect(res.listed, isTrue);
    expect(res.rows.map((r) => r.name), ['ACH_WIN', 'ACH_SERVER']);
    expect(res.rows.first.display, 'Sieg 🏆');
    expect(res.rows.first.achieved, isTrue);
    expect(res.rows.last.protectedAch, isTrue);
    expect(res.changes, [('ACH_A', 'unlocked'), ('ACH_SERVER', 'protected')]);
    expect(res.changedCount, 1);
    expect(res.error, '');
    expect(AchievementView.parseWorkerOutput(['ERROR SteamAPI_InitFlat failed (code=1)']).error,
        'SteamAPI_InitFlat failed (code=1)');
  });

  test('global percentages, plan, summary, filter, args', () {
    final pct = AchievementView.parseGlobalPercentages({
      'achievementpercentages': {
        'achievements': [
          {'name': 'A', 'percent': '12.5'},
          {'name': 'B', 'percent': 3},
          {'name': 'C', 'percent': 'x'},
        ],
      },
    });
    expect(pct, {'A': 12.5, 'B': 3.0});
    final rows = [
      AchievementRow(name: 'A', display: 'Alpha', achieved: true),
      AchievementRow(name: 'B', display: 'Beta'),
      AchievementRow(name: 'P', display: 'Prot', protectedAch: true),
    ];
    AchievementView.applyPercentages(rows, pct);
    expect(rows[0].percent, 12.5);
    expect(rows[2].percent, isNull);
    expect(AchievementView.planChanges(rows, {'A', 'B', 'P'}, unlock: true), ['B']);
    expect(AchievementView.planChanges(rows, {'A', 'B', 'P'}, unlock: false), ['A']);
    expect(AchievementView.summary(rows), (1, 3, 1));
    expect(AchievementView.matches(rows[0], 'alp', 'all'), isTrue);
    expect(AchievementView.matches(rows[0], '', 'locked'), isFalse);
    expect(AchievementView.formatUnlockTime(0), '');
    expect(AchievementView.formatUnlockTime(1700000000), matches(RegExp(r'^\d{4}-\d\d-\d\d \d\d:\d\d$')));
    final args = AchievementView.manageArgs(
        appid: 480, dllPath: 'x.dll', listAll: true, unlock: ['A', 'B'], lock: ['C'], steamPath: ' C:/Steam ');
    expect(args, [
      '--appid', '480', '--dll', 'x.dll', '--list-achievements',
      '--unlock', 'A,B', '--lock', 'C', '--steam-path', 'C:/Steam',
    ]);
  });

  test('natural order: most common first, unknown last, ties keep order', () {
    expect(
      AchievementView.naturalOrder(['RARE', 'UNKNOWN', 'COMMON', 'MID', 'UNKNOWN2'],
          {'RARE': 0.4, 'COMMON': 87.5, 'MID': 20.0}),
      ['COMMON', 'MID', 'RARE', 'UNKNOWN', 'UNKNOWN2'],
    );
    expect(AchievementView.naturalOrder(['B', 'A'], {'A': 5.0, 'B': 5.0}), ['B', 'A']);
    expect(AchievementView.naturalOrder(['X', 'Y'], {}), ['X', 'Y']);
  });
}
