import 'dart:io';

import 'safe_store.dart';

/// Automatic updates like on a phone: off, load only, or install by itself (v4.2.0).
///
/// Same rules as `src/steam_idle/update_auto.py`; both are checked with
/// `tests/fixtures/shared/update_auto.json`. Nothing here knows a window: [decide] looks at the
/// facts, [UpdateAuto] remembers the countdown, "Later" and what was already tried.
const String kUpdateOff = 'off';
const String kUpdateLoad = 'load';
const String kUpdateAuto = 'auto';
const kUpdateModes = [kUpdateOff, kUpdateLoad, kUpdateAuto];
const kUpdateWhen = ['unused', 'away', 'no_games', 'start', 'now'];

/// "Right after the start" means this long.
const int kUpdateStartMinutes = 10;

/// The level of a config.json; one written before v4.2.0 only knows the two old switches.
String updateModeFrom(Map<String, dynamic> raw) {
  final mode = raw['update_mode'];
  if (kUpdateModes.contains(mode)) return mode as String;
  return raw['check_updates'] != false && raw['update_auto_download'] != false ? kUpdateLoad : kUpdateOff;
}

const _onlyAuto = {
  'update_install_when', 'update_quiet_minutes', 'update_hours_on', 'update_hours_from', 'update_hours_to', //
  'update_countdown_seconds', 'update_later_hours', 'update_min_age_hours', 'update_min_gap_hours', 'update_tell_after',
};

/// Does this option change anything together with the others? (the settings hide it otherwise)
bool updateFits(String key, Map<String, Object> o, {bool looking = true}) {
  if (key.startsWith('update_check_') || key.startsWith('update_push_')) {
    final push = o['update_check_plan'] == 'push';
    return looking &&
        switch (key) {
          'update_check_every' || 'update_check_unit' => !push,
          'update_push_rest_hours' || 'update_push_spread_seconds' => push,
          _ => true,
        };
  }
  if (key == 'update_back_keep') return o['update_back_backup'] == true;
  if (!_onlyAuto.contains(key)) return true;
  return o['update_mode'] == kUpdateAuto &&
      switch (key) {
        'update_quiet_minutes' => o['update_install_when'] == 'unused' || o['update_install_when'] == 'away',
        'update_hours_from' || 'update_hours_to' => o['update_hours_on'] == true,
        _ => true,
      };
}

/// How things stand right now. Times in minutes, ages in hours; `null` = unknown.
class UpdateFacts {
  const UpdateFacts({
    this.hour = 12,
    this.ageHours,
    this.gapHours,
    this.unusedMinutes = 0,
    this.awayMinutes = 0,
    this.uptimeMinutes = 0,
    this.games = 0,
    this.dialog = false,
    this.work = false,
    this.later = false,
    this.tried = false,
  });

  final int hour;
  final double? ageHours; // since the version was published
  final double? gapHours; // since the last automatic update
  final double unusedMinutes; // since our window was last in front
  final double awayMinutes; // since the last key or mouse movement at the PC
  final double uptimeMinutes; // since the program was started
  final int games;
  final bool dialog; // a question or an editor is open
  final bool work; // something that cannot be handed over
  final bool later; // "Later" was pressed and still counts
  final bool tried; // this version was already tried once by itself
}

/// 22 to 6 goes over midnight; the same hour twice means the whole day.
bool updateInWindow(int hour, int start, int end) =>
    start == end || (start < end ? start <= hour && hour < end : hour >= start || hour < end);

/// `'go'`, or the one reason to wait that matters most.
String updateDecide(Map<String, Object> o, UpdateFacts f) {
  final when = o['update_install_when'], quiet = o['update_quiet_minutes'] as int;
  final age = f.ageHours, gap = f.gapHours;
  if (f.tried) return 'tried';
  if (age != null && age < (o['update_min_age_hours'] as int)) return 'age';
  if (gap != null && gap < (o['update_min_gap_hours'] as int)) return 'gap';
  if (o['update_hours_on'] == true && !updateInWindow(f.hour, o['update_hours_from'] as int, o['update_hours_to'] as int)) {
    return 'hours';
  }
  if (f.later) return 'later';
  if (f.dialog) return 'dialog';
  if (f.work) return 'work';
  if (when == 'unused' && f.unusedMinutes < quiet) return 'unused';
  if (when == 'away' && f.awayMinutes < quiet) return 'away';
  if (when == 'no_games' && f.games > 0) return 'no_games';
  if (when == 'start' && f.uptimeMinutes > kUpdateStartMinutes) return 'start';
  return 'go';
}

/// Free Packages: sits out Steam's limit | adds packages right now.
const String kFreeRest = 'rest', kFreeBusy = 'busy';

/// How long an update lets packages be added before it goes ahead anyway.
const Duration kFreePatience = Duration(minutes: 10);

/// A trial claim in the middle of the wait does not count as work.
const Duration kFreeTrial = Duration(seconds: 20);

double _minutes(Duration d) => d.isNegative ? 0 : d.inMilliseconds / 60000;

/// One per window. [tick] is called about once a second while a version is ready and answers
/// `'wait'`, `'count'` (show [left] seconds) or `'go'`. A version is tried by itself only once.
class UpdateAuto {
  UpdateAuto(String folder, {DateTime Function()? clock})
      : _file = '$folder${Platform.pathSeparator}update_auto_flutter.json',
        _clock = clock ?? DateTime.now {
    _started = _seenFront = _clock();
  }

  final String _file;
  final DateTime Function() _clock;
  late final DateTime _started;
  late DateTime _seenFront;
  DateTime? _laterUntil, _countUntil, _lastTime, _freeBusy, _freeRested;
  String _lastVersion = '';
  String reason = '';

  Future<void> load() async {
    final state = await SafeStore.readJson(_file, expect: (d) => d is Map);
    if (state is! Map) return;
    _lastVersion = '${state['version'] ?? ''}';
    _lastTime = DateTime.tryParse('${state['time']}');
  }

  /// Called all the time, so that "not used for five minutes" is known when a version comes.
  void see(bool front) {
    if (front) _seenFront = _clock();
  }

  /// Does Free Packages hold the update up? Ask about once a second while a version is ready.
  ///
  /// It runs for days, so waiting for its end would mean: never. Its break is the good moment (the
  /// new version sits out the rest of it), and without a break the patience ends at some point.
  bool freeBlocks(String state) {
    final now = _clock(), rested = _freeRested;
    if (state != kFreeBusy) {
      _freeBusy = null;
      _freeRested = state == kFreeRest ? now : null;
      return false;
    }
    if (rested != null && !now.isBefore(rested) && now.difference(rested) <= kFreeTrial) return false;
    var since = _freeBusy;
    if (since == null || now.isBefore(since)) since = _freeBusy = now;
    return now.difference(since) < kFreePatience;
  }

  int get left {
    final until = _countUntil;
    if (until == null) return 0;
    final ms = until.difference(_clock()).inMilliseconds;
    return ms <= 0 ? 0 : (ms / 1000).round();
  }

  UpdateFacts facts(String version, String published,
      {required bool front, double awayMinutes = 0, int games = 0, bool dialog = false, bool work = false}) {
    see(front);
    final now = _clock(), out = DateTime.tryParse(published), last = _lastTime, later = _laterUntil;
    return UpdateFacts(
      hour: now.hour,
      ageHours: out == null ? null : _minutes(now.difference(out)) / 60,
      gapHours: last == null ? null : _minutes(now.difference(last)) / 60,
      unusedMinutes: _minutes(now.difference(_seenFront)),
      awayMinutes: awayMinutes,
      uptimeMinutes: _minutes(now.difference(_started)),
      games: games,
      dialog: dialog,
      work: work,
      later: later != null && now.isBefore(later),
      tried: version == _lastVersion,
    );
  }

  String tick(Map<String, Object> o, UpdateFacts f) {
    reason = updateDecide(o, f);
    if (reason != 'go') {
      _countUntil = null;
      return 'wait';
    }
    final until = _countUntil ??= _clock().add(Duration(seconds: o['update_countdown_seconds'] as int));
    return _clock().isBefore(until) ? 'count' : 'go';
  }

  void later(Map<String, Object> o) {
    _countUntil = null;
    _laterUntil = _clock().add(Duration(hours: o['update_later_hours'] as int));
  }

  /// Called before the files are touched.
  Future<void> remember(String version) async {
    final now = _clock();
    _lastVersion = version;
    _lastTime = now;
    _countUntil = null;
    try {
      await SafeStore.atomicWriteJson(_file, {'time': now.toUtc().toIso8601String(), 'version': version});
    } catch (_) {} // in this run it is remembered anyway
  }
}
