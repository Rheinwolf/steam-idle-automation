import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

/// Protected ("server-only") achievements from Steam's local schema cache
/// (`appcache/stats/UserGameStatsSchema_<appid>.bin`).
///
/// An achievement whose `permission` has one of the two low bits set can only
/// be granted by the game's own server; Steam silently ignores a client-side
/// unlock. Steam Achievement Manager shows these as "protected". Both apps and
/// the worker skip them instead of trying again and again. Same rules as
/// `library.parse_protected_achievements` in the Python app.
class AchSchema {
  static const int protectedMask = 3;

  /// `(protected API names, achievement count)` of one schema blob.
  static (Set<String>, int) parseProtected(Uint8List bytes, int appid) {
    final bd = ByteData.sublistView(bytes);
    final Map<String, dynamic> kv;
    try {
      kv = _parse(bytes, bd, 0).$1;
    } catch (_) {
      return (<String>{}, 0);
    }
    final rootAny = kv['$appid'] ?? (kv.isNotEmpty ? kv.values.first : null);
    final root = rootAny is Map<String, dynamic> ? rootAny : const <String, dynamic>{};
    final stats = root['stats'];
    final names = <String>{};
    var total = 0;
    if (stats is! Map<String, dynamic>) return (names, 0);
    stats.forEach((statId, sdef) {
      if (sdef is! Map<String, dynamic>) return;
      final bits = sdef['bits'];
      if (bits is! Map<String, dynamic> || bits.isEmpty) return;
      final statPerm = _asInt(sdef['permission']);
      bits.forEach((bitId, bdef) {
        if (bdef is! Map<String, dynamic>) return;
        total++;
        final perm = _asInt(bdef['permission']) | statPerm;
        if (perm & protectedMask != 0) {
          final n = bdef['name'];
          names.add(n is String && n.isNotEmpty ? n : '${statId}_$bitId');
        }
      });
    });
    return (names, total);
  }

  static File schemaFile(Directory steamDir, int appid) => File(
      '${steamDir.path}${Platform.pathSeparator}appcache${Platform.pathSeparator}stats'
      '${Platform.pathSeparator}UserGameStatsSchema_$appid.bin');

  /// Protected names of one game; empty when the schema is not cached.
  static Set<String> readProtectedSync(Directory steamDir, int appid) {
    try {
      final f = schemaFile(steamDir, appid);
      if (!f.existsSync()) return <String>{};
      return parseProtected(f.readAsBytesSync(), appid).$1;
    } catch (_) {
      return <String>{};
    }
  }

  /// `appid -> number of protected achievements` for every cached schema (only > 0).
  static Future<Map<int, int>> readProtectedCounts(Directory steamDir) async {
    final out = <int, int>{};
    final dir = Directory('${steamDir.path}${Platform.pathSeparator}appcache${Platform.pathSeparator}stats');
    if (!await dir.exists()) return out;
    final re = RegExp(r'UserGameStatsSchema_(\d+)\.bin$');
    await for (final ent in dir.list(followLinks: false)) {
      if (ent is! File) continue;
      final m = re.firstMatch(ent.path);
      if (m == null) continue;
      final appid = int.parse(m.group(1)!);
      try {
        final names = parseProtected(await ent.readAsBytes(), appid).$1;
        if (names.isNotEmpty) out[appid] = names.length;
      } catch (_) {}
    }
    return out;
  }

  /// One binary-KV file as a map, keys in lower case. Throws on broken data.
  static Map<String, dynamic> parseKv(Uint8List bytes) => _parse(bytes, ByteData.sublistView(bytes), 0).$1;

  static int _asInt(Object? v) {
    if (v is int) return v;
    if (v is String) return int.tryParse(v) ?? 0;
    return 0;
  }

  // Small binary-KV reader (keys lower-cased like the Python reader).
  static (Map<String, dynamic>, int) _parse(Uint8List b, ByteData bd, int pos) {
    final out = <String, dynamic>{};
    while (pos < b.length) {
      final type = b[pos++];
      if (type == 0x08 || type == 0x0B) return (out, pos);
      final k = _cstr(b, pos);
      final key = k.$1.toLowerCase();
      pos = k.$2;
      switch (type) {
        case 0x00:
          final c = _parse(b, bd, pos);
          out[key] = c.$1;
          pos = c.$2;
        case 0x01:
          final s = _cstr(b, pos);
          out[key] = s.$1;
          pos = s.$2;
        case 0x02:
          out[key] = bd.getInt32(pos, Endian.little);
          pos += 4;
        case 0x03:
        case 0x04:
        case 0x06:
          pos += 4;
        case 0x05:
          while (pos + 1 < b.length && !(b[pos] == 0 && b[pos + 1] == 0)) {
            pos += 2;
          }
          pos += 2;
        case 0x07:
        case 0x0A:
          pos += 8;
        default:
          throw const FormatException('unsupported binary VDF field');
      }
    }
    return (out, pos);
  }

  static (String, int) _cstr(Uint8List b, int start) {
    var end = start;
    while (end < b.length && b[end] != 0) {
      end++;
    }
    return (utf8.decode(b.sublist(start, end), allowMalformed: true), end < b.length ? end + 1 : end);
  }
}
