import 'dart:convert';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'community_login.dart';
import 'debug_log.dart';
import 'free_packages.dart';
import 'safe_store.dart';
import 'secret_box.dart';

/// Steam web login that is approved in the Steam mobile app (v4.4.6). Twin of `qr_login.py`, which explains
/// the steps. Both apps share the kept login ([QrLogin.tokenFile]). Tokens, request ids, cookies and the
/// addresses behind the codes never reach a log line or an error text.
class QrLoginError implements Exception {
  const QrLoginError(this.code, [this.eresult = 0]);
  final String code;
  final int eresult;
  @override
  String toString() => eresult == 0 ? code : '$code (EResult $eresult)';
}

class QrReply {
  const QrReply(this.body, {this.headers = const {}, this.cookies = const []});
  final List<int> body;
  final Map<String, String> headers;
  final List<String> cookies; // Set-Cookie lines
}

typedef QrPost = Future<QrReply> Function(String url, Map<String, String> form, Map<String, String> headers);
typedef QrVerify = Future<(bool, String)> Function({required String sessionId, required String steamLoginSecure});

class QrResult {
  const QrResult({
    required this.ok,
    this.reason = '',
    this.sessionId = '',
    this.store = '',
    this.community = '',
    this.user = '',
    this.token = '',
  });
  final bool ok;
  final String reason, sessionId, store, community, user, token;
  bool get cancelled => reason == 'cancelled';
}

/// Protobuf wire format, only what these three messages need. Numbers are 64 bits wide, so a big Steam id of
/// a request may look negative here; it goes back to Steam unchanged.
class Pb {
  static List<int> _varint(int value) {
    final out = <int>[];
    var v = value;
    while (true) {
      final low = v & 0x7f;
      v = v >>> 7;
      out.add(v == 0 ? low : low | 0x80);
      if (v == 0) return out;
    }
  }

  static List<int> uint(int number, int value) => [..._varint(number << 3), ..._varint(value)];
  static List<int> bytes(int number, List<int> value) =>
      [..._varint(number << 3 | 2), ..._varint(value.length), ...value];
  static List<int> text(int number, String value) => bytes(number, utf8.encode(value));

  static Map<int, Object> decode(List<int> raw) {
    final data = Uint8List.fromList(raw), fields = <int, Object>{};
    var pos = 0;
    int varint() {
      var value = 0, shift = 0;
      while (true) {
        if (pos >= data.length || shift > 63) throw const FormatException('broken varint');
        final b = data[pos++];
        value |= (b & 0x7f) << shift;
        shift += 7;
        if (b < 0x80) return value;
      }
    }

    Uint8List take(int n) {
      if (n < 0 || n > data.length - pos) throw const FormatException('field longer than the message');
      pos += n;
      return Uint8List.sublistView(data, pos - n, pos);
    }

    while (pos < data.length) {
      final tag = varint();
      fields[tag >>> 3] = switch (tag & 7) {
        0 => varint(),
        1 => Uint8List.fromList(take(8)),
        2 => Uint8List.fromList(take(varint())),
        5 => ByteData.sublistView(Uint8List.fromList(take(4))).getFloat32(0, Endian.little),
        _ => throw const FormatException('unknown wire type'),
      };
    }
    return fields;
  }
}

class QrLogin {
  static const tokenFile = 'phone_login.json';
  static const _api = 'https://api.steampowered.com/IAuthenticationService/';
  static const finalizeUrl = 'https://login.steampowered.com/jwt/finalizelogin';
  static const _origin = 'https://store.steampowered.com';
  static const storeHost = 'store.steampowered.com', communityHost = 'steamcommunity.com';
  static const _headers = {'Origin': _origin, 'Referer': '$_origin/'};
  static const _codes = {
    5: 'denied', 8: 'denied', 9: 'expired', 15: 'denied', 27: 'expired', 84: 'rate_limited', 87: 'rate_limited', //
  };
  static final _challenge = RegExp(r'^https://s\.team/q/\d{1,4}/\d{1,20}$');
  static const _networkTries = 12, _maxBytes = 1024 * 1024;

  // -- small helpers ---------------------------------------------------------------------------
  static String deviceName(String custom) {
    String clean(String s) => s.replaceAll(RegExp(r'[\x00-\x1f\x7f]+'), ' ').trim();
    var name = clean(custom);
    if (name.isEmpty) {
      final host = clean(Platform.localHostname);
      name = host.isEmpty ? 'Steam Idle Automation' : 'Steam Idle Automation ($host)';
    }
    return String.fromCharCodes(name.runes.take(60)).trim();
  }

  static int? tokenOwner(String token) {
    final sub = '${CommunityLogin.claims(token)['sub'] ?? ''}';
    return RegExp(r'^7656\d{13}$').hasMatch(sub) ? int.parse(sub) : null;
  }

  static num tokenEnds(String token) {
    final exp = CommunityLogin.claims(token)['exp'];
    return exp is num ? exp : 0;
  }

  /// False when both name an account and the accounts differ (never renew into another one).
  static bool fits(String token, String secure) {
    final a = tokenOwner(token), b = CommunityLogin.split(secure).$1;
    return a == null || b == null || a == b;
  }

  // -- HTTP ------------------------------------------------------------------------------------
  static Future<QrReply> _httpPost(String url, Map<String, String> form, Map<String, String> headers) async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
    Future<QrReply> run() async {
      final req = await client.postUrl(Uri.parse(url));
      req.followRedirects = false; // a token must never travel on
      req.headers.set(HttpHeaders.userAgentHeader, 'Mozilla/5.0');
      headers.forEach(req.headers.set);
      req.headers.contentType = ContentType('application', 'x-www-form-urlencoded');
      req.add(utf8.encode(Uri(queryParameters: form).query));
      final res = await req.close();
      if (res.statusCode >= 300) {
        throw QrLoginError(res.statusCode == 429
            ? 'rate_limited'
            : res.statusCode >= 500
                ? 'network'
                : 'protocol');
      }
      final body = <int>[];
      await for (final part in res) {
        body.addAll(part);
        if (body.length >= _maxBytes) break;
      }
      final all = <String, String>{};
      res.headers.forEach((k, v) => all[k.toLowerCase()] = v.last);
      return QrReply(body, headers: all, cookies: res.headers[HttpHeaders.setCookieHeader] ?? const []);
    }

    try {
      return await run().timeout(const Duration(seconds: 20));
    } on QrLoginError {
      rethrow;
    } on Exception catch (e) {
      DebugLogger.instance.debug('login', 'phone login: request failed (${e.runtimeType})');
      throw const QrLoginError('network');
    } finally {
      client.close(force: true);
    }
  }

  static QrLoginError _errorFor(int eresult) => QrLoginError(_codes[eresult] ?? 'protocol', eresult);

  static Future<Map<int, Object>> _call(QrPost post, String method, List<int> message) async {
    final reply = await post('$_api$method/v1/', {'input_protobuf_encoded': base64.encode(message)}, _headers);
    final eresult = reply.headers['x-eresult'] ?? '1';
    if (eresult != '1') throw _errorFor(int.tryParse(eresult) ?? 0);
    try {
      return Pb.decode(reply.body);
    } on FormatException {
      throw const QrLoginError('protocol');
    }
  }

  static String _text(Object? v) => v is List<int> ? utf8.decode(v, allowMalformed: true) : '';

  static String _checked(String url) =>
      _challenge.hasMatch(url) ? url : throw const QrLoginError('protocol'); // never hand out any other address

  // -- the login -------------------------------------------------------------------------------
  /// From the code to checked cookies. [onEvent] gets `code` (with the address), `scanned`, `offline` and
  /// `finishing`. [steamId] = the SteamID64 of the settings: nobody else's login is taken.
  static Future<QrResult> run({
    required String name,
    required int minutes,
    required bool Function() cancelled,
    void Function(String phase, String url)? onEvent,
    String Function()? steamId,
    QrPost post = _httpPost,
    QrVerify verify = FreePackagesService.verifySession,
    DateTime Function() clock = DateTime.now,
    Future<void> Function(Duration)? pause,
  }) async {
    final wait = pause ?? (d) => Future<void>.delayed(d);
    final ends = clock().add(Duration(minutes: minutes));
    final log = DebugLogger.instance;
    log.info('login', 'phone login started – waiting for the Steam mobile app');
    try {
      final begun = await _call(post, 'BeginAuthSessionViaQR', [
        ...Pb.text(1, name),
        ...Pb.uint(2, 2),
        ...Pb.bytes(3, [...Pb.text(1, name), ...Pb.uint(2, 2)]),
        ...Pb.text(4, 'Store'),
      ]);
      var client = begun[1];
      final request = begun[3], every = begun[4];
      if (client is! int || client == 0 || request is! Uint8List || request.isEmpty) {
        throw const QrLoginError('protocol');
      }
      final interval = Duration(
          milliseconds: every is double && every >= 1 && every <= 30 ? (every * 1000).round() : 5000);
      var url = _checked(_text(begun[2])), shown = url;
      onEvent?.call('code', url);
      var scanned = false, told = false, offline = false, misses = 0;
      while (true) {
        for (var left = interval; left > Duration.zero; left -= const Duration(milliseconds: 500)) {
          if (cancelled()) throw const QrLoginError('cancelled');
          await wait(left < const Duration(milliseconds: 500) ? left : const Duration(milliseconds: 500));
        }
        if (cancelled()) throw const QrLoginError('cancelled');
        if (!clock().isBefore(ends)) throw const QrLoginError('timeout');
        final Map<int, Object> answer;
        try {
          answer = await _call(post, 'PollAuthSessionStatus', [...Pb.uint(1, client as int), ...Pb.bytes(2, request)]);
        } on QrLoginError catch (e) {
          if (e.code != 'network' || ++misses >= _networkTries) rethrow;
          if (!offline) onEvent?.call('offline', '');
          offline = true;
          continue;
        }
        misses = 0;
        if (cancelled()) throw const QrLoginError('cancelled');
        final next = answer[1];
        if (next is int && next != 0) client = next;
        if (_text(answer[2]).isNotEmpty) url = _checked(_text(answer[2]));
        scanned = scanned || (answer[5] is int && answer[5] != 0);
        final token = _text(answer[3]);
        if (token.isNotEmpty) {
          final mine = (steamId?.call() ?? '').trim(), owner = tokenOwner(token);
          if (owner != null && RegExp(r'^7656\d{13}$').hasMatch(mine) && int.parse(mine) != owner) {
            throw const QrLoginError('account');
          }
          onEvent?.call('finishing', '');
          for (var attempt = 1;; attempt++) {
            // a hiccup after the approval must not cost a second one
            try {
              final done = await _finish(token, post, verify);
              log.info('login', 'phone login approved and verified');
              return done;
            } on QrLoginError catch (e) {
              if (!const ['network', 'verify'].contains(e.code) || attempt == 3 || cancelled()) rethrow;
              await wait(const Duration(seconds: 2));
            }
          }
        }
        if (url != shown || (offline && !scanned)) onEvent?.call('code', shown = url);
        if (scanned && (offline || !told)) {
          told = true;
          onEvent?.call('scanned', '');
        }
        offline = false;
      }
    } on QrLoginError catch (e) {
      final text = 'phone login ended: $e';
      const ['cancelled', 'timeout'].contains(e.code) ? log.info('login', text) : log.warn('login', text);
      return QrResult(ok: false, reason: e.code);
    }
  }

  static String _cookie(List<String> lines, String name) {
    for (final line in lines) {
      final first = line.split(';').first, cut = first.indexOf('=');
      if (cut > 0 && first.substring(0, cut).trim() == name) return first.substring(cut + 1).trim();
    }
    return '';
  }

  /// Hands the login over to one of Steam's sites; '' when none of [entries] is for it.
  static Future<String> _transfer(QrPost post, List<dynamic> entries, String host, int owner) async {
    for (final e in entries) {
      final url = e is Map ? e['url'] : null, params = e is Map ? e['params'] : null;
      final uri = url is String ? Uri.tryParse(url) : null;
      if (uri == null || params is! Map || uri.scheme != 'https' || uri.authority != host) continue;
      final done = await post(url as String, {'steamID': '$owner', for (final p in params.entries) '${p.key}': '${p.value}'}, _headers);
      final login = _cookie(done.cookies, 'steamLoginSecure');
      if (CommunityLogin.split(login).$1 != owner) throw const QrLoginError('protocol');
      return login;
    }
    return '';
  }

  static Future<QrResult> _finish(String token, QrPost post, QrVerify verify) async {
    final owner = tokenOwner(token);
    if (owner == null) throw const QrLoginError('protocol');
    final rng = Random.secure();
    final sid = [for (var i = 0; i < 12; i++) rng.nextInt(256).toRadixString(16).padLeft(2, '0')].join();
    final reply =
        await post(finalizeUrl, {'nonce': token, 'sessionid': sid, 'redir': '$_origin/login/?redir='}, _headers);
    final Object? data;
    try {
      data = jsonDecode(utf8.decode(reply.body));
    } on FormatException {
      throw const QrLoginError('protocol');
    }
    if (data is! Map) throw const QrLoginError('protocol');
    final error = data['error'];
    if (error != null && error != 0) throw _errorFor(error is int ? error : 0);
    final sites = data['transfer_info'] is List ? data['transfer_info'] as List : const [];
    final store = await _transfer(post, sites, storeHost, owner);
    if (store.isEmpty) throw const QrLoginError('protocol');
    var community = '';
    try {
      community = await _transfer(post, sites, communityHost, owner);
    } on QrLoginError catch (e) {
      DebugLogger.instance.debug('login', 'phone login: no community cookie (${e.code})');
    }
    var newer = CommunityLogin.split(_cookie(reply.cookies, 'steamRefresh_steam')).$2;
    if (tokenOwner(newer) != owner || tokenEnds(newer) <= tokenEnds(token)) newer = token;
    final (ok, user) = await verify(sessionId: sid, steamLoginSecure: store);
    if (!ok) throw const QrLoginError('verify');
    return QrResult(ok: true, sessionId: sid, store: store, community: community, user: user, token: newer);
  }

  // -- the kept login ----------------------------------------------------------------------------
  static File _file(String profileDir) => File('$profileDir${Platform.pathSeparator}$tokenFile');

  /// Only ever sealed; without the master key nothing is written and the phone is asked again later.
  static Future<bool> save(String profileDir, String token) async {
    final sealed = SecretBox.seal(token);
    if (token.isEmpty || !sealed.startsWith(SecretBox.prefix)) return false;
    try {
      await Directory(profileDir).create(recursive: true);
      await SafeStore.atomicWriteJson(_file(profileDir).path, {'token': sealed}, keepBackup: false);
      return true;
    } on Exception catch (e) {
      DebugLogger.instance.warn('login', 'phone login: could not be kept (${e.runtimeType})');
      return false;
    }
  }

  static Future<String> load(String profileDir) async {
    if (!await _file(profileDir).exists()) return '';
    final data = await SafeStore.readJson(_file(profileDir).path, fallback: const {}, expect: (d) => d is Map);
    final sealed = data is Map ? data['token'] : null;
    return sealed is String && sealed.startsWith(SecretBox.prefix) ? SecretBox.open(sealed).$1 : '';
  }

  static Future<void> drop(String profileDir) async {
    try {
      final f = _file(profileDir);
      if (await f.exists()) await f.delete();
    } on FileSystemException {
      DebugLogger.instance.warn('login', 'phone login: could not be removed');
    }
  }

  /// Somebody signed in by hand with another account: the kept login must not bring back the old one.
  static Future<void> dropOther(String profileDir, String secure) async {
    final token = await load(profileDir);
    if (token.isNotEmpty && !fits(token, secure)) await drop(profileDir);
  }

  /// Fresh cookies from the kept login; `null` = there is none for the account of that cookie.
  static Future<QrResult?> renew(String profileDir, String secure,
      {QrPost post = _httpPost, QrVerify verify = FreePackagesService.verifySession}) async {
    final token = await load(profileDir);
    if (token.isEmpty || !fits(token, secure)) return null;
    final ends = tokenEnds(token);
    QrResult res;
    try {
      if (ends > 0 && ends * 1000 <= DateTime.now().millisecondsSinceEpoch) throw const QrLoginError('expired');
      res = await _finish(token, post, verify);
      if (res.token != token) await save(profileDir, res.token);
      DebugLogger.instance.info('login', 'phone login: cookies renewed silently');
    } on QrLoginError catch (e) {
      DebugLogger.instance.warn('login', 'phone login: silent renewal failed: $e');
      if (const ['denied', 'expired'].contains(e.code)) await drop(profileDir);
      res = QrResult(ok: false, reason: e.code);
    }
    return res;
  }
}
