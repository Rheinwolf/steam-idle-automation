import 'dart:math' as math;

/// Shared places (v4.0.9): Playtime fills every place and lends some to Achievements.
///
/// Same rules as `src/steam_idle/slot_share.py`; both are checked against
/// `tests/fixtures/shared/slot_share.json`. Plain logic without timers or Steam.
const int kSteamLimit = 32;

/// A waiting game has to be this much closer to its target to take a place.
const double kSwapMarginSeconds = 600;

const Map<String, Object> kShareDefaults = {
  'slot_share': false,
  'slot_share_total': 32,
  'slot_share_pick': 'most_left',
  'slot_share_same_game': true,
  'slot_share_resume': 'first',
  'slot_share_batch': 1,
  'slot_share_wait_minutes': 60.0,
  'slot_share_keep_minutes': 5.0,
  'slot_share_min_run_minutes': 0.0,
  'slot_share_return_seconds': 30.0,
  'slot_share_slow_minutes': 30.0,
  'slot_share_slow_max': 0,
};

const Map<String, List<String>> kShareChoices = {
  'slot_share_pick': ['most_left', 'least_left', 'newest', 'longest_run'],
  'slot_share_resume': ['first', 'queue'],
};

const Map<String, (num, num)> kShareLimits = {
  'slot_share_total': (1, kSteamLimit),
  'slot_share_batch': (1, 1000),
  'slot_share_wait_minutes': (0, 10080),
  'slot_share_keep_minutes': (0, 1440),
  'slot_share_min_run_minutes': (0, 1440),
  'slot_share_return_seconds': (0, 3600),
  'slot_share_slow_minutes': (1, 10080),
  'slot_share_slow_max': (0, kSteamLimit),
};

/// One running playtime game: seconds left, seconds since its start.
class ShareRunning {
  const ShareRunning(this.appid, this.left, this.ran, {this.endless = false});

  final int appid;
  final double left;
  final double ran;
  final bool endless;
}

class SlotShare {
  /// Every option with a valid value (unknown or broken ones fall back to the default).
  static Map<String, Object> normalize(Map<String, dynamic> raw) {
    final out = <String, Object>{};
    kShareDefaults.forEach((key, fallback) {
      final value = raw[key];
      if (fallback is bool) {
        out[key] = value is bool ? value : fallback;
      } else if (kShareChoices[key] case final choices?) {
        out[key] = choices.contains(value) ? value as String : fallback;
      } else {
        var n = value is num ? value.toDouble() : double.tryParse('$value'.trim()) ?? double.nan;
        if (!n.isFinite) n = (fallback as num).toDouble();
        final (low, high) = kShareLimits[key]!;
        n = n.clamp(low, high).toDouble();
        out[key] = fallback is int ? n.truncate() : n;
      }
    });
    return out;
  }

  static bool isOn(Map<String, Object> o) => o['slot_share'] == true;
  static int total(Map<String, Object> o) => o['slot_share_total']! as int;
  static double _num(Map<String, Object> o, String key) => (o[key]! as num).toDouble();

  /// The most games Playtime may run at once with these options.
  static int playtimeSlots(Map<String, Object> o, int maxParallel) => isOn(o) ? total(o) : maxParallel;

  /// How many games both modes together may run at once.
  static int poolSize(Map<String, Object> o) => isOn(o) ? total(o) : kSteamLimit;

  /// Places left for Playtime; [others] = trading cards and tests.
  static int playtimeLimit(int total, int others, int borrowed) =>
      math.max(0, total - math.max<int>(0, others) - math.max<int>(0, borrowed));

  /// AppIDs of the playtime games that make room. A game Achievements waits for gives up its own
  /// place in any case ([wanted]); the others follow the chosen order unless they are protected.
  static List<int> pickToPause(Iterable<ShareRunning> games, int count, Map<String, Object> o,
      [Set<int> wanted = const {}]) {
    final own = [
      if (o['slot_share_same_game'] == true)
        for (final g in games)
          if (wanted.contains(g.appid)) g.appid
    ];
    final keep = _num(o, 'slot_share_keep_minutes') * 60;
    final minRun = _num(o, 'slot_share_min_run_minutes') * 60;
    double left(ShareRunning g) => g.endless ? double.infinity : g.left;
    final rest = games
        .where((g) => !own.contains(g.appid) && g.ran >= minRun && (keep <= 0 || left(g) > keep))
        .toList();
    int byLeft(ShareRunning a, ShareRunning b) => left(a).compareTo(left(b));
    int byRan(ShareRunning a, ShareRunning b) => a.ran.compareTo(b.ran);
    rest.sort((a, b) {
      final order = switch (o['slot_share_pick']) {
        'least_left' => [byLeft(a, b), byRan(a, b)],
        'newest' => [byRan(a, b)],
        'longest_run' => [byRan(b, a)],
        _ => [byLeft(b, a), byRan(a, b)],
      };
      return order.firstWhere((c) => c != 0, orElse: () => a.appid.compareTo(b.appid));
    });
    return [...own, ...rest.take(math.max(0, count - own.length)).map((g) => g.appid)];
  }

  /// v4.6.9: (AppID that makes room, AppID that starts instead), or null when the places are right.
  /// While Playtime lends places, the game furthest from its target waits, not one that is nearly
  /// done. [waiting] = (AppID, seconds left); 0 seconds = endless.
  static (int, int)? pickSwap(List<ShareRunning> games, Iterable<(int, double)> waiting, Map<String, Object> o) {
    if (o['slot_share_pick'] != 'most_left') return null;
    (int, double)? near;
    for (final w in waiting) {
      if (w.$2 <= 0) continue;
      if (near == null || w.$2 < near.$2 || (w.$2 == near.$2 && w.$1 < near.$1)) near = w;
    }
    final far = pickToPause(games, 1, o);
    if (near == null || far.isEmpty) return null;
    final game = games.firstWhere((g) => g.appid == far.first);
    if (!game.endless && game.left - near.$2 <= kSwapMarginSeconds) return null;
    return (game.appid, near.$1);
  }

  static bool isSlow(double seconds, Map<String, Object> o) => seconds >= _num(o, 'slot_share_slow_minutes') * 60;
}

/// How many places Achievements needs right now.
class ShareLoan {
  int borrowed = 0;
  bool open = false;
  double? _waitingSince;
  double? _lessSince;

  void reset() {
    borrowed = 0;
    open = false;
    _waitingSince = null;
    _lessSince = null;
  }

  /// [running] / [waiting] = achievement games, [limit] = achievement games at once, [now] in seconds.
  int update(double now, int running, int waiting, int limit, Map<String, Object> o) {
    if (waiting <= 0) {
      _waitingSince = null;
    } else {
      _waitingSince ??= now;
      if (!open) {
        final patience = SlotShare._num(o, 'slot_share_wait_minutes') * 60;
        open = waiting >= (o['slot_share_batch']! as int) || (patience > 0 && now - _waitingSince! >= patience);
      }
    }
    final need = open ? math.max(running, math.min(limit, running + waiting)) : running;
    if (need >= borrowed) {
      borrowed = need;
      _lessSince = null;
    } else {
      final since = _lessSince ??= now;
      if (now - since >= SlotShare._num(o, 'slot_share_return_seconds')) {
        borrowed = need;
        _lessSince = null;
      }
    }
    if (borrowed == 0) open = false;
    return borrowed;
  }
}
