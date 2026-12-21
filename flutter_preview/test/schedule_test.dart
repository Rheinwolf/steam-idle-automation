import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/schedule.dart';

final _mon = DateTime(2026, 12, 21); // a Monday
DateTime _at(int day, int h, [int m = 0]) => DateTime(_mon.year, _mon.month, _mon.day + day, h, m);

ScheduleRule _rule({
  String action = 'allow',
  List<int> days = kWeekdays,
  String start = '22:00',
  String end = '08:00',
  List<String> modes = const ['playtime'],
  String dateFrom = '',
  String dateUntil = '',
  int maxParallel = 0,
}) =>
    ScheduleRule.fromJson({
      'action': action,
      'days': days,
      'start': start,
      'end': end,
      'modes': modes,
      'date_from': dateFrom,
      'date_until': dateUntil,
      'max_parallel': maxParallel,
    })!;

void main() {
  group('parsing (same as Python)', () {
    test('times and dates', () {
      expect(scheduleParseTime('7'), '07:00');
      expect(scheduleParseTime('22:30'), '22:30');
      expect(scheduleParseTime('25:00', '01:00'), '01:00');
      expect(scheduleParseDate('2026-12-22'), DateTime(2026, 12, 22));
      expect(scheduleParseDate('2026-12-22', endOfDay: true), DateTime(2026, 12, 23));
      expect(scheduleParseDate('2026-12-22 20:00'), DateTime(2026, 12, 22, 20));
      expect(scheduleParseDate('2026-02-30'), isNull);
    });

    test('rule cleaning', () {
      final r = ScheduleRule.fromJson({
        'action': 'nope',
        'days': [9, 1, 1, 'x', 0],
        'start': 'x',
        'modes': ['cards', 'bogus'],
        'max_parallel': 99,
        'date_until': 'bad',
      })!;
      expect(r.action, 'allow');
      expect(r.days, [0, 1]);
      expect(r.modes, ['cards']);
      expect(r.maxParallel, 32);
      expect(r.dateUntil, '');
      expect(ScheduleRule.fromJson('nope'), isNull);
    });

    test('free cannot pause', () {
      final o = scheduleModeOptionsFromJson({
        'free': {'outside': 'pause', 'auto_start': true},
        'playtime': {'outside': 'ignore'},
      });
      expect(o['free']!.outside, 'stop');
      expect(o['free']!.autoStart, isTrue);
      expect(o['playtime']!.outside, 'ignore');
      expect(o['achievements']!.outside, 'pause');
    });
  });

  group('evaluation', () {
    test('no rules = always', () => expect(scheduleIsAllowed(const [], 'playtime', _at(0, 12)), isTrue));

    test('overnight window belongs to the start day', () {
      final rules = [_rule(days: [4])];
      expect(scheduleIsAllowed(rules, 'playtime', _at(4, 23)), isTrue);
      expect(scheduleIsAllowed(rules, 'playtime', _at(5, 3)), isTrue);
      expect(scheduleIsAllowed(rules, 'playtime', _at(5, 23)), isFalse);
      expect(scheduleIsAllowed(rules, 'playtime', _at(4, 3)), isFalse);
      expect(scheduleIsAllowed(rules, 'cards', _at(4, 3)), isTrue);
    });

    test('block beats allow, whole day', () {
      final rules = [_rule(start: '00:00', end: '00:00'), _rule(action: 'block', start: '18:00', end: '23:00')];
      expect(scheduleIsAllowed(rules, 'playtime', _at(0, 12)), isTrue);
      expect(scheduleIsAllowed(rules, 'playtime', _at(0, 19)), isFalse);
    });

    test('date range expires', () {
      final rules = [_rule(dateUntil: '2026-12-22 20:00')];
      expect(scheduleIsAllowed(rules, 'playtime', _at(0, 12)), isFalse);
      expect(scheduleIsAllowed(rules, 'playtime', _at(1, 21)), isTrue);
    });

    test('parallel limit and next change', () {
      final rules = [_rule(maxParallel: 10), _rule(start: '23:00', end: '02:00', maxParallel: 4)];
      expect(scheduleParallelLimit(rules, 'playtime', _at(0, 22, 30)), 10);
      expect(scheduleParallelLimit(rules, 'playtime', _at(0, 23, 30)), 4);
      expect(scheduleNextChange([_rule()], 'playtime', _at(0, 12)), _at(0, 22));
      expect(scheduleNextChange([_rule()], 'playtime', _at(0, 23)), _at(1, 8));
      expect(scheduleNextChange(const [], 'playtime', _at(0, 12)), isNull);
    });

    test('watcher reports changes only', () {
      final w = ScheduleWatcher();
      final rules = [_rule()];
      expect(w.check(rules, _at(0, 21)), isEmpty);
      expect(w.check(rules, _at(0, 22)), [('playtime', true)]);
      expect(w.check(rules, _at(1, 8)), [('playtime', false)]);
    });

    test('describe', () {
      final text = scheduleDescribe(
        _rule(days: [0, 1, 2, 3, 4, 6], maxParallel: 3),
        dayNames: const ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
        modeNames: const {'playtime': 'Playtime'},
        everyDay: 'every day',
        noDays: 'no day',
        wholeDay: 'whole day',
        noModes: '-',
        parallel: (n) => 'max $n',
      );
      expect(text, 'Mon–Fri, Sun · 22:00–08:00 · Playtime · max 3');
    });
  });

  test('config keys are read like the Python app writes them', () async {
    final dir = await Directory.systemTemp.createTemp('sched');
    addTearDown(() => dir.delete(recursive: true));
    await File('${dir.path}/config.json').writeAsString(jsonEncode({
      'schedule_enabled': true,
      'schedule_rules': [
        {'name': 'Nachts', 'days': [0, 9], 'start': '22', 'end': '8', 'modes': ['playtime', 'x']},
      ],
      'schedule_modes': {
        'free': {'outside': 'pause', 'auto_start': true},
      },
    }));
    final cfg = (await ConfigStore.loadReadOnly(overrideDir: dir.path)).config;
    expect(cfg.scheduleEnabled, isTrue);
    expect(cfg.scheduleRules.single.start, '22:00');
    expect(cfg.scheduleRules.single.days, [0]);
    expect(cfg.scheduleModes['free']!.outside, 'stop');
    expect(cfg.scheduleLog, isTrue);
    expect(cfg.scheduleApplyParallel, isTrue);
  });
}
