import 'dart:convert';
import 'dart:io';

/// Achievement view for one game (#11): list every achievement, unlock or lock
/// single ones. `steam_worker.exe --list-achievements / --unlock / --lock` does
/// the Steam part; this file builds its arguments, reads its lines and adds the
/// worldwide unlock rate. Same rules as `src/steam_idle/achievement_view.py`.
class AchievementRow {
  AchievementRow({
    required this.name,
    required this.display,
    this.desc = '',
    this.hidden = false,
    this.achieved = false,
    this.unlockTime = 0,
    this.protectedAch = false,
    this.percent,
  });

  factory AchievementRow.fromJson(Map<String, dynamic> j) {
    final name = '${j['name'] ?? ''}';
    final display = '${j['display'] ?? ''}';
    return AchievementRow(
      name: name,
      display: display.isEmpty ? name : display,
      desc: '${j['desc'] ?? ''}',
      hidden: j['hidden'] == true,
      achieved: j['achieved'] == true,
      unlockTime: (j['unlocktime'] as num?)?.toInt() ?? 0,
      protectedAch: j['protected'] == true,
    );
  }

  final String name; // API name
  final String display;
  final String desc;
  final bool hidden;
  final bool achieved;
  final int unlockTime; // Unix time, 0 = locked or unknown
  final bool protectedAch; // server-only: Steam ignores a client change
  double? percent; // worldwide unlock rate, null = unknown
}

class AchWorkerResult {
  AchWorkerResult(this.rows, this.changes, this.listed, [this.error = '']);
  final List<AchievementRow> rows;
  final List<(String, String)> changes; // (name, result)
  final bool listed;
  String error;

  int get changedCount => changes.where((c) => c.$2 == 'unlocked' || c.$2 == 'locked').length;
}

class AchievementView {
  static const globalPercentUrl =
      'https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/?gameid=';

  static String _payload(String line) {
    final l = line.trim();
    if (l.startsWith('[')) {
      final i = l.indexOf('] ');
      if (i > 0) return l.substring(i + 2);
    }
    return l;
  }

  static AchWorkerResult parseWorkerOutput(Iterable<String> lines) {
    final rows = <AchievementRow>[];
    final changes = <(String, String)>[];
    var listed = false;
    var error = '';
    for (final raw in lines) {
      final line = _payload(raw);
      if (line.startsWith('ACH_ITEM ')) {
        try {
          final data = jsonDecode(line.substring(9));
          if (data is Map<String, dynamic> && '${data['name'] ?? ''}'.isNotEmpty) {
            rows.add(AchievementRow.fromJson(data));
          }
        } catch (_) {}
      } else if (line.startsWith('ACH_LIST_DONE')) {
        listed = true;
      } else if (line.startsWith('ACH_SET ') && !line.startsWith('ACH_SET_DONE')) {
        final parts = line.split(' ');
        if (parts.length >= 3) changes.add((parts.sublist(2).join(' '), parts[1]));
      } else if (line.startsWith('STATUS error')) {
        error = line.substring('STATUS error'.length).trim();
      } else if (line.startsWith('ERROR ')) {
        error = line.substring(6).trim();
      }
    }
    return AchWorkerResult(rows, changes, listed, error);
  }

  static Map<String, double> parseGlobalPercentages(Map<String, dynamic>? payload) {
    final out = <String, double>{};
    final block = payload?['achievementpercentages'];
    final list = block is Map ? block['achievements'] : null;
    if (list is! List) return out;
    for (final item in list) {
      if (item is! Map) continue;
      final name = item['name'];
      final pct = item['percent'];
      final value = pct is num ? pct.toDouble() : double.tryParse('$pct');
      if (name != null && value != null) out['$name'] = value;
    }
    return out;
  }

  /// Natural unlocking (#12): most common achievements first (worldwide
  /// unlock rate), unknown ones last; ties keep the game's order. Same as
  /// `natural_order` in `steamworks.py`.
  static List<String> naturalOrder(List<String> names, Map<String, double> rates) {
    final idx = [for (var i = 0; i < names.length; i++) i];
    idx.sort((a, b) {
      final ra = rates[names[a]];
      final rb = rates[names[b]];
      if (ra == null && rb == null) return a.compareTo(b);
      if (ra == null) return 1;
      if (rb == null) return -1;
      final c = rb.compareTo(ra);
      return c != 0 ? c : a.compareTo(b);
    });
    return [for (final i in idx) names[i]];
  }

  static void applyPercentages(List<AchievementRow> rows, Map<String, double> pct) {
    for (final r in rows) {
      if (pct.containsKey(r.name)) r.percent = pct[r.name];
    }
  }

  /// (unlocked, total, protected)
  static (int, int, int) summary(List<AchievementRow> rows) => (
        rows.where((r) => r.achieved).length,
        rows.length,
        rows.where((r) => r.protectedAch).length,
      );

  /// Names among [selected] that would really change (protected ones are left out).
  static List<String> planChanges(List<AchievementRow> rows, Set<String> selected,
          {required bool unlock, bool allowProtected = false}) => [
        for (final r in rows)
          if (selected.contains(r.name) && (allowProtected || !r.protectedAch) && r.achieved != unlock) r.name,
      ];

  static String formatUnlockTime(int stamp) {
    if (stamp <= 0) return '';
    final d = DateTime.fromMillisecondsSinceEpoch(stamp * 1000);
    String two(int v) => v.toString().padLeft(2, '0');
    return '${d.year}-${two(d.month)}-${two(d.day)} ${two(d.hour)}:${two(d.minute)}';
  }

  static bool matches(AchievementRow r, String needle, String show) {
    if (show == 'unlocked' && !r.achieved) return false;
    if (show == 'locked' && r.achieved) return false;
    final n = needle.trim().toLowerCase();
    return n.isEmpty || '${r.display} ${r.desc} ${r.name}'.toLowerCase().contains(n);
  }

  static List<String> manageArgs({
    required int appid,
    required String dllPath,
    bool listAll = false,
    List<String> unlock = const [],
    List<String> lock = const [],
    String steamPath = '',
    bool allowProtected = false,
  }) =>
      [
        '--appid',
        '$appid',
        '--dll',
        dllPath,
        if (listAll) '--list-achievements',
        if (unlock.isNotEmpty) ...['--unlock', unlock.join(',')],
        if (lock.isNotEmpty) ...['--lock', lock.join(',')],
        if (allowProtected && (unlock.isNotEmpty || lock.isNotEmpty)) '--allow-protected',
        if (steamPath.trim().isNotEmpty) ...['--steam-path', steamPath.trim()],
      ];

  /// Runs the worker once and parses what it printed.
  static Future<AchWorkerResult> runWorker({
    required String workerExe,
    required int appid,
    required String dllPath,
    bool listAll = false,
    List<String> unlock = const [],
    List<String> lock = const [],
    String steamPath = '',
    Duration timeout = const Duration(seconds: 90),
    bool allowProtected = false,
  }) async {
    final env = Map<String, String>.from(Platform.environment);
    env['SteamAppId'] = '$appid';
    env.remove('SteamOverlayGameId');
    try {
      final res = await Process.run(
        workerExe,
        manageArgs(
            appid: appid,
            dllPath: dllPath,
            listAll: listAll,
            unlock: unlock,
            lock: lock,
            steamPath: steamPath,
            allowProtected: allowProtected),
        environment: env,
        stdoutEncoding: const Utf8Codec(allowMalformed: true),
      ).timeout(timeout);
      final parsed = parseWorkerOutput(const LineSplitter().convert('${res.stdout}'));
      if (parsed.error.isEmpty && res.exitCode != 0) parsed.error = 'exit=${res.exitCode}';
      return parsed;
    } catch (e) {
      return AchWorkerResult(const [], const [], false, '$e');
    }
  }

  static Future<Map<String, double>> fetchGlobalPercentages(int appid) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 15);
    try {
      final req = await client.getUrl(Uri.parse('$globalPercentUrl$appid'));
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      if (resp.statusCode != 200) return {};
      final body = await resp.transform(utf8.decoder).join();
      final data = jsonDecode(body);
      return parseGlobalPercentages(data is Map<String, dynamic> ? data : null);
    } catch (_) {
      return {};
    } finally {
      client.close(force: true);
    }
  }
}
