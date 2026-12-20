import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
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

  CatalogGet fake(List<Map<String, Object>> list, Map<int, int> counts, List<Uri> calls) => (uri) async {
        calls.add(uri);
        final q = uri.queryParameters;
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
    expect((jsonDecode(File(path).readAsStringSync())['apps'] as Map).keys.toList(), ['10', '20', '620', '877360']);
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
    tmp.deleteSync(recursive: true);
  });
}
