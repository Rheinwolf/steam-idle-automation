import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

/// Tripwire (v4.3.7): notices when Steam counts no playtime, or other hours than the app shows.
///
/// Same rules as `src/steam_idle/tripwire.py` (the reasons are explained there); both are checked
/// against `tests/fixtures/shared/tripwire.json`. Plain logic without timers.
const Map<String, Object> kTripDefaults = {
  'tripwire': true,
  'tripwire_stall': true,
  'tripwire_diff': true,
  'tripwire_learn': true,
  'tripwire_recovered': true,
  'tripwire_desktop': true,
  'tripwire_phone': true,
  'tripwire_minutes': 120,
  'tripwire_diff_hours': 3.0,
  'tripwire_check_minutes': 10,
  'tripwire_confirm': 3,
  'tripwire_repeat_hours': 24,
  'tripwire_action': 'notify',
  'tripwire_ignore': <int>[],
};

const Map<String, (num, num)> kTripLimits = {
  'tripwire_minutes': (30, 1440),
  'tripwire_diff_hours': (0.5, 100.0),
  'tripwire_check_minutes': (5, 120),
  'tripwire_confirm': (1, 20),
  'tripwire_repeat_hours': (0, 720),
};

const List<String> kTripActions = ['notify', 'restart'];

/// Every option with a valid value (unknown or broken ones fall back to the default).
Map<String, Object> normalizeTripwire(Map<String, dynamic> raw) {
  final out = <String, Object>{};
  kTripDefaults.forEach((key, fallback) {
    final value = raw[key];
    if (key == 'tripwire_ignore') {
      out[key] = parseTripIds(value);
    } else if (key == 'tripwire_action') {
      out[key] = kTripActions.contains(value) ? value as String : fallback;
    } else if (fallback is bool) {
      out[key] = value is bool ? value : fallback;
    } else {
      var n = value is num ? value.toDouble() : double.tryParse('$value'.trim()) ?? double.nan;
      if (!n.isFinite) n = (fallback as num).toDouble();
      final (low, high) = kTripLimits[key]!;
      n = n.clamp(low, high).toDouble();
      out[key] = fallback is int ? n.truncate() : n;
    }
  });
  return out;
}

List<int> parseTripIds(Object? value) {
  final parts = value is String ? value.split(RegExp(r'[;,\s]+')) : (value is List ? value : const []);
  return ({
    for (final x in parts)
      if (x is! bool && RegExp(r'^\d+$').hasMatch('$x'.trim())) int.parse('$x'.trim()),
  }..remove(0)).toList()
    ..sort();
}

/// [kind]: all | stall | diff | ok; [hours]: (app, Steam) per game.
class TripFinding {
  const TripFinding(this.kind, this.appids, {this.minutes = 0, this.hours = const []});

  final String kind;
  final List<int> appids;
  final int minutes;
  final List<(double, double)> hours;
}

class _TripGame {
  _TripGame(this.base);

  final double base; // Steam's number when it last moved
  double since = 0; // seconds the game has run since then
  int misses = 0;
}

class TripWatch {
  static const double maxLearned = 360, learnFactor = 1.5, caughtUp = 0.7, gapSeconds = 120;
  static const int lostAnswers = 2;

  double learned = 0;
  final Map<String, double> told = {}; // "stall:570" -> unix time of the last message
  final Map<int, _TripGame> _games = {};
  final Set<int> _ran = {};
  final Map<int, int> _over = {};
  double quiet = 0;
  int _lost = 0;

  /// Minutes without news that are still normal.
  double limit(Map<String, Object> o) {
    final wait = (o['tripwire_minutes']! as num).toDouble();
    return o['tripwire_learn'] == true ? math.max(wait, learned * learnFactor) : wait;
  }

  void restart() {
    quiet = 0;
    for (final g in _games.values) {
      g.since = 0;
      g.misses = 0;
    }
    _over.clear();
  }

  void tick(Iterable<int> running, double seconds) {
    final now = running.toSet();
    _ran.addAll(now);
    _games.removeWhere((id, _) => !now.contains(id));
    if (_games.isEmpty) quiet = 0;
    if (seconds > gapSeconds || seconds < 0) return restart();
    for (final g in _games.values) {
      g.since += seconds;
    }
    if (_games.isNotEmpty) quiet += seconds;
  }

  void noAnswer() {
    _lost++;
    for (final g in _games.values) {
      g.misses = 0;
    }
    if (_lost >= lostAnswers) restart();
  }

  /// [steam]: Steam's minutes, [shown]: hours in the app, [now]: unix time.
  List<TripFinding> answer(
      Iterable<int> running, Map<int, num> steam, Map<int, num> shown, Map<String, Object> o, double now,
      {bool tooLow = true}) {
    _lost = 0;
    final ignore = (o['tripwire_ignore']! as List).cast<int>().toSet();
    final run = [
      for (final a in running)
        if (steam.containsKey(a) && !ignore.contains(a)) a,
    ];
    final wait = limit(o) * 60, late = quiet >= wait;
    final moved = _moved(run, steam);
    if (moved.isNotEmpty && late) {
      for (final a in run.toSet().difference(moved.toSet())) {
        _games[a]!
          ..since = 0
          ..misses = 0;
      }
    }
    final out = <TripFinding>[];
    final confirm = o['tripwire_confirm']! as int;
    final stalled = <int>[];
    for (final a in run) {
      final g = _games[a]!;
      g.misses = g.since >= wait ? g.misses + 1 : 0;
      if (g.misses >= confirm) stalled.add(a);
    }
    if (o['tripwire_stall'] == true) {
      var back = [
        for (final a in moved)
          if (told.remove('stall:$a') != null) a,
      ];
      if (moved.isNotEmpty && told.remove('all') != null) back = moved;
      if (back.isNotEmpty) out.add(TripFinding('ok', back));
      if (stalled.isNotEmpty && run.length > 1 && quiet >= wait) {
        if (_news(['all'], o, now).isNotEmpty) out.add(TripFinding('all', run, minutes: quiet ~/ 60));
      } else if (stalled.isNotEmpty) {
        final ids = _news([for (final a in stalled) 'stall:$a'], o, now);
        if (ids.isNotEmpty) {
          out.add(TripFinding('stall', ids, minutes: ids.map((a) => _games[a]!.since).reduce(math.min) ~/ 60));
        }
      }
    }
    if (o['tripwire_diff'] == true) {
      final skip = {...ignore, if (o['tripwire_stall'] == true) ...stalled};
      out.addAll(_compare(run.toSet(), steam, shown, o, wait, now, skip, tooLow));
    }
    return out;
  }

  List<int> _moved(List<int> running, Map<int, num> steam) {
    final moved = <int>[];
    for (final a in running) {
      final value = steam[a]!.toDouble(), g = _games[a];
      if (g == null || value < g.base) {
        _games[a] = _TripGame(value);
      } else if (value > g.base) {
        final gap = g.since / 60;
        if (value - g.base >= caughtUp * gap && gap > learned) {
          learned = (math.min(gap, maxLearned) * 10).round() / 10;
        }
        _games[a] = _TripGame(value);
        moved.add(a);
      }
    }
    if (moved.isNotEmpty) quiet = 0;
    return moved;
  }

  List<TripFinding> _compare(Set<int> running, Map<int, num> steam, Map<int, num> shown, Map<String, Object> o,
      double wait, double now, Set<int> skip, bool tooLow) {
    final room = math.max((o['tripwire_diff_hours']! as num).toDouble(), wait / 3600);
    final wrong = <int>[], fine = <int>[];
    for (final a in _ran.difference(skip).toList()..sort()) {
      if (!steam.containsKey(a) || !shown.containsKey(a)) continue;
      final gap = shown[a]! - steam[a]! / 60;
      if (gap > room || (tooLow && running.contains(a) && -gap > room)) {
        final n = _over[a] = (_over[a] ?? 0) + 1;
        if (n >= (o['tripwire_confirm']! as int)) wrong.add(a);
      } else {
        _over.remove(a);
        if (told.remove('diff:$a') != null) fine.add(a);
      }
    }
    final fresh = _news([for (final a in wrong) 'diff:$a'], o, now);
    double tenth(num v) => (v * 10).round() / 10;
    return [
      if (fine.isNotEmpty) TripFinding('ok', fine),
      if (fresh.isNotEmpty)
        TripFinding('diff', fresh, hours: [for (final a in fresh) (tenth(shown[a]!), tenth(steam[a]! / 60))]),
    ];
  }

  /// AppIDs with an open alarm.
  List<int> problems(Iterable<int> running) {
    final now = running.toSet();
    if (told.containsKey('all') && now.isNotEmpty) return now.toList()..sort();
    return {
      for (final k in told.keys)
        if (k.contains(':')) int.tryParse(k.split(':').last) ?? 0,
    }.intersection({...now, ..._ran}).toList()
      ..sort();
  }

  List<int> _news(List<String> keys, Map<String, Object> o, double now) {
    final repeat = (o['tripwire_repeat_hours']! as int) * 3600;
    final fresh = <int>[];
    for (final key in keys) {
      final last = told[key];
      if (last == null || (repeat > 0 && !(now - last >= 0 && now - last < repeat))) {
        told[key] = now;
        fresh.add(key.contains(':') ? int.tryParse(key.split(':').last) ?? 0 : 0);
      }
    }
    return fresh;
  }

  // -- tripwire.json, shared with the Python app -------------------------------------------
  Map<String, dynamic> state() => {
        'learned': learned,
        'told': {for (final k in told.keys.toList()..sort()) k: told[k]!.toInt()},
      };

  void load(Object? data, double now) {
    if (data is! Map) return;
    final l = data['learned'], t = data['told'];
    if (l is num && l.isFinite) learned = l.toDouble().clamp(0.0, maxLearned);
    if (t is Map) {
      told.clear();
      t.forEach((k, v) {
        if (v is num && v > now - 400 * 86400 && v <= now + 60) told['$k'] = v.toDouble();
      });
    }
  }
}

/// Without a Web API key there is nothing to compare with.
class TripNoKey implements Exception {
  const TripNoKey();
}

/// Steam's own minutes of every game. Throws when Steam gives no usable answer.
Future<Map<int, double>> fetchTripMinutes(String apiKey, String steamId) async {
  final uri = Uri.https('api.steampowered.com', '/IPlayerService/GetOwnedGames/v1/', {
    'key': apiKey,
    'steamid': steamId,
    'include_played_free_games': '1',
    'include_free_sub': '1',
    'format': 'json',
  });
  final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
  try {
    final resp = await (await client.getUrl(uri)).close().timeout(const Duration(seconds: 15));
    if (resp.statusCode != 200) throw HttpException('HTTP ${resp.statusCode}');
    final data = jsonDecode(await resp.transform(utf8.decoder).join().timeout(const Duration(seconds: 30)));
    final games = data is Map && data['response'] is Map ? (data['response'] as Map)['games'] : null;
    if (games is! List) throw const FormatException('no games'); // private profile or a Steam hiccup
    return {
      for (final g in games)
        if (g is Map && g['appid'] is int) g['appid'] as int: ((g['playtime_forever'] as num?) ?? 0).toDouble(),
    };
  } finally {
    client.close(force: true);
  }
}
