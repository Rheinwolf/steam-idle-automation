import 'dart:io';
import 'dart:math';

import 'problems.dart';
import 'safe_store.dart';

/// The good-morning report (v4.3.9): what happened since the last one, as numbers and as text.
///
/// Twin of the Python app's `morning_report.py`: same rules, same `morning_*` options and the same
/// file. [MrDiary] photographs the library at every report and the next one is only the difference,
/// so nothing is counted twice.
const String kMrStateFile = 'morning_report.json';
const List<String> kMrParts = ['hours', 'games', 'free', 'ach', 'errors', 'now', 'total', 'joke'];
const List<int> kMrDays = [0, 1, 2, 3, 4, 5, 6]; // 0 = Monday

/// default, lowest, highest
const Map<String, (int, int, int)> kMrLimits = {
  'morning_hour': (8, 0, 23),
  'morning_minute': (0, 0, 59),
  'morning_late_hours': (6, 0, 23),
  'morning_top': (3, 1, 10),
};
const Map<String, bool> kMrSwitches = {
  'morning_enabled': true,
  'morning_phone': true,
  'morning_push_names': false,
  'morning_desktop': false,
  'morning_skip_empty': false,
};
const Duration _lateLeast = Duration(minutes: 10); // "only on time" still allows for a busy moment
const int _namesKept = 20;
const int _jokes = 5;

class MrGame {
  const MrGame(this.name, this.minutes, [this.unlocked]);
  final String name;
  final double minutes;
  final int? unlocked; // null = not asked yet, which is not the same as 0
}

/// What the program knows at this moment. [games] is null until the library is there.
class MrNow {
  const MrNow({this.games, this.running = 0, this.unlocking = 0, this.waiting = 0, this.claimed = const {}});
  final Map<int, MrGame>? games;
  final int running;
  final int unlocking;
  final int waiting;
  final Set<String> claimed; // everything ever claimed: "a<AppID>" / "s<SubID>"

  MrNow withClaimed(Set<String> value) =>
      MrNow(games: games, running: running, unlocking: unlocking, waiting: waiting, claimed: value);
}

class MrReport {
  const MrReport({
    required this.since,
    required this.until,
    this.minutes = 0,
    this.played = 0,
    this.top = const [],
    this.totalMinutes = 0,
    this.library = true,
    this.free = 0,
    this.freeNames = const [],
    this.unlocked = 0,
    this.errors = const {},
    this.errorGames = const [],
    this.running = 0,
    this.unlocking = 0,
    this.waiting = 0,
  });

  final double since;
  final double until;
  final double minutes;
  final int played;
  final List<(String, double)> top;
  final double totalMinutes;
  final bool library; // false: the library could not be read, hours are unknown
  final int free;
  final List<String> freeNames;
  final int unlocked;
  final Map<String, int> errors;
  final List<String> errorGames;
  final int running;
  final int unlocking;
  final int waiting;

  bool get empty => minutes < 1 && free == 0 && unlocked == 0 && errors.isEmpty;

  /// The last report out of the file.
  static MrReport? from(Object? raw) {
    if (raw is! Map || _number(raw['until']) <= 0) return null;
    int whole(String key) => _number(raw[key]).toInt();
    final top = raw['top'];
    return MrReport(
      since: _number(raw['since']),
      until: _number(raw['until']),
      minutes: _number(raw['minutes']),
      played: whole('played'),
      top: [
        if (top is List)
          for (final r in top)
            if (r is List && r.length == 2) ('${r[0]}', _number(r[1])),
      ],
      totalMinutes: _number(raw['total_minutes']),
      library: raw['library'] != false,
      free: whole('free'),
      freeNames: _names(raw['free_names']),
      unlocked: whole('unlocked'),
      errors: _errors(raw['errors']),
      errorGames: _names(raw['error_games']),
      running: whole('running'),
      unlocking: whole('unlocking'),
      waiting: whole('waiting'),
    );
  }

  Map<String, dynamic> toJson() => {
        'since': since,
        'until': until,
        'minutes': minutes,
        'played': played,
        'top': [
          for (final (name, m) in top) [name, m],
        ],
        'total_minutes': totalMinutes,
        'library': library,
        'free': free,
        'free_names': freeNames,
        'unlocked': unlocked,
        'errors': errors,
        'error_games': errorGames,
        'running': running,
        'unlocking': unlocking,
        'waiting': waiting,
      };
}

// -- options -----------------------------------------------------------------
class MrOptions {
  const MrOptions._(this._values);

  factory MrOptions.fromConfig(Map<String, dynamic> raw) {
    final days = raw['morning_days'], parts = raw['morning_parts'];
    return MrOptions._({
      for (final e in kMrSwitches.entries) e.key: raw[e.key] is bool ? raw[e.key] : e.value,
      for (final e in kMrLimits.entries) e.key: _limit(raw[e.key], e.value),
      'morning_days': days is List ? [for (final d in kMrDays) if (days.contains(d)) d] : kMrDays,
      'morning_parts': parts is List ? [for (final p in kMrParts) if (parts.contains(p)) p] : kMrParts,
    });
  }

  static final MrOptions defaults = MrOptions.fromConfig(const {});
  final Map<String, dynamic> _values;

  static int _limit(Object? value, (int, int, int) limits) {
    final v = value is num ? value : num.tryParse('$value'.trim());
    return v == null || !v.isFinite ? limits.$1 : v.toInt().clamp(limits.$2, limits.$3);
  }

  List<int> get days => (_values['morning_days'] as List).cast<int>();
  List<String> get parts => (_values['morning_parts'] as List).cast<String>();
  bool on(String key) => _values[key] as bool;
  int number(String key) => _values[key] as int;
  Map<String, dynamic> toConfig() => {..._values};
  MrOptions patched(Map<String, dynamic> patch) => MrOptions.fromConfig({..._values, ...patch});

  DateTime _at(DateTime day, [int ahead = 0]) =>
      DateTime(day.year, day.month, day.day + ahead, number('morning_hour'), number('morning_minute'));

  /// [sent] = the day of the last report. A PC that was asleep may be late, but not endlessly.
  bool isDue(DateTime now, [String sent = '']) {
    if (!on('morning_enabled') || !days.contains(now.weekday - 1) || mrDay(now) == sent) return false;
    final late = now.difference(_at(now)), most = Duration(hours: number('morning_late_hours'));
    return !late.isNegative && late <= (most > _lateLeast ? most : _lateLeast);
  }

  /// When the next report is planned, null = never.
  DateTime? next(DateTime now, [String sent = '']) {
    if (!on('morning_enabled')) return null;
    for (var ahead = 0; ahead < 8; ahead++) {
      final at = _at(now, ahead);
      if (days.contains(at.weekday - 1) && mrDay(at) != sent && (at.isAfter(now) || isDue(now, sent))) return at;
    }
    return null;
  }
}

String mrDay(DateTime t) => mrStamp(t).substring(0, 10);

/// "2026-12-23 08:00"
String mrStamp(DateTime t) {
  String two(int n) => '$n'.padLeft(2, '0');
  return '${'${t.year}'.padLeft(4, '0')}-${two(t.month)}-${two(t.day)} ${two(t.hour)}:${two(t.minute)}';
}

// -- numbers -------------------------------------------------------------------
double _number(Object? value) => value is num && value.isFinite ? value.toDouble() : 0;
double _round(double v) => (v * 10).round() / 10;

Map<int, double> _numbers(Object? raw) => {
      if (raw is Map)
        for (final e in raw.entries)
          if (int.tryParse('${e.key}') case final id?) id: _number(e.value),
    };

List<String> _names(Object? raw) => [if (raw is List) ...raw.take(_namesKept).map((x) => '$x')];

Map<String, int> _errors(Object? raw) => {
      if (raw is Map)
        for (final k in Problems.kinds)
          if (_number(raw[k]) > 0) k: _number(raw[k]).toInt(),
    };

/// Keeps the picture of the last report and the errors since then, one page per account.
class MrDiary {
  MrDiary(this.dataDir, {this.clock = DateTime.now});

  final String Function() dataDir;
  final DateTime Function() clock;

  String get _path => '${dataDir()}${Platform.pathSeparator}$kMrStateFile';
  double _stamp() => clock().millisecondsSinceEpoch / 1000;

  Future<Map<String, dynamic>> _accounts() async {
    final raw = await SafeStore.readJson(_path, fallback: const {}, expect: (v) => v is Map);
    final accounts = raw is Map ? raw['accounts'] : null;
    return {
      if (accounts is Map)
        for (final e in accounts.entries)
          if (e.value is Map) '${e.key}': (e.value as Map).cast<String, dynamic>(),
    };
  }

  Future<Map<String, dynamic>> page(String account) async =>
      {...?(await _accounts())[account] as Map<String, dynamic>?};

  Future<void> _write(String account, Map<String, dynamic> page) async =>
      SafeStore.atomicWriteJson(_path, {'accounts': {...await _accounts(), account: page}});

  /// Every few minutes: learn games that are new here and keep the errors.
  ///
  /// A game that shows up in between begins with the hours it has at that moment, else its old hours
  /// would be sold as last night's work.
  Future<void> follow(String account, MrNow now, [List<(String, String)> found = const []]) async {
    var page = await this.page(account), changed = false;
    final stamp = _stamp(), since = _number(page['since']);
    if (since <= 0 || since > stamp) {
      // first time, or the clock was put back
      page = {'since': stamp, 'sent': page['sent'] ?? '', 'report': page['report']};
      changed = true;
    }
    final games = now.games;
    if (games != null) {
      final minutes = _numbers(page['minutes']), unlocked = _numbers(page['unlocked']);
      final before = minutes.length + unlocked.length;
      for (final MapEntry(key: id, value: g) in games.entries) {
        minutes.putIfAbsent(id, () => _round(g.minutes));
        if (g.unlocked != null) unlocked.putIfAbsent(id, () => g.unlocked!.toDouble());
      }
      if (minutes.length + unlocked.length > before) {
        page['minutes'] = _keyed(minutes);
        page['unlocked'] = _keyed(unlocked);
        changed = true;
      }
    }
    if (page['claimed'] is! List) {
      page['claimed'] = now.claimed.toList()..sort();
      changed = true;
    }
    for (final (kind, name) in found) {
      final errors = page['errors'] = {..._errors(page['errors'])};
      errors[kind] = (errors[kind] ?? 0) + 1;
      final names = _names(page['error_games']);
      if (kind == Problems.game && name.isNotEmpty && !names.contains(name)) names.add(name);
      page['error_games'] = _names(names);
      changed = true;
    }
    if (changed) await _write(account, page);
  }

  /// The report as of now; nothing is saved. null = there is no picture to compare with yet.
  Future<MrReport?> compare(String account, MrNow now) async {
    final page = await this.page(account), since = _number(page['since']), until = _stamp();
    if (since <= 0 || since > until) return null;
    final minutes = _numbers(page['minutes']), unlocked = _numbers(page['unlocked']);
    final games = now.games ?? const <int, MrGame>{};
    final gained = <int, double>{};
    var ach = 0, total = 0.0;
    for (final MapEntry(key: id, value: g) in games.entries) {
      total += g.minutes;
      final more = g.minutes - (minutes[id] ?? g.minutes);
      if (more >= 1) gained[id] = more;
      if (g.unlocked != null) ach += max(0, g.unlocked! - (unlocked[id] ?? g.unlocked!).toInt());
    }
    final old = page['claimed'];
    final claimed = old is List ? now.claimed.difference({for (final x in old) '$x'}) : const <String>{};
    final apps = claimed.where((c) => c.startsWith('a')).toList();
    final known = [
      for (final a in apps)
        if (games[int.tryParse(a.substring(1))] case final g?) g.name,
    ]..sort();
    final top = gained.keys.toList()
      ..sort((a, b) {
        final more = gained[b]!.compareTo(gained[a]!);
        return more != 0 ? more : games[a]!.name.toLowerCase().compareTo(games[b]!.name.toLowerCase());
      });
    return MrReport(
      since: since,
      until: until,
      minutes: _round(gained.values.fold(0.0, (a, b) => a + b)),
      played: gained.length,
      top: [for (final id in top.take(kMrLimits['morning_top']!.$3)) (games[id]!.name, _round(gained[id]!))],
      totalMinutes: _round(total),
      library: now.games != null,
      free: max(apps.length, claimed.length - apps.length),
      freeNames: _names(known),
      unlocked: ach,
      errors: _errors(page['errors']),
      errorGames: _names(page['error_games']),
      running: now.running,
      unlocking: now.unlocking,
      waiting: now.waiting,
    );
  }

  /// The report is out (or skipped): today is done and the next one starts from here.
  Future<void> close(String account, MrNow now, MrReport? report) async {
    final page = await this.page(account), games = now.games;
    await _write(account, {
      'since': games == null ? page['since'] ?? _stamp() : _stamp(),
      'sent': mrDay(clock()),
      'claimed': now.claimed.toList()..sort(),
      'errors': <String, int>{},
      'error_games': <String>[],
      if (games == null) ...{
        // without a library the old picture stays, the hours come tomorrow
        for (final k in const ['minutes', 'unlocked'])
          if (page.containsKey(k)) k: page[k],
      } else ...{
        'minutes': _keyed({for (final e in games.entries) e.key: _round(e.value.minutes)}),
        'unlocked': _keyed({
          for (final e in _numbers(page['unlocked']).entries)
            if (games.containsKey(e.key)) e.key: e.value,
          for (final e in games.entries)
            if (e.value.unlocked != null) e.key: e.value.unlocked!.toDouble(),
        }),
      },
      'report': report?.toJson() ?? page['report'],
    });
  }

  Future<void> skipToday(String account) async => _write(account, {...await page(account), 'sent': mrDay(clock())});

  static Map<String, num> _keyed(Map<int, double> values) =>
      {for (final e in values.entries) '${e.key}': e.value == e.value.roundToDouble() ? e.value.toInt() : e.value};
}

// -- text ------------------------------------------------------------------------
typedef MrText = String Function(String key, [Map<String, Object?> args]);

/// The report, one line per topic. [names] = false leaves every game name out.
List<String> mrLines(MrText t, MrReport r, MrOptions opts, String Function(num) format, {bool names = true}) {
  final parts = opts.parts, top = opts.number('morning_top');
  String hours(double minutes) => format(_round(minutes / 60));
  String some(List<String> items) => items.take(top).join(', ') + (items.length > top ? ' …' : '');
  final out = <String>[];
  if (parts.contains('hours')) {
    out.add('⏱ ${r.library ? t('mr_hours', {'hours': hours(r.minutes), 'games': format(r.played)}) : t('mr_no_library')}');
  }
  if (parts.contains('games') && names && r.top.isNotEmpty) {
    out.add('🎮 ${t('mr_games', {
          'names': [for (final (n, m) in r.top.take(top)) '$n (+${hours(m)} h)'].join(', '),
        })}');
  }
  if (parts.contains('free')) {
    final text = t('mr_free', {'count': format(r.free)});
    out.add('🎁 ${names && r.freeNames.isNotEmpty ? '$text (${some(r.freeNames)})' : text}');
  }
  if (parts.contains('ach') && (r.library || r.unlocked > 0)) {
    out.add('🏆 ${t('mr_ach', {'count': format(r.unlocked)})}');
  }
  if (parts.contains('errors')) {
    r.errors.forEach((kind, count) {
      final text = t('mr_err_$kind', {'count': format(count)});
      final more = kind == Problems.game && names ? some(r.errorGames) : '';
      out.add('⚠ ${more.isEmpty ? text : '$text ($more)'}');
    });
    if (r.errors.isEmpty) out.add('✅ ${t('mr_no_errors')}');
  }
  if (parts.contains('now')) {
    out.add(r.running + r.unlocking > 0
        ? '▶ ${t('mr_now', {'running': format(r.running + r.unlocking), 'waiting': format(r.waiting)})}'
        : '⏸ ${t('mr_now_nothing')}');
  }
  if (parts.contains('total') && r.library) {
    out.add('Σ ${t('mr_total', {'hours': format((r.totalMinutes / 60).round())})}');
  }
  if (parts.contains('joke') && r.library) {
    final d = DateTime.fromMillisecondsSinceEpoch((r.until * 1000).round());
    // the number Python's date.toordinal() gives, so both programs tell the same joke on one day
    final day = DateTime.utc(d.year, d.month, d.day).millisecondsSinceEpoch ~/ Duration.millisecondsPerDay + 719163;
    final which = r.minutes < 1 ? 0 : 1 + day % (_jokes - 1);
    out.add('☕ ${t('mr_joke_$which', {'days': format(_round(r.minutes / 1440))})}');
  }
  return out;
}
