/// Idle schedules (v3.8.1): when each function may run.
///
/// Same rules and config keys as the Python app (`src/steam_idle/schedule.py`):
/// a list of rules, each with weekdays, a time window, the functions it is for,
/// "allow" or "block", an optional date range and an optional
/// "games at the same time" limit.
///
/// Decision for a function at a moment `now`:
/// 1. only rules that are on, name the function and whose dates contain `now` count;
/// 2. inside a block rule the function must not run;
/// 3. with at least one allow rule it may only run inside one of them, otherwise always.
///
/// A window whose end is earlier than its start runs over midnight and belongs to
/// the weekday it starts on. Start = end means the whole day.
library;

const List<String> kScheduleModes = ['playtime', 'achievements', 'cards', 'free'];
const List<String> kScheduleActions = ['allow', 'block'];
const List<String> kScheduleOutside = ['pause', 'stop', 'ignore'];
const List<String> kSchedulePausable = ['playtime', 'achievements', 'cards'];
const List<int> kWeekdays = [0, 1, 2, 3, 4, 5, 6]; // Monday = 0 … Sunday = 6
const int kScheduleMaxRules = 50;
const Duration kScheduleCheckEvery = Duration(seconds: 15);

/// Templates offered in the UI (suggestions only; everything stays editable).
const Map<String, Map<String, Object>> kSchedulePresets = {
  'nights': {'action': 'allow', 'days': kWeekdays, 'start': '22:00', 'end': '08:00'},
  'workdays_daytime': {'action': 'allow', 'days': [0, 1, 2, 3, 4], 'start': '08:00', 'end': '17:00'},
  'weekend': {'action': 'allow', 'days': [5, 6], 'start': '00:00', 'end': '00:00'},
  'evening_block': {'action': 'block', 'days': kWeekdays, 'start': '18:00', 'end': '23:00'},
};

final RegExp _timeRe = RegExp(r'^\s*(\d{1,2})(?::(\d{2}))?\s*$');
final RegExp _dateRe = RegExp(r'^\s*(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{1,2}):(\d{2}))?\s*$');

/// '7' -> '07:00', '22:30' -> '22:30'; anything invalid -> [fallback].
String scheduleParseTime(Object? text, [String fallback = '00:00']) {
  final m = _timeRe.firstMatch('${text ?? ''}');
  if (m == null) return fallback;
  final h = int.parse(m.group(1)!);
  final mi = int.parse(m.group(2) ?? '0');
  if (h == 24 && mi == 0) return '24:00';
  if (h < 0 || h > 23 || mi < 0 || mi > 59) return fallback;
  return '${h.toString().padLeft(2, '0')}:${mi.toString().padLeft(2, '0')}';
}

int _minutes(String hhmm) {
  final p = hhmm.split(':');
  return int.parse(p[0]) * 60 + int.parse(p[1]);
}

/// '2026-12-22' or '2026-12-22 20:00' -> DateTime; invalid -> null.
DateTime? scheduleParseDate(Object? text, {bool endOfDay = false}) {
  final m = _dateRe.firstMatch('${text ?? ''}');
  if (m == null) return null;
  final y = int.parse(m.group(1)!), mo = int.parse(m.group(2)!), d = int.parse(m.group(3)!);
  if (mo < 1 || mo > 12 || d < 1 || d > 31) return null;
  final base = DateTime(y, mo, d);
  if (base.month != mo || base.day != d) return null; // e.g. 30 February
  if (m.group(4) != null) {
    final h = int.parse(m.group(4)!), mi = int.parse(m.group(5)!);
    if (h > 23 || mi > 59) return null;
    return DateTime(y, mo, d, h, mi);
  }
  return endOfDay ? DateTime(y, mo, d + 1) : base;
}

String _cleanDate(Object? text) {
  final m = _dateRe.firstMatch('${text ?? ''}');
  if (m == null || scheduleParseDate(text) == null) return '';
  var out = '${m.group(1)}-${m.group(2)}-${m.group(3)}';
  if (m.group(4) != null) out += ' ${m.group(4)!.padLeft(2, '0')}:${m.group(5)}';
  return out;
}

/// One rule. Immutable; [copyWith] for edits.
class ScheduleRule {
  const ScheduleRule({
    this.name = '',
    this.enabled = true,
    this.action = 'allow',
    this.days = kWeekdays,
    this.start = '22:00',
    this.end = '08:00',
    this.modes = const ['playtime'],
    this.dateFrom = '',
    this.dateUntil = '',
    this.maxParallel = 0,
  });

  final String name;
  final bool enabled;
  final String action;
  final List<int> days;
  final String start;
  final String end;
  final List<String> modes;
  final String dateFrom;
  final String dateUntil;
  final int maxParallel;

  bool get wholeDay => start == end;

  static ScheduleRule? fromJson(Object? raw) {
    if (raw is! Map) return null;
    final rawDays = raw['days'];
    final days = <int>{};
    if (rawDays is List) {
      for (final d in rawDays) {
        if (d is num && kWeekdays.contains(d.toInt())) days.add(d.toInt());
      }
    } else {
      days.addAll(kWeekdays);
    }
    final rawModes = raw['modes'];
    final modes = rawModes is List
        ? kScheduleModes.where(rawModes.contains).toList()
        : List<String>.of(kScheduleModes);
    var parallel = 0;
    final p = raw['max_parallel'];
    if (p is num) parallel = p.toInt().clamp(0, 32);
    final name = '${raw['name'] ?? ''}'.trim();
    return ScheduleRule(
      name: name.length > 60 ? name.substring(0, 60) : name,
      enabled: raw['enabled'] != false,
      action: kScheduleActions.contains(raw['action']) ? raw['action'] as String : 'allow',
      days: days.toList()..sort(),
      start: scheduleParseTime(raw['start']),
      end: scheduleParseTime(raw['end']),
      modes: modes,
      dateFrom: _cleanDate(raw['date_from']),
      dateUntil: _cleanDate(raw['date_until']),
      maxParallel: parallel,
    );
  }

  Map<String, Object> toJson() => {
        'action': action,
        'date_from': dateFrom,
        'date_until': dateUntil,
        'days': days,
        'enabled': enabled,
        'end': end,
        'max_parallel': maxParallel,
        'modes': modes,
        'name': name,
        'start': start,
      };

  ScheduleRule copyWith({
    String? name,
    bool? enabled,
    String? action,
    List<int>? days,
    String? start,
    String? end,
    List<String>? modes,
    String? dateFrom,
    String? dateUntil,
    int? maxParallel,
  }) =>
      ScheduleRule(
        name: name ?? this.name,
        enabled: enabled ?? this.enabled,
        action: action ?? this.action,
        days: days ?? this.days,
        start: start ?? this.start,
        end: end ?? this.end,
        modes: modes ?? this.modes,
        dateFrom: dateFrom ?? this.dateFrom,
        dateUntil: dateUntil ?? this.dateUntil,
        maxParallel: maxParallel ?? this.maxParallel,
      );
}

List<ScheduleRule> scheduleRulesFromJson(Object? raw) {
  if (raw is! List) return const [];
  final out = <ScheduleRule>[];
  for (final item in raw) {
    final r = ScheduleRule.fromJson(item);
    if (r != null) out.add(r);
    if (out.length >= kScheduleMaxRules) break;
  }
  return out;
}

/// What a function does outside its allowed time, and whether it starts by itself.
class ScheduleModeOption {
  const ScheduleModeOption({required this.outside, this.autoStart = false});
  final String outside;
  final bool autoStart;

  Map<String, Object> toJson() => {'auto_start': autoStart, 'outside': outside};
}

Map<String, ScheduleModeOption> scheduleDefaultModeOptions() => {
      for (final m in kScheduleModes)
        m: ScheduleModeOption(outside: kSchedulePausable.contains(m) ? 'pause' : 'stop'),
    };

Map<String, ScheduleModeOption> scheduleModeOptionsFromJson(Object? raw) {
  final out = scheduleDefaultModeOptions();
  if (raw is! Map) return out;
  for (final mode in kScheduleModes) {
    final item = raw[mode];
    if (item is! Map) continue;
    var outside = out[mode]!.outside;
    final o = item['outside'];
    if (o is String && kScheduleOutside.contains(o)) {
      outside = (o == 'pause' && !kSchedulePausable.contains(mode)) ? 'stop' : o;
    }
    out[mode] = ScheduleModeOption(outside: outside, autoStart: item['auto_start'] == true);
  }
  return out;
}

Map<String, Object> scheduleModeOptionsToJson(Map<String, ScheduleModeOption> opts) =>
    {for (final e in opts.entries) e.key: e.value.toJson()};

// -- evaluation ----------------------------------------------------------------
int _weekday(DateTime t) => t.weekday - 1; // Dart: Monday = 1

bool _dateOk(ScheduleRule r, DateTime now) {
  final from = scheduleParseDate(r.dateFrom);
  final until = scheduleParseDate(r.dateUntil, endOfDay: true);
  if (from != null && now.isBefore(from)) return false;
  if (until != null && !now.isBefore(until)) return false;
  return true;
}

/// True when the weekday/time window of [r] contains [now] (dates not checked).
bool scheduleWindowCovers(ScheduleRule r, DateTime now) {
  if (r.days.isEmpty) return false;
  final s = _minutes(r.start), e = _minutes(r.end);
  final minute = now.hour * 60 + now.minute;
  final today = _weekday(now);
  final yesterday = (today + 6) % 7;
  if (s == e || (s == 0 && e == 24 * 60)) return r.days.contains(today);
  if (s < e) return r.days.contains(today) && minute >= s && minute < e;
  if (minute >= s) return r.days.contains(today);
  return minute < e && r.days.contains(yesterday);
}

/// True when [r] counts and covers [now].
bool scheduleRuleActiveNow(ScheduleRule r, DateTime now) => _dateOk(r, now) && scheduleWindowCovers(r, now);

List<ScheduleRule> _counting(List<ScheduleRule> rules, String mode, DateTime now) =>
    rules.where((r) => r.enabled && r.modes.contains(mode) && _dateOk(r, now)).toList();

bool scheduleIsAllowed(List<ScheduleRule> rules, String mode, DateTime now) {
  final counting = _counting(rules, mode, now);
  if (counting.any((r) => r.action == 'block' && scheduleWindowCovers(r, now))) return false;
  final allows = counting.where((r) => r.action == 'allow').toList();
  if (allows.isEmpty) return true;
  return allows.any((r) => scheduleWindowCovers(r, now));
}

bool scheduleHasRules(List<ScheduleRule> rules, String mode) =>
    rules.any((r) => r.enabled && r.modes.contains(mode));

/// Smallest "games at the same time" of the allow rules covering [now]; 0 = no limit.
int scheduleParallelLimit(List<ScheduleRule> rules, String mode, DateTime now) {
  final limits = _counting(rules, mode, now)
      .where((r) => r.action == 'allow' && r.maxParallel > 0 && scheduleWindowCovers(r, now))
      .map((r) => r.maxParallel)
      .toList();
  if (limits.isEmpty) return 0;
  return limits.reduce((a, b) => a < b ? a : b);
}

/// When [scheduleIsAllowed] flips next (within [days]), or null.
DateTime? scheduleNextChange(List<ScheduleRule> rules, String mode, DateTime now, {int days = 8}) {
  now = DateTime(now.year, now.month, now.day, now.hour, now.minute);
  final current = scheduleIsAllowed(rules, mode, now);
  final times = <DateTime>{};
  for (final r in rules) {
    final f = scheduleParseDate(r.dateFrom);
    final u = scheduleParseDate(r.dateUntil, endOfDay: true);
    if (f != null) times.add(f);
    if (u != null) times.add(u);
    for (var off = -1; off <= days; off++) {
      final day = DateTime(now.year, now.month, now.day + off);
      times.add(day);
      for (final hm in [r.start, r.end]) {
        times.add(day.add(Duration(minutes: _minutes(hm))));
      }
    }
  }
  final sorted = times.where((t) => t.isAfter(now)).toList()..sort();
  for (final t in sorted) {
    if (scheduleIsAllowed(rules, mode, t) != current) return t;
  }
  return null;
}

/// One line for the rule list, e.g. "Mon–Fri · 22:00–08:00 · Playtime".
String scheduleDescribe(
  ScheduleRule r, {
  required List<String> dayNames,
  required Map<String, String> modeNames,
  required String everyDay,
  required String noDays,
  required String wholeDay,
  required String noModes,
  required String Function(int n) parallel,
}) {
  final String dayText;
  if (r.days.length == 7) {
    dayText = everyDay;
  } else if (r.days.isEmpty) {
    dayText = noDays;
  } else {
    final groups = <List<int>>[];
    for (final d in [...r.days]..sort()) {
      if (groups.isNotEmpty && d == groups.last.last + 1) {
        groups.last.add(d);
      } else {
        groups.add([d]);
      }
    }
    dayText = groups
        .expand((g) => g.length >= 3 ? ['${dayNames[g.first]}–${dayNames[g.last]}'] : g.map((d) => dayNames[d]))
        .join(', ');
  }
  final parts = <String>[
    dayText,
    r.wholeDay ? wholeDay : '${r.start}–${r.end}',
    r.modes.isEmpty ? noModes : r.modes.map((m) => modeNames[m] ?? m).join(', '),
  ];
  if (r.dateFrom.isNotEmpty || r.dateUntil.isNotEmpty) {
    parts.add('${r.dateFrom.isEmpty ? '…' : r.dateFrom} → ${r.dateUntil.isEmpty ? '…' : r.dateUntil}');
  }
  if (r.maxParallel > 0) parts.add(parallel(r.maxParallel));
  return parts.join(' · ');
}

/// Remembers each function's last state and reports what changed.
class ScheduleWatcher {
  final Map<String, bool> state = {};

  /// `[(mode, allowed)]` for every function whose state changed since the last call.
  /// The first call only sets the baseline unless [reportStart] is true.
  List<(String, bool)> check(List<ScheduleRule> rules, DateTime now, {bool reportStart = false}) {
    final out = <(String, bool)>[];
    for (final mode in kScheduleModes) {
      final allowed = scheduleIsAllowed(rules, mode, now);
      final before = state[mode];
      state[mode] = allowed;
      if (before == null && !reportStart) continue;
      if (before != allowed) out.add((mode, allowed));
    }
    return out;
  }

  void reset() => state.clear();
}
