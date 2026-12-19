import 'package:flutter/widgets.dart' show Locale;
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_remote/api/models.dart';
import 'package:steam_idle_remote/background.dart';
import 'package:steam_idle_remote/l10n/l10n.dart';

void main() {
  setUp(() => L10n.init(const Locale('de')));
  const min = 60000;
  final base = Pc(id: 'a', host: '192.168.1.5', port: 8765, token: 'ABCDEFGH', name: 'Gaming-PC');

  test('never seen online: no alarm', () {
    final (pc, note) = Background.offlineStep(base, reachable: false, nowMs: 100 * min);
    expect(note, isNull);
    expect(pc, base);
  });

  test('alarm once after the chosen minutes, then quiet, then "back"', () {
    var pc = Background.offlineStep(base, reachable: true, nowMs: 0).$1;
    expect(pc.lastOkMs, 0); // 0 = epoch start counts as never; use a real time below
    pc = Background.offlineStep(base, reachable: true, nowMs: 1000 * min).$1;
    expect(pc.lastOkMs, 1000 * min);

    var (next, note) = Background.offlineStep(pc, reachable: false, nowMs: 1029 * min);
    expect(note, isNull);
    (next, note) = Background.offlineStep(pc, reachable: false, nowMs: 1031 * min);
    expect(note, 'Seit 31 Minuten nicht erreichbar – läuft der PC noch?');
    expect(next.offlineAlerted, isTrue);

    final (again, note2) = Background.offlineStep(next, reachable: false, nowMs: 1100 * min);
    expect(note2, isNull);
    expect(again.offlineAlerted, isTrue);

    final (back, note3) = Background.offlineStep(again, reachable: true, nowMs: 1110 * min);
    expect(note3, 'Wieder erreichbar');
    expect(back.offlineAlerted, isFalse);
    expect(back.lastOkMs, 1110 * min);
  });

  test('alarm off or custom minutes', () {
    final seen = base.copyWith(lastOkMs: 10 * min);
    expect(Background.offlineStep(seen.copyWith(offlineAlarm: false), reachable: false, nowMs: 500 * min).$2, isNull);
    expect(Background.offlineStep(seen.copyWith(offlineMinutes: 120), reachable: false, nowMs: 100 * min).$2, isNull);
    expect(Background.offlineStep(seen.copyWith(offlineMinutes: 120), reachable: false, nowMs: 131 * min).$2, isNotNull);
  });

  test('stored and read back, old entries get the defaults', () {
    final pc = base.copyWith(offlineAlarm: false, offlineMinutes: 60, lastOkMs: 5, offlineAlerted: true);
    expect(Pc.fromJson(pc.toJson()), pc);
    final old = Pc.fromJson({'id': 'x', 'host': 'h', 'port': 1, 'token': 't'});
    expect(old.offlineAlarm, isTrue);
    expect(old.offlineMinutes, 30);
    expect(old.offlineAlerted, isFalse);
  });
}
