import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'package:basic_utils/basic_utils.dart' show CryptoUtils;
import 'package:pointycastle/export.dart' show ECPrivateKey, ECPublicKey;
import 'package:pointycastle/asn1.dart';
import 'package:crypto/crypto.dart';
import 'readable_json.dart';
import 'safe_store.dart';

/// Encryption for the phone remote: a self-made TLS certificate and its
/// pinning. Same files as the Python edition
/// (`src/steam_idle/remote_tls.py`), so the fingerprint stays the same when
/// you switch programs.
///
/// The PC makes its own certificate (ECDSA P-256), the phone remembers its
/// SHA-256 fingerprint from the QR code. A renewed certificate is proved to
/// paired phones with an HMAC made with the pairing secret
/// (`GET /api/v1/cert`), so they take it over without scanning again.
/// No cryptography of our own: key, signature and certificate come from
/// `basic_utils`/`pointycastle`, the TLS connections from BoringSSL
/// (`SecureSocket`), SHA-256 and HMAC from `package:crypto`.
class RemoteTls {
  static const certFile = 'remote_tls_cert.pem';
  static const keyFile = 'remote_tls_key.pem';
  static const metaFile = 'remote_tls.json';
  static const proofPrefix = 'sia-cert-v1|';
  static const renewModes = ['never', 'start', 'interval'];
  static const renewUnits = ['days', 'weeks'];
  static const validDays = 3650;
  static const sanName = 'steam-idle-automation.local';

  /// A new P-256 key and a self-signed X.509 v3 certificate for it.
  /// Key generation and the ECDSA signature (deterministic, RFC 6979) come
  /// from `pointycastle` (via `basic_utils`), the DER encoding from
  /// pointycastle's ASN.1 classes; only the list of certificate fields is
  /// written here (basic_utils' own certificate maker puts a NULL into the
  /// ECDSA algorithm field, which RFC 5758 forbids and strict parsers reject).
  /// Returns PEM texts: (certificate, PKCS#8 private key).
  static (String, String) buildCertificate(String commonName, {DateTime? now, int days = validDays}) {
    final pair = CryptoUtils.generateEcKeyPair(curve: 'prime256v1');
    final priv = pair.privateKey as ECPrivateKey;
    final pub = pair.publicKey as ECPublicKey;
    final start = (now ?? DateTime.now()).toUtc().subtract(const Duration(hours: 1));
    final serial = BigInt.parse(_randomHex(16), radix: 16) | BigInt.one;

    ASN1Sequence name() => ASN1Sequence(elements: [
          ASN1Set(elements: [
            ASN1Sequence(elements: [
              ASN1ObjectIdentifier.fromIdentifierString('2.5.4.3'),
              ASN1UTF8String(utf8StringValue: commonName),
            ]),
          ]),
        ]);
    ASN1Sequence sigAlg() => ASN1Sequence(elements: [ASN1ObjectIdentifier.fromIdentifierString('1.2.840.10045.4.3.2')]);
    ASN1Object explicit(int tag, ASN1Object inner) => ASN1Object(tag: tag)..valueBytes = inner.encode();

    final spki = ASN1Sequence(elements: [
      ASN1Sequence(elements: [
        ASN1ObjectIdentifier.fromIdentifierString('1.2.840.10045.2.1'),
        ASN1ObjectIdentifier.fromIdentifierString('1.2.840.10045.3.1.7'),
      ]),
      ASN1BitString(stringValues: pub.Q!.getEncoded(false)),
    ]);
    final san = ASN1Sequence(elements: [
      ASN1ObjectIdentifier.fromIdentifierString('2.5.29.17'),
      ASN1OctetString(octets: ASN1Sequence(elements: [ASN1IA5String(stringValue: sanName, tag: 0x82)]).encode()),
    ]);
    final tbs = ASN1Sequence(elements: [
      explicit(0xA0, ASN1Integer(BigInt.two)),
      ASN1Integer(serial),
      sigAlg(),
      name(),
      ASN1Sequence(elements: [ASN1UtcTime(start), ASN1UtcTime(start.add(Duration(days: days, hours: 1)))]),
      name(),
      spki,
      explicit(0xA3, ASN1Sequence(elements: [san])),
    ]);
    final tbsBytes = tbs.encode();
    final sig = CryptoUtils.ecSign(priv, tbsBytes, algorithmName: 'SHA-256/DET-ECDSA');
    final sigDer = ASN1Sequence(elements: [ASN1Integer(sig.r), ASN1Integer(sig.s)]).encode();
    final cert = ASN1Sequence(elements: [tbs, sigAlg(), ASN1BitString(stringValues: sigDer)]);
    return (pem('CERTIFICATE', cert.encode()), CryptoUtils.encodePrivateEcdsaKeyToPkcs8(priv));
  }

  static String _randomHex(int bytes) {
    final r = math.Random.secure();
    return [for (var i = 0; i < bytes; i++) r.nextInt(256).toRadixString(16).padLeft(2, '0')].join();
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
    final (certPem, keyPem) = RemoteTls.buildCertificate(commonName, now: t);
    final der = RemoteTls.pemToDer(certPem);
    folder.createSync(recursive: true);
    final tmp = File('${keyFile.path}.tmp');
    tmp.writeAsStringSync(keyPem.endsWith('\n') ? keyPem : '$keyPem\n', flush: true);
    if (!Platform.isWindows) {
      try {
        Process.runSync('chmod', ['600', tmp.path]);
      } catch (_) {}
    }
    tmp.renameSync(keyFile.path);
    // Atomic: a crash never leaves half a certificate behind.
    SafeStore.atomicWriteTextSync(certFile.path, RemoteTls.pem('CERTIFICATE', der), validateJson: false);
    final fp = RemoteTls.fingerprint(der);
    SafeStore.atomicWriteTextSync(metaFile.path, readableJson({'created': t.millisecondsSinceEpoch / 1000.0, 'fingerprint': fp}));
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
