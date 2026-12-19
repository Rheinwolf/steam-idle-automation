import 'dart:io';

/// Pause while you play yourself (#16 of the comparison checklist).
///
/// Same rules as the Python app's `play_detect.py`: Steam marks every running app
/// with `Running = 1` under `HKCU\Software\Valve\Steam\Apps\<appid>` (Windows) or in
/// `~/.steam/registry.vdf` (Linux). A running app counts as "yours" when this tool
/// did not start it (and did not run it in the last [ownGrace]) and it is not on the
/// ignore list.
class PlayDetect {
  PlayDetect._();

  static const Duration ownGrace = Duration(seconds: 90);
  static const Duration checkEvery = Duration(seconds: 10);
  static const int resumeAfterChecks = 2;

  static const Set<int> defaultIgnored = {
    228980, // Steamworks Common Redistributables
    431960, // Wallpaper Engine
    250820, // SteamVR
    1070560, // Steam Linux Runtime 1.0
    1391110, // Steam Linux Runtime 2.0
    1628350, // Steam Linux Runtime 3.0
    1493710, // Proton Experimental
    1826330, // Proton EasyAntiCheat Runtime
  };

  static final RegExp _vdfApp = RegExp(r'"(\d+)"\s*\{([^{}]*)\}');
  static final RegExp _vdfRunning = RegExp(r'"Running"\s*"1"', caseSensitive: false);
  static final RegExp _regKey = RegExp(r'\\Apps\\(\d+)\s*$', caseSensitive: false);
  static final RegExp _regRunning = RegExp(r'^\s*Running\s+REG_DWORD\s+0x0*1\s*$', caseSensitive: false);

  /// AppIDs with `"Running" "1"` in a Linux `registry.vdf`.
  static Set<int> parseRegistryVdf(String text) {
    final start = text.toLowerCase().indexOf('"apps"');
    if (start < 0) return {};
    final out = <int>{};
    for (final m in _vdfApp.allMatches(text.substring(start))) {
      if (_vdfRunning.hasMatch(m.group(2)!)) out.add(int.parse(m.group(1)!));
    }
    return out;
  }

  /// AppIDs with `Running = 1` in the output of `reg query ...\Apps /s /v Running`.
  static Set<int> parseRegQuery(String output) {
    final out = <int>{};
    int? current;
    for (final line in output.split(RegExp(r'\r?\n'))) {
      final k = _regKey.firstMatch(line.trim());
      if (k != null) {
        current = int.parse(k.group(1)!);
      } else if (current != null && _regRunning.hasMatch(line)) {
        out.add(current);
      }
    }
    return out;
  }

  static Set<int> parseIgnoreList(String text) =>
      RegExp(r'\d+').allMatches(text).map((m) => int.parse(m.group(0)!)).where((v) => v > 0).toSet();

  static Future<Set<int>> runningAppIds() async {
    try {
      if (Platform.isWindows) {
        final r = await Process.run('reg', [r'query', r'HKCU\Software\Valve\Steam\Apps', '/s', '/v', 'Running']);
        return r.exitCode == 0 ? parseRegQuery('${r.stdout}') : {};
      }
      if (Platform.isLinux) {
        final home = Platform.environment['HOME'] ?? '';
        for (final p in ['$home/.steam/registry.vdf', '$home/.steam/steam/registry.vdf']) {
          final f = File(p);
          if (await f.exists()) return parseRegistryVdf(await f.readAsString());
        }
      }
    } catch (_) {}
    return {};
  }
}

enum PlayAction { none, pause, resume }

class PlayDetector {
  PlayDetector({Iterable<int> ignored = const [], Future<Set<int>> Function()? reader, DateTime Function()? clock})
      : ignored = {...PlayDetect.defaultIgnored, ...ignored},
        _reader = reader ?? PlayDetect.runningAppIds,
        _clock = clock ?? DateTime.now;

  Set<int> ignored;
  final Future<Set<int>> Function() _reader;
  final DateTime Function() _clock;
  bool paused = false;
  Set<int> playing = {};
  final Map<int, DateTime> _recentOwn = {};
  int _quiet = 0;

  Future<Set<int>> foreign(Iterable<int> ours) async {
    final now = _clock();
    for (final a in ours) {
      _recentOwn[a] = now;
    }
    _recentOwn.removeWhere((_, seen) => now.difference(seen) > PlayDetect.ownGrace);
    Set<int> running;
    try {
      running = await _reader();
    } catch (_) {
      running = {};
    }
    return running.where((a) => a > 0 && !ignored.contains(a) && !_recentOwn.containsKey(a)).toSet();
  }

  Future<(PlayAction, Set<int>)> check(Iterable<int> ours) async {
    final now = await foreign(ours);
    playing = now;
    if (now.isNotEmpty) {
      _quiet = 0;
      if (!paused) {
        paused = true;
        return (PlayAction.pause, now);
      }
      return (PlayAction.none, now);
    }
    if (paused) {
      _quiet++;
      if (_quiet >= PlayDetect.resumeAfterChecks) {
        paused = false;
        _quiet = 0;
        return (PlayAction.resume, <int>{});
      }
    }
    return (PlayAction.none, <int>{});
  }

  void reset() {
    paused = false;
    playing = {};
    _quiet = 0;
  }
}
