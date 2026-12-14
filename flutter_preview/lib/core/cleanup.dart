import 'dart:io';

class CleanupResult {
  const CleanupResult({required this.removedShaderDirs});

  final int removedShaderDirs;
}

/// Pure-Dart Steam leftover cleaner: removes empty `steamapps/shadercache/<appid>`
/// folders for uninstalled games without ever touching genuinely installed games.
class SteamCleanupService {
  static Future<CleanupResult> cleanEmptyShaderCaches({String customSteamPath = ''}) async {
    final candidates = <String>[
      if (customSteamPath.isNotEmpty) customSteamPath,
      r'C:\Program Files (x86)\Steam',
      r'C:\Program Files\Steam',
    ];

    Directory? steamDir;
    for (final p in candidates) {
      final d = Directory(p);
      if (await d.exists()) {
        steamDir = d;
        break;
      }
    }
    if (steamDir == null) return const CleanupResult(removedShaderDirs: 0);

    final steamapps = Directory('${steamDir.path}${Platform.pathSeparator}steamapps');
    if (!await steamapps.exists()) return const CleanupResult(removedShaderDirs: 0);

    // Collect genuinely installed AppIDs from appmanifest_*.acf
    final installed = <int>{};
    await for (final entity in steamapps.list(followLinks: false)) {
      if (entity is! File) continue;
      final base = entity.uri.pathSegments.isEmpty ? '' : entity.uri.pathSegments.last;
      final m = RegExp(r'^appmanifest_(\d+)\.acf$').firstMatch(base);
      if (m != null) {
        final id = int.tryParse(m.group(1)!);
        if (id != null) installed.add(id);
      }
    }

    final shaderRoot = Directory('${steamapps.path}${Platform.pathSeparator}shadercache');
    if (!await shaderRoot.exists()) return const CleanupResult(removedShaderDirs: 0);

    var removed = 0;
    await for (final entry in shaderRoot.list(followLinks: false)) {
      if (entry is! Directory) continue;
      final base = entry.uri.pathSegments.where((s) => s.isNotEmpty).last;
      final appid = int.tryParse(base);
      if (appid == null || installed.contains(appid)) continue;
      if (await _isEmptyTree(entry)) {
        try {
          await entry.delete(recursive: true);
          removed++;
        } catch (_) {}
      }
    }
    return CleanupResult(removedShaderDirs: removed);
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
