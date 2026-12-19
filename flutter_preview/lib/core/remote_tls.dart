import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:crypto/crypto.dart';

/// Encryption for the phone remote: a self-made TLS certificate and its
/// pinning. Same code and same files as the Python edition
/// (`src/steam_idle/remote_tls.py`), so the fingerprint stays the same when
/// you switch programs.
///
/// The PC makes its own certificate (ECDSA P-256), the phone remembers its
/// SHA-256 fingerprint from the QR code. A renewed certificate is proved to
/// paired phones with an HMAC made with the pairing secret
/// (`GET /api/v1/cert`), so they take it over without scanning again.
/// Signatures use deterministic nonces (RFC 6979): no random nonce can leak
/// the key. The private key itself is used by BoringSSL for the connections.
class RemoteTls {
  static const certFile = 'remote_tls_cert.pem';
  static const keyFile = 'remote_tls_key.pem';
  static const metaFile = 'remote_tls.json';
  static const proofPrefix = 'sia-cert-v1|';
  static const renewModes = ['never', 'start', 'interval'];
  static const renewUnits = ['days', 'weeks'];
  static const validDays = 3650;

  // -- P-256 -----------------------------------------------------------------
  static final BigInt p = BigInt.parse('FFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF', radix: 16);
  static final BigInt n = BigInt.parse('FFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551', radix: 16);
  static final BigInt _a = p - BigInt.from(3);
  static final List<BigInt> g = [
    BigInt.parse('6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296', radix: 16),
    BigInt.parse('4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5', radix: 16),
  ];

  static List<BigInt>? _add(List<BigInt>? p1, List<BigInt>? p2) {
    if (p1 == null) return p2;
    if (p2 == null) return p1;
    final x1 = p1[0], y1 = p1[1], x2 = p2[0], y2 = p2[1];
    BigInt lam;
    if (x1 == x2) {
      if ((y1 + y2) % p == BigInt.zero) return null;
      lam = (BigInt.from(3) * x1 * x1 + _a) * (BigInt.two * y1).modInverse(p) % p;
    } else {
      lam = (y2 - y1) * ((x2 - x1) % p).modInverse(p) % p;
    }
    final x3 = (lam * lam - x1 - x2) % p;
    return [x3, (lam * (x1 - x3) - y1) % p];
  }

  static List<BigInt>? _mul(BigInt k, [List<BigInt>? point]) {
    List<BigInt>? result;
    List<BigInt>? addend = point ?? g;
    var kk = k;
    while (kk > BigInt.zero) {
      if (kk.isOdd) result = _add(result, addend);
      addend = _add(addend, addend);
      kk = kk >> 1;
    }
    return result;
  }

  static List<BigInt> publicKey(BigInt d) => _mul(d)!;

  static BigInt _toInt(List<int> bytes) =>
      bytes.fold(BigInt.zero, (acc, b) => (acc << 8) | BigInt.from(b));

  static Uint8List _toBytes(BigInt v, int length) {
    final out = Uint8List(length);
    var x = v;
    for (var i = length - 1; i >= 0; i--) {
      out[i] = (x & BigInt.from(0xff)).toInt();
      x = x >> 8;
    }
    return out;
  }

  static List<int> _hmac(List<int> key, List<int> data) => Hmac(sha256, key).convert(data).bytes;

  static BigInt _rfc6979K(BigInt d, List<int> h1) {
    final x = _toBytes(d, 32);
    final h = _toBytes(_toInt(h1) % n, 32);
    var v = List<int>.filled(32, 1);
    var k = List<int>.filled(32, 0);
    k = _hmac(k, [...v, 0, ...x, ...h]);
    v = _hmac(k, v);
    k = _hmac(k, [...v, 1, ...x, ...h]);
    v = _hmac(k, v);
    while (true) {
      v = _hmac(k, v);
      final cand = _toInt(v);
      if (cand >= BigInt.one && cand < n) return cand;
      k = _hmac(k, [...v, 0]);
      v = _hmac(k, v);
    }
  }

  /// ECDSA P-256 / SHA-256 signature (r, s) with an RFC 6979 nonce.
  static List<BigInt> sign(BigInt d, List<int> message) {
    final h1 = sha256.convert(message).bytes;
    final e = _toInt(h1);
    final k = _rfc6979K(d, h1);
    final r = _mul(k)![0] % n;
    final s = k.modInverse(n) * (e + r * d) % n;
    if (r == BigInt.zero || s == BigInt.zero) throw StateError('bad nonce');
    return [r, s];
  }

  static bool verify(List<BigInt> q, List<int> message, List<BigInt> sig) {
    final r = sig[0], s = sig[1];
    if (r < BigInt.one || r >= n || s < BigInt.one || s >= n) return false;
    final e = _toInt(sha256.convert(message).bytes);
    final w = s.modInverse(n);
    final pt = _add(_mul(e * w % n), _mul(r * w % n, q));
    return pt != null && pt[0] % n == r;
  }

  // -- DER -------------------------------------------------------------------
  static List<int> _len(int len) {
    if (len < 0x80) return [len];
    final raw = <int>[];
    var x = len;
    while (x > 0) {
      raw.insert(0, x & 0xff);
      x >>= 8;
    }
    return [0x80 | raw.length, ...raw];
  }

  static List<int> _tlv(int tag, List<int> body) => [tag, ..._len(body.length), ...body];
  static List<int> _seq(List<List<int>> items) => _tlv(0x30, [for (final i in items) ...i]);

  static List<int> _int(BigInt v) {
    final len = math.max(1, (v.bitLength + 7) ~/ 8);
    var raw = _toBytes(v, len).toList();
    if (raw[0] & 0x80 != 0) raw = [0, ...raw];
    return _tlv(0x02, raw);
  }

  static List<int> _oid(String dotted) {
    final parts = dotted.split('.').map(int.parse).toList();
    final out = <int>[40 * parts[0] + parts[1]];
    for (final part in parts.skip(2)) {
      var x = part;
      final chunk = <int>[x & 0x7f];
      x >>= 7;
      while (x > 0) {
        chunk.insert(0, 0x80 | (x & 0x7f));
        x >>= 7;
      }
      out.addAll(chunk);
    }
    return _tlv(0x06, out);
  }

  static List<int> _time(DateTime t) {
    final u = t.toUtc();
    String two(int v) => v.toString().padLeft(2, '0');
    final rest = '${two(u.month)}${two(u.day)}${two(u.hour)}${two(u.minute)}${two(u.second)}Z';
    if (u.year < 2050) return _tlv(0x17, ascii.encode('${two(u.year % 100)}$rest'));
    return _tlv(0x18, ascii.encode('${u.year}$rest'));
  }

  static const _oidEcPublicKey = '1.2.840.10045.2.1';
  static const _oidP256 = '1.2.840.10045.3.1.7';
  static const _oidEcdsaSha256 = '1.2.840.10045.4.3.2';
  static const _oidCn = '2.5.4.3';
  static const _oidSan = '2.5.29.17';

  static List<int> _point(List<BigInt> q) => [4, ..._toBytes(q[0], 32), ..._toBytes(q[1], 32)];

  /// Self-signed X.509 v3 certificate (DER) for the key [d].
  static List<int> buildCertificate(BigInt d, String commonName, {DateTime? now, BigInt? serial, int days = validDays}) {
    final t = now ?? DateTime.now();
    final sn = serial ?? (_randomBits(127) | BigInt.one);
    final q = publicKey(d);
    final alg = _seq([_oid(_oidEcdsaSha256)]);
    final name = _seq([
      _tlv(0x31, _seq([_oid(_oidCn), _tlv(0x0c, utf8.encode(commonName))])),
    ]);
    final validity = _seq([
      _time(t.subtract(const Duration(hours: 1))),
      _time(t.add(Duration(days: days))),
    ]);
    final spki = _seq([
      _seq([_oid(_oidEcPublicKey), _oid(_oidP256)]),
      _tlv(0x03, [0, ..._point(q)]),
    ]);
    final san = _seq([
      _oid(_oidSan),
      _tlv(0x04, _seq([_tlv(0x82, ascii.encode('steam-idle-automation.local'))])),
    ]);
    final tbs = _seq([
      _tlv(0xa0, _int(BigInt.two)), _int(sn), alg, name, validity, name, spki, _tlv(0xa3, _seq([san])),
    ]);
    final sig = sign(d, tbs);
    return _seq([tbs, alg, _tlv(0x03, [0, ..._seq([_int(sig[0]), _int(sig[1])])])]);
  }

  /// PKCS#8 `PRIVATE KEY` (what OpenSSL and BoringSSL read).
  static List<int> privateKeyDer(BigInt d) {
    final q = publicKey(d);
    final sec1 = _seq([
      _int(BigInt.one), _tlv(0x04, _toBytes(d, 32)), _tlv(0xa1, _tlv(0x03, [0, ..._point(q)])),
    ]);
    return _seq([_int(BigInt.zero), _seq([_oid(_oidEcPublicKey), _oid(_oidP256)]), _tlv(0x04, sec1)]);
  }

  static String pem(String kind, List<int> der) {
    final b64 = base64.encode(der);
    final lines = [for (var i = 0; i < b64.length; i += 64) b64.substring(i, math.min(i + 64, b64.length))];
    return '-----BEGIN $kind-----\n${lines.join('\n')}\n-----END $kind-----\n';
  }

  static List<int> pemToDer(String text) =>
      base64.decode(text.trim().split('\n').where((l) => !l.startsWith('-----')).map((l) => l.trim()).join());

  /// SHA-256 of the certificate, lower-case hex (64 characters).
  static String fingerprint(List<int> certDer) => sha256.convert(certDer).toString();

  /// Short form for the QR code: base64url without padding (43 characters).
  static String fingerprintB64(String fpHex) => base64Url.encode(_hexToBytes(fpHex)).replaceAll('=', '');

  /// `AB12 CD34 …` – the start of the fingerprint, to compare by eye.
  static String pretty(String fpHex, [int groups = 8]) {
    final up = fpHex.toUpperCase();
    final end = math.min(up.length, groups * 4);
    return [for (var i = 0; i < end; i += 4) up.substring(i, math.min(i + 4, end))].join(' ');
  }

  static String newPairSecret([math.Random? rng]) {
    final r = rng ?? math.Random.secure();
    return base64Url.encode(List.generate(32, (_) => r.nextInt(256))).replaceAll('=', '');
  }

  /// HMAC-SHA256 that proves a new certificate comes from the PC the phone paired with.
  static String certProof(String secret, String fpHex) =>
      Hmac(sha256, utf8.encode(secret)).convert(ascii.encode('$proofPrefix${fpHex.toLowerCase()}')).toString();

  /// Whether a working certificate should be replaced now.
  static bool renewDue(String mode, DateTime created, int every, String unit, {required bool starting, DateTime? now}) {
    if (mode == 'start') return starting;
    if (mode == 'interval') {
      final days = math.max(1, every) * (unit == 'weeks' ? 7 : 1);
      return (now ?? DateTime.now()).difference(created) >= Duration(days: days);
    }
    return false;
  }

  static List<int> _hexToBytes(String hex) =>
      [for (var i = 0; i + 1 < hex.length; i += 2) int.parse(hex.substring(i, i + 2), radix: 16)];

  static BigInt _randomBits(int bits) {
    final r = math.Random.secure();
    var v = BigInt.zero;
    for (var i = 0; i < (bits + 7) ~/ 8; i++) {
      v = (v << 8) | BigInt.from(r.nextInt(256));
    }
    return v & ((BigInt.one << bits) - BigInt.one);
  }

  static BigInt randomKey() {
    while (true) {
      final d = _randomBits(256);
      if (d >= BigInt.one && d < n) return d;
    }
  }
}

class RemoteCertInfo {
  const RemoteCertInfo(this.certFile, this.keyFile, this.fingerprint, this.created, {this.renewed = false});
  final File certFile;
  final File keyFile;
  final String fingerprint;
  final DateTime created;
  final bool renewed;
}

/// The certificate files in the data folder (shared with the Python edition).
class RemoteCertStore {
  RemoteCertStore(this.folder);
  final Directory folder;

  File get certFile => File('${folder.path}${Platform.pathSeparator}${RemoteTls.certFile}');
  File get keyFile => File('${folder.path}${Platform.pathSeparator}${RemoteTls.keyFile}');
  File get metaFile => File('${folder.path}${Platform.pathSeparator}${RemoteTls.metaFile}');

  RemoteCertInfo? load() {
    try {
      if (!certFile.existsSync() || !keyFile.existsSync()) return null;
      final der = RemoteTls.pemToDer(certFile.readAsStringSync());
      if (der.isEmpty) return null;
      DateTime created;
      try {
        final meta = jsonDecode(metaFile.readAsStringSync()) as Map;
        final secs = (meta['created'] as num).toDouble();
        created = DateTime.fromMillisecondsSinceEpoch((secs * 1000).round());
      } catch (_) {
        created = certFile.lastModifiedSync();
      }
      return RemoteCertInfo(certFile, keyFile, RemoteTls.fingerprint(der), created);
    } catch (_) {
      return null;
    }
  }

  RemoteCertInfo create({String commonName = 'Steam Idle Automation', DateTime? now}) {
    final t = now ?? DateTime.now();
    final d = RemoteTls.randomKey();
    final der = RemoteTls.buildCertificate(d, commonName, now: t);
    folder.createSync(recursive: true);
    final tmp = File('${keyFile.path}.tmp');
    tmp.writeAsStringSync(RemoteTls.pem('PRIVATE KEY', RemoteTls.privateKeyDer(d)), flush: true);
    if (!Platform.isWindows) {
      try {
        Process.runSync('chmod', ['600', tmp.path]);
      } catch (_) {}
    }
    tmp.renameSync(keyFile.path);
    certFile.writeAsStringSync(RemoteTls.pem('CERTIFICATE', der), flush: true);
    final fp = RemoteTls.fingerprint(der);
    metaFile.writeAsStringSync(jsonEncode({'created': t.millisecondsSinceEpoch / 1000.0, 'fingerprint': fp}));
    return RemoteCertInfo(certFile, keyFile, fp, t, renewed: true);
  }

  RemoteCertInfo ensure(String mode, int every, String unit, {required bool starting, DateTime? now}) {
    final info = load();
    if (info == null || RemoteTls.renewDue(mode, info.created, every, unit, starting: starting, now: now)) {
      return create(now: now);
    }
    return info;
  }
}
