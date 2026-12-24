import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/collection_rules.dart';
import 'package:steam_idle_preview/core/collections_tidy.dart';
import 'package:steam_idle_preview/core/protondb.dart';

/// The world of the shared fixture: everything, its games, its facts.
(Map, List<TidyGame>, CollFacts) fixtureWorld() {
    final data = jsonDecode(File('../tests/fixtures/shared/collection_rules.json').readAsStringSync()) as Map;
    final games = [
      for (final g in (data['games'] as List).cast<Map>())
        TidyGame(g['appid'] as int,
            name: '${g['name']}',
            playtimeMinutes: ((g['minutes'] ?? 0) as num).toDouble(),
            hasStats: g['stats'] != false,
            achTotal: g['ach_total'] as int?,
            achUnlocked: (g['ach_done'] ?? 0) as int,
            achProtected: (g['ach_protected'] ?? 0) as int,
            isFree: g['kind'] == 'free',
            isApp: g['kind'] == 'app')
    ];
    final tags = {for (final e in (data['tags'] as Map).entries) int.parse('${e.key}'): '${e.value}'};
    final facts = CollFacts(
      store: {for (final e in (data['store'] as Map).entries) int.parse('${e.key}'): CatalogApp.fromJson(e.value as Map)},
      installed: (data['installed'] as List).cast<int>().toSet(),
      mine: {for (final e in (data['mine'] as Map).entries) '${e.key}': (e.value as List).cast<int>().toSet()},
      tagName: (t) => tags[t] ?? '#$t',
      beat: {for (final e in (data['beat'] as Map).entries) int.parse('${e.key}'): (e.value as num?)?.toDouble()},
      proton: {
        for (final e in (data['proton'] as Map).entries)
          int.parse('${e.key}'): ProtonRating('${e.value['tier']}', e.value['n'] as int),
      },
      played: {for (final e in (data['played'] as Map).entries) int.parse('${e.key}'): e.value as int},
      now: (data['now'] as num).toDouble(),
    );
    return (data, games, facts);
}

void main() {
  test('v3.9.6: the shared fixture gives the same collections as the Python app', () {
    final (data, games, facts) = fixtureWorld();
    final cases = (data['cases'] as List).cast<Map>();
    expect(cases.length, greaterThanOrEqualTo(25));
    for (final c in cases) {
      final got = collBuildAuto(games, normalizeAutoRules(c['rules']), facts, prefix: 'S · ');
      expect({for (final x in got) x.name: x.added},
          {for (final e in (c['want'] as Map).entries) 'S · ${e.key}': e.value}, reason: '${c['what']}');
    }
  });

  test('v4.3.3: only facts that decide something are asked for', () {
    final (data, games, facts) = fixtureWorld();
    final cases = (data['open'] as List).cast<Map>();
    expect(cases.length, greaterThanOrEqualTo(5));
    for (final c in cases) {
      expect(collOpenFacts(normalizeAutoRules(c['rules']), games, facts), c['want'], reason: '${c['what']}');
    }
    final got = collBuildAuto(
        games, [collTemplate('mastered', 'M'), collTemplate('abandoned', 'A'), collTemplate('beaten', 'F')], facts);
    expect({for (final x in got) x.name: x.added}, {'M': [1, 7], 'A': [3], 'F': [1]});
  });

  test('v3.9.6: broken rules are switched off, templates survive a save', () {
    expect(normalizeCollRule({'name': 'X', 'conds': [{'f': 'nope', 'op': 'is', 'v': 1}]})!['on'], isFalse);
    expect(normalizeAutoRules([{'name': ' '}, 5, null]), isEmpty);
    expect(normalizeCollCond({'f': 'price', 'op': '<=', 'v': '4,99'})!['v'], 4.99);
    for (final key in kCollTemplates.keys) {
      final r = collTemplate(key, 'T');
      expect(r['on'], isTrue, reason: key);
      expect(normalizeCollRule(jsonDecode(jsonEncode(r))), r);
    }
    expect(collNeedsStore([collTemplate('demos', 'D')]), isTrue);
    expect(collNeedsStore([collTemplate('ach100', 'D')]), isFalse);
    expect(collNeedsAchievements([collTemplate('ach100', 'D')]), isTrue);
  });

  test('v3.9.6: only unknown games are asked; an empty answer is a failure', () async {
    final asked = <Uri>[];
    final known = {1: CatalogApp(kind: 0, dv: kCatDetailsVersion)};
    final got = await collLoadStore([1, 2, 3], known: known, sleep: (_) async {}, get: (u) async {
      asked.add(u);
      return {'response': {'store_items': [
        {'appid': 2, 'success': 1, 'type': 1},
        {'id': 3, 'appid': 0, 'success': 15},
      ]}};
    });
    expect(asked.length, 1);
    expect(asked.single.queryParameters['input_json'], isNot(contains('"appid":1}')));
    expect(got[2]!.kindName, 'demo');
    expect(got[3]!.kindName, 'no_store');
    expect(collMissingStore([TidyGame(1), TidyGame(2), TidyGame(3)], got), isEmpty);

    var calls = 0;
    final none = await collLoadStore([5], sleep: (_) async {}, get: (u) async {
      calls++;
      return {'response': {'store_items': []}};
    });
    expect(calls, 3);
    expect(collMissingStore([TidyGame(5)], none), [5]);
  });

  test('v3.9.6: unchanged collections are not written; equal names are joined', () {
    final a = SteamCollection(CollectionsTidy.ownId('A'), 'A', [1, 2], own: true);
    final b = SteamCollection(CollectionsTidy.ownId('B'), 'B', [3], own: true);
    final oldB = SteamCollection(b.cid, 'B', [4], own: true);
    final p = CollectionsTidy.plan([a, oldB, SteamCollection('uc-user', 'Mine', [1])], [a, b]);
    expect(p.write, [b]);
    expect(p.same, [a]);
    expect(p.delete, isEmpty);
    expect(CollectionsTidy.change(oldB, b), (1, 1));
    expect(collMerge([a], [SteamCollection(a.cid, 'A', [2, 9], own: true)]).single.added, [1, 2, 9]);
  });
}
