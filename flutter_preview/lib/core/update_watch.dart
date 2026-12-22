import 'dart:io';

import 'safe_store.dart';

/// When to look for a new version: every few minutes up to months, or at a fixed time (v4.2.0).
///
/// Same rules as `src/steam_idle/update_watch.py`, checked with the same cases
/// (`tests/fixtures/shared/update_auto.json`). The last look is kept in a file, so "every four
/// weeks" also works for a program that is started every day.
const kUpdatePlans = ['every', 'clock'];
const Map<String, int> kUpdateUnitMinutes = {'minutes': 1, 'hours': 60, 'days': 1440, 'weeks': 10080, 'months': 43200};
const kUpdateDays = ['any', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'];

Duration updateInterval(Map<String, Object> o) =>
    Duration(minutes: (o['update_check_every'] as int) * kUpdateUnitMinutes[o['update_check_unit']]!);

/// The first moment after [last] (local time) at which it is time again; may be long gone.
DateTime updateNextLook(Map<String, Object> o, DateTime last) {
  if (o['update_check_plan'] != 'clock') return last.add(updateInterval(o));
  // Built from day numbers instead of "+ 24 hours": some days have 23 or 25.
  DateTime at(int plus) =>
      DateTime(last.year, last.month, last.day + plus, o['update_check_hour'] as int, o['update_check_minute'] as int);
  final day = kUpdateDays.indexOf(o['update_check_day'] as String);
  var plus = at(0).isAfter(last) ? 0 : 1;
  while (day > 0 && at(plus).weekday != day) {
    plus++;
  }
  return at(plus);
}

/// One per window. Ask [due] as often as you like, tell it about every look with [looked].
class UpdateWatch {
  UpdateWatch(String folder, {DateTime Function()? clock})
      : _file = '$folder${Platform.pathSeparator}update_watch_flutter.json',
        _clock = clock ?? DateTime.now;

  static const Duration retryAfter = Duration(minutes: 15); // no internet: do not wait for next month
  static const Duration signBelow = Duration(minutes: 15); // shorter intervals read the door sign first ...
  static const Duration fullEvery = Duration(hours: 1); // ... but ask properly once an hour

  final String _file;
  final DateTime Function() _clock;
  bool _first = true; // no look in this run yet
  DateTime? _retry, _full, last;

  Future<void> load() async {
    final state = await SafeStore.readJson(_file, expect: (d) => d is Map);
    final at = state is Map ? DateTime.tryParse('${state['last']}') : null;
    last = at == null || at.isUtc ? null : at;
  }

  bool due(Map<String, Object> o) {
    final now = _clock(), retry = _retry, before = last;
    if (_first && o['update_check_start'] == true) return true;
    if (retry != null) return !now.isBefore(retry);
    if (before == null || before.isAfter(now.add(const Duration(days: 1)))) return true; // never, or the clock was set back
    return !now.isBefore(updateNextLook(o, before));
  }

  /// Is it fine to read the door sign only (AppUpdater.newestNumber)?
  bool signIsEnough(Map<String, Object> o) {
    final full = _full;
    if (full == null || _retry != null || o['update_check_plan'] == 'clock' || updateInterval(o) >= signBelow) return false;
    final age = _clock().difference(full);
    return !age.isNegative && age < fullEvery;
  }

  Future<void> looked(Map<String, Object> o, {bool failed = false, bool building = false, bool full = true}) async {
    final now = _clock();
    _first = false;
    _retry = null;
    if (failed) {
      final every = o['update_check_plan'] == 'clock' ? retryAfter : updateInterval(o);
      _retry = now.add(every < retryAfter ? every : retryAfter);
      return;
    }
    if (building) _retry = now.add(Duration(minutes: o['update_pending_minutes'] as int));
    if (full) _full = now;
    last = now;
    try {
      await SafeStore.atomicWriteJson(_file, {'last': now.toIso8601String().split('.').first});
    } catch (_) {} // in this run it is remembered anyway
  }
}
