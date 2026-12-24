import 'dart:math' as math;

import 'play_detect.dart';
import 'slot_share.dart';

/// You start a game yourself while Steam's places are full (v4.4.2).
///
/// Same rules as `src/steam_idle/limit_watch.py`; both are checked against
/// `tests/fixtures/shared/limit_watch.json`.
const Map<String, Object> kLimitDefaults = {
  'limit_watch': true,
  'limit_watch_action': 'room', // only tell, or idle games make room as well
  'limit_watch_pick': 'most_left', // which idle game makes room (as in slot_share)
  'limit_watch_total': kSteamLimit, // more games than this at once = full
  'limit_watch_seconds': 5.0, // look this often
  'limit_watch_after_seconds': 0.0, // only once your game has run this long
  'limit_watch_repeat_minutes': 0.0, // tell again while it stays like that (0 = once per game)
  'limit_watch_desktop': true, // notification on the PC
  'limit_watch_phone': true, // notice in the phone app
};

final Map<String, List<String>> kLimitChoices = {
  'limit_watch_action': const ['tell', 'room'],
  'limit_watch_pick': kShareChoices['slot_share_pick']!,
};

const Map<String, (num, num)> kLimitLimits = {
  'limit_watch_total': (1, kSteamLimit),
  'limit_watch_seconds': (2, 300),
  'limit_watch_after_seconds': (0, 3600),
  'limit_watch_repeat_minutes': (0, 1440),
};

/// Every option with a valid value (unknown or broken ones fall back to the default).
Map<String, Object> normalizeLimitWatch(Map<String, dynamic> raw) {
  final out = <String, Object>{};
  kLimitDefaults.forEach((key, fallback) {
    final value = raw[key];
    if (fallback is bool) {
      out[key] = value is bool ? value : fallback;
    } else if (kLimitChoices[key] case final choices?) {
      out[key] = choices.contains(value) ? value as String : fallback;
    } else {
      var n = value is num ? value.toDouble() : double.tryParse('$value'.trim()) ?? double.nan;
      if (!n.isFinite) n = (fallback as num).toDouble();
      final (low, high) = kLimitLimits[key]!;
      n = n.clamp(low, high).toDouble();
      out[key] = fallback is int ? n.truncate() : n;
    }
  });
  return out;
}

/// config.json: the move to "room" (v4.6.0) is done.
const String kLimitRoomKey = 'limit_watch_room_default';

/// The options in a `config.json`. v4.6.0: making room is the default now, also for the file of an
/// older version. It wrote "tell" for everybody, chosen or not. Happens once; a later choice stays.
Map<String, Object> limitWatchFrom(Map<String, dynamic> raw) =>
    normalizeLimitWatch({...raw, if (raw[kLimitRoomKey] != true) 'limit_watch_action': 'room'});

/// Remembers the person's own games from look to look.
class LimitWatch {
  static const int goneAfter = 2; // looks in a row without the game before it counts as closed

  final Map<int, double> _since = {};
  final Map<int, int> _missed = {};
  final Map<int, double> _told = {};

  /// Returns the games to report now and how many games this program may run. [ours] = games it runs,
  /// [pausing] = they all pause anyway while the person plays, [atOnce] = that pause begins now.
  (List<int>, int) look(double now, Set<int> playing, int ours, Map<String, Object> o,
      {bool pausing = false, bool atOnce = false}) {
    double option(String key) => (o[key]! as num).toDouble();
    for (final appid in playing) {
      _since.putIfAbsent(appid, () => now);
      _missed[appid] = 0;
    }
    for (final appid in _since.keys.where((a) => !playing.contains(a)).toList()) {
      _missed[appid] = _missed[appid]! + 1;
      if (_missed[appid]! >= goneAfter) {
        _since.remove(appid);
        _missed.remove(appid);
        _told.remove(appid);
      }
    }
    final wait = atOnce ? 0.0 : option('limit_watch_after_seconds');
    final own = [
      for (final e in _since.entries)
        if (now - e.value >= wait) e.key
    ];
    final total = o['limit_watch_total']! as int;
    final room = o['limit_watch_action'] == 'room' && !pausing && own.isNotEmpty;
    final places = room ? math.max(1, math.min(kSteamLimit, total - own.length)) : kSteamLimit;
    var tell = <int>[];
    if (ours > 0 && ours + own.length > total) {
      final again = option('limit_watch_repeat_minutes') * 60;
      tell = own.where((a) {
        final told = _told[a];
        return playing.contains(a) && (told == null || (again > 0 && now - told >= again));
      }).toList()
        ..sort();
      for (final a in tell) {
        _told[a] = now;
      }
    }
    return (tell, places);
  }
}

/// Connects [LimitWatch] to the program. Call [tick] often and [beforePause] right before idling pauses.
class LimitDesk {
  LimitDesk({
    required this.options,
    required this.pausing,
    required this.tell,
    required this.places,
    PlayDetector? detector,
  }) : detector = detector ?? PlayDetector();

  final Map<String, Object> Function() options;
  final bool Function() pausing;

  /// The person's games to report, and how many games of ours run.
  final void Function(Set<int> games, int ours) tell;

  /// How many games may run from now on; called after every look.
  final void Function(int places) places;
  final PlayDetector detector;

  LimitWatch _watch = LimitWatch();
  double _next = 0;
  bool _on = false;
  bool _busy = false;

  Future<void> tick(double now, Set<int> Function() ours, bool active, Set<int> ignored) async {
    final o = options();
    if (o['limit_watch'] != true || !active) {
      if (_on) {
        _on = false;
        _watch = LimitWatch();
        places(kSteamLimit);
      }
      _next = 0;
      return;
    }
    if (_busy || now < _next) return;
    _on = _busy = true;
    _next = now + (o['limit_watch_seconds']! as num);
    try {
      detector.ignored = ignored;
      final playing = await detector.foreign(ours());
      if (_on) _look(now, playing, ours().length, false);
    } finally {
      _busy = false;
    }
  }

  /// Afterwards none of our games run any more, so this is the last chance to notice.
  void beforePause(double now, Set<int> playing, int ours) {
    if (options()['limit_watch'] != true) return;
    _on = true;
    _look(now, playing, ours, true);
  }

  void _look(double now, Set<int> playing, int ours, bool atOnce) {
    final (games, room) = _watch.look(now, playing, ours, options(), pausing: pausing(), atOnce: atOnce);
    if (games.isNotEmpty) tell(games.toSet(), ours);
    places(room);
  }
}
