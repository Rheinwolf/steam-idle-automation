import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/collections_tidy.dart';
import 'package:steam_idle_preview/core/cache_dir.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

const acc = 12345678;

List<Object> userEntry(String cid, String name, List<int> added) {
  final key = '${CollectionsTidy.keyPrefix}$cid';
  return [
    key,
    {
      'key': key,
      'timestamp': 1700000000,
      'value': jsonEncode({'id': cid, 'name': name, 'added': added, 'removed': []}),
      'version': '12',
      'conflictResolutionMethod': 'custom',
      'strMethodId': 'union-collections',
    }
  ];
}

Future<String> makeSteam(String root) async {
  final steam = '$root${Platform.pathSeparator}Steam';
  final folder = CollectionsTidy.cloudDir(steam, acc);
  await Directory(folder).create(recursive: true);
  final sep = Platform.pathSeparator;
  await File('$folder$sep${CollectionsTidy.nsFile}').writeAsString(jsonEncode([
    ['user-collections.favorite', {'key': 'user-collections.favorite', 'timestamp': 1, 'value': jsonEncode({'id': 'favorite', 'added': [620]}), 'version': '3'}],
    userEntry('uc-abcdefabcdef', 'My RPGs', [440, 620]),
    ['user-collections.uc-gone', {'key': 'user-collections.uc-gone', 'timestamp': 2, 'is_deleted': true, 'version': '4'}],
  ]));
  await File('$folder$sep${CollectionsTidy.namespacesFile}').writeAsString(jsonEncode([[3, '0'], [1, '2779'], [4, '0']]));
  await File('$folder$sep${CollectionsTidy.modifiedFile}').writeAsString('[]');
  return steam;
}

final games = [
  TidyGame(10),
  TidyGame(20, playtimeMinutes: 30),
  TidyGame(30, playtimeMinutes: 300, achDone: true),
  TidyGame(40, playtimeMinutes: 900, achDone: true),
  TidyGame(50, isFree: true),
  TidyGame(60, isFree: true),
  TidyGame(70, isApp: true),
  TidyGame(80, isApp: true),
];

void main() {
  test('rules build the same collections as the Python app', () {
    final cols = CollectionsTidy.build(games, ['playtime', 'kind', 'done', 'installed', 'tag'],
        prefix: 'P ', installed: {10, 20, 999}, tags: {10: 'Action', 20: 'Action', 30: 'Puzzle'});
    final by = {for (final c in cols) c.name: c.added};
    expect(by['P Action'], [10, 20]);
    expect(by.containsKey('P Puzzle'), isFalse);
    expect(by['P pt_never'], [10, 50, 60]);
    expect(by['P installed'], [10, 20]);
    expect(by['P kind_free'], [50, 60]);
    expect(by['P kind_app'], [70, 80]);
    expect(by['P done'], [30, 40]);
    // same id as Python: "uc-sia" + sha1(name)[:10]
    expect(CollectionsTidy.ownId('abc'), 'uc-siaa9993e3647');
    expect(CollectionsTidy.normalizeRules(['done', 'x', 'tag']), ['tag', 'done']);
  });

  test('apply writes own collections and never touches the user ones', () async {
    final tmp = await Directory.systemTemp.createTemp('coll');
    try {
      final steam = await makeSteam(tmp.path);
      final folder = CollectionsTidy.cloudDir(steam, acc);
      final existing = await CollectionsTidy.read(folder);
      expect(existing.map((c) => c.cid).toList()..sort(), ['favorite', 'uc-abcdefabcdef']);
      final bak = await CollectionsTidy.backup(folder, tmp.path);
      final p = CollectionsTidy.plan(existing, CollectionsTidy.build(games, ['kind']));
      expect(await CollectionsTidy.apply(folder, p), (2, 0));
      final after = await CollectionsTidy.read(folder);
      expect(after.where((c) => c.own).length, 2);
      expect(after.firstWhere((c) => c.cid == 'uc-abcdefabcdef').added, [440, 620]);
      final raw = jsonDecode(await File('$folder${Platform.pathSeparator}${CollectionsTidy.nsFile}').readAsString()) as List;
      final own = raw.firstWhere((e) => '${e[0]}'.contains('uc-sia'))[1] as Map;
      expect(own['version'], '2779');
      final mod = jsonDecode(await File('$folder${Platform.pathSeparator}${CollectionsTidy.modifiedFile}').readAsString()) as List;
      expect(mod.length, 2);
      // foreign ids in a delete list are ignored
      await CollectionsTidy.apply(folder, CollectionPlan(const [], ['uc-abcdefabcdef', ...after.where((c) => c.own).map((c) => c.cid)]));
      final left = await CollectionsTidy.read(folder);
      expect(left.map((c) => c.cid).toList()..sort(), ['favorite', 'uc-abcdefabcdef']);
      expect(await CollectionsTidy.listBackups(tmp.path), [bak]);
      expect(await CollectionsTidy.restore(bak, folder), 3);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });

  test('main tags are cached, network errors are not', () async {
    final tmp = await Directory.systemTemp.createTemp('tags');
    try {
      var calls = 0;
      Future<Object?> get(Uri u) async {
        calls++;
        if (u.path.contains('GetTagList')) {
          return {'response': {'tags': [{'tagid': 19, 'name': 'Action'}, {'tagid': 9, 'name': 'Strategy'}]}};
        }
        return {'response': {'store_items': [{'appid': 10, 'tagids': [19, 9]}, {'appid': 20, 'tagids': [9]}, {'appid': 30}]}};
      }

      final got = await CollectionsTidy.mainTags([10, 20, 30], tmp.path, 'english', get: get, pause: () async {}, now: 1000);
      expect(got, {10: 'Action', 20: 'Strategy'});
      final n = calls;
      expect(await CollectionsTidy.mainTags([10, 20, 30], tmp.path, 'english', get: get, now: 2000), got);
      expect(calls, n);
      final tmp2 = await Directory.systemTemp.createTemp('tags2');
      expect(await CollectionsTidy.mainTags([10], tmp2.path, 'english', get: (u) async => throw const SocketException('x')), isEmpty);
      final cache = CacheStore.load(CacheDir.file(tmp2.path, CollectionsTidy.tagsCache))!;
      expect(cache['apps'], isEmpty);
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp2.delete(recursive: true);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });
}
