import 'dart:convert';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'package:pointycastle/export.dart';

import 'secret_box.dart';

/// Transfer package: take the secrets to another PC or account with ONE password, v3.7.9.
///
/// Key: Argon2id (RFC 9106, pointycastle; 64 MiB, 3 passes, 4 lanes by default),
/// encryption: AES-256-GCM over the JSON content, the KDF parameters as associated
/// data. Same file format as `transfer_pack.py`; a file written by one app opens
/// in the other. Pure `dart:io` (no Flutter import), so it can run in an isolate.
class TransferError implements Exception {
  TransferError(this.code, this.message);

  /// `password` / `format` / `short`.
  final String code;
  final String message;

  @override
  String toString() => message;
}

class TransferPack {
  static const format = 'sia-transfer';
  static const version = 1;
  static const suffix = '.siapack';
  static const minPassword = 12;
  static const defaultKdf = {'m': 65536, 't': 3, 'p': 4};
  static const maxM = 1 << 20;
  static const maxT = 10;
  static const maxP = 16;
  static const fileNames = ['remote_tls_cert.pem', 'remote_tls_key.pem', 'remote_tls.json'];
  static const maxFile = 64 * 1024;

  static Uint8List aad(int m, int t, int p) => Uint8List.fromList(ascii.encode('sia-transfer/$version/argon2id/$m/$t/$p'));

  static Uint8List derive(String password, Uint8List salt, int m, int t, int p) {
    final gen = Argon2BytesGenerator()
      ..init(Argon2Parameters(Argon2Parameters.ARGON2_id, salt,
          desiredKeyLength: 32, iterations: t, memory: m, lanes: p, version: Argon2Parameters.ARGON2_VERSION_13));
    return gen.process(Uint8List.fromList(utf8.encode(password)));
  }

  static Uint8List _random(int n) {
    final r = Random.secure();
    return Uint8List.fromList(List.generate(n, (_) => r.nextInt(256)));
  }

  static GCMBlockCipher _gcm(bool enc, Uint8List key, Uint8List nonce, Uint8List ad) =>
      GCMBlockCipher(AESEngine())..init(enc, AEADParameters(KeyParameter(key), 128, nonce, ad));

  /// Canonical JSON (sorted keys, like Python's `sort_keys=True`).
  static Object? _sorted(Object? v) {
    if (v is Map) {
      final keys = v.keys.map((k) => '$k').toList()..sort();
      return {for (final k in keys) k: _sorted(v[k])};
    }
    if (v is List) return v.map(_sorted).toList();
    return v;
  }

  static Map<String, dynamic> seal(Map<String, dynamic> content, String password, {Map<String, int>? kdf}) {
    if (password.length < minPassword) {
      throw TransferError('short', 'password needs at least $minPassword characters');
    }
    final params = {...defaultKdf, ...?kdf};
    final m = params['m']!, t = params['t']!, p = params['p']!;
    final salt = _random(16), nonce = _random(12);
    final key = derive(password, salt, m, t, p);
    final body = Uint8List.fromList(utf8.encode(jsonEncode(_sorted(content))));
    final data = _gcm(true, key, nonce, aad(m, t, p)).process(body);
    return {
      'format': format,
      'version': version,
      'cipher': 'aes-256-gcm',
      'kdf': {'name': 'argon2id', 'm': m, 't': t, 'p': p, 'salt': base64.encode(salt)},
      'nonce': base64.encode(nonce),
      'data': base64.encode(data),
    };
  }

  static Map<String, dynamic> open(Object? pack, String password) {
    late int m, t, p;
    late Uint8List salt, nonce, data;
    try {
      if (pack is! Map || pack['format'] != format || pack['version'] != version || pack['cipher'] != 'aes-256-gcm') {
        throw const FormatException('not a transfer package');
      }
      final kdf = pack['kdf'];
      if (kdf is! Map || kdf['name'] != 'argon2id') throw const FormatException('unknown key derivation');
      m = (kdf['m'] as num).toInt();
      t = (kdf['t'] as num).toInt();
      p = (kdf['p'] as num).toInt();
      if (!(p >= 1 && p <= maxP && m >= 8 * p && m <= maxM && t >= 1 && t <= maxT)) {
        throw const FormatException('key derivation out of range');
      }
      salt = base64.decode(kdf['salt'] as String);
      nonce = base64.decode(pack['nonce'] as String);
      data = base64.decode(pack['data'] as String);
      if (salt.length < 8 || nonce.length != 12 || data.length < 16) throw const FormatException('damaged');
    } on TransferError {
      rethrow;
    } catch (e) {
      throw TransferError('format', '$e');
    }
    final key = derive(password, salt, m, t, p);
    Uint8List body;
    try {
      body = _gcm(false, key, nonce, aad(m, t, p)).process(data);
    } catch (_) {
      throw TransferError('password', 'wrong password or damaged file');
    }
    try {
      final content = jsonDecode(utf8.decode(body));
      if (content is Map<String, dynamic>) return content;
    } catch (_) {}
    throw TransferError('format', 'damaged content');
  }

  /// Only non-empty secrets; the remote's certificate files from the data folder when present.
  static Map<String, dynamic> buildContent(Map<String, String> secrets, String? dataDir, String app) {
    final clean = <String, String>{};
    secrets.forEach((k, v) {
      if (SecretBox.keys.contains(k) && v.trim().isNotEmpty) clean[k] = v.trim();
    });
    final files = <String, String>{};
    if (dataDir != null && dataDir.isNotEmpty) {
      for (final name in fileNames) {
        final f = File('$dataDir${Platform.pathSeparator}$name');
        try {
          if (FileSystemEntity.isLinkSync(f.path)) continue;
          if (f.existsSync() && f.lengthSync() <= maxFile) files[name] = f.readAsStringSync();
        } catch (_) {}
      }
    }
    final now = DateTime.now().toUtc();
    final created = '${now.toIso8601String().split('.').first}Z';
    return {'secrets': clean, 'files': files, 'app': app, 'created': created};
  }

  static Map<String, String> secretsOf(Map<String, dynamic> content) {
    final raw = content['secrets'];
    final out = <String, String>{};
    if (raw is Map) {
      raw.forEach((k, v) {
        if (SecretBox.keys.contains(k) && v is String && v.trim().isNotEmpty) out['$k'] = v.trim();
      });
    }
    return out;
  }

  /// Writes the remote's certificate files (only the known names) into the data folder.
  static List<String> restoreFiles(Map<String, dynamic> content, String dataDir) {
    final raw = content['files'];
    final written = <String>[];
    if (raw is! Map) return written;
    for (final name in fileNames) {
      final text = raw[name];
      if (text is! String || text.isEmpty || text.length > maxFile) continue;
      final target = File('$dataDir${Platform.pathSeparator}$name');
      final tmp = File('${target.path}.tmp-transfer');
      tmp.writeAsStringSync(text, flush: true);
      if (name.endsWith('_key.pem') && !Platform.isWindows) {
        try {
          Process.runSync('chmod', ['600', tmp.path]);
        } catch (_) {}
      }
      tmp.renameSync(target.path);
      written.add(name);
    }
    return written;
  }

  static String defaultName() {
    final d = DateTime.now();
    String two(int v) => v.toString().padLeft(2, '0');
    return 'SteamIdleAutomation-transfer-${d.year}-${two(d.month)}-${two(d.day)}$suffix';
  }

  static String encodeFile(Map<String, dynamic> pack) => const JsonEncoder.withIndent('  ').convert(pack);
}
