import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/ach_schema.dart';
import 'package:steam_idle_preview/core/refund_guard.dart';
import 'package:steam_idle_preview/models.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

/// Minimal binary-KV writer (0 = subtree, 1 = string, 2 = int32, 8 = end).
List<int> _kv(Map<String, Object> m) {
  final out = <int>[];
  m.forEach((k, v) {
    if (v is Map<String, Object>) {
      out
        ..add(0)
        ..addAll(utf8.encode(k))
        ..add(0)
        ..addAll(_kv(v));
    } else if (v is String) {
      out
        ..add(1)
        ..addAll(utf8.encode(k))
        ..add(0)
        ..addAll(utf8.encode(v))
        ..add(0);
    } else if (v is int) {
      final b = ByteData(4)..setInt32(0, v, Endian.little);
      out
        ..add(2)
        ..addAll(utf8.encode(k))
        ..add(0)
        ..addAll(b.buffer.asUint8List());
    }
  });
  out.add(8);
  return out;
}

Uint8List _schema() => Uint8List.fromList(_kv({
      '440': {
        'stats': {
          '1': {
            'bits': {
              '0': {'name': 'ACH_FREE', 'permission': 0},
              '1': {'name': 'ACH_SERVER', 'permission': 2},
            },
          },
          '2': {
            'permission': 1,
            'bits': {
              '0': {'name': 'ACH_STAT_LOCKED'},
            },
          },
        },
      },
    }));

PreviewGame _g(int id, double minutes, {bool free = false}) => PreviewGame(
      appid: id,
      name: 'G$id',
      playtimeMinutes: minutes,
      targetMinutes: 600,
      achUnlocked: 0,
      achTotal: 3,
      isFree: free,
    );

void main() {
  test('protected achievements: bit and stat permission', () {
    final (names, total) = AchSchema.parseProtected(_schema(), 440);
    expect(total, 3);
    expect(names, {'ACH_SERVER', 'ACH_STAT_LOCKED'});
  });

  test('garbage schema never throws', () {
    final (names, total) = AchSchema.parseProtected(Uint8List.fromList([0, 1, 2, 3]), 1);
    expect(names, isEmpty);
    expect(total, 0);
  });

  test('readProtectedCounts scans appcache/stats', () async {
    final tmp = await Directory.systemTemp.createTemp('sia_schema');
    try {
      final stats = Directory('${tmp.path}/appcache/stats')..createSync(recursive: true);
      File('${stats.path}/UserGameStatsSchema_440.bin').writeAsBytesSync(_schema());
      final counts = await AchSchema.readProtectedCounts(tmp);
      expect(counts, {440: 2});
      expect(AchSchema.readProtectedSync(tmp, 440), contains('ACH_SERVER'));
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      tmp.deleteSync(recursive: true);
    }
  });

  test('achievements with only protected ones left count as done', () {
    final g = _g(1, 0)
      ..achUnlocked = 1
      ..achProtected = 2;
    expect(g.hasOpenAchievements, isFalse);
    expect(g.achLabel, contains('🔒 2'));
  });

  test('first scan marks everything old, later games get now', () {
    final (first, changed) = RefundGuard.updateFirstSeen(null, [1, 2], 1000);
    expect(changed, isTrue);
    expect(first, {1: 0.0, 2: 0.0});
    final (second, changed2) = RefundGuard.updateFirstSeen(first, [1, 2, 3], 5000);
    expect(changed2, isTrue);
    expect(second[3], 5000);
    final round = RefundGuard.decode(RefundGuard.encode(second));
    expect(round, second);
  });

  test('held rules: days, hours, free games', () {
    const now = 100000.0;
    final fs = {1: now - 86400, 2: now - 20 * 86400, 3: now - 3600, 4: now - 3600, 5: 0.0};
    final held = RefundGuard.computeHeld(
      [_g(1, 30), _g(2, 30), _g(3, 200), _g(4, 10, free: true), _g(5, 0)],
      fs,
      now: now,
    );
    expect(held.keys, [1]);
    RefundGuard.setHeld(held);
    expect(RefundGuard.isHeld(1, now: now), isTrue);
    expect(RefundGuard.isHeld(2, now: now), isFalse);
    RefundGuard.setHeld({});
  });
}
