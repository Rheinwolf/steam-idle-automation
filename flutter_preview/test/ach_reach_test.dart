import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/ach_reach_card.dart';
import 'package:steam_idle_preview/core/ach_reach.dart';
import 'package:steam_idle_preview/core/ach_reach_texts.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/theme.dart';

String dots(int v) => '$v'.replaceAllMapped(RegExp(r'\B(?=(\d{3})+$)'), (_) => '.');

void main() {
  setUp(() => L10n.setLanguage('de'));

  test('v4.6.4: the same table as in the Python app', () {
    final cases = (jsonDecode(File('../tests/fixtures/shared/ach_reach.json').readAsStringSync()) as Map)['cases'] as List;
    expect(cases, hasLength(12));
    for (final c in cases.cast<Map<String, dynamic>>()) {
      final settings = c['settings'] as Map<String, dynamic>;
      final o = normalizeReach(settings);
      final apps = {
        for (final MapEntry(:key, :value) in (c['apps'] as Map).entries)
          int.parse(key as String): CatalogApp(
            name: '',
            achievements: value['ach'] as int?,
            kind: value['kind'] as int?,
            price: value['price'] as int,
            free: value['free'] as bool,
            package: value['package'] as int,
            storeAch: value['store_ach'] as bool?,
            comingSoon: value['soon'] as bool,
          ),
      };
      final statuses = {for (final e in (c['statuses'] as Map).entries) int.parse(e.key as String): e.value as String};
      final rows = [for (final r in c['rows'] as List) (r[0] as int, r[1] as int, (r[2] ?? -1) as int)];
      final rest = reachBeyond({for (final r in rows) r.$1},
          [for (final f in c['free'] as List) (f[0] as int, (f[1] ?? -1) as int)], apps, statuses,
          gone: o['ach_table_gone'] == true,
          onlyGames: o['ach_table_only_games'] == true,
          complete: c['complete'] as bool);
      final t = reachTable(o, reachOwn(rows, statuses), rest, c['catalog'] as String, dots,
          steam: settings['ach_count_steam'] != false, wholeSteamChecked: settings['profile_scan_scope'] != 'library');
      expect([t.head, ...t.rows], c['table'], reason: c['name'] as String);
      expect(t.notes, c['notes'], reason: c['name'] as String);
    }
  });

  test('v4.6.4: options are repaired, texts are there in every language', () {
    expect(normalizeReach({'ach_table_on': 'no', 'ach_table_gone': true}), {...kReachDefaults, 'ach_table_gone': true});
    L10n.setLanguage('en');
    for (final key in kReachDe.keys.where((k) => k != 'ar_col_all')) {
      expect(reachT(key), isNot(kReachDe[key]), reason: key);
    }
  });

  testWidgets('v4.6.4: a sentence instead of numbers does not widen a column', (tester) async {
    final t = reachTable(kReachDefaults, ReachSum(1, 10, 10, 0, 5, 5), Beyond(), 'off', dots);
    await tester.pumpWidget(MaterialApp(
        home: Scaffold(body: SizedBox(width: 420, child: ReachCard(t, AppPalette.of(AppStylePreset.values.first))))));
    expect(tester.takeException(), isNull);
    expect(find.text('Mit allen Free Packages'), findsOneWidget);
    expect(find.textContaining('Alle Spiele auf Steam: Braucht den Steam-Katalog'), findsOneWidget);
  });
}
