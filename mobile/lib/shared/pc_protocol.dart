import 'dart:convert';
import 'dart:typed_data';

import 'package:crypto/crypto.dart';

// What the phone app and the PC program agree on. The PC side is src/steam_idle/remote_server.py and
// remote_tls.py; the tests run against the real one (mobile/tool/fake_pc.py).

/// Version of the interface. Bump only for breaking changes.
const int kRemoteApiVersion = 1;

/// v3.6.5: the phone app broadcasts this on UDP (same port as the web server) to find
/// its PC at a new address. Same rules as `remote_server.py`.
const String kDiscoverMagic = 'SIA-DISCOVER/1';
const int kDiscoverMinBytes = 64; // a request must be at least as big as the answer

/// Messages that reach the phone even when its app is closed (v4.3.1). Twin of `phone_push.py`, which
/// explains the idea: this PC posts to a private channel of an ntfy server, the free app "ntfy" shows it.
const String kPushServer = 'https://ntfy.sh';
const String kPushAppStore = 'https://apps.apple.com/us/app/ntfy/id1625396347';
const String kPushPlayStore = 'https://play.google.com/store/apps/details?id=io.heckel.ntfy';

/// "abcd-efgh " -> "ABCDEFGH": the pairing code may be typed any way.
String normalizeCode(String raw) => raw.toUpperCase().replaceAll(RegExp(r'[^A-Z0-9]'), '');

/// What the phone works out from the secret of its pairing.
class PairSecret {
  PairSecret._();
  static const _proofPrefix = 'sia-cert-v1|';
  static const _pcIdLabel = 'sia-pc-id-v1';

  /// HMAC-SHA256 that proves a new certificate comes from the PC the phone paired with.
  static String certProof(String secret, String fpHex) =>
      Hmac(sha256, utf8.encode(secret)).convert(ascii.encode('$_proofPrefix${fpHex.toLowerCase()}')).toString();

  // -- one-time codes (v3.6.5), same as remote_tls.py -------------------------
  // TOTP as in RFC 6238 with HMAC-SHA256, 30-second steps and 8 digits; the key is
  // the 256-bit pairing secret. The paired phone app sends a fresh code with every
  // request (`Authorization: SIA-OTP <code>`) instead of the 8-character code.
  static const _otpStep = 30;
  static const _otpDigits = 8;

  /// The one-time code of the 30-second step at [atSeconds] (Unix time, default: now).
  static String otpCode(String secret, {int? atSeconds, int stepOffset = 0}) {
    final t = atSeconds ?? DateTime.now().millisecondsSinceEpoch ~/ 1000;
    final counter = t ~/ _otpStep + stepOffset;
    final msg = Uint8List(8);
    ByteData.view(msg.buffer).setInt64(0, counter);
    final mac = Hmac(sha256, utf8.encode(secret)).convert(msg).bytes;
    final o = mac[mac.length - 1] & 0x0f;
    final value = ((mac[o] & 0x7f) << 24) | (mac[o + 1] << 16) | (mac[o + 2] << 8) | mac[o + 3];
    return (value % 100000000).toString().padLeft(_otpDigits, '0');
  }

  /// Stable, secret-derived ID a phone uses to find its PC again at a new address.
  static String pcId(String secret) =>
      Hmac(sha256, utf8.encode(secret)).convert(ascii.encode(_pcIdLabel)).toString().substring(0, 16);
}
