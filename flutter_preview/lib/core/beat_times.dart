import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

import 'beat_times_texts.dart';
import 'cache_dir.dart';
import 'cache_store.dart';
import 'l10n.dart';
import 'price_target.dart';
import 'safe_store.dart';

/// Playthrough times as the idle target (v4.0.7): run each game as long as people need to finish it.
///
/// Same rules and files as `beat_times.py`. The times come from IGDB (official interface, the user's
/// own Twitch Client ID and Secret) and from own times, which always win. HowLongToBeat has no public
/// interface and turns programs away, so it is only opened in the browser, never read.
const Map<String, Object> kBeatDefaults = {
  'beat_kind': 'main', // main | extra | full
  'beat_next_best': true, // that time is unknown: take the closest other one
  'beat_factor': 100, // percent of the time
  'beat_extra_hours': 0.0, // added on top
  'beat_min_hours': 0.0,
  'beat_max_hours': 0.0, // 0 = no limit
  'beat_min_reports': 1, // ignore times that fewer players reported
  'beat_missing': 'skip', // games without a time: skip | fixed (the fixed target playtime)
  'beat_column': true, // show the times in the library
  'beat_cache_days': 30, // ask IGDB again after this many days
};
const Map<String, List<String>> kBeatChoices = {
  'beat_kind': ['main', 'extra', 'full'],
  'beat_missing': ['skip', 'fixed'],
};
const Map<String, (num, num)> kBeatLimits = {
  'beat_factor': (1, 1000),
  'beat_extra_hours': (0, 10000),
  'beat_min_hours': (0, 100000),
  'beat_max_hours': (0, 100000),
  'beat_min_reports': (1, 1000),
  'beat_cache_days': (1, 365),
};

/// Options that only change the display or the loading, not how long a game runs.
const Set<String> kBeatNoTarget = {'beat_column', 'beat_cache_days'};

/// Text of the playthrough time (same texts as the Python app); fills named placeholders.
String beatT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kBeatDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// [code]: `no_key`, `login` or `network`; [detail] never holds an address or a key.
class BeatError implements Exception {
  const BeatError(this.code, [this.detail = '']);
  final String code;
  final String detail;
  @override
  String toString() => detail.isEmpty ? code : detail;
}

/// Hours of one game; `null` = unknown. [fetched] is when IGDB was asked.
class BeatTime {
  const BeatTime({this.main, this.extra, this.full, this.reports = 0, this.fetched = 0});
  final double? main;
  final double? extra;
  final double? full;
  final int reports;
  final double fetched;

  double? of(String kind) => switch (kind) { 'main' => main, 'extra' => extra, _ => full };
  bool get known => main != null || extra != null || full != null;
}

class BeatResult {
  const BeatResult(this.targets, this.times, this.own, this.error);
  final Map<int, double?> targets;
  final Map<int, BeatTime> times;
  final Map<int, double> own;
  final String error; // a BeatError code; cached and own times count all the same
  int get known => targets.values.where((v) => v != null && v > 0).length;
}

/// POST that returns the decoded JSON answer; throws [BeatError].
typedef BeatPost = Future<Object?> Function(Uri url, String body, Map<String, String> headers);

class BeatTimes {
  BeatTimes._();

  static const cacheFile = 'beat_times.json';
  static const ownFile = 'own_times.json';
  static const keyPage = 'https://dev.twitch.tv/console/apps';
  static const _lookupPage = 'https://howlongtobeat.com/?q=';
  static const steamSource = 1; // external_game_source of Steam
  static const maxRows = 500; // IGDB's limit per answer
  static const idBatch = 200;
  static const pause = Duration(milliseconds: 300); // IGDB allows four questions per second
  static const _closest = {
    'main': ['extra', 'full'],
    'extra': ['main', 'full'],
    'full': ['extra', 'main'],
  };

  static String lookupUrl(String name) => _lookupPage + Uri.encodeComponent(name);

  // -- settings ---------------------------------------------------------------

  static Map<String, Object> normalize(Map<String, dynamic> raw) {
    final out = <String, Object>{};
    kBeatDefaults.forEach((key, def) {
      final v = raw[key];
      final limit = kBeatLimits[key];
      if (limit != null) {
        final n = v is num ? v : num.tryParse('$v');
        if (n == null || n.isNaN) {
          out[key] = def;
        } else {
          final c = n.clamp(limit.$1, limit.$2);
          out[key] = def is int ? c.toInt() : c.toDouble();
        }
      } else if (def is bool) {
        out[key] = v is bool ? v : def;
      } else {
        out[key] = kBeatChoices[key]!.contains(v) ? v as String : def;
      }
    });
    return out;
  }

  static num _n(Map<String, Object> o, String key) => o[key]! as num;

  // -- hours of one game --------------------------------------------------------

  static double? pick(BeatTime? entry, Map<String, Object> o) {
    if (entry == null || entry.reports < _n(o, 'beat_min_reports')) return null;
    final wanted = o['beat_kind']! as String;
    for (final kind in [wanted, if (o['beat_next_best'] == true) ..._closest[wanted]!]) {
      final h = entry.of(kind);
      if (h != null && h > 0) return h;
    }
    return null;
  }

  /// The plain playthrough time (what the library column shows), without factor and limits.
  static double? baseHours(int appid, Map<int, BeatTime> times, Map<int, double> own, Map<String, Object> o) =>
      own[appid] ?? pick(times[appid], o);

  static double? targetHours(double? base, Map<String, Object> o) {
    if (base == null || base <= 0) return null;
    var h = math.max(base * _n(o, 'beat_factor') / 100 + _n(o, 'beat_extra_hours'), _n(o, 'beat_min_hours').toDouble());
    final top = _n(o, 'beat_max_hours');
    if (top > 0) h = math.min(h, top.toDouble());
    return (h * 10000).roundToDouble() / 10000;
  }

  /// All stored 100 % times in hours, without asking anybody. For other features (quickest 100 %).
  /// Own times are left out: they do not say which of the three times they are.
  static Map<int, double> fullHours(String dataDir) => {
        for (final e in loadCache(dataDir).entries)
          if (e.value.full != null) e.key: e.value.full!,
      };

  // -- what the library column shows ----------------------------------------------

  static Map<int, double> _shown = const {};
  static Map<int, BeatTime> _known = const {};

  static void setShown(Map<int, double?> hours, [Map<int, BeatTime> times = const {}]) {
    _shown = {
      for (final e in hours.entries)
        if (e.value != null && e.value! > 0) e.key: e.value!,
    };
    _known = times;
  }

  static bool get anyShown => _shown.isNotEmpty;
  static double shown(int appid) => _shown[appid] ?? 0;
  static String text(double? hours) => hours != null && hours > 0 ? hours.toStringAsFixed(1) : '–';

  /// All three times of one game for the tooltip; '' = nothing known.
  static String tip(int appid) {
    final e = _known[appid];
    if (e == null || !e.known) return '';
    return '${beatT('beat_tip', {'main': text(e.main), 'extra': text(e.extra), 'full': text(e.full)})}\nIGDB.com';
  }

  // -- files ----------------------------------------------------------------------

  static double? _hours(Object? v) {
    final n = v is num ? v.toDouble() : double.tryParse('$v');
    return n != null && n > 0 && n < 1e6 ? n : null;
  }

  static Map<int, BeatTime> decodeCache(Object? raw) {
    final apps = raw is Map ? raw['apps'] : null;
    final out = <int, BeatTime>{};
    if (apps is! Map) return out;
    apps.forEach((k, v) {
      final id = int.tryParse('$k');
      if (id == null || v is! Map) return;
      out[id] = BeatTime(
        main: _hours(v['main']),
        extra: _hours(v['extra']),
        full: _hours(v['full']),
        reports: v['n'] is num ? (v['n'] as num).toInt() : 0,
        fetched: v['t'] is num ? (v['t'] as num).toDouble() : 0,
      );
    });
    return out;
  }

  static Map<String, Object?> encodeCache(Map<int, BeatTime> times) => {
        'version': 1,
        'apps': {
          for (final id in times.keys.toList()..sort())
            '$id': {
              'main': times[id]!.main,
              'extra': times[id]!.extra,
              'full': times[id]!.full,
              'n': times[id]!.reports,
              't': (times[id]!.fetched * 10).roundToDouble() / 10,
            },
        },
      };

  static Map<int, BeatTime> loadCache(String dataDir) {
    try {
      return decodeCache(CacheStore.load(CacheDir.file(dataDir, cacheFile)));
    } catch (_) {
      return {};
    }
  }

  static Future<Map<int, double>> loadOwn(String dataDir) async {
    final out = <int, double>{};
    try {
      // a damaged file falls back to its .bak copy, like in the Python app
      final raw = await SafeStore.readJson('$dataDir${Platform.pathSeparator}$ownFile', expect: (v) => v is Map);
      final apps = raw is Map ? raw['apps'] : null;
      if (apps is Map) {
        apps.forEach((k, v) {
          final id = int.tryParse('$k'), h = _hours(v);
          if (id != null && h != null) out[id] = h;
        });
      }
    } catch (_) {}
    return out;
  }

  static Future<void> saveOwn(String dataDir, Map<int, double> own) =>
      SafeStore.atomicWriteJson('$dataDir${Platform.pathSeparator}$ownFile', {
        'version': 1,
        'apps': {
          for (final id in own.keys.toList()..sort())
            if (own[id]! > 0) '$id': (own[id]! * 100).roundToDouble() / 100,
        },
      }, indent: ' ');

  /// `"12.5"`, `"12,5 h"`, `"12½ Hours"`, `"12h 30m"`, `"45 min"` or `"12:30"` -> hours.
  static double? parseHours(String value) {
    var raw = value.trim().toLowerCase();
    const {'½': '.5', '¼': '.25', '¾': '.75'}.forEach((sign, decimal) {
      raw = raw.replaceAllMapped(RegExp('(\\d*)\\s*$sign'), (m) => (m[1]!.isEmpty ? '0' : m[1]!) + decimal);
    });
    final clock = RegExp(r'^(\d+):([0-5]\d)$').firstMatch(raw);
    if (clock != null) return _hours(int.parse(clock[1]!) + int.parse(clock[2]!) / 60);
    const number = r'(\d+(?:[.,]\d+)?)', minutes = r'(\d+)\s*m(?:in(?:utes?|uten)?)?\.?';
    const unit = r'\s*(?:h|std|hours?|stunden?)\.?';
    for (final (pattern, hour, minute) in [
      ('$number(?:$unit)?', 1, 0),
      (minutes, 0, 1),
      ('$number$unit\\s*$minutes', 1, 2),
    ]) {
      final m = RegExp('^(?:$pattern)\$').firstMatch(raw);
      if (m == null) continue;
      final h = hour == 0 ? 0.0 : double.parse(m[hour]!.replaceAll(',', '.'));
      return _hours(h + (minute == 0 ? 0 : int.parse(m[minute]!)) / 60);
    }
    return null;
  }

  static (Map<int, double>, List<String>) parseCsv(String text, [Map<String, int> names = const {}]) =>
      PriceTarget.parseCsv(text, names, parseHours);

  // -- IGDB -------------------------------------------------------------------------

  static String _tokenFor = '';
  static String _token = '';
  static double _tokenUntil = 0;

  static void forgetToken() => _tokenFor = '';

  static double _now() => DateTime.now().millisecondsSinceEpoch / 1000;

  static Future<Object?> _post(Uri url, String body, Map<String, String> headers) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.postUrl(url);
      req.headers.set('User-Agent', 'SteamIdleAutomation');
      req.headers.set('Accept', 'application/json');
      headers.forEach(req.headers.set);
      req.add(utf8.encode(body));
      final resp = await req.close().timeout(const Duration(seconds: 30));
      final text = await resp.transform(utf8.decoder).join().timeout(const Duration(seconds: 30));
      if (resp.statusCode != 200) {
        final login = const [400, 401, 403].contains(resp.statusCode);
        throw BeatError(login ? 'login' : 'network', 'HTTP ${resp.statusCode}');
      }
      return jsonDecode(text);
    } on BeatError {
      rethrow;
    } catch (e) {
      throw BeatError('network', '${e.runtimeType}'); // not the message: it could hold the address
    } finally {
      client.close(force: true);
    }
  }

  /// Twitch hands out a token for about two months; it only stays in memory.
  static Future<String> accessToken(String clientId, String secret, {BeatPost? post, double? now}) async {
    final id = clientId.trim(), key = secret.trim();
    if (id.isEmpty || key.isEmpty) throw const BeatError('no_key');
    final t = now ?? _now();
    if (_tokenFor == '$id\n$key' && _tokenUntil > t) return _token;
    final answer = await (post ?? _post)(
      Uri.https('id.twitch.tv', '/oauth2/token'),
      Uri(queryParameters: {'client_id': id, 'client_secret': key, 'grant_type': 'client_credentials'}).query,
      const {'Content-Type': 'application/x-www-form-urlencoded'},
    );
    final value = answer is Map ? '${answer['access_token'] ?? ''}' : '';
    if (value.isEmpty) throw const BeatError('login', 'no token');
    final life = (answer as Map)['expires_in'];
    _tokenFor = '$id\n$key';
    _token = value;
    _tokenUntil = t + math.max(60.0, (life is num ? life.toDouble() : 0) - 300);
    return value;
  }

  static int _whole(Object? v) => v is num ? v.toInt() : int.tryParse('$v') ?? 0;

  /// Ask IGDB for these games; every asked AppID gets an entry (an empty one = IGDB has no time).
  /// [store] gets each finished batch, so an interrupted run keeps what it already has.
  static Future<Map<int, BeatTime>> fetchTimes(Iterable<int> appids, String clientId, String secret,
      {BeatPost? post, double? now, Duration wait = pause, void Function(Map<int, BeatTime>)? store}) async {
    final t = now ?? _now();
    final ids = appids.toSet().toList()..sort();
    final token = await accessToken(clientId, secret, post: post, now: t);

    Future<List<Map>> ask(String table, String query) async {
      final rows = <Map>[];
      while (true) {
        final answer = await (post ?? _post)(
          Uri.https('api.igdb.com', '/v4/$table'),
          '$query sort id asc; limit $maxRows; offset ${rows.length};',
          {'Client-ID': clientId.trim(), 'Authorization': 'Bearer $token', 'Content-Type': 'text/plain'},
        );
        if (answer is! List) throw const BeatError('network', 'unexpected answer');
        rows.addAll(answer.whereType<Map>());
        await Future<void>.delayed(wait);
        if (answer.length < maxRows) return rows;
      }
    }

    final out = <int, BeatTime>{};
    try {
      for (var i = 0; i < ids.length; i += idBatch) {
        final chunk = ids.sublist(i, math.min(i + idBatch, ids.length));
        final games = <int, Set<int>>{}; // IGDB game -> AppIDs
        final quoted = chunk.map((a) => '"$a"').join(',');
        for (final row in await ask(
            'external_games', 'fields game,uid; where external_game_source = $steamSource & uid = ($quoted);')) {
          final game = _whole(row['game']), appid = _whole(row['uid']);
          if (game > 0 && appid > 0) games.putIfAbsent(game, () => {}).add(appid);
        }
        final batch = {for (final a in chunk) a: BeatTime(fetched: t)};
        final wanted = games.keys.toList()..sort();
        for (var at = 0; at < wanted.length; at += maxRows) {
          final numbers = wanted.sublist(at, math.min(at + maxRows, wanted.length)).join(',');
          for (final row in await ask('game_time_to_beats',
              'fields game_id,hastily,normally,completely,count; where game_id = ($numbers);')) {
            final entry = BeatTime(
              main: _hours(_whole(row['hastily']) / 3600),
              extra: _hours(_whole(row['normally']) / 3600),
              full: _hours(_whole(row['completely']) / 3600),
              reports: math.max(1, _whole(row['count'])),
              fetched: t,
            );
            if (!entry.known) continue;
            for (final a in games[_whole(row['game_id'])] ?? const <int>{}) {
              // one AppID can hang on several entries (editions): the best known one counts
              if (batch.containsKey(a) && entry.reports > batch[a]!.reports) batch[a] = entry;
            }
          }
        }
        out.addAll(batch);
        store?.call(batch);
      }
    } on BeatError catch (e) {
      if (e.code == 'login') forgetToken();
      rethrow;
    }
    return out;
  }

  // -- all in one ---------------------------------------------------------------------

  /// Cached and own times, plus what IGDB has to be asked for. Never throws for a failed question.
  /// [show] false: these are not the games of the library, so its column stays as it is.
  static Future<BeatResult> refresh(Iterable<int> appids, String dataDir, Map<String, Object> options,
      {String clientId = '',
      String secret = '',
      bool force = false,
      bool show = true,
      BeatPost? post,
      double? now,
      Duration wait = pause,
      void Function(String)? log}) async {
    final t = now ?? _now();
    final ids = appids.toSet().toList()..sort();
    final times = loadCache(dataDir);
    final own = await loadOwn(dataDir);
    var error = '';
    final age = force ? 0.0 : _n(options, 'beat_cache_days') * 86400.0;
    final stale = [
      for (final a in ids)
        if (times[a] == null || t - times[a]!.fetched >= age) a,
    ];
    if (stale.isNotEmpty) {
      try {
        await fetchTimes(stale, clientId, secret, post: post, now: t, wait: wait, store: (batch) {
          times.addAll(batch);
          try {
            CacheStore.save(CacheDir.file(dataDir, cacheFile), encodeCache({...loadCache(dataDir), ...batch})); // another window may have saved
          } catch (e) {
            log?.call('[beat] cache not saved: $e');
          }
        });
      } on BeatError catch (e) {
        error = e.code;
        if (e.code != 'no_key') log?.call('[beat] IGDB: $e');
      }
    }
    final base = {for (final a in ids) a: baseHours(a, times, own, options)};
    if (!show) {
      // nothing to do
    } else if (options['beat_column'] == true) {
      setShown(base, times);
    } else {
      setShown(const {});
    }
    return BeatResult({for (final a in ids) a: targetHours(base[a], options)}, times, own, error);
  }

  static String status(BeatResult r) {
    final line = beatT('beat_loaded', {'known': r.known, 'total': r.targets.length, 'own': r.own.length});
    return r.error.isEmpty ? line : '$line ${beatT('beat_err_${r.error}')}';
  }
}
