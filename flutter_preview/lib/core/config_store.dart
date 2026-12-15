import 'dart:convert';
import 'dart:io';

/// Shared settings & progress reader compatible with v1.2.1's
/// `Documents/Steam Idle Automation` folder (never overwrites user config in preview).
class AppConfig {
  const AppConfig({
    this.apiKey = '',
    this.steamId = '',
    this.steamPath = '',
    this.hoursPerGame = 12.0,
    this.skipAboveHours = 0.0,
    this.maxParallel = 30,
    this.achievementsMaxParallel = 1,
    this.achievementsMax = 0,
    this.achievementsDelaySeconds = 1.0,
    this.achievementsOrder = 'progress',
    this.freeSessionId = '',
    this.freeSteamLoginSecure = '',
    this.freeCooldownProbeEnabled = true,
    this.freeCooldownProbeSeconds = 60,
    this.freeMaxItemRejections = 3,
    this.uiTheme = 'steamNeon',
    this.uiOsdSafe = false,
    this.uiOsdSidebarPad = 240.0,
    this.uiOsdMainPad = 140.0,
    this.uiAmbientEnabled = true,
    this.debugLogLevel = 'important',
    this.watchForNewGames = true,
    this.excluded = const {},
    this.dataDirPath = '',
  });

  final String apiKey;
  final String steamId;
  final String steamPath;
  final double hoursPerGame;
  final double skipAboveHours;
  final int maxParallel;
  final int achievementsMaxParallel;
  final int achievementsMax;
  final double achievementsDelaySeconds;
  final String achievementsOrder;
  final String freeSessionId;
  final String freeSteamLoginSecure;
  final bool freeCooldownProbeEnabled;
  final int freeCooldownProbeSeconds;
  final int freeMaxItemRejections;
  final String uiTheme;
  final bool uiOsdSafe;
  final double uiOsdSidebarPad;
  final double uiOsdMainPad;
  final bool uiAmbientEnabled;
  final String debugLogLevel;
  final bool watchForNewGames;
  final Set<int> excluded;
  final String dataDirPath;

  bool get hasWebApi => apiKey.trim().isNotEmpty && steamId.trim().isNotEmpty;
  bool get hasFreeSession =>
      freeSessionId.trim().isNotEmpty && freeSteamLoginSecure.trim().isNotEmpty;

  double get targetMinutes {
    if (skipAboveHours > 0) return skipAboveHours * 60.0;
    if (hoursPerGame > 0) return hoursPerGame * 60.0;
    return 720.0;
  }
}

class LoadedUserState {
  const LoadedUserState({
    required this.config,
    required this.doneAppIds,
    required this.achDoneAppIds,
  });

  final AppConfig config;
  final Set<int> doneAppIds;
  final Set<int> achDoneAppIds;
}

class ConfigStore {
  static String defaultDocumentsDir() {
    final home = Platform.environment['USERPROFILE'] ?? Platform.environment['HOME'] ?? '';
    if (home.isEmpty) return '';
    return '$home${Platform.pathSeparator}Documents${Platform.pathSeparator}Steam Idle Automation';
  }

  static Future<LoadedUserState> loadReadOnly() async {
    final dirPath = defaultDocumentsDir();
    final cfgFile = File('$dirPath${Platform.pathSeparator}config.json');
    final doneFile = File('$dirPath${Platform.pathSeparator}done.json');
    final achDoneFile = File('$dirPath${Platform.pathSeparator}achievements_done.json');

    var config = AppConfig(dataDirPath: dirPath);
    if (dirPath.isNotEmpty && await cfgFile.exists()) {
      try {
        final raw = jsonDecode(await cfgFile.readAsString());
        if (raw is Map<String, dynamic>) {
          final excl = <int>{};
          final rawExcl = raw['excluded'];
          if (rawExcl is List) {
            for (final v in rawExcl) {
              final id = int.tryParse(v.toString());
              if (id != null) excl.add(id);
            }
          }
          config = AppConfig(
            apiKey: (raw['api_key'] ?? '').toString().trim(),
            steamId: (raw['steam_id'] ?? '').toString().trim(),
            steamPath: (raw['steam_path'] ?? '').toString().trim(),
            hoursPerGame: _toDouble(raw['hours_per_game'], 12.0),
            skipAboveHours: _toDouble(raw['skip_above_hours'], 0.0),
            maxParallel: _toInt(raw['max_parallel'], 30).clamp(1, 32),
            achievementsMaxParallel: _toInt(raw['achievements_max_parallel'], 1).clamp(1, 32),
            achievementsMax: _toInt(raw['achievements_max'], 0).clamp(0, 10000),
            achievementsDelaySeconds: _toDouble(raw['achievements_delay_seconds'], 1.0).clamp(0.0, 600.0),
            achievementsOrder: (raw['achievements_order'] ?? 'progress').toString(),
            freeSessionId: (raw['free_sessionid'] ?? '').toString().trim(),
            freeSteamLoginSecure: (raw['free_steam_login_secure'] ?? '').toString().trim(),
            freeCooldownProbeEnabled: raw['free_cooldown_probe_enabled'] != false,
            freeCooldownProbeSeconds: _toInt(raw['free_cooldown_probe_seconds'], 60).clamp(15, 600),
            freeMaxItemRejections: _toInt(raw['free_max_item_rejections'], 3).clamp(1, 10),
            uiTheme: (raw['ui_theme'] ?? 'steamNeon').toString(),
            uiOsdSafe: raw['ui_osd_safe'] == true,
            uiOsdSidebarPad: _toDouble(raw['ui_osd_sidebar_pad'], 240.0).clamp(100.0, 380.0),
            uiOsdMainPad: _toDouble(raw['ui_osd_main_pad'], 140.0).clamp(40.0, 280.0),
            uiAmbientEnabled: raw['ui_ambient_enabled'] != false,
            debugLogLevel: (raw['debug_log_level'] ?? 'important').toString(),
            watchForNewGames: raw['watch_for_new_games'] != false,
            excluded: excl,
            dataDirPath: dirPath,
          );
        }
      } catch (_) {
        // Fall back to defaults safely
      }
    }

    final doneIds = await _readIdSet(doneFile);
    final achDoneIds = await _readIdSet(achDoneFile);
    return LoadedUserState(
      config: config,
      doneAppIds: doneIds,
      achDoneAppIds: achDoneIds,
    );
  }

  /// Merge-safe update of `Documents/Steam Idle Automation/config.json`.
  /// Preserves every existing v1.2.1 key and writes cleanly.
  static Future<bool> savePatch(Map<String, dynamic> patch) async {
    final dirPath = defaultDocumentsDir();
    if (dirPath.isEmpty) return false;
    try {
      final dir = Directory(dirPath);
      if (!await dir.exists()) {
        await dir.create(recursive: true);
      }
      final cfgFile = File('$dirPath${Platform.pathSeparator}config.json');
      final existing = <String, dynamic>{};
      if (await cfgFile.exists()) {
        final decoded = jsonDecode(await cfgFile.readAsString());
        if (decoded is Map<String, dynamic>) {
          existing.addAll(decoded);
        }
      }
      existing.addAll(patch);
      const encoder = JsonEncoder.withIndent('  ');
      await cfgFile.writeAsString('${encoder.convert(existing)}\n');
      return true;
    } catch (_) {
      return false;
    }
  }

  static Future<void> saveIdSet(String filename, Set<int> ids, {String? customDir}) async {
    final dirPath = (customDir != null && customDir.isNotEmpty) ? customDir : defaultDocumentsDir();
    if (dirPath.isEmpty) return;
    try {
      final dir = Directory(dirPath);
      if (!await dir.exists()) await dir.create(recursive: true);
      final file = File('$dirPath${Platform.pathSeparator}$filename');
      final sorted = ids.toList()..sort();
      await file.writeAsString('${const JsonEncoder.withIndent('  ').convert(sorted)}\n');
    } catch (_) {}
  }

  static Future<Set<int>> _readIdSet(File file) async {
    final out = <int>{};
    if (!await file.exists()) return out;
    try {
      final raw = jsonDecode(await file.readAsString());
      if (raw is List) {
        for (final v in raw) {
          final id = int.tryParse(v.toString());
          if (id != null) out.add(id);
        }
      }
    } catch (_) {}
    return out;
  }

  static double _toDouble(dynamic v, double fallback) {
    if (v is num) return v.toDouble();
    return double.tryParse(v?.toString() ?? '') ?? fallback;
  }

  static int _toInt(dynamic v, int fallback) {
    if (v is int) return v;
    if (v is num) return v.round();
    return int.tryParse(v?.toString() ?? '') ?? fallback;
  }
}
