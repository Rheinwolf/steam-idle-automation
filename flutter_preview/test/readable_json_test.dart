import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/readable_json.dart';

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
}
