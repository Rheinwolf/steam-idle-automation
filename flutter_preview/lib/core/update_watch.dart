import 'dart:io';
import 'dart:math';

import 'safe_store.dart';
import 'update_push.dart';
import 'updater.dart';

/// When to look for a new version: every few minutes up to months, or when told (v4.2.9, update_push.dart).
///
/// Same rules as `src/steam_idle/update_watch.py`, checked with the same cases
/// (`tests/fixtures/shared/update_auto.json`). The last look is kept in a file, so "every four
/// weeks" also works for a program that is started every day.
const kUpdatePlans = ['every', 'push'];
const Map<String, int> kUpdateUnitMinutes = {'minutes': 1, 'hours': 60, 'days': 1440, 'weeks': 10080, 'months': 43200};

/// [told]: the line of update_push.dart is open and nothing was missed since the last look.
Duration updateInterval(Map<String, Object> o, {bool told = false}) {
  if (o['update_check_plan'] == 'push') {
    final rest = Duration(hours: o['update_push_rest_hours'] as int);
    return told || rest < UpdateWatch.deaf ? rest : UpdateWatch.deaf;
  }
  return Duration(minutes: (o['update_check_every'] as int) * kUpdateUnitMinutes[o['update_check_unit']]!);
}

/// The first moment after [last] (local time) at which it is time again; may be long gone.
DateTime updateNextLook(Map<String, Object> o, DateTime last, {bool told = false}) => last.add(updateInterval(o, told: told));

/// One per window. Ask [due] as often as you like, tell it about every look with [looked].
class UpdateWatch {
  UpdateWatch(String folder, {DateTime Function()? clock, PushLine? line})
      : _file = '$folder${Platform.pathSeparator}update_watch_flutter.json',
        _clock = clock ?? DateTime.now,
        line = line ?? PushLine();

  static const Duration retryAfter = Duration(minutes: 15); // no internet: do not wait for next month
  static const Duration signBelow = Duration(minutes: 15); // shorter intervals read the door sign first ...
  static const Duration fullEvery = Duration(hours: 1); // ... but ask properly once an hour
  static const Duration deaf = Duration(hours: 1); // push, but the line is down: look this often
  static const Duration ringGap = Duration(minutes: 5); // anybody can ring: never look more often because of it

  final String _file;
  final DateTime Function() _clock;
  bool _first = true; // no look in this run yet
  DateTime? _retry, _full, last;
  final PushLine line;
  DateTime? _ring, _rang; // a new version was announced: look at this moment | the last look because of that
  bool _doubt = false; // it was announced, but GitHub does not show it yet

  Future<void> load() async {
    final state = await SafeStore.readJson(_file, expect: (d) => d is Map);
    final at = state is Map ? DateTime.tryParse('${state['last']}') : null;
    last = at == null || at.isUtc ? null : at;
  }

  /// Once a second: keep the line open while it is wanted, and note what came in.
  void listen(Map<String, Object> o, {required bool looking, required String current}) {
    final on = looking && o['update_check_plan'] == 'push';
    line.want(on);
    if (!on) {
      _ring = null;
      return;
    }
    final version = line.take(), rang = _rang;
    if (version.isEmpty || _ring != null || !AppUpdater.isNewer(version, current)) return;
    final spread = o['update_push_spread_seconds'] as int;
    final at = _clock().add(Duration(seconds: spread == 0 ? 0 : Random().nextInt(spread + 1)));
    final earliest = rang?.add(ringGap);
    _ring = earliest != null && earliest.isAfter(at) ? earliest : at;
  }

  bool get _told {
    final before = last, since = line.covered;
    return line.open && !_doubt && before != null && since != null && !before.isBefore(since);
  }

  bool _ringing(DateTime now) => _ring != null && !now.isBefore(_ring!);

  bool due(Map<String, Object> o) {
    final now = _clock(), retry = _retry, before = last;
    if (_first && o['update_check_start'] == true) return true;
    if (_ringing(now)) return true;
    if (retry != null) return !now.isBefore(retry);
    if (before == null || before.isAfter(now.add(const Duration(days: 1)))) return true; // never, or the clock was set back
    return !now.isBefore(updateNextLook(o, before, told: _told));
  }

  /// Is it fine to read the door sign only (AppUpdater.newestNumber)?
  bool signIsEnough(Map<String, Object> o) {
    final full = _full;
    if (full == null || _retry != null) return false;
    if (o['update_check_plan'] == 'push') return _ring != null; // a false alarm must not use up the questions
    if (updateInterval(o) >= signBelow) return false;
    final age = _clock().difference(full);
    return !age.isNegative && age < fullEvery;
  }

  Future<void> looked(Map<String, Object> o, {bool failed = false, bool building = false, bool full = true}) async {
    final now = _clock();
    _first = false;
    _retry = null;
    if (_ringing(now)) {
      _ring = null;
      _rang = now;
      _doubt = !full;
    }
    if (failed) {
      final every = updateInterval(o);
      _retry = now.add(every < retryAfter ? every : retryAfter);
      return;
    }
    if (building) _retry = now.add(Duration(minutes: o['update_pending_minutes'] as int));
    if (full) {
      _full = now;
      _doubt = false;
    }
    last = now;
    try {
      await SafeStore.atomicWriteJson(_file, {'last': now.toIso8601String().split('.').first});
    } catch (_) {} // in this run it is remembered anyway
  }
}
