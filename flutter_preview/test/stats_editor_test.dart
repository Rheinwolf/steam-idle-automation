// v3.8.0: stats & achievement editor (pure logic, no Steam needed).
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/achievement_view.dart';
import 'package:steam_idle_preview/core/stats_editor.dart';

/// Tiny binary-VDF writer for test schemas.
class _Bvdf {
  final b = BytesBuilder();
  void _key(String k) => b
    ..add(utf8.encode(k))
    ..addByte(0);
  void open(String k) => b
    ..addByte(0)
    ..add(utf8.encode(k))
    ..addByte(0);
  void str(String k, String v) {
    b.addByte(1);
    _key(k);
    b
      ..add(utf8.encode(v))
      ..addByte(0);
  }

  void i32(String k, int v) {
    b.addByte(2);
    _key(k);
    b.add((ByteData(4)..setInt32(0, v, Endian.little)).buffer.asUint8List());
  }

  void f32(String k, double v) {
    b.addByte(3);
    _key(k);
    b.add((ByteData(4)..setFloat32(0, v, Endian.little)).buffer.asUint8List());
  }

  void close() => b.addByte(8);
  Uint8List bytes() => b.toBytes();
}

Uint8List _schema() {
  final w = _Bvdf()..open('480');
  w
    ..str('gamename', 'Spacewar')
    ..open('stats')
    ..open('1')
    ..str('type', 'INT')
    ..str('name', 'NumGames')
    ..open('display')
    ..open('name')
    ..str('english', 'Games played')
    ..str('german', 'Gespielte Spiele')
    ..close()
    ..close()
    ..i32('min', 0)
    ..i32('max', 1000)
    ..str('incrementonly', '1')
    ..close()
    ..open('2')
    ..str('type', 'FLOAT')
    ..str('name', 'FeetTraveled')
    ..f32('default', 0.0)
    ..i32('permission', 2)
    ..close()
    ..open('3')
    ..i32('type_int', 3)
    ..str('name', 'AverageSpeed')
    ..close()
    ..open('4')
    ..str('type', 'ACHIEVEMENTS')
    ..close()
    ..close() // stats
    ..close() // 480
    ..close();
  return w.bytes();
}

StatRow _row(String name, String kind, double? value,
        {double? min, double? max, bool inc = false, bool prot = false, double maxChange = 0}) =>
    StatRow(
        name: name,
        display: name,
        kind: kind,
        value: value,
        min: min,
        max: max,
        incrementOnly: inc,
        protectedStat: prot,
        maxChange: maxChange);

void main() {
  test('options are normalized and clamped', () {
    final o = StatsEditor.normalizeOptions({
      'stats_confirm': 'bogus',
      'stats_backup_keep': 5000,
      'stats_save_wait_seconds': 0,
      'stats_float_decimals': '9',
      'stats_warn_percent': -3,
      'achv_default_filter': 'locked',
      'stats_backup': 'false',
    });
    expect(o['stats_confirm'], 'always');
    expect(o['stats_backup_keep'], 1000);
    expect(o['stats_save_wait_seconds'], 1);
    expect(o['stats_float_decimals'], 6);
    expect(o['stats_warn_percent'], 0.0);
    expect(o['achv_default_filter'], 'locked');
    expect(o['stats_backup'], false);
    expect(o.keys.toSet(), kStatsEditorDefaults.keys.toSet());
    expect(StatsEditor.normalizeOptions({}), kStatsEditorDefaults);
  });

  test('schema keeps ints, floats and average rates, skips achievements', () {
    final defs = StatsEditor.parseSchema(_schema(), 480, 'german');
    expect(defs.map((d) => d.name), ['NumGames', 'FeetTraveled', 'AverageSpeed']);
    expect(defs[0].display, 'Gespielte Spiele');
    expect(defs[0].kind, kStatInt);
    expect(defs[0].max, 1000);
    expect(defs[0].incrementOnly, isTrue);
    expect(defs[1].kind, kStatFloat);
    expect(defs[1].protectedStat, isTrue);
    expect(defs[2].kind, kStatAvgRate);
    expect(StatsEditor.parseSchema(Uint8List.fromList([1, 2, 3]), 480), isEmpty);
  });

  test('values are parsed like a person types them', () {
    expect(StatsEditor.parseValue('1 000', kStatInt), 1000);
    expect(StatsEditor.parseValue('1,5', kStatFloat), 1.5);
    expect(StatsEditor.parseValue('1,5', kStatInt), isNull);
    expect(StatsEditor.parseValue('99999999999', kStatInt), isNull);
    expect(StatsEditor.parseValue('abc', kStatFloat), isNull);
    expect(StatsEditor.formatValue(2.5, kStatFloat, 1), '2.5');
    expect(StatsEditor.formatValue(7, kStatInt), '7');
    expect(StatsEditor.formatValue(null, kStatInt), '?');
  });

  test('plan blocks what the game forbids and warns about big jumps', () {
    final rows = [
      _row('kills', kStatInt, 10, min: 0, max: 100, inc: true),
      _row('feet', kStatFloat, 2, prot: true),
      _row('avg', kStatAvgRate, 1),
      _row('jump', kStatInt, 10, maxChange: 5),
    ];
    final opts = Map<String, Object>.of(kStatsEditorDefaults);
    final plan = {
      for (final c in StatsEditor.plan(rows, {'kills': 5, 'feet': 3, 'avg': 2, 'jump': 200000000, 'nope': 1}, opts))
        c.name: c
    };
    expect(plan['kills']!.verdict, 'block');
    expect(plan['kills']!.reasons, contains('increment_only'));
    expect(plan['feet']!.reasons, contains('protected'));
    expect(plan['avg']!.reasons, contains('avgrate'));
    expect(plan['jump']!.verdict, 'warn');
    expect(plan['jump']!.reasons, containsAll(['max_change', 'big_percent', 'big_absolute']));
    expect(plan['nope']!.reasons, ['unknown']);

    // switched-off checks only warn
    final loose = Map<String, Object>.of(opts)
      ..['stats_respect_increment_only'] = false
      ..['stats_edit_protected'] = true;
    final p2 = {for (final c in StatsEditor.plan(rows, {'kills': 5, 'feet': 3}, loose)) c.name: c};
    expect(p2['kills']!.verdict, 'warn');
    expect(p2['feet']!.verdict, 'warn');

    final ok = StatsEditor.plan(rows, {'kills': 50}, opts);
    expect(ok.single.verdict, 'ok');
    expect(StatsEditor.needsConfirm(ok, opts), isTrue);
    expect(StatsEditor.needsConfirm(ok, Map.of(opts)..['stats_confirm'] = 'warnings'), isFalse);
    expect(StatsEditor.needsConfirm(ok, Map.of(opts)..['stats_confirm'] = 'never'), isFalse);
    expect(StatsEditor.setStatArgs(ok), ['--set-stat', 'kills=i:50']);
  });

  test('visible rows follow search, filter and display options', () {
    final rows = [_row('kills', kStatInt, 10), _row('feet', kStatFloat, 0, prot: true), _row('avg', kStatAvgRate, 1)];
    final opts = Map<String, Object>.of(kStatsEditorDefaults);
    expect(StatsEditor.visibleRows(rows, opts).length, 3);
    expect(StatsEditor.visibleRows(rows, opts, needle: 'KIL').single.name, 'kills');
    expect(StatsEditor.visibleRows(rows, opts, show: 'nondefault').map((r) => r.name), ['kills', 'avg']);
    expect(StatsEditor.visibleRows(rows, opts, show: 'changed', pending: {'feet': 1}).single.name, 'feet');
    final hide = Map<String, Object>.of(opts)
      ..['stats_show_protected'] = false
      ..['stats_show_avgrate'] = false;
    expect(StatsEditor.visibleRows(rows, hide).single.name, 'kills');
    expect(StatsEditor.readonlyReason(rows[1], opts), 'protected');
    expect(StatsEditor.readonlyReason(rows[2], opts), 'avgrate');
    expect(StatsEditor.readonlyReason(rows[0], opts), '');
  });

  test('worker lines, set-stat arguments and worker command', () {
    final res = StatsEditor.parseWorkerOutput([
      'STAT_ITEM {"name":"kills","display":"Kills","kind":"int","value":10,"min":0,"max":100,"protected":false}',
      '[12:00:00] STAT_ITEM {"name":"feet","kind":"float","value":1.5,"protected":true}',
      'STAT_LIST_DONE 2',
      'STAT_SET set kills',
      'STAT_SET failed feet',
      'STAT_SET_DONE 1/2',
      'STAT_RESET ok',
    ]);
    expect(res.rows.map((r) => r.name), ['kills', 'feet']);
    expect(res.rows[1].protectedStat, isTrue);
    expect(res.listed, isTrue);
    expect(res.changes, [('kills', 'set'), ('feet', 'failed')]);
    expect(res.reset, 'ok');
    expect(StatsEditor.parseSetStat('kills=i:42'), ('kills', kStatInt, 42.0));
    expect(StatsEditor.parseSetStat('feet=f:1.25'), ('feet', kStatFloat, 1.25));
    expect(StatsEditor.parseSetStat('broken'), isNull);

    final plan = StatsEditor.plan([_row('kills', kStatInt, 1)], {'kills': 2}, kStatsEditorDefaults);
    final args = StatsEditor.workerArgs(appid: 480, dllPath: 'x.dll', plan: plan, saveWait: 7);
    expect(args, containsAllInOrder(['--appid', '480', '--set-stat', 'kills=i:2', '--save-wait', '7']));
    expect(StatsEditor.workerArgs(appid: 480, dllPath: 'x.dll', listAll: true), isNot(contains('--save-wait')));
    expect(StatsEditor.workerArgs(appid: 480, dllPath: 'x.dll', reset: true, resetAchievements: true),
        containsAll(['--reset-stats', '--reset-achievements-too']));
  });

  test('backups are written, listed newest first, trimmed and restored', () async {
    final tmp = await Directory.systemTemp.createTemp('stats_bak');
    addTearDown(() => tmp.delete(recursive: true));
    final rows = [_row('kills', kStatInt, 10), _row('feet', kStatFloat, 1.5), _row('avg', kStatAvgRate, 3)];
    for (var i = 0; i < 4; i++) {
      await StatsEditor.saveBackup(tmp.path, 480, 'Spacewar', rows,
          keep: 3, now: DateTime(2026, 12, 21, 10, 0, i), reason: 'edit');
    }
    final list = await StatsEditor.listBackups(tmp.path, 480);
    expect(list.length, 3);
    expect(list.first.time > list.last.time, isTrue);
    expect(list.first.values.keys.toSet(), {'kills', 'feet'}); // avg rates cannot be written back
    rows[0].value = 99;
    expect(StatsEditor.pendingFromBackup(rows, list.first), {'kills': 10.0});
  });

  test('achievement planning can include protected ones when allowed', () {
    final rows = [
      AchievementRow(name: 'A', display: 'A', achieved: false, protectedAch: true),
      AchievementRow(name: 'B', display: 'B', achieved: false),
    ];
    expect(AchievementView.planChanges(rows, {'A', 'B'}, unlock: true), ['B']);
    expect(AchievementView.planChanges(rows, {'A', 'B'}, unlock: true, allowProtected: true), ['A', 'B']);
    expect(AchievementView.manageArgs(appid: 1, dllPath: 'd', unlock: ['A'], allowProtected: true),
        contains('--allow-protected'));
    expect(AchievementView.manageArgs(appid: 1, dllPath: 'd', listAll: true, allowProtected: true),
        isNot(contains('--allow-protected')));
  });
}
