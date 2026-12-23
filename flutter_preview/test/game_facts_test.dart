import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/catalog.dart';
import 'package:steam_idle_preview/core/game_facts.dart';
import 'package:steam_idle_preview/core/protondb.dart';
import 'package:steam_idle_preview/core/store_search.dart';
import 'package:steam_idle_preview/core/vdf_reader.dart';

/// v4.3.3: same behaviour as tests/test_game_facts.py in the Python app. Nobody is asked for real.
void main() {
  const now = 1800000000.0;
  late Directory dir;
  late List<int> asked;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('facts');
    asked = [];
  });
  tearDown(() {
    CacheStore.closeAll(); // Windows does not delete an open database
    dir.deleteSync(recursive: true);
  });

  /// ProtonDB: AppID -> tier; an unknown one is a 404, '' is a failure.
  ProtonGet web(Map<int, String> tiers, {bool known = true}) => (url) async {
        final id = int.parse(url.pathSegments.last.split('.').first);
        asked.add(id);
        final tier = tiers[id] ?? (known && id == ProtonDb.knownAppid ? 'platinum' : null);
        if (tier == null) return (404, '');
        if (tier.isEmpty) throw const SocketException('offline');
        return (200, jsonEncode({'tier': tier, 'total': 7}));
      };

  Future<(Map<int, ProtonRating>, String)> ask(Iterable<int> ids, ProtonGet get,
          {double at = now, bool Function()? stop, void Function(int, int)? moved}) =>
      ProtonDb.refresh(ids, dir.path, kProtonDefaults,
          get: get, at: at, sleep: (_) async {}, shouldStop: stop, onProgress: moved);

  test('answers are kept, nobody is asked twice', () async {
    final get = web({1: 'gold', 2: 'borked'});
    final (got, error) = await ask([1, 2, 3], get);
    expect({for (final e in got.entries) e.key: e.value.tier}, {1: 'gold', 2: 'borked', 3: 'none'});
    expect((got[1]!.reports, error), (7, ''));
    await ask([1, 2, 3], get);
    expect(asked, [1, 2, 3]);
    await ask([1, 9], get, at: now + 31 * 86400);
    expect(asked.sublist(3), [9, 1]); // the unknown one first, then the old one
  });

  test('three failures end it and nothing is lost', () async {
    final (got, error) = await ask([1, 2, 3], web({1: 'gold', 2: ''}));
    expect(got.keys, [1]);
    expect(error, 'SocketException');
    expect(asked, [1, 2, 2, 2]);
    expect(ProtonDb.loadCache(dir.path).keys, [1]);
  });

  test('a moved address is not thousands of games without reports', () async {
    final (got, error) = await ask([for (var i = 1000; i < 1100; i++) i], web({}, known: false));
    expect((got.length, error), (0, 'address changed'));
    asked.clear();
    final (some, ok) = await ask([for (var i = 1000; i < 1040; i++) i], web({}));
    expect((some.length, ok, asked.where((a) => a == ProtonDb.knownAppid).length), (40, '', 1));
  });

  test('stop, odd answers, options', () async {
    final steps = <(int, int)>[];
    final (got, _) = await ask([for (var i = 1; i < 10; i++) i], web({}),
        stop: () => steps.length >= 2, moved: (d, n) => steps.add((d, n)));
    expect(got.length, 2);
    expect(steps, [(1, 9), (2, 9)]);
    expect(ProtonDb.parse({'tier': 'Gold', 'total': null}, 1).tier, 'gold');
    expect(ProtonDb.parse({'tier': 'diamond'}, 1).tier, 'pending');
    for (final bad in [[], {}, 'x']) {
      expect(() => ProtonDb.parse(bad, 1), throwsA(isA<ProtonError>()));
    }
    expect(ProtonDb.normalize({'proton_cache_days': '0', 'proton_pause_ms': 'x'}),
        {'proton_cache_days': 1, 'proton_pause_ms': 300});
  });

  SteamCatalog store() {
    CatalogApp app(String name, int deck, int votes) => CatalogApp(
        name: name, kind: 0, deck: deck, rvPct: 90, rvCount: votes, detailsAt: 1, dv: kCatDetailsVersion);
    return SteamCatalog(null)
      ..apps.addAll({1: app('Short', 3, 10), 2: app('Long', 3, 20), 3: app('New', 3, 30), 4: app('Other', 1, 40)});
  }

  const facts = GameFacts({1: 5.0, 2: 80.0, 4: null},
      {1: ProtonRating('gold', 9), 2: ProtonRating('platinum', 2), 4: ProtonRating('none')});
  Future<SsResult> find(SsQuery q) => ssSearch(store(), q, facts: facts);
  Future<List<int>> ids(SsQuery q) async => [for (final h in (await find(q)).hits) h.appid]..sort();

  test('words and form of the store search', () async {
    expect(await ids(SsQuery(text: 'beat<=10')), [1]);
    expect(await ids(SsQuery(text: 'proton:gold')), [1, 2]);
    expect(await ids(SsQuery(text: 'proton:none')), [4]);
    expect(await ids(SsQuery(beatMin: 10)), [2]);
    expect(await ids(SsQuery(proton: 'platinum')), [2]);
    final back = SsQuery.fromJson(SsQuery(beatMin: 1.5, beatMax: 9, proton: 'gold').toJson());
    expect((back.beatMin, back.beatMax, back.proton), (1.5, 9.0, 'gold'));
  });

  test('what could still fit is counted and asked for', () async {
    final res = await find(SsQuery(text: 'deck:verified beat<=10'));
    expect([for (final h in res.hits) h.appid], [1]);
    expect(res.openFacts, {kFactBeat: [3]});
    expect(ssToLoad(res, facts, 10, true).$1, [3]);
    expect(ssToLoad(res, facts, 10, false).$1, isEmpty); // no key for IGDB
  });

  test('CSV and the one-time new columns', () async {
    final csv = ssCsv((await find(SsQuery())).hits, tags: SsTagNames(null), tagCount: 1);
    expect(csv, contains('playthrough_hours'));
    expect(csv, contains('platinum'));
    final old = SsOptions.fromConfig({'store_search_columns': kSsOldDefaultColumns});
    expect(old.columns, containsAll(['deck', 'beat', 'proton']));
    final own = SsOptions.fromConfig({'store_search_columns': ['name', 'price']});
    expect(own.columns, isNot(contains('beat')));
    final off = SsOptions.fromConfig({...old.toConfig(), 'store_search_columns': kSsOldDefaultColumns});
    expect(off.columns, isNot(contains('beat'))); // switched off on purpose afterwards
  });

  test('last played from localconfig.vdf', () async {
    final file = File('${dir.path}/localconfig.vdf')..writeAsStringSync('''
"UserLocalConfigStore"
{
	"Software"
	{
		"Valve"
		{
			"Steam"
			{
				"apps"
				{
					"10"
					{
						"LastPlayed"		"1700000000"
						"Playtime"		"5"
					}
					"20"
					{
						"Playtime"		"5"
					}
				}
			}
		}
	}
}
''');
    expect(await SteamVdfReader.readLastPlayed(file), {10: 1700000000});
    expect(await SteamVdfReader.readLastPlayed(File('${dir.path}/none.vdf')), isEmpty);
  });
}
