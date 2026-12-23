import 'dart:io';

import '../models.dart';
import 'ach_extras.dart';
import 'ach_schema.dart';
import 'beat_times.dart';
import 'config_store.dart';
import 'price_target.dart';
import 'protondb.dart';
import 'rank_hunter.dart';
import 'schedule.dart';
import 'stats_dashboard.dart';

/// What the phone shows when somebody taps a card (v4.4.8): statistics, one game, its achievements.
/// Contract: `docs/REMOTE_API.md`. Same answers as `src/steam_idle/remote_details.py`.
abstract class RemoteDetails {
  Future<Map<String, dynamic>> remoteDetails();

  /// `null` for a game that is not in the library.
  Future<Map<String, dynamic>?> remoteGame(int appid);
  Future<Map<String, dynamic>?> remoteAchievements(int appid);
}

double _round(double v, int digits) => double.parse(v.toStringAsFixed(digits));
double? _roundOr(double? v, int digits) => v == null ? null : _round(v, digits);
String _kind(PreviewGame g) => g.isFamily ? 'family' : (g.isFree ? 'free' : 'paid');

/// The `stats` part of `GET /api/v1/details`; `null` without a library.
Map<String, dynamic>? detailStats(
    List<PreviewGame> games, Map<int, StorePrice> store, Map<int, double> own, String priceSource) {
  if (games.isEmpty) return null;
  final source = PriceTarget.normalizeSource(priceSource);
  final st = StatsDashboard.compute(games, store, own, source);
  final kinds = <String, int>{};
  for (final g in games) {
    kinds[_kind(g)] = (kinds[_kind(g)] ?? 0) + 1;
  }
  final limits = {for (final b in StatsDashboard.buckets) b.$1: b};
  Map<String, dynamic> value(GameValue v) => {
        'appid': v.appid,
        'name': v.name,
        'hours': _round(v.hours, 2),
        'price': _round(v.price, 2),
        'per_hour': _roundOr(v.perHour, 4),
      };
  return {
    'games': st.total,
    'by_kind': kinds,
    'played': st.played,
    'unplayed': st.unplayed,
    'hours': _round(st.totalHours, 1),
    'avg_hours': _round(st.avgHours, 2),
    'median_hours': _round(st.medianHours, 2),
    'recent_hours': _round(games.fold(0.0, (sum, g) => sum + g.recentMinutes) / 60, 1),
    'buckets': [
      for (final (key, count) in st.buckets) {'key': key, 'from': limits[key]!.$2, 'to': limits[key]!.$3, 'count': count},
    ],
    'top': [
      for (final (appid, name, hours) in st.topPlayed) {'appid': appid, 'name': name, 'hours': _round(hours, 1)},
    ],
    'achievements': {
      'games': st.achGames,
      'unlocked': st.achUnlocked,
      'total': st.achTotal,
      'perfect': st.achPerfect,
      'started': st.achStarted,
      'percent': _round(st.achAvgPercent, 1),
    },
    'value': {
      'currency': st.currency,
      'source': source,
      'priced': st.priced,
      'regular': _round(st.valueRegular, 2),
      'current': _round(st.valueCurrent, 2),
      'lowest': st.lowestKnown > 0 ? _round(st.valueLowest, 2) : null,
      'chosen': _round(st.valueChosen, 2),
      'unplayed': _round(st.valueUnplayed, 2),
      'per_hour': _roundOr(st.perHour, 4),
      'at_goal': st.atGoal,
    },
    'closest': st.closest.map(value).toList(),
    'worst': st.worstValue.map(value).toList(),
  };
}

/// The `rank` part of `GET /api/v1/details`.
Map<String, dynamic>? detailRank(RankReport? r) => r == null
    ? null
    : {
        'total_hours': _round(r.total, 1),
        'title': rankTitleOf(r.total),
        'per_day': _round(r.pace.perDay, 1),
        'source': r.pace.source,
        'reached': r.reached,
        'limit': _roundOr(r.limit, 1),
        'steps': [
          for (final s in r.steps.take(12))
            {
              'hours': s.goal.hours,
              'name': s.goal.name,
              'place': s.goal.place,
              'missing': _round(s.missing, 1),
              'days': _roundOr(s.days, 2),
              'beyond': s.beyond,
            },
        ],
      };

/// The `schedule` part of `GET /api/v1/details`.
Map<String, dynamic> detailSchedule(bool enabled, List<ScheduleRule> rules, DateTime now) {
  final modes = <String, dynamic>{};
  for (final mode in enabled ? kScheduleModes : const <String>[]) {
    if (!scheduleHasRules(rules, mode)) continue;
    final change = scheduleNextChange(rules, mode, now);
    modes[mode] = {
      'allowed': scheduleIsAllowed(rules, mode, now),
      'next': change == null ? 0 : change.millisecondsSinceEpoch ~/ 1000,
    };
  }
  return {'enabled': enabled, 'rules': rules.length, 'modes': modes};
}

/// Answer of `GET /api/v1/game`. [row]: the same map the lists send; [runs]: mode -> its running job.
Map<String, dynamic> detailGame(PreviewGame g, Map<String, dynamic> row, Map<String, Map<String, dynamic>?> runs,
    {required Map<int, StorePrice> store,
    required Map<int, double> own,
    required Map<int, BeatTime> beat,
    required Map<int, double> ownBeat,
    required ProtonRating? proton,
    required AppConfig cfg}) {
  final hours = g.playtimeMinutes / 60;
  Map<String, dynamic> part(String mode, String hold) =>
      {...row, 'mode': mode, 'protected': g.achProtected, 'detail': '', 'counts': hold.isEmpty, 'run': runs[mode]};
  double? cash(int? cents) => cents == null ? null : cents / 100;

  Map<String, dynamic>? price;
  final entry = store[g.appid];
  if (entry != null || own.containsKey(g.appid)) {
    final e = entry ?? StorePrice(), chosen = PriceTarget.choosePrice(g.appid, entry, own, cfg.priceSource);
    price = {
      'currency': e.currency,
      'free': e.free,
      'regular': cash(e.regularCents),
      'current': cash(e.finalCents),
      'lowest': cash(e.lowestCents),
      'own': own[g.appid],
      'chosen': chosen,
      'per_hour': chosen == null || hours <= 0 ? null : _round(chosen / hours, 4),
      'target_hours': PriceTarget.targetHours(chosen, cfg.priceGoal, cfg.priceMaxHours),
    };
  }
  final time = beat[g.appid], known = time != null || ownBeat.containsKey(g.appid);
  return {
    'appid': g.appid,
    'name': g.name,
    'kind': _kind(g),
    'hours': _round(hours, 2),
    'recent_hours': _round(g.recentMinutes / 60, 2),
    'playtime': part('playtime', g.ptHold),
    'achievements': g.achTotal == 0
        ? null
        : {...part('achievements', g.achHold), 'state': runs['achievements'] == null ? 'queued' : 'running'},
    'price': price,
    'beat': !known
        ? null
        : {
            'main': time?.main,
            'extra': time?.extra,
            'full': time?.full,
            'own': ownBeat[g.appid],
            'chosen': BeatTimes.baseHours(g.appid, beat, ownBeat, cfg.beatOptions),
          },
    'proton': proton == null || proton.tier.isEmpty ? null : {'tier': proton.tier, 'reports': proton.reports},
  };
}

// -- the achievements of one game ----------------------------------------------------------------

/// Only the file name out of Steam's file is used, so nothing in it can lead the phone elsewhere.
String _icon(int appid, Object? file) {
  final name = '${file ?? ''}'.split('/').last;
  return name.toLowerCase().endsWith('.jpg') && !name.contains('%')
      ? 'https://cdn.cloudflare.steamstatic.com/steamcommunity/public/images/apps/$appid/$name'
      : '';
}

/// The achievements in the file `UserGameStatsSchema_<appid>.bin` that the Steam client keeps
/// ([kv]: the parsed file, keys in lower case).
List<Map<String, dynamic>> detailSchema(Map<String, dynamic> kv, int appid, String language) {
  String text(Object? block) => block is Map ? '${block[language] ?? block['english'] ?? ''}' : '${block ?? ''}';
  final root = kv['$appid'] ?? (kv.isEmpty ? null : kv.values.first);
  final stats = root is Map ? root['stats'] : null;
  final out = <Map<String, dynamic>>[];
  if (stats is! Map) return out;
  stats.forEach((statId, definition) {
    final bits = definition is Map ? definition['bits'] : null;
    if (bits is! Map) return;
    bits.forEach((bit, info) {
      if (info is! Map) return;
      final show = info['display'] is Map ? info['display'] as Map : const {};
      final raw = '${info['name'] ?? ''}', name = raw.isEmpty ? '${statId}_$bit' : raw, title = text(show['name']);
      out.add({
        'name': name,
        'display': title.isEmpty ? name : title,
        'desc': text(show['desc']),
        'hidden': '${show['hidden']}' == '1',
        'icon': _icon(appid, show['icon']),
        'icon_locked': _icon(appid, show['icon_gray']),
      });
    });
  });
  return out;
}

/// The same out of Steam's Web API, for a game this computer has no file of.
List<Map<String, dynamic>> detailWebSchema(Map<String, dynamic> payload, int appid) {
  final game = payload['game'], block = game is Map ? game['availableGameStats'] : null;
  final rows = block is Map ? block['achievements'] : null;
  return [
    for (final a in rows is List ? rows : const [])
      if (a is Map && '${a['name'] ?? ''}'.isNotEmpty)
        {
          'name': '${a['name']}',
          'display': '${a['displayName'] ?? ''}'.isEmpty ? '${a['name']}' : '${a['displayName']}',
          'desc': '${a['description'] ?? ''}',
          'hidden': '${a['hidden']}' == '1',
          'icon': _icon(appid, a['icon']),
          'icon_locked': _icon(appid, a['icongray']),
        },
  ];
}

/// Reads names, unlock times and worldwide rates, and remembers Steam's answers for half an hour.
class AchievementReader {
  AchievementReader({this.get = AchExtras.httpGet, double Function()? clock})
      : _clock = clock ?? (() => DateTime.now().millisecondsSinceEpoch / 1000);

  static const keepSeconds = 1800.0;
  static const keepEntries = 120;

  final ExtrasGet get;
  final double Function() _clock;
  final Map<String, (double, Object)> _kept = {};

  Future<T> _keep<T extends Object>(String key, Future<T> Function() ask) async {
    final now = _clock(), entry = _kept[key];
    if (entry != null && now >= entry.$1 && now - entry.$1 < keepSeconds) return entry.$2 as T;
    final value = await ask();
    _kept.remove(key);
    _kept[key] = (now, value);
    while (_kept.length > keepEntries) {
      _kept.remove(_kept.keys.first);
    }
    return value;
  }

  /// Answer of `GET /api/v1/achievements`. `error`: why the list is empty or lacks the unlocked ones.
  Future<Map<String, dynamic>> read(int appid,
      {required Directory? steam, required String steamId, required String apiKey, required String language}) async {
    final key = apiKey.trim();
    var error = '';
    var rows = <Map<String, dynamic>>[];
    if (steam != null) {
      try {
        final bytes = await AchSchema.schemaFile(steam, appid).readAsBytes();
        rows = detailSchema(AchSchema.parseKv(bytes), appid, language);
      } catch (_) {
        rows = []; // no file, or a broken one: Steam's Web API knows it too
      }
    }
    if (rows.isEmpty && key.isNotEmpty) {
      final url = Uri.https('api.steampowered.com', '/ISteamUserStats/GetSchemaForGame/v2/',
          {'key': key, 'appid': '$appid', 'l': language});
      try {
        rows = await _keep('schema $appid $language', () async => detailWebSchema(await get(url), appid));
      } on SourceError catch (e) {
        error = e.code;
      }
    }
    if (rows.isEmpty) return {'appid': appid, 'items': <Object>[], 'error': error.isEmpty ? 'no_data' : error};
    var times = AchExtras.readLocalTimes(steam, steamId, appid);
    if (times == null && key.isNotEmpty && steamId.isNotEmpty) {
      try {
        times = await _keep('own $appid $steamId', () => AchExtras.fetchOwnTimes(key, steamId, appid, get: get));
      } on SourceError catch (e) {
        error = e.code;
      }
    }
    var rates = const <String, double>{};
    try {
      rates = await _keep('rates $appid', () => AchExtras.fetchRates(appid, get: get));
    } on SourceError catch (_) {
      // the list is just as good without the worldwide rates
    }
    final known = times;
    final items = [
      for (final row in rows)
        {
          ...row,
          'unlocked': known?.containsKey(row['name']),
          'time': known?[row['name']] ?? 0,
          'percent': rates[row['name']],
        },
    ]..sort(_order);
    return {'appid': appid, 'error': known == null && error.isEmpty ? 'no_times' : error, 'items': items};
  }

  /// The newest unlocked ones first, then the open ones from easy to hard.
  static int _order(Map<String, dynamic> a, Map<String, dynamic> b) {
    int got(Map<String, dynamic> r) => r['unlocked'] == true ? 0 : 1;
    final byState = got(a).compareTo(got(b));
    if (byState != 0) return byState;
    final byTime = (b['time'] as int).compareTo(a['time'] as int);
    if (byTime != 0) return byTime;
    final byRate = ((b['percent'] ?? 0.0) as num).compareTo((a['percent'] ?? 0.0) as num);
    return byRate != 0 ? byRate : '${a['display']}'.toLowerCase().compareTo('${b['display']}'.toLowerCase());
  }
}
