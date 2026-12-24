import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'ach_schema.dart';
import 'achievement_view.dart';
import 'cache_store.dart';
import 'unlock_pacing.dart' show UnlockPacing;

/// v4.0.8: quickest games to finish, guide search and unlocks per day.
///
/// Same rules as `src/steam_idle/ach_extras.py`; both are checked against
/// `tests/fixtures/shared/ach_extras.json`. No Flutter import in here.
const Map<String, Object> kExtrasDefaults = {
  'ach_fast_sort': 'effort',
  'ach_fast_max_open': 0, // 0 = any number
  'ach_fast_min_rate': 0.0, // hide games with a rarer open achievement (%)
  'ach_fast_min_progress': 0, // %
  'ach_fast_only_started': false,
  'ach_fast_hide_excluded': false,
  'ach_fast_hide_limited': false, // games that do not count on the profile
  'ach_fast_free_games': true,
  'ach_fast_relative': true,
  'ach_fast_overlap': 75, // % of the easier ones that come along with the hardest
  'ach_fast_rarity': 0.7, // how strongly rare ones weigh
  'ach_rates_days': 30,
  'ach_scan_parallel': 4,
  'ach_scan_delay_ms': 200,
  'ach_guide_site': 'steam',
  'ach_guide_custom': '',
  'ach_guide_words': '',
  'ach_guide_quotes': false,
  'ach_guide_order': 'trend',
  'ach_chart_span': 90,
  'ach_chart_group': 'day',
  'ach_chart_source': 'auto',
  'ach_chart_log': false,
  'ach_chart_total': false, // running total instead of single amounts
};

const Map<String, List<Object>> kExtrasChoices = {
  'ach_fast_sort': ['effort', 'rarest', 'open', 'progress', 'hours'],
  'ach_guide_site': ['steam', 'google', 'duckduckgo', 'bing', 'youtube', 'custom'],
  'ach_guide_order': ['trend', 'toprated', 'mostrecent'],
  'ach_chart_span': [30, 90, 365, 0], // days, 0 = everything
  'ach_chart_group': ['day', 'week', 'month', 'year'],
  'ach_chart_source': ['auto', 'web', 'local'],
};

const Map<String, (double, double)> kExtrasLimits = {
  'ach_fast_max_open': (0, 10000),
  'ach_fast_min_rate': (0, 100),
  'ach_fast_min_progress': (0, 99),
  'ach_fast_overlap': (0, 100),
  'ach_fast_rarity': (0.1, 3),
  'ach_rates_days': (1, 365),
  'ach_scan_parallel': (1, 12),
  'ach_scan_delay_ms': (0, 10000),
};

const String kExtrasCacheFile = 'ach_extras_cache.json';
const List<String> kExtrasLevels = ['very_easy', 'easy', 'medium', 'hard', 'very_hard'];
const List<double> _levelFrom = [50, 25, 10, 2]; // rarest open achievement, % of those who play
const double _minRate = 0.1; // Steam rounds rarer ones to 0
const int kExtrasGiveUpAfter = 8; // so many failures in a row end a scan

/// What the rules need to know about a game.
class ExtrasGame {
  const ExtrasGame(this.appid, this.name, this.unlocked, this.total, {this.isFree = false});
  final int appid, unlocked, total;
  final String name;
  final bool isFree;
}

/// [code]: no_data, private, throttled or network. Never contains the address (it holds the key).
class SourceError implements Exception {
  const SourceError(this.code);
  final String code;
  @override
  String toString() => 'SourceError($code)';
}

typedef ExtrasGet = Future<Map<String, dynamic>> Function(Uri url);

class OwnTimes {
  const OwnTimes(this.count, this.times, [this.readAt = 1]);
  final int count; // unlocked achievements the library showed when this was read
  final Map<String, int> times; // API name -> Unix time, 0 = Steam does not know when
  final double readAt; // 0 = "Refresh" was pressed: ask again
}

/// Worldwide rates (for everybody) and own unlock times (kept apart per Steam account).
class ExtrasCache {
  ExtrasCache(this.path) {
    final raw = path == null ? null : CacheStore.load(path!);
    _entries(raw, 'rates').forEach((key, v) {
      final id = int.tryParse(key), t = v['t'], a = v['a'];
      if (id == null || t is! num || a is! Map || a.values.any((x) => x is! num)) return;
      rates[id] = (t.toDouble(), {for (final e in a.entries) '${e.key}': (e.value as num).toDouble()});
    });
    _entries(raw, 'own').forEach((key, v) {
      final at = key.indexOf('/');
      final n = v['n'], a = v['a'], t = v['t'] ?? 1;
      if (at < 0 || int.tryParse(key.substring(at + 1)) == null) return;
      if (n is! num || t is! num || a is! Map || a.values.any((x) => x is! num)) return;
      own[key] = OwnTimes(n.toInt(), {for (final e in a.entries) '${e.key}': (e.value as num).toInt()}, t.toDouble());
    });
  }

  String? path;
  final Map<int, (double, Map<String, double>)> rates = {};
  final Map<String, OwnTimes> own = {}; // "<SteamID64>/<appid>"
  bool _dirty = false;

  static Map<String, Map> _entries(Map<String, dynamic>? raw, String part) {
    final block = raw?[part];
    if (block is! Map) return const {};
    return {
      for (final e in block.entries)
        if (e.value is Map) '${e.key}': e.value as Map
    };
  }

  void putRates(int appid, Map<String, double> value, double now) {
    rates[appid] = (now, value);
    _dirty = true;
  }

  void putOwn(String sid, int appid, int count, Map<String, int> times, double now) {
    own['$sid/$appid'] = OwnTimes(count, times, now);
    _dirty = true;
  }

  bool ratesFresh(int appid, num days, double now) {
    final e = rates[appid];
    return e != null && now - e.$1 >= 0 && now - e.$1 < days * 86400;
  }

  Iterable<Map<String, int>> timesOf(String sid) =>
      own.entries.where((e) => e.key.startsWith('$sid/')).map((e) => e.value.times);

  /// Never write this object again: the cache was deleted or moved while a scan was running.
  void detach() => path = null;

  void save() {
    if (path == null || !_dirty) return;
    _dirty = false;
    CacheStore.save(path!, {
      'version': 1,
      'rates': {
        for (final e in rates.entries) '${e.key}': {'t': e.value.$1.toInt(), 'a': e.value.$2}
      },
      'own': {
        for (final e in own.entries) e.key: {'n': e.value.count, 't': e.value.readAt.toInt(), 'a': e.value.times}
      },
    });
  }
}

class ScanResult {
  int asked = 0;
  int failed = 0;
  String error = ''; // code of [SourceError] that ended the scan early
}

class FastCandidate {
  const FastCandidate(this.appid, this.name, this.unlocked, this.total, this.rarest, this.rarestPlayed, this.effort,
      this.level, this.exact, this.hours);
  final int appid, unlocked, total;
  final String name, level;
  final double rarest; // worldwide rate of the rarest open achievement, %
  final double rarestPlayed; // the same among those who play the game, %
  final double effort; // points, lower = quicker
  final bool exact; // false: which ones are open was guessed from the numbers
  final double? hours; // only when a playing time for the game is known

  int get open => total - unlocked;
  double get progress => total == 0 ? 0 : 100 * unlocked / total;
}

class UnlockHistory {
  List<(DateTime, int)> bars = []; // first day of the group, amount
  int total = 0; // inside the chosen span
  int everything = 0; // with a date, over all time
  int undated = 0;
  (DateTime, int)? best; // best single day of the span
  int activeDays = 0;
  int streak = 0; // days in a row up to today (or yesterday)
  int longest = 0;
}

class AchExtras {
  static double _d(Map<String, Object> o, String key) => (o[key]! as num).toDouble();
  static int _i(Map<String, Object> o, String key) => (o[key]! as num).toInt();
  static double _now() => DateTime.now().millisecondsSinceEpoch / 1000;

  /// Every option with a valid value; broken ones fall back to the default.
  static Map<String, Object> normalize(Map<String, dynamic> values) {
    final out = <String, Object>{};
    kExtrasDefaults.forEach((key, def) {
      final raw = values.containsKey(key) ? values[key] : def;
      final choices = kExtrasChoices[key];
      if (def is bool) {
        out[key] = raw is bool ? raw : def;
      } else if (choices != null) {
        out[key] = choices.contains(raw) ? raw as Object : def;
      } else if (def is String) {
        out[key] = '${raw ?? ''}'.trim();
      } else {
        var number = raw is num ? raw.toDouble() : double.tryParse('$raw'.trim()) ?? double.nan;
        if (!number.isFinite) number = (def as num).toDouble();
        final (lo, hi) = kExtrasLimits[key]!;
        number = number.clamp(lo, hi).toDouble();
        out[key] = def is int ? number.truncate() : number;
      }
    });
    return out;
  }

  // -- reading from Steam ----------------------------------------------------------------------

  /// The real way to Steam (also for the phone's list of achievements, v4.4.8).
  static const ExtrasGet httpGet = _httpGet;

  static Future<Map<String, dynamic>> _httpGet(Uri url) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(url);
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation');
      final resp = await req.close().timeout(const Duration(seconds: 20));
      final body =
          await resp.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 20));
      if (resp.statusCode != 200) {
        throw SourceError(const {400: 'no_data', 401: 'private', 403: 'private', 404: 'no_data', 429: 'throttled'}[
                resp.statusCode] ??
            'network');
      }
      final data = jsonDecode(body);
      return data is Map<String, dynamic> ? data : {};
    } on SourceError {
      rethrow;
    } catch (_) {
      throw const SourceError('network'); // the text of the error could contain the key
    } finally {
      client.close(force: true);
    }
  }

  /// Worldwide rates; empty when the game has none. Steam answers 403 for games without achievements.
  static Future<Map<String, double>> fetchRates(int appid, {ExtrasGet get = _httpGet}) async {
    try {
      return AchievementView.parseGlobalPercentages(await get(Uri.parse('${AchievementView.globalPercentUrl}$appid')));
    } on SourceError catch (e) {
      if (e.code == 'no_data' || e.code == 'private') return {};
      rethrow;
    }
  }

  static Future<Map<String, int>> fetchOwnTimes(String apiKey, String sid, int appid,
      {ExtrasGet get = _httpGet}) async {
    try {
      return UnlockPacing.parseFriendTimes(await get(Uri.https('api.steampowered.com',
          '/ISteamUserStats/GetPlayerAchievements/v1/', {'key': apiKey, 'steamid': sid, 'appid': '$appid'})));
    } on SourceError catch (e) {
      if (e.code == 'no_data') return {};
      rethrow;
    }
  }

  static int _int(Object? v) => v is int ? v : int.tryParse('$v') ?? 0;

  /// Unlock times from the two files the Steam client keeps per game; null: there are none.
  static Map<String, int>? readLocalTimes(Directory? steamDir, String sid, int appid) {
    final id = int.tryParse(sid);
    if (steamDir == null || id == null) return null;
    try {
      final schemaFile = AchSchema.schemaFile(steamDir, appid);
      final userFile = File('${schemaFile.parent.path}${Platform.pathSeparator}'
          'UserGameStats_${id - 76561197960265728}_$appid.bin');
      final schema = AchSchema.parseKv(schemaFile.readAsBytesSync());
      final root = schema['$appid'] ?? (schema.isEmpty ? null : schema.values.first);
      final stats = root is Map ? root['stats'] : null;
      final cache = AchSchema.parseKv(userFile.readAsBytesSync())['cache'];
      final out = <String, int>{};
      if (stats is! Map || cache is! Map) return out;
      stats.forEach((statId, def) {
        final bits = def is Map ? def['bits'] : null;
        final entry = cache['$statId'];
        if (bits is! Map || entry is! Map) return;
        final mask = _int(entry['data']) & 0xFFFFFFFF;
        final times = entry['achievementtimes'];
        bits.forEach((bit, info) {
          final n = int.tryParse('$bit');
          if (n == null || (mask >> n) & 1 == 0) return;
          final name = info is Map ? '${info['name'] ?? ''}' : '';
          out[name.isEmpty ? '${statId}_$bit' : name] = times is Map ? _int(times['$bit']) & 0xFFFFFFFF : 0;
        });
      });
      return out;
    } catch (_) {
      return null;
    }
  }

  /// `(game, ask for rates, ask for own times)` for every game with something missing.
  static List<(ExtrasGame, bool, bool)> openJobs(
      Iterable<ExtrasGame> games, ExtrasCache cache, String sid, Map<String, Object> o, double now,
      {bool ownPossible = true}) {
    final jobs = <(ExtrasGame, bool, bool)>[];
    for (final g in games) {
      if (g.total <= 0) continue;
      final rates = g.unlocked < g.total && !cache.ratesFresh(g.appid, _d(o, 'ach_rates_days'), now);
      final known = cache.own['$sid/${g.appid}'];
      final own = ownPossible &&
          sid.isNotEmpty &&
          g.unlocked > 0 &&
          (known == null || known.readAt == 0 || known.count != g.unlocked);
      if (rates || own) jobs.add((g, rates, own));
    }
    // started games first: they are the interesting ones and the list fills from the top
    double share(ExtrasGame g) => g.unlocked / g.total;
    jobs.sort((a, b) {
      final c = share(b.$1).compareTo(share(a.$1));
      return c != 0 ? c : a.$1.appid.compareTo(b.$1.appid);
    });
    return jobs;
  }

  /// Fills the cache. [stopped] is asked before every game.
  static Future<ScanResult> scan(Iterable<ExtrasGame> games, ExtrasCache cache, String sid, String apiKey,
      Directory? steamDir, Map<String, Object> o,
      {void Function(int done, int total)? progress,
      bool Function()? stopped,
      ExtrasGet get = _httpGet,
      Duration throttlePause = const Duration(seconds: 60)}) async {
    final source = o['ach_chart_source'];
    final web = source != 'local' && apiKey.isNotEmpty && sid.isNotEmpty;
    final jobs = openJobs(games, cache, sid, o, _now(), ownPossible: web || source != 'web');
    final result = ScanResult();
    var next = 0, done = 0, inARow = 0;
    var givenUp = false;
    bool halt() => givenUp || (stopped?.call() ?? false);
    final saved = Stopwatch()..start();

    Future<T> ask<T>(Future<T> Function() fn) async {
      try {
        return await fn();
      } on SourceError catch (e) {
        if (e.code != 'throttled') rethrow;
        final end = DateTime.now().add(throttlePause);
        while (DateTime.now().isBefore(end)) {
          if (halt()) rethrow;
          final left = end.difference(DateTime.now());
          await Future<void>.delayed(left < const Duration(milliseconds: 500) ? left : const Duration(milliseconds: 500));
        }
      }
      return fn();
    }

    Future<Map<String, int>?> ownTimes(ExtrasGame g) async {
      if (!web) return readLocalTimes(steamDir, sid, g.appid);
      try {
        return await ask(() => fetchOwnTimes(apiKey, sid, g.appid, get: get));
      } on SourceError {
        final local = source == 'web' ? null : readLocalTimes(steamDir, sid, g.appid);
        if (local == null) rethrow;
        return local;
      }
    }

    Future<void> worker() async {
      while (next < jobs.length && !halt()) {
        final (g, rates, own) = jobs[next++];
        try {
          if (rates) cache.putRates(g.appid, await ask(() => fetchRates(g.appid, get: get)), _now());
          if (own) {
            final times = await ownTimes(g);
            if (times != null) cache.putOwn(sid, g.appid, g.unlocked, times, _now());
          }
          inARow = 0;
          result.asked++;
          // local files need no politeness, but the window needs a moment to breathe
          await Future<void>.delayed(Duration(milliseconds: rates || web ? _i(o, 'ach_scan_delay_ms') : 0));
        } on SourceError catch (e) {
          result.failed++;
          if (++inARow >= kExtrasGiveUpAfter && !givenUp) {
            result.error = e.code;
            givenUp = true;
          }
        }
        progress?.call(++done, jobs.length);
        if (saved.elapsed > const Duration(seconds: 45)) {
          cache.save();
          saved.reset();
        }
      }
    }

    progress?.call(0, jobs.length);
    try {
      await Future.wait([for (var i = 0; i < _i(o, 'ach_scan_parallel'); i++) worker()]);
    } finally {
      cache.save();
    }
    return result;
  }

  // -- quickest 100 % --------------------------------------------------------------------------

  /// Rates of the open achievements, common ones first, and whether they are known for sure.
  /// Without names the common ones count as unlocked: that is how nearly everybody plays.
  static (List<double>, bool) openRates(Map<String, double> rates, Iterable<String>? unlocked, int count, int total) {
    final names = unlocked?.toSet();
    int down(double a, double b) => b.compareTo(a);
    if (names != null && names.where(rates.containsKey).length == count) {
      return ([for (final e in rates.entries) if (!names.contains(e.key)) e.value]..sort(down), true);
    }
    final ordered = rates.values.toList()..sort(down);
    return (
      ordered.skip(math.min(count, math.max(0, ordered.length - 1))).take(math.max(1, total - count)).toList(),
      count == 0
    );
  }

  /// Points of one achievement that [share] % of the players have: 1 for "everybody has it".
  static double weight(double share, double rarity) =>
      math.pow(math.max(_minRate, math.min(share, 100)) / 100, -rarity).toDouble();

  static String levelOf(double share) {
    for (var i = 0; i < _levelFrom.length; i++) {
      if (share >= _levelFrom[i]) return kExtrasLevels[i];
    }
    return kExtrasLevels.last;
  }

  /// null: finished, no achievements, or no worldwide rates.
  static FastCandidate? rateGame(int appid, String name, int unlocked, int total, Map<String, double> rates,
      Iterable<String>? own, Map<String, Object> o, [double? hours]) {
    if (total <= 0 || unlocked >= total || rates.isEmpty) return null;
    final (left, exact) = openRates(rates, own, unlocked, total);
    if (left.isEmpty) return null;
    final base = o['ach_fast_relative'] == true ? math.max(rates.values.reduce(math.max), _minRate) : 100.0;
    double points(double rate) => weight(100 * rate / base, _d(o, 'ach_fast_rarity'));
    final open = left.map(points).toList();
    final hardest = open.reduce(math.max), sum = open.reduce((a, b) => a + b);
    final effort = hardest + (sum - hardest) * (1 - _d(o, 'ach_fast_overlap') / 100);
    final share = math.min(100.0, 100 * left.last / base);
    double? rest;
    if (hours != null && hours > 0) {
      rest = hours * math.min(1.0, sum / rates.values.map(points).reduce((a, b) => a + b));
    }
    return FastCandidate(appid, name, unlocked, total, left.last, share, effort, levelOf(share), exact, rest);
  }

  static int _compare(String sort, FastCandidate a, FastCandidate b) {
    int then(int c, int Function() next) => c != 0 ? c : next();
    int effort() => a.effort.compareTo(b.effort);
    return switch (sort) {
      'rarest' => b.rarestPlayed.compareTo(a.rarestPlayed),
      'open' => then(a.open.compareTo(b.open), effort),
      'progress' => then(b.progress.compareTo(a.progress), effort),
      'hours' => then((a.hours ?? double.infinity).compareTo(b.hours ?? double.infinity), effort),
      _ => effort(),
    };
  }

  /// The unfinished games, the quickest first. [hours]: how long a game takes to 100 %, if known.
  static List<FastCandidate> quickest(Iterable<ExtrasGame> games, ExtrasCache cache, String sid, Map<String, Object> o,
      {Iterable<int> excluded = const [], Iterable<int> limited = const [], Map<int, double> hours = const {}}) {
    final skip = {
      if (o['ach_fast_hide_excluded'] == true) ...excluded,
      if (o['ach_fast_hide_limited'] == true) ...limited,
    };
    final found = <FastCandidate>[];
    for (final g in games) {
      if (skip.contains(g.appid) || (g.isFree && o['ach_fast_free_games'] == false)) continue;
      if (o['ach_fast_only_started'] == true && g.unlocked <= 0) continue;
      final own = cache.own['$sid/${g.appid}']?.times.keys ?? (g.unlocked == 0 ? const <String>[] : null);
      final c = rateGame(
          g.appid, g.name, g.unlocked, g.total, cache.rates[g.appid]?.$2 ?? const {}, own, o, hours[g.appid]);
      if (c == null) continue;
      final most = _i(o, 'ach_fast_max_open');
      if ((most > 0 && c.open > most) ||
          c.rarest < _d(o, 'ach_fast_min_rate') ||
          c.progress < _d(o, 'ach_fast_min_progress')) {
        continue;
      }
      found.add(c);
    }
    final sort = '${o['ach_fast_sort']}';
    return found
      ..sort((a, b) {
        var c = _compare(sort, a, b);
        if (c == 0) c = a.name.toLowerCase().compareTo(b.name.toLowerCase());
        return c != 0 ? c : a.appid.compareTo(b.appid);
      });
  }

  // -- guides ----------------------------------------------------------------------------------

  static const Map<String, String> _search = {
    'google': 'https://www.google.com/search?q=',
    'duckduckgo': 'https://duckduckgo.com/?q=',
    'bing': 'https://www.bing.com/search?q=',
    'youtube': 'https://www.youtube.com/results?search_query=',
  };
  static const List<String> _fields = ['{query}', '{achievement}', '{game}', '{appid}'];

  static String _quote(String text) => Uri.encodeComponent(text).replaceAllMapped(
      RegExp(r"[!*'()]"), (m) => '%${m[0]!.codeUnitAt(0).toRadixString(16).toUpperCase()}');

  /// A web address that contains at least one of the placeholders.
  static bool customOk(String text) {
    final t = text.trim().toLowerCase();
    return (t.startsWith('https://') || t.startsWith('http://')) && _fields.any(text.contains);
  }

  /// Address of the search. The Steam guides belong to one game already, so its name is left out there.
  static String guideUrl(int appid, String game, String achievement, Map<String, Object> o) {
    final wanted = o['ach_guide_quotes'] == true && achievement.isNotEmpty ? '"$achievement"' : achievement;
    final words = '${o['ach_guide_words']}', site = '${o['ach_guide_site']}', custom = '${o['ach_guide_custom']}';
    String join(List<String> parts) => parts.where((s) => s.isNotEmpty).join(' ');
    final query = join([game, wanted, words]);
    if (site == 'custom' && customOk(custom)) {
      var url = custom.trim();
      final values = [query, achievement, game, '$appid'];
      for (var i = 0; i < _fields.length; i++) {
        url = url.replaceAll(_fields[i], _quote(values[i]));
      }
      return url;
    }
    if (_search.containsKey(site)) return _search[site]! + _quote(query);
    final text = join([wanted, words]);
    return 'https://steamcommunity.com/app/$appid/guides/?browsefilter=${o['ach_guide_order']}'
        '${text.isEmpty ? '&requiredtags%5B%5D=Achievements' : '&searchText=${_quote(text)}'}';
  }

  // -- unlocks per day (days are UTC midnights, so summer time cannot shift them) ----------------

  static DateTime dayOf(DateTime t) => DateTime.utc(t.year, t.month, t.day);

  static DateTime groupStart(DateTime day, String group) => switch (group) {
        'week' => day.subtract(Duration(days: day.weekday - 1)),
        'month' => DateTime.utc(day.year, day.month),
        'year' => DateTime.utc(day.year),
        _ => day,
      };

  static DateTime nextGroup(DateTime day, String group) => switch (group) {
        'week' => day.add(const Duration(days: 7)),
        'month' => DateTime.utc(day.year, day.month + 1),
        'year' => DateTime.utc(day.year + 1),
        _ => day.add(const Duration(days: 1)),
      };

  /// Bars without gaps, from the first day of the span (or the first unlock) to today.
  static UnlockHistory history(Map<DateTime, int> perDay, int undated, Map<String, Object> o, DateTime today) {
    final days = {
      for (final e in perDay.entries)
        if (e.value > 0 && !e.key.isAfter(today)) e.key: e.value
    };
    final h = UnlockHistory()
      ..undated = undated
      ..everything = days.values.fold(0, (a, b) => a + b);
    if (days.isEmpty) return h;
    final sorted = days.keys.toList()..sort();
    final span = _i(o, 'ach_chart_span'), group = '${o['ach_chart_group']}';
    final first = span > 0 ? today.subtract(Duration(days: span - 1)) : sorted.first;
    final amounts = <DateTime, int>{};
    for (final d in sorted) {
      if (d.isBefore(first)) continue;
      final n = days[d]!;
      h.total += n;
      h.activeDays++;
      if (h.best == null || n >= h.best!.$2) h.best = (d, n);
      amounts.update(groupStart(d, group), (v) => v + n, ifAbsent: () => n);
    }
    var running = h.everything - h.total;
    for (var at = groupStart(first, group); !at.isAfter(today); at = nextGroup(at, group)) {
      final n = amounts[at] ?? 0;
      running += n;
      h.bars.add((at, o['ach_chart_total'] == true ? running : n));
    }
    var run = 0;
    DateTime? before;
    for (final d in sorted) {
      run = before != null && d.difference(before).inDays == 1 ? run + 1 : 1;
      h.longest = math.max(h.longest, run);
      before = d;
    }
    if (today.difference(before!).inDays <= 1) h.streak = run;
    return h;
  }

  /// `({local day: unlocks}, unlocks without a date)`
  static (Map<DateTime, int>, int) countDays(Iterable<Map<String, int>> times) {
    final days = <DateTime, int>{};
    var undated = 0;
    for (final stamp in times.expand((t) => t.values)) {
      if (stamp <= 0 || stamp > 253402300799) {
        undated++;
        continue;
      }
      days.update(dayOf(DateTime.fromMillisecondsSinceEpoch(stamp * 1000)), (v) => v + 1, ifAbsent: () => 1);
    }
    return (days, undated);
  }

  /// Height of a bar, 0–1. [log]: one huge day does not flatten all the others.
  static double barShare(int amount, int peak, bool log) {
    if (amount <= 0 || peak <= 0) return 0;
    return log ? math.log(1 + amount) / math.log(1 + peak) : amount / peak;
  }
}
