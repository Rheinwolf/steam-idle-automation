import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

/// Pure-Dart binary reader for Steam's local `appcache/packageinfo.vdf` and `appcache/appinfo.vdf`.
/// Discovers all locally cached owned/free licenses (including titles omitted by GetOwnedGames).
class SteamVdfReader {
  static const int _pkgV27 = 0x06565527;
  static const int _pkgV28 = 0x06565528;

  /// Reads all owned AppIDs and SubIDs from `<steam>/appcache/packageinfo.vdf`.
  static Future<({Set<int> appIds, Set<int> subIds})> readPackageInfo(Directory steamDir) async {
    final appIds = <int>{};
    final subIds = <int>{};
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

        final res = _parseBinaryKv(bytes, bd, pos);
        pos = res.$2;
        final root = res.$1;
        // Look for `appids` map inside package entry
        final inner = root['$pkgId'] is Map ? root['$pkgId'] as Map : root;
        final appMap = inner['appids'];
        if (appMap is Map) {
          for (final v in appMap.values) {
            if (v is int && v > 0) appIds.add(v);
          }
        }
      }
    } catch (_) {}

    return (appIds: appIds, subIds: subIds);
  }

  /// Reads a single binary VDF KeyValues tree starting at [offset].
  static (Map<String, dynamic>, int) _parseBinaryKv(Uint8List bytes, ByteData bd, int offset) {
    final out = <String, dynamic>{};
    var pos = offset;
    while (pos < bytes.length) {
      final type = bytes[pos++];
      if (type == 0x08) {
        // End of map
        return (out, pos);
      }
      final keyRes = _readCString(bytes, pos);
      final key = keyRes.$1;
      pos = keyRes.$2;

      switch (type) {
        case 0x00: // Nested map
          final child = _parseBinaryKv(bytes, bd, pos);
          out[key] = child.$1;
          pos = child.$2;
        case 0x01: // String
          final s = _readCString(bytes, pos);
          out[key] = s.$1;
          pos = s.$2;
        case 0x02: // Int32
          if (pos + 4 > bytes.length) return (out, bytes.length);
          out[key] = bd.getInt32(pos, Endian.little);
          pos += 4;
        case 0x03: // Float32
          pos += 4;
        case 0x04: // Pointer
          pos += 4;
        case 0x05: // WString
          while (pos + 1 < bytes.length && !(bytes[pos] == 0 && bytes[pos + 1] == 0)) {
            pos += 2;
          }
          pos += 2;
        case 0x06: // Color
          pos += 4;
        case 0x07: // Uint64
          pos += 8;
        default:
          return (out, bytes.length);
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
