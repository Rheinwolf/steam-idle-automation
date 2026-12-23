import 'dart:convert';
import 'dart:io';

import 'package:sqlite3/sqlite3.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  late Directory dir;
  late String path;

  setUp(() {
    CacheStore.setMemoryOnly(false);
    CacheStore.closeAll();
    dir = Directory.systemTemp.createTempSync('cache_store');
    path = '${dir.path}${Platform.pathSeparator}steam_catalog.json';
  });

  tearDown(() {
    CacheStore.closeAll();
    CacheStore.setMemoryOnly(false);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    dir.deleteSync(recursive: true);
  });

  List<List<Object?>> rawRows(String doc) {
    CacheStore.closeAll();
    final db = sqlite3.open(CacheStore.dbPath(dir.path));
    try {
      return [
        for (final r in db.select('SELECT part, key, value FROM docs WHERE doc=? ORDER BY part, key', [doc]))
          [r['part'], r['key'], r['value']]
      ];
    } finally {
      db.close();
    }
  }

  test('v3.7.6: a new SQLite version checks and optimizes the file once', () {
    CacheStore.save(path, {'a': 1});
    expect(CacheStore.getMeta(dir.path, 'sqlite_version'), CacheStore.sqliteVersion);
    CacheStore.setMeta(dir.path, 'sqlite_version', '3.0.0');
    CacheStore.setMeta(dir.path, 'sqlite_check', '');
    CacheStore.closeAll();
    expect(CacheStore.load(path), {'a': 1});
    expect(CacheStore.getMeta(dir.path, 'sqlite_version'), CacheStore.sqliteVersion);
    expect(CacheStore.getMeta(dir.path, 'sqlite_check'), 'ok');
  });

  test('v4.4.5: a big document leaves no second copy in memory, small changes still arrive', () {
    final apps = {for (var i = 0; i <= CacheStore.keepRows; i++) '$i': {'name': 'App $i'}};
    CacheStore.save(path, {'apps': apps});
    expect(CacheStore.rememberedRows(path), 0);
    CacheStore.closeAll();
    expect((CacheStore.load(path)!['apps'] as Map).length, apps.length);
    expect(CacheStore.rememberedRows(path), 0);
    apps['7'] = {'name': 'New'};
    expect(CacheStore.save(path, {'apps': apps}), 1); // compared with the file: one row changed
    CacheStore.closeAll();
    expect((CacheStore.load(path)!['apps'] as Map)['7'], {'name': 'New'});
    final small = '${dir.path}${Platform.pathSeparator}free_cache.json';
    CacheStore.save(small, {'a': 1});
    expect(CacheStore.rememberedRows(small), 1);
  });

  test('roundtrip, missing document', () {
    expect(CacheStore.load(path), isNull);
    expect(CacheStore.exists(path), isFalse);
    final payload = {'version': 2, 'apps': {'10': {'n': 'Counter-Strike'}}, 'flag': true};
    CacheStore.save(path, payload);
    expect(CacheStore.exists(path), isTrue);
    expect(CacheStore.load(path), payload);
    expect(File(CacheStore.dbPath(dir.path)).existsSync(), isTrue);
  });

  test('same schema as Python: big maps one row per entry, sorted compact JSON', () {
    final apps = {for (var i = 0; i <= CacheStore.splitMin; i++) '$i': {'n': 'App $i', 'a': 1}};
    CacheStore.save(path, {'version': 2, 'apps': apps, 'small': {'b': 1, 'a': 2}});
    final rows = rawRows('steam_catalog');
    final top = {for (final r in rows) if (r[0] == '') r[1]: r[2]};
    expect(top['apps'], '{"__map__":true}');
    expect(top['small'], '{"a":2,"b":1}'); // keys sorted like json.dumps(sort_keys=True)
    expect(top['version'], '2');
    final entry = rows.firstWhere((r) => r[0] == 'apps' && r[1] == '5');
    expect(entry[2], '{"a":1,"n":"App 5"}');
    final db = sqlite3.open(CacheStore.dbPath(dir.path));
    expect(db.select("SELECT value FROM meta WHERE key='schema'").first['value'], '1');
    db.close();
  });

  test('only changed rows are written, natural order on load', () {
    final apps = {for (var i = 0; i < 100; i++) '$i': i};
    expect(CacheStore.save(path, {'apps': apps}), 101);
    final apps2 = Map<String, int>.from(apps)
      ..['5'] = 500
      ..remove('7')
      ..['1000'] = 1;
    expect(CacheStore.save(path, {'apps': apps2}), 3);
    expect(CacheStore.save(path, {'apps': apps2}), 0);
    final keys = CacheStore.load(path)!['apps'].keys.map(int.parse).toList();
    expect(keys, [...keys]..sort());
  });

  test('legacy JSON is taken over once and deleted', () {
    final legacy = File('${dir.path}${Platform.pathSeparator}free_cache.json')
      ..writeAsStringSync(jsonEncode({'achievements': {'620': 51}}));
    File('${legacy.path}.bak').writeAsStringSync('{}');
    expect(CacheStore.load(legacy.path), {'achievements': {'620': 51}});
    expect(legacy.existsSync(), isFalse);
    expect(File('${legacy.path}.bak').existsSync(), isFalse);
    CacheStore.closeAll();
    expect(CacheStore.load(legacy.path), {'achievements': {'620': 51}});
  });

  test('memory only writes nothing, switch keeps the caches', () {
    CacheStore.setMemoryOnly(true);
    CacheStore.save(path, {'apps': {'1': 1}});
    expect(File(CacheStore.dbPath(dir.path)).existsSync(), isFalse);
    expect(CacheStore.fileSize(dir.path), 0);
    CacheStore.switchStorage(dir.path, false);
    expect(File(CacheStore.dbPath(dir.path)).existsSync(), isTrue);
    CacheStore.closeAll();
    expect(CacheStore.load(path), {'apps': {'1': 1}});
    CacheStore.switchStorage(dir.path, true, deleteFile: true);
    expect(File(CacheStore.dbPath(dir.path)).existsSync(), isFalse);
    expect(CacheStore.load(path), {'apps': {'1': 1}});
  });

  test('delete, deleteAll, info, export, meta', () {
    final other = '${dir.path}${Platform.pathSeparator}prices_cache.json';
    CacheStore.save(path, {'apps': {for (var i = 0; i < 50; i++) '$i': {'n': i}}});
    CacheStore.save(other, {'1': {'final': 999}});
    final info = CacheStore.info(dir.path);
    expect(info['steam_catalog']!['rows'], 50);
    expect(info['steam_catalog']!['bytes']! > 0, isTrue);
    final target = '${dir.path}${Platform.pathSeparator}x${Platform.pathSeparator}steam_catalog.json';
    expect(CacheStore.exportJson(path, target), isTrue);
    expect((jsonDecode(File(target).readAsStringSync()) as Map)['apps'].length, 50);
    expect(CacheStore.delete(path), isTrue);
    expect(CacheStore.delete(path), isFalse);
    expect(CacheStore.load(other), isNotNull);
    CacheStore.setMeta(dir.path, 'refreshed:prices_cache', '12.5');
    expect(CacheStore.getMeta(dir.path, 'refreshed:prices_cache'), '12.5');
    expect(CacheStore.deleteAll(dir.path), 1);
    expect(CacheStore.info(dir.path), isEmpty);
  });

  test('v3.7.7: entries count the main list, size counts every row', () {
    final free = '${dir.path}${Platform.pathSeparator}free_cache.json';
    CacheStore.save(free, {
      'achievements': {for (var i = 0; i < 100; i++) '$i': i},
      'items': {for (var i = 0; i < 60; i++) 'app:$i': {'appid': i}},
      'note': 'x' * 500,
    });
    final info = CacheStore.info(dir.path)['free_cache']!;
    expect(info['rows'], 60);
    expect(info['bytes']! > 500, isTrue);
  });

  test('v3.7.7: the data reaches steam_cache.db itself (DB Browser without the -wal)', () {
    CacheStore.save(path, {'apps': {for (var i = 0; i < 50; i++) '$i': i}});
    final copy = Directory('${dir.path}${Platform.pathSeparator}copy')..createSync();
    final dbCopy = '${copy.path}${Platform.pathSeparator}steam_cache.db';
    File(CacheStore.dbPath(dir.path)).copySync(dbCopy);
    final db = sqlite3.open(dbCopy);
    try {
      expect(db.select("SELECT COUNT(*) AS n FROM docs WHERE part='apps'").first['n'], 50);
    } finally {
      db.close();
    }
  });

  test('v3.7.7: refresh keeps a self-filling cache and only makes it old', () {
    final prices = '${dir.path}${Platform.pathSeparator}prices_cache.json';
    CacheStore.save(prices, {
      '10': {'final': 999, 't': 1797823000.5},
      'apps': {'20': [7, 1797823000.0]},
    });
    expect(CacheStore.expire(prices), isTrue);
    expect(CacheStore.load(prices), {
      '10': {'final': 999, 't': 0},
      'apps': {'20': [7, 0]},
    });
  });
}
