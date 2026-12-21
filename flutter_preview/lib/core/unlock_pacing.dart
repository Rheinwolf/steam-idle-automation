import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;

/// v3.9.7: unlock achievements at the pace of a real playthrough.
///
/// Same rules as `src/steam_idle/unlock_pacing.py`; both are checked against
/// `tests/fixtures/shared/unlock_pacing.json`. No Flutter import: this file is also part of
/// the standalone worker.
const Map<String, Object> kPaceDefaults = {
  'ach_pace_mode': 'manual',
  'ach_pace_basis': 'game',
  'ach_pace_hours': 10.0, // basis "game": hours for ALL achievements of one game
  'ach_pace_minutes': 15.0, // basis "achievement": average minutes per achievement
  'ach_pace_even_share': 25, // % of the time spread evenly, the rest follows the rarity
  'ach_pace_jitter': 30, // every pause varies by up to +- N %
  'ach_pace_min_gap_seconds': 20.0,
  'ach_pace_max_gap_minutes': 180.0, // 0 = no limit
  'ach_pace_first_delay_minutes': 5.0,
  'ach_pace_friend': '', // SteamID64, profile link or custom name
  'ach_pace_friend_speed': 1.0,
  'ach_pace_missing': 'global',
  'ach_pace_fallback': 'global',
};

const Map<String, List<String>> kPaceChoices = {
  'ach_pace_mode': ['manual', 'global', 'friend'],
  'ach_pace_basis': ['game', 'achievement'],
  'ach_pace_missing': ['global', 'skip'],
  'ach_pace_fallback': ['global', 'skip'],
};

const Map<String, (double, double)> _limits = {
  'ach_pace_hours': (0.1, 2000),
  'ach_pace_minutes': (0.1, 10000),
  'ach_pace_even_share': (0, 100),
  'ach_pace_jitter': (0, 90),
  'ach_pace_min_gap_seconds': (1, 86400),
  'ach_pace_max_gap_minutes': (0, 43200),
  'ach_pace_first_delay_minutes': (0, 1440),
  'ach_pace_friend_speed': (0.1, 1000),
};

typedef PaceStep = (String name, double seconds);
typedef PaceGet = Future<Map<String, dynamic>> Function(String path, Map<String, String> params);

/// [code]: no_key, invalid, not_found, private, no_data or network. Never contains the URL/key.
class FriendError implements Exception {
  const FriendError(this.code);
  final String code;
  @override
  String toString() => 'FriendError($code)';
}

class UnlockPacing {
  /// The Web API key travels to the worker in its environment, never on the command line.
  static const String keyEnv = 'SIA_PACING_KEY';
  static const double _minRate = 0.1;
  static const String _prefix = 'ach_pace_';

  // -- options ---------------------------------------------------------------------------

  static Map<String, Object> normalize(Map<String, dynamic> values) {
    final out = <String, Object>{};
    kPaceDefaults.forEach((key, def) {
      final raw = values.containsKey(key) ? values[key] : def;
      if (def is String) {
        final text = '${raw ?? ''}'.trim();
        final choices = kPaceChoices[key];
        out[key] = choices == null || choices.contains(text) ? text : def;
        return;
      }
      var number = raw is num ? raw.toDouble() : double.tryParse('$raw'.trim()) ?? double.nan;
      if (!number.isFinite) number = (def as num).toDouble();
      final (lo, hi) = _limits[key]!;
      number = number.clamp(lo, hi).toDouble();
      out[key] = def is int ? number.truncate() : number;
    });
    return out;
  }

  static bool isActive(Map<String, Object> o) => o['ach_pace_mode'] == 'global' || o['ach_pace_mode'] == 'friend';

  static bool isFriend(Map<String, Object> o) => o['ach_pace_mode'] == 'friend';

  /// True when a finished game may keep locked achievements on purpose.
  static bool mayLeaveLocked(Map<String, Object> o) =>
      isFriend(o) && (o['ach_pace_missing'] == 'skip' || o['ach_pace_fallback'] == 'skip');

  static String formatNumber(num value) {
    final v = double.parse(value.toDouble().toStringAsPrecision(6));
    return v == v.roundToDouble() ? '${v.toInt()}' : '$v';
  }

  /// `mode=global;hours=10;…` for the worker's command line (no quotes, no spaces).
  static String encode(Map<String, dynamic> options) {
    final o = normalize(options);
    o['ach_pace_friend'] = parseFriend('${o['ach_pace_friend']}')?.$2 ?? '';
    return [
      for (final e in o.entries)
        '${e.key.substring(_prefix.length)}=${e.value is num ? formatNumber(e.value as num) : e.value}'
    ].join(';');
  }

  static Map<String, Object> decode(String text) {
    final values = <String, dynamic>{};
    for (final part in text.split(';')) {
      final at = part.indexOf('=');
      if (at > 0) values[_prefix + part.substring(0, at).trim()] = part.substring(at + 1).trim();
    }
    return normalize(values);
  }

  /// `('id', SteamID64)` or `('vanity', name)` from an ID, a profile link or a custom name.
  static (String, String)? parseFriend(String input) {
    var text = input.trim();
    final id = RegExp(r'^7656119\d{10}$');
    final link = RegExp(r'^(?:https?://)?(?:www\.)?steamcommunity\.com/(profiles|id)/([^/?#\s]+).*$',
            caseSensitive: false)
        .firstMatch(text);
    if (link != null) {
      text = link.group(2)!;
      if (link.group(1)!.toLowerCase() == 'profiles') return id.hasMatch(text) ? ('id', text) : null;
    } else if (id.hasMatch(text)) {
      return ('id', text);
    }
    return RegExp(r'^[A-Za-z0-9_-]{2,64}$').hasMatch(text) ? ('vanity', text) : null;
  }

  // -- timing ----------------------------------------------------------------------------

  static double _num(Map<String, Object> o, String key) => (o[key] as num).toDouble();

  /// 0 for an achievement everybody has, growing without a jump the rarer it gets.
  static double rarity(double rate) => -math.log(rate.clamp(_minRate, 100.0) / 100.0);

  /// All achievements, most common first, each with its pause since the one before.
  static List<PaceStep> globalGaps(List<String> names, Map<String, double> rates, Map<String, Object> o) {
    if (names.isEmpty) return const [];
    final index = [for (var i = 0; i < names.length; i++) i];
    index.sort((a, b) {
      final ra = rates[names[a]], rb = rates[names[b]];
      if ((ra == null) != (rb == null)) return ra == null ? 1 : -1;
      final c = ra == null ? 0 : rb!.compareTo(ra);
      return c != 0 ? c : a.compareTo(b);
    });
    final n = names.length;
    final length =
        o['ach_pace_basis'] == 'achievement' ? _num(o, 'ach_pace_minutes') * 60 * n : _num(o, 'ach_pace_hours') * 3600;
    final steps = <double>[];
    var last = 0.0;
    for (final i in index) {
      final rate = rates[names[i]];
      final now = rate == null ? last : rarity(rate);
      steps.add(math.max(0, now - last));
      last = math.max(last, now);
    }
    final total = steps.fold<double>(0, (a, b) => a + b);
    final even = total <= 0 ? 1.0 : _num(o, 'ach_pace_even_share') / 100;
    return [
      for (var k = 0; k < n; k++)
        (names[index[k]], length * (even / n + (total > 0 ? (1 - even) * steps[k] / total : 0)))
    ];
  }

  /// The achievements the friend has, in the friend's order, with the friend's pauses.
  static List<PaceStep> friendGaps(List<String> names, Map<String, int> times, Map<String, Object> o) {
    final own = [for (var i = 0; i < names.length; i++) if (times.containsKey(names[i])) (times[names[i]]!, i)];
    own.sort((a, b) => a.$1 != b.$1 ? a.$1.compareTo(b.$1) : a.$2.compareTo(b.$2));
    final out = <PaceStep>[];
    var last = 0;
    for (final (stamp, i) in own) {
      out.add((names[i], last > 0 ? (stamp - last) / _num(o, 'ach_pace_friend_speed') : 0.0));
      last = stamp;
    }
    return out;
  }

  /// `(name, seconds to wait before it)` for the achievements that are still locked. [names] are
  /// all achievements a client may unlock, also the unlocked ones: they keep their share of the
  /// time. [friendTimes] is null when the friend's data could not be read (or in global mode).
  static List<PaceStep> buildPlan(
      Iterable<String> locked, List<String> names, Map<String, double> rates, Map<String, Object> o,
      {Map<String, int>? friendTimes, double Function()? rng}) {
    final random = rng ?? math.Random().nextDouble;
    final todo = locked.toSet();
    List<PaceStep> gaps;
    if (isFriend(o) && friendTimes != null && friendTimes.isNotEmpty) {
      gaps = [
        ...friendGaps(names, friendTimes, o),
        if (o['ach_pace_missing'] == 'global')
          ...globalGaps(names, rates, o).where((g) => !friendTimes.containsKey(g.$1)),
      ];
    } else if (isFriend(o) && o['ach_pace_fallback'] == 'skip') {
      return [];
    } else {
      gaps = globalGaps(names, rates, o);
    }
    final low = _num(o, 'ach_pace_min_gap_seconds');
    final high = _num(o, 'ach_pace_max_gap_minutes') * 60;
    final spread = _num(o, 'ach_pace_jitter') / 100;
    final plan = <PaceStep>[];
    for (final (name, gap) in gaps) {
      if (!todo.contains(name)) continue;
      double wait;
      if (plan.isEmpty) {
        wait = _num(o, 'ach_pace_first_delay_minutes') * 60;
      } else {
        wait = gap * (1 + spread * (2 * random() - 1));
        if (high > 0) wait = math.min(wait, high);
        wait = math.max(wait, low);
      }
      plan.add((name, wait));
    }
    return plan;
  }

  /// Rough run time of one game (the friend's real pauses are only known in the worker).
  static double estimateSeconds(int open, int total, Map<String, Object> o, [int maxCount = 0]) {
    final planned = maxCount > 0 ? math.min(open, maxCount) : open;
    if (planned <= 0) return 0;
    final all = math.max(1, math.max(total, open));
    var per = o['ach_pace_basis'] == 'achievement'
        ? _num(o, 'ach_pace_minutes') * 60
        : _num(o, 'ach_pace_hours') * 3600 / all;
    final high = _num(o, 'ach_pace_max_gap_minutes') * 60;
    if (high > 0) per = math.min(per, high);
    per = math.max(per, _num(o, 'ach_pace_min_gap_seconds'));
    return _num(o, 'ach_pace_first_delay_minutes') * 60 + (planned - 1) * per;
  }

  // -- friend's unlock times (Steam Web API) ---------------------------------------------------

  static Future<Map<String, dynamic>> _httpGet(String path, Map<String, String> params) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(Uri.https('api.steampowered.com', path, params));
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      final body = await resp.transform(const Utf8Decoder(allowMalformed: true)).join().timeout(const Duration(seconds: 15));
      if (resp.statusCode != 200) {
        throw FriendError(const {400: 'no_data', 401: 'no_key', 403: 'private'}[resp.statusCode] ?? 'network');
      }
      final data = jsonDecode(body);
      return data is Map<String, dynamic> ? data : {};
    } on FriendError {
      rethrow;
    } catch (_) {
      throw const FriendError('network');
    } finally {
      client.close(force: true);
    }
  }

  static Map<String, dynamic> _map(Object? v) => v is Map<String, dynamic> ? v : const {};

  static Map<String, int> parseFriendTimes(Map<String, dynamic> payload) {
    final out = <String, int>{};
    final list = _map(payload['playerstats'])['achievements'];
    if (list is! List) return out;
    for (final item in list) {
      if (item is! Map || item['apiname'] == null || item['achieved'] != 1) continue;
      out['${item['apiname']}'] = int.tryParse('${item['unlocktime']}') ?? 0;
    }
    return out;
  }

  static Future<String> resolveFriend(String apiKey, String text, {PaceGet get = _httpGet}) async {
    final friend = parseFriend(text);
    if (friend == null) throw const FriendError('invalid');
    if (friend.$1 == 'id') return friend.$2;
    if (apiKey.isEmpty) throw const FriendError('no_key');
    final answer = await get('/ISteamUser/ResolveVanityURL/v1/', {'key': apiKey, 'vanityurl': friend.$2});
    final id = '${_map(answer['response'])['steamid'] ?? ''}';
    if (id.isEmpty) throw const FriendError('not_found');
    return id;
  }

  static Future<Map<String, int>> fetchFriendTimes(String apiKey, String text, int appid,
      {PaceGet get = _httpGet}) async {
    if (apiKey.isEmpty) throw const FriendError('no_key');
    final id = await resolveFriend(apiKey, text, get: get);
    final times = parseFriendTimes(
        await get('/ISteamUserStats/GetPlayerAchievements/v1/', {'key': apiKey, 'steamid': id, 'appid': '$appid'}));
    if (times.isEmpty) throw const FriendError('no_data');
    return times;
  }

  /// `(SteamID64, display name, visible games)` for the "check" button in the settings.
  static Future<(String, String, int)> checkFriend(String apiKey, String text, {PaceGet get = _httpGet}) async {
    if (apiKey.isEmpty) throw const FriendError('no_key');
    final id = await resolveFriend(apiKey, text, get: get);
    final players =
        _map((await get('/ISteamUser/GetPlayerSummaries/v2/', {'key': apiKey, 'steamids': id}))['response'])['players'];
    if (players is! List || players.isEmpty) throw const FriendError('not_found');
    final owned = _map((await get('/IPlayerService/GetOwnedGames/v1/',
        {'key': apiKey, 'steamid': id, 'include_played_free_games': '1'}))['response']);
    final count = int.tryParse('${owned['game_count'] ?? 0}') ?? 0;
    if (count <= 0) throw const FriendError('private');
    return (id, '${_map(players.first)['personaname'] ?? id}', count);
  }
}
