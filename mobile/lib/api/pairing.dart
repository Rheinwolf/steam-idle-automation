import 'dart:convert';

import 'package:steam_idle_preview/core/remote_server.dart' show RemoteToken;

/// What the phone needs to reach a PC: address, port and pairing code, and for
/// an encrypted PC the certificate fingerprint and the pairing secret.
class PairTarget {
  const PairTarget(this.host, this.port, this.token, {this.https, this.fp = '', this.secret = ''});
  final String host, token;
  final int port;

  /// true/false when the link named the scheme; null when the user typed only an address.
  final bool? https;

  /// Expected certificate fingerprint (hex) from the QR code; empty = not known yet.
  final String fp;
  final String secret;

  PairTarget withFp(String fp, {bool https = true}) =>
      PairTarget(host, port, token, https: https, fp: fp, secret: secret);
  PairTarget plain() => PairTarget(host, port, token, https: false);

  @override
  bool operator ==(Object other) =>
      other is PairTarget && other.host == host && other.port == port && other.token == token &&
      other.https == https && other.fp == fp && other.secret == secret;
  @override
  int get hashCode => Object.hash(host, port, token, https, fp, secret);
  @override
  String toString() => 'PairTarget($host, $port, $token, https: $https, fp: $fp)';
}

class Pairing {
  static const defaultPort = 8765;
  static const _alphabet = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

  /// Upper case, letters and digits only – exactly the PC's rule (shared code from the desktop app).
  static String normalizeCode(String raw) => RemoteToken.normalize(raw);

  static bool isPlausibleCode(String code) => code.length == 8 && code.split('').every(_alphabet.contains);

  /// Reads the QR code / link of the PC: `https://<ip>:<port>/?t=<CODE>&fp=<fingerprint>&s=<secret>`
  /// (or `http://…?t=…` without encryption). Also accepts `host:port` or a bare host
  /// (then [code] must be given separately).
  static PairTarget? parse(String text, [String code = '']) {
    final raw = text.trim();
    if (raw.isEmpty) return null;
    final hasScheme = raw.contains('://');
    final uri = Uri.tryParse(hasScheme ? raw : 'http://$raw');
    if (uri == null || (uri.scheme != 'http' && uri.scheme != 'https') || uri.host.isEmpty) return null;
    final port = uri.hasPort && uri.port > 0 && uri.port <= 65535 ? uri.port : defaultPort;
    final token = normalizeCode(uri.queryParameters['t'] ?? code);
    if (token.isEmpty) return null;
    final fp = fingerprintFromB64(uri.queryParameters['fp'] ?? '');
    return PairTarget(uri.host, port, token,
        https: hasScheme ? uri.scheme == 'https' || fp.isNotEmpty : (fp.isNotEmpty ? true : null),
        fp: fp, secret: (uri.queryParameters['s'] ?? '').trim());
  }

  /// The QR code carries the fingerprint as base64url (43 characters); the app keeps hex.
  static String fingerprintFromB64(String b64) {
    final t = b64.trim();
    if (t.isEmpty) return '';
    try {
      final bytes = base64Url.decode(t.padRight((t.length + 3) ~/ 4 * 4, '='));
      if (bytes.length != 32) return '';
      return bytes.map((b) => b.toRadixString(16).padLeft(2, '0')).join();
    } catch (_) {
      return '';
    }
  }

  /// `AB12 CD34 …` – the same grouping the PC shows.
  static String prettyFingerprint(String hex, [int groups = 8]) {
    final up = hex.toUpperCase();
    final end = up.length < groups * 4 ? up.length : groups * 4;
    return [for (var i = 0; i < end; i += 4) up.substring(i, i + 4 > end ? end : i + 4)].join(' ');
  }
}
