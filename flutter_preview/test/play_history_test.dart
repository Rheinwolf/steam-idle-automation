// The permanent list of runs (v4.4.1). Only artificial data in temp folders.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/play_history.dart';
import 'package:steam_idle_preview/core/scheduler.dart';

const _me = '76561198000000001';

void main() {
  late Directory tmp;
  late DateTime now;
  late PlayHistory history;
  setUp(() {
    tmp = Directory.systemTemp.createTempSync('sia_history_');
    now = DateTime(2026, 12, 20, 12);
    history = PlayHistory(folder: () => tmp.path, clock: () => now)..account = _me;
  });
  tearDown(() => tmp.deleteSync(recursive: true));

  ActiveWorkerJob job(int appid, {String owner = 'idle', DateTime? at}) => ActiveWorkerJob(
      appid: appid, owner: owner, process: null, stopFile: File('${tmp.path}/stop_$appid'), startedAt: at ?? now, pid: 1);

  Map<String, dynamic> doc([int year = 2026]) =>
      jsonDecode(File(PlayHistory.fileFor(tmp.path, year)).readAsStringSync()) as Map<String, dynamic>;

  void wait(Iterable<ActiveWorkerJob> jobs, int minutes) {
    for (var i = 0; i < minutes; i++) {
      now = now.add(const Duration(minutes: 1));
      history.look(jobs, (id) => 'Game $id');
    }
  }

  int s(DateTime t) => t.millisecondsSinceEpoch ~/ 1000;

  test('a run is kept with start, end and name', () async {
    final j = job(10)..state = 'running';
    final start = s(now);
    history.look([j], (_) => null);
    wait([j], 10);
    wait([], 5);
    history.noteFree(77);
    await history.flush();
    final mine = (doc()['accounts'] as Map)[_me] as Map;
    expect(mine['idle'], {'$start-10': start + 600});
    expect((mine['free'] as Map).keys, ['77']);
    expect(doc()['names'], {'10': 'Game 10'});
  });

  test('a game Steam has not accepted does not count', () async {
    wait([job(10)], 5);
    await history.flush();
    expect(tmp.listSync(), isEmpty);
  });

  test('sleep of the computer is left out', () async {
    final j = job(10, owner: 'achievements')..state = 'running';
    history.look([j], (_) => null);
    wait([j], 10);
    now = now.add(const Duration(hours: 8));
    history.look([j], (_) => null);
    wait([j], 10);
    await history.flush();
    final runs = ((doc()['accounts'] as Map)[_me] as Map)['ach'] as Map;
    final total = runs.entries.fold<int>(0, (a, e) => a + (e.value as int) - int.parse('${e.key}'.split('-').first));
    expect(total, 1200);
  });

  test('both programs in one file lose nothing', () {
    final out = PlayHistory.combine({
      'accounts': {
        _me: {'since': 500, 'idle': {'100-1': 200}, 'free': {'1': 50}, 'log': [5, 9]}
      },
      'names': {'1': 'A'},
      'later': 1
    }, {
      'accounts': {
        _me: {'since': 400, 'idle': {'100-1': 150, '300-1': 400}, 'free': {'1': 70}, 'log': [7, 12]}
      },
      'names': {'2': 'B'}
    });
    expect((out['accounts'] as Map)[_me], {
      'since': 400,
      'idle': {'100-1': 200, '300-1': 400},
      'free': {'1': 50},
      'log': [5, 12]
    });
    expect(out['names'], {'1': 'A', '2': 'B'});
    expect(out['later'], 1);
  });
}
