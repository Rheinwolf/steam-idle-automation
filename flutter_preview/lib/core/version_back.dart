// v4.6.3: go back to an older version, from the change log window. Same rules as
// `src/steam_idle/version_back.py`, checked with `tests/fixtures/shared/version_back.json`.
//
// The files are swapped like for an update. Around it: the old program would update itself again at
// once, may drop settings it does not know and may stumble over newer files. So its automatic updates
// are switched off, all settings are noted (and filled in again when this version comes back), a copy
// of the data folder is kept, and a warning says so before anything happens.
import 'dart:convert';
import 'dart:io';

import 'config_store.dart';
import 'debug_log.dart';
import 'folder_move.dart';
import 'safe_store.dart';
import 'update_auto.dart';
import 'updater.dart';

/// This version is in the change log, but there is no release of it on GitHub.
class VersionMissing implements Exception {
  const VersionMissing(this.version);
  final String version;
}

/// No copy, so nothing else was touched either.
class BackupFailed implements Exception {
  const BackupFailed(this.reason);
  final String reason;
  @override
  String toString() => reason;
}

class VersionBack {
  static const int waitSeconds = 10; // on purpose no setting: nobody should skip the warning
  static const String secretsSince = '3.7.9'; // older ones cannot open the encrypted API key and Steam login
  static const String noteFile = 'version_back_flutter.json';
  static const String backups = 'version_backups'; // also in folder_move.dart
  static const String stay = 'stay', quiet = 'quiet', keep = 'keep';
  static const List<String> switches = ['update_mode', 'update_auto_download', 'check_updates'];

  static final RegExp _backupName = RegExp(r'^v\d+\.\d+\.\d+-(\d{8}-\d{6}(?:-\d+)?)$');
  static const Set<String> _skipDirs = {'steam_login_profile', backups}; // a whole browser profile; the login is in config.json
  static final RegExp _skipFiles =
      RegExp(r'^(?:(?:update_handoff|update_leftovers|version_back)_\w+\.json.*|resume\.json.*)$', caseSensitive: false);

  static String _in(String folder, String name) => '$folder${Platform.pathSeparator}$name';

  // -- which versions, which warnings ----------------------------------------------------------
  /// Older than the installed one and completely built.
  static bool possible(String version, String installed, [Iterable<String> unfinished = const []]) =>
      AppUpdater.isNewer(installed, version) &&
      !unfinished.contains(version) &&
      AppUpdater.parseVersion(version).any((n) => n > 0);

  /// Text keys of what the person has to know, the most important first.
  static List<String> warnings(String version, {required bool swap}) => [
        'vb_warn_data',
        if (AppUpdater.isNewer(secretsSince, version)) 'vb_warn_secrets',
        swap ? 'vb_warn_swap' : 'vb_warn_page',
      ];

  /// The release of exactly this version, with its files.
  static Future<UpdateInfo> find(String version, String installed, {HttpClient? client}) async {
    final number = AppUpdater.parseVersion(version).join('.');
    final http = client ?? HttpClient();
    http.connectionTimeout = const Duration(seconds: 10);
    try {
      final req = await http.getUrl(Uri.parse('https://api.github.com/repos/${AppUpdater.repo}/releases/tags/v$number'));
      req.headers.set(HttpHeaders.acceptHeader, 'application/vnd.github+json');
      req.headers.set(HttpHeaders.userAgentHeader, 'SteamIdleAutomation-Flutter/$installed');
      final resp = await req.close().timeout(const Duration(seconds: 15));
      final text = await resp.transform(utf8.decoder).join();
      if (resp.statusCode == 404) throw VersionMissing(number);
      if (resp.statusCode != 200) throw HttpException('GitHub HTTP ${resp.statusCode}');
      final data = jsonDecode(text);
      final info = data is Map<String, dynamic> ? AppUpdater.parseRelease(data) : null;
      if (info == null || info.version != number) throw const FormatException('unexpected answer from GitHub');
      return info;
    } finally {
      if (client == null) http.close(force: true);
    }
  }

  // -- the copy of the data folder -------------------------------------------------------------
  /// Copies settings and lists to `version_backups`; no caches, they are loaded again.
  static Future<String> backup(String dataDir, String version, {int keep = 5, DateTime? now}) async {
    final shelf = _in(dataDir, backups), t = now ?? DateTime.now();
    String two(int n) => '$n'.padLeft(2, '0');
    final name = 'v$version-${t.year}${two(t.month)}${two(t.day)}-${two(t.hour)}${two(t.minute)}${two(t.second)}';
    var target = Directory(_in(shelf, name));
    for (var n = 2; target.existsSync(); n++) {
      target = Directory(_in(shelf, '$name-$n'));
    }
    try {
      await target.create(recursive: true);
      for (final rel in filesOf(kData, dataDir).toList()) {
        if (rel.split(Platform.pathSeparator).any(_skipDirs.contains) || _skipFiles.hasMatch(rel)) continue;
        final goal = File(_in(target.path, rel));
        await goal.parent.create(recursive: true);
        await File(_in(dataDir, rel)).copy(goal.path);
      }
    } on FileSystemException catch (e) {
      try {
        target.deleteSync(recursive: true); // half a copy is worse than none
      } catch (_) {}
      throw BackupFailed(e.toString());
    }
    _prune(shelf, keep, target.path);
    DebugLogger.instance.info('update', 'copy of settings and lists: ${target.path}');
    return target.path;
  }

  /// Only folders with a name of ours, oldest first, never the one just made.
  static void _prune(String shelf, int keep, String newest) {
    String? stamp(Directory d) => _backupName.firstMatch(d.path.split(Platform.pathSeparator).last)?.group(1);
    try {
      final found = [
        for (final d in Directory(shelf).listSync(followLinks: false))
          if (d is Directory && d.path != newest && stamp(d) != null) d,
      ]..sort((a, b) => stamp(b)!.compareTo(stamp(a)!));
      for (final d in found.skip(keep > 1 ? keep - 1 : 0)) {
        d.deleteSync(recursive: true);
      }
    } on FileSystemException {
      return; // one too many does no harm
    }
  }

  // -- the note for the way up -----------------------------------------------------------------
  /// The update switches for the old version. Those before v4.2.0 only know `update_auto_download`.
  static Map<String, Object?> held(Map<String, dynamic> settings, String choice) {
    if (choice == keep) return {};
    final tell = settings['check_updates'] != false || settings['update_mode'] != kUpdateOff;
    return {'update_mode': kUpdateOff, 'update_auto_download': false, 'check_updates': choice == stay && tell};
  }

  /// [old]: the note of an earlier step down. It knows more settings than the config of today.
  static Map<String, dynamic> makeNote(Map<String, dynamic> config, String to, String choice, String installed,
      [Map<String, dynamic>? old]) {
    final more = old?['settings'];
    final before = more is Map && AppUpdater.isNewer('${old!['from']}', installed);
    return {
      'from': before ? '${old['from']}' : installed,
      'held': held(config, choice),
      'settings': <String, dynamic>{
        if (before) ...more.cast<String, dynamic>(),
        for (final MapEntry(:key, :value) in config.entries)
          if (!before || !switches.contains(key)) key: value,
      },
      'to': to,
    };
  }

  /// The config of today plus what the old version dropped. What it knew stays as it is now.
  static Map<String, dynamic> filled(Map<String, dynamic> config, Map<String, dynamic> note) {
    final before = note['settings'] is Map ? (note['settings'] as Map).cast<String, dynamic>() : <String, dynamic>{};
    final out = {...before, ...config};
    final switched = note['held'];
    if (switched is Map &&
        switched.isNotEmpty &&
        switched.entries.every((e) => !config.containsKey(e.key) || config[e.key] == e.value)) {
      for (final key in switches) {
        // nobody touched them meanwhile: as they were before
        before.containsKey(key) ? out[key] = before[key] : out.remove(key);
      }
    }
    return out;
  }

  static bool due(Map<String, dynamic> note, String installed) =>
      !AppUpdater.isNewer('${note['from'] ?? ''}', installed);

  static Future<Map<String, dynamic>?> _read(String path) async {
    final got = await SafeStore.readJson(path, expect: (v) => v is Map);
    return got is Map ? got.cast<String, dynamic>() : null;
  }

  /// Last step before the old version starts: note everything, then switch its updates off.
  /// Returns the switches as they are now.
  static Future<Map<String, Object?>> hold(String dataDir, String to, String choice, String installed) async {
    final file = _in(dataDir, noteFile);
    final config = await _read(_in(dataDir, 'config.json')) ?? {};
    final note = makeNote(config, to, choice, installed, File(file).existsSync() ? await _read(file) : null);
    await SafeStore.atomicWriteJson(file, note, keepBackup: false);
    final now = (note['held'] as Map).cast<String, Object?>();
    if (now.isNotEmpty) await ConfigStore.savePatch(now, customDir: dataDir);
    return now;
  }

  /// Before the settings are read at every start. True: gaps an older version left were filled.
  static Future<bool> comeBack(String dataDir, String installed) async {
    final file = File(_in(dataDir, noteFile));
    if (!file.existsSync()) return false;
    try {
      final note = await _read(file.path);
      if (note != null) {
        if (!due(note, installed)) return false;
        final path = _in(dataDir, 'config.json');
        final config = await _read(path);
        if (config != null) {
          await SafeStore.atomicWriteJson(path, filled(config, note));
          SafeStore.forget(path);
          DebugLogger.instance.info('update', 'back from v${note['to']}: settings it did not know are there again');
        }
      }
      file.deleteSync();
      return note != null;
    } catch (e) {
      // the program must start; it tries again next time
      DebugLogger.instance.warn('update', 'settings from before going back not restored: $e');
      return false;
    }
  }
}
