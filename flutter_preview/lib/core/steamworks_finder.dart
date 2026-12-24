import 'dart:ffi' show Abi;
import 'dart:io';
import 'dart:typed_data';

import 'config_store.dart';
import 'steam_paths.dart';

/// Pure-Dart 64-bit Steamworks library auto-discovery (mirrors Python `steamworks.py`).
class SteamworksFinder {
  /// Returns the path to a valid 64-bit Steamworks library for this system
  /// (`steam_api64.dll` / `libsteam_api.so` / `libsteam_api.dylib`), or `null`.
  ///
  /// [mode] `steamclient` (default): Steam's own client library; a game's library only when
  /// Steam's own is missing. `game` (debug option): a game's library first, else Steam's own.
  static Future<String?> findDll({String customSteamPath = '', String mode = 'steamclient'}) async {
    if (mode == 'game') {
      final found = await _findSteamApi(customSteamPath: customSteamPath);
      return found ?? await findSteamClient(customSteamPath: customSteamPath);
    }
    final own = await findSteamClient(customSteamPath: customSteamPath);
    return own ?? await _findSteamApi(customSteamPath: customSteamPath);
  }

  /// Steam's own 64-bit client library (`<Steam>\steamclient64.dll`, `linux64/steamclient.so`,
  /// `Steam.AppBundle/…/steamclient.dylib`), or null.
  static Future<String?> findSteamClient({String customSteamPath = ''}) async {
    for (final s in SteamPaths.steamDirCandidates(customSteamPath)) {
      for (final p in SteamPaths.steamClientCandidates(s)) {
        if (await isValidLibrary(p)) return p;
      }
    }
    return null;
  }

  static Future<String?> _findSteamApi({String customSteamPath = ''}) async {
    final libName = SteamPaths.steamApiName();
    // 1. Check user data folder & app executable folder first
    final directCandidates = <String>[
      SteamPaths.join([ConfigStore.defaultDocumentsDir(), libName]),
      SteamPaths.join([File(Platform.resolvedExecutable).parent.path, libName]),
    ];
    for (final p in directCandidates) {
      if (await isValidLibrary(p)) return p;
    }

    // 2. Scan Steam library folders (prefer newest / modern SDK DLLs)
    final steamRoot = await SteamPaths.findSteamDir(customSteamPath);
    if (steamRoot == null) return null;

    final commonDirs = <Directory>[Directory(SteamPaths.join([steamRoot.path, 'steamapps', 'common']))];
    final libVdf = File(SteamPaths.join([steamRoot.path, 'steamapps', 'libraryfolders.vdf']));
    if (await libVdf.exists()) {
      try {
        final text = await libVdf.readAsString();
        for (final m in RegExp(r'"path"\s+"([^"]+)"').allMatches(text)) {
          final raw = SteamPaths.vdfPath(m.group(1)!);
          final c = Directory(SteamPaths.join([raw, 'steamapps', 'common']));
          if (await c.exists()) commonDirs.add(c);
        }
      } catch (_) {}
    }
    // macOS games keep the library deep inside their .app bundle.
    final depth = Platform.isMacOS ? 8 : (Platform.isWindows ? 3 : 4);

    String? bestPath;
    var bestSize = -1;
    var scanned = 0;

    for (final common in commonDirs) {
      if (!await common.exists()) continue;
      await for (final gameDir in common.list(followLinks: false)) {
        if (gameDir is! Directory) continue;
        final found = await _findDllInTree(gameDir, libName, maxDepth: depth);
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

  static Future<String?> _findDllInTree(Directory dir, String libName, {required int maxDepth}) async {
    if (maxDepth < 0) return null;
    try {
      await for (final entity in dir.list(followLinks: false)) {
        if (entity is File) {
          final name = entity.uri.pathSegments.isEmpty
              ? ''
              : entity.uri.pathSegments.last.toLowerCase();
          if (name == libName && await isValidLibrary(entity.path)) {
            return entity.path;
          }
        } else if (entity is Directory && maxDepth > 0) {
          final sub = await _findDllInTree(entity, libName, maxDepth: maxDepth - 1);
          if (sub != null) return sub;
        }
      }
    } catch (_) {}
    return null;
  }

  /// True when [path] is a 64-bit library this program can load: PE (AMD64) on
  /// Windows, ELF64 of this CPU on Linux, Mach-O 64 (or Universal) of this CPU on macOS.
  static Future<bool> isValidLibrary(String path, {String? os, bool? arm64}) async {
    final f = File(path);
    if (!await f.exists()) return false;
    try {
      final raf = await f.open();
      try {
        final header = await raf.read(4096);
        return await checkHeader(Uint8List.fromList(header), os: os ?? SteamPaths.currentOs, arm64: arm64 ?? _hostArm64,
            readPe: (offset) async {
          await raf.setPosition(offset);
          return Uint8List.fromList(await raf.read(6));
        });
      } finally {
        await raf.close();
      }
    } catch (_) {
      return false;
    }
  }

  static bool get _hostArm64 => Abi.current() == Abi.macosArm64 || Abi.current() == Abi.linuxArm64;

  /// Header check behind [isValidLibrary] (separate for tests).
  static Future<bool> checkHeader(Uint8List h, {required String os, required bool arm64,
      Future<Uint8List> Function(int offset)? readPe}) async {
    if (h.length < 64) return false;
    final bd = ByteData.sublistView(h);
    if (os == 'windows') {
      // MZ -> PE\0\0 -> machine 0x8664 (AMD64; Valve ships the Steam DLL for x64 only)
      if (h[0] != 0x4D || h[1] != 0x5A) return false;
      final peOffset = bd.getUint32(60, Endian.little);
      final pe = peOffset + 6 <= h.length ? Uint8List.sublistView(h, peOffset, peOffset + 6) : await readPe?.call(peOffset);
      if (pe == null || pe.length < 6 || pe[0] != 0x50 || pe[1] != 0x45 || pe[2] != 0 || pe[3] != 0) return false;
      return ByteData.sublistView(pe).getUint16(4, Endian.little) == 0x8664;
    }
    if (os == 'linux') {
      // \x7fELF, class 2 (64-bit), little endian, e_machine 62 (x86-64) or 183 (AArch64)
      if (h[0] != 0x7F || h[1] != 0x45 || h[2] != 0x4C || h[3] != 0x46 || h[4] != 2 || h[5] != 1) return false;
      return bd.getUint16(18, Endian.little) == (arm64 ? 183 : 62);
    }
    // macOS: thin Mach-O 64 or a Universal (fat) file that contains our CPU
    final want = arm64 ? 0x0100000C : 0x01000007;
    final magicLe = bd.getUint32(0, Endian.little);
    if (magicLe == 0xFEEDFACF) return bd.getUint32(4, Endian.little) == want;
    if (bd.getUint32(0, Endian.big) == 0xCAFEBABE) {
      final n = bd.getUint32(4, Endian.big);
      for (var i = 0; i < n && 8 + i * 20 + 4 <= h.length; i++) {
        if (bd.getUint32(8 + i * 20, Endian.big) == want) return true;
      }
    }
    return false;
  }
}
