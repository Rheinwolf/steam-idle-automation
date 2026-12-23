import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'safe_store.dart';

/// v4.3.8: total playtime, the real pace, and when the next goal is reached.
///
/// Same rules and same file as `src/steam_idle/rank_hunter.py`; both apps are checked against
/// `tests/fixtures/shared/rank_hunter.json`. No Flutter import in here.
const String kRankFile = 'rank_hunter.json';

const String kLadderUrl = 'https://steamladder.com/api/v1';

/// A condition of their API: a link to it on every page that shows its numbers.
const String kLadderSite = 'https://steamladder.com/';
const String kLadderKeyPage = 'https://steamladder.com/user/settings/api';

const Map<String, Object> kRankDefaults = {
  'rank_card': true,
  'rank_goal_mode': 'list',
  'rank_goals': '10000; 20000; 50000; 100000; 250000; 500000; 1000000',
  'rank_step_hours': 2000,
  'rank_step_rows': 5,
  'rank_clock': 'seconds',
  'rank_titles': true,
  'rank_pace': 'auto',
  'rank_window_days': 7,
  'rank_min_hours': 12, // so long a measurement has to be before "auto" trusts it
  'rank_history_days': 0, // 0 = keep everything
  'rank_count_free': true,
  'rank_count_apps': true, // only the Python app can tell programs apart
  'rank_count_family': false,
  'rank_ladder': false,
  'rank_ladder_area': 'country',
  'rank_ladder_hours': 24, // 0 = only with the button
  'rank_ladder_rows': 5,
};

const Map<String, List<String>> kRankChoices = {
  'rank_goal_mode': ['list', 'step'],
  'rank_clock': ['seconds', 'minutes', 'days'],
  'rank_pace': ['auto', 'measured', 'two_weeks', 'plan'],
  'rank_ladder_area': ['country', 'world'],
};

const Map<String, (int, int)> kRankLimits = {
  'rank_step_hours': (10, 1000000),
  'rank_step_rows': (1, 50),
  'rank_window_days': (1, 90),
  'rank_min_hours': (1, 168),
  'rank_history_days': (0, 3650),
  'rank_ladder_hours': (0, 720),
  'rank_ladder_rows': (1, 100),
};

/// From how many hours each title counts.
const List<int> kRankTitles = [0, 1000, 5000, 10000, 25000, 50000, 100000, 250000, 500000, 1000000];

const double _mostPerHour = 33; // Steam counts 32 games at once; more is a changed library, not playtime
const double _slackHours = 2; // Steam reports in lumps
const double _sampleSeconds = 3600;
const double _fineDays = 8; // older samples are thinned out to one a day
const double _speedDays = 20 / 24; // two answers have to be this far apart to tell a speed
const double _retrySeconds = 3600;
const double _pauseSeconds = 15; // between two looks with the button

double _nowSeconds() => DateTime.now().millisecondsSinceEpoch / 1000;

Map<String, Object> normalizeRank(Map<String, dynamic> values) {
  final out = <String, Object>{};
  kRankDefaults.forEach((key, fallback) {
    final raw = values[key];
    if (fallback is bool) {
      out[key] = raw is bool ? raw : fallback;
    } else if (kRankChoices[key] case final choices?) {
      out[key] = choices.contains(raw) ? raw as String : fallback;
    } else if (fallback is String) {
      out[key] = raw is String ? raw.trim() : fallback;
    } else {
      final n = raw is num ? raw.toDouble() : (raw is String ? double.tryParse(raw.trim()) : null);
      final (low, high) = kRankLimits[key]!;
      out[key] = (n == null || !n.isFinite ? fallback as int : n.toInt()).clamp(low, high);
    }
  });
  return out;
}

typedef RankSample = (double at, double hours);

class RankGoal {
  const RankGoal(this.hours, [this.name = '', this.place = 0, this.speed = 0]);
  final double hours, speed; // speed: hours a day this player gains
  final String name; // '' = just a number
  final int place; // > 0: this player's place on the ladder
}

class RankStep {
  const RankStep(this.goal, this.missing, this.days, this.beyond);
  final RankGoal goal;
  final double missing;
  final double? days; // null = never at this pace
  final bool beyond; // the games run out before
}

int _byHours(RankGoal a, RankGoal b) {
  final c = a.hours.compareTo(b.hours);
  return c != 0 ? c : a.name.toLowerCase().compareTo(b.name.toLowerCase());
}

final RegExp _apart = RegExp(r'[;\n]');
final RegExp _grouping = RegExp("[\\s.,'\u00a0\u202f]|h\$");

/// `"50k; Friend = 1.234.567"`: separated by ; or lines. Dots, commas and blanks group digits.
List<RankGoal> parseRankGoals(String text) {
  final found = <(String, double), RankGoal>{};
  for (final part in text.split(_apart)) {
    final at = part.lastIndexOf('=');
    final digits = part.substring(at + 1).trim().toLowerCase().replaceAll(_grouping, '');
    final m = RegExp(r'^([0-9]{1,9})(k?)$').firstMatch(digits);
    final hours = m == null ? 0 : int.parse(m[1]!) * (m[2]!.isEmpty ? 1 : 1000);
    if (hours <= 0 || hours >= 1000000000) continue;
    final goal = RankGoal(hours.toDouble(), at < 0 ? '' : part.substring(0, at).trim());
    found[(goal.name, goal.hours)] = goal;
  }
  return found.values.toList()..sort(_byHours);
}

bool rankGoalsOk(String text) =>
    text.split(_apart).where((p) => p.trim().isNotEmpty).every((p) => parseRankGoals(p).isNotEmpty);

/// The goals of the settings. In steps: the one just behind and the next ones ahead.
List<RankGoal> rankGoalsFor(double total, Map<String, Object> o) {
  final goals = parseRankGoals(o['rank_goals']! as String);
  if (o['rank_goal_mode'] != 'step') return goals;
  final step = o['rank_step_hours']! as int;
  final first = math.max(0.0, total) ~/ step;
  return [
    for (var n = math.max(1, first); n <= first + (o['rank_step_rows']! as int); n++) RankGoal((step * n).toDouble()),
    ...goals.where((g) => g.name.isNotEmpty),
  ]..sort(_byHours);
}

/// Index into [kRankTitles].
int rankTitleOf(double total) => math.max(0, kRankTitles.lastIndexWhere((h) => total >= h));

/// (days, hours, minutes, seconds), never shorter than it really is.
List<int> rankClock(double seconds) {
  final left = math.max(0, seconds.ceil());
  return [left ~/ 86400, left ~/ 3600 % 24, left ~/ 60 % 60, left % 60];
}

List<RankStep> rankSteps(double total, double perDay, Iterable<RankGoal> goals, [double? limit]) {
  final ahead = goals.where((g) => g.hours > total).toList()..sort(_byHours);
  return [
    for (final g in ahead)
      RankStep(g, g.hours - total, perDay > g.speed ? (g.hours - total) / (perDay - g.speed) : null,
          limit != null && g.hours > limit),
  ];
}

bool rankCounts({required bool isFree, required bool isFamily, required Map<String, Object> o}) =>
    isFamily ? o['rank_count_family'] == true : (!isFree || o['rank_count_free'] == true);

/// The target playtime with which these games together bring [missing] more hours.
double rankNeededTarget(List<double> hours, double missing) {
  if (missing <= 0 || hours.isEmpty) return 0;
  final level = [...hours]..sort();
  var left = missing;
  for (var i = 1; i < level.length; i++) {
    final step = (level[i] - level[i - 1]) * i;
    if (left <= step) return level[i - 1] + left / i;
    left -= step;
  }
  return level.last + left / level.length;
}

// -- pace --------------------------------------------------------------------------------------

class RankPace {
  const RankPace(this.perDay, this.source, [this.spanHours = 0]);
  final double perDay, spanHours;
  final String source; // measured, two_weeks or plan
}

/// (hours gained, hours measured). Steps bigger than Steam can count and smaller totals are no playtime.
(double, double) rankMeasure(List<RankSample> samples, double now, num days) {
  final kept = samples.where((s) => s.$1 >= now - days * 86400 && s.$1 <= now).toList()
    ..sort((a, b) => a.$1.compareTo(b.$1));
  var gained = 0.0;
  for (var i = 1; i < kept.length; i++) {
    final gain = kept[i].$2 - kept[i - 1].$2;
    if (gain > 0 && gain <= (kept[i].$1 - kept[i - 1].$1) / 3600 * _mostPerHour + _slackHours) gained += gain;
  }
  return (gained, kept.isEmpty ? 0 : (kept.last.$1 - kept.first.$1) / 3600);
}

/// [recentHours]: what Steam says was played in the last two weeks.
RankPace rankPace(List<RankSample> samples, double recentHours, int slots, Map<String, Object> o, double now) {
  final want = o['rank_pace'];
  final (gained, span) = rankMeasure(samples, now, o['rank_window_days']! as int);
  if (want == 'measured' || (want == 'auto' && span >= (o['rank_min_hours']! as int))) {
    return RankPace(span > 0 ? gained / span * 24 : 0, 'measured', span);
  }
  if (want == 'two_weeks' || (want == 'auto' && recentHours > 0)) return RankPace(recentHours / 14, 'two_weeks', 336);
  return RankPace(slots * 24, 'plan');
}

/// The samples with this one; `null` when the last one is too fresh.
List<RankSample>? rankAddSample(List<RankSample> samples, double now, double total, num keepDays) {
  final kept = samples.where((s) => s.$1 <= now).toList()..sort((a, b) => a.$1.compareTo(b.$1));
  if (kept.isNotEmpty && now - kept.last.$1 < _sampleSeconds) return null;
  final out = <RankSample>[];
  for (final s in kept) {
    if (keepDays > 0 && now - s.$1 > keepDays * 86400) continue;
    if (now - s.$1 > _fineDays * 86400 && out.isNotEmpty && out.last.$1 ~/ 86400 == s.$1 ~/ 86400) continue;
    out.add(s);
  }
  return [...out, (now.truncateToDouble(), (total * 100).round() / 100)];
}

// -- Steam Ladder ------------------------------------------------------------------------------

class LadderPlayer {
  const LadderPlayer(this.id, this.name, this.hours);
  final String id, name;
  final double hours;
}

class Ladder {
  const Ladder({
    this.at = 0,
    this.hours = 0,
    this.world = 0,
    this.region = 0,
    this.country = 0,
    this.code = '',
    this.area = 'country',
    this.players = const [],
    this.beforeAt = 0,
    this.before = const {},
  });

  final double at, hours, beforeAt; // hours: own playtime as the ladder knows it
  final int world, region, country;
  final String code, area;
  final List<LadderPlayer> players; // the best 100, best first
  final Map<String, double> before; // an older answer: tells how fast the others are

  /// The [rows] players right above, nearest first.
  List<RankGoal> goals(String ownId, double total, int rows) {
    final days = beforeAt > 0 ? (at - beforeAt) / 86400 : 0;
    final out = <RankGoal>[];
    for (var i = 0; i < players.length; i++) {
      final p = players[i];
      if (p.id == ownId || p.hours <= total) continue;
      final old = before[p.id];
      out.add(RankGoal(p.hours, p.name, i + 1, days > 0 && old != null ? math.max(0, p.hours - old) / days : 0));
    }
    out.sort((a, b) => a.hours != b.hours ? a.hours.compareTo(b.hours) : b.place.compareTo(a.place));
    return out.take(rows).toList();
  }

  Map<String, Object> toJson() => {
        'at': at.toInt(),
        'hours': hours,
        'world': world,
        'region': region,
        'country': country,
        'code': code,
        'area': area,
        'players': [for (final p in players) [p.id, p.name, p.hours]],
        'before_at': beforeAt.toInt(),
        'before': before,
      };

  static Ladder? fromJson(Object? raw) {
    if (raw is! Map) return null;
    try {
      return Ladder(
        at: (raw['at'] as num).toDouble(),
        hours: (raw['hours'] as num).toDouble(),
        world: (raw['world'] as num).toInt(),
        region: (raw['region'] as num).toInt(),
        country: (raw['country'] as num).toInt(),
        code: '${raw['code']}',
        area: '${raw['area']}',
        players: [
          for (final p in raw['players'] as List) LadderPlayer('${(p as List)[0]}', '${p[1]}', (p[2] as num).toDouble()),
        ],
        beforeAt: (raw['before_at'] as num).toDouble(),
        before: {for (final e in (raw['before'] as Map).entries) '${e.key}': (e.value as num).toDouble()},
      );
    } catch (_) {
      return null;
    }
  }
}

/// [code]: key, unknown, throttled or network.
class LadderError implements Exception {
  const LadderError(this.code);
  final String code;
  @override
  String toString() => 'LadderError($code)';
}

int _whole(Object? v) => v is num && v.isFinite && v > 0 ? v.toInt() : 0;
Map _map(Object? v) => v is Map ? v : const {};

Ladder parseLadder(Object? profile, Object? ladder, String area, double now, [Ladder? last]) {
  final p = _map(profile);
  final rank = _map(p['ladder_rank']), user = _map(p['steam_user']);
  final rows = _map(ladder)['ladder'];
  final players = <LadderPlayer>[];
  for (final row in rows is List ? rows : const []) {
    final who = _map(_map(row)['steam_user']);
    final minutes = _whole(_map(_map(_map(row)['steam_stats'])['games'])['total_playtime_min']);
    if (minutes > 0) players.add(LadderPlayer('${who['steam_id'] ?? ''}', '${who['steam_name'] ?? '?'}', minutes / 60));
  }
  players.sort((a, b) => b.hours.compareTo(a.hours));
  var beforeAt = 0.0;
  var before = <String, double>{};
  if (last != null && last.area == area) {
    if (now - last.at >= _speedDays * 86400) {
      beforeAt = last.at;
      before = {for (final x in last.players) x.id: x.hours};
    } else {
      beforeAt = last.beforeAt;
      before = {...last.before};
    }
  }
  final code = '${user['steam_country_code'] ?? ''}'.toUpperCase();
  return Ladder(
    at: now,
    hours: _whole(_map(_map(p['steam_stats'])['games'])['total_playtime_min']) / 60,
    world: _whole(rank['worldwide_playtime']),
    region: _whole(_map(rank['region'])['region_playtime']),
    country: _whole(_map(rank['country'])['country_playtime']),
    code: code.length > 2 ? code.substring(0, 2) : code,
    area: area,
    players: players,
    beforeAt: beforeAt,
    before: before,
  );
}

typedef LadderGet = Future<Object?> Function(String path, String key);

Future<Object?> _get(String path, String key) async {
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 20);
  try {
    final req = await client.getUrl(Uri.parse('$kLadderUrl$path'));
    req.followRedirects = false; // the key goes to Steam Ladder and nowhere else
    req.headers
      ..set('Authorization', 'Token $key')
      ..set('User-Agent', 'steam-idle-automation')
      ..set('Accept', 'application/json');
    final resp = await req.close().timeout(const Duration(seconds: 20));
    if (resp.statusCode != 200) {
      throw LadderError(switch (resp.statusCode) {
        401 || 403 => 'key',
        404 => 'unknown',
        429 => 'throttled',
        _ => 'network',
      });
    }
    return jsonDecode(await resp.transform(utf8.decoder).join().timeout(const Duration(seconds: 20)));
  } on LadderError {
    rethrow;
  } catch (_) {
    throw const LadderError('network');
  } finally {
    client.close(force: true);
  }
}

/// Two questions: the own profile, and the best 100 of the country or the world.
Future<Ladder> fetchLadder(String key, String steamId, String area,
    {Ladder? last, LadderGet get = _get, double? now}) async {
  if (!RegExp(r'^[!-~]{8,200}$').hasMatch(key)) throw const LadderError('key');
  if (!RegExp(r'^[0-9]{17}$').hasMatch(steamId)) throw const LadderError('unknown');
  final profile = await get('/profile/$steamId/', key);
  final code = '${_map(_map(profile)['steam_user'])['steam_country_code'] ?? ''}'.toLowerCase();
  final where = area == 'country' && RegExp(r'^[a-z]{2}$').hasMatch(code) ? '$code/' : '';
  final rows = await get('/ladder/playtime/$where', key);
  return parseLadder(profile, rows, where.isEmpty ? 'world' : area, now ?? _nowSeconds(), last);
}

// -- the file ----------------------------------------------------------------------------------

/// Samples and the last ladder answer, kept apart per Steam account. Both apps share the file.
class RankKeeper {
  RankKeeper(this._path);
  final String Function() _path;
  bool busy = false;
  String error = '';
  double _retryAt = 0, _askAt = 0; // the next look on its own, and with the button

  Future<Map<String, dynamic>> _read() async {
    final data = await SafeStore.readJson(_path(), fallback: const <String, dynamic>{}, expect: (v) => v is Map);
    return {...(data as Map? ?? const {}).map((k, v) => MapEntry('$k', v))};
  }

  Future<void> _change(String steamId, bool Function(Map<String, dynamic> account) change) =>
      SafeStore.withLock(_path(), () async {
        final data = await _read();
        final account = <String, dynamic>{..._map(data[steamId]).map((k, v) => MapEntry('$k', v))};
        if (!change(account)) return;
        data[steamId] = account;
        await SafeStore.atomicWriteJson(_path(), data);
      });

  static List<RankSample> _samples(Map account) => [
        for (final e in _map(account['samples']).entries)
          if (double.tryParse('${e.key}') case final at? when e.value is num) (at, (e.value as num).toDouble()),
      ]..sort((a, b) => a.$1.compareTo(b.$1));

  /// Samples and ladder of this account in one look.
  Future<(List<RankSample>, Ladder?)> load(String steamId) async {
    final account = _map((await _read())[steamId]);
    return (_samples(account), Ladder.fromJson(account['ladder']));
  }

  /// Remember the total, at most once an hour.
  Future<bool> note(String steamId, double total, int keepDays, [double? now]) async {
    if (steamId.isEmpty || total <= 0) return false;
    final at = now ?? _nowSeconds();
    if (rankAddSample((await load(steamId)).$1, at, total, keepDays) == null) return false;
    var written = false;
    await _change(steamId, (account) {
      final next = rankAddSample(_samples(account), at, total, keepDays);
      if (next == null) return false;
      account['samples'] = {for (final (t, h) in next) '${t.toInt()}': h};
      return written = true;
    });
    return written;
  }

  Future<void> saveLadder(String steamId, Ladder ladder) => _change(steamId, (account) {
        account['ladder'] = ladder.toJson();
        return true;
      });

  bool isDue(Ladder? last, String steamId, Map<String, Object> o, String key, [double? now]) {
    final at = now ?? _nowSeconds(), hours = o['rank_ladder_hours']! as int;
    if (o['rank_ladder'] != true || key.isEmpty || steamId.isEmpty || hours <= 0 || at < _retryAt) return false;
    return last == null || at - last.at >= hours * 3600;
  }

  bool get canAsk => !busy && _nowSeconds() >= _askAt;

  /// [error] says how it went.
  Future<void> fetch(String steamId, String area, String key, {LadderGet get = _get}) async {
    if (!canAsk) return;
    busy = true;
    _askAt = _nowSeconds() + _pauseSeconds;
    try {
      final last = (await load(steamId)).$2;
      await saveLadder(steamId, await fetchLadder(key, steamId, area, last: last, get: get));
      error = '';
    } catch (e) {
      error = e is LadderError ? e.code : 'network';
      _retryAt = _nowSeconds() + _retrySeconds;
      if (error == 'throttled') _askAt = _retryAt;
    } finally {
      busy = false;
    }
  }
}

// -- everything together -----------------------------------------------------------------------

class RankReport {
  const RankReport(this.total, this.pace, this.steps, this.reached, {this.limit, this.target = 0, this.ladder});
  final double total, reached, target; // reached: the last goal behind; target: needed for the next one beyond
  final RankPace pace;
  final List<RankStep> steps;
  final double? limit; // as far as the present games get
  final Ladder? ladder;

  RankStep? get next => steps.where((s) => s.goal.place == 0).firstOrNull;

  /// The countdown with the total of this very second; `null` = never at this pace.
  double? secondsTo(RankGoal goal, double total) {
    final gain = pace.perDay - goal.speed;
    return gain > 0 ? math.max(0, goal.hours - total) / gain * 86400 : null;
  }

  /// [openHours]: playtime of every game that a higher target would bring back into the queue.
  static RankReport of(double total, RankPace pace, Map<String, Object> o,
      {double? limit, List<double> openHours = const [], Ladder? ladder, String ownId = ''}) {
    final goals = rankGoalsFor(total, o);
    final shown = o['rank_ladder'] == true ? ladder : null;
    final steps = rankSteps(
        total, pace.perDay, [...goals, ...?shown?.goals(ownId, total, o['rank_ladder_rows']! as int)], limit);
    final first = steps.where((s) => s.beyond).firstOrNull;
    return RankReport(total, pace, steps, goals.where((g) => g.hours <= total).fold(0.0, (m, g) => math.max(m, g.hours)),
        limit: limit, target: first == null ? 0 : rankNeededTarget(openHours, first.missing), ladder: shown);
  }
}
