import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'licence.dart';

/// Metadata for a single locally cached Steam app from `appinfo.vdf`.
class LocalAppMeta {
  const LocalAppMeta({required this.appid, required this.name, required this.type});

  final int appid;
  final String name;
  final String type; // "game", "application", "tool", "dlc", etc.
}

/// Pure-Dart binary & text reader for Steam's local cache files:
/// - `appcache/packageinfo.vdf` (v27/v28): all owned & free AppIDs + SubIDs
/// - `appcache/appinfo.vdf` (v27/v28/v29 with string table): real game names & types
/// - `config/loginusers.vdf`: auto-detected SteamID64
/// - `userdata/<accountId>/config/localconfig.vdf`: local playtimes (minutes)
class SteamVdfReader {
  static const int _pkgV27 = 0x06565527;
  static const int _pkgV28 = 0x06565528;
  static const int _appV27 = 0x07564427;
  static const int _appV28 = 0x07564428;
  static const int _appV29 = 0x07564429;
  // Steam client 12/2026+: appcache/appinfo/appinfo_00.vdf … appinfo_ff.vdf
  static const int _appShard = 0x0756442A;
  static const int _shardHeader = 44; // magic, universe, shard, shardCount, entries, indexSize, strings, strtabSize, dataSize, 8 bytes
  static const int _shardBlobSkip = 20; // each app blob starts with a 20-byte SHA-1
  static const int _steamId64Base = 76561197960265728;

  static const Set<String> playableTypes = {'game', 'application', 'tool'};

  /// Reads all owned AppIDs and SubIDs from `<steam>/appcache/packageinfo.vdf`.
  ///
  /// [weekends] and [licensed] (v4.1.8, licence.dart) are filled with the games only a free weekend covers (and its
  /// end), and with those that have an ordinary package. Package 0 (tools for everybody) counts for neither.
  static Future<({Set<int> appIds, Set<int> subIds})> readPackageInfo(Directory steamDir,
      {Map<int, double>? weekends, Set<int>? licensed}) async {
    final appIds = <int>{};
    final subIds = <int>{};
    var broken = false;
    final lasting = <int>{};
    final ends = <int, double>{};
    final file = File('${steamDir.path}${Platform.pathSeparator}appcache${Platform.pathSeparator}packageinfo.vdf');
    if (!await file.exists()) return (appIds: appIds, subIds: subIds);

    try {
      final bytes = await file.readAsBytes();
      if (bytes.length < 16) return (appIds: appIds, subIds: subIds);
      final bd = ByteData.sublistView(bytes);
      final magic = bd.getUint32(0, Endian.little);
      if (magic != _pkgV27 && magic != _pkgV28) {
        return (appIds: appIds, subIds: subIds);
      }

      var pos = 8; // magic (4) + universe (4)
      while (pos + 4 <= bytes.length) {
        final pkgId = bd.getUint32(pos, Endian.little);
        pos += 4;
        if (pkgId == 0xFFFFFFFF) break;
        subIds.add(pkgId);

        // hash (20) + change_number (4) + optional pics_token (8 for v28)
        pos += 24 + (magic == _pkgV28 ? 8 : 0);
        if (pos >= bytes.length) break;

        final res = _parseBinaryKv(bytes, bd, pos, null);
        pos = res.$2;
        final root = res.$1;
        final inner = root['$pkgId'] is Map ? root['$pkgId'] as Map : root;
        final appMap = inner['appids'];
        final end = Licence.weekendEnd(inner);
        if (appMap is Map) {
          for (final v in appMap.values) {
            if (v is! int || v <= 0) continue;
            appIds.add(v);
            if (pkgId == 0) continue;
            end == null ? lasting.add(v) : ends[v] = math.max(ends[v] ?? 0, end);
          }
        }
      }
    } catch (_) {
      broken = true;
    }
    licensed?.addAll({...lasting, if (broken) ...ends.keys});
    // a half-read file could hide the package that lasts
    if (!broken) weekends?.addAll({...ends}..removeWhere((id, _) => lasting.contains(id)));

    return (appIds: appIds, subIds: subIds);
  }

  /// Reads real app names & types from Steam's local app cache: the sharded
  /// `<steam>/appcache/appinfo/appinfo_*.vdf` files of newer Steam clients and the
  /// classic single `<steam>/appcache/appinfo.vdf` (v27, v28, v29).
  static Future<Map<int, LocalAppMeta>> readAppInfo(
    Directory steamDir, {
    Set<int>? onlyAppIds,
  }) async {
    final sep = Platform.pathSeparator;
    final out = <int, LocalAppMeta>{};
    final shardDir = Directory('${steamDir.path}${sep}appcache${sep}appinfo');
    if (await shardDir.exists()) {
      try {
        final shards = await shardDir
            .list()
            .where((e) => e is File && RegExp(r'appinfo_[0-9a-fA-F]+\.vdf$').hasMatch(e.path))
            .cast<File>()
            .toList();
        shards.sort((a, b) => a.path.compareTo(b.path));
        for (final f in shards) {
          try {
            readAppInfoShard(await f.readAsBytes(), out, onlyAppIds: onlyAppIds);
          } catch (_) {}
        }
      } catch (_) {}
    }
    final legacy = await _readAppInfoFile(
      File('${steamDir.path}${sep}appcache${sep}appinfo.vdf'),
      onlyAppIds: onlyAppIds,
    );
    legacy.forEach((k, v) => out.putIfAbsent(k, () => v));
    return out;
  }

  /// Parses one `appinfo_XX.vdf` shard (format 0x0756442A): 44-byte header, a
  /// fixed-size index (appid, data offset, size, ...), a string table and a data
  /// area whose blobs are a SHA-1 followed by binary VDF keyed by the string table.
  static void readAppInfoShard(
    Uint8List bytes,
    Map<int, LocalAppMeta> out, {
    Set<int>? onlyAppIds,
  }) {
    if (bytes.length < _shardHeader) return;
    final bd = ByteData.sublistView(bytes);
    int u32(int o) => bd.getUint32(o, Endian.little);
    if (u32(0) != _appShard) return;
    final count = u32(16);
    final indexSize = u32(20);
    final strCount = u32(24);
    final strtabSize = u32(28);
    final dataSize = u32(32);
    if (count == 0 || indexSize % count != 0) return;
    final stride = indexSize ~/ count;
    final strtabOff = _shardHeader + indexSize;
    final dataOff = strtabOff + strtabSize;
    if (stride < 12 || dataOff > bytes.length) return;
    final strings = <String>[];
    var p = strtabOff;
    while (strings.length < strCount && p < dataOff) {
      final r = _readCString(bytes, p);
      strings.add(r.$1);
      p = r.$2;
    }
    final dataEnd = (dataOff + dataSize) < bytes.length ? dataOff + dataSize : bytes.length;
    for (var i = 0; i < count; i++) {
      final e = _shardHeader + i * stride;
      final appid = u32(e);
      final off = u32(e + 4);
      final size = u32(e + 8);
      final start = dataOff + off;
      if (appid == 0 || size <= _shardBlobSkip || start + size > dataEnd) continue;
      if (onlyAppIds != null && !onlyAppIds.contains(appid)) continue;
      try {
        final res = _parseBinaryKv(bytes, bd, start + _shardBlobSkip, strings, limit: start + size);
        _addMeta(appid, res.$1, out);
      } catch (_) {}
    }
  }

  static void _addMeta(int appid, Map<String, dynamic> root, Map<int, LocalAppMeta> out) {
    final appinfo = root['appinfo'] is Map ? root['appinfo'] as Map : root;
    final common = appinfo['common'];
    if (common is Map) {
      final rawName = (common['name'] ?? '').toString().trim();
      final rawType = (common['type'] ?? '').toString().trim().toLowerCase();
      if (rawName.isNotEmpty) {
        out[appid] = LocalAppMeta(
          appid: appid,
          name: rawName,
          type: rawType.isEmpty ? 'game' : rawType,
        );
      }
    }
  }

  static Future<Map<int, LocalAppMeta>> _readAppInfoFile(
    File file, {
    Set<int>? onlyAppIds,
  }) async {
    final out = <int, LocalAppMeta>{};
    if (!await file.exists()) return out;

    try {
      final bytes = await file.readAsBytes();
      if (bytes.length < 16) return out;
      final bd = ByteData.sublistView(bytes);
      final magic = bd.getUint32(0, Endian.little);
      if (magic != _appV27 && magic != _appV28 && magic != _appV29) return out;

      var pos = 8; // magic + universe
      List<String>? stringTable;
      if (magic == _appV29) {
        final tableOffset = bd.getInt64(pos, Endian.little);
        pos += 8;
        if (tableOffset > 0 && tableOffset + 4 <= bytes.length) {
          stringTable = _readStringTable(bytes, bd, tableOffset);
        }
      }

      // Header fields after appid(4) + size(4):
      // v27: info_state(4)+last_updated(4)+access_token(8)+sha1(20)+change(4) = 40
      // v28/v29: + binary_sha1(20) = 60
      final entryMetaLen = (magic == _appV27) ? 40 : 60;

      while (pos + 8 <= bytes.length) {
        final appid = bd.getUint32(pos, Endian.little);
        pos += 4;
        if (appid == 0) break;
        final size = bd.getUint32(pos, Endian.little);
        pos += 4;
        final nextEntry = pos + size;
        if (nextEntry > bytes.length) break;

        if (onlyAppIds == null || onlyAppIds.contains(appid)) {
          final kvStart = pos + entryMetaLen;
          if (kvStart < nextEntry) {
            final res = _parseBinaryKv(bytes, bd, kvStart, stringTable, limit: nextEntry);
            _addMeta(appid, res.$1, out);
          }
        }
        pos = nextEntry;
      }
    } catch (_) {}

    return out;
  }

  /// Auto-detects the most recently logged-in SteamID64 from `<steam>/config/loginusers.vdf`.
  static Future<String?> detectSteamId64(Directory steamDir) async {
    final file = File('${steamDir.path}${Platform.pathSeparator}config${Platform.pathSeparator}loginusers.vdf');
    if (!await file.exists()) return null;
    try {
      final text = await file.readAsString();
      // Find blocks of `"7656119..." { ... "MostRecent" "1" ... }`
      final idRe = RegExp(r'"(7656119\d{10})"\s*\{([^}]*)\}', multiLine: true);
      String? fallback;
      for (final m in idRe.allMatches(text)) {
        final sid = m.group(1)!;
        final body = m.group(2)!;
        fallback ??= sid;
        if (RegExp(r'"MostRecent"\s+"1"', caseSensitive: false).hasMatch(body)) {
          return sid;
        }
      }
      return fallback;
    } catch (_) {
      return null;
    }
  }

  /// Reads local playtime (in minutes) per AppID from `userdata/<accountId>/config/localconfig.vdf`.
  static Future<Map<int, double>> readLocalPlaytimes(Directory steamDir, String steamId64) async {
    final out = <int, double>{};
    final sid = int.tryParse(steamId64.trim());
    if (sid == null || sid <= _steamId64Base) return out;
    final accountId = sid - _steamId64Base;
    final file = File(
      '${steamDir.path}${Platform.pathSeparator}userdata${Platform.pathSeparator}$accountId${Platform.pathSeparator}config${Platform.pathSeparator}localconfig.vdf',
    );
    if (!await file.exists()) return out;

    try {
      final text = await file.readAsString();
      // Match `"apps" { ... "<appid>" { ... "Playtime" "<minutes>" ... } }`
      final entryRe = RegExp(
        r'"(\d+)"\s*\{[^{}]*?"Playtime"\s+"(\d+)"',
        caseSensitive: false,
        dotAll: true,
      );
      for (final m in entryRe.allMatches(text)) {
        final aid = int.tryParse(m.group(1)!);
        final mins = double.tryParse(m.group(2)!);
        if (aid != null && aid > 0 && mins != null && mins > 0) {
          out[aid] = mins;
        }
      }
    } catch (_) {}
    return out;
  }

  /// AppID -> when it was last started (Unix time), from Steam's `localconfig.vdf`.
  /// Steam writes 0 or 86400 for "never"; those games are left out.
  static Future<Map<int, int>> readLastPlayed(File file) async {
    final out = <int, int>{};
    try {
      final text = utf8.decode(await file.readAsBytes(), allowMalformed: true);
      for (final (id, block) in _localAppBlocks(text)) {
        final when = int.tryParse(_lastPlayed.firstMatch(block)?.group(1) ?? '') ?? 0;
        if (when > 86400 && when > (out[id] ?? 0)) out[id] = when;
      }
    } catch (_) {}
    return out;
  }

  static final _lastPlayed = RegExp(r'"LastPlayed"\s+"(\d+)"', caseSensitive: false);
  static final _vdfToken = RegExp(r'"([^"\\]*(?:\\.[^"\\]*)*)"|\{|\}');

  /// (AppID, its block) for every game in the "apps" sections.
  static Iterable<(int, String)> _localAppBlocks(String text) sync* {
    for (final start in RegExp(r'"apps"\s*\{', caseSensitive: false).allMatches(text)) {
      var depth = 0, from = 0;
      int? id;
      for (final tok in _vdfToken.allMatches(text, start.end)) {
        if (tok[0] == '{') {
          if (depth++ == 0) from = tok.end;
        } else if (tok[0] == '}') {
          if (depth == 0) break; // the end of "apps"
          if (--depth == 0 && id != null) {
            yield (id, text.substring(from, tok.start));
            id = null;
          }
        } else if (depth == 0) {
          id = int.tryParse(tok[1]!);
        }
      }
    }
  }

  static List<String> _readStringTable(Uint8List bytes, ByteData bd, int offset) {
    final count = bd.getUint32(offset, Endian.little);
    var pos = offset + 4;
    final list = <String>[];
    for (var i = 0; i < count && pos < bytes.length; i++) {
      final res = _readCString(bytes, pos);
      list.add(res.$1);
      pos = res.$2;
    }
    return list;
  }

  static (Map<String, dynamic>, int) _parseBinaryKv(
    Uint8List bytes,
    ByteData bd,
    int offset,
    List<String>? stringTable, {
    int? limit,
  }) {
    final end = limit ?? bytes.length;
    final out = <String, dynamic>{};
    var pos = offset;
    while (pos < end) {
      final type = bytes[pos++];
      if (type == 0x08 || type == 0x0B) {
        return (out, pos);
      }
      String key;
      if (stringTable != null) {
        if (pos + 4 > end) return (out, end);
        final idx = bd.getUint32(pos, Endian.little);
        pos += 4;
        key = (idx < stringTable.length) ? stringTable[idx] : '';
      } else {
        final keyRes = _readCString(bytes, pos);
        key = keyRes.$1;
        pos = keyRes.$2;
      }

      switch (type) {
        case 0x00:
          final child = _parseBinaryKv(bytes, bd, pos, stringTable, limit: end);
          out[key] = child.$1;
          pos = child.$2;
        case 0x01:
          final s = _readCString(bytes, pos);
          out[key] = s.$1;
          pos = s.$2;
        case 0x02:
          if (pos + 4 > end) return (out, end);
          out[key] = bd.getInt32(pos, Endian.little);
          pos += 4;
        case 0x03:
          pos += 4;
        case 0x04:
          pos += 4;
        case 0x05:
          while (pos + 1 < end && !(bytes[pos] == 0 && bytes[pos + 1] == 0)) {
            pos += 2;
          }
          pos += 2;
        case 0x06:
          pos += 4;
        case 0x07:
        case 0x0A:
          pos += 8;
        default:
          return (out, end);
      }
    }
    return (out, pos);
  }

  static (String, int) _readCString(Uint8List bytes, int start) {
    var end = start;
    while (end < bytes.length && bytes[end] != 0) {
      end++;
    }
    final text = utf8.decode(bytes.sublist(start, end), allowMalformed: true);
    return (text, end < bytes.length ? end + 1 : end);
  }
}
