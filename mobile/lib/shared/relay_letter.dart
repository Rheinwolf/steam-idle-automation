import 'dart:convert';
import 'dart:io';
import 'dart:isolate';
import 'dart:math' as math;
import 'dart:typed_data';

import 'package:crypto/crypto.dart';
import 'package:pointycastle/export.dart';

/// v4.5.9: sealed letters of the phone remote on the road and the phone's side of the way.
/// Same format as `remote_relay.py` (`tests/fixtures/shared/relay_vectors.json`); the Android app
/// uses this file too. No Flutter in here.
const int kRelayVersion = 2; // VERSION in relay_worker.js
const int kRelayWindow = 120; // seconds a letter is good for
const int kRelayMaxAnswer = 900000;
const String _info = 'sia-relay-v1|';
const String kRelayAsk = 'ask';

/// code: net | gone | limit | offline | silent | key | replaced | http | home
class RelayError implements Exception {
  const RelayError(this.code, [this.detail = '']);
  final String code;
  final String detail;

  @override
  String toString() => 'RelayError($code)';
}

/// This letter was not sealed with our keys, or somebody changed it.
class LetterError implements Exception {
  const LetterError();
}

String _b64(List<int> bytes) => base64Url.encode(bytes).replaceAll('=', '');

Uint8List _random(int bytes) {
  final r = math.Random.secure();
  return Uint8List.fromList([for (var i = 0; i < bytes; i++) r.nextInt(256)]);
}

/// 256 random bits.
String newRelayKey() => _b64(_random(32));

bool validRelayKey(Object? text) => RegExp(r'^[-_A-Za-z0-9]{42}[AEIMQUYcgkosw048]$').hasMatch('${text ?? ''}');

/// `https://host[:port]`; '' = not usable. Plain http only to this computer (tests).
String cleanRelayUrl(Object? text) {
  var raw = '${text ?? ''}'.trim();
  if (raw.endsWith('/')) raw = raw.substring(0, raw.length - 1);
  if (raw.isNotEmpty && !raw.contains('://')) raw = 'https://$raw';
  final url = Uri.tryParse(raw);
  if (url == null || url.path.isNotEmpty || url.hasQuery || url.hasFragment) return '';
  if (!RegExp(r'^[a-z]+://[-.A-Za-z0-9]+(:[1-9][0-9]{0,4})?$', caseSensitive: false).hasMatch(raw)) return '';
  final here = url.host == '127.0.0.1' || url.host == 'localhost';
  return url.scheme == 'https' || (url.scheme == 'http' && here) ? raw.toLowerCase() : '';
}

/// The phones' key to the box. It is made from the PC's, but does not lead back to it.
String relayPhoneAccess(String access) =>
    _b64(Hmac(sha256, ascii.encode(access)).convert(ascii.encode('sia-relay-phone-v1')).bytes);

class RelayKeys {
  const RelayKeys(this.up, this.down);

  /// Keys of a pairing: a new pairing code makes new ones, so phones that were locked out stay outside.
  factory RelayKeys.of(String key, String pairSecret) {
    if (!validRelayKey(key) || pairSecret.isEmpty) throw const LetterError();
    final raw = base64Url.decode('$key='), salt = sha256.convert(utf8.encode(pairSecret)).bytes;
    final prk = Hmac(sha256, salt).convert(raw).bytes; // HKDF (RFC 5869), one block is all we need
    Uint8List one(String name) =>
        Uint8List.fromList(Hmac(sha256, prk).convert([...ascii.encode('$_info$name'), 1]).bytes);
    return RelayKeys(one('up'), one('down'));
  }

  final Uint8List up; // phone -> PC
  final Uint8List down; // PC -> phone
}

GCMBlockCipher _gcm(bool seal, Uint8List key, Uint8List nonce, List<int> bound) => GCMBlockCipher(AESEngine())
  ..init(seal, AEADParameters(KeyParameter(key), 128, nonce, Uint8List.fromList([...ascii.encode(_info), ...bound])));

/// 1 byte version + 12 bytes nonce + AES-256-GCM.
Uint8List sealLetter(Uint8List key, Map<String, dynamic> content, List<int> bound, [Uint8List? nonce]) {
  nonce ??= _random(12);
  final data = _gcm(true, key, nonce, bound).process(utf8.encode(jsonEncode(content)));
  return Uint8List.fromList([1, ...nonce, ...data]);
}

Map<String, dynamic> openLetter(Uint8List key, Uint8List letter, List<int> bound) {
  if (letter.length < 29 || letter[0] != 1) throw const LetterError();
  try {
    final data = _gcm(false, key, letter.sublist(1, 13), bound).process(letter.sublist(13));
    return jsonDecode(utf8.decode(data)) as Map<String, dynamic>;
  } catch (_) {
    throw const LetterError();
  }
}

List<int> get relayAsk => ascii.encode(kRelayAsk);

/// An answer only fits the letter it belongs to.
List<int> relayReplyTo(Uint8List letter) => [...ascii.encode('answer|'), ...letter.sublist(1, 13)];

/// Long lists take a moment to seal; the window must not wait for that.
Future<T> relayAside<T>(int size, T Function() work) async => size > 40000 ? Isolate.run(work) : work();

String relayHttpCode(int status) => switch (status) {
      401 || 404 => 'gone',
      409 => 'key',
      429 => 'limit',
      503 => 'offline',
      504 => 'silent',
      _ => status >= 500 ? 'net' : 'http',
    };

/// One request to the box; throws [RelayError].
Future<Uint8List> relayRequest(String url, String access, String path,
    {Uint8List? data, String agent = 'SteamIdleRemote', Duration timeout = const Duration(seconds: 25)}) async {
  final client = HttpClient()
    ..connectionTimeout = timeout
    ..userAgent = agent;
  Future<Uint8List> run() async {
    final req = await client.openUrl(data == null ? 'GET' : 'POST', Uri.parse('$url$path'));
    req.followRedirects = false; // it would carry the key to another address
    req.headers.set('Authorization', 'Bearer $access');
    if (data != null) {
      req.headers.set('Content-Type', 'application/octet-stream');
      req.contentLength = data.length;
      req.add(data);
    }
    final res = await req.close();
    if (res.statusCode != 200) throw RelayError(relayHttpCode(res.statusCode), 'HTTP ${res.statusCode}');
    final out = BytesBuilder(copy: false);
    await for (final part in res) {
      out.add(part);
      if (out.length > kRelayMaxAnswer + 200000) throw const RelayError('http', 'size');
    }
    return out.takeBytes();
  }

  try {
    return await run().timeout(timeout);
  } on RelayError {
    rethrow;
  } catch (e) {
    throw RelayError('net', '${e.runtimeType}');
  } finally {
    client.close(force: true);
  }
}

/// The way to a PC, as `GET /api/v1/relay` tells it at home.
class RelayWay {
  const RelayWay({required this.url, required this.access, required this.key});

  static RelayWay? from(Object? raw) {
    if (raw is! Map || raw['enabled'] == false) return null;
    final url = cleanRelayUrl(raw['url']);
    if (url.isEmpty || !validRelayKey(raw['access']) || !validRelayKey(raw['key'])) return null;
    return RelayWay(url: url, access: '${raw['access']}', key: '${raw['key']}');
  }

  final String url;
  final String access;
  final String key;

  Map<String, dynamic> toJson() => {'url': url, 'access': access, 'key': key};

  @override
  bool operator ==(Object other) => other is RelayWay && other.url == url && other.access == access && other.key == key;

  @override
  int get hashCode => Object.hash(url, access, key);
}

/// Asks the PC through its box: HTTP status and content, as at home. Corrects a wrong clock once.
Future<(int, dynamic)> relayCall(RelayWay way, String pairSecret, String method, String path,
    {Object? body, int clockOffset = 0, void Function(int offset)? onClock, Duration timeout = const Duration(seconds: 25)}) async {
  final RelayKeys keys;
  try {
    keys = RelayKeys.of(way.key, pairSecret);
  } on LetterError {
    throw const RelayError('key');
  }
  var offset = clockOffset;
  for (var attempt = 0;; attempt++) {
    final now = DateTime.now().millisecondsSinceEpoch ~/ 1000;
    final letter = sealLetter(keys.up, {'v': 1, 't': now + offset, 'm': method, 'p': path, 'b': ?body}, relayAsk);
    final raw = await relayRequest(way.url, way.access, '/call', data: letter, timeout: timeout);
    final Map<String, dynamic> got;
    try {
      final down = keys.down, bound = relayReplyTo(letter);
      got = await relayAside(raw.length, () => openLetter(down, raw, bound));
    } on LetterError {
      throw const RelayError('key');
    }
    final status = got['s'] is int ? got['s'] as int : 0, t = got['t'];
    if (status == 408 && attempt == 0 && t is int) {
      offset = t - DateTime.now().millisecondsSinceEpoch ~/ 1000;
      onClock?.call(offset);
      continue; // was not carried out, so it may be sent again
    }
    return (status, got['b']);
  }
}
