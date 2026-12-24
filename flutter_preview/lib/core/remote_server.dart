import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:typed_data';

import 'remote_details.dart';
import 'remote_tls.dart';
import 'remote_web_assets.dart';
import 'debug_log.dart';

/// Version of the phone remote API. Bump only for breaking changes; new
/// features go into [kRemoteCapabilities] (same list as the Python app).
const int kRemoteApiVersion = 1;

const List<String> kRemoteCapabilities = [
  'status', 'games', 'log', 'events',
  'action:playtime_start', 'action:playtime_stop', 'action:achievements_start', 'action:achievements_stop',
  'action:free_start', 'action:free_stop', 'action:library_reload', 'action:set_playtime_slots',
  'action:game_toggle', 'otp', 'discover',
  'push', 'relay', 'action:push_on', 'action:push_off', 'action:push_test',
  'game', 'achievements', 'details',
  'steam_login', 'action:steam_login_start', 'action:steam_login_cancel',
];

/// v3.6.5: the phone app broadcasts this on UDP (same port as the web server) to find
/// its PC at a new address. Same rules as `remote_server.py`.
const String kDiscoverMagic = 'SIA-DISCOVER/1';
const int kDiscoverMinBytes = 64; // a request must be at least as big as the answer
const int kDiscoverMaxPerSecond = 5;

/// Percent-encodes everything but `A-Z a-z 0-9 - _ . ~` (same as Python's `quote(…, safe='')`):
/// an own password for the one-time codes may hold `&`, `=`, `#` … (v3.6.5).
String remoteQueryEscape(String s) {
  final out = StringBuffer();
  for (final b in utf8.encode(s)) {
    final c = String.fromCharCode(b);
    if (RegExp(r'[A-Za-z0-9\-_.~]').hasMatch(c)) {
      out.write(c);
    } else {
      out.write('%${b.toRadixString(16).toUpperCase().padLeft(2, '0')}');
    }
  }
  return out.toString();
}

/// Answer to a discovery broadcast: only the port and a secret-derived ID, `null` = ignore.
List<int>? remoteDiscoverAnswer(List<int> request, int port, String pairSecret, bool tls) {
  if (pairSecret.isEmpty || request.length < kDiscoverMinBytes) return null;
  final magic = ascii.encode(kDiscoverMagic);
  for (var i = 0; i < magic.length; i++) {
    if (request[i] != magic[i]) return null;
  }
  final body = utf8.encode(jsonEncode({'sia': 1, 'port': port, 'id': RemoteTls.pcId(pairSecret), 'tls': tls}));
  return body.length <= request.length ? body : null;
}

/// Unauthenticated hello: lets a client recognise the PC before pairing.
Map<String, dynamic> remotePingInfo(String appKind, String version, {bool tls = false}) => {
      'app': appKind,
      'version': version,
      'api': kRemoteApiVersion,
      'name': Platform.localHostname,
      'tls': tls,
      'capabilities': [...kRemoteCapabilities, if (tls) 'tls'],
      'time': DateTime.now().millisecondsSinceEpoch ~/ 1000, // lets the phone correct its clock
    };

/// Turns successive status snapshots into events (run started/finished/stopped,
/// game finished, packages added) for `GET /api/v1/events?since=N`. Kinds and
/// fields are language-neutral, the client words them (same as Python).
class RemoteEventFeed {
  RemoteEventFeed({this.maxLength = 500});

  static const modes = ['playtime', 'achievements', 'free'];
  final int maxLength;
  final List<Map<String, dynamic>> events = [];
  int seq = 0;
  Map<String, dynamic>? _last;

  Map<String, dynamic> emit(String kind, [Map<String, dynamic> data = const {}]) {
    seq++;
    final ev = <String, dynamic>{
      'seq': seq,
      'time': DateTime.now().millisecondsSinceEpoch ~/ 1000,
      'kind': kind,
      ...data,
    };
    events.add(ev);
    if (events.length > maxLength) events.removeRange(0, events.length - maxLength);
    return ev;
  }

  Map<String, dynamic> since(int s) => {'seq': seq, 'events': events.where((e) => (e['seq'] as int) > s).toList()};

  List<Map<String, dynamic>> observe(Map<String, dynamic> status) {
    final out = <Map<String, dynamic>>[];
    final prev = _last;
    _last = status;
    if (prev == null) return out;
    Map m(Map<String, dynamic> s, String k) => (s[k] is Map) ? s[k] as Map : const {};
    for (final mode in modes) {
      final was = m(prev, mode)['running'] == true;
      final now = m(status, mode)['running'] == true;
      if (now && !was) {
        out.add(emit('${mode}_started'));
      } else if (was && !now) {
        final key = mode == 'achievements' ? 'open_games' : (mode == 'free' ? 'waiting' : 'open');
        final left = (m(status, mode)[key] as num?) ?? 1;
        out.add(emit(left == 0 ? '${mode}_finished' : '${mode}_stopped'));
      }
      if (mode != 'free' && m(status, mode)['standby'] == true && m(prev, mode)['standby'] != true) {
        out.add(emit('${mode}_standby'));
      }
    }
    final before = <String, Map>{
      for (final g in (prev['active'] as List? ?? const [])) '${(g as Map)['mode']}:${g['appid']}': g,
    };
    final after = {for (final g in (status['active'] as List? ?? const [])) '${(g as Map)['mode']}:${g['appid']}'};
    before.forEach((key, g) {
      if (!after.contains(key) && g['mode'] == 'playtime' && ((g['progress'] as num?) ?? 0) >= 0.98) {
        out.add(emit('game_finished', {'appid': g['appid'], 'name': g['name'], 'mode': 'playtime'}));
      }
    });
    final c0 = (m(prev, 'free')['claimed_session'] as num?)?.toInt() ?? 0;
    final c1 = (m(status, 'free')['claimed_session'] as num?)?.toInt() ?? 0;
    if (c1 > c0) out.add(emit('free_claimed', {'count': c1 - c0, 'total': c1}));
    return out;
  }
}

/// `paused` of a mode in the status (v4.3.5): why its games wait, '' when they do not.
String pauseReason(String mode,
    {required bool ownPlay, required Set<String> other, required Set<String> schedule}) {
  if (ownPlay) return 'own_play';
  if (other.contains(mode)) return 'other_device';
  return schedule.contains(mode) ? 'schedule' : '';
}

/// What the phone remote may read and do. The app's main state implements it;
/// tests use a fake. Every method runs on the UI isolate, so implementations
/// may read and change widget state directly.
abstract class RemoteBridge {
  /// Snapshot for `GET /api/v1/status` (see docs/REMOTE_API.md).
  Map<String, dynamic> remoteStatus();

  /// One page of a list (`playtime`, `achievements` or `free`).
  Map<String, dynamic> remoteList(String list, String filter, String query, int offset, int limit);

  /// The newest [n] log lines, newest first.
  List<String> remoteLog(int n);

  /// Runs an action; returns `{'ok': true, 'message': ...}` or `{'ok': false, 'error': ...}`.
  Future<Map<String, dynamic>> remoteAction(String action, Map<String, dynamic> body);

  /// `GET /api/v1/push` (v4.3.1): state and channel of the push messages; the channel only when [encrypted].
  Map<String, dynamic> remotePush(bool encrypted);

  /// `GET /api/v1/steam_login` (v4.4.6): the sign-in handed to the phone; its address only when [encrypted].
  Map<String, dynamic> remoteSteamLogin(bool encrypted);
}

/// v4.5.9: a bridge that knows the way on the road (see remote_relay.dart).
abstract class RemoteOnTheRoad {
  /// `GET /api/v1/relay`: address and keys of the letter box; only when [encrypted].
  Map<String, dynamic> remoteRelay(bool encrypted);
}

/// Pairing codes: 8 characters without look-alikes (no 0/O, 1/I/L).
class RemoteToken {
  static const _alphabet = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';

  static String generate([math.Random? rng]) {
    final r = rng ?? math.Random.secure();
    return List.generate(8, (_) => _alphabet[r.nextInt(_alphabet.length)]).join();
  }

  /// "abcd-efgh " -> "ABCDEFGH": the phone may type it any way.
  static String normalize(String raw) => raw.toUpperCase().replaceAll(RegExp(r'[^A-Z0-9]'), '');

  /// "ABCDEFGH" -> "ABCD-EFGH" for display.
  static String pretty(String token) {
    final t = normalize(token);
    return t.length == 8 ? '${t.substring(0, 4)}-${t.substring(4)}' : t;
  }

  /// Compares in constant time so the code cannot be guessed character by character.
  static bool matches(String given, String expected) {
    final a = utf8.encode(normalize(given));
    final b = utf8.encode(normalize(expected));
    if (b.isEmpty) return false;
    var diff = a.length ^ b.length;
    for (var i = 0; i < b.length; i++) {
      diff |= (i < a.length ? a[i] : 0) ^ b[i];
    }
    return diff == 0;
  }
}

/// Tiny HTTP server for the phone remote: serves the web page and a JSON API.
///
/// Listens on every network interface (home Wi-Fi and Tailscale). Every API
/// call needs the pairing code as `Authorization: Bearer <code>` or (v3.6.5) a
/// one-time code from the pairing secret as `Authorization: SIA-OTP <code>`; after
/// [maxFailures] wrong codes an address is locked out for [lockout].
class RemoteServer {
  RemoteServer({
    required this.bridge,
    required this.appKind,
    required this.version,
    this.maxFailures = 10,
    this.lockout = const Duration(minutes: 1),
  });

  final RemoteBridge bridge;
  final String appKind; // 'flutter' | 'python'
  final String version;
  final int maxFailures;
  final Duration lockout;

  HttpServer? _server;
  RawDatagramSocket? _discover;
  Timer? _watch;
  final RemoteEventFeed feed = RemoteEventFeed();
  String _token = '';
  final Map<String, int> _failures = {};

  /// Wrong-code bookkeeping is capped at this many addresses.
  static const int maxTrackedAddresses = 4096;

  /// Largest accepted body of POST /api/v1/action (bytes), like the Python server.
  static const int maxActionBody = 4096;

  /// Reads at most [limit] bytes of [body]; `null` when the declared or actual size is larger.
  static Future<String?> readLimitedBody(Stream<List<int>> body, int limit, {int declaredLength = -1}) async {
    if (body is HttpRequest && body.contentLength > limit) return null;
    if (declaredLength > limit) return null;
    final buf = BytesBuilder(copy: false);
    await for (final chunk in body) {
      if (buf.length + chunk.length > limit) return null;
      buf.add(chunk);
    }
    return utf8.decode(buf.takeBytes(), allowMalformed: true);
  }
  final Map<String, DateTime> _lockedUntil = {};

  RemoteCertInfo? _tls;
  String _pairSecret = '';
  String get pairSecret => _pairSecret;

  bool get running => _server != null;

  /// Whether the phone's broadcast is answered (the UDP port could be taken by another program).
  bool get discoverable => _discover != null;
  int get port => _server?.port ?? 0;
  bool get encrypted => _tls != null;
  RemoteCertInfo? get tls => _tls;

  /// Starts listening (restarts when already running). Throws a
  /// [SocketException] when the port is taken, a [TlsException] when the
  /// certificate files cannot be used. With [tls] the server speaks HTTPS.
  Future<void> start({
    required int port,
    required String token,
    InternetAddress? address,
    RemoteCertInfo? tls,
    String pairSecret = '',
  }) async {
    await stop();
    _token = token;
    _pairSecret = pairSecret;
    _failures.clear();
    _lockedUntil.clear();
    final addr = address ?? InternetAddress.anyIPv4;
    final HttpServer server;
    if (tls != null) {
      final ctx = SecurityContext(withTrustedRoots: false)
        ..useCertificateChainBytes(tls.certFile.readAsBytesSync())
        ..usePrivateKeyBytes(tls.keyFile.readAsBytesSync());
      server = await HttpServer.bindSecure(addr, port, ctx, shared: false);
    } else {
      server = await HttpServer.bind(addr, port, shared: false);
    }
    _tls = tls;
    server.autoCompress = true;
    _server = server;
    server.listen((req) => unawaited(_handle(req)), onError: (_) {});
    await _startDiscovery(addr, server.port);
    _watch = Timer.periodic(const Duration(seconds: 5), (_) {
      try {
        feed.observe(bridge.remoteStatus());
      } catch (e) {
        // Next tick tries again; logged once per minute at most (debug level).
        final now = DateTime.now();
        if (_lastWatchError == null || now.difference(_lastWatchError!) > const Duration(minutes: 1)) {
          _lastWatchError = now;
          DebugLogger.instance.debug('remote', 'event feed status failed: ${e.runtimeType}');
        }
      }
    });
  }

  DateTime? _lastWatchError;

  /// Answers the phone's broadcast on UDP [port]; failing to bind is not an error
  /// (the phone then cannot find a moved PC by itself).
  Future<void> _startDiscovery(InternetAddress addr, int port) async {
    try {
      final sock = await RawDatagramSocket.bind(addr, port, reuseAddress: false);
      var window = 0, count = 0;
      sock.listen((event) {
        if (event != RawSocketEvent.read) return;
        final dg = sock.receive();
        if (dg == null) return;
        final now = DateTime.now().millisecondsSinceEpoch ~/ 1000;
        if (now != window) {
          window = now;
          count = 0;
        }
        if (++count > kDiscoverMaxPerSecond) return;
        final answer = remoteDiscoverAnswer(dg.data, this.port, _pairSecret, encrypted);
        if (answer != null) sock.send(answer, dg.address, dg.port);
      }, onError: (_) {});
      _discover = sock;
    } catch (e) {
      _discover = null;
      DebugLogger.instance.debug('remote', 'UDP port $port cannot be used, the phone cannot find this PC by itself: ${e.runtimeType}');
    }
  }

  Future<void> stop() async {
    _discover?.close();
    _discover = null;
    _watch?.cancel();
    _watch = null;
    final s = _server;
    _server = null;
    _tls = null;
    if (s != null) await s.close(force: true);
  }

  /// The PC's IPv4 addresses the phone can use, best first: home network,
  /// then Tailscale (100.64.0.0/10), then the rest.
  static Future<List<RemoteAddress>> localAddresses() async {
    final out = <RemoteAddress>[];
    try {
      final ifaces = await NetworkInterface.list(type: InternetAddressType.IPv4, includeLoopback: false);
      for (final iface in ifaces) {
        for (final a in iface.addresses) {
          out.add(RemoteAddress(a.address, iface.name, kindOf(a.address)));
        }
      }
    } catch (_) {}
    out.sort((a, b) => a.kind.index.compareTo(b.kind.index));
    return out;
  }

  /// An IPv4 address in its plain form, else ''.
  static String plainIp(Object? value) {
    final ip = '${value ?? ''}'.trim(), parts = ip.split('.');
    final good = parts.length == 4 && parts.every((p) => RegExp(r'^\d{1,3}$').hasMatch(p) && '${int.parse(p)}' == p && int.parse(p) < 256);
    return good ? ip : '';
  }

  /// Index of the address for the QR code: the chosen one; while it is gone, one of the same kind,
  /// else the first. -1 = there is none.
  static int usedAddress(List<RemoteAddress> addresses, String wanted) {
    final same = addresses.indexWhere((a) => a.ip == wanted);
    if (same >= 0) return same;
    final kind = wanted.isEmpty ? -1 : addresses.indexWhere((a) => a.kind == kindOf(wanted));
    return kind >= 0 ? kind : (addresses.isEmpty ? -1 : 0);
  }

  /// Kind of address -> when a phone with the right code asked last.
  final Map<RemoteAddressKind, DateTime> seen = {};

  /// Letters from the road come from this PC itself; the letter box counts those.
  void notePhone(String ip) {
    if (!ip.startsWith('127.')) seen[kindOf(ip)] = DateTime.now();
  }

  static RemoteAddressKind kindOf(String ip) {
    final p = ip.split('.').map((s) => int.tryParse(s) ?? -1).toList();
    if (p.length != 4) return RemoteAddressKind.other;
    if (p[0] == 100 && p[1] >= 64 && p[1] <= 127) return RemoteAddressKind.tailscale;
    if (p[0] == 192 && p[1] == 168) return RemoteAddressKind.home;
    if (p[0] == 10) return RemoteAddressKind.home;
    if (p[0] == 172 && p[1] >= 16 && p[1] <= 31) return RemoteAddressKind.home;
    if (p[0] == 169 && p[1] == 254) return RemoteAddressKind.other;
    return RemoteAddressKind.other;
  }

  // -- request handling ------------------------------------------------------

  Future<void> _handle(HttpRequest req) async {
    final res = req.response;
    res.headers.set('Cache-Control', 'no-store');
    res.headers.set('X-Content-Type-Options', 'nosniff');
    res.headers.set('Referrer-Policy', 'no-referrer');
    try {
      final path = req.uri.path;
      if (path.startsWith('/api/')) {
        // A future native app built on web technology calls from its own origin.
        // Safe: there are no cookies, every call needs the pairing code.
        res.headers.set('Access-Control-Allow-Origin', '*');
        res.headers.set('Access-Control-Allow-Headers', 'Authorization, Content-Type');
        res.headers.set('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
      }
      if (req.method == 'GET' && (path == '/' || path == '/index.html')) {
        res.headers.contentType = ContentType.html;
        res.write(kRemoteIndexHtml);
      } else if (req.method == 'GET' && (path == '/icon.png' || path == '/apple-touch-icon.png')) {
        res.headers.contentType = ContentType('image', 'png');
        res.headers.set('Cache-Control', 'max-age=86400');
        res.add(base64Decode(kRemoteIconPngBase64));
      } else if (req.method == 'GET' && path == '/manifest.webmanifest') {
        res.headers.contentType = ContentType('application', 'manifest+json', charset: 'utf-8');
        res.write(jsonEncode(manifest()));
      } else if (req.method == 'OPTIONS' && path.startsWith('/api/')) {
        res.statusCode = HttpStatus.noContent;
      } else if (req.method == 'GET' && path == '/api/v1/ping') {
        _json(res, 200, remotePingInfo(appKind, version, tls: encrypted));
      } else if (req.method == 'GET' && path == '/api/v1/cert') {
        // No code needed: the phone checks the proof before it sends its code.
        final t = _tls;
        if (t == null || _pairSecret.isEmpty) {
          _json(res, 404, {'error': 'not encrypted'});
        } else {
          _json(res, 200, {'fingerprint': t.fingerprint, 'proof': RemoteTls.certProof(_pairSecret, t.fingerprint)});
        }
      } else if (path.startsWith('/api/v1/')) {
        await _api(req, res, path.substring('/api/v1/'.length));
      } else {
        _json(res, 404, {'error': 'not found'});
      }
    } catch (_) {
      try {
        // No exception text: it can name files and folders on the PC.
        _json(res, 500, {'error': 'internal error'});
      } catch (_) {}
    }
    try {
      await res.close();
    } catch (_) {}
  }

  static Map<String, dynamic> manifest() => {
        'name': 'Steam Idle Remote',
        'short_name': 'Steam Idle',
        'start_url': '/',
        'display': 'standalone',
        'background_color': '#0e141b',
        'theme_color': '#0e141b',
        'icons': [
          {'src': '/icon.png', 'sizes': '256x256', 'type': 'image/png'},
        ],
      };

  Future<void> _api(HttpRequest req, HttpResponse res, String endpoint) async {
    final ip = req.connectionInfo?.remoteAddress.address ?? '?';
    final locked = _lockedUntil[ip];
    if (locked != null) {
      if (DateTime.now().isBefore(locked)) {
        _json(res, 429, {'error': 'too many wrong codes, wait a minute'});
        return;
      }
      _lockedUntil.remove(ip);
      _failures.remove(ip);
    }
    final auth = req.headers.value(HttpHeaders.authorizationHeader) ?? '';
    final low = auth.toLowerCase();
    final bool ok;
    if (low.startsWith('sia-otp ')) {
      ok = RemoteTls.otpMatches(auth.substring(8), _pairSecret);
    } else {
      ok = RemoteToken.matches(low.startsWith('bearer ') ? auth.substring(7) : '', _token);
    }
    if (!ok) {
      final n = (_failures[ip] ?? 0) + 1;
      _failures[ip] = n;
      if (n >= maxFailures) _lockedUntil[ip] = DateTime.now().add(lockout);
      // Bounded memory: many addresses guessing cannot grow these tables forever.
      while (_failures.length > maxTrackedAddresses) {
        _failures.remove(_failures.keys.first);
      }
      while (_lockedUntil.length > maxTrackedAddresses) {
        _lockedUntil.remove(_lockedUntil.keys.first);
      }
      // Server time: a phone whose clock is off can correct its one-time codes.
      _json(res, 401, {'error': 'wrong code', 'time': DateTime.now().millisecondsSinceEpoch ~/ 1000, 'otp': _pairSecret.isNotEmpty});
      return;
    }
    _failures.remove(ip);
    notePhone(ip);

    final q = req.uri.queryParameters;
    if (req.method == 'GET' && endpoint == 'status') {
      final s = Map<String, dynamic>.from(bridge.remoteStatus());
      s['api'] = kRemoteApiVersion;
      s['app'] = appKind;
      s['version'] = version;
      s['host'] = Platform.localHostname;
      s['time'] = DateTime.now().millisecondsSinceEpoch ~/ 1000;
      _json(res, 200, s);
    } else if (req.method == 'GET' && endpoint == 'games') {
      final list = q['list'] ?? 'playtime';
      if (!const {'playtime', 'achievements', 'free'}.contains(list)) {
        _json(res, 400, {'error': 'unknown list'});
        return;
      }
      final offset = math.max(0, int.tryParse(q['offset'] ?? '') ?? 0);
      final limit = (int.tryParse(q['limit'] ?? '') ?? 50).clamp(1, 200);
      _json(res, 200, bridge.remoteList(list, q['filter'] ?? 'all', q['q'] ?? '', offset, limit));
    } else if (req.method == 'GET' && endpoint == 'pairing') {
      // Lets a phone that was paired by typing learn the secret for later renewals.
      _json(res, 200, {'fingerprint': _tls?.fingerprint ?? '', 'secret': _tls != null ? _pairSecret : ''});
    } else if (req.method == 'GET' && endpoint == 'push') {
      // The channel name of the push messages is a secret, so it needs the encrypted line.
      _json(res, 200, bridge.remotePush(encrypted));
    } else if (req.method == 'GET' && endpoint == 'relay' && bridge is RemoteOnTheRoad) {
      _json(res, 200, (bridge as RemoteOnTheRoad).remoteRelay(encrypted));
    } else if (req.method == 'GET' && endpoint == 'details' && bridge is RemoteDetails) {
      _json(res, 200, await (bridge as RemoteDetails).remoteDetails());
    } else if (req.method == 'GET' && (endpoint == 'game' || endpoint == 'achievements') && bridge is RemoteDetails) {
      // v4.4.8: what the phone shows when a game is tapped
      final appid = int.tryParse(q['appid'] ?? '') ?? 0, details = bridge as RemoteDetails;
      final found = endpoint == 'game' ? await details.remoteGame(appid) : await details.remoteAchievements(appid);
      _json(res, found == null ? 404 : 200, found ?? {'error': 'unknown game'});
    } else if (req.method == 'GET' && endpoint == 'steam_login') {
      // Whoever has this address could offer their own login to the PC, so encrypted only.
      _json(res, 200, bridge.remoteSteamLogin(encrypted));
    } else if (req.method == 'GET' && endpoint == 'events') {
      _json(res, 200, feed.since(math.max(0, int.tryParse(q['since'] ?? '') ?? 0)));
    } else if (req.method == 'GET' && endpoint == 'log') {
      final n = (int.tryParse(q['n'] ?? '') ?? 100).clamp(1, 1000);
      _json(res, 200, {'lines': bridge.remoteLog(n)});
    } else if (req.method == 'POST' && endpoint == 'action') {
      // Same limit as the Python server, checked BEFORE reading: a huge body is never buffered.
      final raw = await readLimitedBody(req, maxActionBody);
      if (raw == null) {
        _json(res, 413, {'error': 'too large'});
        return;
      }
      Map<String, dynamic> body;
      try {
        final d = jsonDecode(raw);
        body = d is Map<String, dynamic> ? d : <String, dynamic>{};
      } catch (_) {
        body = <String, dynamic>{};
      }
      final action = (body['action'] ?? '').toString();
      if (action.isEmpty) {
        _json(res, 400, {'ok': false, 'error': 'missing action'});
        return;
      }
      if (action.startsWith('steam_login')) body['encrypted'] = encrypted; // ours to say, not the phone's
      final r = await bridge.remoteAction(action, body);
      _json(res, r['ok'] == false ? 400 : 200, r);
    } else {
      _json(res, 404, {'error': 'not found'});
    }
  }

  static void _json(HttpResponse res, int status, Object body) {
    res.statusCode = status;
    res.headers.contentType = ContentType.json;
    res.write(jsonEncode(body));
  }
}

enum RemoteAddressKind { home, tailscale, other }

class RemoteAddress {
  const RemoteAddress(this.ip, this.interfaceName, this.kind);
  final String ip;
  final String interfaceName;
  final RemoteAddressKind kind;

  /// Link for the QR code. With a certificate [fingerprint] it is `https` and
  /// carries the fingerprint (`fp`, base64url) and the pairing [secret] (`s`).
  String url(int port, {String token = '', String fingerprint = '', String secret = ''}) {
    final params = <String>[
      if (token.isNotEmpty) 't=${RemoteToken.normalize(token)}',
      if (fingerprint.isNotEmpty) 'fp=${RemoteTls.fingerprintB64(fingerprint)}',
      if (fingerprint.isNotEmpty && secret.isNotEmpty) 's=${remoteQueryEscape(secret)}',
    ];
    return '${fingerprint.isEmpty ? 'http' : 'https'}://$ip:$port/${params.isEmpty ? '' : '?${params.join('&')}'}';
  }
}

/// Applies the phone's search text + chip filter to a list of rows (shared by
/// the bridge implementation and its tests).
Map<String, dynamic> remotePage(List<Map<String, dynamic>> rows, int offset, int limit) {
  final total = rows.length;
  final start = math.min(offset, total);
  final end = math.min(start + limit, total);
  return {'total': total, 'offset': start, 'items': rows.sublist(start, end)};
}
