import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'cache_dir.dart';
import 'cache_store.dart';

/// v4.3.3: ProtonDB ratings – how well does a Windows game run on Linux and the Steam Deck?
///
/// Same rules and cache as `protondb.py`. There is no list with all games, only one small answer per
/// game and no key. So one game at a time, with a pause, and only for games somebody wants to know
/// about: those a collection rule depends on, or the hits of a store search on request.
const List<String> kProtonTiers = [
  'native', 'platinum', 'gold', 'silver', 'bronze', 'borked', 'pending', 'none', // none = nobody has reported
];
const Map<String, int> kProtonRank = {'native': 6, 'platinum': 5, 'gold': 4, 'silver': 3, 'bronze': 2, 'borked': 1};
const Map<String, int> kProtonDefaults = {
  'proton_cache_days': 30, // ask again after this many days
  'proton_pause_ms': 300, // pause between two questions
};
const Map<String, (int, int)> kProtonLimits = {'proton_cache_days': (1, 365), 'proton_pause_ms': (100, 5000)};

/// ProtonDB did not answer (offline, busy, changed).
class ProtonError implements Exception {
  const ProtonError(this.message);
  final String message;
  @override
  String toString() => message;
}

class ProtonRating {
  const ProtonRating(this.tier, [this.reports = 0, this.fetched = 0]);
  final String tier;
  final int reports;
  final double fetched;

  int? get rank => kProtonRank[tier]; // null = no rating yet
}

/// Status code and body of an address.
typedef ProtonGet = Future<(int, String)> Function(Uri url);

class ProtonDb {
  ProtonDb._();

  static const cacheFile = 'protondb_cache.json';
  static const knownAppid = 620; // Portal 2 has thousands of reports: tells a moved address from "no reports"
  static const suspiciousMisses = 20;
  static const saveEvery = 25;
  static const maxFailures = 3;

  static Uri summaryUrl(int appid) => Uri.https('www.protondb.com', '/api/v1/reports/summaries/$appid.json');
  static String pageUrl(int appid) => 'https://www.protondb.com/app/$appid';

  static Map<String, int> normalize(Map<String, dynamic> raw) => {
        for (final e in kProtonDefaults.entries) e.key: _option(raw[e.key], e.value, kProtonLimits[e.key]!),
      };

  static int _option(Object? v, int def, (int, int) limit) {
    final n = v is num ? v : num.tryParse('$v');
    return n == null || !n.isFinite ? def : n.toInt().clamp(limit.$1, limit.$2);
  }

  // -- file -----------------------------------------------------------------------
  static Map<int, ProtonRating> loadCache(String dataDir) {
    final out = <int, ProtonRating>{};
    try {
      final raw = CacheStore.load(CacheDir.file(dataDir, cacheFile));
      final apps = raw is Map ? raw!['apps'] : null;
      if (apps is! Map) return out;
      apps.forEach((k, v) {
        final id = int.tryParse('$k');
        if (id == null || v is! Map || !kProtonTiers.contains(v['tier'])) return;
        out[id] = ProtonRating('${v['tier']}', v['n'] is num ? (v['n'] as num).toInt() : 0,
            v['t'] is num ? (v['t'] as num).toDouble() : 0);
      });
    } catch (_) {}
    return out;
  }

  static void saveCache(String dataDir, Map<int, ProtonRating> ratings) =>
      CacheStore.save(CacheDir.file(dataDir, cacheFile), {
        'version': 1,
        'apps': {
          for (final id in ratings.keys.toList()..sort())
            '$id': {
              'tier': ratings[id]!.tier,
              'n': ratings[id]!.reports,
              't': (ratings[id]!.fetched * 10).roundToDouble() / 10,
            },
        },
      });

  // -- questions ------------------------------------------------------------------
  static double now() => DateTime.now().millisecondsSinceEpoch / 1000;

  static Future<(int, String)> httpGet(Uri url) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(url);
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation');
      req.headers.set(HttpHeaders.acceptHeader, 'application/json');
      final resp = await req.close().timeout(const Duration(seconds: 20));
      return (resp.statusCode, await resp.transform(utf8.decoder).join().timeout(const Duration(seconds: 20)));
    } finally {
      client.close(force: true);
    }
  }

  static ProtonRating parse(Object? raw, double now) {
    final tier = raw is Map ? '${raw['tier'] ?? ''}'.toLowerCase() : '';
    if (tier.isEmpty) throw const ProtonError('unexpected answer');
    final total = (raw as Map)['total'];
    final reports = total is num ? total.toInt() : int.tryParse('$total') ?? 0;
    return ProtonRating(kProtonTiers.contains(tier) ? tier : 'pending', reports < 0 ? 0 : reports, now);
  }

  /// Ask for one game. Throws [ProtonError]; "no reports" is an answer.
  static Future<ProtonRating> fetch(int appid, {ProtonGet get = httpGet, required double at}) async {
    try {
      final (status, body) = await get(summaryUrl(appid));
      if (status == 404) return ProtonRating('none', 0, at);
      if (status != 200) throw ProtonError('HTTP $status');
      return parse(jsonDecode(body), at);
    } on ProtonError {
      rethrow;
    } catch (e) {
      throw ProtonError('${e.runtimeType}');
    }
  }

  /// Games never asked for or asked too long ago; the never asked ones first.
  static List<int> stale(Iterable<int> appids, Map<int, ProtonRating> ratings, num days, double now) {
    final ids = [for (final a in appids.toSet()) if (now - (ratings[a]?.fetched ?? -1e12) >= days * 86400) a];
    return [...ids.where((a) => !ratings.containsKey(a)), ...ids.where(ratings.containsKey)];
  }

  /// All cached ratings plus those that had to be asked for, and what went wrong ('' = nothing).
  /// An interrupted run keeps what it has. An old rating stays when the new question fails.
  static Future<(Map<int, ProtonRating>, String)> refresh(
      Iterable<int> appids, String dataDir, Map<String, int> options,
      {bool force = false,
      ProtonGet get = httpGet,
      double? at,
      Future<void> Function(Duration)? sleep,
      bool Function()? shouldStop,
      void Function(int done, int total)? onProgress}) async {
    final t = at ?? now(), wait = sleep ?? Future<void>.delayed;
    final ratings = loadCache(dataDir);
    final todo = stale(appids, ratings, force ? 0 : options['proton_cache_days']!, t);
    final fresh = <int, ProtonRating>{};
    var unsaved = 0, failures = 0, misses = 0, pos = 0;
    var checked = false;
    var error = '';
    void save() {
      try {
        saveCache(dataDir, {...loadCache(dataDir), ...fresh}); // another window may have saved meanwhile
      } catch (_) {} // the ratings still count for this session
    }

    while (pos < todo.length && !(shouldStop?.call() ?? false)) {
      try {
        final rating = await fetch(todo[pos], get: get, at: t);
        misses = rating.tier == 'none' ? misses + 1 : 0;
        if (misses >= suspiciousMisses && !checked) {
          checked = true;
          if ((await fetch(knownAppid, get: get, at: t)).tier == 'none') {
            fresh.removeWhere((_, r) => r.tier == 'none');
            error = 'address changed';
            break;
          }
        }
        failures = 0;
        error = '';
        fresh[todo[pos++]] = rating;
        onProgress?.call(pos, todo.length);
        if (++unsaved >= saveEvery) {
          save();
          unsaved = 0;
        }
        if (pos < todo.length) await wait(Duration(milliseconds: options['proton_pause_ms']!));
      } on ProtonError catch (e) {
        error = e.message;
        if (++failures >= maxFailures) break;
        await wait(Duration(seconds: 3 * failures));
      }
    }
    if (fresh.isNotEmpty) save();
    return ({...ratings, ...fresh}, error);
  }
}
