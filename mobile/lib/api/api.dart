import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart';
import 'package:steam_idle_preview/core/relay_letter.dart';
import 'package:steam_idle_preview/core/remote_server.dart' show kDiscoverMagic, kDiscoverMinBytes, kRemoteApiVersion;
import 'package:steam_idle_preview/core/remote_tls.dart' show RemoteTls;

import 'models.dart';
import 'pairing.dart';
import 'ping_history.dart';

/// Why a call failed, so the screen can say it in the user's words.
sealed class ApiError implements Exception {
  const ApiError();
}

class OfflineError extends ApiError {
  const OfflineError([this.cause]);
  final Object? cause;
}

/// The way through the letter box failed too (v4.5.9). code: offline | silent | key | limit | gone | net | http
class RoadError extends OfflineError {
  const RoadError(this.code) : super(code);
  final String code;

  /// Only these say something about the PC; the others are about the letter box.
  bool get pcOffline => const {'offline', 'silent', 'net'}.contains(code);
}

class AuthError extends ApiError {
  const AuthError([this.serverTime, this.otp = true]);

  /// Unix time the PC sent with the refusal (v3.6.5+), lets the app correct its clock.
  final int? serverTime;

  /// False when the PC has no pairing secret (encryption off) and so takes no one-time codes.
  final bool otp;
}

class LockedError extends ApiError {
  const LockedError();
}

class TooNewError extends ApiError {
  const TooNewError(this.api);
  final int api;
}

/// The PC showed another certificate than the pinned one and could not prove it
/// (no pairing secret, or a wrong proof): someone may be in between, or the PC
/// signed all phones out. The user has to pair again.
class CertError extends ApiError {
  const CertError(this.seen);
  final String seen;
}

class ServerError extends ApiError {
  const ServerError(this.code, this.text);
  final int code;
  final String text;
}

/// Client for the remote API v1 of one PC (docs/REMOTE_API.md).
///
/// For an encrypted PC (`https`) the connection is accepted only when the
/// certificate's SHA-256 fingerprint is the pinned [fp]. When the PC shows a
/// new certificate, the client asks it for a proof (`GET /api/v1/cert`, an
/// HMAC with the pairing [secret]); a valid proof replaces the pin
/// ([onPinChanged]) and the call is repeated, otherwise [CertError].
///
/// v3.6.5: with a pairing [secret] every call carries a one-time code
/// (`Authorization: SIA-OTP <code>`, TOTP) instead of the pairing code; an older
/// PC that does not know it gets the pairing code. When the PC cannot be
/// reached, the app looks for it on the home network ([discover]) and, if it
/// answers at a new address, stores it ([onHostChanged]) and repeats the call.
///
/// v4.5.9: when the PC told the phone its letter box ([relay]), a PC that does not answer directly is asked
/// through it (docs/REMOTE_API.md, "On the road"). The way found is remembered for all calls ([wayOf]).
class Api {
  Api(this.baseUrl, this.token, {this.fp = '', this.secret = '', this.onPinChanged, this.onHostChanged, this.pcPort = 0, this.relay});
  Api.forPc(Pc pc, {void Function(String fp)? onPinChanged, void Function(String host)? onHostChanged})
      : this(pc.baseUrl, pc.token,
            fp: pc.fp, secret: pc.secret, onPinChanged: onPinChanged, onHostChanged: onHostChanged, pcPort: pc.port, relay: pc.relay);
  Api.forTarget(PairTarget t)
      : this(Pc(id: '', host: t.host, port: t.port, token: t.token, fp: t.fp).baseUrl, t.token, fp: t.fp, secret: t.secret);

  String baseUrl;
  final String token;
  String fp;
  final String secret;
  final void Function(String fp)? onPinChanged;
  final void Function(String host)? onHostChanged;

  final RelayWay? relay;

  /// `auto`, `home` (never through the letter box) or `only` (never directly): AppPrefs.road.
  static String roadMode = 'auto';

  /// The way that worked last, per pairing secret: through the letter box or not, and until when that counts.
  static final Map<String, (bool, DateTime)> _ways = {};
  static final Set<String> _looking = {};
  static const wayFor = Duration(seconds: 60);

  /// `true` = through the letter box, `false` = directly, `null` = not known yet.
  static bool? wayOf(Pc pc) => pc.relay == null || roadMode == 'home' ? null : _ways[pc.secret]?.$1;

  /// The phone may be in another network now: look again.
  static void forgetWays() => _ways.clear();

  /// Port of the PC, for finding it at a new address (0 = don't search).
  final int pcPort;

  /// Seconds the PC's clock is ahead of the phone's, per PC address (from a refusal).
  static final Map<String, int> _clockOffset = {};

  /// Addresses of PCs older than v3.6.5 (no one-time codes): they get the pairing code.
  static final Set<String> _noOtp = {};

  /// Last search per pairing secret, so an offline PC is not searched for on every call.
  static final Map<String, DateTime> _lastSearch = {};
  static const searchPause = Duration(seconds: 60);

  /// Where [discover] sends its broadcast; tests point it at the loopback address.
  static InternetAddress? discoverTarget;

  bool get _useOtp => secret.isNotEmpty && !_noOtp.contains(baseUrl);

  /// The `Authorization` header of the next call.
  String authHeader() {
    if (!_useOtp) return 'Bearer $token';
    final now = DateTime.now().millisecondsSinceEpoch ~/ 1000 + (_clockOffset[baseUrl] ?? 0);
    return 'SIA-OTP ${RemoteTls.otpCode(secret, atSeconds: now)}';
  }

  /// Connects without a pin and reports the PC's certificate fingerprint – only
  /// for showing it to the user before pairing ("compare with the PC").
  static Future<(Ping, String)> probe(String host, int port) async {
    final api = Api(Pc(id: '', host: host, port: port, token: '', fp: 'x').baseUrl, '');
    final (json, seen) = await api._once('GET', 'ping', auth: false, trustAny: true);
    final p = Ping.fromJson(json);
    if (p.api > supportedApi) throw TooNewError(p.api);
    return (p, seen);
  }

  /// `GET /api/v1/pairing`: the secret for later renewals (after pairing by typing).
  Future<String> pairingSecret() async => '${(await _call('GET', 'pairing'))['secret'] ?? ''}';

  /// The newest API version this app understands – the same constant the PC programs use.
  static const supportedApi = kRemoteApiVersion;

  Future<Ping> ping() async {
    final p = Ping.fromJson(await _call('GET', 'ping', auth: false));
    if (p.api > supportedApi) throw TooNewError(p.api);
    return p;
  }

  Future<Status> status() async => Status.fromJson(await _call('GET', 'status'));

  Future<GamePage> games(GameList list, String filter, String query, int offset, {int limit = 50}) async =>
      GamePage.fromJson(await _call('GET',
          'games?list=${list.api}&filter=${Uri.encodeQueryComponent(filter)}&q=${Uri.encodeQueryComponent(query)}&offset=$offset&limit=$limit'));

  Future<List<String>> log([int n = 150]) async {
    final j = await _call('GET', 'log?n=$n');
    return (j['lines'] is List ? j['lines'] as List : const []).map((e) => '$e').toList();
  }

  /// Statistics, rank and schedules, one game, its achievements (PC v4.4.8+).
  Future<Map<String, dynamic>> details() => _call('GET', 'details');
  Future<Map<String, dynamic>> game(int appid) => _call('GET', 'game?appid=$appid');
  Future<Map<String, dynamic>> achievements(int appid) => _call('GET', 'achievements?appid=$appid');

  /// State and channel of the push messages (PC v4.3.1+).
  Future<PushInfo> push() async => PushInfo.fromJson(await _call('GET', 'push'));

  /// The Steam sign-in the PC hands to this phone (PC v4.4.6+).
  Future<LoginInfo> steamLogin() async => LoginInfo.fromJson(await _call('GET', 'steam_login'));

  /// News since [since]. With [wait] (seconds, v4.7.7) the PC answers as soon as there is some; only the direct way waits.
  Future<EventPage> events(int since, {int wait = 0}) async =>
      EventPage.fromJson(await _call('GET', 'events?since=${since < 0 ? 0 : since}', wait: wait));

  /// `true` = the next call takes the way through the letter box.
  bool get far => relay != null && secret.isNotEmpty && roadMode != 'home' && (roadMode == 'only' || _ways[secret]?.$1 == true);

  /// Runs a command. Returns the PC's (translated) message; a refusal throws [ServerError].
  Future<String> action(String action, [Map<String, Object> extra = const {}]) async {
    final j = await _call('POST', 'action', body: {'action': action, ...extra});
    return '${j['message'] ?? ''}';
  }

  /// The letter box of the PC, `null` = none (v4.5.9).
  Future<RelayWay?> road() async => RelayWay.from(await _call('GET', 'relay'));

  Future<Map<String, dynamic>> _call(String method, String path, {Map<String, Object>? body, bool auth = true, int wait = 0}) async {
    final way = relay;
    if (way == null || secret.isEmpty || roadMode == 'home') return _near(method, path, body: body, auth: auth, wait: wait);
    final known = _ways[secret];
    if (roadMode == 'only' || known?.$1 == true) {
      if (roadMode != 'only' && known!.$2.isBefore(DateTime.now())) unawaited(_lookNear());
      try {
        return await _far(way, method, path, body);
      } on RoadError {
        _ways.remove(secret); // look again next time
        rethrow;
      }
    }
    // Before a command it has to be sure who answers: a command is never sent twice.
    if ((known == null || known.$2.isBefore(DateTime.now())) && !await _knock()) {
      try {
        final got = await _far(way, method, path, body);
        _ways[secret] = (true, DateTime.now().add(wayFor));
        return got;
      } on RoadError {
        if (!await _lookNear()) rethrow; // the PC may just have a new address at home
      } on ServerError {
        _ways[secret] = (true, DateTime.now().add(wayFor)); // the PC did answer
        rethrow;
      }
    }
    try {
      return await _near(method, path, body: body, auth: auth, wait: wait);
    } on ApiError catch (e) {
      if (e is! OfflineError && e is! CertError) rethrow;
      _ways.remove(secret);
      if (method != 'GET') rethrow;
      return await _far(way, method, path, body);
    }
  }

  /// One round trip phone → PC → phone with a stopwatch (v4.6.8), over the way every call takes right now;
  /// `true` = through the letter box. Finding out which way that is does not count; connecting, encrypting
  /// and the PC's answer do. Same rules as `timedPing` in `API.swift`.
  Future<(double, bool)> timedPing() async {
    Future<double> stop(Future<Object?> Function() work) async {
      final watch = Stopwatch()..start();
      await work();
      return watch.elapsedMicroseconds / 1000;
    }

    final way = secret.isEmpty || roadMode == 'home' ? null : relay, known = _ways[secret];
    var direct = way == null || (roadMode != 'only' && known?.$1 != true);
    if (direct && way != null && (known == null || known.$2.isBefore(DateTime.now()))) direct = await _knock();
    if (direct) {
      try {
        return (await stop(() => _callPinned('GET', 'ping', auth: false)), false);
      } on ApiError catch (e) {
        if (way == null || (e is! OfflineError && e is! CertError)) rethrow;
        _ways.remove(secret);
      }
    }
    try {
      final ms = await stop(() => _far(way!, 'GET', 'ping', null));
      if (roadMode != 'only') _ways.putIfAbsent(secret, () => (true, DateTime.now().add(wayFor)));
      return (ms, true);
    } on RoadError {
      _ways.remove(secret); // look again next time
      rethrow;
    }
  }

  /// The PC's history of the pings from [since] (milliseconds, 0 = all) on (PC v4.7.2+).
  Future<PingHistory> pings({int since = 0, int limit = 200}) async =>
      PingHistory.fromJson(await _call('GET', 'pings?since=$since&limit=$limit'));

  /// Brings measurements to the PC, gives a mark back or asks for one: docs/REMOTE_API.md, "Pings".
  Future<Map<String, dynamic>> sendPings(Map<String, Object> body) => _call('POST', 'pings', body: body);

  /// Does the PC answer directly? Quick, so the way through the letter box starts soon.
  Future<bool> _knock() async {
    try {
      await _callPinned('GET', 'ping', auth: false).timeout(const Duration(milliseconds: 2500));
      _ways[secret] = (false, DateTime.now().add(wayFor));
      return true;
    } on Object {
      return false;
    }
  }

  /// Back home? Runs beside the calls through the letter box.
  Future<bool> _lookNear() async {
    if (!_looking.add(secret)) return false;
    try {
      if (await _knock() || await _findMovedPc() && await _knock()) return true;
      if (_ways[secret]?.$1 == true) _ways[secret] = (true, DateTime.now().add(wayFor));
      return false;
    } finally {
      _looking.remove(secret);
    }
  }

  Future<Map<String, dynamic>> _far(RelayWay way, String method, String path, Map<String, Object>? body) async {
    final int code;
    final Object? content;
    try {
      (code, content) = await relayCall(way, secret, method, '/api/v1/$path',
          body: body, clockOffset: _clockOffset[way.url] ?? 0, onClock: (o) => _clockOffset[way.url] = o);
    } on RelayError catch (e) {
      throw RoadError(e.code);
    }
    final json = content is Map ? content.cast<String, dynamic>() : <String, dynamic>{};
    final err = '${json['error'] ?? ''}';
    if (code == 429) throw const LockedError();
    if (code == 401 || code == 408) throw const RoadError('key');
    if (code >= 400) throw ServerError(code, err.isEmpty ? 'HTTP $code' : err);
    if (json['ok'] == false) throw ServerError(code, err);
    return json;
  }

  Future<Map<String, dynamic>> _near(String method, String path, {Map<String, Object>? body, bool auth = true, int wait = 0}) async {
    try {
      return await _callAuth(method, path, body: body, auth: auth, wait: wait);
    } on OfflineError {
      if (!await _findMovedPc()) rethrow;
      return await _callAuth(method, path, body: body, auth: auth, wait: wait);
    }
  }

  Future<Map<String, dynamic>> _callAuth(String method, String path, {Map<String, Object>? body, bool auth = true, int wait = 0}) async {
    try {
      return await _callPinned(method, path, body: body, auth: auth, wait: wait);
    } on AuthError catch (e) {
      if (!auth || !_useOtp) rethrow;
      final t = e.serverTime;
      if (t == null || !e.otp) {
        _noOtp.add(baseUrl); // PC before v3.6.5 or without encryption: use the pairing code
      } else {
        final offset = t - DateTime.now().millisecondsSinceEpoch ~/ 1000;
        if ((offset - (_clockOffset[baseUrl] ?? 0)).abs() < 20) rethrow; // clock fine: really refused
        _clockOffset[baseUrl] = offset;
      }
      return await _callPinned(method, path, body: body, auth: auth, wait: wait);
    }
  }

  Future<Map<String, dynamic>> _callPinned(String method, String path, {Map<String, Object>? body, bool auth = true, int wait = 0}) async {
    try {
      return (await _once(method, path, body: body, auth: auth, wait: wait)).$1;
    } on CertError catch (e) {
      if (secret.isEmpty || !baseUrl.startsWith('https')) rethrow;
      fp = await _renewPin(e.seen);
      onPinChanged?.call(fp);
      return (await _once(method, path, body: body, auth: auth, wait: wait)).$1;
    }
  }

  /// The PC did not answer: ask the home network whether it moved to a new address.
  Future<bool> _findMovedPc() async {
    if (secret.isEmpty || pcPort <= 0) return false;
    final last = _lastSearch[secret];
    if (last != null && DateTime.now().difference(last) < searchPause) return false;
    _lastSearch[secret] = DateTime.now();
    final host = await discover(secret, pcPort);
    if (host == null) return false;
    final uri = Uri.parse(baseUrl);
    if (uri.host == host) return false;
    baseUrl = uri.replace(host: host).toString().replaceAll(RegExp(r'/$'), '');
    onHostChanged?.call(host);
    return true;
  }

  /// UDP broadcast on [port]: the PC whose ID matches [secret] answers (`remote_server.py`,
  /// `discover_answer`). Returns its address, `null` when none answered within [wait].
  static Future<String?> discover(String secret, int port,
      {Duration wait = const Duration(seconds: 2), InternetAddress? target}) async {
    final id = RemoteTls.pcId(secret);
    RawDatagramSocket? sock;
    try {
      sock = await RawDatagramSocket.bind(InternetAddress.anyIPv4, 0);
      sock.broadcastEnabled = true;
      final req = List<int>.filled(kDiscoverMinBytes, 0x20)..setAll(0, ascii.encode(kDiscoverMagic));
      final found = Completer<String?>();
      final s = sock;
      s.listen((event) {
        if (event != RawSocketEvent.read) return;
        final dg = s.receive();
        if (dg == null || found.isCompleted) return;
        try {
          final j = jsonDecode(utf8.decode(dg.data));
          if (j is Map && j['sia'] == 1 && j['id'] == id) found.complete(dg.address.address);
        } catch (_) {}
      }, onError: (_) {});
      s.send(req, target ?? discoverTarget ?? InternetAddress('255.255.255.255'), port);
      return await found.future.timeout(wait, onTimeout: () => null);
    } catch (_) {
      return null;
    } finally {
      sock?.close();
    }
  }

  /// The PC has a new certificate: accept it only with a valid proof made with the pairing secret.
  Future<String> _renewPin(String seen) async {
    final (json, got) = await _once('GET', 'cert', auth: false, trustAny: true);
    final claimed = '${json['fingerprint'] ?? ''}'.toLowerCase();
    final proof = '${json['proof'] ?? ''}'.toLowerCase();
    final expected = RemoteTls.certProof(secret, got);
    if (got.isEmpty || claimed != got || !_sameText(proof, expected)) throw CertError(got.isEmpty ? seen : got);
    return got;
  }

  static bool _sameText(String a, String b) {
    if (a.length != b.length) return false;
    var diff = 0;
    for (var i = 0; i < a.length; i++) {
      diff |= a.codeUnitAt(i) ^ b.codeUnitAt(i);
    }
    return diff == 0;
  }

  Future<(Map<String, dynamic>, String)> _once(String method, String path,
      {Map<String, Object>? body, bool auth = true, bool trustAny = false, int wait = 0}) async {
    var seen = '';
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 6);
    client.badCertificateCallback = (cert, host, port) {
      // The PC's certificate is self-made, so it always lands here: pinning decides.
      seen = sha256.convert(cert.der).toString();
      return trustAny || (fp.isNotEmpty && seen == fp.toLowerCase());
    };
    try {
      final req = await client.openUrl(method, Uri.parse('$baseUrl/api/v1/$path${wait > 0 ? '&wait=$wait' : ''}'));
      req.headers.set(HttpHeaders.acceptHeader, 'application/json');
      if (auth) req.headers.set(HttpHeaders.authorizationHeader, authHeader());
      if (body != null) {
        // The PC reads exactly Content-Length bytes (no chunked transfer), so set it.
        final bytes = utf8.encode(jsonEncode(body));
        req.headers.contentType = ContentType.json;
        req.contentLength = bytes.length;
        req.add(bytes);
      }
      final res = await req.close().timeout(Duration(seconds: wait + 12));
      final text = await res.transform(utf8.decoder).join().timeout(const Duration(seconds: 12));
      Map<String, dynamic> json;
      try {
        final d = jsonDecode(text);
        json = d is Map ? d.cast<String, dynamic>() : <String, dynamic>{};
      } catch (_) {
        json = <String, dynamic>{};
      }
      final code = res.statusCode;
      if (code == 401) throw AuthError(json['time'] is int ? json['time'] as int : null, json['otp'] != false);
      if (code == 429) throw const LockedError();
      final err = '${json['error'] ?? ''}';
      if (code >= 400) throw ServerError(code, err.isEmpty ? 'HTTP $code' : err);
      if (json['ok'] == false) throw ServerError(code, err);
      return (json, seen);
    } on ApiError {
      rethrow;
    } on Object catch (e) {
      if (!trustAny && seen.isNotEmpty && seen != fp.toLowerCase()) throw CertError(seen);
      // SocketException, TimeoutException, HandshakeException, …
      throw OfflineError(e);
    } finally {
      client.close(force: true);
    }
  }
}
