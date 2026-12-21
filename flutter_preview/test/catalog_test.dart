import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cache_store.dart';
import 'package:steam_idle_preview/core/catalog.dart';

/// v3.6.2: same behaviour as tests/test_catalog.py in the Python app.
void main() {
  const key = 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA';
  const sid = '76561198000000000';
  final apps = [
    {'appid': 10, 'name': 'Counter-Strike', 'last_modified': 100},
    {'appid': 20, 'name': 'Team Fortress Classic', 'last_modified': 100},
    {'appid': 620, 'name': 'Portal 2', 'last_modified': 200},
    {'appid': 877360, 'name': '18+', 'last_modified': 300},
  ];

  CatalogGet fake(List<Map<String, Object>> list, Map<int, int> counts, List<Uri> calls,
          {Map<int, Map<String, Object>> items = const {}}) =>
      (uri) async {
        calls.add(uri);
        final q = uri.queryParameters;
        if (uri.path.contains('GetItems')) {
          final ids = [for (final i in (jsonDecode(q['input_json']!)['ids'] as List)) (i as Map)['appid'] as int];
          return {
            'response': {
              'store_items': [
                for (final a in ids) items.containsKey(a) ? {...items[a]!, 'appid': a, 'success': 1} : {'success': 15}
              ]
            }
          };
        }
        if (uri.path.contains('GetAppList')) {
          final last = int.parse(q['last_appid'] ?? '0');
          final since = int.parse(q['if_modified_since'] ?? '0');
          final rows = list
              .where((a) => (a['appid'] as int) > last && (a['last_modified'] as int) >= since)
              .take(2)
              .toList();
          final more = rows.isNotEmpty &&
              list.any((a) => (a['appid'] as int) > (rows.last['appid'] as int) && (a['last_modified'] as int) >= since);
          return {
            'response': {'apps': rows, 'have_more_results': more, 'last_appid': rows.isEmpty ? last : rows.last['appid']}
          };
        }
        final ids = [for (final e in q.entries) if (e.key.startsWith('appids[')) int.parse(e.value)];
        return {
          'response': {
            'games': [for (final a in ids) if ((counts[a] ?? 0) > 0) {'appid': a, 'total_achievements': counts[a]}]
          }
        };
      };

  test('full run, saved sorted, then only changes', () async {
    final dir = Directory.systemTemp.createTempSync('cat');
    final path = '${dir.path}/$kCatalogFile';
    final cat = SteamCatalog.load(path);
    final calls = <Uri>[];
    final prog = await catalogUpdate(cat, key, sid,
        get: fake(apps, {620: 51, 877360: 5000}, calls), sleep: (_) async {}, now: 10000);
    expect(prog.error, '');
    expect(cat.achievementTotals(), {620: 51, 877360: 5000});
    expect(cat.knownCounts()[10], 0);
    final again = SteamCatalog.load(path);
    expect(again.complete, isTrue);
    expect((CacheStore.load(path)!['apps'] as Map).keys.toList(), ['10', '20', '620', '877360']);
    final apps2 = [...apps, {'appid': 3000000, 'name': 'New Game', 'last_modified': 9000}];
    apps2[2] = {...apps2[2], 'last_modified': 8000};
    final calls2 = <Uri>[];
    final prog2 = await catalogUpdate(again, key, sid,
        get: fake(apps2, {620: 52, 877360: 5000, 3000000: 7}, calls2), sleep: (_) async {}, now: 20000);
    expect(prog2.newOrChanged, 2);
    expect(again.achievementTotals(), {620: 52, 877360: 5000, 3000000: 7});
    expect(calls2.first.queryParameters.containsKey('if_modified_since'), isTrue);
    final countCalls = calls2.where((u) => u.path.contains('GetTopAchievements')).toList();
    expect(countCalls.length, 1);
    expect(countCalls.first.queryParameters.values.contains('877360'), isFalse);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  test('no key: nothing is asked', () async {
    final prog = await catalogUpdate(SteamCatalog(null), '', sid, get: (_) async => fail('no request'));
    expect(prog.error, kCatErrNoKey);
  });

  test('free cache only gets missing counts', () {
    final free = {620: 99};
    expect(catalogMergeIntoFreeCache({620: 51, 10: 0}, free), 1);
    expect(free, {620: 99, 10: 0});
  });

  test('caches move into their own folder, never overwritten', () {
    final dir = Directory.systemTemp.createTempSync('cachedir');
    final sep = Platform.pathSeparator;
    File('${dir.path}${sep}config.json').writeAsStringSync('{}');
    File('${dir.path}${sep}free_cache.json').writeAsStringSync('{"a":1}');
    File('${dir.path}${sep}free_cache.json.bak').writeAsStringSync('{"a":0}');
    Directory('${dir.path}${sep}cover_cache').createSync();
    CacheDir.custom = '';
    final target = CacheDir.of(dir.path);
    expect(target, '${dir.path}${sep}cache');
    final moved = CacheDir.moveFiles(target, [dir.path]);
    expect(moved.toSet(), {'free_cache.json', 'cover_cache'});
    expect(File('$target${sep}free_cache.json.bak').existsSync(), isTrue);
    expect(File('${dir.path}${sep}config.json').existsSync(), isTrue);
    File('${dir.path}${sep}free_cache.json').writeAsStringSync('{"old":1}');
    expect(CacheDir.moveFiles(target, [dir.path]), isEmpty);
    expect(File('$target${sep}free_cache.json').readAsStringSync(), '{"a":1}');
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  test('system folders and relative paths are refused as cache folder', () {
    final tmp = Directory.systemTemp.createTempSync('cachedir');
    final sep = Platform.pathSeparator;
    final bad = Platform.isWindows ? r'C:\Windows\Temp' : '/etc/caches';
    expect(CacheDir.check(bad), isNull);
    expect(CacheDir.check('relative${sep}cache'), isNull);
    expect(CacheDir.check('${tmp.path}$sep..$sep..${sep}x'), isNull);
    expect(CacheDir.check('${tmp.path}${sep}mine'), '${tmp.path}${sep}mine');
    final old = CacheDir.custom;
    CacheDir.custom = bad;
    expect(CacheDir.of(tmp.path), '${tmp.path}${sep}cache');
    CacheDir.custom = old;
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    tmp.deleteSync(recursive: true);
  });

  test('v3.6.3: store details, demos, fewer counts, free candidates, stats', () async {
    final items = <int, Map<String, Object>>{
      10: {'type': 0, 'best_purchase_option': {'packageid': 7, 'final_price_in_cents': '819', 'discount_pct': 0}},
      20: {'type': 0, 'is_free': true, 'related_items': {'demo_appid': [21]}},
      21: {'type': 1, 'is_free': true, 'name': 'TFC Demo', 'related_items': {'parent_appid': 20}},
      620: {
        'type': 0,
        'categories': {'feature_categoryids': [22, 29]},
        'best_purchase_option': {'packageid': 7877, 'final_price_in_cents': '0', 'discount_pct': 100}
      },
      877360: {
        'type': 4,
        'categories': {'feature_categoryids': [22]},
        'related_items': {'parent_appid': 620},
        'best_purchase_option': {'packageid': 9, 'final_price_in_cents': '0', 'discount_pct': 0}
      },
    };
    final dir = Directory.systemTemp.createTempSync('cat3');
    final path = '${dir.path}/$kCatalogFile';
    final cat = SteamCatalog.load(path);
    final calls = <Uri>[];
    final prog = await catalogUpdate(cat, key, sid,
        get: fake(apps, {620: 51, 877360: 5000}, calls, items: items), sleep: (_) async {}, now: 10000);
    expect(prog.error, '');
    expect(cat.apps[21]?.kindName, 'demo');
    expect(cat.apps[21]?.parent, 20);
    expect(cat.apps[620]?.cards, isTrue);
    // v3.7.1: counts come BEFORE the store details; the demo found later (21) is not counted
    final countCalls = calls.where((u) => u.path.contains('GetTopAchievements')).toList();
    expect(countCalls.length, 1);
    expect(calls.indexOf(countCalls.first), lessThan(calls.indexWhere((u) => u.path.contains('GetItems'))));
    expect(countCalls.first.queryParameters.values.contains('21'), isFalse);
    expect(cat.profileCandidates(), {620: 51, 877360: 5000});
    final again = SteamCatalog.load(path);
    expect(again.apps[620]?.package, 7877);
    expect(again.needsDetails(now: 10000 + 3600), isEmpty);
    final info = catalogAppInfo(again, 877360, now: 10000)!;
    expect([info.type, info.parent, info.parentName, info.priceFinal], ['dlc', 620, 'Portal 2', 0]);
    final found = catalogFreeCandidates(again, {0, 4}, now: 10000);
    expect([for (final f in found) f.$1], [20, 620, 877360]);
    expect(found[1].$2, 7877);
    final st = catalogStats(again, owned: {10, 620});
    expect(st.apps, 5);
    expect(st.byKind['game'], 3);
    expect(st.giveaways, 1);
    expect(st.freeNow, 4);
    expect(st.achievementsTotal, 5051);
    expect(st.ownedWithAchievements, 1);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  test('v3.7.1: HTTP 429 on details keeps the counts and slows down', () async {
    final calls = <Uri>[];
    final base = fake(apps, {620: 51, 877360: 5000}, calls);
    final cat = SteamCatalog.load(null);
    final waits = <Duration>[];
    final prog = await catalogUpdate(cat, key, sid, get: (uri) async {
      if (uri.path.contains('GetItems')) {
        calls.add(uri);
        throw CatalogError('HTTP 429');
      }
      return base(uri);
    }, sleep: (d) async => waits.add(d), now: 10000);
    expect(cat.achievementTotals(), {620: 51, 877360: 5000});
    expect(prog.error, kCatErrNetwork);
    expect(calls.where((u) => u.path.contains('GetItems')).length, kCatalogDetailsMaxFailures);
    expect([for (final w in waits) if (w.inSeconds >= 60) w.inSeconds].take(3).toList(), [60, 120, 180]);
    expect(waits.every((w) => w.inSeconds <= 300), isTrue);
  });

  test('v3.7.1: profile candidates and details order', () {
    final cat = SteamCatalog.load(null);
    cat.apps[1] = CatalogApp(name: 'counted', modified: 1, achievements: 12);
    cat.apps[2] = CatalogApp(name: 'yes', modified: 1, storeAch: true, detailsAt: 5, kind: 0);
    cat.apps[3] = CatalogApp(name: 'no', modified: 1, storeAch: false, detailsAt: 5, kind: 0);
    cat.apps[4] = CatalogApp(name: 'not asked', modified: 1);
    cat.apps[5] = CatalogApp(name: 'none', modified: 1, achievements: 0);
    expect(cat.profileCandidates(), {1: 12, 2: 1});
    final d = SteamCatalog.load(null);
    d.apps[9] = CatalogApp(detailsAt: 100);
    d.apps[5] = CatalogApp(detailsAt: 50);
    d.apps[7] = CatalogApp();
    d.apps[3] = CatalogApp(detailsAt: kCatalogDetailsTtlSec + 900);
    expect(d.needsDetails(now: kCatalogDetailsTtlSec + 1000), [7, 5, 9]);
  });

  test('v3.8.8: unreleased free apps stay out of Free Packages, but stay cached', () {
    final c = SteamCatalog(null);
    c.setDetails(1, {'success': 1, 'type': 0, 'is_free': true, 'release': {'is_coming_soon': true}}, 1000);
    c.setDetails(2, {'success': 1, 'type': 0, 'is_free': true, 'release': {'is_coming_soon': false}}, 1000);
    c.apps[3] = CatalogApp(name: 'pre-3.8.8', kind: 0, free: true, detailsAt: 1000);
    expect(c.apps[1]!.comingSoon, isTrue);
    expect(c.apps[3]!.comingSoon, isNull);
    expect([for (final f in catalogFreeCandidates(c, {0}, now: 1000)) f.$1], [2]);
    expect(catalogStats(c).freeNow, 2);
    expect(c.needsDetails(now: 1000), [3]);
    final row = c.apps[1]!.toJson();
    expect(row['soon'], isTrue);
    expect(CatalogApp.fromJson(row).comingSoon, isTrue);
    expect(c.apps[3]!.toJson().containsKey('soon'), isFalse);
    c.setDetails(1, {'success': 1, 'type': 0, 'is_free': true, 'release': {'is_coming_soon': false}}, 2000);
    expect([for (final f in catalogFreeCandidates(c, {0}, now: 2000)) f.$1], [1, 2]);
  });
}
