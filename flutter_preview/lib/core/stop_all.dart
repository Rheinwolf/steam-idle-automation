import 'dart:convert';
import 'dart:io';

import 'master_key.dart';

/// One button for everything (v4.4.0): what "Stop everything" ends and how long automatic starts rest.
///
/// Same rules as `src/steam_idle/stop_all.py`; both are checked against
/// `tests/fixtures/shared/stop_all.json`. Plain logic without timers or Steam.
const List<String> kStopParts = ['playtime', 'achievements', 'free', 'cards', 'tools', 'events', 'pictures', 'scans'];

const Map<String, Object> kStopDefaults = {
  'stop_all_buttons': 'both',
  'stop_all_ask': 'never',
  'stop_all_parts': kStopParts,
  'stop_all_hold': 'manual', // automatic starts rest until something is started by hand
  'stop_all_hold_minutes': 60,
  'stop_quit_ask': 'never',
  'stop_quit_wait_seconds': 15,
  'stop_quit_resume': true, // like closing the window: the next autostart carries on
  'stop_quit_server': true,
};

const List<String> _asks = ['never', 'running', 'always'];
const Map<String, List<String>> kStopChoices = {
  'stop_all_buttons': ['both', 'stop', 'quit', 'none'],
  'stop_all_ask': _asks,
  'stop_quit_ask': _asks,
  'stop_all_hold': ['manual', 'minutes', 'none'],
};

const Map<String, (int, int)> kStopLimits = {
  'stop_all_hold_minutes': (1, 10080),
  'stop_quit_wait_seconds': (2, 120),
};

/// Every option with a valid value (unknown or broken ones fall back to the default).
Map<String, Object> normalizeStopAll(Map<String, dynamic> raw) => {
      for (final MapEntry(:key, value: fallback) in kStopDefaults.entries)
        key: switch ((fallback, raw[key])) {
          (bool _, final bool v) => v,
          (bool _, _) => fallback,
          (List _, final List v) => [for (final p in kStopParts) if (v.contains(p)) p],
          (List _, _) => [...kStopParts],
          (int _, final v) => _whole(v, kStopLimits[key]!) ?? fallback,
          (_, final v) => kStopChoices[key]!.contains(v) ? v! : fallback,
        },
    };

int? _whole(Object? raw, (int, int) limits) {
  final n = raw is num ? raw.toDouble() : double.tryParse('$raw'.trim());
  return n == null || !n.isFinite ? null : n.clamp(limits.$1, limits.$2).truncate();
}

bool stopMustAsk(Object? when, {required bool running}) => when == 'always' || (when == 'running' && running);

/// After "Stop everything" schedules and watchers must not start the same work again a second later.
/// Times are seconds of any clock that only moves forward.
class StopHold {
  Set<String> parts = const {};
  double until = 0; // infinity: until somebody starts something

  bool get active => parts.isNotEmpty;

  void begin(Iterable<String> which, Map<String, Object> o, double now) {
    if (o['stop_all_hold'] == 'none') {
      release();
      return;
    }
    parts = which.toSet();
    until = o['stop_all_hold'] == 'manual' ? double.infinity : now + (o['stop_all_hold_minutes']! as int) * 60;
  }

  bool blocks(String part) => parts.contains(part);

  /// True: there was something to release.
  bool release() {
    final was = active;
    parts = const {};
    until = 0;
    return was;
  }

  /// The user starts [part]: automatic starts are welcome again.
  bool byHand(String part) => blocks(part) && release();

  /// Once, when the chosen minutes are over.
  bool over(double now) => active && now >= until && release();

  // A change of version must not wake up what the user has just stopped.
  Map<String, Object>? note(double now) => !active
      ? null
      : {'parts': parts.toList()..sort(), 'seconds': until.isInfinite ? -1 : (until - now).clamp(0, double.maxFinite)};

  bool restore(Object? note, double now) {
    if (note is! Map || note['parts'] is! List) return false;
    final seconds = double.tryParse('${note['seconds']}');
    if (seconds == null || !seconds.isFinite) return false;
    parts = {for (final p in kStopParts) if ((note['parts'] as List).contains(p)) p};
    until = seconds < 0 ? double.infinity : now + seconds;
    return active;
  }
}

/// The server mode of the Python app (`steam-idle serve`) for the same data folder, see control.py.
/// It writes its port and a key into a file only this user can read.
class ServerMode {
  ServerMode._(this._file, this._port, this._token);

  final File _file;
  final int _port;
  final String _token;

  static ServerMode? find(String dataDir, {String? folder}) {
    try {
      for (final f in Directory(folder ?? MasterKey.keyDir()).listSync().whereType<File>()) {
        final name = f.uri.pathSegments.last;
        if (!name.startsWith('control_') || !name.endsWith('.json')) continue;
        final raw = jsonDecode(f.readAsStringSync());
        if (raw is Map && raw['kind'] == 'server' && raw['port'] is int && _same('${raw['data_dir']}', dataDir)) {
          return ServerMode._(f, raw['port'] as int, '${raw['token']}');
        }
      }
    } catch (_) {}
    return null;
  }

  static bool _same(String a, String b) {
    try {
      return FileSystemEntity.identicalSync(a, b);
    } catch (_) {
      return false;
    }
  }

  Future<bool> _call(String command) async {
    final http = HttpClient()
      ..connectionTimeout = const Duration(seconds: 3)
      ..findProxy = (_) => 'DIRECT';
    try {
      final req = await http.post('127.0.0.1', _port, '/$command');
      req.headers.set('Authorization', 'Bearer $_token');
      final resp = await req.close().timeout(const Duration(seconds: 5));
      await resp.drain<void>();
      return resp.statusCode == 200;
    } catch (_) {
      return false;
    } finally {
      http.close(force: true);
    }
  }

  /// Asks it to end and waits until it is gone.
  Future<void> end(Duration atMost) async {
    if (!await _call('quit')) return; // a note left behind by a crash
    final until = DateTime.now().add(atMost);
    while (_file.existsSync() && DateTime.now().isBefore(until) && await _call('ping')) {
      await Future<void>.delayed(const Duration(milliseconds: 500));
    }
  }
}
