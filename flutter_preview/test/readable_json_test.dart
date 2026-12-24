import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/readable_json.dart';
import 'package:steam_idle_preview/core/safe_store.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  test('free cache JSON: one item per line, same layout as Python', () {
    final data = {
      'version': 1,
      'achievements': {'10': 5, '20': 0},
      'searches': {
        'k': {
          'total': 2,
          'items': [
            [10, 1, 'A [Demo], "x"'],
            [20, null, 'Bäume'],
          ],
        },
      },
      'empty': {},
      'none': [],
    };
    final text = readableJson(data);
    expect(jsonDecode(text), data);
    final lines = text.split('\n');
    expect(lines, contains('        [10, 1, "A [Demo], \\"x\\""],'));
    expect(lines, contains('        [20, null, "Bäume"]'));
    expect(lines, contains('  "achievements": {"10": 5, "20": 0},'));
    expect(text.endsWith('}\n'), isTrue);
  });

  // v3.6.0: every JSON file is written A to Z / 0 to infinity, identical to Python.
  final shared = '${Directory.current.path}/../tests/fixtures/shared';

  test('sorted layout matches the shared Python fixture byte for byte', () {
    final input = jsonDecode(File('$shared/sorted_json_input.json').readAsStringSync());
    final expected = File('$shared/sorted_json_expected.json').readAsStringSync().replaceAll('\r\n', '\n');
    expect(readableJson(input), expected);
  });

  test('natural order: numbers by value, text case-insensitive', () {
    final keys = ['100', '9', 'app:1691280', 'Zebra', '10', 'app:372000', 'alpha', 'file10', 'file2']
      ..sort(naturalCompare);
    expect(keys, ['9', '10', '100', 'alpha', 'app:372000', 'app:1691280', 'file2', 'file10', 'Zebra']);
  });

  test('lists keep their order', () {
    final text = readableJson({'rules': ['tag', 'playtime'], 'fit': [3.5, 1.0, 2.0]});
    expect(text, contains('"rules": ["tag", "playtime"]'));
    expect(text, contains('"fit": [3.5, 1.0, 2.0]'));
  });

  test('every SafeStore JSON write is sorted, also a ready-made text', () async {
    final dir = await Directory.systemTemp.createTemp('sorted_json');
    try {
      final a = '${dir.path}/a.json', b = '${dir.path}/b.json';
      await SafeStore.atomicWriteJson(a, {'b': 1, 'a': {'20': 1, '3': 2}}, indent: null);
      await SafeStore.atomicWriteJson(b, null, text: '{"b":1,"a":{"20":1,"3":2}}');
      const want = '{\n  "a": {"3": 2, "20": 1},\n  "b": 1\n}\n';
      expect(File(a).readAsStringSync(), want);
      expect(File(b).readAsStringSync(), want);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await dir.delete(recursive: true);
    }
  });
}
