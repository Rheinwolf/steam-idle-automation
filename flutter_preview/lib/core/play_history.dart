import 'dart:async';
import 'dart:math' as math;

import 'debug_log.dart';
import 'safe_store.dart';
import 'scheduler.dart';

/// v4.4.1: which game ran when, kept for good – the Dart twin of
/// `src/steam_idle/play_history.py`. Both apps write the same files, one per
/// year (`play_history_2026.json`), so the year in review counts both.
///
/// Only facts go in: a worker counts from the moment Steam accepted the game.
class PlayHistory {
  PlayHistory({required this.folder, DateTime Function()? clock}) : _clock = clock ?? DateTime.now;

  static const unknown = 'unknown';
  static const saveEvery = Duration(minutes: 5);

  /// No look for this long: the computer slept, nothing ran.
  static const asleep = Duration(minutes: 2);

  /// The one the window uses; null (nothing is recorded) in tests and in the demo.
  static PlayHistory? instance;

  final String Function() folder;
  final DateTime Function() _clock;

  /// SteamID64 whose games run now.
  String account = '';

  final Map<ActiveWorkerJob, (int start, String account)> _seen = {};
  Map<int, Map<String, dynamic>> _docs = {};
  DateTime? _last;
  DateTime? _saved;

  static String fileFor(String folder, int year) =>
      '$folder${folder.endsWith('/') || folder.endsWith(r'\') ? '' : '/'}play_history_${'$year'.padLeft(4, '0')}.json';

  static int _seconds(DateTime t) => t.millisecondsSinceEpoch ~/ 1000;

  Map<String, dynamic> _doc(int ts) => _docs.putIfAbsent(DateTime.fromMillisecondsSinceEpoch(ts * 1000).year,
      () => <String, dynamic>{'accounts': <String, dynamic>{}, 'names': <String, dynamic>{}});

  Map<String, dynamic> _part(int ts, String who, String part) {
    final accounts = _doc(ts)['accounts'] as Map<String, dynamic>;
    final mine = accounts.putIfAbsent(who, () => <String, dynamic>{}) as Map<String, dynamic>;
    return mine.putIfAbsent(part, () => <String, dynamic>{}) as Map<String, dynamic>;
  }

  /// Called every second or so with the workers that are alive.
  void look(Iterable<ActiveWorkerJob> jobs, String? Function(int appid) nameOf) {
    final now = _clock();
    final slept = _last != null && now.difference(_last!) > asleep;
    _last = now;
    _saved ??= now;
    final alive = <ActiveWorkerJob>{};
    for (final job in jobs) {
      if (job.state != 'running' && !_seen.containsKey(job)) continue;
      alive.add(job);
      var (start, who) = _seen[job] ??
          (_seconds(job.adopted ? job.startedAt : now), account.isEmpty ? unknown : account);
      if (slept && _seen.containsKey(job)) start = _seconds(now);
      _seen[job] = (start, who);
      if (_seconds(now) - start < 1) continue;
      _part(start, who, job.owner == 'achievements' ? 'ach' : 'idle')['$start-${job.appid}'] = _seconds(now);
      final name = nameOf(job.appid);
      if (name != null && name.isNotEmpty) (_doc(start)['names'] as Map<String, dynamic>)['${job.appid}'] = name;
    }
    _seen.removeWhere((job, _) => !alive.contains(job));
    if (now.difference(_saved!) >= saveEvery) unawaited(flush());
  }

  void noteFree(Object package) {
    final now = _seconds(_clock());
    _part(now, account.isEmpty ? unknown : account, 'free')['$package'] = now;
  }

  Future<void> _writing = Future.value();

  /// One after the other: closing the window must also wait for a save that already runs.
  Future<void> flush() => _writing = _writing.then((_) => _write());

  Future<void> _write() async {
    final docs = _docs;
    _docs = {};
    _saved = _clock();
    for (final MapEntry(key: year, value: ours) in docs.entries) {
      final path = fileFor(folder(), year);
      try {
        await SafeStore.withLock(path, () async {
          final disk = await SafeStore.readJson(path, fallback: const <String, dynamic>{}, expect: (v) => v is Map);
          await SafeStore.atomicWriteJson(path, combine(disk, ours));
        });
      } catch (e) {
        DebugLogger.instance.warn('history', 'could not save $path: $e');
        _docs[year] = combine(ours, _docs[year]); // kept for the next try
      }
    }
  }

  static Map<String, dynamic> _map(Object? v) => v is Map ? Map<String, dynamic>.from(v) : <String, dynamic>{};

  /// Both sides together, same rules as Python's `play_history.combine`.
  static Map<String, dynamic> combine(Object? disk, Object? ours) {
    final d = _map(disk), o = _map(ours);
    final accounts = _map(d['accounts']);
    for (final MapEntry(key: sid, value: raw) in _map(o['accounts']).entries) {
      final have = _map(accounts[sid]);
      for (final MapEntry(key: part, :value) in _map(raw).entries) {
        final old = have[part];
        if (part == 'since') {
          have[part] = old is num ? math.min(old, value as num) : value;
        } else if (part == 'log') {
          final pair = [if (old is List) ...old.whereType<num>(), ...(value as List).whereType<num>()];
          have[part] = pair.isEmpty ? <num>[] : [pair.reduce(math.min), pair.reduce(math.max)];
        } else {
          final box = _map(old);
          for (final MapEntry(key: k, value: stamp) in _map(value).entries) {
            final before = box[k];
            box[k] = before is num ? (part == 'free' ? math.min(before, stamp as num) : math.max(before, stamp as num)) : stamp;
          }
          have[part] = box;
        }
      }
      accounts[sid] = have;
    }
    return {...o, ...d, 'accounts': accounts, 'names': {..._map(d['names']), ..._map(o['names'])}};
  }
}
