import 'dart:io';
import 'dart:typed_data';

import 'config_store.dart';

/// Pure-Dart 64-bit Steamworks library auto-discovery (mirrors Python `steamworks.py`).
class SteamworksFinder {
  /// Returns the path to a valid 64-bit `steam_api64.dll` (Windows), or `null` if not found.
  ///
  /// #17: when no game ships one, Steam's own `steamclient64.dll` is used instead.
  /// [mode] `steamclient` skips the search and always uses Steam's own library.
  static Future<String?> findDll({String customSteamPath = '', String mode = 'auto'}) async {
    if (!Platform.isWindows) return null;
    if (mode == 'steamclient') return findSteamClient(customSteamPath: customSteamPath);
    final found = await _findSteamApi(customSteamPath: customSteamPath);
    return found ?? await findSteamClient(customSteamPath: customSteamPath);
  }

  /// Steam's own 64-bit client library (`<Steam>\steamclient64.dll`), or null.
  static Future<String?> findSteamClient({String customSteamPath = ''}) async {
    for (final s in _steamDirs(customSteamPath)) {
      final p = '$s\\steamclient64.dll';
      if (await _isValidPe64Dll(p)) return p;
    }
    return null;
  }

  static List<String> _steamDirs(String customSteamPath) => <String>[
        if (customSteamPath.isNotEmpty) customSteamPath,
        r'C:\Program Files (x86)\Steam',
        r'C:\Program Files\Steam',
      ];

  static Future<String?> _findSteamApi({String customSteamPath = ''}) async {
    // 1. Check user data folder & app executable folder first
    final directCandidates = <String>[
      '${ConfigStore.defaultDocumentsDir()}\\steam_api64.dll',
      '${File(Platform.resolvedExecutable).parent.path}\\steam_api64.dll',
    ];
    for (final p in directCandidates) {
      if (await _isValidPe64Dll(p)) return p;
    }

    // 2. Scan Steam library folders (prefer newest / modern SDK DLLs)
    final steamDirs = _steamDirs(customSteamPath);

    Directory? steamRoot;
    for (final s in steamDirs) {
      final d = Directory(s);
      if (await d.exists()) {
        steamRoot = d;
        break;
      }
    }
    if (steamRoot == null) return null;

    final commonDirs = <Directory>[Directory('${steamRoot.path}\\steamapps\\common')];
    final libVdf = File('${steamRoot.path}\\steamapps\\libraryfolders.vdf');
    if (await libVdf.exists()) {
      try {
        final text = await libVdf.readAsString();
        for (final m in RegExp(r'"path"\s+"([^"]+)"').allMatches(text)) {
          final raw = m.group(1)!.replaceAll(r'\\', r'\');
          final c = Directory('$raw\\steamapps\\common');
          if (await c.exists()) commonDirs.add(c);
        }
      } catch (_) {}
    }

    String? bestPath;
    var bestSize = -1;
    var scanned = 0;

    for (final common in commonDirs) {
      if (!await common.exists()) continue;
      await for (final gameDir in common.list(followLinks: false)) {
        if (gameDir is! Directory) continue;
        final found = await _findDllInTree(gameDir, maxDepth: 3);
        if (found != null) {
          scanned++;
          final sz = await File(found).length();
          if (sz > bestSize) {
            bestSize = sz;
            bestPath = found;
          }
          // Modern 64-bit steam_api64.dll (>= 250 KB) supports SteamAPI_InitFlat
          if (sz >= 260000 || scanned >= 8) {
            return bestPath;
          }
        }
      }
    }
    return bestPath;
  }

  static Future<String?> _findDllInTree(Directory dir, {required int maxDepth}) async {
    if (maxDepth < 0) return null;
    try {
      await for (final entity in dir.list(followLinks: false)) {
        if (entity is File) {
          final name = entity.uri.pathSegments.isEmpty
              ? ''
              : entity.uri.pathSegments.last.toLowerCase();
          if (name == 'steam_api64.dll' && await _isValidPe64Dll(entity.path)) {
            return entity.path;
          }
        } else if (entity is Directory && maxDepth > 0) {
          final sub = await _findDllInTree(entity, maxDepth: maxDepth - 1);
          if (sub != null) return sub;
        }
      }
    } catch (_) {}
    return null;
  }

  /// Verifies PE header (`MZ` -> `PE\0\0` -> machine `0x8664` AMD64).
  static Future<bool> _isValidPe64Dll(String path) async {
    final f = File(path);
    if (!await f.exists()) return false;
    try {
      final raf = await f.open();
      try {
        final header = await raf.read(64);
        if (header.length < 64 || header[0] != 0x4D || header[1] != 0x5A) return false;
        final peOffset = ByteData.sublistView(header).getUint32(60, Endian.little);
        await raf.setPosition(peOffset);
        final pe = await raf.read(6);
        if (pe.length < 6 || pe[0] != 0x50 || pe[1] != 0x45 || pe[2] != 0 || pe[3] != 0) {
          return false;
        }
        final machine = ByteData.sublistView(pe).getUint16(4, Endian.little);
        return machine == 0x8664;
      } finally {
        await raf.close();
      }
    } catch (_) {
      return false;
    }
  }
}
