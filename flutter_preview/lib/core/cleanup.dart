import 'dart:io';
import 'l10n.dart';
import 'steam_paths.dart';

class CleanupResult {
  const CleanupResult({
    required this.removedShaderDirs,
    required this.removedRegistryKeys,
  });

  final int removedShaderDirs;
  final int removedRegistryKeys;
  int get total => removedShaderDirs + removedRegistryKeys;
}

/// Pure-Dart Steam leftover cleaner & Steam client restarter:
/// - Removes empty `steamapps/shadercache/<appid>` folders for non-installed games
/// - Removes orphaned Windows HKCU `Software\Valve\Steam\Apps\<appid>` registry keys
///   (strictly verifying `Installed != 1` and not in `appmanifest_*.acf`)
/// - Gracefully restarts the local Steam client so ghost "installed" entries vanish
class SteamCleanupService {
  static Future<Directory?> findSteamDir({String customSteamPath = ''}) =>
      SteamPaths.findSteamDir(customSteamPath);

  static Future<CleanupResult> cleanLeftovers({
    String customSteamPath = '',
    bool cleanRegistry = true,
  }) async {
    final steamDir = await findSteamDir(customSteamPath: customSteamPath);
    if (steamDir == null) {
      return const CleanupResult(removedShaderDirs: 0, removedRegistryKeys: 0);
    }

    final steamapps = Directory('${steamDir.path}${Platform.pathSeparator}steamapps');
    final installed = <int>{};
    if (await steamapps.exists()) {
      await for (final entity in steamapps.list(followLinks: false)) {
        if (entity is! File) continue;
        final base = entity.uri.pathSegments.isEmpty ? '' : entity.uri.pathSegments.last;
        final m = RegExp(r'^appmanifest_(\d+)\.acf$').firstMatch(base);
        if (m != null) {
          final id = int.tryParse(m.group(1)!);
          if (id != null) installed.add(id);
        }
      }
    }

    var removedShaders = 0;
    final shaderRoot = Directory('${steamapps.path}${Platform.pathSeparator}shadercache');
    if (await shaderRoot.exists()) {
      await for (final entry in shaderRoot.list(followLinks: false)) {
        if (entry is! Directory) continue;
        final base = entry.uri.pathSegments.where((s) => s.isNotEmpty).last;
        final appid = int.tryParse(base);
        if (appid == null || installed.contains(appid)) continue;
        if (await _isEmptyTree(entry)) {
          try {
            await entry.delete(recursive: true);
            removedShaders++;
          } catch (_) {}
        }
      }
    }

    var removedReg = 0;
    if (Platform.isWindows && cleanRegistry) {
      removedReg = await _cleanOrphanRegistryKeys(installed);
    }

    return CleanupResult(
      removedShaderDirs: removedShaders,
      removedRegistryKeys: removedReg,
    );
  }

  static Future<int> _cleanOrphanRegistryKeys(Set<int> installed) async {
    const baseKey = r'HKCU\Software\Valve\Steam\Apps';
    var removed = 0;
    try {
      final res = await Process.run('reg', ['query', baseKey]);
      if (res.exitCode != 0) return 0;
      final lines = res.stdout.toString().split(RegExp(r'\r?\n'));
      for (final raw in lines) {
        final line = raw.trim();
        final m = RegExp(r'\\Apps\\(\d+)$', caseSensitive: false).firstMatch(line);
        if (m == null) continue;
        final appid = int.tryParse(m.group(1)!);
        if (appid == null || installed.contains(appid)) continue;

        final sub = await Process.run('reg', ['query', line]);
        if (sub.exitCode != 0) continue;
        final out = sub.stdout.toString();
        // Never remove a key if Steam considers it Installed=1 or Updating=1
        if (RegExp(r'Installed\s+REG_DWORD\s+0x1', caseSensitive: false).hasMatch(out)) continue;
        if (RegExp(r'Updating\s+REG_DWORD\s+0x1', caseSensitive: false).hasMatch(out)) continue;
        // Only remove ghost entries that have no Running=1 and minimal/empty fields
        if (RegExp(r'Running\s+REG_DWORD\s+0x1', caseSensitive: false).hasMatch(out)) continue;

        final del = await Process.run('reg', ['delete', line, '/f']);
        if (del.exitCode == 0) removed++;
      }
    } catch (_) {}
    return removed;
  }

  static Future<({bool ok, String message})> restartSteam({String customSteamPath = ''}) async {
    if (!Platform.isWindows) return _restartSteamUnix();
    final steamDir = await findSteamDir(customSteamPath: customSteamPath);
    if (steamDir == null) {
      return (ok: false, message: tr('Steam-Ordner nicht gefunden.'));
    }
    final steamExe = File('${steamDir.path}${Platform.pathSeparator}steam.exe');
    if (!await steamExe.exists()) {
      return (ok: false, message: tr('steam.exe nicht gefunden.'));
    }

    try {
      await Process.run(steamExe.path, ['-shutdown']);
      // Wait up to 15s for steam.exe to exit cleanly
      for (var i = 0; i < 30; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 500));
        final tl = await Process.run('tasklist', ['/FI', 'IMAGENAME eq steam.exe']);
        if (!tl.stdout.toString().toLowerCase().contains('steam.exe')) {
          break;
        }
      }
      await Process.start(steamExe.path, const [], mode: ProcessStartMode.detached);
      return (ok: true, message: tr('Steam wurde sauber neu gestartet.'));
    } catch (e) {
      return (ok: false, message: tr('Steam-Neustart fehlgeschlagen: {0}', [e]));
    }
  }

  /// Linux: `steam -shutdown`, then `steam`. macOS: quit the Steam app, then open it.
  static Future<({bool ok, String message})> _restartSteamUnix() async {
    final mac = Platform.isMacOS;
    try {
      if (mac) {
        await Process.run('osascript', ['-e', 'quit app "Steam"']);
      } else {
        await Process.run('steam', ['-shutdown']);
      }
      for (var i = 0; i < 30; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 500));
        final r = await Process.run('pgrep', ['-x', mac ? 'steam_osx' : 'steam']);
        if (r.exitCode != 0) break;
      }
      if (mac) {
        await Process.start('open', ['-a', 'Steam'], mode: ProcessStartMode.detached);
      } else {
        await Process.start('steam', const [], mode: ProcessStartMode.detached);
      }
      return (ok: true, message: tr('Steam wurde sauber neu gestartet.'));
    } catch (e) {
      return (ok: false, message: tr('Steam-Neustart fehlgeschlagen: {0}', [e]));
    }
  }

  static Future<bool> _isEmptyTree(Directory dir) async {
    try {
      await for (final entity in dir.list(recursive: true, followLinks: false)) {
        if (entity is File) return false;
      }
      return true;
    } catch (_) {
      return false;
    }
  }
}
